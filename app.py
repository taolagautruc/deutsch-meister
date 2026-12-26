import json
import os
import re
import uuid
import urllib.parse
import urllib.request
from datetime import datetime, timezone, timedelta
from flask import Flask, jsonify, request, render_template, Response, session
from werkzeug.security import generate_password_hash, check_password_hash
from database import get_connection, init_db
from arena_generator import build_arena_questions_for_user, get_user_allowed_lessons

VN_TZ = timezone(timedelta(hours=7))

def get_vn_today_str():
    """Trả về ngày hiện tại theo chuẩn YYYY-MM-DD theo múi giờ Việt Nam (UTC+7)"""
    return datetime.now(VN_TZ).strftime("%Y-%m-%d")

def ensure_question_number(orig_question: str, new_question_body: str = None, fallback_index: int = None) -> str:
    """
    Bảo toàn và chuẩn hóa tiền tố 'Câu <số> ' cho mọi câu hỏi bài tập.
    """
    target = new_question_body if new_question_body is not None else orig_question
    if not target:
        return target or ""
    src = orig_question.strip() if orig_question else ""
    match = re.match(r"^(Câu\s+\d+\s*)", src, re.IGNORECASE)
    prefix = match.group(1) if match else (f"Câu {fallback_index} " if fallback_index else "")
    
    if prefix and not re.match(r"^Câu\s+\d+", target.strip(), re.IGNORECASE):
        return f"{prefix.strip()} {target.strip()}"
    return target

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "deutsch-meister-arena-2026-super-secret-key-120s")
app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'
app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(days=365)
app.config['SEND_FILE_MAX_AGE_DEFAULT'] = 0
app.config['TEMPLATES_AUTO_RELOAD'] = True
app.jinja_env.auto_reload = True
app.json.ensure_ascii = False

def ensure_db_initialized():
    """Tự động kiểm tra và khởi tạo dữ liệu nếu chạy trên máy chủ mới (Render/Cloud)"""
    try:
        from database import init_db, get_connection, is_postgres
        init_db()
        conn = get_connection()
        cursor = conn.cursor()
        
        if not is_postgres():
            # Đảm bảo bảng exercises có cột extra_data
            cursor.execute("PRAGMA table_info(exercises);")
            columns = [col["name"] for col in cursor.fetchall()]
            if "extra_data" not in columns:
                cursor.execute("ALTER TABLE exercises ADD COLUMN extra_data TEXT;")
                conn.commit()

            # Đảm bảo bảng users có cột token và updated_at
            cursor.execute("PRAGMA table_info(users);")
            u_cols = [col["name"] for col in cursor.fetchall()]
            if "token" not in u_cols:
                cursor.execute("ALTER TABLE users ADD COLUMN token TEXT;")
                conn.commit()
            if "updated_at" not in u_cols:
                cursor.execute("ALTER TABLE users ADD COLUMN updated_at TIMESTAMP;")
                conn.commit()

            # Đảm bảo bảng user_studied_lessons có cột correct_exercises
            cursor.execute("PRAGMA table_info(user_studied_lessons);")
            usl_cols = [col["name"] for col in cursor.fetchall()]
            if "correct_exercises" not in usl_cols:
                cursor.execute("ALTER TABLE user_studied_lessons ADD COLUMN correct_exercises TEXT DEFAULT '[]';")
                conn.commit()

        cursor.execute("SELECT COUNT(*) as cnt FROM lessons WHERE title LIKE 'Bài 1 (P1)%';")
        has_b1_p1 = cursor.fetchone()["cnt"] > 0
        if not has_b1_p1:
            from lessons.a1.seed_a1_b1_p1 import seed_lesson_1_part_1
            seed_lesson_1_part_1()
        else:
            cursor.execute("SELECT COUNT(*) as cnt FROM vocabularies WHERE lesson_id = 14 AND german_word = 'Sport' AND vietnamese_meaning LIKE '%kein Plural%';")
            if cursor.fetchone()["cnt"] == 0:
                from lessons.a1.seed_a1_b1_p1 import seed_lesson_1_part_1
                seed_lesson_1_part_1()
            else:
                cursor.execute("SELECT grammar_content FROM lessons WHERE id = 14;")
                b1_row = cursor.fetchone()
                b1_gc = (b1_row["grammar_content"] or "") if b1_row else ""
                if (
                    b1_row
                    and (
                        'text-slate-500 lowercase">(sử dụng đại từ "Sie"' in b1_gc
                        or '4. Mẫu Câu Giới Thiệu Bản Thân (5 Mẫu Cơ Bản)' not in b1_gc
                        or 'or / ohr' not in b1_gc
                        or 'tổ hợp <b>chs</b>' not in b1_gc
                        or 'ce (tsê)' not in b1_gc
                        or 'đọc như dê' in b1_gc
                        or 'justify-start gap-2' not in b1_gc
                        or 'lg:grid-cols-5 xl:grid-cols-6' not in b1_gc
                        or 'Thường bỏ <i>und</i> sau hundert/tausend' not in b1_gc
                        or '🔊 Zahn, Zoo, zehn</button>' in b1_gc
                        or "speakGerman('B')" in b1_gc
                    )
                ):
                    from lessons.a1.seed_a1_b1_p1 import build_b1_p1_grammar_html
                    cursor.execute("UPDATE lessons SET grammar_content = ? WHERE id = 14;", (build_b1_p1_grammar_html(),))
                    conn.commit()
                cursor.execute("SELECT id FROM vocabularies WHERE lesson_id = 14 AND german_word = 'Tor' AND example_sentence LIKE '%Cổng Brandenburger%';")
                if cursor.fetchone():
                    cursor.execute(
                        "UPDATE vocabularies SET example_sentence = ? WHERE lesson_id = 14 AND german_word = 'Tor';",
                        ("Das Brandenburger Tor ist in Berlin. (Cổng Brandenburg ở Berlin.)",),
                    )
                    conn.commit()
                cursor.execute(
                    """
                    SELECT COUNT(*) as cnt FROM exercises
                    WHERE lesson_id = 14 AND (
                        question LIKE '%nguyên âm đôi ''ie''%'
                        OR question LIKE '%Điền tính từ sở hữu%'
                        OR question LIKE '%Chuyển chữ số tiếng Đức%'
                        OR question LIKE '%Die Küche%'
                        OR question LIKE '%[Sắp xếp câu hội thoại]%'
                        OR question LIKE '%đoạn hội thoại trên, Anna%'
                        OR question LIKE '%Câu 45 [Viết số 2 chữ số%'
                        OR question LIKE '%(ví dụ: 67)%'
                        OR question LIKE '%Câu 10 [Random Đọc Số]: Cách viết tiếng Đức chính xác của số 21%'
                        OR question LIKE '%Câu 49 [Viết số 4 chữ số (Random)]: Hãy viết số 1234%'
                        OR correct_answer LIKE '%Việt Nam%'
                        OR correct_answer LIKE '%Ich heiße Anna. / Ich bin Anna.%'
                        OR explanation NOT LIKE '%`%'
                    );
                    """
                )
                if cursor.fetchone()["cnt"] > 0:
                    from lessons.a1.seed_a1_b1_p1 import seed_lesson_1_part_1
                    seed_lesson_1_part_1()
                else:
                    cursor.execute(
                        """
                        SELECT id, extra_data FROM exercises
                        WHERE lesson_id = 14 AND (
                            question LIKE 'Câu 38 %'
                            OR question LIKE 'Câu 43 %'
                            OR question LIKE 'Câu 44 %'
                            OR question LIKE 'Câu 46 %'
                            OR question LIKE 'Câu 47 %'
                            OR question LIKE 'Câu 48 %'
                            OR question LIKE 'Câu 49 %'
                        );
                        """
                    )
                    b1_word_num_rows = cursor.fetchall()
                    updated_b1_word_num = False
                    for wn_row in b1_word_num_rows:
                        try:
                            wn_extra = json.loads(wn_row["extra_data"]) if wn_row["extra_data"] else {}
                        except Exception:
                            wn_extra = {}
                        if not wn_extra.get("strict_word_number"):
                            wn_extra["strict_word_number"] = True
                            for acc_k in ("accepted_answers", "silent_accepted_answers"):
                                if isinstance(wn_extra.get(acc_k), list):
                                    wn_extra[acc_k] = [a for a in wn_extra[acc_k] if not re.search(r"\d", str(a))]
                            cursor.execute(
                                "UPDATE exercises SET extra_data = ? WHERE id = ?;",
                                (json.dumps(wn_extra, ensure_ascii=False), wn_row["id"]),
                            )
                            updated_b1_word_num = True
                    if updated_b1_word_num:
                        conn.commit()
            
        cursor.execute("SELECT COUNT(*) as cnt FROM lessons WHERE title LIKE 'Bài 1 (P2)%';")
        has_b1_p2 = cursor.fetchone()["cnt"] > 0
        if not has_b1_p2:
            from lessons.a1.seed_a1_b1_p2 import seed_lesson_1_part_2
            seed_lesson_1_part_2()
        else:
            cursor.execute("SELECT COUNT(*) as cnt FROM vocabularies WHERE lesson_id = 15 AND german_word = 'Milch' AND vietnamese_meaning LIKE '%kein Plural%';")
            if cursor.fetchone()["cnt"] == 0:
                from lessons.a1.seed_a1_b1_p2 import seed_lesson_1_part_2
                seed_lesson_1_part_2()
            else:
                cursor.execute("SELECT grammar_content FROM lessons WHERE id = 15;")
                b1p2_row = cursor.fetchone()
                b1p2_gc = (b1p2_row["grammar_content"] or "") if b1p2_row else ""
                if (
                    b1p2_row
                    and (
                        'ở Đức, Áo và Thụy Sĩ' in b1p2_gc
                        or '(không có -t)' in b1p2_gc
                        or 'Frau Bui;' in b1p2_gc
                        or 'sie trinken, sie sind' in b1p2_gc
                        or '1. Gốc kết thúc -s, -ss, -ß, -z, -x' not in b1p2_gc
                        or '2. Quy tắc Vị trí số 2 (Position 2):' not in b1p2_gc
                        or 'giữ nguyên mẫu (-en / -n)' not in b1p2_gc
                    )
                ):
                    from lessons.a1.seed_a1_b1_p2 import build_b1_p2_grammar_html
                    cursor.execute("UPDATE lessons SET grammar_content = ? WHERE id = 15;", (build_b1_p2_grammar_html(),))
                    conn.commit()
                cursor.execute(
                    """
                    SELECT COUNT(*) as cnt FROM vocabularies
                    WHERE lesson_id = 15 AND (
                        (german_word = 'Zucker' AND vietnamese_meaning NOT LIKE '%thường không%')
                        OR (german_word = 'Euro' AND vietnamese_meaning NOT LIKE '%5 Euro%')
                        OR (german_word = 'viel' AND article = 'Trạng từ')
                        OR (german_word = 'möchten' AND vietnamese_meaning NOT LIKE '%Konjunktiv II%')
                    );
                    """
                )
                if cursor.fetchone()["cnt"] > 0:
                    from lessons.a1.seed_a1_b1_p2 import build_b1_p2_vocabs
                    cursor.execute("DELETE FROM vocabularies WHERE lesson_id = 15;")
                    cursor.executemany(
                        "INSERT INTO vocabularies (lesson_id, german_word, article, vietnamese_meaning, example_sentence) VALUES (?, ?, ?, ?, ?);",
                        build_b1_p2_vocabs(15),
                    )
                    conn.commit()
                cursor.execute(
                    """
                    SELECT COUNT(*) as cnt FROM exercises
                    WHERE lesson_id = 15 AND (
                        question LIKE '%Cho trà không đường, làm ơn.%'
                        OR question LIKE '%Câu 44 [Sắp xếp khung câu Satzklammer]%'
                        OR question LIKE '%Câu 45 [Sắp xếp khung câu Satzklammer]%'
                        OR question LIKE '%(ví dụ: 12,89)%'
                        OR (question LIKE '%Câu 32%' AND question LIKE '%(ví dụ: 4,50)%')
                        OR correct_answer LIKE '%Das macht 6,80 Euro.%'
                        OR correct_answer LIKE '%drei Euro neunundneunzig / 3,99%'
                        OR explanation NOT LIKE '%`%'
                    );
                    """
                )
                if cursor.fetchone()["cnt"] > 0:
                    from lessons.a1.seed_a1_b1_p2 import seed_lesson_1_part_2
                    seed_lesson_1_part_2()
            
        cursor.execute("SELECT id FROM lessons WHERE title LIKE 'Bài 2%' LIMIT 1;")
        row_b2 = cursor.fetchone()
        need_reseed_b2 = not bool(row_b2)
        if row_b2:
            b2_id = row_b2["id"]
            cursor.execute("SELECT id FROM exercises WHERE lesson_id = ? AND question LIKE '%ở cách 1%' LIMIT 1;", (b2_id,))
            if cursor.fetchone():
                need_reseed_b2 = True
            cursor.execute("SELECT COUNT(*) as cnt FROM vocabularies WHERE lesson_id = ? AND german_word = 'Papier' AND vietnamese_meaning LIKE '%kein Plural%';", (b2_id,))
            if cursor.fetchone()["cnt"] == 0:
                need_reseed_b2 = True
            cursor.execute(
                """
                SELECT COUNT(*) as cnt FROM exercises
                WHERE lesson_id = ? AND (
                    question LIKE '%an die Tafel ___%'
                    OR question LIKE '%Câu 20 [Mạo từ & Phủ định%'
                    OR question LIKE '%Câu 44 [Sắp xếp%'
                    OR question LIKE '%Câu 45 [Sắp xếp%'
                    OR question LIKE '%[Mạo từ Sở Hữu (Random)]%'
                    OR question LIKE '%Điền 2 từ mạo từ%'
                    OR question LIKE '%cây bút bi (Kuli) trên bàn%'
                    OR correct_answer LIKE '%Kannst du das bitte buchstabieren%'
                    OR correct_answer LIKE '%Tische, Stühle / Tische und Stühle / Stühle, Tische%'
                    OR explanation NOT LIKE '%`%'
                );
                """,
                (b2_id,),
            )
            if cursor.fetchone()["cnt"] > 0:
                need_reseed_b2 = True
        if need_reseed_b2:
            from lessons.a1.seed_a1_b2 import seed_lesson_2
            seed_lesson_2()
        elif row_b2:
            b2_id = row_b2["id"]
            cursor.execute("SELECT grammar_content FROM lessons WHERE id = ?;", (b2_id,))
            b2_row = cursor.fetchone()
            b2_gc = (b2_row["grammar_content"] or "") if b2_row else ""
            if (
                b2_row
                and (
                    'Hậu tố luôn mang giống đực:' in b2_gc
                    or 'Hậu tố luôn mang giống cái (100%):' in b2_gc
                    or 'Hậu tố luôn mang giống trung:' in b2_gc
                    or 'Nhóm cấu tạo luôn mang giống trung:' in b2_gc
                    or 'Können Sie das bitte ...?' in b2_gc
                    or 'min-w-[125px]' not in b2_gc
                )
            ):
                from lessons.a1.seed_a1_b2 import build_b2_grammar_html
                cursor.execute("UPDATE lessons SET grammar_content = ? WHERE id = ?;", (build_b2_grammar_html(), b2_id))
                conn.commit()
            cursor.execute(
                """
                SELECT COUNT(*) as cnt FROM vocabularies
                WHERE lesson_id = ? AND (
                    article = 'Verb'
                    OR (german_word = 'Erlaubnis' AND vietnamese_meaning NOT LIKE '%hiếm dùng%')
                );
                """,
                (b2_id,),
            )
            has_old_b2_vocab = cursor.fetchone()["cnt"] > 0
            cursor.execute("SELECT COUNT(*) as cnt FROM vocabularies WHERE lesson_id = ? AND german_word = 'erklären';", (b2_id,))
            has_erklaeren = cursor.fetchone()["cnt"] > 0
            if has_old_b2_vocab or not has_erklaeren:
                from lessons.a1.seed_a1_b2 import build_b2_vocabs
                cursor.execute("DELETE FROM vocabularies WHERE lesson_id = ?;", (b2_id,))
                cursor.executemany(
                    "INSERT INTO vocabularies (lesson_id, german_word, article, vietnamese_meaning, example_sentence) VALUES (?, ?, ?, ?, ?);",
                    build_b2_vocabs(b2_id),
                )
                conn.commit()

        cursor.execute("SELECT id FROM lessons WHERE title LIKE 'Bài 3%' LIMIT 1;")
        row_b3 = cursor.fetchone()
        need_reseed_b3 = not bool(row_b3)
        if row_b3:
            b3_id = row_b3["id"]
            cursor.execute("SELECT id FROM exercises WHERE lesson_id = ? AND (question LIKE '%ở Dativ%' OR question LIKE '%cho quốc gia có mạo từ giống cái%') LIMIT 1;", (b3_id,))
            if cursor.fetchone():
                need_reseed_b3 = True
            cursor.execute("SELECT COUNT(*) as cnt FROM vocabularies WHERE lesson_id = ? AND german_word = 'USA' AND vietnamese_meaning LIKE '%nur Plural%';", (b3_id,))
            if cursor.fetchone()["cnt"] == 0:
                need_reseed_b3 = True
            cursor.execute(
                """
                SELECT COUNT(*) as cnt FROM exercises
                WHERE lesson_id = ? AND (
                    question LIKE '%Hai Phong liegt ___ von Vietnam%'
                    OR question LIKE '%Long An liegt%'
                    OR question LIKE '%cho chủ ngữ trong ngoặc%'
                    OR question LIKE '%Hãy chuyển câu trần thuật sang câu hỏi tương ứng:%'
                    OR question LIKE '%Köln liegt im Westen von Deutschland.%'
                    OR correct_answer LIKE '%westlich / im Westen%'
                    OR correct_answer LIKE '%Đà Nẵng liegt%'
                    OR correct_answer LIKE '%Ist sie eine Lehrerin?%'
                    OR correct_answer LIKE '%Hai Phong liegt nordöstlich von Vietnam%'
                    OR explanation NOT LIKE '%`%'
                );
                """,
                (b3_id,),
            )
            if cursor.fetchone()["cnt"] > 0:
                need_reseed_b3 = True
        if need_reseed_b3:
            from lessons.a1.seed_a1_b3 import seed_lesson_3
            seed_lesson_3()
        elif row_b3:
            b3_id = row_b3["id"]
            cursor.execute("SELECT grammar_content FROM lessons WHERE id = ?;", (b3_id,))
            b3_row = cursor.fetchone()
            b3_gc = (b3_row["grammar_content"] or "") if b3_row else ""
            if (
                b3_row
                and (
                    'westlich von</b> Frankfurt' in b3_gc
                    or 'Lang Son liegt' not in b3_gc
                    or 'Rätoromanisch' not in b3_gc
                    or 'Liebe Anna, lieber Marc,' not in b3_gc
                    or 'er/sie/es hatte, wir hatten, ihr hattet, sie/Sie hatten' not in b3_gc
                    or 'in die Schweiz' not in b3_gc
                )
            ):
                from lessons.a1.seed_a1_b3 import build_b3_grammar_html
                cursor.execute("UPDATE lessons SET grammar_content = ? WHERE id = ?;", (build_b3_grammar_html(), b3_id))
                conn.commit()
            cursor.execute(
                """
                SELECT COUNT(*) as cnt FROM vocabularies
                WHERE lesson_id = ? AND (
                    article = 'Verb'
                    OR article = '—'
                    OR (german_word IN ('USA', 'Niederlande') AND article != 'die (Pl.)')
                    OR (german_word = 'Mitte' AND vietnamese_meaning LIKE '%Plural selten%')
                );
                """,
                (b3_id,),
            )
            if cursor.fetchone()["cnt"] > 0:
                from lessons.a1.seed_a1_b3 import build_b3_vocabs
                cursor.execute("DELETE FROM vocabularies WHERE lesson_id = ?;", (b3_id,))
                cursor.executemany(
                    "INSERT INTO vocabularies (lesson_id, german_word, article, vietnamese_meaning, example_sentence) VALUES (?, ?, ?, ?, ?);",
                    build_b3_vocabs(b3_id),
                )
                conn.commit()

        cursor.execute("SELECT id FROM lessons WHERE title LIKE 'Bài 4:%' LIMIT 1;")
        row_b4 = cursor.fetchone()
        need_reseed_b4 = not bool(row_b4)
        if row_b4:
            b4_id = row_b4["id"]
            cursor.execute("SELECT COUNT(*) as cnt FROM exercises WHERE lesson_id = ?;", (b4_id,))
            if cursor.fetchone()["cnt"] != 125:
                need_reseed_b4 = True
            cursor.execute("SELECT id FROM exercises WHERE lesson_id = ? AND (question LIKE '%trước danh từ giống%' OR question LIKE '%(der Schlüssel)%' OR question LIKE '%„%' OR question LIKE '%“%' OR explanation LIKE '%`ein →`%' OR explanation LIKE '%**ein**%' OR question LIKE '%Bẫy giữ `e` (`euer`)%' OR (exercise_type = 'phan_loai_cach' AND question LIKE '%a) **%')) LIMIT 1;", (b4_id,))
            if cursor.fetchone():
                need_reseed_b4 = True
            cursor.execute("SELECT COUNT(*) as cnt FROM exercises WHERE lesson_id = ? AND question LIKE 'Câu 57:%Balkon%';", (b4_id,))
            if cursor.fetchone()["cnt"] > 0:
                need_reseed_b4 = True
            cursor.execute("SELECT COUNT(*) as cnt FROM vocabularies WHERE lesson_id = ? AND german_word = 'Stock' AND vietnamese_meaning LIKE '%die Stockwerke%';", (b4_id,))
            if cursor.fetchone()["cnt"] == 0:
                need_reseed_b4 = True
        if need_reseed_b4:
            from lessons.a1.seed_a1_b4 import seed_lesson_4
            seed_lesson_4()
        elif row_b4:
            b4_id = row_b4["id"]
            cursor.execute("SELECT grammar_content FROM lessons WHERE id = ?;", (b4_id,))
            b4_row = cursor.fetchone()
            b4_gc = (b4_row["grammar_content"] or "") if b4_row else ""
            if (
                b4_row
                and (
                    '90% mạo từ giữ nguyên' in b4_gc
                    or '<i>Wir haben <b>ein</b> Haus.' in b4_gc
                    or 'thay thế danh từ theo giống (Er / Sie / Es)' in b4_gc
                    or 'Nghe toàn bộ bức thư' not in b4_gc
                    or '(Cách 1 – Nominativ)' not in b4_gc
                    or 'das Möbelstück' not in b4_gc
                )
            ):
                from lessons.a1.seed_a1_b4 import build_b4_grammar_html
                cursor.execute("UPDATE lessons SET grammar_content = ? WHERE id = ?;", (build_b4_grammar_html(), b4_id))
                conn.commit()
            cursor.execute(
                """
                SELECT COUNT(*) as cnt FROM vocabularies
                WHERE lesson_id = ? AND (
                    article = 'Adj.'
                    OR (german_word = 'Möbel' AND vietnamese_meaning NOT LIKE '%das Möbelstück%')
                );
                """,
                (b4_id,),
            )
            has_old_b4_vocab = cursor.fetchone()["cnt"] > 0
            cursor.execute("SELECT COUNT(*) as cnt FROM vocabularies WHERE lesson_id = ? AND german_word IN ('leise', 'günstig', 'finden', 'brauchen', 'suchen', 'kaufen');", (b4_id,))
            has_new_b4_vocab = cursor.fetchone()["cnt"] == 6
            if has_old_b4_vocab or not has_new_b4_vocab:
                from lessons.a1.seed_a1_b4 import build_b4_vocabs
                cursor.execute("DELETE FROM vocabularies WHERE lesson_id = ?;", (b4_id,))
                cursor.executemany(
                    "INSERT INTO vocabularies (lesson_id, german_word, article, vietnamese_meaning, example_sentence) VALUES (?, ?, ?, ?, ?);",
                    build_b4_vocabs(b4_id),
                )
                conn.commit()

        cursor.execute("SELECT COUNT(*) as cnt FROM lessons WHERE title LIKE 'Bài 5%';")
        has_b5 = cursor.fetchone()["cnt"] > 0
        if not has_b5:
            from lessons.a1.seed_a1_b5 import seed_lesson_5
            seed_lesson_5()
        else:
            cursor.execute("SELECT extra_data FROM exercises WHERE lesson_id = 19 AND question LIKE '%Câu 28%' LIMIT 1;")
            b5_ex28 = cursor.fetchone()
            cursor.execute("SELECT correct_answer, explanation FROM exercises WHERE lesson_id = 19 AND question LIKE '%Câu 35%' LIMIT 1;")
            b5_ex35 = cursor.fetchone()
            if not b5_ex28 or '8 giờ 15 phút' not in (b5_ex28["extra_data"] or '') or not b5_ex35 or b5_ex35["correct_answer"] != 'macht / auf' or 'abschließen' not in (b5_ex35["explanation"] or ''):
                from lessons.a1.seed_a1_b5 import seed_lesson_5
                seed_lesson_5()

        cursor.execute("SELECT id FROM lessons WHERE title LIKE 'Bài 6%' LIMIT 1;")
        row_b6 = cursor.fetchone()
        need_reseed_b6 = not bool(row_b6)
        if row_b6:
            b6_id = row_b6["id"]
            cursor.execute("""
                SELECT id FROM exercises 
                WHERE lesson_id = ? 
                AND (
                    question LIKE '%(die Haltestelle)%' OR question LIKE '%(das Fahrrad)%'
                    OR question LIKE '%ở Cách 1%' OR question LIKE '%ở Cách 3%'
                )
                LIMIT 1;
            """, (b6_id,))
            if cursor.fetchone():
                need_reseed_b6 = True
            cursor.execute("SELECT explanation FROM exercises WHERE lesson_id = ? AND question LIKE '%Câu 58%' LIMIT 1;", (b6_id,))
            row_q58_exp = cursor.fetchone()
            if row_q58_exp and ('Nối chính xác 100%' in (row_q58_exp["explanation"] or '') or 'die U-Bahn' not in (row_q58_exp["explanation"] or '')):
                need_reseed_b6 = True
            cursor.execute("SELECT explanation FROM exercises WHERE lesson_id = ? AND question LIKE '%Câu 43%' LIMIT 1;", (b6_id,))
            row_q43 = cursor.fetchone()
            if row_q43 and ('$\\rightarrow$' in (row_q43["explanation"] or '') or 'NHÓM' in (row_q43["explanation"] or '')):
                need_reseed_b6 = True
            cursor.execute("SELECT COUNT(*) as cnt FROM vocabularies WHERE lesson_id = ? AND german_word = 'Post' AND vietnamese_meaning LIKE '%kein Plural%';", (b6_id,))
            if cursor.fetchone()["cnt"] == 0:
                need_reseed_b6 = True

        if need_reseed_b6:
            from lessons.a1.seed_a1_b6 import seed_lesson_6
            seed_lesson_6()

        cursor.execute("SELECT id FROM lessons WHERE title LIKE 'Bài 7%' LIMIT 1;")
        row_b7 = cursor.fetchone()
        need_reseed_b7 = not bool(row_b7)
        if row_b7:
            b7_id = row_b7["id"]
            cursor.execute("""
                SELECT id FROM exercises 
                WHERE lesson_id = ? 
                AND (
                    question LIKE '%(der Sportler)%' OR question LIKE '%(der Supermarkt)%' 
                    OR question LIKE '%(das Bett)%' OR question LIKE '%(die Werkstatt)%' 
                    OR question LIKE '%(die Ärztin)%' OR question LIKE '%(der Blumenstrauß)%' 
                    OR question LIKE '%(der Regenschirm)%' OR question LIKE '%(der Kollege)%'
                    OR question LIKE '%ở Cách 4%' OR question LIKE '%ở Cách 3%'
                    OR (exercise_type = 'dich_nghia_dv' AND extra_data LIKE '%der Taxifahrer%')
                )
                AND question NOT LIKE '%Câu 66%'
                LIMIT 1;
            """, (b7_id,))
            if cursor.fetchone():
                need_reseed_b7 = True
            cursor.execute("SELECT example_sentence FROM vocabularies WHERE lesson_id = ? AND german_word LIKE '%Patient%' LIMIT 1;", (b7_id,))
            row_pat = cursor.fetchone()
            if not row_pat or 'kranken Patienten' not in (row_pat["example_sentence"] or ''):
                need_reseed_b7 = True
            cursor.execute("""
                SELECT id FROM exercises 
                WHERE lesson_id = ? 
                AND exercise_type = 'noi_o'
                AND (
                    extra_data LIKE '%(cô ấy)%' 
                    OR extra_data LIKE '%(in + dem)%'
                    OR extra_data LIKE '%(Akkusativ - tân ngữ%'
                    OR extra_data LIKE '%Nối các cặp tương ứng giữa 2 cột.%'
                    OR extra_data LIKE '%Nối chủ ngữ với dạng chia đúng của động từ khuyết thiếu.%'
                    OR extra_data LIKE '%Maskulinum: der Stuhl%'
                    OR extra_data LIKE '%gehen + der Supermarkt%'
                    OR question LIKE '%Câu 65: Ghép hành động%'
                    OR question LIKE '%Câu 66: Ghép danh từ theo Giống%'
                    OR extra_data LIKE '%der Klinik%'
                    OR extra_data LIKE '%des Patienten%'
                    OR extra_data LIKE '%dringende E-Mail%'
                    OR extra_data LIKE '%Thợ cơ điện tử%'
                    OR extra_data LIKE '%hành khách%'
                    OR explanation LIKE '%bắt buộc đi với Dativ số nhiều%'
                    OR extra_data LIKE '%rất freundlich%'
                    OR extra_data NOT LIKE '%Điện thoại thì rất quan trọng%'
                )
                LIMIT 1;
            """, (b7_id,))
            if cursor.fetchone():
                need_reseed_b7 = True
        if need_reseed_b7:
            from lessons.a1.seed_a1_b7 import seed_lesson_7
            seed_lesson_7()

        cursor.execute("SELECT id, grammar_content FROM lessons WHERE title LIKE 'Bài 8%' LIMIT 1;")
        row_b8 = cursor.fetchone()
        need_reseed_b8 = not bool(row_b8)
        if row_b8:
            b8_id = row_b8["id"]
            if "và hören" in (row_b8["grammar_content"] or '') or "und dort links" not in (row_b8["grammar_content"] or ''):
                need_reseed_b8 = True
            cursor.execute("SELECT COUNT(*) as cnt FROM exercises WHERE lesson_id = ?;", (b8_id,))
            cnt_row = cursor.fetchone()
            if not cnt_row or cnt_row["cnt"] < 100:
                need_reseed_b8 = True
            cursor.execute("SELECT COUNT(*) as cnt FROM vocabularies WHERE lesson_id = ?;", (b8_id,))
            cnt_v = cursor.fetchone()
            if not cnt_v or cnt_v["cnt"] < 50:
                need_reseed_b8 = True
            cursor.execute("SELECT explanation FROM exercises WHERE lesson_id = ? AND question LIKE '%Câu 51%' LIMIT 1;", (b8_id,))
            row_q51 = cursor.fetchone()
            if not row_q51 or 'bis zu' not in (row_q51["explanation"] or ''):
                need_reseed_b8 = True
            cursor.execute("SELECT correct_answer FROM exercises WHERE lesson_id = ? AND question LIKE '%Câu 52%' LIMIT 1;", (b8_id,))
            row_q52 = cursor.fetchone()
            if not row_q52 or 'để vào' in (row_q52["correct_answer"] or '') or 'vào khu phố mới' not in (row_q52["correct_answer"] or ''):
                need_reseed_b8 = True
            cursor.execute("SELECT correct_answer FROM exercises WHERE lesson_id = ? AND question LIKE '%Câu 56%' LIMIT 1;", (b8_id,))
            row_q56 = cursor.fetchone()
            if not row_q56 or 'Xin lỗi Ngài' in (row_q56["correct_answer"] or '') or 'Xin lỗi quý vị' not in (row_q56["correct_answer"] or ''):
                need_reseed_b8 = True
            cursor.execute("SELECT extra_data FROM exercises WHERE lesson_id = ? AND question LIKE '%Câu 53%' LIMIT 1;", (b8_id,))
            row_q53 = cursor.fetchone()
            if not row_q53 or '2 tiếng' in (row_q53["extra_data"] or ''):
                need_reseed_b8 = True
            cursor.execute("SELECT question FROM exercises WHERE lesson_id = ? AND question LIKE '%Câu 58%' LIMIT 1;", (b8_id,))
            row_q58 = cursor.fetchone()
            if not row_q58 or 'Tình huống của Khách du lịch' in (row_q58["question"] or '') or 'câu hỏi đường phù hợp' not in (row_q58["question"] or ''):
                need_reseed_b8 = True
            cursor.execute("SELECT question FROM exercises WHERE lesson_id = ? AND question LIKE '%Câu 61%' LIMIT 1;", (b8_id,))
            row_q61 = cursor.fetchone()
            if not row_q61 or 'Nhóm Địa danh' in (row_q61["question"] or '') or 'chỗ trống' not in (row_q61["question"] or ''):
                need_reseed_b8 = True
            cursor.execute("SELECT question FROM exercises WHERE lesson_id = ? AND question LIKE '%Câu 60%' LIMIT 1;", (b8_id,))
            row_q60 = cursor.fetchone()
            if not row_q60 or 'bis zu' in (row_q60["question"] or ''):
                need_reseed_b8 = True
            cursor.execute("SELECT extra_data FROM exercises WHERE lesson_id = ? AND question LIKE '%Câu 62%' LIMIT 1;", (b8_id,))
            row_q62 = cursor.fetchone()
            if not row_q62 or 'đi bộ qua quảng trường' not in (row_q62["extra_data"] or ''):
                need_reseed_b8 = True
            cursor.execute("SELECT question FROM exercises WHERE lesson_id = ? AND question LIKE '%Câu 66%' LIMIT 1;", (b8_id,))
            row_q66 = cursor.fetchone()
            if not row_q66 or 'lộ trình' not in (row_q66["question"] or ''):
                need_reseed_b8 = True
            cursor.execute("SELECT question FROM exercises WHERE lesson_id = ? AND question LIKE '%Câu 68%' LIMIT 1;", (b8_id,))
            row_q68 = cursor.fetchone()
            if not row_q68 or 'bạn thân' in (row_q68["question"] or '') or 'ngăn cách bởi dấu /' not in (row_q68["question"] or ''):
                need_reseed_b8 = True
            cursor.execute("SELECT question FROM exercises WHERE lesson_id = ? AND question LIKE '%Câu 77%' LIMIT 1;", (b8_id,))
            row_q77 = cursor.fetchone()
            if not row_q77 or 'erste (' in (row_q77["question"] or '') or "'erste'" in (row_q77["question"] or ''):
                need_reseed_b8 = True
            cursor.execute("SELECT extra_data FROM exercises WHERE lesson_id = ? AND question LIKE '%Câu 98%' LIMIT 1;", (b8_id,))
            row_q98 = cursor.fetchone()
            if not row_q98 or 'hai mươi phút' not in (row_q98["extra_data"] or ''):
                need_reseed_b8 = True
        if need_reseed_b8:
            from lessons.a1.seed_a1_b8 import seed_lesson_8
            seed_lesson_8()

        # Tự động khởi tạo Bài 9 nếu chưa có hoặc chưa đủ 100 câu
        cursor.execute("SELECT id FROM lessons WHERE title LIKE 'Bài 9%' LIMIT 1;")
        b9_row = cursor.fetchone()
        need_seed_b9 = False
        if not b9_row:
            need_seed_b9 = True
        else:
            b9_id = b9_row["id"]
            cursor.execute("SELECT COUNT(*) AS c FROM exercises WHERE lesson_id = ?;", (b9_id,))
            cnt = cursor.fetchone()["c"]
            if cnt < 100:
                need_seed_b9 = True
            cursor.execute("SELECT grammar_content FROM lessons WHERE id = ?;", (b9_id,))
            g_row = cursor.fetchone()
            if g_row and "và viele Fotos" in (g_row["grammar_content"] or ''):
                need_seed_b9 = True
            cursor.execute("SELECT example_sentence FROM vocabularies WHERE lesson_id = ? AND german_word LIKE '%Regen%' LIMIT 1;", (b9_id,))
            reg_row = cursor.fetchone()
            if not reg_row or "Wegen des starken Regens" not in (reg_row["example_sentence"] or ''):
                need_seed_b9 = True
            cursor.execute("SELECT extra_data FROM exercises WHERE lesson_id = ? AND question LIKE '%Câu 35%' LIMIT 1;", (b9_id,))
            ex_b9_row = cursor.fetchone()
            if not ex_b9_row or "quốc gia du lịch" not in (ex_b9_row["extra_data"] or ''):
                need_seed_b9 = True
            cursor.execute("SELECT extra_data FROM exercises WHERE lesson_id = ? AND question LIKE '%Câu 43%' LIMIT 1;", (b9_id,))
            ex_b9_m = cursor.fetchone()
            if not ex_b9_m or "Wir haben im Urlaub nhiều schöne Fotos" not in (ex_b9_m["extra_data"] or '') and "Wir haben im Urlaub viele schöne Fotos" not in (ex_b9_m["extra_data"] or ''):
                need_seed_b9 = True
            cursor.execute("SELECT extra_data FROM exercises WHERE lesson_id = ? AND question LIKE '%Câu 51%' LIMIT 1;", (b9_id,))
            ex_b9_c51 = cursor.fetchone()
            if not ex_b9_c51 or "Hôm qua tôi đã tham quan viện bảo tàng" not in (ex_b9_c51["extra_data"] or ''):
                need_seed_b9 = True
        if need_seed_b9:
            from lessons.a1.seed_a1_b9 import seed_lesson_9
            seed_lesson_9()

        # Tự động khởi tạo Bài 10 nếu chưa có hoặc chưa đủ 100 câu
        cursor.execute("SELECT id FROM lessons WHERE title LIKE 'Bài 10%' LIMIT 1;")
        b10_row = cursor.fetchone()
        need_seed_b10 = False
        if not b10_row:
            need_seed_b10 = True
        else:
            b10_id = b10_row["id"]
            cursor.execute("SELECT COUNT(*) AS c FROM exercises WHERE lesson_id = ?;", (b10_id,))
            cnt10 = cursor.fetchone()["c"]
            if cnt10 < 100:
                need_seed_b10 = True
            cursor.execute("SELECT COUNT(*) AS c FROM vocabularies WHERE lesson_id = ?;", (b10_id,))
            cnt10_v = cursor.fetchone()["c"]
            if cnt10_v < 50:
                need_seed_b10 = True
            cursor.execute("SELECT explanation FROM exercises WHERE lesson_id = ? AND question LIKE '%Câu 55%';", (b10_id,))
            ex_b10_c55 = cursor.fetchone()
            if not ex_b10_c55 or "hoa quả/trái cây" not in (ex_b10_c55["explanation"] or ''):
                need_seed_b10 = True
            cursor.execute("SELECT correct_answer FROM exercises WHERE lesson_id = ? AND question LIKE '%Câu 70%';", (b10_id,))
            ex_b10_c70 = cursor.fetchone()
            if not ex_b10_c70 or "ăn cơm nhiều hơn" not in (ex_b10_c70["correct_answer"] or ''):
                need_seed_b10 = True
            cursor.execute("SELECT extra_data FROM exercises WHERE lesson_id = ? AND question LIKE '%Câu 73%';", (b10_id,))
            ex_b10_c73 = cursor.fetchone()
            if not ex_b10_c73 or "Chào buổi trưa tôi muốn lấy" not in (ex_b10_c73["extra_data"] or ''):
                need_seed_b10 = True
            cursor.execute("SELECT extra_data FROM exercises WHERE lesson_id = ? AND question LIKE '%Câu 76%';", (b10_id,))
            ex_b10_c76 = cursor.fetchone()
            if not ex_b10_c76 or "Lieber esse ich Nudeln als Reis" not in (ex_b10_c76["extra_data"] or ''):
                need_seed_b10 = True
            cursor.execute("SELECT extra_data FROM exercises WHERE lesson_id = ? AND question LIKE '%Câu 87%';", (b10_id,))
            ex_b10_c87 = cursor.fetchone()
            if not ex_b10_c87 or "Ich trinke am liebsten Milch." not in (ex_b10_c87["extra_data"] or ''):
                need_seed_b10 = True
            cursor.execute("SELECT explanation FROM exercises WHERE lesson_id = ? AND question LIKE '%Câu 84%';", (b10_id,))
            ex_b10_c84 = cursor.fetchone()
            if not ex_b10_c84 or 'Đáp án: "Welchen Käse möchten Sie kaufen?"' not in (ex_b10_c84["explanation"] or ''):
                need_seed_b10 = True
            cursor.execute("SELECT extra_data, explanation FROM exercises WHERE lesson_id = ? AND question LIKE '%Câu 95%';", (b10_id,))
            ex_b10_c95 = cursor.fetchone()
            if not ex_b10_c95 or "nửa ký dâu tây" not in (ex_b10_c95["extra_data"] or '') or (ex_b10_c95["explanation"] or '').strip() != "":
                need_seed_b10 = True
            cursor.execute("SELECT question FROM exercises WHERE lesson_id = ? AND question LIKE '%Câu 98%';", (b10_id,))
            ex_b10_c98 = cursor.fetchone()
            if not ex_b10_c98 or "dạng ví dụ:" in (ex_b10_c98["question"] or ''):
                need_seed_b10 = True
        if need_seed_b10:
            from lessons.a1.seed_a1_b10 import seed_lesson_10
            seed_lesson_10()

        # Tự động đồng bộ Bài 11 nếu chưa có hoặc chưa đủ dữ liệu
        cursor.execute("SELECT id FROM lessons WHERE id = 25 OR title LIKE 'Bài 11%';")
        lesson_b11 = cursor.fetchone()
        need_seed_b11 = False
        if not lesson_b11:
            need_seed_b11 = True
        else:
            b11_id = lesson_b11["id"]
            cursor.execute("SELECT count(*) as cnt FROM vocabularies WHERE lesson_id = ?;", (b11_id,))
            v_cnt = cursor.fetchone()["cnt"]
            cursor.execute("SELECT count(*) as cnt FROM exercises WHERE lesson_id = ?;", (b11_id,))
            e_cnt = cursor.fetchone()["cnt"]
            if v_cnt < 50 or e_cnt < 100:
                need_seed_b11 = True
        if need_seed_b11:
            from lessons.a1.seed_a1_b11 import seed_lesson_11
            seed_lesson_11()

        # Kiểm tra tự động nạp Bài 12 (A1)
        cursor.execute("SELECT id FROM lessons WHERE title LIKE '%Bài 12%';")
        lesson_b12 = cursor.fetchone()
        need_seed_b12 = False
        if not lesson_b12:
            need_seed_b12 = True
        else:
            b12_id = lesson_b12["id"]
            cursor.execute("SELECT count(*) as cnt FROM vocabularies WHERE lesson_id = ?;", (b12_id,))
            v_cnt = cursor.fetchone()["cnt"]
            cursor.execute("SELECT count(*) as cnt FROM exercises WHERE lesson_id = ?;", (b12_id,))
            e_cnt = cursor.fetchone()["cnt"]
            if v_cnt < 50 or e_cnt < 125:
                need_seed_b12 = True
        if need_seed_b12:
            from lessons.a1.seed_a1_b12 import seed_lesson_12
            seed_lesson_12()

        # Kiểm tra tự động nạp Bài 13 (A1 - Ôn tập §2+3)
        cursor.execute("SELECT id, title, grammar_content FROM lessons WHERE id = 27 OR title LIKE '%Bài 13%';")
        lesson_b13 = cursor.fetchone()
        need_seed_b13 = False
        if not lesson_b13:
            need_seed_b13 = True
        else:
            b13_id = lesson_b13["id"]
            b13_gc = lesson_b13["grammar_content"] or ""
            b13_title = lesson_b13["title"] or ""
            cursor.execute("SELECT count(*) as cnt FROM vocabularies WHERE lesson_id = ?;", (b13_id,))
            v_cnt = cursor.fetchone()["cnt"]
            cursor.execute("SELECT count(*) as cnt FROM exercises WHERE lesson_id = ?;", (b13_id,))
            e_cnt = cursor.fetchone()["cnt"]
            cursor.execute("SELECT count(DISTINCT exercise_type) as cnt FROM exercises WHERE lesson_id = ?;", (b13_id,))
            t_cnt13 = cursor.fetchone()["cnt"]
            if (
                v_cnt != 50
                or e_cnt != 150
                or t_cnt13 != 18
                or "on-tap-a1-b13-v1" not in b13_gc
                or "Mạo từ, Động từ sein, Quốc gia – Ngôn ngữ & Phương hướng" not in b13_title
            ):
                need_seed_b13 = True
        if need_seed_b13:
            from lessons.a1.seed_a1_b13 import seed_lesson_13
            seed_lesson_13()

        # Kiểm tra tự động nạp Bài 14 (A1 — Ôn tập A1 mới)
        cursor.execute("SELECT id, title, grammar_content FROM lessons WHERE title LIKE '%Bài 14%';")
        lesson_b14 = cursor.fetchone()
        need_seed_b14 = False
        if not lesson_b14:
            need_seed_b14 = True
        else:
            b14_id = lesson_b14["id"]
            b14_title = lesson_b14["title"] or ""
            b14_gc = lesson_b14["grammar_content"] or ""
            cursor.execute("SELECT count(*) as cnt FROM vocabularies WHERE lesson_id = ?;", (b14_id,))
            v_cnt14 = cursor.fetchone()["cnt"]
            cursor.execute("SELECT count(*) as cnt FROM exercises WHERE lesson_id = ?;", (b14_id,))
            e_cnt14 = cursor.fetchone()["cnt"]
            cursor.execute("SELECT count(DISTINCT exercise_type) as cnt FROM exercises WHERE lesson_id = ?;", (b14_id,))
            t_cnt14 = cursor.fetchone()["cnt"]
            if (
                v_cnt14 < 50
                or e_cnt14 != 150
                or t_cnt14 != 18
                or ("b14-svg-v1" not in b14_gc)
                or ("b14-svg-v6" not in b14_gc)
                or ("Mạo từ, Động từ sein" in b14_title)
            ):
                need_seed_b14 = True
        if need_seed_b14:
            from lessons.a1.seed_a1_b14 import seed_lesson_14
            seed_lesson_14()

        # Kiểm tra tự động nạp Bài 15 (A1 - Ôn tập §6+7)
        cursor.execute("SELECT id, title, grammar_content FROM lessons WHERE id = 29 OR title LIKE '%Bài 15%';")
        lesson_b15 = cursor.fetchone()
        need_seed_b15 = False
        if not lesson_b15:
            need_seed_b15 = True
        else:
            b15_id = lesson_b15["id"]
            b15_gc = lesson_b15["grammar_content"] or ""
            b15_title = lesson_b15["title"] or ""
            cursor.execute("SELECT count(*) as cnt FROM vocabularies WHERE lesson_id = ?;", (b15_id,))
            v_cnt15 = cursor.fetchone()["cnt"]
            cursor.execute("SELECT count(*) as cnt FROM exercises WHERE lesson_id = ?;", (b15_id,))
            e_cnt15 = cursor.fetchone()["cnt"]
            cursor.execute("SELECT count(DISTINCT exercise_type) as cnt FROM exercises WHERE lesson_id = ?;", (b15_id,))
            t_cnt15 = cursor.fetchone()["cnt"]
            if (
                v_cnt15 != 40
                or e_cnt15 != 150
                or t_cnt15 != 18
                or "on-tap-a1-b15-v1" not in b15_gc
                or "on-tap-a1-b15-v6" not in b15_gc
                or "Akkusativ, Modalverben" not in b15_title
            ):
                need_seed_b15 = True
        if need_seed_b15:
            from lessons.a1.seed_a1_b15 import seed_lesson_15
            seed_lesson_15()

        # Kiểm tra tự động nạp Bài 16 (A1 - Ôn tập §8+9)
        cursor.execute("SELECT id, title, grammar_content FROM lessons WHERE id = 30 OR title LIKE '%Bài 16%';")
        lesson_b16 = cursor.fetchone()
        need_seed_b16 = False
        if not lesson_b16:
            need_seed_b16 = True
        else:
            b16_id = lesson_b16["id"]
            b16_gc = lesson_b16["grammar_content"] or ""
            b16_title = lesson_b16["title"] or ""
            cursor.execute("SELECT count(*) as cnt FROM vocabularies WHERE lesson_id = ?;", (b16_id,))
            v_cnt16 = cursor.fetchone()["cnt"]
            cursor.execute("SELECT count(*) as cnt FROM exercises WHERE lesson_id = ?;", (b16_id,))
            e_cnt16 = cursor.fetchone()["cnt"]
            cursor.execute("SELECT count(DISTINCT exercise_type) as cnt FROM exercises WHERE lesson_id = ?;", (b16_id,))
            t_cnt16 = cursor.fetchone()["cnt"]
            if (
                v_cnt16 != 40
                or e_cnt16 != 150
                or t_cnt16 != 18
                or "on-tap-a1-b16-v1" not in b16_gc
                or "on-tap-a1-b16-v5" not in b16_gc
                or "Wegbeschreibung, Modalverben" not in b16_title
            ):
                need_seed_b16 = True
        if need_seed_b16:
            from lessons.a1.seed_a1_b16 import seed_lesson_16
            seed_lesson_16()

        # Kiểm tra tự động nạp Bài 17 (A1 - Ôn tập §10+11)
        cursor.execute("SELECT id, title, grammar_content FROM lessons WHERE id = 31 OR title LIKE '%Bài 17%';")
        lesson_b17 = cursor.fetchone()
        need_seed_b17 = False
        if not lesson_b17:
            need_seed_b17 = True
        else:
            b17_id = lesson_b17["id"]
            b17_gc = lesson_b17["grammar_content"] or ""
            b17_title = lesson_b17["title"] or ""
            cursor.execute("SELECT count(*) as cnt FROM vocabularies WHERE lesson_id = ?;", (b17_id,))
            v_cnt17 = cursor.fetchone()["cnt"]
            cursor.execute("SELECT count(*) as cnt FROM exercises WHERE lesson_id = ?;", (b17_id,))
            e_cnt17 = cursor.fetchone()["cnt"]
            cursor.execute("SELECT count(DISTINCT exercise_type) as cnt FROM exercises WHERE lesson_id = ?;", (b17_id,))
            t_cnt17 = cursor.fetchone()["cnt"]
            if (
                v_cnt17 != 50
                or e_cnt17 != 150
                or t_cnt17 != 18
                or "on-tap-a1-b17-v1" not in b17_gc
                or "on-tap-a1-b17-v6" not in b17_gc
                or "Komparativ & Superlativ" not in b17_title
            ):
                need_seed_b17 = True
        if need_seed_b17:
            from lessons.a1.seed_a1_b17 import seed_lesson_17
            seed_lesson_17()

        # Kiểm tra tự động nạp Bài 18 (A1 - Ôn tập §12)
        cursor.execute("SELECT id, title, grammar_content FROM lessons WHERE id = 32 OR title LIKE 'Bài 18:%';")
        lesson_b18 = cursor.fetchone()
        need_seed_b18 = False
        if not lesson_b18:
            need_seed_b18 = True
        else:
            b18_id = lesson_b18["id"]
            b18_gc = lesson_b18["grammar_content"] or ""
            b18_title = lesson_b18["title"] or ""
            cursor.execute("SELECT count(*) as cnt FROM vocabularies WHERE lesson_id = ?;", (b18_id,))
            v_cnt18 = cursor.fetchone()["cnt"]
            cursor.execute("SELECT count(*) as cnt FROM exercises WHERE lesson_id = ?;", (b18_id,))
            e_cnt18 = cursor.fetchone()["cnt"]
            cursor.execute("SELECT count(DISTINCT exercise_type) as cnt FROM exercises WHERE lesson_id = ?;", (b18_id,))
            t_cnt18 = cursor.fetchone()["cnt"]
            if (
                v_cnt18 != 50
                or e_cnt18 != 150
                or t_cnt18 != 18
                or "on-tap-a1-b18-v1" not in b18_gc
                or "on-tap-a1-b18-v6" not in b18_gc
                or "Modalverben (dürfen, nicht dürfen & müssen) & Imperativ" not in b18_title
            ):
                need_seed_b18 = True
        if need_seed_b18:
            from lessons.a1.seed_a1_b18 import seed_lesson_18
            seed_lesson_18()

        conn.close()
    except Exception as e:
        print("ensure_db_initialized:", e)

ensure_db_initialized()

@app.after_request
def add_cache_headers(response):
    """Vô hiệu hóa bộ nhớ đệm HTTP cho mọi trang và API để học viên luôn nhận dữ liệu và mã nguồn mới nhất"""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate, max-age=0"
    response.headers["Pragma"] = "no-cache"
    response.headers["Expires"] = "0"
    return response

@app.route("/")
def index():
    return render_template("index.html")

# Cổng âm thanh phát âm chuẩn giọng Đức bản xứ (Google German TTS)
@app.route("/api/tts")
def tts_german():
    text = request.args.get("text", "").strip()
    if not text:
        return "Missing text", 400
    encoded = urllib.parse.quote(text)
    tts_url = f"https://translate.google.com/translate_tts?ie=UTF-8&tl=de&client=tw-ob&q={encoded}"
    req = urllib.request.Request(tts_url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=5) as resp:
            audio_data = resp.read()
        return Response(audio_data, mimetype="audio/mpeg")
    except Exception as e:
        return jsonify({"error": str(e)}), 502

@app.route("/api/overview", methods=["GET"])
def get_overview():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM levels ORDER BY id;")
    levels = [dict(row) for row in cursor.fetchall()]
    
    uid = session.get("user_id")
    user = None
    if uid:
        cursor.execute("SELECT id as user_id, username, total_exp, streak_days as current_streak FROM users WHERE id = ?;", (uid,))
        row = cursor.fetchone()
        if row:
            user = dict(row)
            
    if not user:
        cursor.execute("SELECT * FROM user_progress WHERE user_id = 1;")
        row = cursor.fetchone()
        user = dict(row) if row else {"user_id": 1, "username": "Học viên", "total_exp": 0, "current_streak": 1}
        
    conn.close()
    return jsonify({"levels": levels, "user": user})

@app.route("/api/levels/<level_code>", methods=["GET"])
def get_level_data(level_code):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM levels WHERE code = ?;", (level_code.upper(),))
    level = cursor.fetchone()
    if not level:
        conn.close()
        return jsonify({"error": "Không tìm thấy trình độ này"}), 404

    cursor.execute("SELECT * FROM lessons WHERE level_id = ? ORDER BY id;", (level["id"],))
    lessons = [dict(row) for row in cursor.fetchall()]

    for lesson in lessons:
        cursor.execute("SELECT * FROM vocabularies WHERE lesson_id = ?;", (lesson["id"],))
        lesson["vocabularies"] = [dict(row) for row in cursor.fetchall()]

        cursor.execute("SELECT * FROM exercises WHERE lesson_id = ? ORDER BY id;", (lesson["id"],))
        exercises = []
        import random
        for idx, ex in enumerate(cursor.fetchall()):
            ex_dict = dict(ex)
            opts = json.loads(ex_dict["options_json"]) if ex_dict["options_json"] else []
            if opts and isinstance(opts, list) and len(opts) > 1:
                opts = list(opts)
                random.shuffle(opts)
            ex_dict["options"] = opts
            ex_dict["question"] = ensure_question_number(ex_dict.get("question", ""), fallback_index=idx + 1)
            exercises.append(ex_dict)
        lesson["exercises"] = exercises

    conn.close()
    return jsonify({"level": dict(level), "lessons": lessons})

def get_current_user_id():
    """Lấy user_id từ Flask session hoặc Token Authorization/Header/Body (đa nền tảng, chống mất phiên trên Safari/Mobile)"""
    uid = session.get("user_id")
    if uid:
        return uid
    
    token = ""
    auth_header = request.headers.get("Authorization", "")
    if auth_header.startswith("Bearer "):
        token = auth_header[7:].strip()
    if not token:
        token = request.headers.get("X-Auth-Token", "").strip()
    if not token and request.is_json:
        try:
            body = request.get_json(silent=True) or {}
            token = body.get("auth_token", "").strip()
        except Exception:
            token = ""
            
    if token:
        try:
            conn = get_connection()
            c = conn.cursor()
            c.execute("SELECT id FROM users WHERE token = ?;", (token,))
            row = c.fetchone()
            conn.close()
            if row:
                session.permanent = True
                session["user_id"] = row["id"]
                return row["id"]
        except Exception:
            pass
    return None

@app.route("/api/exp/add", methods=["POST"])
def add_exp():
    data = request.get_json() or {}
    exp_gained = int(data.get("exp", 10))
    uid = get_current_user_id()
    conn = get_connection()
    cursor = conn.cursor()
    if uid:
        cursor.execute("""
            UPDATE users
            SET total_exp = total_exp + ?, updated_at = CURRENT_TIMESTAMP
            WHERE id = ?;
        """, (exp_gained, uid))
        conn.commit()
        cursor.execute("SELECT id, username, total_exp FROM users WHERE id = ?;", (uid,))
        user_row = cursor.fetchone()
        updated_user = dict(user_row) if user_row else {"total_exp": exp_gained}
    else:
        cursor.execute("""
            UPDATE user_progress
            SET total_exp = total_exp + ?, updated_at = CURRENT_TIMESTAMP
            WHERE user_id = 1;
        """, (exp_gained,))
        conn.commit()
        cursor.execute("SELECT * FROM user_progress WHERE user_id = 1;")
        updated_user = dict(cursor.fetchone())
    conn.close()
    return jsonify({"message": f"Đã cộng thêm {exp_gained} EXP!", "user": updated_user})

# =============================================================================
# HỆ THỐNG ĐĂNG KÝ / ĐĂNG NHẬP / TIẾN ĐỘ & ĐẤU TRƯỜNG PHẢN XẠ 2 PHÚT (API)
# =============================================================================

def get_user_progress_dict(uid):
    """Lấy từ điển tiến độ học tập chi tiết của từng bài học cho user"""
    if not uid:
        return {}
    conn = get_connection()
    c = conn.cursor()
    c.execute("""
        SELECT lesson_id, studied_theory, practice_completed, best_practice_score, correct_exercises
        FROM user_studied_lessons
        WHERE user_id = ?;
    """, (uid,))
    res = {}
    for r in c.fetchall():
        corr = []
        if r["correct_exercises"]:
            try:
                corr = json.loads(r["correct_exercises"])
            except Exception:
                corr = []
        th = bool(r["studied_theory"])
        pr = bool(r["practice_completed"])
        res[str(r["lesson_id"])] = {
            "lesson_id": r["lesson_id"],
            "studied_theory": th,
            "practice_completed": pr,
            "best_practice_score": r["best_practice_score"] or 0,
            "correct_exercises": corr,
            "all_completed": th and pr
        }
    conn.close()
    return res

@app.route("/api/auth/check-username", methods=["GET"])
def check_username():
    """Kiểm tra tính hợp lệ & kiểm tra trùng tên không phân biệt hoa thường"""
    raw = request.args.get("username", "").strip()
    if len(raw) < 4:
        return jsonify({"available": False, "message": "Tên tài khoản phải có tối thiểu 4 ký tự."})
    if len(raw) > 24:
        return jsonify({"available": False, "message": "Tên tài khoản không được vượt quá 24 ký tự."})
    if not re.match(r"^[a-zA-Z0-9_]{4,24}$", raw):
        return jsonify({"available": False, "message": "Chỉ chấp nhận chữ cái không dấu, chữ số và gạch dưới (_)."})

    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT 1 FROM users WHERE LOWER(username) = LOWER(?);", (raw,))
    row = c.fetchone()
    conn.close()
    if row:
        return jsonify({
            "available": False,
            "message": f"Tên tài khoản '{raw}' đã tồn tại trên hệ thống! Vui lòng chọn một tên khác để thi đua."
        })
    return jsonify({"available": True, "message": "Tên tài khoản hợp lệ và có thể sử dụng!"})

@app.route("/api/auth/register", methods=["POST"])
def register():
    """Đăng ký tài khoản cạnh tranh mới với mã ID riêng vĩnh viễn và kế thừa EXP tích luỹ"""
    data = request.get_json() or {}
    username = data.get("username", "").strip()
    password = data.get("password", "")
    initial_exp = int(data.get("initial_exp", 0) or 0)
    if initial_exp < 0:
        initial_exp = 0

    if len(username) < 4 or len(username) > 24:
        return jsonify({"error": "Tên tài khoản phải từ 4 đến 24 ký tự!"}), 400
    if not re.match(r"^[a-zA-Z0-9_]{4,24}$", username):
        return jsonify({"error": "Tên tài khoản chỉ được chứa chữ cái không dấu, chữ số và dấu gạch dưới (_)."}), 400
    if len(password) < 8:
        return jsonify({"error": "Mật khẩu phải có tối thiểu 8 ký tự!"}), 400

    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT 1 FROM users WHERE LOWER(username) = LOWER(?);", (username,))
    if c.fetchone():
        conn.close()
        return jsonify({
            "error": f"Tên tài khoản '{username}' đã tồn tại trên hệ thống! Vui lòng chọn một tên khác để thi đua."
        }), 409

    pwd_hash = generate_password_hash(password, method="pbkdf2:sha256")
    today = get_vn_today_str()
    auth_token = str(uuid.uuid4())
    c.execute("""
        INSERT INTO users (username, password_hash, token, highest_level_code, highest_lesson_order, total_exp, arena_best_score, arena_total_games, streak_days, last_active_date)
        VALUES (?, ?, ?, 'A1', 1, ?, 0, 0, 1, ?);
    """, (username, pwd_hash, auth_token, initial_exp, today))
    user_id = c.lastrowid

    # Đánh dấu mặc định bài đầu tiên đã học
    c.execute("""
        INSERT OR IGNORE INTO user_studied_lessons (user_id, lesson_id, level_code, lesson_order, studied_theory)
        VALUES (?, 14, 'A1', 1, 1);
    """, (user_id,))

    # Kế thừa tiến độ khách (nếu có lưu từ trước khi đăng ký)
    guest_progress = data.get("guest_progress") or {}
    if isinstance(guest_progress, dict):
        for l_id_str, l_data in guest_progress.items():
            try:
                l_id = int(l_id_str)
                th = 1 if l_data.get("studied_theory") else 0
                pr = 1 if l_data.get("practice_completed") else 0
                corr_list = l_data.get("correct_exercises") or []
                sc = int(l_data.get("best_practice_score") or len(corr_list))
                corr_json = json.dumps(corr_list)
                c.execute("""
                    INSERT INTO user_studied_lessons (user_id, lesson_id, level_code, lesson_order, studied_theory, practice_completed, best_practice_score, correct_exercises)
                    VALUES (?, ?, 'A1', 1, ?, ?, ?, ?)
                    ON CONFLICT(user_id, lesson_id) DO UPDATE SET
                        studied_theory = MAX(studied_theory, ?),
                        practice_completed = MAX(practice_completed, ?),
                        best_practice_score = MAX(best_practice_score, ?),
                        correct_exercises = ?;
                """, (user_id, l_id, th, pr, sc, corr_json, th, pr, sc, corr_json))
            except Exception:
                pass

    conn.commit()

    c.execute("SELECT id, username, highest_level_code, highest_lesson_order, total_exp, arena_best_score, arena_total_games, streak_days FROM users WHERE id = ?;", (user_id,))
    user_dict = dict(c.fetchone())
    conn.close()

    session.permanent = True
    session["user_id"] = user_id
    user_dict["token"] = auth_token
    user_dict["studied_lessons"] = [14]
    user_dict["arena_attempts_today"] = 0
    user_dict["arena_remaining_today"] = 2
    user_dict["progress"] = get_user_progress_dict(user_id)

    return jsonify({
        "message": f"Chúc mừng {username}! Tạo tài khoản thành công. Mã ID riêng của bạn là #{user_id}.",
        "user": user_dict,
        "token": auth_token,
        "user_id": user_id
    })

@app.route("/api/auth/login", methods=["POST"])
def login():
    """Đăng nhập tài khoản bằng Tên tài khoản (Username) HOẶC Mã ID số (#id)"""
    data = request.get_json() or {}
    raw_ident = data.get("username", "").strip()
    password = data.get("password", "")

    if not raw_ident or not password:
        return jsonify({"error": "Vui lòng nhập đầy đủ tên tài khoản / ID và mật khẩu!"}), 400

    clean_id = raw_ident.lstrip("#")
    conn = get_connection()
    c = conn.cursor()
    if clean_id.isdigit():
        c.execute("SELECT * FROM users WHERE id = ? OR LOWER(username) = LOWER(?);", (int(clean_id), raw_ident))
    else:
        c.execute("SELECT * FROM users WHERE LOWER(username) = LOWER(?);", (raw_ident,))
    row = c.fetchone()
    if not row:
        conn.close()
        return jsonify({
            "error": f"Tài khoản '{raw_ident}' chưa có trên hệ thống máy chủ.",
            "not_found": True,
            "username": raw_ident
        }), 401

    if not check_password_hash(row["password_hash"], password):
        conn.close()
        return jsonify({
            "error": "Mật khẩu không chính xác! Vui lòng kiểm tra lại.",
            "not_found": False
        }), 401

    user_dict = dict(row)
    user_dict.pop("password_hash", None)
    
    auth_token = user_dict.get("token") or str(uuid.uuid4())
    today = get_vn_today_str()
    c.execute("UPDATE users SET token = ?, last_active_date = ? WHERE id = ?;", (auth_token, today, user_dict["id"]))
    conn.commit()

    session.permanent = True
    session["user_id"] = user_dict["id"]
    user_dict["token"] = auth_token

    # Kế thừa / gộp tiến độ làm bài từ phiên khách nếu có
    guest_exp = int(data.get("guest_exp", 0) or 0)
    if guest_exp > (user_dict.get("total_exp") or 0):
        c.execute("UPDATE users SET total_exp = ? WHERE id = ?;", (guest_exp, user_dict["id"]))
        user_dict["total_exp"] = guest_exp

    guest_progress = data.get("guest_progress") or {}
    if isinstance(guest_progress, dict):
        for l_id_str, l_data in guest_progress.items():
            try:
                l_id = int(l_id_str)
                th = 1 if l_data.get("studied_theory") else 0
                pr = 1 if l_data.get("practice_completed") else 0
                corr_list = l_data.get("correct_exercises") or []
                
                c.execute("""
                    SELECT level_code, lesson_order, studied_theory, practice_completed, best_practice_score, correct_exercises
                    FROM user_studied_lessons
                    WHERE user_id = ? AND lesson_id = ?;
                """, (user_dict["id"], l_id))
                exist_row = c.fetchone()
                
                if exist_row:
                    old_corr = []
                    if exist_row["correct_exercises"]:
                        try:
                            old_corr = json.loads(exist_row["correct_exercises"])
                        except Exception:
                            old_corr = []
                    merged_corr = sorted(list(set(old_corr + corr_list)))
                    merged_th = max(exist_row["studied_theory"] or 0, th)
                    merged_pr = max(exist_row["practice_completed"] or 0, pr)
                    merged_score = max(exist_row["best_practice_score"] or 0, len(merged_corr))
                    c.execute("""
                        UPDATE user_studied_lessons
                        SET studied_theory = ?,
                            practice_completed = ?,
                            best_practice_score = ?,
                            correct_exercises = ?,
                            last_studied_at = CURRENT_TIMESTAMP
                        WHERE user_id = ? AND lesson_id = ?;
                    """, (merged_th, merged_pr, merged_score, json.dumps(merged_corr), user_dict["id"], l_id))
                else:
                    score = len(corr_list)
                    c.execute("""
                        INSERT INTO user_studied_lessons (user_id, lesson_id, level_code, lesson_order, studied_theory, practice_completed, best_practice_score, correct_exercises)
                        VALUES (?, ?, 'A1', 1, ?, ?, ?, ?);
                    """, (user_dict["id"], l_id, th, pr, score, json.dumps(corr_list)))
            except Exception as e:
                print("Error merging login guest progress:", e)

    conn.commit()

    # Lấy danh sách bài đã học
    c.execute("SELECT lesson_id FROM user_studied_lessons WHERE user_id = ?;", (user_dict["id"],))
    user_dict["studied_lessons"] = [r["lesson_id"] for r in c.fetchall()]

    # Lấy số lượt đấu trường hôm nay
    c.execute("SELECT COUNT(*) AS cnt FROM arena_daily_attempts WHERE user_id = ? AND play_date = ?;", (user_dict["id"], today))
    used = c.fetchone()["cnt"]
    conn.close()

    user_dict["arena_attempts_today"] = used
    user_dict["arena_remaining_today"] = max(0, 2 - used)
    user_dict["progress"] = get_user_progress_dict(user_dict["id"])

    return jsonify({
        "message": f"Đăng nhập thành công! Chào {user_dict['username']} (ID: #{user_dict['id']}).",
        "user": user_dict,
        "token": auth_token
    })

@app.route("/api/auth/restore-session", methods=["POST"])
def restore_session():
    """Khôi phục phiên đăng nhập từ localStorage token khi người dùng tải lại web"""
    data = request.get_json() or {}
    token = data.get("token", "").strip()
    if not token:
        return jsonify({"logged_in": False, "user": None}), 400

    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT id, username, token, highest_level_code, highest_lesson_order, total_exp, arena_best_score, arena_total_games, streak_days, last_active_date FROM users WHERE token = ?;", (token,))
    row = c.fetchone()
    if not row:
        conn.close()
        return jsonify({"logged_in": False, "user": None}), 404

    user_dict = dict(row)
    session.permanent = True
    session["user_id"] = user_dict["id"]

    today = get_vn_today_str()
    c.execute("UPDATE users SET last_active_date = ? WHERE id = ?;", (today, user_dict["id"]))
    conn.commit()

    c.execute("SELECT lesson_id FROM user_studied_lessons WHERE user_id = ?;", (user_dict["id"],))
    user_dict["studied_lessons"] = [r["lesson_id"] for r in c.fetchall()]

    c.execute("SELECT COUNT(*) AS cnt FROM arena_daily_attempts WHERE user_id = ? AND play_date = ?;", (user_dict["id"], today))
    used = c.fetchone()["cnt"]
    conn.close()

    user_dict["arena_attempts_today"] = used
    user_dict["arena_remaining_today"] = max(0, 2 - used)
    user_dict["progress"] = get_user_progress_dict(user_dict["id"])

    return jsonify({"logged_in": True, "user": user_dict, "token": token})

@app.route("/api/auth/logout", methods=["POST"])
def logout():
    """Đăng xuất phiên hiện tại"""
    session.pop("user_id", None)
    return jsonify({"message": "Đã đăng xuất thành công!"})

@app.route("/api/auth/me", methods=["GET"])
def get_me():
    """Lấy thông tin người dùng hiện tại kèm toàn bộ tiến độ học tập"""
    uid = get_current_user_id()
    if not uid:
        return jsonify({"logged_in": False, "user": None})

    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT id, username, highest_level_code, highest_lesson_order, total_exp, arena_best_score, arena_total_games, streak_days, last_active_date FROM users WHERE id = ?;", (uid,))
    row = c.fetchone()
    if not row:
        conn.close()
        session.pop("user_id", None)
        return jsonify({"logged_in": False, "user": None})

    user_dict = dict(row)
    c.execute("SELECT lesson_id FROM user_studied_lessons WHERE user_id = ?;", (uid,))
    user_dict["studied_lessons"] = [r["lesson_id"] for r in c.fetchall()]

    today = get_vn_today_str()
    c.execute("SELECT COUNT(*) AS cnt FROM arena_daily_attempts WHERE user_id = ? AND play_date = ?;", (uid, today))
    used = c.fetchone()["cnt"]
    conn.close()

    user_dict["arena_attempts_today"] = used
    user_dict["arena_remaining_today"] = max(0, 2 - used)
    user_dict["progress"] = get_user_progress_dict(uid)

    return jsonify({"logged_in": True, "user": user_dict})

@app.route("/api/progress/all", methods=["GET"])
def get_all_progress():
    """Lấy toàn bộ tiến độ học tập của các bài học"""
    uid = get_current_user_id()
    if not uid:
        return jsonify({"logged_in": False, "progress": {}})
    return jsonify({"logged_in": True, "progress": get_user_progress_dict(uid)})

@app.route("/api/progress/mark-studied", methods=["POST"])
def mark_studied():
    """Lưu bài học người dùng vừa xem để mở rộng phạm vi câu hỏi Đấu trường"""
    data = request.get_json() or {}
    lesson_id = int(data.get("lesson_id", 14))
    level_code = data.get("level_code", "A1")
    lesson_order = int(data.get("lesson_order", 1))

    uid = get_current_user_id()
    if uid:
        conn = get_connection()
        c = conn.cursor()
        c.execute("""
            INSERT INTO user_studied_lessons (user_id, lesson_id, level_code, lesson_order, studied_theory, last_studied_at)
            VALUES (?, ?, ?, ?, 1, CURRENT_TIMESTAMP)
            ON CONFLICT(user_id, lesson_id) DO UPDATE SET last_studied_at = CURRENT_TIMESTAMP;
        """, (uid, lesson_id, level_code, lesson_order))

        c.execute("SELECT highest_lesson_order FROM users WHERE id = ?;", (uid,))
        urow = c.fetchone()
        curr_order = urow["highest_lesson_order"] if urow else 1
        new_order = max(curr_order or 1, lesson_order)
        c.execute("""
            UPDATE users
            SET highest_lesson_order = ?,
                highest_level_code = ?
            WHERE id = ?;
        """, (new_order, level_code, uid))
        conn.commit()
        conn.close()

    return jsonify({"success": True, "lesson_id": lesson_id, "lesson_order": lesson_order})

@app.route("/api/progress/complete-theory", methods=["POST"])
def complete_theory():
    """Đánh dấu người dùng đã hoàn thành phần lý thuyết của bài học"""
    data = request.get_json() or {}
    lesson_id = int(data.get("lesson_id", 14))
    level_code = data.get("level_code", "A1")
    lesson_order = int(data.get("lesson_order", 1))

    uid = get_current_user_id()
    if uid:
        conn = get_connection()
        c = conn.cursor()
        c.execute("""
            INSERT INTO user_studied_lessons (user_id, lesson_id, level_code, lesson_order, studied_theory, last_studied_at)
            VALUES (?, ?, ?, ?, 1, CURRENT_TIMESTAMP)
            ON CONFLICT(user_id, lesson_id) DO UPDATE SET studied_theory = 1, last_studied_at = CURRENT_TIMESTAMP;
        """, (uid, lesson_id, level_code, lesson_order))
        conn.commit()
        conn.close()

    progress = get_user_progress_dict(uid) if uid else {}
    return jsonify({
        "success": True,
        "lesson_id": lesson_id,
        "studied_theory": True,
        "progress": progress
    })

@app.route("/api/progress/record-exercise", methods=["POST"])
def record_exercise():
    """Ghi nhận câu làm đúng trong bài tập và kiểm tra hoàn thành 100%"""
    data = request.get_json() or {}
    lesson_id = int(data.get("lesson_id", 14))
    level_code = data.get("level_code", "A1")
    lesson_order = int(data.get("lesson_order", 1))
    exercise_index = int(data.get("exercise_index", 0))
    total_exercises = int(data.get("total_exercises", 50))
    is_correct = bool(data.get("is_correct", False))

    uid = get_current_user_id()
    if not uid:
        return jsonify({
            "success": True,
            "logged_in": False,
            "lesson_id": lesson_id,
            "exercise_index": exercise_index,
            "is_correct": is_correct
        })

    conn = get_connection()
    c = conn.cursor()
    c.execute("""
        SELECT studied_theory, practice_completed, best_practice_score, correct_exercises
        FROM user_studied_lessons
        WHERE user_id = ? AND lesson_id = ?;
    """, (uid, lesson_id))
    row = c.fetchone()

    studied_theory = 0
    practice_completed = 0
    correct_list = []

    if row:
        studied_theory = row["studied_theory"] or 0
        practice_completed = row["practice_completed"] or 0
        if row["correct_exercises"]:
            try:
                correct_list = json.loads(row["correct_exercises"])
            except Exception:
                correct_list = []

    if is_correct and exercise_index not in correct_list:
        correct_list.append(exercise_index)

    if len(correct_list) >= total_exercises:
        practice_completed = 1

    score = len(correct_list)
    correct_json = json.dumps(correct_list)
    prev_practice_done = (row["practice_completed"] or 0) if row else 0
    prev_best_score = (row["best_practice_score"] or 0) if row else 0
    final_practice_completed = 1 if (practice_completed or prev_practice_done) else 0
    final_best_score = max(score, prev_best_score)

    c.execute("""
        INSERT INTO user_studied_lessons (user_id, lesson_id, level_code, lesson_order, studied_theory, practice_completed, best_practice_score, correct_exercises, last_studied_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP)
        ON CONFLICT(user_id, lesson_id) DO UPDATE SET
            practice_completed = ?,
            best_practice_score = ?,
            correct_exercises = ?,
            last_studied_at = CURRENT_TIMESTAMP;
    """, (uid, lesson_id, level_code, lesson_order, studied_theory, final_practice_completed, final_best_score, correct_json,
          final_practice_completed, final_best_score, correct_json))
    conn.commit()
    conn.close()

    return jsonify({
        "success": True,
        "logged_in": True,
        "lesson_id": lesson_id,
        "correct_count": score,
        "total_exercises": total_exercises,
        "practice_completed": final_practice_completed == 1,
        "all_completed": (studied_theory == 1 and final_practice_completed == 1)
    })

@app.route("/api/progress/sync", methods=["POST"])
def sync_progress():
    """Đồng bộ hai chiều toàn diện giữa máy khách (localStorage) và máy chủ (DB)"""
    uid = get_current_user_id()
    data = request.get_json() or {}
    client_progress = data.get("progress") or {}
    client_exp = int(data.get("total_exp", 0) or 0)

    if not uid:
        return jsonify({"logged_in": False, "progress": client_progress})

    conn = get_connection()
    c = conn.cursor()

    if client_exp > 0:
        c.execute("SELECT total_exp FROM users WHERE id = ?;", (uid,))
        urow = c.fetchone()
        if urow and client_exp > (urow["total_exp"] or 0):
            c.execute("UPDATE users SET total_exp = ? WHERE id = ?;", (client_exp, uid))

    if isinstance(client_progress, dict):
        for l_id_str, l_data in client_progress.items():
            try:
                l_id = int(l_id_str)
                th = 1 if l_data.get("studied_theory") else 0
                pr = 1 if l_data.get("practice_completed") else 0
                client_corr = l_data.get("correct_exercises") or []
                
                c.execute("""
                    SELECT level_code, lesson_order, studied_theory, practice_completed, best_practice_score, correct_exercises
                    FROM user_studied_lessons
                    WHERE user_id = ? AND lesson_id = ?;
                """, (uid, l_id))
                row = c.fetchone()
                
                if row:
                    db_corr = []
                    if row["correct_exercises"]:
                        try:
                            db_corr = json.loads(row["correct_exercises"])
                        except Exception:
                            db_corr = []
                    merged_corr = sorted(list(set(db_corr + client_corr)))
                    merged_th = max(row["studied_theory"] or 0, th)
                    merged_pr = max(row["practice_completed"] or 0, pr)
                    merged_score = max(row["best_practice_score"] or 0, len(merged_corr))
                    c.execute("""
                        UPDATE user_studied_lessons
                        SET studied_theory = ?,
                            practice_completed = ?,
                            best_practice_score = ?,
                            correct_exercises = ?,
                            last_studied_at = CURRENT_TIMESTAMP
                        WHERE user_id = ? AND lesson_id = ?;
                    """, (merged_th, merged_pr, merged_score, json.dumps(merged_corr), uid, l_id))
                else:
                    score = len(client_corr)
                    c.execute("""
                        INSERT INTO user_studied_lessons (user_id, lesson_id, level_code, lesson_order, studied_theory, practice_completed, best_practice_score, correct_exercises)
                        VALUES (?, ?, 'A1', 1, ?, ?, ?, ?);
                    """, (uid, l_id, th, pr, score, json.dumps(client_corr)))
            except Exception as e:
                print("Error in sync_progress:", e)

    conn.commit()
    conn.close()

    server_progress = get_user_progress_dict(uid)
    return jsonify({
        "logged_in": True,
        "progress": server_progress,
        "message": "Đã đồng bộ tiến trình học tập thành công!"
    })

@app.route("/api/arena/start", methods=["POST"])
def arena_start():
    """Bắt đầu ván Đấu trường 2 phút (chặn nếu đã chơi >= 2 lần/ngày)"""
    uid = get_current_user_id()
    if not uid:
        return jsonify({"error": "Vui lòng đăng nhập hoặc đăng ký tài khoản để tham gia Đấu trường Đua Top!"}), 401

    today = get_vn_today_str()
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT COUNT(*) AS cnt FROM arena_daily_attempts WHERE user_id = ? AND play_date = ?;", (uid, today))
    used = c.fetchone()["cnt"]

    if used >= 2:
        conn.close()
        return jsonify({
            "error": "Mỗi tài khoản chỉ được tham gia Đấu trường tối đa 2 lần mỗi ngày! Hãy quay lại vào ngày mai (00:00) nhé.",
            "remaining": 0,
            "attempts_today": used
        }), 403

    attempt_num = used + 1
    session_token = str(uuid.uuid4())

    # Khởi tạo bản ghi attempt in_progress chống gian lận F5
    c.execute("""
        INSERT INTO arena_daily_attempts (session_token, user_id, play_date, attempt_number, status)
        VALUES (?, ?, ?, ?, 'in_progress');
    """, (session_token, uid, today, attempt_num))
    conn.commit()
    conn.close()

    # Sinh danh sách câu hỏi theo đúng tiến độ người chơi
    questions = build_arena_questions_for_user(uid, count=80)

    return jsonify({
        "session_token": session_token,
        "attempt_number": attempt_num,
        "remaining_today": 2 - attempt_num,
        "duration_seconds": 120,
        "questions": questions
    })

@app.route("/api/arena/finish", methods=["POST"])
def arena_finish():
    """Tổng kết ván Đấu trường và cộng điểm"""
    uid = get_current_user_id()
    if not uid:
        return jsonify({"error": "Chưa đăng nhập!"}), 401

    data = request.get_json() or {}
    session_token = data.get("session_token")
    final_score = int(data.get("final_score", 0))
    correct_count = int(data.get("correct_count", 0))
    wrong_count = int(data.get("wrong_count", 0))
    breakdown = data.get("breakdown", {})
    scope_summary = data.get("scope_summary", "A1")

    conn = get_connection()
    c = conn.cursor()

    if session_token:
        c.execute("""
            UPDATE arena_daily_attempts
            SET status = 'completed',
                final_score = ?,
                correct_count = ?,
                wrong_count = ?,
                scope_summary = ?,
                breakdown_json = ?,
                finished_at = CURRENT_TIMESTAMP
            WHERE session_token = ? AND user_id = ?;
        """, (final_score, correct_count, wrong_count, scope_summary, json.dumps(breakdown), session_token, uid))

    # Cập nhật điểm cho user
    exp_gain = max(0, int(final_score))
    c.execute("SELECT arena_best_score FROM users WHERE id = ?;", (uid,))
    urow = c.fetchone()
    old_best = (urow["arena_best_score"] or 0) if urow else 0
    new_best = max(old_best, int(final_score))

    c.execute("""
        UPDATE users
        SET total_exp = total_exp + ?,
            arena_best_score = ?,
            arena_total_games = arena_total_games + 1
        WHERE id = ?;
    """, (exp_gain, new_best, uid))

    if uid == 1:
        c.execute("UPDATE user_progress SET total_exp = total_exp + ? WHERE user_id = 1;", (exp_gain,))

    conn.commit()

    c.execute("SELECT id, username, total_exp, arena_best_score, arena_total_games FROM users WHERE id = ?;", (uid,))
    user_updated = dict(c.fetchone())
    conn.close()

    return jsonify({
        "success": True,
        "final_score": final_score,
        "correct_count": correct_count,
        "wrong_count": wrong_count,
        "user": user_updated
    })

@app.route("/api/arena/leaderboard", methods=["GET"])
def get_leaderboard():
    """Lấy Bảng Xếp Hạng Thực Tế từ Database: Hôm nay & Kỷ lục Mọi thời đại"""
    today = get_vn_today_str()
    conn = get_connection()
    c = conn.cursor()

    # 1. Bảng xếp hạng trong ngày hôm nay
    c.execute("""
        SELECT a.user_id, u.username, u.highest_level_code, MAX(a.final_score) as best_today_score,
               u.total_exp
        FROM arena_daily_attempts a
        JOIN users u ON a.user_id = u.id
        WHERE a.play_date = ? AND a.status = 'completed'
        GROUP BY a.user_id
        ORDER BY best_today_score DESC, u.total_exp DESC
        LIMIT 10;
    """, (today,))
    daily_rows = [dict(r) for r in c.fetchall()]

    # 2. Bảng xếp hạng All-Time
    c.execute("""
        SELECT id as user_id, username, highest_level_code, arena_best_score, total_exp, arena_total_games
        FROM users
        ORDER BY arena_best_score DESC, total_exp DESC
        LIMIT 10;
    """, ())
    all_time_rows = [dict(r) for r in c.fetchall()]
    conn.close()

    return jsonify({
        "today_date": today,
        "daily_top": daily_rows,
        "all_time_top": all_time_rows
    })

if __name__ == "__main__":
    import os
    import socket

    def is_port_in_use(p):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            return s.connect_ex(('127.0.0.1', p)) == 0

    port = int(os.environ.get("PORT", 5000))
    if port == 5000 and is_port_in_use(5000):
        print("⚠️ Cổng 5000 đang được macOS AirPlay Receiver sử dụng. Tự động chuyển sang cổng 5001...")
        port = 5001

    print(f"🚀 DeutschMeister đang chạy tại: http://127.0.0.1:{port}")
    app.run(debug=True, host="0.0.0.0", port=port)