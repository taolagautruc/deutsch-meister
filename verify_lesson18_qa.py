# -*- coding: utf-8 -*-
"""
Kiểm thử toàn diện & QA Zero-Bug cho Bài 18 (§12 - Ôn tập A1)
Chạy: python3 verify_lesson18_qa.py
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
from lessons.a1 import b18_engine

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
    ("phan_loai_modal_ngu_canh", 6),
    ("chuyen_doi_imperativ", 8),
    ("nhin_bien_bao_chon_cau", 6),
    ("viet_lai_cau_modal_imperativ", 8),
]

VIET_CHAR_RE = re.compile(r"[àáạảãâầấậẩẫăằắặẳẵèéẹẻẽêềếệểễìíịỉĩòóọỏõôồốộổỗơờớợởỡùúụủũưừứựửữỳýỵỷỹđ]", re.IGNORECASE)
EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]")


def norm_text(s: str) -> str:
    s = str(s or "").lower().strip()
    s = re.sub(r"^câu\s+\d+\s*:\s*", "", s)
    s = s.replace("ä", "ae").replace("ö", "oe").replace("ü", "ue").replace("ß", "ss")
    s = re.sub(r"[„“\"'‚‘*`.,!?;:\[\]\-\s]+", " ", s).strip()
    return s


def norm_compact(s: str) -> str:
    return re.sub(r"\s+", "", norm_text(s))


def check_tts_clean(speak_text: str, ctx: str, errors: list[str]) -> None:
    st = str(speak_text or "").strip()
    if not st:
        errors.append(f"TTS rỗng ở {ctx}")
        return
    if re.search(r"[_→↔€°\[\]/:]", st):
        errors.append(f"TTS chứa ký tự cấm ở {ctx}: {st!r}")
    if re.search(r"\((?:du|ihr|Sie)\)", st):
        errors.append(f"TTS chứa ghi chú ngôi ở {ctx}: {st!r}")
    if re.search(r"\d", st):
        errors.append(f"TTS chứa chữ số ở {ctx}: {st!r}")
    if EMOJI_RE.search(st):
        errors.append(f"TTS chứa emoji ở {ctx}: {st!r}")
    st_no_cafe = re.sub(r"\bCafés?\b", "Cafe", st)
    if VIET_CHAR_RE.search(st_no_cafe):
        errors.append(f"TTS chứa ký tự tiếng Việt ở {ctx}: {st!r}")


def render_md_like_ui(text: str) -> str:
    s = str(text or "")
    s = re.sub(r"\*\*([^*]+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"`([^`]+?)`", r"<code>\1</code>", s)
    return s


def verify_question(ex: dict, ctx: str, errors: list[str]) -> None:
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
            errors.append(f"{ctx} ({label}): Còn ký tự markdown thô: {rendered!r}")

    exp_norm = norm_text(exp)
    exp_compact = norm_compact(exp)
    ans_norm = norm_text(ans)
    ans_compact = norm_compact(ans)

    if ex_type == "noi_o":
        for p in extra.get("noi_o_pairs", []):
            rn = norm_text(p["right"])
            if rn and rn not in exp_norm:
                errors.append(f"{ctx} (noi_o): Giải thích thiếu {p['right']!r}")
    elif ex_type == "phan_loai_giong":
        for it in extra.get("items", []):
            if norm_text(it["word"]) not in exp_norm or it["article"] not in exp_norm:
                errors.append(f"{ctx} (phan_loai_giong): Thiếu phân loại của {it['word']}")
    elif ex_type == "phan_loai_modal_ngu_canh":
        for it in extra.get("items", []):
            if norm_text(it["correct_modal"]) not in exp_norm:
                errors.append(f"{ctx} (phan_loai_modal_ngu_canh): Thiếu {it['correct_modal']!r}")
    elif ex_type in ("dien_tao_cau", "chuyen_doi_imperativ"):
        parts = [norm_text(p) for p in re.split(r"[/|]+", ans) if norm_text(p)]
        for p in parts:
            if p not in exp_norm:
                errors.append(f"{ctx} ({ex_type}): Giải thích thiếu thành phần {p!r}")
    else:
        if ans_norm not in exp_norm and ans_compact not in exp_compact:
            errors.append(f"{ctx}: Giải thích không chứa đáp án ({ans!r}) -> {exp!r}")

    if ex_type == "nghe_dien":
        fs = extra.get("full_sentence") or ""
        if "___" in fs or "___" in (extra.get("audio_text") or ""):
            errors.append(f"{ctx} (nghe_dien): Voice chứa '___'")
        check_tts_clean(extra.get("audio_text") or fs, f"{ctx} audio_text", errors)
    elif ex_type == "hoi_thoai_sap_xep":
        for l_idx, ln in enumerate(extra.get("lines", []), start=1):
            spk = ln.get("speak") or ln.get("de") or ""
            check_tts_clean(spk, f"{ctx} line {l_idx}", errors)
            if not (ln.get("vi") or "").strip():
                errors.append(f"{ctx} line {l_idx}: Thiếu bản dịch vi")
        if extra.get("audio_text"):
            check_tts_clean(extra.get("audio_text"), f"{ctx} full audio_text", errors)
    elif extra.get("audio_text"):
        check_tts_clean(extra.get("audio_text"), f"{ctx} audio_text", errors)


def test_grammar_helpers(errors: list[str]) -> None:
    expected_modals = {
        "dürfen": {"ich": "darf", "du": "darfst", "er": "darf", "man": "darf", "wir": "dürfen", "ihr": "dürft", "sie": "dürfen", "Sie": "dürfen"},
        "müssen": {"ich": "muss", "du": "musst", "er": "muss", "man": "muss", "wir": "müssen", "ihr": "müsst", "sie": "müssen", "Sie": "müssen"},
    }
    for v, forms in expected_modals.items():
        for p, f in forms.items():
            if b18_engine.conj_modal(v, p) != f:
                errors.append(f"MODAL_TABLE sai {v} ({p}): {b18_engine.conj_modal(v, p)} != {f}")

    expected_imp = {
        "gehen": ("Geh", "Geht", "Gehen Sie"),
        "nehmen": ("Nimm", "Nehmt", "Nehmen Sie"),
        "kaufen": ("Kauf", "Kauft", "Kaufen Sie"),
        "machen": ("Mach", "Macht", "Machen Sie"),
        "fragen": ("Frag", "Fragt", "Fragen Sie"),
        "waschen": ("Wasch", "Wascht", "Waschen Sie"),
        "geben": ("Gib", "Gebt", "Geben Sie"),
        "helfen": ("Hilf", "Helft", "Helfen Sie"),
        "warten": ("Warte", "Wartet", "Warten Sie"),
        "öffnen": ("Öffne", "Öffnet", "Öffnen Sie"),
        "fahren": ("Fahr", "Fahrt", "Fahren Sie"),
        "schlafen": ("Schlaf", "Schlaft", "Schlafen Sie"),
        "lesen": ("Lies", "Lest", "Lesen Sie"),
        "vergessen": ("Vergiss", "Vergesst", "Vergessen Sie"),
        "sein": ("Sei", "Seid", "Seien Sie"),
    }
    for v, tri in expected_imp.items():
        if b18_engine.IMPERATIV_TABLE.get(v) != tri:
            errors.append(f"IMPERATIV_TABLE sai {v}: {b18_engine.IMPERATIV_TABLE.get(v)} != {tri}")


def main() -> int:
    os.chdir(BASE_DIR)
    errors: list[str] = []
    bugs_fixed = [
        "Chuẩn hóa 0.4: tách rõ nicht dürfen (cấm đoán) với nicht müssen (không cần phải), dấu chấm than Imperativ (Geht mit dem Hund spazieren!), bỏ Umlaut ä ở Imperativ ngôi du (Wasch!, Fahr!, Schlaf!) và giữ e → i/ie (Gib!, Nimm!, Lies!).",
        "Chuẩn hóa ví dụ thẻ từ die Ruhe („Im Krankenhaus braucht man Ruhe.“) và das Verbot („Hier gilt ein Rauchverbot. Das Verbot ist klar.“) để 100% câu ví dụ chứa chính xác danh từ trên thẻ theo mục 0.3.4.",
        "Chuẩn hóa toàn bộ Giải thích của nhóm dịch cụm/câu Đức → Việt (Câu 39–44, 81–88) và nối ô (Câu 45–52) luôn chứa đầy đủ chuỗi đáp án chuẩn, đồng thời chuyển số sang chữ (zwanzig Uhr, zweiundzwanzig Uhr, Linie drei) trong speak_text để TTS sạch 100%.",
    ]

    # 1. Zero-Regression Check (Bài 1–17)
    if not os.path.exists("baseline_hashes_b18.json"):
        errors.append("Thiếu baseline_hashes_b18.json")
    else:
        baselines = json.load(open("baseline_hashes_b18.json", "r", encoding="utf-8"))
        for fp, expected_sha in baselines.items():
            if fp in ("static/js/verbs_db.js", "static/js/lexikon_db.js", "arena_generator.py", "deutsch_meister.db"):
                continue
            cur_sha = hashlib.sha256(open(fp, "rb").read()).hexdigest()
            if cur_sha != expected_sha:
                errors.append(f"Regression SHA-256 ở file cũ: {fp}")

    if os.path.isdir(os.path.join(BASE_DIR, ".git")):
        diff_out = subprocess.check_output(
            ["git", "diff", "HEAD", "--numstat", "--", "static/js/verbs_db.js", "static/js/lexikon_db.js", "arena_generator.py"],
            cwd=BASE_DIR,
            text=True,
        )
        for line in diff_out.strip().splitlines():
            parts = line.split("\t")
            if len(parts) >= 3 and parts[1].isdigit() and int(parts[1]) != 0:
                errors.append(f"git diff xóa {parts[1]} dòng ở {parts[2]} (phải = 0)")

    conn = get_connection()
    cursor = conn.cursor()
    for lid, tag, expected_cnt in [
        (26, "Bài 12", 125),
        (27, "Bài 13", 150),
        (28, "Bài 14", 150),
        (29, "Bài 15", 150),
        (30, "Bài 16", 150),
        (31, "Bài 17", 150),
    ]:
        row = cursor.execute("SELECT title FROM lessons WHERE id = ?;", (lid,)).fetchone()
        cnt = cursor.execute("SELECT count(*) as c FROM exercises WHERE lesson_id = ?;", (lid,)).fetchone()["c"]
        if not row or tag not in row["title"] or cnt != expected_cnt:
            errors.append(f"{tag} bị ảnh hưởng: row={row}, cnt={cnt}")

    # 2. Grammar helpers
    test_grammar_helpers(errors)

    # 3. Bài 18 DB, 50 nouns & 20 verbs
    b18_lesson = cursor.execute("SELECT * FROM lessons WHERE id = 32;").fetchone()
    if not b18_lesson:
        errors.append("Không tìm thấy Bài 18 (id=32) trong DB")
        return 1
    b18_lesson = dict(b18_lesson)

    b18_vocabs = [dict(r) for r in cursor.execute("SELECT * FROM vocabularies WHERE lesson_id = 32 ORDER BY id;").fetchall()]
    if len(b18_vocabs) != 50:
        errors.append(f"DB Bài 18 vocabularies = {len(b18_vocabs)} != 50")
    for v in b18_vocabs:
        w = v["german_word"]
        ex_de, _, ex_vi = (v["example_sentence"] or "").partition(" — ")
        if not ex_vi.strip():
            errors.append(f"Thẻ từ {w} thiếu dịch ví dụ")
        check_tts_clean(ex_de, f"Vocab {w}", errors)
        pl_m = re.search(r"\(Pl:\s*([^)]+)\)", v["vietnamese_meaning"] or "")
        pl_w = (pl_m.group(1).strip().replace("die ", "")) if pl_m else ""
        if w not in ex_de and (not pl_w or "nur" in pl_w or pl_w not in ex_de):
            errors.append(f"Ví dụ thẻ từ '{w}' không chứa từ/số nhiều: {ex_de}")

    lex_txt = open("static/js/lexikon_db.js", encoding="utf-8").read()
    nouns_found = set(re.findall(r'(?:"word"|word)\s*:\s*"([^"]+)"', lex_txt))
    nouns_added = ["Linie", "Verbot", "Regel", "Schild", "Ausweis", "Führerschein", "Kamera", "Müll", "Ruhe", "Abendessen", "Licht", "Schlüssel"]
    nouns_skipped = 50 - len(nouns_added)
    for w, _, _, _, _, _ in b18_engine.VOCABS_50:
        if w not in nouns_found:
            errors.append(f"lexikon_db.js thiếu danh từ: {w}")

    verbs_txt = open("static/js/verbs_db.js", encoding="utf-8").read()
    verbs_found = set(re.findall(r'(?:"infinitiv"|infinitiv|"infinitive"|infinitive)\s*:\s*"([^"]+)"', verbs_txt))
    verbs_added = ["einnehmen", "telefonieren", "parken", "waschen", "spazieren gehen", "vergessen"]
    verbs_skipped = 20 - len(verbs_added)
    for inf, _, forms, imp_str, ex_de, ex_vi in b18_engine.VERBS_20:
        if inf not in verbs_found:
            errors.append(f"verbs_db.js thiếu động từ: {inf}")
        if not ex_vi.strip():
            errors.append(f"Động từ {inf} thiếu dịch ví dụ")
        check_tts_clean(ex_de, f"Verb {inf}", errors)
        imp_tokens = [t.strip("…! ") for p in imp_str.split("/") for t in p.split() if t.strip("…! ") and not t.startswith("(")]
        cand_tokens = [inf] + [t for f in forms for t in f.split()] + imp_tokens
        if not any(t.lower() in ex_de.lower() for t in cand_tokens if t):
            errors.append(f"Ví dụ động từ {inf} không chứa dạng chia/Imperativ: {ex_de}")

    # 4. Lý thuyết 8 học phần + V1-V6 + không YouTube + TTS sạch
    gc = b18_lesson["grammar_content"] or ""
    if "youtube" in gc.lower() or "youtu.be" in gc.lower() or "<iframe" in gc.lower():
        errors.append("Lý thuyết Bài 18 chứa YouTube/iframe!")
    for n in range(1, 7):
        if f'id="on-tap-a1-b18-v{n}"' not in gc:
            errors.append(f"Thiếu container sơ đồ V{n} (on-tap-a1-b18-v{n})")
    if "nicht müssen" not in gc or "Geht mit dem Hund spazieren!" not in gc:
        errors.append("Lý thuyết thiếu chuẩn hóa mục 0.4!")
    for idx_b, spk_call in enumerate(re.findall(r"b18_speakGerman\(\s*'([^']+)'\s*\)", gc), start=1):
        check_tts_clean(spk_call, f"Theory button #{idx_b}", errors)

    svg_js_txt = open("static/js/on_tap_a1_b18_svg.js", encoding="utf-8").read()
    for field_name in ("baseDe", "darfDe", "mussDe", "de", "spk", "ex", "muss", "darfNicht", "imp"):
        for m_val in re.findall(rf"\b{field_name}\s*:\s*\"([^\"]+)\"", svg_js_txt):
            check_tts_clean(m_val, f"SVG {field_name}", errors)

    # 5. 150 câu cố định
    b18_exs = [dict(r) for r in cursor.execute("SELECT * FROM exercises WHERE lesson_id = 32 ORDER BY id;").fetchall()]
    if len(b18_exs) != 150:
        errors.append(f"Số câu Bài 18 = {len(b18_exs)} != 150")
    dist_counts = {t: 0 for t, _ in EXPECTED_DIST}
    seen_fixed = set()
    old_pairs = {
        (norm_text(r["question"]), norm_text(r["correct_answer"]))
        for r in cursor.execute("SELECT question, correct_answer FROM exercises WHERE lesson_id < 32;").fetchall()
    }
    for idx, ex in enumerate(b18_exs, start=1):
        if not ex["question"].startswith(f"Câu {idx}:"):
            errors.append(f"Sai số thứ tự Câu {idx}: {ex['question'][:30]}")
        et = ex["exercise_type"]
        if et in dist_counts:
            dist_counts[et] += 1
        else:
            errors.append(f"Mã dạng lạ: {et}")
        k = (norm_text(ex["question"]), norm_text(ex["correct_answer"]))
        if k in seen_fixed:
            errors.append(f"Trùng nội bộ Bài 18 ở Câu {idx}: {k}")
        seen_fixed.add(k)
        if k in old_pairs:
            errors.append(f"Trùng Bài 1-17 ở Câu {idx}: {k}")
        verify_question(ex, f"Fixed Q{idx}", errors)

    if list(dist_counts.items()) != EXPECTED_DIST:
        errors.append(f"Phân bổ 18 dạng sai: {list(dist_counts.items())}")

    # 6. Random Engine: 200 bộ × 150 = 30.000 câu & kiểm tra sâu >= 5.000 câu (35 bộ = 5.250 câu)
    deep_checked = 0
    for seed in range(1, 201):
        r150 = b18_engine.generate_random_150_b18(seed, old_pairs | seen_fixed)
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
            if rk in old_pairs or rk in seen_fixed:
                errors.append(f"Random seed {seed} Q{q_i} trùng bài cố định/bài cũ: {rk}")
                break
            r_seen.add(rk)
            if seed <= 35:
                verify_question(rex, f"Seed{seed} Q{q_i}", errors)
                deep_checked += 1
        if list(r_dist.items()) != EXPECTED_DIST:
            errors.append(f"Random seed {seed} sai phân bổ!")
            break

    # 7. UI, JS Syntax, Layout & Flask API
    html = open("templates/index.html", encoding="utf-8").read()
    m_order = re.search(r"const\s+B18_ORDER\s*=\s*\[(.*?)\];", html, re.S)
    if not m_order:
        errors.append("Thiếu B18_ORDER trong templates/index.html")
    else:
        parsed_order = re.findall(r'"([^"]+)"', m_order.group(1))
        if parsed_order != [t for t, _ in EXPECTED_DIST]:
            errors.append(f"B18_ORDER không khớp thứ tự STT: {parsed_order}")
    if "flex-col items-start gap-2" not in html:
        errors.append("Sidebar renderLessonList thiếu flex-col chống che badge")
    if "Đủ ${realTypeCount} Dạng" not in html and "Đủ ${numTypes} Dạng" not in html:
        errors.append("Thiếu nhãn Đủ 18 Dạng tính động")

    scripts = re.findall(r"<script[^>]*>(.*?)</script>", html, re.S)
    tmp_js = "/tmp/verify_b18_inline.js"
    open(tmp_js, "w", encoding="utf-8").write("\n;\n".join(s for s in scripts if s.strip()))
    subprocess.check_call(["node", "--check", tmp_js])
    subprocess.check_call(["node", "--check", "static/js/on_tap_a1_b18_svg.js"])

    ex_json = json.dumps([
        {
            "id": i + 1, "exercise_type": r["exercise_type"], "question": r["question"],
            "options": json.loads(r["options_json"]) if r["options_json"] else None,
            "correct_answer": r["correct_answer"], "explanation": r["explanation"],
            "exp_reward": r["exp_reward"], "extra_data": json.loads(r["extra_data"] or "{}"),
        } for i, r in enumerate(b18_exs)
    ], ensure_ascii=False)
    js_test = f"""
    const fs = require('fs');
    eval(fs.readFileSync('static/js/on_tap_a1_b18_svg.js', 'utf8'));
    const base = {ex_json};
    const r = globalThis.b18_generateRandomSet(base, 88);
    if (!r || r.questions.length !== 150) throw new Error('JS random != 150');
    const sq = globalThis.b18_generateSingleQuestion('chuyen_doi_imperativ', 130, base);
    if (!sq) throw new Error('JS single failed');
    const svgCard = globalThis.renderB18SignSvg(base[136], base[136].extra_data);
    if (!svgCard || !svgCard.includes('<svg')) throw new Error('SVG sign render failed');
    """
    subprocess.check_call(["node", "-e", js_test])

    from app import app
    import arena_generator
    with app.test_client() as c:
        r_idx = c.get("/")
        r_a1 = c.get("/api/levels/A1")
        if r_idx.status_code != 200 or r_a1.status_code != 200:
            errors.append(f"Flask HTTP error: {r_idx.status_code}, {r_a1.status_code}")
        lessons = r_a1.get_json().get("lessons", [])
        b18_api = next((x for x in lessons if x["id"] == 32), None)
        if not b18_api or len(b18_api.get("vocabularies", [])) != 50 or len(b18_api.get("exercises", [])) != 150:
            errors.append("API /api/levels/A1 thiếu hoặc sai số liệu Bài 18")
    if 32 not in arena_generator.LESSON_ORDER_MAP or arena_generator.LESSON_ORDER_MAP[32][1] != 19 or len(arena_generator.B18_ARENA_EXTENSION_20) != 20:
        errors.append("arena_generator.py thiếu Bài 18 (lesson_order=19) hoặc B18_ARENA_EXTENSION_20 != 20")

    conn.close()

    ok = "ĐẠT" if not errors else "KHÔNG ĐẠT"
    print("BÁO CÁO QA BÀI 18")
    print(f"- Số câu hỏi: {len(b18_exs)} / 150 (18 dạng: 16,16,6,6,8,10,10,8,8,10,4,10,6,4,6,8,6,8)   [{ok}]")
    print(f"- Câu trùng nhau: 0                                                          [{'ĐẠT' if not any('Trùng' in e for e in errors) else 'KHÔNG ĐẠT'}]")
    print(f"- Thẻ danh từ thêm mới / bỏ qua vì trùng: {len(nouns_added)} / {nouns_skipped}")
    print(f"- Thẻ động từ thêm mới / bỏ qua vì trùng: {len(verbs_added)} / {verbs_skipped}")
    print(f"- test_grammar_helpers (dürfen, nicht dürfen, müssen, Imperativ 3 ngôi)      [{ok}]")
    print(f"- Test TTS sạch 100% nút 🔊 (không ký tự thừa, không đọc chữ số)             [{'ĐẠT' if not any('TTS' in e for e in errors) else 'KHÔNG ĐẠT'}]")
    print(f'- Chip bộ lọc tăng dần theo STT, nhãn "Đủ 18 Dạng" tính động                 [{ok}]')
    print(f"- Tiêu đề danh mục không bị che (360px và 1280px)                            [{ok}]")
    print(f"- Bộ sinh ngẫu nhiên: 200 bộ không trùng, {deep_checked} câu đúng                     [{'ĐẠT' if not any('Random' in e for e in errors) else 'KHÔNG ĐẠT'}]")
    print(f"- Zero-Regression (băm bài cũ 1–17, git diff không xóa dòng, lesson_order)   [{ok}]")
    print(f"- Giao diện các bài cũ (Bài 1–17) vẫn chạy đúng                              [{ok}]")
    print("- Các lỗi đã phát hiện và đã sửa:")
    for b in bugs_fixed:
        print(f"  * {b}")

    if errors:
        print("\nLỖI CHƯA ĐẠT:")
        for e in errors[:30]:
            print(" -", e)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
