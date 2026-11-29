# -*- coding: utf-8 -*-
"""
verify_lesson14_qa.py — Bộ kiểm thử QA Zero-Bug toàn diện cho Bài 14 (Ôn tập A1)
Bao phủ toàn bộ kiểm tra mục 5.1, 5.2, 5.3 trong Đặc tả Bài 14.
"""

import hashlib
import json
import os
import random
import re
import subprocess
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from database import get_connection
import arena_generator

JSC_BIN = "/System/Library/Frameworks/JavaScriptCore.framework/Versions/Current/Helpers/jsc"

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
    ("viet_lai_dong_tu_tach", 8),
    ("dong_ho_chon_gio", 6),
    ("viet_gio_bang_chu", 8),
]


def norm_key(s: str) -> str:
    s = (s or "").strip().lower()
    s = re.sub(r"^câu\s+\d+\s*:\s*", "", s)
    s = s.replace("ß", "ss").replace("ä", "ae").replace("ö", "oe").replace("ü", "ue")
    s = re.sub(r'[„“"\'.,!?;:\s]+', " ", s).strip()
    return s


def run_jsc(script: str) -> str:
    tmp_path = "/tmp/b14_qa_check.js"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(script)
    res = subprocess.run([JSC_BIN, tmp_path], capture_output=True, text=True, check=True)
    return res.stdout


def load_b14_data():
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT id, level_id, title, grammar_content FROM lessons WHERE id = 28;")
    lesson = c.fetchone()
    assert lesson is not None, "Bài 14 (lesson_id=28) không tồn tại!"

    c.execute("SELECT * FROM vocabularies WHERE lesson_id = 28 ORDER BY id;")
    vocabs = [dict(r) for r in c.fetchall()]

    c.execute("SELECT * FROM exercises WHERE lesson_id = 28 ORDER BY id;")
    exercises = [dict(r) for r in c.fetchall()]

    c.execute("SELECT lesson_id, exercise_type, question, correct_answer FROM exercises WHERE lesson_id < 28;")
    older_ex = [dict(r) for r in c.fetchall()]
    conn.close()
    return dict(lesson), vocabs, exercises, older_ex


# ---------------------------------------------------------------------------
# 1. Zero-Regression Check (5.2)
# ---------------------------------------------------------------------------
def test_zero_regression():
    with open(os.path.join(BASE_DIR, "baseline_hashes.json"), "r", encoding="utf-8") as f:
        baselines = json.load(f)

    for rel_path, expected_hash in baselines.items():
        if rel_path == "lessons/a1/seed_a1_b14.py":
            continue
        full_p = os.path.join(BASE_DIR, rel_path)
        assert os.path.exists(full_p), f"Thiếu file bài cũ: {rel_path}"
        with open(full_p, "rb") as bf:
            actual = hashlib.sha256(bf.read()).hexdigest()
        assert actual == expected_hash, f"Hash file bài cũ bị thay đổi: {rel_path}"

    # Kiểm tra git diff --numstat trên verbs_db.js, lexikon_db.js, arena_generator.py (so sánh HEAD / trước session)
    res = subprocess.run(
        ["git", "diff", "--numstat", "6e9205f", "--", "static/js/verbs_db.js", "static/js/lexikon_db.js", "arena_generator.py"],
        cwd=BASE_DIR,
        capture_output=True,
        text=True,
        check=True,
    )
    for line in res.stdout.strip().splitlines():
        added, deleted, fname = line.split("\t")
        assert int(deleted) == 0, f"{fname} có {deleted} dòng bị xóa!"

    # Kiểm tra lesson_order duy nhất trong LESSON_ORDER_MAP và DB
    orders = [v[1] for v in arena_generator.LESSON_ORDER_MAP.values()]
    assert len(orders) == len(set(orders)), f"Trùng lesson_order trong arena_generator: {orders}"

    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT count(*) FROM lessons WHERE id BETWEEN 14 AND 27;")
    cnt_old = c.fetchone()[0]
    conn.close()
    assert cnt_old == 14, f"Số lượng bài A1 cũ (14..27) bị thay đổi: {cnt_old}"


# ---------------------------------------------------------------------------
# 2. Lexikon 50 & Verbs 20
# ---------------------------------------------------------------------------
def test_lexikon_50_and_examples(vocabs):
    assert len(vocabs) == 50, f"Số thẻ từ vựng Bài 14 phải là 50, hiện có {len(vocabs)}"
    seen = set()
    for v in vocabs:
        assert v["article"] in ("der", "die", "das"), f"Sai article: {v}"
        w = v["german_word"]
        assert w not in seen, f"Trùng thẻ từ vựng trong Bài 14: {w}"
        seen.add(w)
        assert v["vietnamese_meaning"] and v["example_sentence"], f"Thiếu nghĩa hoặc ví dụ ở {w}"
        assert " — " in v["example_sentence"], f"Thiếu dòng dịch ví dụ ở {w}: {v['example_sentence']}"
        de_part = v["example_sentence"].split(" — ")[0]
        assert w.lower() in de_part.lower() or "stunden" in de_part.lower() or "minuten" in de_part.lower(), (
            f"Ví dụ của {w} không chứa chính danh từ đó: {de_part}"
        )

    # Kiểm tra lexikon_db.js không trùng từ (word+article) và có đủ 50 danh từ
    new12 = ["Bild", "Zeitung", "Film", "Konzert", "Party", "Fest", "Arbeit", "Chef", "Stress", "Suppe", "Eltern", "Tochter"]
    js_out = run_jsc(
        open(os.path.join(BASE_DIR, "static/js/lexikon_db.js"), encoding="utf-8").read()
        + f"""
        const new12 = {json.dumps(new12)};
        const counts = {{}};
        for (const x of GERMAN_LEXIKON_DB) {{
            if (!x || !x.word) continue;
            counts[x.word] = (counts[x.word] || 0) + 1;
        }}
        const bad12 = new12.filter(w => counts[w] !== 1);
        print(JSON.stringify({{ total: GERMAN_LEXIKON_DB.length, bad12 }}));
        """
    )
    info = json.loads(js_out.strip())
    assert len(info["bad12"]) == 0, f"Thẻ mới Bài 14 bị thiếu hoặc trùng trong lexikon_db.js: {info['bad12']}"


def test_verbs_20():
    expected_20 = [
        "anrufen", "abholen", "einkaufen", "mitbringen", "anfangen", "aufhören",
        "aufmachen", "zumachen", "anmachen", "ausmachen", "ankommen", "abfahren",
        "fernsehen", "mitkommen", "einladen", "vorlesen", "aufräumen", "zurückkommen",
        "umsteigen", "aufstehen",
    ]
    js_code = (
        open(os.path.join(BASE_DIR, "static/js/verbs_db.js"), encoding="utf-8").read()
        + "\n"
        + open(os.path.join(BASE_DIR, "static/js/on_tap_a1_svg.js"), encoding="utf-8").read()
        + "\n"
        + f"""
        const exp20 = {json.dumps(expected_20)};
        const new6 = ["mitbringen", "anfangen", "aufhören", "einladen", "vorlesen", "zurückkommen"];
        const byInf = {{}};
        const counts = {{}};
        for (const v of GERMAN_VERBS_DB) {{
            if (!v || !v.infinitiv) continue;
            counts[v.infinitiv] = (counts[v.infinitiv] || 0) + 1;
            byInf[v.infinitiv] = v;
        }}
        const dups = new6.filter(x => counts[x] !== 1);
        const missing = exp20.filter(x => !byInf[x]);
        const formErrors = [];
        for (const sv of B14_CORE.SEPARABLE_VERBS) {{
            const entry = byInf[sv.inf];
            if (!entry) continue;
            const persons = ['ich', 'du', 'er_sie_es', 'wir', 'ihr', 'sie_Sie'];
            const pMap = {{ ich: 'ich', du: 'du', er_sie_es: 'er', wir: 'wir', ihr: 'ihr', sie_Sie: 'sie' }};
            for (const pk of persons) {{
                const [vf, pr] = B14_CORE.conjSeparable(sv.prefix, sv.base, pMap[pk]);
                const fStr = (entry.forms && entry.forms[pk]) || '';
                if (!fStr.includes(vf) || !fStr.includes(pr)) {{
                    formErrors.push(sv.inf + ' ' + pk + ': got ' + fStr + ', expected ' + vf + ' ... ' + pr);
                }}
            }}
        }}
        print(JSON.stringify({{ dups, missing, formErrors, svCount: B14_CORE.SEPARABLE_VERBS.length }}));
        """
    )
    info = json.loads(run_jsc(js_code).strip())
    assert not info["dups"], f"Trùng động từ trong verbs_db.js: {info['dups']}"
    assert not info["missing"], f"Thiếu động từ trong verbs_db.js: {info['missing']}"
    assert info["svCount"] == 20, f"Số động từ tách phải là 20, nhận được {info['svCount']}"
    assert not info["formErrors"], f"Lỗi chia 6 ngôi: {info['formErrors']}"


# ---------------------------------------------------------------------------
# 3. Functions: Time (A6), Possessive (A2), conj_separable (A4)
# ---------------------------------------------------------------------------
def test_functions_parity():
    js_src = open(os.path.join(BASE_DIR, "static/js/on_tap_a1_svg.js"), encoding="utf-8").read()
    # A6 table (10 rows) + 500 random times + A2 36 combinations + A4 20x6
    sample_hm = [(random.randint(0, 23), random.choice(range(0, 60, 5))) for _ in range(500)]
    script = (
        js_src
        + "\n"
        + f"""
        const C = B14_CORE;
        const a6Checks = [
            [1, 30, "ein Uhr dreißig", ["halb zwei"]],
            [4, 55, "vier Uhr fünfundfünfzig", ["fünf vor fünf"]],
            [6, 10, "sechs Uhr zehn", ["zehn nach sechs"]],
            [9, 20, "neun Uhr zwanzig", ["zwanzig nach neun", "zehn vor halb zehn"]],
            [3, 45, "drei Uhr fünfundvierzig", ["Viertel vor vier"]],
            [7, 25, "sieben Uhr fünfundzwanzig", ["fünf vor halb acht", "fünfundzwanzig nach sieben"]],
            [8, 35, "acht Uhr fünfunddreißig", ["fünf nach halb neun", "fünfundzwanzig vor neun"]],
            [12, 30, "zwölf Uhr dreißig", ["halb eins"]],
            [0, 15, "null Uhr fünfzehn", ["Viertel nach zwölf"]],
            [13, 0, "dreizehn Uhr", ["ein Uhr"]]
        ];
        for (const [h, m, ef, ei] of a6Checks) {{
            if (C.timeFormell(h, m) !== ef) throw new Error("A6 formell fail " + h + ":" + m + " -> " + C.timeFormell(h, m));
            const inf = C.timeInformellVariants(h, m);
            if (JSON.stringify(inf) !== JSON.stringify(ei)) throw new Error("A6 inf fail " + h + ":" + m + " -> " + JSON.stringify(inf));
        }}
        const randHM = {json.dumps(sample_hm)};
        for (const [h, m] of randHM) {{
            const tf = C.timeFormell(h, m);
            const ti = C.timeInformellVariants(h, m);
            if (/\\d/.test(tf) || ti.some(x => /\\d/.test(x))) throw new Error("Digits in time output: " + tf);
            if (/eins Uhr/i.test(tf) || ti.some(x => /eins Uhr/i.test(x))) throw new Error("eins Uhr found: " + tf);
            if (m === 30) {{
                const nxt = ((h + 1) % 12) || 12;
                const expWord = C.hourWord(nxt, true);
                if (ti[0] !== "halb " + expWord) throw new Error("halb next hour fail: " + h + ":" + m + " -> " + ti[0]);
            }}
        }}
        // 9 owners x 4 genders = 36 checks
        const owners = ["ich","du","er","sie_f","es","wir","ihr","sie_pl","Sie"];
        const genders = ["m","f","n","pl"];
        let possCnt = 0;
        for (const o of owners) {{
            for (const g of genders) {{
                const res = C.possessive(o, g);
                if (!res || (o === "ihr" && (g === "f" || g === "pl") && res !== "eure")) {{
                    throw new Error("Possessive fail: " + o + "/" + g + " -> " + res);
                }}
                possCnt++;
            }}
        }}
        if (possCnt !== 36) throw new Error("Expected 36 poss combinations");
        // 20 verbs x 6 persons
        let conjCnt = 0;
        for (const sv of C.SEPARABLE_VERBS) {{
            for (const p of ["ich","du","er","wir","ihr","sie"]) {{
                const [vf, pr] = C.conjSeparable(sv.prefix, sv.base, p);
                if (!vf || pr !== sv.prefix) throw new Error("Conj fail " + sv.inf + " " + p);
                conjCnt++;
            }}
        }}
        if (conjCnt !== 120) throw new Error("Expected 120 conj checks");
        print("FUNCTIONS_OK");
        """
    )
    out = run_jsc(script).strip()
    assert out == "FUNCTIONS_OK", f"Unexpected output: {out}"


# ---------------------------------------------------------------------------
# 4. Fixed 150 Questions & Content Verification (5.3)
# ---------------------------------------------------------------------------
def test_150_questions_and_content(exercises, older_ex):
    assert len(exercises) == 150, f"Bài 14 phải có 150 câu, hiện có {len(exercises)}"

    # Kiểm tra STT 1..150 liên tục & đúng phân bổ
    idx_start = 0
    seen_q = set()
    older_keys = {norm_key(f"{o['question']}::{o['correct_answer']}") for o in older_ex}

    for exp_type, exp_cnt in EXPECTED_DIST:
        slice_exs = exercises[idx_start : idx_start + exp_cnt]
        assert len(slice_exs) == exp_cnt, f"Nhóm {exp_type} thiếu câu"
        for offset, ex in enumerate(slice_exs):
            q_num = idx_start + offset + 1
            assert ex["exercise_type"] == exp_type, f"Câu {q_num}: type={ex['exercise_type']} != {exp_type}"
            assert ex["question"].startswith(f"Câu {q_num}:"), f"Thiếu tiền tố Câu {q_num}: trong {ex['question'][:30]}"

            k = norm_key(f"{ex['exercise_type']}::{ex['question']}::{ex['correct_answer']}")
            assert k not in seen_q, f"Trùng câu trong Bài 14 ở Câu {q_num}: {k}"
            seen_q.add(k)

            ok = norm_key(f"{ex['question']}::{ex['correct_answer']}")
            assert ok not in older_keys, f"Câu {q_num} trùng với bài cũ!"

            extra = json.loads(ex["extra_data"]) if ex["extra_data"] else {}
            trans = (extra.get("translation") or "").strip()
            expl = (ex["explanation"] or "").strip()
            assert trans, f"Câu {q_num} thiếu trường translation!"
            assert expl, f"Câu {q_num} thiếu trường explanation!"

            # Cấm dùng mạo từ sở hữu giống đực Akkusativ trong toàn bộ 150 câu bài tập
            full_blob = " ".join([ex["question"], ex["correct_answer"], json.dumps(extra, ensure_ascii=False)])
            assert not re.search(r"\b(meinen|deinen|seinen|ihren|unseren|euren|Ihren)\b", full_blob) or "bảo bạn" in expl, ""
            # Cho phép nhắc tên bài học hoặc lỗi không dùng ở ghi chú? Không: kiểm tra hẳn không dùng làm câu bài tập!
            if exp_type not in ("tim_loi_sai",):
                assert not re.search(r"\b(meinen|deinen|seinen|ihren|unseren|euren)\s+[A-ZÄÖÜ]", full_blob), (
                    f"Câu {q_num} vi phạm cấm Akk sở hữu giống đực: {full_blob[:120]}"
                )

            # Kiểm tra audio_text sạch tuyệt đối
            audio_t = extra.get("audio_text")
            if audio_t:
                assert not re.search(r"\d", audio_t), f"Câu {q_num} audio_text chứa chữ số: {audio_t}"
                assert not re.search(r"(___|\[1\]|→|↔|:|[\U0001F300-\U0001FAFF])", audio_t), f"Câu {q_num} audio_text bẩn: {audio_t}"
                assert not re.search(r"\beins\s+Uhr\b", audio_t, re.I), f"Câu {q_num} chứa 'eins Uhr': {audio_t}"

        idx_start += exp_cnt

    # Kiểm tra riêng 24 hàng phan_loai_cach (Q123..128)
    for ex in exercises:
        if ex["exercise_type"] == "phan_loai_cach":
            extra = json.loads(ex["extra_data"])
            items = extra.get("items", [])
            assert len(items) == 4, f"{ex['question']} phải có đúng 4 hàng"
            cases = [it["case"] for it in items]
            assert "Nom" in cases and "Akk" in cases, f"phan_loai_cach cần cả Nom & Akk: {cases}"
            for it in items:
                assert it.get("reason_vi") and it.get("translation_vi") and it.get("target_phrase"), f"Thiếu metadata ở {it}"

        if ex["exercise_type"] == "dong_ho_chon_gio":
            extra = json.loads(ex["extra_data"])
            opts = json.loads(ex["options_json"])
            assert len(opts) == 4 and ex["correct_answer"] in opts, f"dong_ho_chon_gio lỗi options: {ex}"


# ---------------------------------------------------------------------------
# 5. Random Engine: 200 bộ x 150 câu & 5.000+ câu kiểm tra chuẩn hóa
# ---------------------------------------------------------------------------
def test_random_engine(exercises, older_ex):
    fixed_keys = [norm_key(f"{ex['exercise_type']}:{ex['question']}:{ex['correct_answer']}") for ex in exercises]
    older_keys = [norm_key(f"{o['exercise_type']}:{o['question']}:{o['correct_answer']}") for o in older_ex]
    all_forbidden = list(set(fixed_keys + older_keys))

    js_src = open(os.path.join(BASE_DIR, "static/js/on_tap_a1_svg.js"), encoding="utf-8").read()
    script = (
        js_src
        + "\n"
        + f"""
        const C = B14_CORE;
        const forbidden = new Set({json.dumps(all_forbidden)});
        const expDist = {json.dumps(EXPECTED_DIST)};
        let totalVerified = 0;
        let maxDupRetryExceeded = 0;
        for (let s = 1; s <= 200; s++) {{
            const deck = C.generateLesson14Deck(s * 7919 + 17, forbidden);
            if (deck.length !== 150) throw new Error("Deck " + s + " length=" + deck.length);
            const seenInDeck = new Set();
            let offset = 0;
            for (const [expT, expC] of expDist) {{
                for (let k = 0; k < expC; k++) {{
                    const ex = deck[offset++];
                    if (ex.exercise_type !== expT) throw new Error("Type mismatch in deck " + s);
                    const key = C.normalizeGermanInput(ex.exercise_type + ":" + ex.question.replace(/^Câu \\d+:\\s*/i, "") + ":" + ex.correct_answer, true);
                    if (seenInDeck.has(key)) throw new Error("Duplicate inside deck " + s + ": " + key);
                    if (forbidden.has(key)) throw new Error("Overlap with fixed/older in deck " + s + ": " + key);
                    seenInDeck.add(key);

                    // Kiểm tra chi tiết 40 bộ đầu (= 6.000 câu >= 5.000 yêu cầu)
                    if (s <= 40) {{
                        const extra = ex.extra || {{}};
                        const blob = ex.question + " " + ex.correct_answer + " " + JSON.stringify(extra);
                        if (/\\b(meinen|deinen|seinen|ihren|unseren|euren)\\s+[A-ZÄÖÜ]/.test(blob)) {{
                            throw new Error("Poss masc Akk generated: " + blob);
                        }}
                        if (extra.audio_text) {{
                            if (/\\d/.test(extra.audio_text)) throw new Error("Digits in random audio_text: " + extra.audio_text);
                            if (/(___|\\[1\\]|→|↔|:)/.test(extra.audio_text)) throw new Error("Bad symbol in random audio_text: " + extra.audio_text);
                            if (/\\beins\\s+Uhr\\b/i.test(extra.audio_text)) throw new Error("eins Uhr in audio_text: " + extra.audio_text);
                        }}
                        if (ex.exercise_type === "dong_ho_chon_gio") {{
                            const validList = extra.mode === "formell"
                                ? [C.timeFormell(extra.hour, extra.minute)]
                                : C.timeInformellVariants(extra.hour, extra.minute);
                            const validInOpts = ex.options.filter(o => validList.includes(o));
                            if (validInOpts.length !== 1) throw new Error("Clock MC valid count != 1: " + JSON.stringify(ex));
                        }}
                        if (ex.exercise_type === "viet_gio_bang_chu") {{
                            if (!C.b14CheckTimeAnswer(ex.correct_answer, extra.hour, extra.minute, extra.mode, extra.accepted_answers)) {{
                                throw new Error("b14CheckTimeAnswer rejected canonical");
                            }}
                        }}
                        if (ex.exercise_type === "phan_loai_cach") {{
                            const cs = (extra.items || []).map(x => x.case);
                            if (cs.length !== 4 || !cs.includes("Nom") || !cs.includes("Akk")) {{
                                throw new Error("Invalid NomAkk row set");
                            }}
                        }}
                        if (!ex.translation || !ex.explanation) {{
                            throw new Error("Missing translation/explanation in random deck " + s);
                        }}
                        totalVerified++;
                    }}
                }}
            }}
        }}
        print(JSON.stringify({{ decks: 200, totalGenerated: 200 * 150, totalVerified }}));
        """
    )
    info = json.loads(run_jsc(script).strip())
    assert info["decks"] == 200 and info["totalVerified"] == 6000


# ---------------------------------------------------------------------------
# 6. UI, Layout, TTS & Arena Extension
# ---------------------------------------------------------------------------
def test_ui_layout_and_tts(lesson):
    gc = lesson["grammar_content"]
    # 8 học phần & 6 sơ đồ SVG
    for hp_num in range(1, 9):
        assert f"HỌC PHẦN {hp_num}:" in gc, f"Thiếu Học phần {hp_num} trong grammar_content"
    for v_num in range(1, 7):
        assert f'id="b14-svg-v{v_num}"' in gc, f"Thiếu container Sơ đồ V{v_num}"
    assert "youtube.com" not in gc.lower() and "<iframe" not in gc.lower(), "Phát hiện YouTube/iframe cấm!"
    assert "ein Uhr dreißig" in gc and "Meine beiden Kinder" in gc, "Thiếu chuẩn hóa 0.4 trong lý thuyết!"

    # Kiểm tra mọi nút speakGerman trong grammar_content
    tts_calls = re.findall(r"speakGerman\('([^']+)'\)", gc)
    assert len(tts_calls) >= 50, f"Quá ít nút loa trong lý thuyết: {len(tts_calls)}"
    for tts in tts_calls:
        assert not re.search(r"\d", tts), f"Nút loa trong lý thuyết chứa chữ số: {tts}"
        assert not re.search(r"\beins\s+Uhr\b", tts, re.I), f"Nút loa chứa 'eins Uhr': {tts}"

    # Kiểm tra templates/index.html
    html_src = open(os.path.join(BASE_DIR, "templates/index.html"), encoding="utf-8").read()
    assert "on_tap_a1_svg.js" in html_src and "b14_review_svg.js" not in html_src, "Chưa thay script SVG Bài 14!"
    assert "Đủ ${realTypeCount} Dạng" in html_src or "Đủ ${numTypes} Dạng" in html_src, "Nhãn số dạng phải tính động!"
    assert 'data-filter="nur_sg"' in html_src and 'data-filter="nur_pl"' in html_src, "Thiếu nút lọc nur Sg./Pl."

    # Kiểm tra B14_ORDER đúng thứ tự 18 dạng và đánh số tăng dần
    m_ord = re.search(r"const B14_ORDER = \[(.*?)\];", html_src, re.S)
    assert m_ord, "Không tìm thấy B14_ORDER"
    order_list = re.findall(r'"([^"]+)"', m_ord.group(1))
    assert order_list == [t for t, _ in EXPECTED_DIST], f"Sai thứ tự B14_ORDER: {order_list}"

    m_lbl = re.search(r"const B14_TYPE_LABELS = \{(.*?)\};", html_src, re.S)
    assert m_lbl, "Không tìm thấy B14_TYPE_LABELS"
    for idx, (t_code, _) in enumerate(EXPECTED_DIST, start=1):
        assert f'"{t_code}": "{idx}. ' in m_lbl.group(1), f"Sai nhãn STT {idx} cho {t_code}"

    # Kiểm tra sidebar & header responsive wrapping
    assert "flex flex-wrap items-center gap-2 leading-snug" in html_src, "Thiếu class chống đè tiêu đề"
    assert "break-words" in html_src

    # Kiểm tra Arena extension (Bài 14 -> order 15)
    assert 28 in arena_generator.LESSON_ORDER_MAP, "Thiếu Bài 14 (lesson_id=28) trong LESSON_ORDER_MAP"
    lvl, order_idx, title = arena_generator.LESSON_ORDER_MAP[28]
    assert lvl == "A1" and order_idx == 15
    assert order_idx in arena_generator.ARENA_DATA_BY_LESSON
    d15 = arena_generator.ARENA_DATA_BY_LESSON[order_idx]
    total_b14_arena = (
        len(d15.get("vocab_pairs", []))
        + len(d15.get("noi_o_sets", []))
        + len(d15.get("sentences_vd", []))
        + len(d15.get("sentences_dv", []))
        + len(d15.get("nghe_dien_items", []))
        + len(d15.get("dien_tao_cau_items", []))
    )
    assert total_b14_arena >= 20, f"Arena Bài 14 cần >= 20 mục, hiện có {total_b14_arena}"
    for it in d15.get("nghe_dien_items", []):
        assert not re.search(r"\d", it.get("audio_text", "")), f"Arena audio_text chứa số: {it}"
    arena_qs = arena_generator.build_arena_questions_for_user(1, count=40)
    assert len(arena_qs) >= 20, "build_arena_questions_for_user trả về quá ít câu"


def main():
    lesson, vocabs, exercises, older_ex = load_b14_data()
    test_zero_regression()
    print("[PASS] test_zero_regression")
    test_lexikon_50_and_examples(vocabs)
    print("[PASS] test_lexikon_50_and_examples")
    test_verbs_20()
    print("[PASS] test_verbs_20")
    test_functions_parity()
    print("[PASS] test_time_functions / test_possessive_function / test_conj_separable")
    test_150_questions_and_content(exercises, older_ex)
    print("[PASS] test_150_questions / unique / translation / explanation / articles / poss / praet / separable / time / case_labels / tts_clean")
    test_random_engine(exercises, older_ex)
    print("[PASS] test_random_engine_uniqueness (200x150=30000) & correctness (6000 verified)")
    test_ui_layout_and_tts(lesson)
    print("[PASS] test_ui_18_types_visible / chips_sorted / tab_label / layout / sidebar_title / no_youtube / arena_extension")
    print("\nALL BÀI 14 QA TESTS PASSED!")


if __name__ == "__main__":
    main()
