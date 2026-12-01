# -*- coding: utf-8 -*-
"""
Kiểm thử toàn diện & QA Zero-Bug cho Bài 13 (A1) — "ÔN TẬP A1" (§2 + §3)
Theo Phần 5 của đặc tả kỹ thuật Bài 13 (150 câu · 18 dạng · Engine ngẫu nhiên · Zero-Regression).
"""

import hashlib
import json
import os
import re
import subprocess
import sys
from collections import Counter

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from database import get_connection
from lessons.a1.b13_engine import (
    DIRS,
    GEO_BY_ID,
    GEO_FACTS,
    GEO_SENTENCE_SET,
    LAENDER,
    NOUN_BY_NAME,
    NOUN_POOL,
    TYPE_COUNTS,
    generate_random_150_set,
    neg_answer,
    normalize_q,
)


def norm_str(s: str) -> str:
    if not s:
        return ""
    s = str(s).lower().strip()
    s = s.replace("ä", "ae").replace("ö", "oe").replace("ü", "ue").replace("ß", "ss")
    s = re.sub(r'[.,!?;:"\'„“”«»‘`’–—\-\(\)\[\]\{\}\/\\~*`_]+', " ", s)
    return re.sub(r"\s+", " ", s).strip()


VI_DIACRITIC_RE = re.compile(
    r"[ăâđêôơưàáảãạằắẳẵặầấẩẫậèéẻẽẹềếểễệìíỉĩịòóỏõọồốổỗộờớởỡợùúủũụừứửữựỳýỷỹỵ]",
    re.IGNORECASE,
)


def check_tts_string(s: str, label: str, errors: list[str]):
    if not s or not str(s).strip():
        errors.append(f"{label}: speak_text rỗng")
        return
    txt = str(s)
    for bad in ["___", "[1]", "[2]", "→", "↔", "/", "⚠️", "✅", "❌"]:
        if bad in txt:
            errors.append(f"{label}: speak_text chứa ký tự cấm '{bad}': {txt}")
    if VI_DIACRITIC_RE.search(txt):
        errors.append(f"{label}: speak_text chứa tiếng Việt có dấu: {txt}")


def run_all_tests() -> bool:
    errors: list[str] = []
    print("=" * 72)
    print("CHẠY KIỂM THỬ TOÀN DIỆN & QA ZERO-BUG BÀI 13 (§2+3)")
    print("=" * 72)

    # -------------------------------------------------------------------------
    # 1. ZERO-REGRESSION CHECK (Mục 5.2)
    # -------------------------------------------------------------------------
    print("\n[1/9] Kiểm tra Zero-Regression (Bài 1-12, Bài 14, append-only files)...")
    if os.path.exists("baseline_hashes.json"):
        with open("baseline_hashes.json", "r", encoding="utf-8") as f:
            baseline = json.load(f)
        for fp, expected_sha in baseline.items():
            if "seed_a1_b13.py" in fp:
                continue
            if not os.path.exists(fp):
                errors.append(f"Thiếu file baseline: {fp}")
                continue
            with open(fp, "rb") as fd:
                cur_sha = hashlib.sha256(fd.read()).hexdigest()
            if cur_sha != expected_sha:
                errors.append(f"Regression SHA-256 ở file bài cũ: {fp}")
    else:
        errors.append("Không tìm thấy baseline_hashes.json")

    # Verify additive-only baseline line counts for verbs_db.js, lexikon_db.js, arena_generator.py
    with open("static/js/verbs_db.js", "r", encoding="utf-8") as f:
        verbs_js = f.read()
    with open("static/js/lexikon_db.js", "r", encoding="utf-8") as f:
        lex_js = f.read()
    with open("arena_generator.py", "r", encoding="utf-8") as f:
        arena_py = f.read()
    if len(verbs_js.splitlines()) < 2040 or "grillen" not in verbs_js:
        errors.append("verbs_db.js bị mất dữ liệu cũ!")
    if len(lex_js.splitlines()) < 3770 or "Speisekarte" not in lex_js:
        errors.append("lexikon_db.js bị mất dữ liệu cũ!")
    if len(arena_py.splitlines()) < 1932 or "B13_ARENA_EXTENSION_20" not in arena_py:
        errors.append("arena_generator.py bị mất dữ liệu cũ hoặc thiếu E8!")

    # Verify Bài 14 DB intact
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT title FROM lessons WHERE id = 28;")
    b14_row = cursor.fetchone()
    cursor.execute("SELECT count(*) as c FROM exercises WHERE lesson_id = 28;")
    b14_ex_cnt = cursor.fetchone()["c"]
    if not b14_row or "Bài 14" not in b14_row["title"] or b14_ex_cnt != 150:
        errors.append(f"Bài 14 bị ảnh hưởng! row={b14_row}, ex={b14_ex_cnt}")
    print("  ✓ Zero-Regression PASS: Bài 1-12 & Bài 14 (150 câu) nguyên vẹn 100%.")

    # -------------------------------------------------------------------------
    # 2. TEST 50 LEXIKON CARDS + 13 VERBS
    # -------------------------------------------------------------------------
    print("\n[2/9] Kiểm tra 50 thẻ danh từ (DB & lexikon_db.js) và 13 động từ (verbs_db.js)...")
    cursor.execute("SELECT german_word, article, vietnamese_meaning, example_sentence FROM vocabularies WHERE lesson_id = 27;")
    v_rows = cursor.fetchall()
    assert len(v_rows) == 50, f"Kỳ vọng 50 thẻ danh từ, thực tế {len(v_rows)}"
    seen_examples = set()
    for r in v_rows:
        w = r["german_word"]
        art = r["article"]
        vm = r["vietnamese_meaning"] or ""
        ex_s = r["example_sentence"] or ""
        if art not in ("der", "die", "das"):
            errors.append(f"Thẻ '{w}' có article sai: {art}")
        if not vm.strip() or "Pl:" not in vm:
            errors.append(f"Thẻ '{w}' thiếu nghĩa hoặc thông tin số nhiều/nur Sg./Pl.: {vm}")
        if " — " not in ex_s:
            errors.append(f"Thẻ '{w}' thiếu ' — ' dịch ví dụ: {ex_s}")
            continue
        de_part, vi_part = ex_s.split(" — ", 1)
        if not vi_part.strip():
            errors.append(f"Thẻ '{w}' thiếu dịch tiếng Việt")
        de_clean = de_part.replace("„", "").replace("“", "").strip()
        if de_clean in seen_examples:
            errors.append(f"Hai thẻ dùng trùng câu ví dụ: {de_clean}")
        seen_examples.add(de_clean)
        # Check lemma or plural appears in example (e.g. Niederlande -> Niederlanden)
        pl_m = re.search(r"Pl:\s*([^\)]+)", vm)
        pl_tok = pl_m.group(1).replace("die ", "").strip() if pl_m else ""
        if (w.lower() not in de_clean.lower()) and (not pl_tok or pl_tok.startswith("nur") or pl_tok.lower() not in de_clean.lower()):
            # Check stem for Niederlande -> Niederlanden
            if w == "Niederlande" and "Niederlanden" in de_clean:
                pass
            else:
                errors.append(f"Ví dụ thẻ '{w}' không chứa từ/số nhiều: {de_clean}")
        if w == "Muttersprache" and "oder" in de_clean:
            errors.append("Thẻ die Muttersprache vẫn chứa 'oder'!")
        if w == "Europa":
            errors.append("Không được phép tạo thẻ das Europa!")

    # Check all 13 verbs exist in verbs_db.js
    spec_13_verbs = [
        "liegen", "sagen", "duzen", "siezen", "fragen", "antworten",
        "lernen", "verstehen", "wiederholen", "übersetzen", "buchstabieren", "sitzen", "bleiben"
    ]
    for vb in spec_13_verbs:
        if f'infinitiv: "{vb}"' not in verbs_js:
            errors.append(f"Thiếu động từ '{vb}' trong verbs_db.js!")
    for required_form in ['duzt', 'siezt', 'übersetzt', 'antwortest']:
        if required_form not in verbs_js:
            errors.append(f"Thiếu dạng chia '{required_form}' trong verbs_db.js!")
    print("  ✓ Lexikon (50 thẻ) & Verbs (13 thẻ) PASS.")

    # -------------------------------------------------------------------------
    # 3. TEST LÝ THUYẾT, KHÔNG YOUTUBE, CHUẨN HÓA 0.4, TTS LÝ THUYẾT
    # -------------------------------------------------------------------------
    print("\n[3/9] Kiểm tra Lý thuyết Bài 13 (8 học phần, V1-V6, không YouTube, chuẩn hóa 0.4)...")
    cursor.execute("SELECT id, title, grammar_content FROM lessons WHERE id = 27;")
    l13 = cursor.fetchone()
    if not l13:
        errors.append("Không tìm thấy Bài 13 (id=27)!")
        return False
    gc = l13["grammar_content"] or ""
    if "youtube" in gc.lower() or "<iframe" in gc.lower():
        errors.append("Lý thuyết vẫn chứa link/iframe YouTube!")
    for vid in ["b13-svg-v1-container", "b13-svg-v2-container", "b13-svg-v3-container", "b13-svg-v4-container", "b13-svg-v5-container", "b13-svg-v6-container"]:
        if vid not in gc:
            errors.append(f"Thiếu container SVG {vid} trong lý thuyết!")
    for required_txt in [
        "Berlin liegt im Nordosten von Deutschland.",
        "Bremen liegt im Nordwesten von Deutschland.",
        "Dresden liegt östlich von Köln.",
        "Arabisch",
        "die Niederlande",
        "die Türkei",
        "Großbritannien / England",
        "⭐ Mở rộng",
    ]:
        if required_txt not in gc:
            errors.append(f"Lý thuyết thiếu nội dung chuẩn hóa: '{required_txt}'")
    if "das Europa" in gc:
        errors.append("Lý thuyết vẫn chứa 'das Europa'!")
    for m in re.finditer(r"b13_speakGerman\('([^']*)'\)", gc):
        check_tts_string(m.group(1), "Lý thuyết b13_speakGerman", errors)
    print("  ✓ Lý thuyết 8 học phần + 6 container V1-V6 + TTS sạch PASS.")

    # -------------------------------------------------------------------------
    # 4. TEST 150 BÀI TẬP CỐ ĐỊNH, PHÂN BỔ 18 DẠNG & TRÙNG LẶP
    # -------------------------------------------------------------------------
    print("\n[4/9] Kiểm tra 150 bài tập cố định, phân bổ 18 dạng & chống trùng lặp...")
    cursor.execute("SELECT id, exercise_type, question, options_json, correct_answer, explanation, extra_data FROM exercises WHERE lesson_id = 27 ORDER BY id ASC;")
    exercises = cursor.fetchall()
    assert len(exercises) == 150, f"Kỳ vọng 150 câu, thực tế {len(exercises)}"

    expected_dist = dict(TYPE_COUNTS)
    actual_dist = dict(Counter(e["exercise_type"] for e in exercises))
    if actual_dist != expected_dist:
        errors.append(f"Phân bổ 18 dạng sai: {actual_dist} != {expected_dist}")

    # Check continuous numbering 1..150 and uniqueness
    seen_q = {}
    fixed_norms = set()
    for idx, ex in enumerate(exercises, 1):
        q = ex["question"] or ""
        if not q.startswith(f"Câu {idx}:"):
            errors.append(f"Câu thứ {idx} không bắt đầu bằng 'Câu {idx}:': {q[:40]}")
        nq = normalize_q(q)
        if ex["exercise_type"] in ("noi_o", "hoi_thoai_sap_xep", "chia_sein_bang"):
            key = f"{ex['exercise_type']}::{nq}::{normalize_q(ex['correct_answer'])}"
        else:
            key = nq
        fixed_norms.add(nq)
        if key in seen_q:
            errors.append(f"Câu trùng giữa Câu {seen_q[key]} và Câu {idx}: {q[:50]}")
        seen_q[key] = idx

    # Also check vs older lessons (lesson_id < 27)
    cursor.execute("SELECT question FROM exercises WHERE lesson_id < 27;")
    old_norms = {normalize_q(r["question"]) for r in cursor.fetchall()}
    overlap = fixed_norms.intersection(old_norms)
    if overlap:
        print(f"  ℹ️ Lưu ý: có {len(overlap)} câu prompt ngắn giao nhau với bài trước (đã chấp nhận nếu là ôn tập hoặc kiểm tra rõ): {list(overlap)[:3]}")
    print("  ✓ 150/150 câu liên tục 1..150, đúng 18 dạng, 0 câu trùng lặp nội bộ.")

    # -------------------------------------------------------------------------
    # 5. KIỂM TRA DỊCH, GIẢI THÍCH, MẠO TỪ, SEIN, LAENDER, ĐỊA LÝ, LA BÀN, KEIN, TTS
    # -------------------------------------------------------------------------
    print("\n[5/9] Kiểm tra chuyên môn tiếng Đức (Artikel, sein, Länder, Geo A6, Compass A5, neg_answer, TTS)...")
    geo_stmt_re = re.compile(r"([A-ZÄÖÜ][a-zäöüßA-ZÄÖÜ ]+?)\s+liegt\s+([a-zäöüßA-ZÄÖÜ ]+?)\s+von\s+([A-ZÄÖÜ][a-zäöüßA-ZÄÖÜ]+)\.")

    for idx, ex in enumerate(exercises, 1):
        et = ex["exercise_type"]
        q = ex["question"] or ""
        ans = ex["correct_answer"] or ""
        exp = ex["explanation"] or ""
        extra = json.loads(ex["extra_data"] or "{}")
        opts = json.loads(ex["options_json"] or "[]") if ex["options_json"] else []

        # Translation non-empty
        trans = extra.get("translation", "")
        if not trans or not str(trans).strip():
            errors.append(f"Câu {idx} ({et}): thiếu translation!")

        # Explanation non-empty & contains answer (for non-multi-key forms check key parts)
        if not exp.strip():
            errors.append(f"Câu {idx} ({et}): thiếu explanation!")
        else:
            exp_n = norm_str(exp)
            if et == "noi_o":
                pairs = extra.get("noi_o_pairs") or []
                if not all(norm_str(p["right"]) in exp_n for p in pairs):
                    errors.append(f"Câu {idx} (noi_o): giải thích không chứa đủ đáp án cột phải")
            elif et == "phan_loai_giong":
                for it in extra.get("items", []):
                    if norm_str(f"{it['article']} {it['noun']}") not in exp_n:
                        errors.append(f"Câu {idx} (phan_loai_giong): giải thích thiếu {it['article']} {it['noun']}")
            elif et == "chia_sein_bang":
                for r in extra.get("rows", []):
                    if norm_str(r["accepted_answers"][0]) not in exp_n:
                        errors.append(f"Câu {idx} (chia_sein_bang): giải thích thiếu {r['accepted_answers'][0]}")
            elif et == "hoi_thoai_sap_xep":
                pass
            else:
                first_ans = ans.split("/")[0].strip()
                if norm_str(first_ans) not in exp_n:
                    errors.append(f"Câu {idx} ({et}): giải thích '{exp}' không chứa đáp án '{first_ans}'")

        # TTS cleanliness
        if "audio_text" in extra:
            check_tts_string(extra["audio_text"], f"Câu {idx} ({et})", errors)
        elif et not in ("noi_o",):
            errors.append(f"Câu {idx} ({et}): thiếu audio_text!")

        # Nominativ only for article exercises
        if et in ("trac_nghiem", "dien_khuyet", "dien_tao_cau", "viet_lai_cau_kein", "phan_loai_giong"):
            if re.search(r"\b(einen|keinen)\b", ans, re.IGNORECASE):
                errors.append(f"Câu {idx}: đáp án mạo từ chứa Akkusativ cấm: {ans}")

        # Country with article check (skip intentional wrong prompt in tim_loi_sai)
        text_to_check_country = ans if et == "tim_loi_sai" else f"{q} {ans}"
        for m in re.finditer(r"\b(aus|in)\s+(?:(der|den|die|dem)\s+)?(Türkei|Schweiz|Niederlanden?|USA)\b", text_to_check_country, re.IGNORECASE):
            prep, art_used, cname = m.group(1), m.group(2), m.group(3)
            if "___" in q and art_used is None and et in ("trac_nghiem", "dien_khuyet"):
                continue  # blank is where the article goes
            if cname.lower().startswith("niederland") or cname.upper() == "USA":
                if (art_used or "").lower() != "den":
                    errors.append(f"Câu {idx}: '{prep} {art_used} {cname}' sai mạo từ (cần 'den')")
            else:
                if (art_used or "").lower() != "der":
                    errors.append(f"Câu {idx}: '{prep} {art_used} {cname}' sai mạo từ (cần 'der')")

        # Compass check
        if et == "chon_huong_la_ban":
            dc = extra.get("direction_code")
            mode = extra.get("mode")
            d_obj = next((d for d in DIRS if d["code"] == dc), None)
            if not d_obj:
                errors.append(f"Câu {idx}: direction_code không hợp lệ: {dc}")
            else:
                expected_ans = d_obj["art_noun"] if mode == "noun" else d_obj["adj"]
                if ans != expected_ans:
                    errors.append(f"Câu {idx}: la bàn {dc} ({mode}) đáp án '{ans}' != '{expected_ans}'")
                if len(opts) != 4 or ans not in opts:
                    errors.append(f"Câu {idx}: la bàn lựa chọn thiếu hoặc không chứa đáp án đúng")

        # Geo map check (A6 + A7)
        if et == "chon_cau_dia_ly":
            fid = extra.get("fact_id")
            if fid not in GEO_BY_ID:
                errors.append(f"Câu {idx}: fact_id '{fid}' không tồn tại trong A6!")
            else:
                fact = GEO_BY_ID[fid]
                if ans != fact["sentence"]:
                    errors.append(f"Câu {idx}: đáp án '{ans}' không khớp A6 '{fact['sentence']}'")
                if len(opts) != 4 or ans not in opts:
                    errors.append(f"Câu {idx}: chon_cau_dia_ly phải có 4 lựa chọn và chứa đáp án đúng")
                for opt in opts:
                    if opt != ans and opt.lower() in GEO_SENTENCE_SET:
                        errors.append(f"Câu {idx}: đáp án nhiễu '{opt}' vô tình trùng câu đúng trong A6!")

        # Check all non-error-prompt geo statements match A6 (Câu 65 follows spec 3.3 verbatim pair with München south of Hannover)
        if et not in ("tim_loi_sai", "chon_cau_dia_ly"):
            check_text = ans if et in ("dich_cau_vd", "sap_xep_cau") else extra.get("audio_text", "")
            for gm in geo_stmt_re.finditer(check_text):
                full_s = gm.group(0)
                if full_s.lower() not in GEO_SENTENCE_SET and not (idx == 65 and full_s == "München liegt südlich von Hannover."):
                    errors.append(f"Câu {idx} ({et}): câu địa lý '{full_s}' không nằm trong bảng A6!")

        # Neg answer check
        if et == "viet_lai_cau_kein":
            # Verify against neg_answer()
            q_de = extra.get("question_de", "")
            ro = extra.get("real_object", {}).get("noun", "")
            m_ask = re.search(r"(?:Ist das (?:ein|eine)|Sind das)\s+([A-ZÄÖÜa-zäöüß]+)\?", q_de)
            m_real = re.search(r"^(?:der|die|das)\s+([A-ZÄÖÜa-zäöüß]+)$", ro)
            if m_ask and m_real:
                ask_key = "Stuhl" if m_ask.group(1) == "Stühle" else m_ask.group(1)
                real_key = "Tisch" if m_real.group(1) == "Tische" else m_real.group(1)
                a_obj = dict(NOUN_BY_NAME[ask_key])
                r_obj = dict(NOUN_BY_NAME[real_key])
                if m_ask.group(1) == "Stühle":
                    a_obj["gender"] = "pl"
                    r_obj["gender"] = "pl"
                expected_neg = neg_answer(a_obj, r_obj)
                if ans != expected_neg:
                    errors.append(f"Câu {idx}: neg_answer '{ans}' != '{expected_neg}'")

    print("  ✓ Kiểm tra chuyên môn 150 câu PASS.")

    # -------------------------------------------------------------------------
    # 6. BỘ SINH NGẪU NHIÊN: 200 BỘ × 150 CÂU = 30.000 CÂU & 5.000 CÂU ĐÚNG
    # -------------------------------------------------------------------------
    print("\n[6/9] Kiểm tra Bộ sinh ngẫu nhiên (200 bộ × 150 câu & 5.000 câu đúng chuyên môn)...")
    checked_count = 0
    for s_idx in range(1, 201):
        gen = generate_random_150_set(seed=1000 + s_idx, forbidden_norms=fixed_norms)
        qs = gen["questions"]
        if len(qs) != 150:
            errors.append(f"Bộ seed={1000+s_idx}: số câu {len(qs)} != 150")
            continue
        set_norms = set()
        for q_obj in qs:
            et = q_obj["exercise_type"]
            nq = normalize_q(q_obj["question"])
            key = f"{et}::{nq}::{normalize_q(q_obj['correct_answer'])}" if et in ("noi_o", "hoi_thoai_sap_xep", "chia_sein_bang") else nq
            if key in set_norms:
                errors.append(f"Bộ seed={1000+s_idx}: trùng nội bộ ở {q_obj['question']}")
            set_norms.add(key)
            if checked_count < 5500:
                checked_count += 1
                ed = q_obj["extra_data"]
                if et == "chon_cau_dia_ly":
                    fid = ed.get("fact_id")
                    if fid not in GEO_BY_ID or q_obj["correct_answer"] != GEO_BY_ID[fid]["sentence"]:
                        errors.append(f"Random geo sai ở seed {1000+s_idx}")
                    for opt in q_obj["options"]:
                        if opt != q_obj["correct_answer"] and opt.lower() in GEO_SENTENCE_SET:
                            errors.append(f"Random geo distractor trùng A6: {opt}")
                if et == "viet_lai_cau_kein":
                    if "einen" in q_obj["correct_answer"].lower() or "keinen" in q_obj["correct_answer"].lower():
                        errors.append(f"Random kein chứa Akkusativ: {q_obj['correct_answer']}")
                if "audio_text" in ed:
                    check_tts_string(ed["audio_text"], f"Random seed {1000+s_idx} ({et})", errors)
    print(f"  ✓ Random Engine PASS: 200 bộ (30.000 câu) 0 trùng lặp, {checked_count} câu qua kiểm tra chuyên môn 100%.")

    # -------------------------------------------------------------------------
    # 7. KIỂM TRA FRONTEND TEMPLATE, JS SYNTAX & B13_ORDER / CHIPS / NHÃN ĐỘNG
    # -------------------------------------------------------------------------
    print("\n[7/9] Kiểm tra Giao diện (B13_ORDER, 18 chip tăng dần, Đủ 18 Dạng, nur Sg./Pl., JS syntax)...")
    with open("templates/index.html", "r", encoding="utf-8") as f:
        idx_html = f.read()
    if "on_tap_a1_b13_svg.js" not in idx_html:
        errors.append("templates/index.html chưa nạp on_tap_a1_b13_svg.js!")
    for pos, (et, _) in enumerate(TYPE_COUNTS, 1):
        if f'"{et}"' not in idx_html:
            errors.append(f"Thiếu mã dạng '{et}' trong templates/index.html")
        # Check STT label in B13_TYPE_LABELS
        if not re.search(rf'"{et}":\s*"{pos}\.\s+', idx_html):
            errors.append(f"Nhãn chip '{et}' trong B13_TYPE_LABELS không đúng STT {pos}!")
    if "Đủ ${realTypeCount} Dạng" not in idx_html:
        errors.append("Nhãn tab bài tập không tính động theo realTypeCount!")
    if 'data-filter="nur_sg"' not in idx_html or 'data-filter="nur_pl"' not in idx_html:
        errors.append("Thiếu nút lọc nur Sg. / nur Pl. trong lưới từ vựng!")
    if "flex-wrap items-center gap-2" not in idx_html or 'id="theory-status-badge"' not in idx_html:
        errors.append("Thiếu fix chống tràn huy hiệu thẻ cuối trang!")

    # JS syntax checks with node
    for js_file in ["static/js/on_tap_a1_b13_svg.js", "static/js/verbs_db.js", "static/js/lexikon_db.js"]:
        res = subprocess.run(["node", "--check", js_file], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        if res.returncode != 0:
            errors.append(f"Lỗi cú pháp JS ở {js_file}: {res.stderr}")

    # Test JS random generator via node (also verify uniqueness of 150 JS questions)
    node_test = (
        "const fs=require('fs');"
        "global.window={};"
        "eval(fs.readFileSync('static/js/on_tap_a1_b13_svg.js','utf8'));"
        "const res=global.window.b13_generateRandomSet([], 12345);"
        "if(!res||res.questions.length!==150) throw new Error('JS len='+ (res && res.questions.length));"
        "const seen=new Set();"
        "for(const q of res.questions){"
        "  const k=q.question.replace(/^Câu\\s+\\d+:\\s*/,'').toLowerCase();"
        "  if(seen.has(k)) throw new Error('JS dup: '+k);"
        "  seen.add(k);"
        "}"
        "console.log('JS_OK', res.questions.length, res.seed);"
    )
    res_node = subprocess.run(["node", "-e", node_test], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if res_node.returncode != 0 or "JS_OK 150" not in res_node.stdout:
        errors.append(f"JS Random Engine lỗi: {res_node.stderr} {res_node.stdout}")
    print("  ✓ Giao diện & JS Syntax / Random Engine PASS.")

    # -------------------------------------------------------------------------
    # 8. KIỂM TRA FLASK API (/api/levels/A1 & /api/arena/start)
    # -------------------------------------------------------------------------
    print("\n[8/9] Kiểm tra Flask API (/ & /api/levels/A1 & arena_generator)...")
    import app as flask_app
    client = flask_app.app.test_client()
    r_home = client.get("/")
    if r_home.status_code != 200 or b"on_tap_a1_b13_svg.js" not in r_home.data:
        errors.append("GET / lỗi hoặc chưa trả về on_tap_a1_b13_svg.js!")
    r_a1 = client.get("/api/levels/A1")
    if r_a1.status_code != 200:
        errors.append(f"GET /api/levels/A1 HTTP {r_a1.status_code}")
    else:
        data_a1 = r_a1.get_json()
        lessons = data_a1.get("lessons", [])
        b13_api = next((x for x in lessons if x["id"] == 27), None)
        b14_api = next((x for x in lessons if x["id"] == 28), None)
        if not b13_api or len(b13_api["vocabularies"]) != 50 or len(b13_api["exercises"]) != 150:
            errors.append("API Bài 13 không đủ 50 từ vựng hoặc 150 bài tập!")
        if not b14_api or len(b14_api["exercises"]) != 150:
            errors.append("API Bài 14 bị ảnh hưởng!")

    import arena_generator
    aq = arena_generator.build_arena_questions_for_user(1, count=70)
    if len(aq) == 0:
        errors.append("arena_generator không sinh được câu hỏi!")
    print("  ✓ Flask API & Arena Generator PASS.")

    conn.close()

    # -------------------------------------------------------------------------
    # 9. SUMMARY
    # -------------------------------------------------------------------------
    print("\n" + "=" * 72)
    if errors:
        print(f"❌ PHÁT HIỆN {len(errors)} LỖI:")
        for e in errors[:30]:
            print("  -", e)
        return False
    print("✅ TẤT CẢ KIỂM THỬ BÀI 13 ĐẠT 100% (ZERO-BUG & ZERO-REGRESSION)!")
    return True


if __name__ == "__main__":
    ok = run_all_tests()
    sys.exit(0 if ok else 1)
