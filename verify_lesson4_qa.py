# -*- coding: utf-8 -*-
"""
Kiểm thử toàn diện & QA Zero-Bug cho Phần Bài tập Bài 4 — "MENSCHEN UND HÄUSER"
(125 câu hỏi độc nhất · 16 dạng · Bộ sinh đề ngẫu nhiên E1–E3 · Zero-Regression Check)
Chạy: python3 verify_lesson4_qa.py
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import sqlite3
import subprocess
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from database import get_connection
from lessons.a1 import b4_engine
from lessons.a1.seed_a1_b4 import build_b4_grammar_html, build_b4_vocabs

EXPECTED_DIST = b4_engine.EXPECTED_DIST_B4

VIET_CHAR_RE = re.compile(
    r"[àáạảãâầấậẩẫăằắặẳẵèéẹẻẽêềếệểễìíịỉĩòóọỏõôồốộổỗơờớợởỡùúụủũưừứựửữỳýỵỷỹđ]",
    re.IGNORECASE,
)
EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]")

MASC_NOUNS_SET = {w for w, v in b4_engine.ALL_B4_SINGULAR_NOUNS.items() if v[0] == "der"}


def norm_text(s: str) -> str:
    s = str(s or "").lower().strip()
    s = re.sub(r"^câu\s+\d+\s*:\s*", "", s)
    s = s.replace("ä", "ae").replace("ö", "oe").replace("ü", "ue").replace("ß", "ss")
    s = re.sub(r"[„“\"'‚‘*`.,!?;:\[\]\-\s]+", " ", s).strip()
    return s


def norm_compact(s: str) -> str:
    return re.sub(r"\s+", "", norm_text(s))


def render_md_like_ui(text: str) -> str:
    s = str(text or "")
    s = re.sub(r"\*\*([^*]+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"`([^`]+?)`", r"<code>\1</code>", s)
    s = re.sub(r"(^|\s)\*([A-Za-zÄÖÜäöüß][^*\n]*?[A-Za-zÄÖÜäöüß.?!])\*([.,;:!?\s]|$)", r"\1<em>\2</em>\3", s)
    return s


def check_tts_clean(speak_text: str, ctx: str, errors: list[str]) -> None:
    st = str(speak_text or "").strip()
    if not st:
        errors.append(f"TTS rỗng ở {ctx}")
        return
    if re.search(r"[_→↔€°\[\]/:]", st):
        errors.append(f"TTS chứa ký tự cấm ở {ctx}: {st!r}")
    if re.search(r"\((?:Pl\.|du|ihr|Sie)\)", st):
        errors.append(f"TTS chứa ghi chú trong ngoặc ở {ctx}: {st!r}")
    if re.search(r"\d", st):
        errors.append(f"TTS chứa chữ số chưa chuyển sang chữ ở {ctx}: {st!r}")
    if EMOJI_RE.search(st):
        errors.append(f"TTS chứa emoji ở {ctx}: {st!r}")
    st_no_cafe = re.sub(r"\bCafés?\b", "Cafe", st)
    if VIET_CHAR_RE.search(st_no_cafe):
        errors.append(f"TTS chứa ký tự tiếng Việt ở {ctx}: {st!r}")


def check_grammar_on_sentence(de_sent: str, ctx: str, errors: list[str]) -> None:
    s = str(de_sent or "")
    # 1. Không bao giờ có dạng sai euere / eueren trong câu đúng hoặc audio_text
    if re.search(r"\b(?:euere|eueren)\b", s, re.IGNORECASE):
        errors.append(f"Ngữ pháp sai (euere/eueren) ở {ctx}: {s!r}")
    # 2. Sau động từ sein (ist / war) không bao giờ đi với einen / keinen
    if re.search(r"\b(?:Das|Es|Hier)\s+ist\s+(?:einen|keinen)\b", s):
        errors.append(f"Ngữ pháp sai (sein + einen/keinen) ở {ctx}: {s!r}")
    # 3. Sau es gibt không bao giờ dùng 'ein <Danh từ giống đực>'
    for m in re.finditer(r"\bgibt\s+es\s+ein\s+([A-ZÄÖÜ][a-zäöüß]+)\b", s):
        noun = m.group(1)
        if noun in MASC_NOUNS_SET:
            errors.append(f"Ngữ pháp sai (gibt es ein {noun}) ở {ctx}: {s!r}")
    # 4. Không có kiến thức lạc bài (hatten / Schlüssel)
    if re.search(r"\b(?:hatten|hattest|hattet|Schlüssel)\b", s):
        errors.append(f"Từ/ngữ pháp lạc bài ở {ctx}: {s!r}")


def verify_question(ex: dict, ctx: str, errors: list[str]) -> None:
    ex_type = ex["exercise_type"]
    q = str(ex["question"] or "").strip()
    ans = str(ex["correct_answer"] or "").strip()
    exp = str(ex["explanation"] or "").strip()
    extra = ex["extra_data"] if isinstance(ex["extra_data"], dict) else json.loads(ex["extra_data"] or "{}")

    # 1. Kiểm tra không trống đề bài (fix triệt để bug mất đề ở bản cũ)
    body_after_num = re.sub(r"^Câu\s+\d+\s*:\s*", "", q).strip()
    if len(body_after_num) < 12:
        errors.append(f"{ctx}: Đề bài quá ngắn hoặc bị trống: {q!r}")
    if ex_type not in ("nghe_dien", "phan_loai_cach") and body_after_num.endswith(":"):
        errors.append(f"{ctx}: Đề bài kết thúc cụt bằng dấu ':' (nghi mất câu gốc): {q!r}")
    if re.search(r"\b(?:hatten|Schlüssel)\b", q) or re.search(r"\b(?:hatten|Schlüssel)\b", ans):
        errors.append(f"{ctx}: Chứa kiến thức lạc bài (hatten/Schlüssel): {q!r} / {ans!r}")

    # 1b. Chuẩn hóa dấu ngoặc kép tiêu chuẩn "..." (tuyệt đối không còn „ / “ / ” trong Bài tập Bài 4)
    raw_blob = json.dumps(
        [q, ans, exp, ex.get("options") if "options" in ex else ex.get("options_json"), extra],
        ensure_ascii=False,
    )
    if re.search(r"[„“”]", raw_blob):
        errors.append(f"{ctx}: Còn chứa dấu ngoặc kép kiểu Đức („ / “ / ”): {raw_blob[:120]!r}")

    # 2. Dịch nghĩa & Giải thích
    trans = str(extra.get("translation") or "").strip()
    if not trans:
        errors.append(f"{ctx}: Thiếu translation!")
    if not exp:
        errors.append(f"{ctx}: Thiếu explanation!")

    for label, txt in [("question", q), ("explanation", exp)]:
        rendered = render_md_like_ui(txt)
        if "**" in rendered or "`" in rendered or (label == "explanation" and "<em>" in rendered):
            errors.append(f"{ctx} ({label}): Còn ký tự markdown thô hoặc thẻ nghiêng chưa chuyển sang inline-code: {rendered!r}")

    # 2b. Kiểm tra quy chuẩn tô nền đen (inline code `...`) trong phần Giải thích
    if "`" not in exp and ex_type not in ("hoi_thoai_sap_xep", "dich_cau_dv"):
        errors.append(f"{ctx}: Giải thích thiếu tô nền đen (`...`) cho từ khóa tiếng Đức: {exp!r}")
    for c_span in re.findall(r"`([^`]+)`", exp):
        if any(arr in c_span for arr in ("→", "↔", "->")):
            errors.append(f"{ctx}: Dấu mũi tên bị dính vào trong ô nền đen `{c_span}`: {exp!r}")
        if VIET_CHAR_RE.search(re.sub(r"\bCafés?\b", "Cafe", c_span)):
            errors.append(f"{ctx}: Tiếng Việt nằm nhầm trong ô nền đen tiếng Đức `{c_span}`: {exp!r}")
    for b_span in re.findall(r"\*\*([^*]+)\*\*", exp):
        if b_span not in ("1 → 2 → 3 → 4", "ga-ra") and not VIET_CHAR_RE.search(b_span):
            errors.append(f"{ctx}: Từ khóa tiếng Đức chỉ in đậm mà thiếu nền đen (**{b_span}**): {exp!r}")

    # 3. Không lộ đáp án trong đề bài
    for m_ex in re.finditer(r"\(ví dụ:\s*([^)]+)\)", q, re.IGNORECASE):
        if norm_text(m_ex.group(1)) == norm_text(ans):
            errors.append(f"{ctx}: Lộ đáp án trong ví dụ đề bài: {m_ex.group(1)!r}")

    # 4. Giải thích luôn chứa đáp án
    exp_norm = norm_text(exp)
    exp_compact = norm_compact(exp)
    if ex_type == "noi_o":
        pairs = extra.get("noi_o_pairs", [])
        if len(pairs) != 4:
            errors.append(f"{ctx} (noi_o): Phải có đúng 4 cặp, hiện có {len(pairs)}")
        for p in pairs:
            rn = norm_text(p["right"])
            if rn and rn not in exp_norm:
                errors.append(f"{ctx} (noi_o): Giải thích thiếu {p['right']!r}")
    elif ex_type == "phan_loai_giong":
        items = extra.get("items", [])
        if len(items) != 6:
            errors.append(f"{ctx} (phan_loai_giong): Bài 4 yêu cầu 6 danh từ/câu, hiện có {len(items)}")
        for it in items:
            w = it["word"]
            art = it["article"]
            if b4_engine.ALL_B4_SINGULAR_NOUNS.get(w, (None,))[0] != art:
                errors.append(f"{ctx} (phan_loai_giong): Sai giống của {w}: {art}")
            if norm_text(f"{art} {w}") not in exp_norm:
                errors.append(f"{ctx} (phan_loai_giong): Giải thích thiếu '{art} {w}'")
    elif ex_type == "dien_tao_cau":
        parts = [norm_text(p) for p in re.split(r"[,/|]+", ans) if norm_text(p)]
        if len(parts) != 2:
            errors.append(f"{ctx} (dien_tao_cau): Đáp án phải gồm 2 từ, hiện có {ans!r}")
        if parts == ["das", "neu"]:
            errors.append(f"{ctx} (dien_tao_cau): Đáp án trùng với ví dụ hướng dẫn (das, neu)!")
        for p in parts:
            if p not in exp_norm:
                errors.append(f"{ctx} (dien_tao_cau): Giải thích thiếu thành phần {p!r}")
    elif ex_type == "phan_loai_cach":
        if extra.get("case_pair") != "NomAkk":
            errors.append(f"{ctx} (phan_loai_cach): Thiếu case_pair='NomAkk'")
        items = extra.get("items", [])
        if len(items) != 4:
            errors.append(f"{ctx} (phan_loai_cach): Phải có 4 mệnh đề, hiện có {len(items)}")
        for it in items:
            if it.get("case") not in ("Nominativ", "Akkusativ"):
                errors.append(f"{ctx} (phan_loai_cach): Cột cách không hợp lệ {it.get('case')!r}")
            check_grammar_on_sentence(it.get("sentence", ""), f"{ctx} clause", errors)
        if "nominativ" not in exp_norm or "akkusativ" not in exp_norm:
            errors.append(f"{ctx} (phan_loai_cach): Giải thích thiếu Nominativ/Akkusativ")
    else:
        primary_ans = ans.split(" / ")[0].strip()
        if norm_text(primary_ans) not in exp_norm and norm_compact(primary_ans) not in exp_compact:
            errors.append(f"{ctx}: Giải thích không chứa đáp án ({primary_ans!r}) -> {exp!r}")

    # 5. Kiểm tra TTS sạch & Ngữ pháp câu tiếng Đức
    if ex_type == "nghe_dien":
        fs = extra.get("full_sentence") or ""
        at = extra.get("audio_text") or ""
        if "___" in fs or "___" in at:
            errors.append(f"{ctx} (nghe_dien): Voice chứa '___'")
        check_tts_clean(at or fs, f"{ctx} audio_text", errors)
        check_grammar_on_sentence(at or fs, f"{ctx} audio_text", errors)
    elif ex_type == "hoi_thoai_sap_xep":
        lines = extra.get("lines", [])
        if len(lines) != 4:
            errors.append(f"{ctx} (hoi_thoai_sap_xep): Phải có 4 lượt lời, hiện có {len(lines)}")
        for l_idx, ln in enumerate(lines, start=1):
            spk = ln.get("speak") or ln.get("text") or ln.get("de") or ""
            check_tts_clean(spk, f"{ctx} line {l_idx}", errors)
            check_grammar_on_sentence(spk, f"{ctx} line {l_idx}", errors)
            if not str(ln.get("vi") or "").strip():
                errors.append(f"{ctx} line {l_idx}: Thiếu bản dịch tiếng Việt")
        check_tts_clean(extra.get("audio_text", ""), f"{ctx} full audio_text", errors)
    elif ex_type == "dung_sai":
        rt = str(extra.get("reading_text") or "")
        if "Liebe Claudia," in rt:
            if "Liebe Claudia,\nwir haben" not in rt:
                errors.append(f"{ctx}: Sau 'Liebe Claudia,' phải viết thường 'wir haben'")
            if "Viele Grüße," in rt:
                errors.append(f"{ctx}: Không đặt dấu phẩy sau 'Viele Grüße'")
        check_tts_clean(extra.get("audio_text", ""), f"{ctx} reading audio_text", errors)
        check_grammar_on_sentence(extra.get("audio_text", ""), f"{ctx} reading audio_text", errors)
    else:
        if ex_type not in ("noi_o", "phan_loai_giong", "phan_loai_cach"):
            check_tts_clean(extra.get("audio_text", ""), f"{ctx} audio_text", errors)
            check_grammar_on_sentence(extra.get("audio_text", ""), f"{ctx} audio_text", errors)


def test_grammar_tables(errors: list[str]) -> None:
    expected_nom = {
        "ich": ("mein", "meine", "mein", "meine"),
        "du":  ("dein", "deine", "dein", "deine"),
        "er":  ("sein", "seine", "sein", "seine"),
        "sie": ("ihr",  "ihre",  "ihr",  "ihre"),
        "wir": ("unser", "unsere", "unser", "unsere"),
        "ihr": ("euer", "eure",  "euer", "eure"),
        "Sie": ("Ihr",  "Ihre",  "Ihr",  "Ihre"),
    }
    expected_akk_m = {
        "ich": "meinen", "du": "deinen", "er": "seinen",
        "sie": "ihren", "wir": "unseren", "ihr": "euren", "Sie": "Ihren",
    }
    if b4_engine.POSSESSIV_NOM != expected_nom:
        errors.append("POSSESSIV_NOM không khớp bảng chuẩn mục 3.2")
    if b4_engine.POSSESSIV_AKK_MASK != expected_akk_m:
        errors.append("POSSESSIV_AKK_MASK không khớp bảng chuẩn mục 3.2")
    if len(b4_engine.B4_NOUNS) != 26:
        errors.append(f"B4_NOUNS phải có 26 danh từ chuẩn mục 3.2, hiện có {len(b4_engine.B4_NOUNS)}")
    if b4_engine.possessiv_form("ihr", "die", "Nom") != "eure" or b4_engine.possessiv_form("ihr", "der", "Akk") != "euren":
        errors.append("Quy tắc rụng 'e' của ngôi ihr (eure / euren) bị sai")


def main() -> int:
    os.chdir(BASE_DIR)
    errors: list[str] = []

    # =========================================================================
    # 4.1. ZERO-REGRESSION CHECK (SHA-256 BÀI CŨ & LÝ THUYẾT + TỪ VỰNG BÀI 4)
    # =========================================================================
    reg_errors: list[str] = []
    if not os.path.exists("baseline_hashes_b4.json"):
        reg_errors.append("Thiếu baseline_hashes_b4.json")
    else:
        baseline = json.load(open("baseline_hashes_b4.json", "r", encoding="utf-8"))
        for fp, expected_sha in baseline.get("files", {}).items():
            if not os.path.exists(fp):
                reg_errors.append(f"Mất file cũ: {fp}")
                continue
            cur_sha = hashlib.sha256(open(fp, "rb").read()).hexdigest()
            if cur_sha != expected_sha:
                reg_errors.append(f"Regression SHA-256 ở file ngoài phạm vi: {fp}")

        cur_b4_theory_sha = hashlib.sha256(build_b4_grammar_html().encode("utf-8")).hexdigest()
        cur_b4_vocabs_sha = hashlib.sha256(json.dumps(build_b4_vocabs(18), ensure_ascii=False).encode("utf-8")).hexdigest()
        if cur_b4_theory_sha != baseline.get("b4_theory_html_sha256"):
            reg_errors.append("Lý thuyết Bài 4 (build_b4_grammar_html) bị thay đổi SHA-256!")
        if cur_b4_vocabs_sha != baseline.get("b4_vocabs_sha256"):
            reg_errors.append("Từ vựng Bài 4 (build_b4_vocabs) bị thay đổi SHA-256!")

        raw_conn = sqlite3.connect("deutsch_meister.db")
        raw_cur = raw_conn.cursor()
        cur_levels_sha = hashlib.sha256(json.dumps(raw_cur.execute("SELECT * FROM levels ORDER BY id").fetchall(), ensure_ascii=False).encode("utf-8")).hexdigest()
        cur_lessons_sha = hashlib.sha256(json.dumps(raw_cur.execute("SELECT * FROM lessons ORDER BY id").fetchall(), ensure_ascii=False).encode("utf-8")).hexdigest()
        cur_vocabs_sha = hashlib.sha256(json.dumps(raw_cur.execute("SELECT lesson_id, german_word, article, vietnamese_meaning, example_sentence FROM vocabularies ORDER BY lesson_id, id").fetchall(), ensure_ascii=False).encode("utf-8")).hexdigest()
        cur_other_ex_sha = hashlib.sha256(json.dumps(raw_cur.execute("SELECT lesson_id, exercise_type, question, options_json, correct_answer, explanation, exp_reward, extra_data FROM exercises WHERE lesson_id != 18 ORDER BY id").fetchall(), ensure_ascii=False).encode("utf-8")).hexdigest()
        cur_b5_to_b18_ex_sha = hashlib.sha256(json.dumps(raw_cur.execute("SELECT lesson_id, exercise_type, question, options_json, correct_answer, explanation, exp_reward, extra_data FROM exercises WHERE lesson_id >= 19 ORDER BY id").fetchall(), ensure_ascii=False).encode("utf-8")).hexdigest()
        b1_to_b3_exps = raw_cur.execute("SELECT lesson_id, question, explanation FROM exercises WHERE lesson_id IN (14, 15, 16, 17) ORDER BY lesson_id, id").fetchall()
        raw_conn.close()

        if cur_levels_sha != baseline.get("db_levels_sha256"):
            reg_errors.append("Bảng levels trong DB bị thay đổi!")
        if cur_lessons_sha != baseline.get("db_all_lessons_sha256"):
            reg_errors.append("Bảng lessons (bao gồm Lý thuyết Bài 4 & các bài 1–18) bị thay đổi!")
        if cur_vocabs_sha != baseline.get("db_all_vocabularies_sha256"):
            reg_errors.append("Bảng vocabularies (bao gồm 59 từ vựng Bài 4 & các bài 1–18) bị thay đổi!")
        if cur_other_ex_sha != baseline.get("db_other_exercises_sha256"):
            reg_errors.append("Bài tập của các bài học khác (lesson_id != 18) bị thay đổi!")
        if baseline.get("db_b5_to_b18_exercises_sha256") and cur_b5_to_b18_ex_sha != baseline.get("db_b5_to_b18_exercises_sha256"):
            reg_errors.append("Bài tập từ Bài 5 trở đi (lesson_id >= 19) bị thay đổi!")
        for lid_chk, q_chk, exp_chk in b1_to_b3_exps:
            exp_s = str(exp_chk or "")
            rendered_s = render_md_like_ui(exp_s)
            if "`" not in exp_s or "`" in rendered_s or "**" in rendered_s:
                errors.append(f"L{lid_chk} ({q_chk[:18]}): Lỗi cú pháp backtick trong explanation: {exp_s!r}")
            for c_sp in re.findall(r"`([^`]+)`", exp_s):
                if any(ar in c_sp for ar in ("→", "↔", "->")):
                    errors.append(f"L{lid_chk} ({q_chk[:18]}): Dính mũi tên trong ô nền đen `{c_sp}`: {exp_s!r}")
                if VIET_CHAR_RE.search(re.sub(r"\bCafés?\b", "Cafe", c_sp)):
                    errors.append(f"L{lid_chk} ({q_chk[:18]}): Tiếng Việt nằm trong ô nền đen `{c_sp}`: {exp_s!r}")

    if os.path.isdir(os.path.join(BASE_DIR, ".git")):
        diff_shared = subprocess.check_output(
            ["git", "diff", "HEAD", "--numstat", "--", "static/js/verbs_db.js", "static/js/lexikon_db.js", "arena_generator.py"],
            cwd=BASE_DIR,
            text=True,
        ).strip()
        if diff_shared:
            reg_errors.append(f"File dùng chung bị chỉnh sửa: {diff_shared}")

    errors.extend(reg_errors)

    # =========================================================================
    # 4.2. KIỂM TRA 125 CÂU CỐ ĐỊNH, NGỮ PHÁP, TTS, HƯỚNG DẪN & TRÙNG LẶP
    # =========================================================================
    test_grammar_tables(errors)

    conn = get_connection()
    cursor = conn.cursor()

    b4_exs = [dict(r) for r in cursor.execute("SELECT * FROM exercises WHERE lesson_id = 18 ORDER BY id;").fetchall()]
    old_pairs = {
        (norm_text(r["question"]), norm_text(r["correct_answer"]))
        for r in cursor.execute("SELECT question, correct_answer FROM exercises WHERE lesson_id != 18;").fetchall()
    }
    conn.close()

    dist_errors: list[str] = []
    empty_errors: list[str] = []
    dup_errors: list[str] = []
    qa_item_errors: list[str] = []

    if len(b4_exs) != 125:
        dist_errors.append(f"Số câu Bài 4 = {len(b4_exs)} != 125")

    dist_counts = {t: 0 for t, _ in EXPECTED_DIST}
    seen_fixed: set[tuple[str, str]] = set()
    plg_all_30_nouns: list[str] = []

    for idx, ex in enumerate(b4_exs, start=1):
        q_str = ex["question"] or ""
        if not q_str.startswith(f"Câu {idx}:"):
            dist_errors.append(f"Sai mã số thứ tự ở vị trí {idx}: {q_str[:35]!r}")
        et = ex["exercise_type"]
        if et in dist_counts:
            dist_counts[et] += 1
        else:
            dist_errors.append(f"Mã dạng lạ không thuộc 16 dạng Bài 4: {et}")

        k = (norm_text(q_str), norm_text(ex["correct_answer"]))
        if k in seen_fixed:
            dup_errors.add(k) if hasattr(dup_errors, "add") else dup_errors.append(f"Trùng nội bộ Bài 4 ở Câu {idx}: {k}")
        seen_fixed.add(k)
        if k in old_pairs:
            dup_errors.append(f"Trùng câu với bài học khác ở Câu {idx}: {k}")

        before_len = len(qa_item_errors)
        verify_question(ex, f"Fixed Q{idx}", qa_item_errors)
        for new_e in qa_item_errors[before_len:]:
            if "Đề bài quá ngắn" in new_e or "kết thúc cụt" in new_e:
                empty_errors.append(new_e)

        if et == "phan_loai_giong":
            ext_d = json.loads(ex["extra_data"] or "{}")
            plg_all_30_nouns.extend(it["word"] for it in ext_d.get("items", []))
        elif et == "phan_loai_cach":
            pat_c = "".join(p.strip()[0] for p in ex["correct_answer"].split(",") if p.strip())
            if pat_c in ("NANA", "ANAN"):
                qa_item_errors.append(f"Fixed Q{idx} (phan_loai_cach): Lặp khuôn xen kẽ {pat_c} dễ đoán mò!")
            if "a) **" in q_str:
                qa_item_errors.append(f"Fixed Q{idx} (phan_loai_cach): Tiêu đề còn in lặp nguyên văn 4 câu a)..d)!")
        if idx == 51 and ("euer" in q_str.lower() or "euren" in q_str.lower()):
            qa_item_errors.append(f"Fixed Q51: Lộ đáp án euer/euren trong đề bài: {q_str!r}")
        if idx == 28 and not json.loads(ex["extra_data"] or "{}").get("strict_case"):
            qa_item_errors.append("Fixed Q28: Thiếu cờ strict_case để bắt buộc viết hoa 'Ihr'!")

    if list(dist_counts.items()) != EXPECTED_DIST:
        dist_errors.append(f"Phân bổ 16 dạng sai: {list(dist_counts.items())} != {EXPECTED_DIST}")

    if len(plg_all_30_nouns) != 30 or len(set(plg_all_30_nouns)) != 30:
        qa_item_errors.append(f"Nhóm 11 (phan_loai_giong) phải phủ đúng 30 danh từ độc nhất, hiện có {len(set(plg_all_30_nouns))}/30")

    errors.extend(dist_errors)
    errors.extend(empty_errors)
    errors.extend(dup_errors)
    errors.extend(qa_item_errors)

    # =========================================================================
    # KIỂM TRA BỘ SINH NGẪU NHIÊN PYTHON (100 BỘ × 125 CÂU = 12.500 CÂU)
    # =========================================================================
    rand_errors: list[str] = []
    for seed in range(1, 101):
        r125 = b4_engine.generate_random_125_b4(seed, old_pairs | seen_fixed)
        if len(r125) != 125:
            rand_errors.append(f"Random seed {seed}: số câu = {len(r125)} != 125")
            break
        r_dist = {t: 0 for t, _ in EXPECTED_DIST}
        r_seen: set[tuple[str, str]] = set()
        for q_i, rex in enumerate(r125, start=1):
            r_dist[rex["exercise_type"]] += 1
            rk = (norm_text(rex["question"]), norm_text(rex["correct_answer"]))
            if rk in r_seen:
                rand_errors.append(f"Random seed {seed} Q{q_i} trùng nội bộ: {rk}")
                break
            if rk in old_pairs or rk in seen_fixed:
                rand_errors.append(f"Random seed {seed} Q{q_i} trùng bài cố định/bài cũ: {rk}")
                break
            r_seen.add(rk)
            verify_question(rex, f"Random Seed{seed} Q{q_i}", rand_errors)
            if len(rand_errors) > 10:
                break
        if list(r_dist.items()) != EXPECTED_DIST:
            rand_errors.append(f"Random seed {seed} sai phân bổ 16 dạng: {list(r_dist.items())}")
        if rand_errors:
            break

    errors.extend(rand_errors)

    # =========================================================================
    # KIỂM TRA UI CHIPS, NHÃN ĐỘNG "ĐỦ 16 DẠNG", HƯỚNG DẪN & JS ENGINE + FLASK
    # =========================================================================
    ui_errors: list[str] = []
    html = open("templates/index.html", encoding="utf-8").read()

    m_order = re.search(r"const\s+B4_ORDER\s*=\s*\[(.*?)\];", html, re.S)
    if not m_order:
        ui_errors.append("Thiếu B4_ORDER trong templates/index.html")
    else:
        parsed_order = re.findall(r'"([^"]+)"', m_order.group(1))
        if parsed_order != [t for t, _ in EXPECTED_DIST]:
            ui_errors.append(f"B4_ORDER không khớp thứ tự STT bảng 1.1: {parsed_order}")

    if "Điền 2 từ theo đúng thứ tự chỗ trống, ngăn cách bằng dấu phẩy (ví dụ: das, neu)" not in html:
        ui_errors.append("Thiếu dòng hướng dẫn chuẩn không lộ đáp án '(ví dụ: das, neu)' cho dien_tao_cau Bài 4")

    if "Đủ ${realTypeCount} Dạng" not in html and "Đủ ${numTypes} Dạng" not in html:
        ui_errors.append("Thiếu nhãn 'Đủ 16 Dạng' tính động trên tab Bài tập")
    if "Xác định cụm từ được gạch chân trong 4 câu dưới đây là Nominativ hay Akkusativ:" not in html:
        ui_errors.append("Hướng dẫn phan_loai_cach Bài 4 chưa đổi sang 'cụm từ được gạch chân'")
    if "Các đáp án hợp lệ khác:" not in html:
        ui_errors.append("Thiếu nhãn 'Các đáp án hợp lệ khác:' cho các dạng bài không phải dịch (như Dạng 16)")
    if "data-b4-inline-kb" not in html or "insertGermanCharFor" not in html:
        ui_errors.append("Thiếu thanh phím ảo ký tự đặc biệt tiếng Đức phía trên ô nhập cho Bài 4")

    scripts = re.findall(r"<script[^>]*>(.*?)</script>", html, re.S)
    tmp_js = "/tmp/verify_b4_inline.js"
    open(tmp_js, "w", encoding="utf-8").write("\n;\n".join(s for s in scripts if s.strip()))
    subprocess.check_call(["node", "--check", tmp_js])
    subprocess.check_call(["node", "--check", "static/js/b4_exercises_engine.js"])

    ex_json = json.dumps([
        {
            "id": i + 1,
            "lesson_id": 18,
            "exercise_type": r["exercise_type"],
            "question": r["question"],
            "options": json.loads(r["options_json"]) if r["options_json"] else None,
            "correct_answer": r["correct_answer"],
            "explanation": r["explanation"],
            "exp_reward": r["exp_reward"],
            "extra_data": json.loads(r["extra_data"] or "{}"),
        }
        for i, r in enumerate(b4_exs)
    ], ensure_ascii=False)

    js_test = f"""
    const fs = require('fs');
    eval(fs.readFileSync('static/js/b4_exercises_engine.js', 'utf8'));
    const base = {ex_json};
    for (let s = 1; s <= 25; s++) {{
        const r = globalThis.b4_generateRandomSet(base, s * 17);
        if (!r || r.questions.length !== 125) throw new Error('JS b4_generateRandomSet != 125 at seed ' + s);
        const types = new Set(r.questions.map(q => q.exercise_type));
        if (types.size !== 16) throw new Error('JS random types != 16');
        if (/[„“”]/.test(JSON.stringify(r.questions))) throw new Error('JS random questions contain German quotes „“” at seed ' + s);
    }}
    const sq = globalThis.b4_generateSingleQuestion('viet_lai_cau', 120, base);
    if (!sq || sq.exercise_type !== 'viet_lai_cau') throw new Error('JS b4_generateSingleQuestion failed');
    // Kiểm tra chặt Umlaut ä, ö, ü và ß nhưng không phân biệt hoa/thường & bỏ dấu chấm cuối
    if (!globalThis.b4CheckStrictGerman('der kühlschrank.', 'der Kühlschrank')) throw new Error('Case/period check failed');
    if (globalThis.b4CheckStrictGerman('der kuehlschrank', 'der Kühlschrank')) throw new Error('Umlaut ae/oe/ue must be rejected');
    if (globalThis.b4CheckStrictGerman('das kinderzimmer ist gross und hell', 'Das Kinderzimmer ist groß und hell.')) throw new Error('ss for ß must be rejected');
    if (!globalThis.b4CheckStrictGerman('das kinderzimmer ist groß und hell', 'Das Kinderzimmer ist groß und hell.')) throw new Error('Valid ß sentence rejected');
    if (!globalThis.evaluateLesson4DVTranslation('Căn hộ ở tầng 2 và không có nhà để xe.', base[77])) throw new Error('DV synonym evaluation failed for Q78');
    // Test nâng cấp chấm tiếng Việt linh hoạt Bài 4 (Câu 40, 76-82)
    if (!globalThis.evaluateLesson4DVTranslation('giá hợp lí', base[39])) throw new Error('Q40 giá hợp lí failed');
    if (!globalThis.evaluateLesson4DVTranslation('hợp lí', base[39])) throw new Error('Q40 hợp lí failed');
    if (!globalThis.evaluateLesson4DVTranslation('giá cả phải chăng', base[39])) throw new Error('Q40 giá cả phải chăng failed');
    if (!globalThis.evaluateLesson4DVTranslation('Phòng khách to nhưng tôi thấy bếp quá nhỏ.', base[75])) throw new Error('Q76 phòng khách to failed');
    if (globalThis.evaluateLesson4DVTranslation('Phòng ngủ rộng nhưng tôi thấy bếp quá nhỏ.', base[75])) throw new Error('Q76 must require phòng khách');
    if (!globalThis.evaluateLesson4DVTranslation('David sống ở kí túc xá sinh viên. Phòng của anh ấy thì nhỏ nhưng yên tĩnh.', base[76])) throw new Error('Q77 kí túc xá + thì failed');
    if (!globalThis.evaluateLesson4DVTranslation('Căn hộ nằm ở tầng 2 và không có ga ra.', base[77])) throw new Error('Q78 tầng 2 + ga ra failed');
    if (!globalThis.evaluateLesson4DVTranslation('Căn hộ nằm ở lầu 1 và không có nhà để xe.', base[77])) throw new Error('Q78 lầu 1 + nhà để xe failed');
    if (globalThis.evaluateLesson4DVTranslation('Căn hộ nằm ở tầng 1 và không có gara.', base[77])) throw new Error('Q78 must reject tầng 1');
    if (!globalThis.evaluateLesson4DVTranslation('Tôi thấy ghế sofa hơi kiểu cũ và quá mắc.', base[78])) throw new Error('Q79 kiểu cũ + mắc failed');
    if (globalThis.evaluateLesson4DVTranslation('Tôi thấy ghế sofa hơi hiện đại và quá đắt.', base[78])) throw new Error('Q79 must reject hiện đại');
    if (!globalThis.evaluateLesson4DVTranslation('Con đường thì rất ồn, nhưng nhà của chúng tôi thì yên tĩnh và ấm cúng.', base[79])) throw new Error('Q80 ồn + thì + nhà failed');
    if (!globalThis.evaluateLesson4DVTranslation('Đồ nội thất mới và giá cả phải chăng.', base[80])) throw new Error('Q81 giá cả phải chăng failed');
    if (!globalThis.evaluateLesson4DVTranslation('Đồ nội thất thì mới và hợp lí.', base[80])) throw new Error('Q81 hợp lí failed');
    if (!globalThis.evaluateLesson4DVTranslation('Chúng tôi ăn ở phòng ăn và ngồi ở ngoài hiên nhà.', base[81])) throw new Error('Q82 ở phòng ăn + ở ngoài hiên nhà failed');
    if (!globalThis.evaluateLesson4DVTranslation('chúng tôi ăn ở phòng ăn và ngồi ở ngoài hiên nhà', base[81])) throw new Error('Q82 lowercase failed');
    // Test Câu 84 ghép thẻ '.' (checkSapXepAnswer)
    const sxMatch = fs.readFileSync('templates/index.html', 'utf8').match(/function checkSapXepAnswer[\\s\\S]*?\\n        \\}}/);
    const checkSxFn = new Function(sxMatch[0] + '; return checkSapXepAnswer;')();
    if (!checkSxFn('Das Haus hat einen Flur . Er ist lang und dunkel', [base[83].correct_answer], {{ strictUmlaut: true }})) throw new Error('Q84 token . failed');
    if (!checkSxFn('Das Haus hat einen Flur. Er ist lang und dunkel.', [base[83].correct_answer], {{ strictUmlaut: true }})) throw new Error('Q84 glued . failed');
    // Test Dạng 15 random không lặp khuôn xen kẽ NANA/ANAN
    for (let s = 1; s <= 10; s++) {{
        const r = globalThis.b4_generateRandomSet(base, s * 31);
        r.questions.filter(q => q.exercise_type === 'phan_loai_cach').forEach(q => {{
            const pat = q.correct_answer.split(',').map(x => x.trim()[0]).join('');
            if (pat === 'NANA' || pat === 'ANAN') throw new Error('JS random phan_loai_cach used alternating ' + pat);
        }});
    }}
    """
    subprocess.check_call(["node", "-e", js_test])

    # Kiểm tra Flask API trên bản sao DB tạm tại /tmp để tuyệt đối không gây side-effect lên deutsch_meister.db
    import contextlib
    import io
    tmp_db = "/tmp/verify_lesson4_qa_snapshot.db"
    shutil.copy2("deutsch_meister.db", tmp_db)
    import database as db_mod
    orig_db_name = db_mod.get_connection.__globals__["DB_NAME"]
    db_mod.get_connection.__globals__["DB_NAME"] = tmp_db
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            from app import app
        with app.test_client() as client:
            r_idx = client.get("/")
            r_a1 = client.get("/api/levels/A1")
            if r_idx.status_code != 200 or r_a1.status_code != 200:
                ui_errors.append(f"Flask HTTP status lỗi: {r_idx.status_code}, {r_a1.status_code}")
            else:
                lessons = r_a1.get_json().get("lessons", [])
                b4_api = next((x for x in lessons if x["id"] == 18), None)
                if not b4_api:
                    ui_errors.append("API /api/levels/A1 không tìm thấy Bài 4 (id=18)")
                else:
                    v_cnt = len(b4_api.get("vocabularies", []))
                    e_cnt = len(b4_api.get("exercises", []))
                    t_cnt = len({e["exercise_type"] for e in b4_api.get("exercises", [])})
                    if v_cnt != 59 or e_cnt != 125 or t_cnt != 16:
                        ui_errors.append(f"API Bài 4 sai số liệu: vocabs={v_cnt}, exs={e_cnt}, types={t_cnt}")
    finally:
        db_mod.get_connection.__globals__["DB_NAME"] = orig_db_name
        if os.path.exists(tmp_db):
            os.remove(tmp_db)

    errors.extend(ui_errors)

    # =========================================================================
    # 4.3. IN BÁO CÁO QA THEO ĐÚNG MẪU BẮT BUỘC
    # =========================================================================
    def flag(cond: bool) -> str:
        return "ĐẠT" if cond else "KHÔNG ĐẠT"

    has_tts_err = any("TTS" in e or "Voice" in e for e in errors)
    has_gram_err = any("Ngữ pháp" in e or "POSSESSIV" in e or "B4_NOUNS" in e or "Sai giống" in e or "lạc bài" in e for e in errors)
    has_tr_exp_hint_err = any(
        "translation" in e or "explanation" in e or "Giải thích" in e or "Lộ đáp án" in e or "hướng dẫn" in e or "markdown" in e
        for e in errors
    )

    print("BÁO CÁO QA CẢI TIẾN BÀI TẬP BÀI 4")
    print(f"- Số câu hỏi: {len(b4_exs)} / 125 (16 dạng: 14,14,6,6,6,10,10,8,8,8,5,8,6,4,6,6)        [{flag(not dist_errors and len(b4_exs) == 125)}]")
    print(f"- Câu trống đề bài (bug bản cũ): {len(empty_errors)}                                            [{flag(not empty_errors)}]")
    print(f"- Câu trùng nhau: {len(dup_errors)}                                                           [{flag(not dup_errors)}]")
    print(f"- test_grammar_accuracy (Nom./Akk., 9 ngôi sở hữu, eure/euren, đại từ)        [{flag(not has_gram_err)}]")
    print(f"- test_translations_and_explanations / test_no_leaked_hints                   [{flag(not has_tr_exp_hint_err)}]")
    print(f"- Test TTS sạch (100% nút 🔊)                                                 [{flag(not has_tts_err)}]")
    print(f'- Chip bộ lọc tăng dần theo STT, nhãn "Đủ 16 Dạng" tính động                  [{flag(not ui_errors)}]')
    print(f"- Bộ sinh ngẫu nhiên: 100 bộ không trùng, 100% đúng ngữ pháp                  [{flag(not rand_errors)}]")
    print(f"- Zero-Regression (SHA-256 bài cũ & Lý thuyết B4 nguyên vẹn 100%)             [{flag(not reg_errors)}]")

    if errors:
        print("\nCHI TIẾT LỖI CHƯA ĐẠT:")
        for err in errors[:30]:
            print(" -", err)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
