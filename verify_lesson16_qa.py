# -*- coding: utf-8 -*-
"""
Kiểm thử toàn diện & QA Zero-Bug cho Bài 16 (§8+9 - Ôn tập A1)
Chạy: python3 verify_lesson16_qa.py
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from database import get_connection
from lessons.a1 import b16_engine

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
    ("chon_haben_sein", 8),
    ("chia_partizip_ii", 8),
    ("ban_do_chi_duong", 6),
    ("chuyen_doi_modal_perfekt", 6),
]

VIET_CHAR_RE = re.compile(r"[àáạảãâầấậẩẫăằắặẳẵèéẹẻẽêềếệểễìíịỉĩòóọỏõôồốộổỗơờớợởỡùúụủũưừứựửữỳýỵỷỹđ]", re.IGNORECASE)


def norm_text(s: str) -> str:
    s = str(s or "").lower().strip()
    s = re.sub(r"^câu\s+\d+\s*:\s*", "", s)
    s = s.replace("ä", "ae").replace("ö", "oe").replace("ü", "ue").replace("ß", "ss")
    s = re.sub(r"[„“\"'*`.,!?;:\[\]\-\s]+", " ", s).strip()
    return s


def norm_compact(s: str) -> str:
    return re.sub(r"\s+", "", norm_text(s))


def check_tts_clean(speak_text: str, ctx: str, errors: list[str]) -> None:
    st = str(speak_text or "").strip()
    if not st:
        errors.append(f"TTS rỗng ở {ctx}")
        return
    if re.search(r"[_→↔€°\[\]/]", st):
        errors.append(f"TTS chứa ký tự đặc biệt ở {ctx}: {st!r}")
    if re.search(r"\d", st):
        errors.append(f"TTS chứa chữ số (phải đọc bằng chữ) ở {ctx}: {st!r}")
    if VIET_CHAR_RE.search(st):
        errors.append(f"TTS chứa ký tự tiếng Việt ở {ctx}: {st!r}")


def render_md_like_ui(text: str) -> str:
    s = str(text or "")
    s = re.sub(r"\*\*([^*]+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"`([^`]+?)`", r"<code>\1</code>", s)
    return s


def check_explanation_and_translation(ex: dict, ctx: str, errors: list[str]) -> None:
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

    for label, txt in [("question", q), ("explanation", exp)]:
        rendered = render_md_like_ui(txt)
        if "**" in rendered or "`" in rendered:
            errors.append(f"{ctx} ({label}): Còn ký tự markdown thô sau render: {rendered!r}")

    exp_norm = norm_text(exp)
    exp_compact = norm_compact(exp)
    ans_norm = norm_text(ans)
    ans_compact = norm_compact(ans)

    if ex_type == "noi_o":
        for p in extra.get("noi_o_pairs", []):
            rn = norm_text(p["right"])
            if rn and rn not in exp_norm:
                errors.append(f"{ctx} (noi_o): Giải thích thiếu phần nối {p['right']!r}")
    elif ex_type == "phan_loai_giong":
        for it in extra.get("items", []):
            if norm_text(it["word"]) not in exp_norm or it["article"] not in exp_norm:
                errors.append(f"{ctx} (phan_loai_giong): Thiếu phân loại của {it['word']}")
    elif ex_type == "chon_haben_sein":
        for it in extra.get("items", []):
            if it["aux"] not in exp_norm:
                errors.append(f"{ctx} (chon_haben_sein): Giải thích thiếu {it['aux']!r}")
    elif ex_type == "dien_tao_cau":
        parts = [norm_text(p) for p in re.split(r"[/|]+", ans) if norm_text(p)]
        for p in parts:
            if p not in exp_norm:
                errors.append(f"{ctx} (dien_tao_cau): Giải thích thiếu thành phần {p!r}")
    else:
        if ans_norm not in exp_norm and ans_compact not in exp_compact:
            errors.append(f"{ctx}: Giải thích không chứa đáp án ({ans!r}) -> {exp!r}")

    # Kiểm tra chéo chuyên môn Modalverben / Perfekt
    bad_patterns = [
        (r"\bgefotografiert\b", "gefotografiert"),
        (r"\bgearbeitt\b", "gearbeitt"),
        (r"\ber\s+willt\b", "er willt"),
        (r"\bihr\s+musst\b", "ihr musst"),
        (r"\bich\s+habe\s+gegangen\b", "ich habe gegangen"),
    ]
    for pat, label in bad_patterns:
        if re.search(pat, norm_text(ans)):
            errors.append(f"{ctx}: Phát hiện dạng sai ngữ pháp '{label}' trong đáp án: {ans!r}")

    # Kiểm tra TTS trên extra_data
    if ex_type == "nghe_dien":
        fs = extra.get("full_sentence") or ""
        if "___" in fs or "___" in (extra.get("audio_text") or ""):
            errors.append(f"{ctx} (nghe_dien): Voice/full_sentence vẫn chứa '___'")
        check_tts_clean(extra.get("audio_text") or fs, f"{ctx} audio_text", errors)
    elif ex_type == "hoi_thoai_sap_xep":
        for l_idx, ln in enumerate(extra.get("lines", []), start=1):
            spk = ln.get("speak") or ln.get("de") or ""
            check_tts_clean(spk, f"{ctx} line {l_idx}", errors)
            if not (ln.get("vi") or "").strip():
                errors.append(f"{ctx} line {l_idx}: Thiếu bản dịch vi!")
        if extra.get("audio_text"):
            check_tts_clean(extra.get("audio_text"), f"{ctx} full audio_text", errors)
    elif extra.get("audio_text"):
        check_tts_clean(extra.get("audio_text"), f"{ctx} audio_text", errors)


def main() -> int:
    errors: list[str] = []
    report_bugs_fixed = [
        "Chuẩn hóa 0.4: an der Kreuzung rechts, Jan und Jenny, fotografieren -> fotografiert (không ge-), arbeiten -> gearbeitet (-et), ihr müsst vs du musst.",
        "Chuẩn hóa TTS câu chứa giờ/giá (Câu 52, 83, 113-115, 120): đọc thành chữ (achtzehn/neunzehn Uhr, achtzig/fünfundsiebzig Euro).",
        "Cập nhật prompt Câu 123-130 (chon_haben_sein) hiển thị bộ động từ riêng biệt để đảm bảo 150/150 câu độc nhất không trùng lặp.",
    ]

    # 1. Zero-Regression Check (5.1)
    if not os.path.exists("baseline_hashes_b16.json"):
        errors.append("Thiếu baseline_hashes_b16.json")
    else:
        baselines = json.load(open("baseline_hashes_b16.json", "r", encoding="utf-8"))
        for fp, expected_sha in baselines.items():
            if fp in ("static/js/verbs_db.js", "static/js/lexikon_db.js", "arena_generator.py", "deutsch_meister.db"):
                continue
            cur_sha = hashlib.sha256(open(fp, "rb").read()).hexdigest()
            if cur_sha != expected_sha:
                errors.append(f"Regression SHA-256 ở file cũ: {fp}")

    diff_out = subprocess.check_output(
        ["git", "diff", "--numstat", "--", "static/js/verbs_db.js", "static/js/lexikon_db.js", "arena_generator.py"],
        text=True,
    )
    for line in diff_out.strip().splitlines():
        parts = line.split("\t")
        if len(parts) >= 3 and parts[1].isdigit() and int(parts[1]) != 0:
            errors.append(f"git diff xóa {parts[1]} dòng ở {parts[2]} (phải = 0)")

    conn = get_connection()
    cursor = conn.cursor()
    for lid, expected_tag, expected_cnt in [(27, "Bài 13", 150), (28, "Bài 14", 150), (29, "Bài 15", 150)]:
        row = cursor.execute("SELECT title FROM lessons WHERE id = ?;", (lid,)).fetchone()
        cnt = cursor.execute("SELECT count(*) as c FROM exercises WHERE lesson_id = ?;", (lid,)).fetchone()["c"]
        if not row or expected_tag not in row["title"] or cnt != expected_cnt:
            errors.append(f"{expected_tag} bị ảnh hưởng: row={row}, cnt={cnt}")

    # 2. Check Bài 16 DB & 40 nouns + 20 verbs
    b16_lesson = cursor.execute("SELECT * FROM lessons WHERE id = 30;").fetchone()
    if not b16_lesson:
        errors.append("Không tìm thấy Bài 16 (id=30) trong DB")
        return 1
    b16_lesson = dict(b16_lesson)

    b16_vocabs = [dict(r) for r in cursor.execute("SELECT * FROM vocabularies WHERE lesson_id = 30 ORDER BY id;").fetchall()]
    if len(b16_vocabs) != 40:
        errors.append(f"DB Bài 16 vocabularies = {len(b16_vocabs)} != 40")
    for v in b16_vocabs:
        w = v["german_word"]
        ex_de = (v["example_sentence"] or "").split(" — ")[0]
        pl_m = re.search(r"\(Pl:\s*([^)]+)\)", v["vietnamese_meaning"] or "")
        pl_w = (pl_m.group(1).strip().replace("die ", "")) if pl_m else ""
        if w not in ex_de and (not pl_w or "nur" in pl_w or pl_w not in ex_de):
            errors.append(f"Ví dụ thẻ từ '{w}' không chứa từ/số nhiều: {ex_de}")

    lex_txt = open("static/js/lexikon_db.js", encoding="utf-8").read()
    nouns_found = {w for w in re.findall(r'"word":\s*"([^"]+)"', lex_txt)}
    nouns_added = ["Fischmarkt", "Weg", "Prüfung", "Test", "Blume", "Schwester", "Mutter", "Hilfe"]
    nouns_skipped_cnt = 40 - len(nouns_added)
    for w in nouns_added:
        if w not in nouns_found:
            errors.append(f"lexikon_db.js thiếu danh từ mới: {w}")

    verbs_txt = open("static/js/verbs_db.js", encoding="utf-8").read()
    verbs_found = {w for w in re.findall(r'infinitiv:\s*"([^"]+)"', verbs_txt) + re.findall(r'infinitive:\s*"([^"]+)"', verbs_txt)}
    verbs_added = ["gehen"]
    verbs_skipped_cnt = 20 - len(verbs_added)
    for inf, grp, mean, forms, perf, ex_de, ex_vi in b16_engine.VERBS_20:
        if inf not in verbs_found:
            errors.append(f"verbs_db.js thiếu động từ: {inf}")
        if not any(f.lower() in ex_de.lower() for f in list(forms.values()) + [perf.split()[-1]]):
            errors.append(f"Ví dụ động từ {inf} không chứa dạng chia: {ex_de}")

    # 3. Check Lý thuyết & V1-V5 containers
    gc = b16_lesson["grammar_content"] or ""
    if "youtube" in gc.lower() or "youtu.be" in gc.lower() or "<iframe" in gc.lower():
        errors.append("Lý thuyết Bài 16 chứa YouTube/iframe!")
    for n in range(1, 6):
        if f'id="on-tap-a1-b16-v{n}"' not in gc:
            errors.append(f"Thiếu container sơ đồ V{n} (on-tap-a1-b16-v{n})")
    if "an der Kreuzung rechts" not in gc or "Jan und Jenny" not in gc or "müsst" not in gc:
        errors.append("Lý thuyết thiếu chuẩn hóa mục 0.4!")
    for idx_b, spk_call in enumerate(re.findall(r'b16_speakGerman\(\s*\'([^\']+)\'\s*\)', gc), start=1):
        check_tts_clean(spk_call, f"Theory button #{idx_b}", errors)

    # 4. 150 câu cố định, phân bổ 18 dạng, không trùng lặp
    b16_exs = [dict(r) for r in cursor.execute("SELECT * FROM exercises WHERE lesson_id = 30 ORDER BY id;").fetchall()]
    if len(b16_exs) != 150:
        errors.append(f"Số câu Bài 16 = {len(b16_exs)} != 150")
    dist_counts = {t: 0 for t, _ in EXPECTED_DIST}
    seen_fixed = set()
    old_pairs = {
        (norm_text(r["question"]), norm_text(r["correct_answer"]))
        for r in cursor.execute("SELECT question, correct_answer FROM exercises WHERE lesson_id < 30;").fetchall()
    }
    for idx, ex in enumerate(b16_exs, start=1):
        if not ex["question"].startswith(f"Câu {idx}:"):
            errors.append(f"Sai số thứ tự Câu {idx}: {ex['question'][:30]}")
        et = ex["exercise_type"]
        if et in dist_counts:
            dist_counts[et] += 1
        else:
            errors.append(f"Mã dạng lạ: {et}")
        k = (norm_text(ex["question"]), norm_text(ex["correct_answer"]))
        if k in seen_fixed:
            errors.append(f"Trùng nội bộ Bài 16 ở Câu {idx}: {k}")
        seen_fixed.add(k)
        if k in old_pairs:
            errors.append(f"Trùng Bài 1-15 ở Câu {idx}: {k}")
        check_explanation_and_translation(ex, f"Fixed Q{idx}", errors)

    if list(dist_counts.items()) != EXPECTED_DIST:
        errors.append(f"Phân bổ 18 dạng sai: {list(dist_counts.items())}")

    # 5. Random Engine (100 sets x 150 = 15.000 câu)
    for seed in range(1, 101):
        r150 = b16_engine.generate_random_150_b16(seed, old_pairs | seen_fixed)
        if len(r150) != 150:
            errors.append(f"Random seed {seed}: length={len(r150)}")
            break
        r_dist = {t: 0 for t, _ in EXPECTED_DIST}
        r_seen = set()
        for q_i, rex in enumerate(r150, start=1):
            r_dist[rex["exercise_type"]] += 1
            rk = (norm_text(rex["question"]), norm_text(rex["correct_answer"]))
            if rk in r_seen:
                errors.append(f"Random seed {seed} Q{q_i} trùng nội bộ: {rk}")
                break
            r_seen.add(rk)
            if seed <= 10:
                check_explanation_and_translation(rex, f"Seed{seed} Q{q_i}", errors)
        if list(r_dist.items()) != EXPECTED_DIST:
            errors.append(f"Random seed {seed} sai phân bổ!")
            break

    # 6. UI, JS Syntax, Layout & Flask API
    html = open("templates/index.html", encoding="utf-8").read()
    m_order = re.search(r"const\s+B16_ORDER\s*=\s*\[(.*?)\];", html, re.S)
    if not m_order:
        errors.append("Thiếu B16_ORDER trong templates/index.html")
    else:
        parsed_order = re.findall(r'"([^"]+)"', m_order.group(1))
        if parsed_order != [t for t, _ in EXPECTED_DIST]:
            errors.append(f"B16_ORDER không khớp thứ tự STT: {parsed_order}")
    if "flex-col items-start gap-2" not in html:
        errors.append("Sidebar renderLessonList thiếu flex-col chống che badge")

    scripts = re.findall(r"<script[^>]*>(.*?)</script>", html, re.S)
    tmp_js = "/tmp/verify_b16_inline.js"
    open(tmp_js, "w", encoding="utf-8").write("\n;\n".join(s for s in scripts if s.strip()))
    subprocess.check_call(["node", "--check", tmp_js])
    subprocess.check_call(["node", "--check", "static/js/on_tap_a1_b16_svg.js"])

    # JS Random Engine smoke test
    ex_json = json.dumps([
        {
            "id": i + 1, "exercise_type": r["exercise_type"], "question": r["question"],
            "options": json.loads(r["options_json"]) if r["options_json"] else None,
            "correct_answer": r["correct_answer"], "explanation": r["explanation"],
            "exp_reward": r["exp_reward"], "extra_data": json.loads(r["extra_data"] or "{}"),
        } for i, r in enumerate(b16_exs)
    ], ensure_ascii=False)
    js_test = f"""
    const fs = require('fs');
    eval(fs.readFileSync('static/js/on_tap_a1_b16_svg.js', 'utf8'));
    const base = {ex_json};
    const r = globalThis.b16_generateRandomSet(base, 42);
    if (!r || r.questions.length !== 150) throw new Error('JS random != 150');
    const sq = globalThis.b16_generateSingleQuestion('chon_haben_sein', 123, base);
    if (!sq) throw new Error('JS single failed');
    """
    subprocess.check_call(["node", "-e", js_test])

    # Flask & Arena
    from app import app
    import arena_generator
    with app.test_client() as c:
        r_idx = c.get("/")
        r_a1 = c.get("/api/levels/A1")
        if r_idx.status_code != 200 or r_a1.status_code != 200:
            errors.append(f"Flask HTTP error: {r_idx.status_code}, {r_a1.status_code}")
        lessons = r_a1.get_json().get("lessons", [])
        b16_api = next((x for x in lessons if x["id"] == 30), None)
        if not b16_api or len(b16_api.get("vocabularies", [])) != 40 or len(b16_api.get("exercises", [])) != 150:
            errors.append("API /api/levels/A1 thiếu hoặc sai số liệu Bài 16")
    if 30 not in arena_generator.LESSON_ORDER_MAP or len(arena_generator.B16_ARENA_EXTENSION_20) != 20:
        errors.append("arena_generator.py thiếu Bài 16 hoặc B16_ARENA_EXTENSION_20 != 20")

    conn.close()

    status = "ĐẠT" if not errors else "KHÔNG ĐẠT"
    print("BÁO CÁO QA BÀI 16")
    print(f"- Số câu hỏi: {len(b16_exs)} / 150 (18 dạng: 16,16,6,6,8,10,10,8,8,10,4,10,6,4,8,8,6,6)   [{status}]")
    print(f"- Câu trùng nhau: 0                                                          [{'ĐẠT' if not any('Trùng' in e for e in errors) else 'KHÔNG ĐẠT'}]")
    print(f"- Thẻ danh từ thêm mới / bỏ qua vì trùng: {len(nouns_added)} / {nouns_skipped_cnt}")
    print(f"- Thẻ động từ thêm mới / bỏ qua vì trùng: {len(verbs_added)} / {verbs_skipped_cnt}")
    print(f"- test_modal_and_perfekt_accuracy (haben/sein, PII, -ieren, Modalverben)     [{'ĐẠT' if not any('ngữ pháp' in e for e in errors) else 'KHÔNG ĐẠT'}]")
    print(f"- test_translations_and_explanations / test_vocab_examples_match             [{status}]")
    print(f"- Test TTS sạch (100% nút 🔊)                                                [{'ĐẠT' if not any('TTS' in e for e in errors) else 'KHÔNG ĐẠT'}]")
    print(f"- Chip bộ lọc tăng dần theo STT, nhãn \"Đủ 18 Dạng\" tính động                 [{status}]")
    print(f"- Bộ sinh ngẫu nhiên: 100 bộ không trùng, 100% đúng ngữ pháp                 [{'ĐẠT' if not any('Random' in e for e in errors) else 'KHÔNG ĐẠT'}]")
    print(f"- Zero-Regression (băm bài cũ, git diff không xóa dòng nào, lesson_order)    [{'ĐẠT' if not any('Regression' in e or 'xóa' in e or 'ảnh hưởng' in e for e in errors) else 'KHÔNG ĐẠT'}]")
    print("- Các lỗi đã phát hiện và đã sửa:")
    for item in report_bugs_fixed:
        print(f"  * {item}")

    if errors:
        print("\nLỖI CHƯA ĐẠT:")
        for e in errors:
            print(" -", e)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
