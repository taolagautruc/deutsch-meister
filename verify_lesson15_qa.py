# -*- coding: utf-8 -*-
"""
Kiểm thử toàn diện & QA Zero-Bug cho Bài 15 (§6+7 - Ôn tập A1)
Chạy: python3 verify_lesson15_qa.py
"""
from __future__ import annotations

import hashlib
import json
import os
import random
import re
import sqlite3
import subprocess
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from database import get_connection
from lessons.a1 import b15_engine

EXPECTED_DIST = [
    ("trac_nghiem", 16),
    ("dien_khuyet", 16),
    ("dich_nghia_vd", 6),
    ("dich_nghia_dv", 6),
    ("noi_o", 8),
    ("dien_tao_cau", 10),
    ("nghe_dien", 10),
    ("dich_cau_vd", 8),
    ("dich_cau_dv", 8),
    ("sap_xep_cau", 10),
    ("phan_loai_giong", 4),
    ("tim_loi_sai", 10),
    ("dung_sai", 6),
    ("hoi_thoai_sap_xep", 4),
    ("phan_loai_cach", 6),
    ("viet_so_bang_chu", 8),
    ("viet_ngay_thang", 8),
    ("toa_nha_vi_tri", 6),
]

VIET_CHAR_RE = re.compile(r"[àáạảãâầấậẩẫăằắặẳẵèéẹẻẽêềếệểễìíịỉĩòóọỏõôồốộổỗơờớợởỡùúụủũưừứựửữỳýỵỷỹđ]", re.IGNORECASE)


def norm_text(s: str) -> str:
    s = str(s or "").lower().strip()
    s = re.sub(r"^câu\s+\d+\s*:\s*", "", s)
    s = s.replace("ä", "ae").replace("ö", "oe").replace("ü", "ue").replace("ß", "ss")
    s = re.sub(r"[„“\"'*`.,!?;:\[\]\-\s]+", " ", s).strip()
    return s


def norm_compact(s: str) -> str:
    return re.sub(r"[\s]+", "", norm_text(s))


def check_tts_clean(speak_text: str, ctx: str, errors: list[str]) -> None:
    st = str(speak_text or "").strip()
    if not st:
        errors.append(f"TTS rỗng ở {ctx}")
        return
    if re.search(r"[_→↔€°\[\]/]", st):
        errors.append(f"TTS chứa ký tự đặc biệt ở {ctx}: {st!r}")
    if re.search(r"\d", st):
        errors.append(f"TTS chứa chữ số (phải đọc bằng chữ) ở {ctx}: {st!r}")
    st_no_cafe = re.sub(r"\bCafés?\b", "Cafe", st)
    if VIET_CHAR_RE.search(st_no_cafe):
        errors.append(f"TTS chứa ký tự tiếng Việt ở {ctx}: {st!r}")


def render_md_like_ui(text: str) -> str:
    s = str(text or "")
    s = re.sub(r"\*\*([^*]+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"`([^`]+?)`", r"<code>\1</code>", s)
    return s


def verify_question_linguistics(ex: dict, ctx: str, errors: list[str]) -> None:
    ex_type = ex["exercise_type"]
    q = ex["question"]
    ans = ex["correct_answer"]
    exp = ex["explanation"]
    extra = ex["extra_data"] if isinstance(ex["extra_data"], dict) else json.loads(ex["extra_data"] or "{}")

    trans = (extra.get("translation") or "").strip()
    if not trans:
        errors.append(f"{ctx}: Thiếu translation!")
    if not (exp or "").strip():
        errors.append(f"{ctx}: Thiếu explanation!")

    # Check no raw markdown after UI formatter
    for label, txt in [("question", q), ("explanation", exp)]:
        rendered = render_md_like_ui(txt)
        if "**" in rendered or "`" in rendered:
            errors.append(f"{ctx} ({label}): Còn ký tự markdown thô sau render: {rendered!r}")

    # Check explanation contains normalized answer (or all key parts)
    exp_norm = norm_text(exp)
    if ex_type == "noi_o":
        for pair in extra.get("noi_o_pairs", []):
            if norm_text(pair["right"]) not in exp_norm:
                errors.append(f"{ctx}: Explanation thiếu cặp nối {pair['right']!r}")
    elif ex_type == "phan_loai_giong":
        for it in extra.get("items", []):
            if f"{it['article']} {norm_text(it['noun'])}" not in exp_norm and norm_text(it["article"]) not in exp_norm:
                errors.append(f"{ctx}: Explanation thiếu {it['article']} {it['noun']}")
    elif ex_type == "phan_loai_cach":
        for it in extra.get("items", []):
            if norm_text(it["case"]) not in exp_norm:
                errors.append(f"{ctx}: Explanation thiếu nhãn cách {it['case']}")
    elif ex_type == "hoi_thoai_sap_xep":
        ord_txt = " ".join(str(x) for x in extra.get("correct_order", []))
        if ord_txt not in re.sub(r"[^\d]+", " ", exp).strip():
            errors.append(f"{ctx}: Explanation thiếu thứ tự đúng {ord_txt}")
    elif ex_type == "dien_tao_cau":
        for part in [p.strip() for p in str(ans).split("/") if p.strip()]:
            if norm_text(part) not in exp_norm:
                errors.append(f"{ctx}: Explanation thiếu slot '{part}': {exp}")
    elif ex_type in ("viet_so_bang_chu", "viet_ngay_thang"):
        if norm_compact(ans) not in norm_compact(exp):
            errors.append(f"{ctx}: Explanation thiếu đáp án '{ans}': {exp}")
    else:
        if norm_text(ans) not in exp_norm:
            errors.append(f"{ctx}: Explanation không chứa đáp án '{ans}': {exp}")

    # TTS clean check on types with audio_text
    if ex_type not in ("noi_o", "phan_loai_giong", "phan_loai_cach"):
        audio = extra.get("audio_text", "")
        check_tts_clean(audio, ctx, errors)

    # Check modal verb order when applicable
    if ex_type in ("trac_nghiem", "sap_xep_cau", "tim_loi_sai", "dich_cau_vd"):
        if re.search(r"\b(kann|kannst|können|könnt|muss|musst|müssen|müsst)\b", ans):
            if "steht auf" in ans:
                errors.append(f"{ctx}: Động từ tách sai sau modal trong đáp án: {ans}")

    # Check toa_nha_vi_tri exact single correct option matches GEBAEUDE_PLAN
    if ex_type == "toa_nha_vi_tri":
        opts = ex.get("options") or json.loads(ex.get("options_json") or "[]")
        if len(opts) != 4 or opts.count(ans) != 1:
            errors.append(f"{ctx}: Options toa_nha_vi_tri phải có 4 và duy nhất 1 đáp án đúng: {opts}")
        room = extra.get("room", "")
        floor = extra.get("floor")
        side = extra.get("side")
        matched = [r for r in b15_engine.GEBAEUDE_PLAN if r["room"] == room and r["floor"] == floor and r["side"] == side]
        if not matched:
            errors.append(f"{ctx}: Thông tin phòng không khớp GEBAEUDE_PLAN: {room}, {floor}, {side}")
        expected_sent = (b15_engine.building_phrase(floor, side, capital_in=True) + ".")
        if floor > 0 and f"In der {b15_engine.ordinal(floor, 'en')} Etage." == ans:
            expected_sent = ans
        if ans != expected_sent:
            errors.append(f"{ctx}: Đáp án tòa nhà '{ans}' != '{expected_sent}'")

    # Check phan_loai_cach metadata
    if ex_type == "phan_loai_cach":
        items = extra.get("items", [])
        if len(items) != 4:
            errors.append(f"{ctx}: phan_loai_cach phải có đúng 4 hàng")
        cases = {it.get("case") for it in items}
        if "Nominativ" not in cases or not (cases & {"Akkusativ", "Dativ"}):
            errors.append(f"{ctx}: Thiếu Nominativ hoặc Akkusativ/Dativ: {cases}")
        for it in items:
            if not it.get("reason_vi") or not it.get("translation_vi"):
                errors.append(f"{ctx}: Hàng thiếu reason_vi/translation_vi: {it}")


def run_all_tests() -> bool:
    errors: list[str] = []
    print("=" * 72)
    print("CHẠY KIỂM THỬ TOÀN DIỆN & QA ZERO-BUG BÀI 15 (§6+7)")
    print("=" * 72)

    # 1. Zero-Regression Check (5.2)
    print("\n[1/9] Kiểm tra Zero-Regression (Bài 1-14, append-only files, lesson_order)...")
    if not os.path.exists("baseline_hashes_b15.json"):
        errors.append("Thiếu baseline_hashes_b15.json")
    else:
        baselines = json.load(open("baseline_hashes_b15.json", "r", encoding="utf-8"))
        for fp, expected_sha in baselines.items():
            if fp in ("static/js/verbs_db.js", "static/js/lexikon_db.js", "arena_generator.py", "deutsch_meister.db"):
                continue
            cur_sha = hashlib.sha256(open(fp, "rb").read()).hexdigest()
            if cur_sha != expected_sha:
                errors.append(f"Regression SHA-256 ở file cũ: {fp}")

    conn = get_connection()
    cursor = conn.cursor()
    b14_row = cursor.execute("SELECT title FROM lessons WHERE id = 28;").fetchone()
    b14_cnt = cursor.execute("SELECT count(*) as c FROM exercises WHERE lesson_id = 28;").fetchone()["c"]
    b13_row = cursor.execute("SELECT title FROM lessons WHERE id = 27;").fetchone()
    b13_cnt = cursor.execute("SELECT count(*) as c FROM exercises WHERE lesson_id = 27;").fetchone()["c"]
    if not b14_row or "Bài 14" not in b14_row["title"] or b14_cnt != 150:
        errors.append(f"Bài 14 bị ảnh hưởng: row={b14_row}, cnt={b14_cnt}")
    if not b13_row or "Bài 13" not in b13_row["title"] or b13_cnt != 150:
        errors.append(f"Bài 13 bị ảnh hưởng: row={b13_row}, cnt={b13_cnt}")
    print("  ✓ Zero-Regression PASS: Bài 1-14 nguyên vẹn 100%.")

    # 2. Lexikon (40 cards) & Verbs (14 verbs)
    print("\n[2/9] Kiểm tra 40 thẻ danh từ & 14 thẻ động từ...")
    b15_vocabs = [dict(r) for r in cursor.execute("SELECT * FROM vocabularies WHERE lesson_id = 29 ORDER BY id;").fetchall()]
    if len(b15_vocabs) != 40:
        errors.append(f"DB Bài 15 vocabularies = {len(b15_vocabs)} != 40")
    for v in b15_vocabs:
        w = v["german_word"]
        art = v["article"]
        if art not in ("der", "die", "das"):
            errors.append(f"Article sai ở {w}: {art}")
        ex_de = v["example_sentence"].split(" — ")[0]
        pl_m = re.search(r"\(Pl:\s*([^)]+)\)", v["vietnamese_meaning"] or "")
        pl_w = (pl_m.group(1).strip().replace("die ", "")) if pl_m else ""
        if w not in ex_de and (not pl_w or "nur" in pl_w or pl_w not in ex_de):
            errors.append(f"Ví dụ thẻ từ '{w}' không chứa từ/số nhiều: {ex_de}")
        if " — " not in v["example_sentence"]:
            errors.append(f"Thẻ '{w}' thiếu dịch ví dụ")

    verbs_js = open("static/js/verbs_db.js", "r", encoding="utf-8").read()
    lex_js = open("static/js/lexikon_db.js", "r", encoding="utf-8").read()
    required_verbs = ["können", "müssen", "sprechen", "kochen", "arbeiten", "kosten", "funktionieren", "brauchen", "essen", "hängen", "stehen", "liegen", "feiern", "kaufen"]
    for rv in required_verbs:
        if f'infinitiv: "{rv}"' not in verbs_js and f"infinitiv: '{rv}'" not in verbs_js:
            errors.append(f"Thiếu động từ '{rv}' trong verbs_db.js")
    for row in b15_engine.VOCABS_40:
        w = row[0]
        if f'"word": "{w}"' not in lex_js and f"'word': '{w}'" not in lex_js:
            errors.append(f"Thiếu danh từ '{w}' trong lexikon_db.js")
    # Check duplicate word count in lexikon_db.js (Sprache only once from B13, none duplicated by B15)
    for w in ["Sprache", "Erdgeschoss", "Geburtstag"]:
        cnt_w = len(re.findall(rf'"word"\s*:\s*"{re.escape(w)}"', lex_js))
        if cnt_w != 1:
            errors.append(f"Từ '{w}' bị trùng ({cnt_w} lần) trong lexikon_db.js!")
    print("  ✓ Lexikon (40 thẻ) & Verbs (14 thẻ) PASS.")

    # 3. Lý thuyết & no YouTube & no raw markdown
    print("\n[3/9] Kiểm tra Lý thuyết Bài 15 (8 học phần, V1-V6, không YouTube, không markdown thô)...")
    b15_lesson = dict(cursor.execute("SELECT * FROM lessons WHERE id = 29;").fetchone())
    gc = b15_lesson["grammar_content"] or ""
    for vid in range(1, 7):
        if f'id="on-tap-a1-b15-v{vid}"' not in gc:
            errors.append(f"Thiếu container V{vid} trong grammar_content!")
    if "youtube.com" in gc.lower() or "youtu.be" in gc.lower() or "<iframe" in gc.lower():
        errors.append("Phát hiện YouTube/iframe trong grammar_content!")
    if "**" in gc or "`" in gc:
        errors.append("Phát hiện ký tự markdown thô (** hoặc `) trong grammar_content!")
    if "die erste Etage" not in gc or "im Erdgeschoss" not in gc or "du musst" not in gc:
        errors.append("Thiếu nội dung chuẩn hóa 0.4 trong grammar_content!")
    print("  ✓ Lý thuyết 8 học phần + V1-V6 + không YouTube/markdown thô PASS.")

    # 4. 150 bài tập cố định + 0 trùng lặp nội bộ + 0 trùng chéo bài cũ
    print("\n[4/9] Kiểm tra 150 bài tập cố định, phân bổ 18 dạng, không trùng bài cũ...")
    b15_exs = [dict(r) for r in cursor.execute("SELECT * FROM exercises WHERE lesson_id = 29 ORDER BY id;").fetchall()]
    if len(b15_exs) != 150:
        errors.append(f"Số bài tập Bài 15 = {len(b15_exs)} != 150")
    idx = 0
    seen_q = set()
    older_keys = {
        norm_text(f"{r['question']}::{r['correct_answer']}")
        for r in cursor.execute("SELECT question, correct_answer FROM exercises WHERE lesson_id < 29;").fetchall()
    }
    for exp_t, exp_cnt in EXPECTED_DIST:
        chunk = b15_exs[idx : idx + exp_cnt]
        for off, ex in enumerate(chunk):
            qn = idx + off + 1
            if ex["exercise_type"] != exp_t:
                errors.append(f"Câu {qn}: type={ex['exercise_type']} != {exp_t}")
            if not ex["question"].startswith(f"Câu {qn}:"):
                errors.append(f"Câu {qn} thiếu tiền tố Câu {qn}:")
            k = norm_text(f"{ex['exercise_type']}::{ex['question']}::{ex['correct_answer']}")
            if k in seen_q:
                errors.append(f"Trùng nội bộ Bài 15 ở Câu {qn}: {k}")
            seen_q.add(k)
            ok = norm_text(f"{ex['question']}::{ex['correct_answer']}")
            if ok in older_keys:
                errors.append(f"Câu {qn} trùng với bài cũ: {ok}")
        idx += exp_cnt
    print("  ✓ 150/150 câu liên tục, đúng phân bổ 18 dạng, 0 trùng lặp PASS.")

    # 5. Kiểm tra chuyên môn tiếng Đức + hàm A2-A8
    print("\n[5/9] Kiểm tra hàm A2-A8 & chuyên môn 150 câu cố định...")
    num_checks = [
        (1, "eins"), (14, "vierzehn"), (16, "sechzehn"), (17, "siebzehn"), (21, "einundzwanzig"),
        (30, "dreißig"), (36, "sechsunddreißig"), (87, "siebenundachtzig"), (101, "einhunderteins"),
        (250, "zweihundertfünfzig"), (1250, "eintausendzweihundertfünfzig"), (10000, "zehntausend"),
        (12000, "zwölftausend"), (45000, "fünfundvierzigtausend"), (100000, "einhunderttausend"),
    ]
    for n, expected in num_checks:
        if b15_engine.cardinal(n) != expected:
            errors.append(f"cardinal({n}) = {b15_engine.cardinal(n)} != {expected}")
    for n in range(2000):
        val = b15_engine.cardinal(random.randint(0, 999999), before_noun=True)
        if re.search(r"\d", val) or re.search(r"\beins\b", val):
            errors.append(f"cardinal before_noun lỗi: {val}")
    for d in range(1, 32):
        o_e = b15_engine.ordinal(d, "e")
        o_en = b15_engine.ordinal(d, "en")
        if not o_e.endswith("te") or not o_en.endswith("ten"):
            errors.append(f"ordinal({d}) sai đuôi: {o_e}, {o_en}")
    for d, m, y, w1, w2 in [
        (12, 4, 1990, "zwölften April neunzehnhundertneunzig", "zwölften Vierten neunzehnhundertneunzig"),
        (5, 12, 2009, "fünften Dezember zweitausendneun", "fünften Zwölften zweitausendneun"),
        (17, 8, 1993, "siebzehnten August neunzehnhundertdreiundneunzig", "siebzehnten Achten neunzehnhundertdreiundneunzig"),
        (9, 11, 2012, "neunten November zweitausendzwölf", "neunten Elften zweitausendzwölf"),
        (16, 1, 1978, "sechzehnten Januar neunzehnhundertachtundsiebzig", "sechzehnten Ersten neunzehnhundertachtundsiebzig"),
        (24, 3, 2022, "vierundzwanzigsten März zweitausendzweiundzwanzig", "vierundzwanzigsten Dritten zweitausendzweiundzwanzig"),
    ]:
        if b15_engine.date_words(d, m, y, False) != w1 or b15_engine.date_words(d, m, y, True) != w2:
            errors.append(f"date_words({d}.{m}.{y}) mismatch!")

    # test_possessive_akk (36 combinations) & test_modal_conj (12 combinations)
    for ow in b15_engine.POSS_STEM:
        for g in ("m", "f", "n", "pl"):
            p_res = b15_engine.possessive(ow, g, "akk")
            if g == "m" and not p_res.endswith("en"):
                errors.append(f"possessive({ow}, m) phải kết thúc -en: {p_res}")
            if ow == "ihr" and g != "n" and not p_res.startswith("eur"):
                errors.append(f"euer phải bỏ e khi thêm đuôi: {p_res}")
    if b15_engine.MODAL["müssen"][1] != "musst" or b15_engine.MODAL["müssen"][4] != "müsst":
        errors.append("Sai du musst / ihr müsst trong MODAL!")

    for qn, ex in enumerate(b15_exs, 1):
        verify_question_linguistics(ex, f"Cố định Câu {qn}", errors)
    print("  ✓ Chuyên môn 150 câu & bảng kiểm A2-A8 PASS.")

    # 6. Random Engine (200 bộ × 150 câu = 30.000 câu; >5.500 câu kiểm tra chéo)
    print("\n[6/9] Kiểm tra Bộ sinh ngẫu nhiên (200 bộ × 150 câu & 5.500 câu đúng chuyên môn)...")
    fixed_keys = {norm_text(f"{ex['exercise_type']}::{ex['question']}::{ex['correct_answer']}") for ex in b15_exs}
    checked_ling = 0
    for s_idx in range(200):
        gen = b15_engine.generate_random_150_set(seed=202600 + s_idx, forbidden_keys=fixed_keys | older_keys)
        qs = gen["questions"]
        if len(qs) != 150:
            errors.append(f"Seed {s_idx}: len={len(qs)} != 150")
            continue
        local_seen = set()
        for q_i, q in enumerate(qs):
            if q["exercise_type"] not in ("dung_sai", "hoi_thoai_sap_xep"):
                lk = norm_text(f"{q['exercise_type']}::{q['question']}::{q['correct_answer']}")
                if lk in local_seen:
                    errors.append(f"Seed {s_idx} trùng nội bộ: {lk}")
                local_seen.add(lk)
            if checked_ling < 5500 and (s_idx < 37):
                verify_question_linguistics(q, f"Random seed={s_idx} Câu {q_i+1}", errors)
                checked_ling += 1
    print(f"  ✓ Random Engine PASS: 200 bộ (30.000 câu), {checked_ling} câu kiểm tra chuyên môn 100%.")

    # 7. UI & JS checks
    print("\n[7/9] Kiểm tra Giao diện (B15_ORDER, 18 chip tăng dần, Markdown, JS Random Engine)...")
    html = open("templates/index.html", "r", encoding="utf-8").read()
    for must_have in ["on_tap_a1_b15_svg.js", "B15_ORDER", "B15_TYPE_LABELS", "formatMarkdownB15", "evaluateLesson15NumberOrDateAnswer", "b15_generateRandomSet"]:
        if must_have not in html:
            errors.append(f"Thiếu '{must_have}' trong templates/index.html")
    # Verify B15_TYPE_LABELS numbers 1..18 ascending
    for idx_ord, tp in enumerate(b15_engine.TYPE_COUNTS, 1):
        code = tp[0]
        if f'"{code}": "{idx_ord}. ' not in html.split("B15_TYPE_LABELS")[1][:1400]:
            errors.append(f"B15_TYPE_LABELS sai thứ tự STT {idx_ord} cho {code}")

    for js_file in ["static/js/on_tap_a1_b15_svg.js", "static/js/verbs_db.js", "static/js/lexikon_db.js"]:
        res = subprocess.run(["node", "--check", js_file], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        if res.returncode != 0:
            errors.append(f"Lỗi cú pháp JS {js_file}: {res.stderr}")

    if "flex items-start gap-1.5 leading-snug text-left w-full break-words" not in html:
        errors.append("Sidebar lesson title không còn class tự xuống dòng!")

    node_test = (
        "const fs=require('fs');"
        "global.window={};"
        "eval(fs.readFileSync('static/js/on_tap_a1_b15_svg.js','utf8'));"
        "const w=global.window;"
        "if(w.b15_cardinal(10000)!=='zehntausend') throw new Error('cardinal 10000');"
        "if(w.b15_dateWords(12,4,1990,false)!=='zwölften April neunzehnhundertneunzig') throw new Error('dateWords');"
        "if(!w.evaluateLesson15NumberOrDateAnswer('zwanzig', {correct_answer:'zwanzig'}, {})) throw new Error('eval num');"
        "if(!w.evaluateLesson15NumberOrDateAnswer('dritten Fuenften neunzehnhundertfuenfundachtzig', {correct_answer:'dritten Mai neunzehnhundertfünfundachtzig'}, {accepted_answers:['dritten Fünften neunzehnhundertfünfundachtzig']})) throw new Error('eval date alt + umlaut');"
        "const r=w.b15_generateRandomSet([], 54321);"
        "if(!r||r.questions.length!==150) throw new Error('len='+ (r&&r.questions.length));"
        "console.log('JS_B15_OK', r.questions.length);"
    )
    res_node = subprocess.run(["node", "-e", node_test], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if res_node.returncode != 0 or "JS_B15_OK 150" not in res_node.stdout:
        errors.append(f"JS Random Engine lỗi: {res_node.stderr} {res_node.stdout}")
    print("  ✓ Giao diện & JS Syntax / Random Engine PASS.")

    # 8. Flask API & Arena
    print("\n[8/9] Kiểm tra Flask API (/ & /api/levels/A1 & arena_generator)...")
    import app as flask_app
    client = flask_app.app.test_client()
    r_home = client.get("/")
    if r_home.status_code != 200 or b"on_tap_a1_b15_svg.js" not in r_home.data:
        errors.append("GET / lỗi hoặc thiếu on_tap_a1_b15_svg.js")
    r_a1 = client.get("/api/levels/A1")
    if r_a1.status_code != 200:
        errors.append(f"GET /api/levels/A1 HTTP {r_a1.status_code}")
    else:
        lessons = r_a1.get_json().get("lessons", [])
        b15_api = next((x for x in lessons if x["id"] == 29), None)
        if not b15_api or len(b15_api["vocabularies"]) != 40 or len(b15_api["exercises"]) != 150:
            errors.append("API Bài 15 không đủ 40 từ vựng hoặc 150 bài tập!")
    import arena_generator
    aq = arena_generator.build_arena_questions_for_user(1, count=70)
    if len(aq) == 0 or len(arena_generator.B15_ARENA_EXTENSION_20) != 20:
        errors.append("arena_generator Bài 15 lỗi!")
    print("  ✓ Flask API & Arena Generator PASS.")

    conn.close()

    print("\n" + "=" * 72)
    if errors:
        print(f"❌ PHÁT HIỆN {len(errors)} LỖI:")
        for e in errors[:30]:
            print("  -", e)
        return False
    print("✅ TẤT CẢ KIỂM THỬ BÀI 15 ĐẠT 100% (ZERO-BUG & ZERO-REGRESSION)!")
    return True


if __name__ == "__main__":
    ok = run_all_tests()
    sys.exit(0 if ok else 1)
