"""
arena_generator.py - Bộ sinh & lọc câu hỏi Đấu trường Phản xạ 2 phút (9 dạng bài tập)
Tuân thủ tuyệt đối quy tắc 'Học đến đâu - Thi đến đó' theo chuẩn CEFR A1 -> B2.
"""

import json
import random
import sqlite3
from database import get_connection

LEVEL_RANK = {
    "A1": 1,
    "A2": 2,
    "B1": 3,
    "B2": 4
}

# Điểm số chuẩn theo Ma trận đặc tả kỹ thuật
TYPE_POINTS = {
    "trac_nghiem": {"correct": 5, "wrong": -2, "label": "Trắc nghiệm"},
    "dien_khuyet": {"correct": 7, "wrong": -3, "label": "Điền khuyết"},
    "dich_nghia_vd": {"correct": 6, "wrong": -3, "label": "Dịch từ: Việt → Đức"},
    "dich_nghia_dv": {"correct": 6, "wrong": -3, "label": "Dịch từ: Đức → Việt"},
    "noi_o": {"correct": 10, "wrong": -4, "label": "Nối ô (4 cặp)"},
    "dich_cau_vd": {"correct": 15, "wrong": -6, "label": "Dịch câu: Việt → Đức"},
    "dich_cau_dv": {"correct": 15, "wrong": -6, "label": "Dịch câu: Đức → Việt"},
    "nghe_dien": {"correct": 10, "wrong": -4, "label": "Nghe & Điền"},
    "dien_tao_cau": {"correct": 5, "wrong": -2, "label": "Điền tạo câu"},
    "doc_hieu": {"correct": 12, "wrong": -4, "label": "Đọc hiểu đoạn văn"}
}

# Bảng ánh xạ ID bài học hiện tại sang order
LESSON_ORDER_MAP = {
    14: ("A1", 1, "Bài 1 (P1): Làm quen, Bảng chữ cái, Đếm số"),
    15: ("A1", 2, "Bài 1 (P2): Gọi đồ, Đại từ, Chia động từ, Euro"),
    16: ("A1", 3, "Bài 2: Đồ dùng, Giống der/die/das, Mạo từ, können"),
    17: ("A1", 4, "Bài 3: Địa danh, Phương hướng, Präteritum war/waren"),
    18: ("A1", 5, "Bài 4: Nhà ở, Nominativ vs Akkusativ, Mạo từ sở hữu"),
    19: ("A1", 6, "Bài 5: Thời gian, Động từ tách, Haben in Präteritum"),
    20: ("A1", 7, "Bài 6: Dativ, Giới từ, Phương tiện, Số thứ tự, Ngày tháng năm"),
    21: ("A1", 8, "Bài 7: Beruf, Modalverben, Akkusativ vs Dativ"),
    22: ("A1", 9, "Bài 8: Stadt, Wegbeschreibung, Modalverben wollen"),
    23: ("A1", 10, "Bài 9: Du lịch - Perfekt Präteritum"),
    24: ("A1", 11, "Bài 10: Thực phẩm - So sánh hơn / So sánh nhất - Fragewort: Welch-")
}
LESSON_ORDER_MAP[25] = ("A1", 12, "Bài 11: Kleidung - Die Farbe in Akkusativ - dies- (Đại từ chỉ định) - Wetter")

def get_user_allowed_lessons(user_id):
    """
    Xác định danh sách các bài học hợp lệ cho người dùng theo luật:
    1. Các bài nằm trong user_studied_lessons
    2. Các bài <= highest_level_code và <= highest_lesson_order
    3. Nếu chưa học bài nào, mặc định cho phép các bài trong A1 hiện có
    """
    conn = get_connection()
    cursor = conn.cursor()

    # Lấy thông tin user
    cursor.execute("SELECT highest_level_code, highest_lesson_order FROM users WHERE id = ?;", (user_id,))
    u_row = cursor.fetchone()
    highest_lvl = u_row["highest_level_code"] if u_row else "A1"
    highest_order = u_row["highest_lesson_order"] if u_row else 5

    # Lấy danh sách bài đã học
    cursor.execute("SELECT lesson_id, level_code, lesson_order FROM user_studied_lessons WHERE user_id = ?;", (user_id,))
    studied_rows = cursor.fetchall()
    conn.close()

    studied_set = {r["lesson_id"] for r in studied_rows}

    allowed_lesson_ids = []
    user_rank = LEVEL_RANK.get(highest_lvl, 1)

    for lid, (lvl, order, title) in LESSON_ORDER_MAP.items():
        lvl_rank = LEVEL_RANK.get(lvl, 1)
        if lid in studied_set:
            allowed_lesson_ids.append(lid)
        elif lvl_rank < user_rank:
            allowed_lesson_ids.append(lid)
        elif lvl_rank == user_rank and order <= highest_order:
            allowed_lesson_ids.append(lid)

    # Nếu vì lý do nào đó rỗng, mặc định mở tối thiểu Bài 1 P1 hoặc tất cả bài A1 hiện có
    if not allowed_lesson_ids:
        allowed_lesson_ids = list(LESSON_ORDER_MAP.keys())

    return allowed_lesson_ids

# =============================================================================
# KHO DỮ LIỆU TỰ CHẾ PROCEDURAL THEO TỪNG BÀI HỌC (LESSON 1 -> 5)
# =============================================================================

ARENA_DATA_BY_LESSON = {
    # -------------------------------------------------------------------------
    # BÀI 1 (P1): Làm quen, Phát âm, Đếm số, Chào hỏi, Giờ giấc
    # -------------------------------------------------------------------------
    1: {
        "vocab_pairs": [
            ("Hallo!", "Xin chào! (thân mật)"),
            ("Guten Morgen!", "Chào buổi sáng!"),
            ("Guten Tag!", "Chào ngày mới / Buổi trưa!"),
            ("Guten Abend!", "Chào buổi tối!"),
            ("Gute Nacht!", "Chúc ngủ ngon!"),
            ("Auf Wiedersehen!", "Hẹn gặp lại! (trang trọng)"),
            ("Tschüss!", "Tạm biệt! (thân mật)"),
            ("Bis morgen!", "Hẹn gặp lại ngày mai!"),
            ("eins", "Số 1"),
            ("sechzehn", "Số 16"),
            ("siebzehn", "Số 17"),
            ("dreißig", "Số 30"),
            ("einundzwanzig", "Số 21"),
            ("hundert", "Một trăm (100)"),
            ("tausend", "Một nghìn (1000)")
        ],
        "noi_o_sets": [
            [
                {"left": "Hallo!", "right": "Xin chào! (thân mật)"},
                {"left": "Auf Wiedersehen!", "right": "Hẹn gặp lại! (trang trọng)"},
                {"left": "Guten Morgen!", "right": "Chào buổi sáng!"},
                {"left": "Gute Nacht!", "right": "Chúc ngủ ngon!"}
            ],
            [
                {"left": "sechzehn", "right": "Số 16 (mười sáu)"},
                {"left": "siebzehn", "right": "Số 17 (mười bảy)"},
                {"left": "dreißig", "right": "Số 30 (ba mươi)"},
                {"left": "einundzwanzig", "right": "Số 21 (hai mươi mốt)"}
            ]
        ],
        "sentences_vd": [
            ("Xin chào! Tôi tên là Anna.", ["Hallo! Ich heiße Anna.", "Hallo, ich bin Anna.", "Hallo! Mein Name ist Anna."]),
            ("Tôi đến từ Việt Nam.", ["Ich komme aus Vietnam.", "Ich bin aus Vietnam."]),
            ("Tôi sống ở Hải Phòng.", ["Ich wohne in Hai Phong.", "Ich lebe in Hai Phong."]),
            ("Hẹn gặp lại ngày mai!", ["Bis morgen!", "Auf Wiedersehen bis morgen!"])
        ],
        "sentences_dv": [
            ("Guten Tag! Ich heiße Anna.", ["Xin chào tôi tên là Anna", "Chào bạn tôi là Anna", "Chào ngày mới tôi tên là Anna"]),
            ("Woher kommen Sie?", ["Ngài đến từ đâu", "Bạn đến từ đâu", "Bác đến từ đâu", "Ông đến từ đâu"]),
            ("Ich wohne in Hai Phong.", ["Tôi sống ở Hải Phòng", "Mình sống tại Hải Phòng", "Tôi cư trú ở Hải Phòng"]),
            ("Auf Wiedersehen!", ["Hẹn gặp lại", "Tạm biệt ngài", "Xin hẹn gặp lại"])
        ],
        "nghe_dien_items": [
            {
                "audio_text": "Guten Tag! Ich heiße Anna.",
                "display_sentence": "Guten Tag! Ich ___ Anna.",
                "hint_vi": "Xin chào! Tôi tên là Anna.",
                "accepted_answers": ["heiße", "heisse", "bin"]
            },
            {
                "audio_text": "Woher kommen Sie? Ich komme aus Vietnam.",
                "display_sentence": "Woher kommen Sie? Ich komme ___ Vietnam.",
                "hint_vi": "Ngài đến từ đâu? Tôi đến từ Việt Nam.",
                "accepted_answers": ["aus"]
            },
            {
                "audio_text": "Auf Wiedersehen! Bis morgen!",
                "display_sentence": "Auf Wiedersehen! Bis ___!",
                "hint_vi": "Hẹn gặp lại! Hẹn ngày mai nhé!",
                "accepted_answers": ["morgen"]
            }
        ],
        "dien_tao_cau_items": [
            {
                "question": "Điền vào 2 chỗ trống để tạo thành câu: 'Tôi tên là Anna. Tôi đến từ Việt Nam.'",
                "display_frame": "Ich ___ Anna. Ich komme ___ Vietnam.",
                "word_bank_hints": ["heiße", "aus", "wohne", "in", "bist"],
                "accepted_answers": ["heiße / aus", "heisse / aus", "bin / aus"],
                "explanation": "Động từ heißen đi với ngôi ich là 'heiße', giới từ chỉ xuất xứ là 'aus'."
            }
        ]
    },

    # -------------------------------------------------------------------------
    # BÀI 1 (P2): Kaffee oder Tee? - Gọi đồ, Đại từ, Chia động từ, Euro
    # -------------------------------------------------------------------------
    2: {
        "vocab_pairs": [
            ("der Kaffee", "cà phê"),
            ("der Tee", "trà"),
            ("die Milch", "sữa"),
            ("der Zucker", "đường"),
            ("ohne Zucker", "không đường"),
            ("mit viel Milch", "với nhiều sữa"),
            ("zusammen oder getrennt", "thanh toán chung hay riêng"),
            ("zahlen", "thanh toán"),
            ("möchten", "muốn"),
            ("trinken", "uống"),
            ("nehmen", "lấy/dùng"),
            ("arbeiten", "làm việc")
        ],
        "noi_o_sets": [
            [
                {"left": "Kaffee mit Milch", "right": "Cà phê có sữa"},
                {"left": "Tee ohne Zucker", "right": "Trà không đường"},
                {"left": "zusammen bitte", "right": "Thanh toán chung, làm ơn"},
                {"left": "getrennt bitte", "right": "Thanh toán riêng, làm ơn"}
            ],
            [
                {"left": "ich trinke", "right": "tôi uống"},
                {"left": "du nimmst", "right": "bạn chọn món / lấy"},
                {"left": "er arbeitet", "right": "anh ấy làm việc"},
                {"left": "wir möchten", "right": "chúng tôi muốn"}
            ]
        ],
        "sentences_vd": [
            ("Tôi uống cà phê với nhiều sữa.", ["Ich trinke Kaffee mit viel Milch."]),
            ("Cho trà không đường, làm ơn.", ["Tee ohne Zucker, bitte.", "Einen Tee ohne Zucker bitte."]),
            ("Chúng tôi muốn thanh toán.", ["Wir möchten bitte zahlen.", "Wir möchten zahlen, bitte."]),
            ("Thanh toán chung hay riêng?", ["Zusammen oder getrennt?", "Zahlen wir zusammen oder getrennt?"])
        ],
        "sentences_dv": [
            ("Was möchten Sie trinken?", ["Quý khách muốn uống gì", "Ngài muốn uống gì", "Bạn muốn uống gì ạ", "Quý khách dùng đồ uống gì"]),
            ("Wir möchten bitte zahlen.", ["Chúng tôi muốn thanh toán", "Làm ơn tính tiền cho chúng tôi", "Cho chúng tôi trả tiền"]),
            ("Das macht drei Euro neunundneunzig.", ["Tổng cộng hết 3,99 Euro", "Hết 3 euro 99 cent", "Số tiền là 3,99 Euro"]),
            ("Marc arbeitet bei der Post.", ["Marc làm việc tại bưu điện", "Marc làm việc ở bưu điện"])
        ],
        "nghe_dien_items": [
            {
                "audio_text": "Was möchten Sie trinken?",
                "display_sentence": "Was ___ Sie trinken?",
                "hint_vi": "Quý khách muốn uống gì ạ?",
                "accepted_answers": ["möchten", "moechten"]
            },
            {
                "audio_text": "Ich trinke Kaffee mit viel Milch.",
                "display_sentence": "Ich trinke Kaffee ___ viel Milch.",
                "hint_vi": "Tôi uống cà phê với nhiều sữa.",
                "accepted_answers": ["mit"]
            },
            {
                "audio_text": "Zusammen oder getrennt?",
                "display_sentence": "Zusammen ___ getrennt?",
                "hint_vi": "Thanh toán chung hay riêng ạ?",
                "accepted_answers": ["oder"]
            }
        ],
        "dien_tao_cau_items": [
            {
                "question": "Điền vào 2 chỗ trống để tạo thành câu gọi món: 'Chúng tôi muốn gọi trà.'",
                "display_frame": "Wir ___ bitte einen ___.",
                "word_bank_hints": ["möchten", "Tee", "trinken", "Kaffee", "zahle"],
                "accepted_answers": ["möchten / Tee", "moechten / Tee", "nehmen / Tee"],
                "explanation": "Wir möchten + tân ngữ Tee."
            }
        ]
    },

    # -------------------------------------------------------------------------
    # BÀI 2: Sprache im Kurs - Đồ dùng, Giống der/die/das, Mạo từ, können
    # -------------------------------------------------------------------------
    3: {
        "vocab_pairs": [
            ("der Tisch", "cái bàn"),
            ("der Stuhl", "cái ghế"),
            ("der Kuli", "cây bút bi"),
            ("das Buch", "quyển sách"),
            ("das Wörterbuch", "cuốn từ điển"),
            ("das Handy", "điện thoại di động"),
            ("das Heft", "quyển vở"),
            ("die Brille", "kính mắt"),
            ("die Tafel", "cái bảng viết"),
            ("die Landkarte", "tấm bản đồ"),
            ("die Tasche", "cái túi xách"),
            ("wiederholen", "nhắc lại"),
            ("buchstabieren", "đánh vần"),
            ("verstehen", "hiểu")
        ],
        "noi_o_sets": [
            [
                {"left": "der Tisch", "right": "cái bàn (giống đực)"},
                {"left": "die Brille", "right": "kính mắt (giống cái)"},
                {"left": "das Buch", "right": "quyển sách (giống trung)"},
                {"left": "die Tafel", "right": "bảng viết (giống cái)"}
            ],
            [
                {"left": "ein Kuli", "right": "một chiếc bút bi"},
                {"left": "eine Brille", "right": "một chiếc kính mắt"},
                {"left": "kein Tisch", "right": "không phải cái bàn"},
                {"left": "keine Landkarte", "right": "không phải tấm bản đồ"}
            ]
        ],
        "sentences_vd": [
            ("Cái này tiếng Đức gọi là gì?", ["Wie heißt das auf Deutsch?", "Wie heisst das auf Deutsch?"]),
            ("Tôi không hiểu điều đó.", ["Das verstehe ich nicht.", "Ich verstehe das nicht."]),
            ("Ngài có thể vui lòng nhắc lại được không?", ["Können Sie das bitte wiederholen?", "Koennen Sie das bitte wiederholen?"]),
            ("Đó không phải cái bàn, đó là cái ghế.", ["Das ist kein Tisch, das ist ein Stuhl.", "Das ist kein Tisch, sondern ein Stuhl."])
        ],
        "sentences_dv": [
            ("Wie heißt das auf Deutsch?", ["Cái này tiếng Đức gọi là gì", "Từ này tiếng Đức là gì", "Cái đó gọi là gì bằng tiếng Đức"]),
            ("Das verstehe ich nicht.", ["Tôi không hiểu điều đó", "Tôi không hiểu", "Điều này tôi không hiểu"]),
            ("Können Sie das bitte buchstabieren?", ["Ngài có thể đánh vần từ đó được không", "Bạn làm ơn đánh vần từ này được không", "Ngài vui lòng đánh vần giúp tôi"]),
            ("Nein, das ist keine Brille. Das ist eine Landkarte.", ["Không, đó không phải kính mắt. Đó là bản đồ", "Không đây không phải chiếc kính mà là tấm bản đồ"])
        ],
        "nghe_dien_items": [
            {
                "audio_text": "Wie heißt das auf Deutsch?",
                "display_sentence": "Wie ___ das auf Deutsch?",
                "hint_vi": "Cái này tiếng Đức gọi là gì?",
                "accepted_answers": ["heißt", "heisst"]
            },
            {
                "audio_text": "Können Sie das bitte wiederholen?",
                "display_sentence": "Können Sie das bitte ___?",
                "hint_vi": "Ngài có thể vui lòng nhắc lại được không?",
                "accepted_answers": ["wiederholen"]
            },
            {
                "audio_text": "Das ist kein Tisch, das ist ein Stuhl.",
                "display_sentence": "Das ist ___ Tisch, das ist ein Stuhl.",
                "hint_vi": "Đó không phải cái bàn, đó là một cái ghế.",
                "accepted_answers": ["kein"]
            }
        ],
        "dien_tao_cau_items": [
            {
                "question": "Điền vào 2 chỗ trống để tạo câu hỏi: 'Ngài có thể đánh vần giúp tôi được không?'",
                "display_frame": "___ Sie das bitte ___?",
                "word_bank_hints": ["Können", "buchstabieren", "wiederholen", "sprechen", "kann"],
                "accepted_answers": ["Können / buchstabieren", "Koennen / buchstabieren"],
                "explanation": "Động từ khuyết thiếu Können đứng đầu câu hỏi Ja/Nein, buchstabieren nguyên mẫu ở cuối."
            }
        ]
    },

    # -------------------------------------------------------------------------
    # BÀI 3: Địa danh, Phương hướng, Präteritum (war/waren)
    # -------------------------------------------------------------------------
    4: {
        "vocab_pairs": [
            ("der Norden", "phía Bắc"),
            ("der Süden", "phía Nam"),
            ("der Osten", "phía Đông"),
            ("der Westen", "phía Tây"),
            ("im Norden von", "ở phía Bắc của"),
            ("in der Mitte von", "ở miền Trung của"),
            ("nördlich von", "nằm về phía Bắc của (tính từ)"),
            ("die Schweiz", "Thụy Sỹ (giống cái)"),
            ("die Türkei", "Thổ Nhĩ Kỳ (giống cái)"),
            ("die USA", "nước Mỹ (số nhiều)"),
            ("aus der Schweiz", "đến từ Thụy Sỹ"),
            ("in den USA", "ở nước Mỹ"),
            ("ich war", "tôi đã ở"),
            ("wir waren", "chúng tôi đã ở"),
            ("der Eiffelturm", "Tháp Eiffel (Paris)"),
            ("das Brandenburger Tor", "Cổng thành Brandenburger (Berlin)")
        ],
        "noi_o_sets": [
            [
                {"left": "der Eiffelturm", "right": "Paris (Frankreich)"},
                {"left": "das Brandenburger Tor", "right": "Berlin (Deutschland)"},
                {"left": "die Akropolis", "right": "Athen (Griechenland)"},
                {"left": "der Prater", "right": "Wien (Österreich)"}
            ],
            [
                {"left": "Hanoi", "right": "im Norden von Vietnam"},
                {"left": "Da Nang", "right": "in der Mitte von Vietnam"},
                {"left": "Hai Phong", "right": "im Nordosten von Vietnam"},
                {"left": "Long An", "right": "im Süden von Vietnam"}
            ]
        ],
        "sentences_vd": [
            ("Hà Nội nằm ở miền Bắc của Việt Nam.", ["Hanoi liegt im Norden von Vietnam.", "Hanoi liegt noerdlich von Vietnam."]),
            ("Đà Nẵng nằm ở miền Trung của Việt Nam.", ["Da Nang liegt in der Mitte von Vietnam."]),
            ("Hôm qua Paula và tôi đã ở Hải Phòng.", ["Gestern waren Paula und ich in Haiphong.", "Gestern waren wir in Haiphong."]),
            ("Ở Thụy Sỹ người ta nói tiếng Đức.", ["In der Schweiz spricht man Deutsch."])
        ],
        "sentences_dv": [
            ("Hai Phong liegt im Nordosten von Vietnam.", ["Hải Phòng nằm ở phía Đông Bắc của Việt Nam", "Hải Phòng ở miền Đông Bắc Việt Nam"]),
            ("Warst du schon in Athen?", ["Bạn đã từng đến Athens chưa", "Cậu đã đi Athens bao giờ chưa", "Bạn từng ở Athens chưa"]),
            ("Gestern waren wir in Haiphong. Es war super!", ["Hôm qua chúng tôi đã ở Hải Phòng, chuyến đi thật tuyệt vời", "Hôm qua chúng mình ở Hải Phòng rất tuyệt"]),
            ("Meine Tante kommt aus der Schweiz.", ["Bác của tôi đến từ Thụy Sỹ", "Cô của tôi đến từ Thụy Sĩ", "Dì tôi đến từ Thụy Sĩ"])
        ],
        "nghe_dien_items": [
            {
                "audio_text": "Hanoi liegt im Norden von Vietnam.",
                "display_sentence": "Hanoi liegt ___ Norden von Vietnam.",
                "hint_vi": "Hà Nội nằm ở phía Bắc của Việt Nam.",
                "accepted_answers": ["im", "in dem"]
            },
            {
                "audio_text": "Gestern waren Paula und ich in Haiphong.",
                "display_sentence": "Gestern ___ Paula und ich in Haiphong.",
                "hint_vi": "Hôm qua Paula và tôi đã ở Hải Phòng.",
                "accepted_answers": ["waren"]
            },
            {
                "audio_text": "Meine Tante kommt aus der Schweiz.",
                "display_sentence": "Meine Tante kommt aus ___ Schweiz.",
                "hint_vi": "Bác của tôi đến từ Thụy Sỹ.",
                "accepted_answers": ["der"]
            }
        ],
        "dien_tao_cau_items": [
            {
                "question": "Điền vào 2 chỗ trống để tạo câu miêu tả: 'Đà Nẵng nằm ở miền Trung Việt Nam.'",
                "display_frame": "Da Nang ___ in der ___ von Vietnam.",
                "word_bank_hints": ["liegt", "Mitte", "Norden", "waren", "ist"],
                "accepted_answers": ["liegt / Mitte"],
                "explanation": "Cấu trúc: liegt in der Mitte von Vietnam."
            }
        ]
    },

    # -------------------------------------------------------------------------
    # BÀI 4: Nhà ở, Nominativ vs Akkusativ, Mạo từ sở hữu
    # -------------------------------------------------------------------------
    5: {
        "vocab_pairs": [
            ("das Wohnzimmer", "phòng khách"),
            ("das Schlafzimmer", "phòng ngủ"),
            ("die Küche", "phòng bếp"),
            ("das Badezimmer", "phòng tắm"),
            ("das Arbeitszimmer", "phòng làm việc"),
            ("der Garten", "khu vườn"),
            ("der Balkon", "ban công"),
            ("der Flur", "hành lang"),
            ("der Keller", "tầng hầm"),
            ("der Fernseher", "chiếc tivi"),
            ("der Schrank", "cái tủ"),
            ("der Kühlschrank", "tủ lạnh"),
            ("hell", "sáng sủa"),
            ("dunkel", "tối tăm"),
            ("groß", "rộng lớn"),
            ("klein", "nhỏ bé"),
            ("einen Garten", "một khu vườn (Akkusativ)"),
            ("einen Fernseher", "một chiếc TV (Akkusativ)")
        ],
        "noi_o_sets": [
            [
                {"left": "das Wohnzimmer", "right": "Phòng khách (hell và modern)"},
                {"left": "die Küche", "right": "Phòng bếp (klein và schön)"},
                {"left": "das Arbeitszimmer", "right": "Phòng làm việc (mit Tisch und Stuhl)"},
                {"left": "der Garten", "right": "Khu vườn (sehr schön)"}
            ],
            [
                {"left": "haben + der Garten", "right": "einen Garten (Akkusativ đực)"},
                {"left": "haben + das Haus", "right": "ein Haus (giống trung giữ nguyên)"},
                {"left": "haben + die Küche", "right": "eine Küche (giống cái giữ nguyên)"},
                {"left": "finden + der Schrank", "right": "den Schrank (Akkusativ xác định)"}
            ],
            [
                {"left": "hell (sáng sủa)", "right": "dunkel (tối tăm)"},
                {"left": "groß (rộng lớn)", "right": "klein (nhỏ bé)"},
                {"left": "teuer (đắt đỏ)", "right": "billig (rẻ)"},
                {"left": "alt (cũ/cổ kính)", "right": "neu / modern (mới/hiện đại)"}
            ]
        ],
        "sentences_vd": [
            ("Chúng tôi có một khu vườn.", ["Wir haben einen Garten."]),
            ("Ngôi nhà có một hành lang.", ["Das Haus hat einen Flur."]),
            ("Tôi thấy khu vườn rất đẹp.", ["Ich finde den Garten sehr schön.", "Ich finde den Garten schoen."]),
            ("Phòng khách của tôi sáng và hiện đại.", ["Mein Wohnzimmer ist hell und modern."]),
            ("Đó có phải là con của các bạn không, Maria và Lukas?", ["Sind das eure Kinder, Maria und Lukas?"])
        ],
        "sentences_dv": [
            ("Das Haus hat einen Flur. Er ist lang und dunkel.", ["Ngôi nhà có một hành lang. Nó dài và tối", "Nhà có hành lang dài và tối tăm"]),
            ("Wir haben auch einen Garten. Ich finde den Garten sehr schön.", ["Chúng tôi cũng có một khu vườn. Tôi thấy khu vườn rất đẹp", "Chúng mình cũng có vườn, mình thấy vườn rất đẹp"]),
            ("Mein Arbeitszimmer ist klein, aber hell.", ["Phòng làm việc của tôi nhỏ nhưng sáng sủa", "Phòng làm việc của mình nhỏ mà sáng"]),
            ("Sind das eure Kinder, Maria und Lukas?", ["Đó có phải con của các bạn không Maria và Lukas", "Đây có phải là con các bạn không Maria và Lukas"])
        ],
        "nghe_dien_items": [
            {
                "audio_text": "Wir haben einen Garten.",
                "display_sentence": "Wir haben ___ Garten.",
                "hint_vi": "Chúng tôi có một khu vườn (der Garten ở Akkusativ).",
                "accepted_answers": ["einen"]
            },
            {
                "audio_text": "Ich finde den Garten sehr schön.",
                "display_sentence": "Ich finde ___ Garten sehr schön.",
                "hint_vi": "Tôi thấy khu vườn rất đẹp.",
                "accepted_answers": ["den"]
            },
            {
                "audio_text": "Sind das eure Kinder, Maria und Lukas?",
                "display_sentence": "Sind das ___ Kinder, Maria und Lukas?",
                "hint_vi": "Đó có phải con của các bạn không, Maria và Lukas?",
                "accepted_answers": ["eure"]
            }
        ],
        "dien_tao_cau_items": [
            {
                "question": "Điền vào 2 chỗ trống để tạo câu: 'Ngôi nhà có một ban công và một khu vườn.'",
                "display_frame": "Das Haus hat einen ___ und einen ___.",
                "word_bank_hints": ["Balkon", "Garten", "Küche", "Zimmer", "Haus"],
                "accepted_answers": ["Balkon / Garten", "Garten / Balkon"],
                "explanation": "Cả der Balkon và der Garten đều là giống đực, đi sau hat (Akkusativ) thành einen Balkon und einen Garten."
            }
        ]
    },
    6: {
        "name": "Bài 5: Thời gian, Động từ tách & Haben in Präteritum",
        "vocab_pairs": [
            ("die Sekunde", "giây"),
            ("die Minute", "phút"),
            ("die Stunde", "giờ / tiếng đồng hồ (thời lượng)"),
            ("der Tag", "ngày"),
            ("die Woche", "tuần"),
            ("das Wochenende", "cuối tuần"),
            ("der Monat", "tháng"),
            ("das Jahr", "năm"),
            ("die Uhr", "đồng hồ / mốc giờ"),
            ("der Montag", "thứ Hai"),
            ("der Mittwoch", "thứ Tư"),
            ("der Freitag", "thứ Sáu"),
            ("der Sonntag", "Chủ nhật"),
            ("der Morgen", "buổi sáng sớm (06:00 - 10:00)"),
            ("der Nachmittag", "buổi chiều (14:00 - 18:00)"),
            ("der Abend", "buổi tối (18:00 - 22:00)"),
            ("die Nacht", "ban đêm (22:00 - 06:00)"),
            ("der Januar", "tháng Một"),
            ("der Juni", "tháng Sáu"),
            ("der Dezember", "tháng Mười Hai"),
            ("aufstehen", "thức dậy (động từ tách)"),
            ("ausgehen", "đi ra ngoài / đi chơi (động từ tách)"),
            ("aufmachen", "mở ra (cửa, sách...)"),
            ("zumachen", "đóng lại (cửa, sách...)"),
            ("einkaufen", "đi mua sắm (động từ tách)"),
            ("anrufen", "gọi điện thoại"),
            ("fernsehen", "xem tivi"),
            ("frühstücken", "ăn sáng"),
            ("die Panne", "sự cố hỏng xe dọc đường"),
            ("die Zeit", "thời gian")
        ],
        "noi_o_sets": [
            [
                {"left": "acht Uhr fünfzehn (8h15)", "right": "Viertel nach acht"},
                {"left": "neun Uhr zehn (9h10)", "right": "zehn nach neun"},
                {"left": "zwei Uhr dreißig (2h30)", "right": "halb drei"},
                {"left": "fünf Uhr fünfzig (5h50)", "right": "zehn vor sechs"}
            ],
            [
                {"left": "um", "right": "8 Uhr (lúc 8 giờ)"},
                {"left": "am", "right": "Sonntag / Morgen (vào Chủ nhật / buổi sáng)"},
                {"left": "im", "right": "Juni / Sommer (vào tháng Sáu / mùa hè)"},
                {"left": "in der", "right": "Nacht (vào ban đêm)"}
            ],
            [
                {"left": "aufstehen", "right": "thức dậy (động từ tách)"},
                {"left": "frühstücken", "right": "ăn sáng (động từ không tách)"},
                {"left": "ausgehen", "right": "đi ra ngoài / đi chơi (động từ tách)"},
                {"left": "aufmachen", "right": "mở ra (động từ tách)"}
            ],
            [
                {"left": "ich / er / sie / es", "right": "hatte"},
                {"left": "du", "right": "hattest"},
                {"left": "wir / sie / Sie", "right": "hatten"},
                {"left": "ihr", "right": "hattet"}
            ]
        ],
        "sentences_vd": [
            ("Vào Chủ nhật chúng tôi thức dậy lúc 8 giờ.", ["Am Sonntag stehen wir um 8 Uhr auf.", "Am Sonntag stehen wir um acht Uhr auf.", "Wir stehen am Sonntag um 8 Uhr auf."]),
            ("Từ 8 giờ đến 12 giờ anh ấy làm việc.", ["Von 8 bis 12 Uhr arbeitet er.", "Er arbeitet von 8 bis 12 Uhr."]),
            ("Hôm qua chúng tôi không có thời gian, nhưng hôm nay chúng tôi có nhiều thời gian.", ["Gestern hatten wir keine Zeit, aber heute haben wir viel Zeit.", "Wir hatten gestern keine Zeit, aber heute haben wir viel Zeit."]),
            ("Vào thứ Sáu lúc 20 giờ họ đi chơi.", ["Am Freitag um 20 Uhr gehen sie aus.", "Sie gehen am Freitag um 20 Uhr aus."])
        ],
        "sentences_dv": [
            ("Sie macht die Tür auf.", ["Cô ấy mở cửa", "Cô ấy mở cánh cửa", "Cô ấy mở cửa ra", "Cô ấy mở cánh cửa ra", "Bà ấy mở cửa ra"]),
            ("Um 12 Uhr machen wir Mittagspause.", ["Vào lúc 12 giờ chúng tôi nghỉ trưa", "Lúc 12 giờ chúng tôi nghỉ trưa", "Chúng tôi nghỉ trưa lúc 12 giờ", "12 giờ chúng tôi nghỉ trưa", "Chúng mình nghỉ trưa lúc 12 giờ"]),
            ("Gestern hatten wir eine Panne, aber heute haben wir keine Panne.", ["Hôm qua chúng tôi đã gặp một sự cố, nhưng hôm nay chúng tôi không gặp sự cố nào", "Hôm qua chúng tôi có một sự cố hỏng xe, nhưng hôm nay chúng tôi không có sự cố nào"]),
            ("Um 22 Uhr geht er ins Bett.", ["Vào lúc 22 giờ anh ấy đi ngủ", "Lúc 22 giờ anh ấy đi ngủ", "Anh ấy đi ngủ lúc 22 giờ", "22 giờ anh ấy đi ngủ", "Anh ấy đi ngủ lúc 10 giờ tối"])
        ],
        "nghe_dien_items": [
            {
                "audio_text": "Am Sonntag steht er um acht Uhr auf.",
                "display_sentence": "Am Sonntag ___ er um acht Uhr auf.",
                "hint_vi": "Vào Chủ nhật anh ấy thức dậy vào lúc 8 giờ.",
                "accepted_answers": ["steht"]
            },
            {
                "audio_text": "Um neun Uhr frühstücken wir.",
                "display_sentence": "Um neun Uhr ___ wir.",
                "hint_vi": "Vào lúc 9 giờ chúng tôi ăn sáng.",
                "accepted_answers": ["frühstücken", "fruehstuecken"]
            },
            {
                "audio_text": "Entschuldigung, wir waren gestern Abend nicht bei der Party. Wir hatten eine Panne.",
                "display_sentence": "Entschuldigung, wir waren gestern Abend nicht bei der Party. Wir hatten eine ___.",
                "hint_vi": "Xin lỗi, tối qua chúng mình không có mặt ở bữa tiệc. Chúng mình đã gặp một sự cố hỏng xe.",
                "accepted_answers": ["Panne"]
            },
            {
                "audio_text": "Gestern hatte er kein Geld, aber heute hat er viel Geld.",
                "display_sentence": "Gestern ___ er kein Geld, aber heute hat er viel Geld.",
                "hint_vi": "Hôm qua anh ấy đã không có tiền, nhưng hôm nay anh ấy có nhiều tiền.",
                "accepted_answers": ["hatte"]
            }
        ],
        "dien_tao_cau_items": [
            {
                "question": "Điền vào 2 chỗ trống để tạo câu: 'Vào Chủ nhật chúng tôi thức dậy vào lúc 8 giờ.'",
                "display_frame": "Am Sonntag [1] wir um 8 Uhr [2].",
                "word_bank_hints": ["stehen", "auf", "macht", "aus", "gehen"],
                "accepted_answers": ["stehen / auf"],
                "explanation": "Khi 'Am Sonntag' đứng đầu câu, động từ gốc 'stehen' chia theo ngôi wir đứng ở vị trí số 2, tiền tố 'auf' đứng ở cuối câu."
            },
            {
                "question": "Điền vào 2 chỗ trống để tạo câu đối chiếu: 'Hôm qua chúng tôi đã gặp một sự cố, nhưng hôm nay chúng tôi không gặp sự cố nào.'",
                "display_frame": "Gestern [1] wir eine Panne, aber heute [2] wir keine Panne.",
                "word_bank_hints": ["hatten", "haben", "hatte", "habe", "waren"],
                "accepted_answers": ["hatten / haben"],
                "explanation": "Chủ ngữ wir: quá khứ dùng hatten, hiện tại dùng haben."
            }
        ]
    },
    # -------------------------------------------------------------------------
    # BÀI 6: Dativ, Giới từ, Phương tiện, Số thứ tự, Ngày tháng năm
    # -------------------------------------------------------------------------
    7: {
        "name": "Bài 6: Dativ, Giới từ, Phương tiện, Số thứ tự, Ngày tháng năm",
        "vocab_pairs": [
            ("der Bus", "xe buýt"),
            ("der Zug", "tàu hỏa"),
            ("die U-Bahn", "tàu điện ngầm"),
            ("die Straßenbahn", "tàu điện mặt đất"),
            ("das Fahrrad", "xe đạp"),
            ("das Flugzeug", "máy bay"),
            ("der Bahnhof", "nhà ga xe lửa"),
            ("der Flughafen", "sân bay"),
            ("die Haltestelle", "trạm dừng (xe buýt/tàu)"),
            ("der Schreibtisch", "bàn làm việc"),
            ("der Drucker", "máy in"),
            ("der Aufzug", "thang máy"),
            ("das Erdgeschoss", "tầng trệt"),
            ("im dritten Stock", "ở tầng ba"),
            ("zu Fuß", "đi bộ"),
            ("am ersten Mai", "vào ngày mùng 1 tháng Năm"),
            ("helfen", "giúp đỡ (+ Dativ)"),
            ("gefallen", "làm hài lòng / thích (+ Dativ)")
        ],
        "noi_o_sets": [
            [
                {"left": "mit dem Bus", "right": "bằng xe buýt"},
                {"left": "mit der U-Bahn", "right": "bằng tàu điện ngầm"},
                {"left": "mit dem Fahrrad", "right": "bằng xe đạp"},
                {"left": "zu Fuß", "right": "đi bộ"}
            ],
            [
                {"left": "eins", "right": "der erste / am ersten"},
                {"left": "drei", "right": "der dritte / am dritten"},
                {"left": "sieben", "right": "der siebte / am siebten"},
                {"left": "zwanzig", "right": "der zwanzigste / am zwanzigsten"}
            ],
            [
                {"left": "Đến nhà ga chính", "right": "zum Hauptbahnhof"},
                {"left": "Đến trường học", "right": "zur Schule"},
                {"left": "Từ sân bay", "right": "vom Flughafen"},
                {"left": "Ở chỗ bác sĩ", "right": "beim Arzt"}
            ]
        ],
        "sentences_vd": [
            ("Anh trai tôi đi làm mỗi ngày bằng xe buýt.", ["Mein Bruder fährt jeden Tag mit dem Bus zur Arbeit.", "Jeden Tag fährt mein Bruder mit dem Bus zur Arbeit."]),
            ("Văn phòng của bà Schneider nằm ở tầng ba bên cạnh thang máy.", ["Das Büro von Frau Schneider liegt im dritten Stock neben dem Aufzug."]),
            ("Hôm nay là ngày mùng 8 tháng Ba.", ["Heute ist der achte März.", "Heute ist der 8. März."]),
            ("Chiếc máy tính xách tay nằm trên bàn làm việc giữa cái đèn và điện thoại.", ["Der Laptop liegt auf dem Schreibtisch zwischen der Lampe und dem Telefon."])
        ],
        "sentences_dv": [
            ("Am Wochenende fahren unsere Großeltern mit der Straßenbahn zum Markt.", ["Vào cuối tuần ông bà của chúng tôi đi bằng tàu điện ra chợ", "Cuối tuần ông bà chúng tôi đi chợ bằng tàu điện mặt đất"]),
            ("Das Café liegt direkt zwischen der Buchhandlung und dem Kino.", ["Quán cà phê nằm ngay giữa hiệu sách và rạp chiếu phim", "Quán cà phê ở ngay giữa tiệm sách và rạp chiếu phim"]),
            ("Die Kantine befindet sich im Erdgeschoss và phòng họp ở tầng bảy.", ["Nhà ăn nằm ở tầng trệt và phòng họp ở tầng bảy", "Căn tin ở tầng trệt còn phòng họp nằm ở tầng 7"]),
            ("Vom ersten bis zum vierzehnten Juli bleibt unsere Arztpraxis geschlossen.", ["Từ ngày mùng 1 đến ngày 14 tháng 7 phòng khám bác sĩ của chúng tôi đóng cửa", "Từ ngày 1 đến ngày 14 tháng Bảy phòng khám của chúng tôi đóng cửa"])
        ],
        "dien_tao_cau_items": [
            {
                "question": "Điền vào 2 chỗ trống để tạo thành câu hoàn chỉnh:",
                "display_frame": "Jeden Morgen [1] mein Bruder mit [2] U-Bahn zur Arbeit.",
                "word_bank_hints": ["fährt", "der", "fliegt", "dem", "die"],
                "accepted_answers": ["fährt / der", "fährt/der"],
                "explanation": "Chủ ngữ mein Bruder chia động từ fährt; sau mit là Dativ của die U-Bahn -> der."
            },
            {
                "question": "Điền vào 2 chỗ trống để tạo thành câu hoàn chỉnh:",
                "display_frame": "Unser Büro liegt [1] zweiten Stock neben [2] Aufzug.",
                "word_bank_hints": ["im", "dem", "am", "der", "in"],
                "accepted_answers": ["im / dem", "im/dem"],
                "explanation": "im zweiten Stock; neben dem Aufzug (der Aufzug ở Dativ là dem)."
            }
        ]
    },
    8: {
        "name": "Bài 7: Nghề nghiệp, Modalverben, Akkusativ vs. Dativ",
        "vocab_pairs": [
            ("der Programmierer", "nam lập trình viên"),
            ("die Programmiererin", "nữ lập trình viên"),
            ("der KFZ-Mechatroniker", "thợ cơ khí ô tô"),
            ("die Werkstatt", "xưởng sửa chữa"),
            ("der Arzt", "bác sĩ"),
            ("die Ärztin", "nữ bác sĩ"),
            ("die Floristin", "nữ người bán hoa"),
            ("das Blumengeschäft", "cửa hàng hoa"),
            ("der Friseursalon", "tiệm làm tóc"),
            ("der Supermarkt", "siêu thị"),
            ("der Kindergarten", "trường mẫu giáo"),
            ("müssen", "phải, bắt buộc"),
            ("können", "có thể, biết làm"),
            ("wollen", "muốn (kế hoạch)"),
            ("dürfen", "được phép"),
            ("brauchen", "cần (+ Akkusativ)"),
            ("untersuchen", "khám bệnh (+ Akkusativ)"),
            ("helfen", "giúp đỡ (+ Dativ)")
        ],
        "noi_o_sets": [
            [
                {"left": "der Programmierer", "right": "schreibt Computerprogramme"},
                {"left": "der KFZ-Mechatroniker", "right": "repariert Autos in einer Werkstatt"},
                {"left": "die Ärztin", "right": "untersucht Patienten im Krankenhaus"},
                {"left": "die Floristin", "right": "verkauft Blumen im Blumengeschäft"}
            ],
            [
                {"left": "der Koch", "right": "die Köchin"},
                {"left": "der Arzt", "right": "die Ärztin"},
                {"left": "der Hausmann", "right": "die Hausfrau"},
                {"left": "der Krankenpfleger", "right": "die Krankenpflegerin"}
            ],
            [
                {"left": "brauchen / suchen", "right": "luôn đi với Akkusativ (einen Computer)"},
                {"left": "helfen / gefallen", "right": "luôn đi với Dativ (dem Arzt)"},
                {"left": "in den Kindergarten (Wohin?)", "right": "Akkusativ (hướng di chuyển)"},
                {"left": "im Kindergarten (Wo?)", "right": "Dativ (vị trí tĩnh)"}
            ]
        ],
        "sentences_vd": [
            ("Tôi làm nghề lập trình viên tại một công ty công nghệ thông tin.", ["Ich arbeite als Programmierer bei einer IT-Firma.", "Ich bin Programmierer bei einer IT-Firma."]),
            ("Lúc 6 giờ 15 phút Paula phải thức dậy.", ["Um 6.15 Uhr muss Paula aufstehen.", "Paula muss um 6.15 Uhr aufstehen."]),
            ("Người thợ cơ khí sửa xe ô tô trong một xưởng sửa chữa.", ["Der Mechatroniker repariert Autos in einer Werkstatt.", "Der KFZ-Mechatroniker repariert Autos in einer Werkstatt."]),
            ("Trong công việc của mình, cô ấy cần một chiếc máy tính nhanh.", ["Bei ihrer Arbeit braucht sie einen schnellen Computer."])
        ],
        "sentences_dv": [
            ("Um 16.30 Uhr muss Paula ihre Tochter vom Kindergarten abholen.", ["Lúc 16 giờ 30 phút Paula phải đón con gái từ trường mẫu giáo", "Lúc 16h30 Paula phải đón con gái từ trường mầm non"]),
            ("Frank Müller ist Lehrer von Beruf und hat jetzt Ferien.", ["Frank Müller làm nghề giáo viên và hiện đang có kỳ nghỉ", "Frank Müller là giáo viên và hiện có kỳ nghỉ"]),
            ("Der Arzt untersucht jeden Tag viele Patienten im Krankenhaus.", ["Bác sĩ khám cho nhiều bệnh nhân mỗi ngày ở trong bệnh viện", "Bác sĩ khám bệnh nhân mỗi ngày trong bệnh viện"]),
            ("Um 19 Uhr bringt der Vater seine Tochter ins Bett.", ["Lúc 19 giờ người bố đưa con gái lên giường đi ngủ", "Lúc 19 giờ người cha đưa con gái vào giường ngủ"])
        ],
        "nghe_dien_items": [
            {
                "audio_text": "Paula Rausch arbeitet als Programmiererin.",
                "display_sentence": "Paula Rausch arbeitet als ___.",
                "hint_vi": "Paula Rausch làm nghề nữ lập trình viên.",
                "accepted_answers": ["Programmiererin"]
            },
            {
                "audio_text": "Der KFZ-Mechatroniker repariert Autos in einer Werkstatt.",
                "display_sentence": "Der KFZ-Mechatroniker repariert Autos in einer ___.",
                "hint_vi": "Thợ cơ khí sửa xe trong xưởng.",
                "accepted_answers": ["Werkstatt"]
            },
            {
                "audio_text": "Bei ihrer Arbeit braucht Petra einen Computer.",
                "display_sentence": "Bei ihrer Arbeit braucht Petra ___ Computer.",
                "hint_vi": "Trong công việc của mình, Petra cần một chiếc máy tính.",
                "accepted_answers": ["einen"]
            }
        ],
        "dien_tao_cau_items": [
            {
                "question": "Điền vào 2 chỗ trống để hoàn thành câu:",
                "display_frame": "Um 6.15 Uhr [1] Paula [2].",
                "word_bank_hints": ["muss", "aufstehen", "aufsteht", "kann", "steht auf"],
                "accepted_answers": ["muss / aufstehen", "muss/aufstehen"],
                "explanation": "Động từ khuyết thiếu muss ở vị trí 2, động từ tách aufstehen đứng nguyên mẫu ở cuối câu."
            },
            {
                "question": "Điền vào 2 chỗ trống để hoàn thành câu (phân biệt Wohin? vs. Wo?):",
                "display_frame": "Frank bringt die Tochter in [1] Kindergarten und sie spielt [2] Kindergarten.",
                "word_bank_hints": ["den", "im", "dem", "in", "das"],
                "accepted_answers": ["den / im", "den/im"],
                "explanation": "Wohin? -> in den Kindergarten (Akkusativ); Wo? -> im Kindergarten (Dativ)."
            }
        ]
    },
    9: {
        "name": "Bài 8: Thành phố, Hỏi đường / Chỉ đường & Modalverben wollen",
        "vocab_pairs": [
            ("der Bahnhof", "nhà ga tàu hỏa"),
            ("der Flughafen", "sân bay"),
            ("der Supermarkt", "siêu thị"),
            ("die Kirche", "nhà thờ"),
            ("die Brücke", "cây cầu"),
            ("die Post", "bưu điện"),
            ("das Schloss", "lâu đài, cung điện"),
            ("das Brandenburger Tor", "Cổng thành Brandenburg"),
            ("der Reichstag", "Tòa nhà Quốc hội Đức"),
            ("die Museumsinsel", "Đảo Bảo tàng"),
            ("wollen", "muốn / định làm"),
            ("bummeln", "đi dạo phố, tản bộ"),
            ("vorbeigehen", "đi ngang qua"),
            ("überqueren", "băng qua đường/cầu"),
            ("geradeaus", "đi thẳng về phía trước"),
            ("rechts / links", "bên phải / bên trái")
        ],
        "noi_o_sets": [
            [
                {"left": "an ... vorbei", "right": "Dativ (an der Bank vorbei)"},
                {"left": "durch ...", "right": "Akkusativ (durch das Tor)"},
                {"left": "über ...", "right": "Akkusativ (über die Brücke)"},
                {"left": "... entlang", "right": "Akkusativ (die Straße entlang)"}
            ],
            [
                {"left": "zum Brandenburger Tor", "right": "zu + Dativ (hướng tới địa điểm)"},
                {"left": "in den Berliner Dom", "right": "in + Akkusativ (bước vào bên trong)"},
                {"left": "ich / er / sie / es", "right": "will (chia Modalverb wollen)"},
                {"left": "wir / sie / Sie", "right": "wollen (giữ nguyên mẫu đuôi -en)"}
            ]
        ],
        "sentences_vd": [
            ("Xin lỗi, làm thế nào tôi đi đến được bưu điện?", ["Entschuldigung, wie komme ich zur Post?", "Entschuldigung, wie komme ich zur Post"]),
            ("Đầu tiên Ngài đi thẳng, sau đó rẽ phải ở con đường thứ nhất.", ["Zuerst gehen Sie geradeaus, dann die erste Straße rechts.", "Zuerst gehen Sie geradeaus, dann gehen Sie die erste Straße rechts."]),
            ("Họ đi xe buýt ngang qua Phủ Thủ tướng và đi bộ qua cầu Schlossbrücke.", ["Sie fahren mit dem Bus am Bundeskanzleramt vorbei und laufen über die Schlossbrücke."]),
            ("Tối nay chúng tôi muốn xem một bộ phim ở trong rạp chiếu phim.", ["Heute Abend wollen wir noch einen Film im Kino sehen.", "Wir wollen heute Abend einen Film im Kino sehen."])
        ],
        "sentences_dv": [
            ("Zuerst gehen Sie geradeaus und dann an der Bank vorbei.", ["Đầu tiên Ngài đi thẳng và sau đó đi ngang qua ngân hàng", "Trước tiên hãy đi thẳng rồi đi ngang qua ngân hàng"]),
            ("Am Nachmittag gehen sie in den Berliner Dom und hören ein Konzert.", ["Vào buổi chiều họ đi vào Nhà thờ lớn Berlin và nghe một buổi hòa nhạc", "Buổi chiều họ vào Nhà thờ lớn Berlin nghe hòa nhạc"]),
            ("Anschließend wollen Maria und ich auf der Friedrichstraße bummeln.", ["Tiếp ngay sau đó Maria và tôi muốn đi dạo phố trên đường Friedrich", "Sau đó Maria và tôi muốn đi dạo trên đường Friedrich"]),
            ("Die Touristen gehen durch das alte Stadttor und über die Brücke.", ["Các du khách đi xuyên qua cổng thành cổ và qua cây cầu", "Du khách đi qua cổng thành cổ và qua cây cầu"])
        ],
        "nghe_dien_items": [
            {
                "audio_text": "Zuerst gehen Sie geradeaus und dann die erste Straße rechts.",
                "display_sentence": "Zuerst gehen Sie ___ und dann die erste Straße rechts.",
                "hint_vi": "Đầu tiên Ngài đi thẳng...",
                "accepted_answers": ["geradeaus"]
            },
            {
                "audio_text": "Paula und Alex gehen zum Brandenburger Tor.",
                "display_sentence": "Paula und Alex gehen ___ Brandenburger Tor.",
                "hint_vi": "Paula và Alex đi đến Cổng Brandenburg.",
                "accepted_answers": ["zum"]
            },
            {
                "audio_text": "In Deutschland will mein Bruder studieren.",
                "display_sentence": "In Deutschland ___ mein Bruder studieren.",
                "hint_vi": "Ở Đức anh trai tôi muốn học đại học.",
                "accepted_answers": ["will"]
            }
        ],
        "dien_tao_cau_items": [
            {
                "question": "Điền vào 2 chỗ trống để hoàn thành câu chỉ đường:",
                "display_frame": "Dann gehen Sie die erste Straße [1], an der Bank [2].",
                "word_bank_hints": ["rechts", "vorbei", "links", "geradeaus", "über"],
                "accepted_answers": ["rechts / vorbei", "rechts/vorbei"],
                "explanation": "Rẽ phải là rechts; đi ngang qua là an der Bank vorbei."
            },
            {
                "question": "Điền vào 2 chỗ trống để hoàn thành câu (phân biệt zum vs. in den):",
                "display_frame": "Sie gehen [1] Brandenburger Tor und dann [2] Berliner Dom.",
                "word_bank_hints": ["zum", "in den", "zur", "im", "ins"],
                "accepted_answers": ["zum / in den", "zum/in den"],
                "explanation": "zum Brandenburger Tor (đến chụp ảnh ngoài cổng); in den Berliner Dom (bước vào trong nghe nhạc)."
            }
        ]
    },
    10: {
        "name": "Bài 9: Du lịch - Perfekt Präteritum",
        "vocab_pairs": [
            ("der Wald", "rừng"),
            ("der Berg", "núi"),
            ("der Strand", "bãi biển"),
            ("die Insel", "hòn đảo"),
            ("das Meer", "biển"),
            ("das Schloss", "lâu đài"),
            ("das Reiseziel", "điểm đến du lịch"),
            ("die Radtour", "chuyến đạp xe"),
            ("der Urlaub", "kỳ nghỉ"),
            ("wandern", "đi bộ đường dài"),
            ("besichtigen", "tham quan"),
            ("übernachten", "ngủ lại / qua đêm"),
            ("einkaufen", "mua sắm"),
            ("fotografieren", "chụp ảnh"),
            ("fliegen", "bay"),
            ("schwimmen", "bơi")
        ],
        "noi_o_sets": [
            [
                {"left": "machen", "right": "gemacht (hat gemacht)"},
                {"left": "fahren", "right": "gefahren (ist gefahren)"},
                {"left": "fotografieren", "right": "fotografiert (hat fotografiert)"},
                {"left": "bleiben", "right": "geblieben (ist geblieben)"}
            ],
            [
                {"left": "ich (sein)", "right": "war (Präteritum)"},
                {"left": "wir (sein)", "right": "waren (Präteritum)"},
                {"left": "du (haben)", "right": "hattest (Präteritum)"},
                {"left": "ihr (haben)", "right": "hattet (Präteritum)"}
            ]
        ],
        "sentences_vd": [
            ("Mùa hè năm ngoái tôi đã đi du lịch đến Berlin.", ["Letzten Sommer bin ich nach Berlin gereist.", "Ich bin letzten Sommer nach Berlin gereist."]),
            ("Chúng tôi đã cắm trại bên hồ.", ["Wir haben am See gezeltet.", "Wir haben am See gezeltet"]),
            ("Hôm qua bạn đã ở đâu vậy?", ["Wo warst du gestern?", "Wo warst du gestern"])
        ],
        "sentences_dv": [
            ("Wir sind mit dem Zug nach Wien gefahren.", ["Chúng tôi đã đi tàu hỏa đến Wien", "Chúng tôi đã đi bằng tàu hỏa tới Wien"]),
            ("Die Familie hat in einer Pension übernachtet.", ["Gia đình đã ngủ lại trong một nhà nghỉ", "Gia đình đã ở qua đêm trong một nhà nghỉ"]),
            ("Das Wetter war gestern sehr schön.", ["Hôm qua thời tiết đã rất đẹp", "Thời tiết hôm qua rất đẹp"])
        ],
        "nghe_dien_items": [
            {
                "audio_text": "Meine Eltern sind letzte Woche nach Italien geflogen.",
                "display_sentence": "Meine Eltern sind letzte Woche nach Italien ___.",
                "hint_vi": "Bố mẹ tôi đã bay đến Ý vào tuần trước.",
                "accepted_answers": ["geflogen"]
            },
            {
                "audio_text": "Im Sommer haben wir zwei Nächte am See gezeltet.",
                "display_sentence": "Im Sommer haben wir zwei Nächte am See ___.",
                "hint_vi": "Vào mùa hè chúng tôi đã cắm trại hai đêm bên hồ.",
                "accepted_answers": ["gezeltet"]
            }
        ],
        "dien_tao_cau_items": [
            {
                "question": "Điền vào 2 chỗ trống để hoàn thành câu Perfekt:",
                "display_frame": "Wir [1] mit dem Zug nach Hamburg [2].",
                "word_bank_hints": ["sind", "gefahren", "haben", "gemacht", "ist"],
                "accepted_answers": ["sind / gefahren", "sind/gefahren"],
                "explanation": "fahren là chuyển động đổi vị trí nên dùng sein: wir sind ... gefahren."
            },
            {
                "question": "Điền vào 2 chỗ trống để hoàn thành câu Präteritum:",
                "display_frame": "Das Wetter [1] gestern sehr gut, und wir [2] am Strand.",
                "word_bank_hints": ["war", "waren", "hatte", "hatten", "wart"],
                "accepted_answers": ["war / waren", "war/waren"],
                "explanation": "das Wetter = es -> war; wir -> waren am Strand."
            }
        ]
    },
    11: {
        "name": "Bài 10: Thực phẩm - So sánh hơn / So sánh nhất - Fragewort: Welch-",
        "vocab_pairs": [
            ("der Käse", "phô mai"),
            ("der Kuchen", "bánh ngọt"),
            ("der Apfel", "quả táo"),
            ("der Fisch", "cá"),
            ("der Salat", "xà lách, món salad"),
            ("der Schinken", "thịt xông khói"),
            ("der Reis", "gạo, cơm"),
            ("die Butter", "bơ"),
            ("die Kartoffel", "khoai tây"),
            ("die Tomate", "cà chua"),
            ("die Möhre", "cà rốt"),
            ("die Erdbeere", "dâu tây"),
            ("die Banane", "quả chuối"),
            ("die Orange", "quả cam"),
            ("die Wurst", "xúc xích"),
            ("das Brot", "bánh mì"),
            ("das Hähnchen", "thịt gà"),
            ("das Ei", "quả trứng"),
            ("das Fleisch", "thịt"),
            ("das Obst", "hoa quả, trái cây"),
            ("das Gemüse", "rau củ"),
            ("das Müsli", "ngũ cốc ăn sáng"),
            ("das Schnitzel", "thịt tẩm bột chiên")
        ],
        "noi_o_sets": [
            [
                {"left": "billig", "right": "billiger (so sánh hơn)"},
                {"left": "teuer", "right": "teurer (bỏ âm e)"},
                {"left": "gern", "right": "lieber (bất quy tắc)"},
                {"left": "gut", "right": "besser (bất quy tắc)"}
            ],
            [
                {"left": "viel", "right": "am meisten (so sánh nhất)"},
                {"left": "gern", "right": "am liebsten (so sánh nhất)"},
                {"left": "gut", "right": "am besten (so sánh nhất)"},
                {"left": "gesund", "right": "am gesündesten (thêm Umlaut)"}
            ]
        ],
        "sentences_vd": [
            ("Quả cam rẻ hơn quả dứa.", ["Die Orange ist billiger als die Ananas.", "Die Orange ist billiger als die Ananas"]),
            ("Tôi thích ăn cá hơn thịt.", ["Ich esse lieber Fisch als Fleisch.", "Ich esse lieber Fisch als Fleisch"]),
            ("Hai lít sữa giá bao nhiêu?", ["Wie viel kosten zwei Liter Milch?", "Was kosten zwei Liter Milch?"])
        ],
        "sentences_dv": [
            ("In Vietnam essen die Menschen mehr Reis als Brot.", ["Ở Việt Nam mọi người ăn cơm nhiều hơn bánh mì", "Ở Việt Nam người ta ăn cơm nhiều hơn bánh mì", "Ở Việt Nam mọi người ăn gạo nhiều hơn bánh mì"]),
            ("Am meisten kaufe ich Obst und Gemüse auf dem Markt.", ["Tôi mua nhiều nhất là hoa quả và rau củ ở chợ", "Tôi mua hoa quả và rau củ ở chợ nhiều nhất"]),
            ("Das macht zusammen vier Euro fünfzig.", ["Tổng cộng là bốn euro năm mươi", "Tất cả là bốn euro năm mươi"])
        ],
        "nghe_dien_items": [
            {
                "audio_text": "Welches Obst kaufst du am liebsten?",
                "display_sentence": "___ Obst kaufst du am liebsten?",
                "hint_vi": "Bạn thích mua loại hoa quả nào nhất?",
                "accepted_answers": ["Welches", "welches"]
            },
            {
                "audio_text": "Meine Schwester isst mehr Gemüse als ich.",
                "display_sentence": "Meine Schwester isst ___ Gemüse als ich.",
                "hint_vi": "Chị/em gái tôi ăn rau củ nhiều hơn tôi.",
                "accepted_answers": ["mehr"]
            },
            {
                "audio_text": "Ein Kilo Birnen kostet zwei Euro neunzig.",
                "display_sentence": "Ein Kilo Birnen kostet ___ Euro neunzig.",
                "hint_vi": "Một ký lê giá hai euro chín mươi (2,90 €).",
                "accepted_answers": ["zwei", "2"]
            }
        ],
        "dien_tao_cau_items": [
            {
                "question": "Điền vào 2 chỗ trống để hoàn thành câu hỏi và đáp:",
                "display_frame": "[1] Salat möchten Sie? — [2] Salat, bitte.",
                "word_bank_hints": ["Welchen", "Den", "Welcher", "Der", "Welche", "Diesen"],
                "accepted_answers": ["Welchen / Den", "welchen / den", "Welchen/Den", "welchen/den", "welchen den", "Welchen Den", "welchen / diesen", "Welchen / Diesen", "welchen diesen", "Welchen Diesen"],
                "explanation": "Danh từ 'der Salat' là tân ngữ Akkusativ -> 'Welchen Salat möchten Sie? — Den Salat, bitte.'"
            },
            {
                "question": "Điền vào 2 chỗ trống để so sánh giá cả:",
                "display_frame": "Die Möhren sind heute [1] [2] die Tomaten.",
                "word_bank_hints": ["billiger", "als", "teurer", "wie", "mehr", "günstiger"],
                "accepted_answers": ["billiger / als", "billiger/als", "billiger als", "günstiger / als", "günstiger als"],
                "explanation": "billig -> billiger, nối bằng als: billiger als."
            },
            {
                "question": "Điền vào 2 chỗ trống để so sánh số lượng:",
                "display_frame": "Ich esse [1] Reis [2] Nudeln.",
                "word_bank_hints": ["mehr", "als", "viel", "wie", "lieber"],
                "accepted_answers": ["mehr / als", "mehr/als", "mehr als"],
                "explanation": "So sánh số lượng với danh từ: mehr ... als."
            }
        ]
    }
}

ARENA_DATA_BY_LESSON[12] = {
    "name": "Bài 11: Kleidung - Die Farbe in Akkusativ - dies- (Đại từ chỉ định) - Wetter",
    "vocab_pairs": [
        ("der Mantel", "áo khoác măng tô"),
        ("der Pullover", "áo len"),
        ("der Rock", "chân váy"),
        ("der Anzug", "bộ com lê"),
        ("der Hut", "mũ, nón"),
        ("der Gürtel", "thắt lưng"),
        ("der Schal", "khăn quàng"),
        ("der Stiefel", "đôi bốt"),
        ("die Jacke", "áo khoác ngắn"),
        ("die Hose", "quần dài"),
        ("die Bluse", "áo sơ mi nữ"),
        ("die Mütze", "mũ len"),
        ("das Kleid", "váy liền, đầm"),
        ("das Hemd", "áo sơ mi nam"),
        ("das T-Shirt", "áo phông"),
        ("das Wetter", "thời tiết"),
        ("der Regen", "cơn mưa"),
        ("der Schnee", "tuyết"),
        ("der Wind", "cơn gió"),
        ("die Sonne", "mặt trời"),
        ("die Wolke", "đám mây"),
        ("der Frühling", "mùa xuân"),
        ("der Sommer", "mùa hè"),
        ("der Herbst", "mùa thu"),
        ("der Winter", "mùa đông")
    ],
    "noi_o_sets": [
        [
            {"left": "der Mantel (m)", "right": "einen roten Mantel (Akkusativ)"},
            {"left": "die Jacke (f)", "right": "eine grüne Jacke (Akkusativ)"},
            {"left": "das Hemd (n)", "right": "ein weißes Hemd (Akkusativ)"},
            {"left": "die Schuhe (pl)", "right": "braune Schuhe (Akkusativ)"}
        ],
        [
            {"left": "Es regnet.", "right": "Trời đang mưa."},
            {"left": "Es schneit.", "right": "Tuyết đang rơi."},
            {"left": "Es ist sonnig.", "right": "Trời có nắng rực rỡ."},
            {"left": "Es ist windig.", "right": "Trời nhiều gió lộng."}
        ]
    ],
    "sentences_vd": [
        ("Anh ấy mặc một chiếc áo khoác màu đen.", ["Er trägt einen schwarzen Mantel.", "Er trägt einen schwarzen Mantel"]),
        ("Chiếc áo len này thuộc về ai?", ["Wem gehört dieser Pullover?", "Wem gehört dieser Pullover"]),
        ("Hôm nay trời nhiều mây và có gió.", ["Heute ist es bewölkt und windig.", "Heute ist es bewölkt und windig"])
    ],
    "sentences_dv": [
        ("Ich kaufe heute ein blaues T-Shirt.", ["Hôm nay tôi mua một chiếc áo phông màu xanh", "Hôm nay tôi mua một chiếc áo phông màu xanh da trời", "Hôm nay tôi mua một cái áo phông màu xanh"]),
        ("Wie ist das Wetter heute in Berlin?", ["Thời tiết hôm nay ở Berlin thế nào?", "Thời tiết hôm nay ở Berlin ra sao?", "Hôm nay thời tiết ở Berlin thế nào?"]),
        ("Diese Schuhe sind mir zu klein.", ["Đôi giày này quá chật đối với tôi", "Những chiếc giày này quá nhỏ đối với tôi", "Đôi giày này quá nhỏ đối với tôi"])
    ],
    "nghe_dien_items": [
        {
            "audio_text": "Er kauft einen roten Pullover.",
            "display_sentence": "Er kauft einen ___ Pullover.",
            "hint_vi": "Anh ấy mua một chiếc áo len màu đỏ.",
            "accepted_answers": ["roten"]
        },
        {
            "audio_text": "Im Winter ist es sehr kalt in Berlin.",
            "display_sentence": "Im Winter ist es sehr ___ in Berlin.",
            "hint_vi": "Vào mùa đông ở Berlin rất lạnh.",
            "accepted_answers": ["kalt"]
        },
        {
            "audio_text": "Gefällt dir diese Jacke?",
            "display_sentence": "Gefällt dir ___ Jacke?",
            "hint_vi": "Bạn có thích chiếc áo khoác này không?",
            "accepted_answers": ["diese"]
        }
    ],
    "dien_tao_cau_items": [
        {
            "question": "Điền vào 2 chỗ trống để hoàn thành câu mua sắm ở Akkusativ:",
            "display_frame": "Ich möchte [1] [2] Rock kaufen.",
            "word_bank_hints": ["einen", "schwarzen", "ein", "schwarzer", "eine", "schwarze"],
            "accepted_answers": ["einen / schwarzen", "einen/schwarzen", "einen schwarzen"],
            "explanation": "Danh từ 'der Rock' giống đực ở Akkusativ -> 'einen schwarzen Rock'."
        },
        {
            "question": "Điền vào 2 chỗ trống để hoàn thành câu thời tiết:",
            "display_frame": "Im Herbst [1] es oft und der [2] ist stark.",
            "word_bank_hints": ["regnet", "Wind", "schneit", "Regen", "sonnig"],
            "accepted_answers": ["regnet / Wind", "regnet/Wind", "regnet Wind"],
            "explanation": "regnet (mưa) và der Wind (cơn gió)."
        },
        {
            "question": "Điền vào 2 chỗ trống với đại từ chỉ định dies-:",
            "display_frame": "Welchen Pullover nimmst du? — Ich nehme [1] [2] hier.",
            "word_bank_hints": ["diesen", "Pullover", "dieser", "Pullover", "dieses"],
            "accepted_answers": ["diesen / Pullover", "diesen/Pullover", "diesen Pullover"],
            "explanation": "der Pullover ở Akkusativ -> diesen Pullover."
        }
    ]
}


def generate_varied_doc_hieu_questions(allowed_orders, count=15):
    """
    Sinh các câu hỏi Đọc hiểu đoạn văn phong phú bằng cách thay đổi và hoán đổi
    từ vựng cốt lõi đã học trong các bài (Bài 1 P1 -> Bài 4 A1).
    Điểm số chuẩn: Đúng: +12 EXP, Sai: -4 EXP.
    """
    pool = []

    # 1. BÀI 1 (P1): Hội thoại làm quen, chào hỏi, quê quán, số nhà
    if 1 in allowed_orders:
        names_vn = ['Anna', 'Minh', 'Linh', 'Nam', 'Hoa', 'Mai', 'Duc', 'Huong']
        teachers = ['Frau Schiller', 'Herr Müller', 'Frau Weber', 'Herr Wagner', 'Frau Meyer']
        cities_vn = [
            ('Hai Phong', '34', 'vierunddreißig'),
            ('Hanoi', '18', 'achtzehn'),
            ('Da Nang', '25', 'fünfundzwanzig'),
            ('Saigon', '72', 'zweiundsiebzig'),
            ('Hue', '45', 'fünfundvierzig')
        ]
        greetings = [
            ('Guten Morgen', 'Buổi sáng'),
            ('Guten Tag', 'Ban ngày / Buổi chiều'),
            ('Guten Abend', 'Buổi tối')
        ]

        for _ in range(2):
            nv = random.choice(names_vn)
            tc = random.choice(teachers)
            c = random.choice(cities_vn)
            gr = random.choice(greetings)

            passage = (
                f'- {tc}: {gr[0]}! Wie heißen Sie?\n'
                f'- {nv}: {gr[0]}! Ich heiße {nv}.\n'
                f'- {tc}: Woher kommen Sie, {nv}?\n'
                f'- {nv}: Ich komme aus Vietnam.\n'
                f'- {tc}: Und wo wohnen Sie?\n'
                f'- {nv}: Ich wohne in {c[0]}. Meine Hausnummer ist {c[2]} ({c[1]}).'
            )

            # Câu 1: Lời chào
            opts1 = [gr[0] + '!', 'Gute Nacht!', 'Tschüss!', 'Auf Wiedersehen!']
            random.shuffle(opts1)
            pool.append({
                'type': 'doc_hieu',
                'type_label': 'Đọc hiểu đoạn văn',
                'points_correct': 12,
                'points_wrong': -4,
                'passage': passage,
                'question': f'Lời chào mà {tc} dùng khi bắt đầu buổi học trong hội thoại là gì?',
                'options': opts1,
                'correct_answer': gr[0] + '!',
                'accepted_answers': [gr[0] + '!', gr[0]],
                'explanation': f'{tc} mở đầu hội thoại bằng câu: \'{gr[0]}!\''
            })

            # Câu 2: Thành phố nơi ở
            other_cities = [x[0] for x in cities_vn if x[0] != c[0]]
            opts2 = [c[0]] + random.sample(other_cities, 3)
            random.shuffle(opts2)
            pool.append({
                'type': 'doc_hieu',
                'type_label': 'Đọc hiểu đoạn văn',
                'points_correct': 12,
                'points_wrong': -4,
                'passage': passage,
                'question': f'Dựa vào đoạn hội thoại trên, bạn {nv} hiện đang sống ở thành phố nào?',
                'options': opts2,
                'correct_answer': c[0],
                'accepted_answers': [c[0]],
                'explanation': f'{nv} nói rõ: \'Ich wohne in {c[0]}. Meine Hausnummer ist {c[2]}.\''
            })

            # Câu 3: Số nhà
            other_nums = [x[1] for x in cities_vn if x[1] != c[1]]
            while len(other_nums) < 3:
                other_nums.append(str(random.randint(10, 99)))
            opts3 = [c[1]] + other_nums[:3]
            random.shuffle(opts3)
            pool.append({
                'type': 'doc_hieu',
                'type_label': 'Đọc hiểu đoạn văn',
                'points_correct': 12,
                'points_wrong': -4,
                'passage': passage,
                'question': f'Số nhà (Hausnummer) của {nv} trong đoạn hội thoại là số mấy?',
                'options': opts3,
                'correct_answer': c[1],
                'accepted_answers': [c[1], c[2]],
                'explanation': f'Trong hội thoại: \'{c[2]}\' tương ứng với số {c[1]}.'
            })

    # 2. BÀI 1 (P2): Quán cà phê & Giá tiền Euro
    if 2 in allowed_orders:
        cafes = ['Café Kafka', 'Café Mozart', 'Café Berlin', 'Café Schiller', 'Bistro Central']
        friends_a = ['Anna', 'Maria', 'Julia', 'Laura', 'Sophie']
        friends_b = ['Peter', 'Lukas', 'David', 'Marc', 'Thomas']
        drinks = [
            ('Kaffee', 'cà phê', '3', 'drei'),
            ('Tee mit Zitrone', 'trà chanh', '2', 'zwei'),
            ('Mineralwasser', 'nước khoáng', '3', 'drei'),
            ('Orangensaft', 'nước cam', '4', 'vier'),
            ('Bier', 'bia', '4', 'vier')
        ]

        for _ in range(2):
            cf = random.choice(cafes)
            fa = random.choice(friends_a)
            fb = random.choice(friends_b)
            d1, d2 = random.sample(drinks, 2)
            total = int(d1[2]) + int(d2[2])
            pay_mode = random.choice(['zusammen', 'getrennt'])
            pay_text = 'Zusammen, bitte!' if pay_mode == 'zusammen' else 'Getrennt, bitte!'

            passage = (
                f'Tại quán {cf}:\n'
                f'- Kellner: Guten Tag! Was möchten Sie trinken?\n'
                f'- {fa}: Ich nehme einen {d1[0]}. Was kostet der {d1[0]}?\n'
                f'- Kellner: Ein {d1[0]} kostet {d1[2]} Euro. Und für Sie?\n'
                f'- {fb}: Für mich bitte ein {d2[0]}.\n'
                f'- Kellner: Gerne! Das macht {pay_text} Insgesamt {total} Euro.'
            )

            # Câu 1: Đồ uống bạn A gọi
            opts1 = [d1[1], d2[1], 'rượu vang', 'sữa tươi']
            random.shuffle(opts1)
            pool.append({
                'type': 'doc_hieu',
                'type_label': 'Đọc hiểu đoạn văn',
                'points_correct': 12,
                'points_wrong': -4,
                'passage': passage,
                'question': f'Dựa vào hội thoại tại quán {cf}, bạn {fa} đã gọi loại đồ uống nào?',
                'options': opts1,
                'correct_answer': d1[1],
                'accepted_answers': [d1[1], d1[0]],
                'explanation': f'{fa} nói: \'Ich nehme einen {d1[0]}.\' ({d1[1]}).'
            })

            # Câu 2: Tổng số tiền
            opts2 = [f'{total} Euro', f'{total + 2} Euro', f'{total - 1} Euro', f'{int(d1[2]) * 2} Euro']
            random.shuffle(opts2)
            pool.append({
                'type': 'doc_hieu',
                'type_label': 'Đọc hiểu đoạn văn',
                'points_correct': 12,
                'points_wrong': -4,
                'passage': passage,
                'question': f'Tổng số tiền thanh toán (Insgesamt) cho cả 2 đồ uống là bao nhiêu?',
                'options': opts2,
                'correct_answer': f'{total} Euro',
                'accepted_answers': [f'{total} Euro', str(total)],
                'explanation': f'Giá {d1[0]} ({d1[2]}€) + {d2[0]} ({d2[2]}€) = {total} Euro.'
            })

    # 3. BÀI 2: Lớp học & Đồ dùng học tập (der/die/das)
    if 3 in allowed_orders:
        classroom_items = [
            ('der Kuli', 'bút bi', 'Marc', 'ein Kuli'),
            ('das Wörterbuch', 'từ điển', 'Anna', 'ein Wörterbuch'),
            ('das Heft', 'quyển vở', 'David', 'ein Heft'),
            ('das Buch', 'sách tiếng Đức', 'Paula', 'ein Buch'),
            ('die Lampe', 'chiếc đèn bàn', 'Thomas', 'eine Lampe')
        ]
        for _ in range(2):
            item_choice = random.choice(classroom_items)
            item = item_choice[:2]
            student = random.choice(['Anna', 'David', 'Paula', 'Marc'])
            other_student = 'David' if student != 'David' else 'Marc'
            passage = (
                f'Frau Schiller: Guten Morgen zusammen! Was ist das auf Deutsch, {student}?\n'
                f'{student}: Das ist {item[0]}.\n'
                f'Frau Schiller: Sehr gut! Das ist {item[0]} von {student}.\n'
                f'{other_student}: Entschuldigung, wie bitte? Das verstehe ich nicht. Können Sie das bitte anschreiben?\n'
                f'Frau Schiller: Ja, natürlich! Auf dem Tisch haben wir auch eine Landkarte und drei Stühle.'
            )

            opts = [f'Của bạn {student}', f'Của bạn {other_student}', 'Của cô giáo Frau Schiller', 'Của cả lớp']
            random.shuffle(opts)
            pool.append({
                'type': 'doc_hieu',
                'type_label': 'Đọc hiểu đoạn văn',
                'points_correct': 12,
                'points_wrong': -4,
                'passage': passage,
                'question': f'Theo hội thoại trong lớp học, {item[1]} ({item[0]}) trên bàn là của ai?',
                'options': opts,
                'correct_answer': f'Của bạn {student}',
                'accepted_answers': [f'Của bạn {student}', student],
                'explanation': f'Cô giáo Frau Schiller xác nhận: \'Das ist {item[0]} von {student}.\''
            })

    # 4. BÀI 3: Bưu thiếp du lịch & Quá khứ war / waren
    if 4 in allowed_orders:
        tourists = [
            ('Peter und Paula', 'Liebe Anna', 'Hai Phong', 'im Big-C-Supermarkt', 'im Theater', 'in Do Son am Meer'),
            ('Lukas und Maria', 'Lieber Thomas', 'Berlin', 'im Museum', 'im Restaurant', 'am Brandenburger Tor'),
            ('Carlos und Julia', 'Liebe Laura', 'München', 'im Schloss', 'im Englischen Garten', 'am Marienplatz')
        ]
        for t in tourists:
            passage = (
                f'Postkarte aus {t[2]}:\n'
                f'{t[1]},\n'
                f'viele Grüße aus {t[2]}! Gestern war das Wetter super.\n'
                f'Ich war {t[3]} und meine Freundin war {t[4]}.\n'
                f'Heute sind wir {t[5]}.\n'
                f'Herzliche Grüße,\n'
                f'{t[0]}'
            )

            opts = [t[1].split()[1], 'Peter', 'Carlos', 'Lukas']
            opts = list(dict.fromkeys(opts))
            while len(opts) < 4:
                opts.append('Alex')
            random.shuffle(opts)
            pool.append({
                'type': 'doc_hieu',
                'type_label': 'Đọc hiểu đoạn văn',
                'points_correct': 12,
                'points_wrong': -4,
                'passage': passage,
                'question': f'Dựa vào bức thư bưu thiếp gửi từ {t[2]}, ai là người nhận bức thư?',
                'options': opts,
                'correct_answer': t[1].split()[1],
                'accepted_answers': [t[1].split()[1]],
                'explanation': f'Bức thư mở đầu bằng lời gửi: \'{t[1]},\''
            })

    # 5. BÀI 4: Bức thư miêu tả căn hộ / Ngôi nhà mới
    if 5 in allowed_orders:
        house_senders = ['Julia', 'Sophie', 'Thomas', 'Maximilian']
        for snd in house_senders:
            rooms = random.choice(['3', '4', '5'])
            adj = random.choice([('groß und hell', 'phòng khách'), ('gemütlich und modern', 'phòng khách')])
            passage = (
                f'Brief von {snd}:\n'
                f'Liebe Freunde,\n'
                f'unsere Wohnung ist sehr schön und hat {rooms} Zimmer.\n'
                f'Das Wohnzimmer ist {adj[0]}.\n'
                f'Aber ich finde die Küche zu klein.\n'
                f'Oben gibt es einen Balkon.\n'
                f'Viele Grüße,\n{snd}'
            )

            opts1 = [f'{rooms} phòng', '2 phòng', '6 phòng', '1 phòng']
            random.shuffle(opts1)
            pool.append({
                'type': 'doc_hieu',
                'type_label': 'Đọc hiểu đoạn văn',
                'points_correct': 12,
                'points_wrong': -4,
                'passage': passage,
                'question': f'Dựa vào bức thư của {snd}, căn hộ/ngôi nhà có tất cả bao nhiêu phòng (Zimmer)?',
                'options': opts1,
                'correct_answer': f'{rooms} phòng',
                'accepted_answers': [f'{rooms} phòng', rooms],
                'explanation': f'Trong thư viết: \'...hat {rooms} Zimmer.\''
            })

            opts2 = ['Nhà bếp (die Küche)', 'Phòng khách (das Wohnzimmer)', 'Ban công (der Balkon)', 'Phòng tắm (das Bad)']
            random.shuffle(opts2)
            pool.append({
                'type': 'doc_hieu',
                'type_label': 'Đọc hiểu đoạn văn',
                'points_correct': 12,
                'points_wrong': -4,
                'passage': passage,
                'question': f'Trong thư của {snd}, căn phòng nào bị nhận xét là quá nhỏ (zu klein)?',
                'options': opts2,
                'correct_answer': 'Nhà bếp (die Küche)',
                'accepted_answers': ['Nhà bếp (die Küche)', 'die Küche', 'Küche'],
                'explanation': f'{snd} viết rõ: \'Aber ich finde die Küche zu klein.\''
            })

    # 6. BÀI 5: Bức thư của Maria gửi Thomas (Thời gian & Präteritum hatten / Panne)
    if 6 in allowed_orders:
        passage_b5 = (
            "Lieber Thomas,\n"
            "Entschuldigung, wir waren gestern Abend nicht bei der Party. Wir hatten eine Panne.\n"
            "Ich hatte kein Handy und kein Geld für den Bus. Und ein Rad hatten Joan und ich auch nicht.\n"
            "Joan hatte ein Handy, aber sie hatte deine Nummer nicht.\n"
            "Hattet ihr eine tolle Party?\n"
            "Liebe Grüße,\nMaria"
        )
        pool.append({
            'type': 'doc_hieu',
            'type_label': 'Đọc hiểu đoạn văn',
            'points_correct': 12,
            'points_wrong': -4,
            'passage': passage_b5,
            'question': 'Tại sao Maria và Joan tối qua không đến dự bữa tiệc của Thomas?',
            'options': ['Họ gặp sự cố hỏng xe (eine Panne)', 'Họ phải đi làm ca đêm', 'Họ bị ốm', 'Họ đi xem phim'],
            'correct_answer': 'Họ gặp sự cố hỏng xe (eine Panne)',
            'accepted_answers': ['Họ gặp sự cố hỏng xe (eine Panne)', 'Panne', 'eine Panne'],
            'explanation': "Trong thư Maria giải thích: 'Wir hatten eine Panne.' (Chúng mình đã gặp một sự cố hỏng xe)."
        })
        pool.append({
            'type': 'doc_hieu',
            'type_label': 'Đọc hiểu đoạn văn',
            'points_correct': 12,
            'points_wrong': -4,
            'passage': passage_b5,
            'question': 'Trong bức thư trên, ai là người có điện thoại di động (Handy)?',
            'options': ['Joan', 'Maria', 'Thomas', 'Không ai cả'],
            'correct_answer': 'Joan',
            'accepted_answers': ['Joan'],
            'explanation': "Trong thư Maria viết: 'Ich hatte kein Handy... Joan hatte ein Handy, aber sie hatte deine Nummer nicht.'"
        })

    # 7. BÀI 7: Một ngày làm việc của Lập trình viên Paula Rausch
    if 8 in allowed_orders:
        passage_b7 = (
            "Paula Rausch ist 35 Jahre alt. Sie arbeitet als Programmiererin bei einer IT-Firma.\n"
            "Um 6.15 Uhr muss sie aufstehen. Um 7.15 Uhr muss sie mit dem Bus zur Arbeit fahren.\n"
            "Von 7.30 bis 15 Uhr arbeitet sie im Büro. Um 16.30 Uhr muss sie ihre Tochter vom Kindergarten abholen.\n"
            "Um 18.30 Uhr macht sie das Abendessen. Von 20 bis 22 Uhr kann sie fernsehen."
        )
        pool.append({
            'type': 'doc_hieu',
            'type_label': 'Đọc hiểu đoạn văn',
            'points_correct': 12,
            'points_wrong': -4,
            'passage': passage_b7,
            'question': 'Paula Rausch làm nghề gì và làm việc ở đâu?',
            'options': ['Lập trình viên tại một công ty IT', 'Giáo viên tại trường học', 'Bác sĩ tại bệnh viện', 'Người bán hoa tại cửa hàng hoa'],
            'correct_answer': 'Lập trình viên tại một công ty IT',
            'accepted_answers': ['Lập trình viên tại một công ty IT', 'Programmiererin', 'als Programmiererin bei einer IT-Firma'],
            'explanation': "Trong đoạn văn viết: 'Sie arbeitet als Programmiererin bei einer IT-Firma.'"
        })
        pool.append({
            'type': 'doc_hieu',
            'type_label': 'Đọc hiểu đoạn văn',
            'points_correct': 12,
            'points_wrong': -4,
            'passage': passage_b7,
            'question': 'Lúc 16 giờ 30 phút Paula Rausch phải làm việc gì?',
            'options': ['Đón con gái từ trường mẫu giáo', 'Nấu bữa tối cho gia đình', 'Đi xe buýt đến chỗ làm', 'Xem tivi trong phòng khách'],
            'correct_answer': 'Đón con gái từ trường mẫu giáo',
            'accepted_answers': ['Đón con gái từ trường mẫu giáo', 'ihre Tochter vom Kindergarten abholen'],
            'explanation': "Trong đoạn văn viết: 'Um 16.30 Uhr muss sie ihre Tochter vom Kindergarten abholen.'"
        })

    random.shuffle(pool)
    return pool[:count]


def build_arena_questions_for_user(user_id, count=70):
    """
    Sinh danh sách câu hỏi Đấu trường kết hợp 50% từ database exercises
    và 50% từ bộ sinh Procedural, bao phủ ĐỦ 9 DẠNG BÀI TẬP.
    """
    allowed_lids = get_user_allowed_lessons(user_id)
    allowed_orders = [LESSON_ORDER_MAP[lid][1] for lid in allowed_lids if lid in LESSON_ORDER_MAP]

    questions = []

    # 1. NGUỒN DATABASE EXERCISES (Chuyển đổi bài tập hiện có)
    conn = get_connection()
    cursor = conn.cursor()
    placeholders = ",".join("?" for _ in allowed_lids)
    cursor.execute(f"""
        SELECT id, lesson_id, exercise_type, question, correct_answer, explanation, extra_data, options_json
        FROM exercises
        WHERE lesson_id IN ({placeholders})
        ORDER BY RANDOM()
        LIMIT 45;
    """, allowed_lids)
    db_rows = cursor.fetchall()
    conn.close()

    for r in db_rows:
        lid = r["lesson_id"]
        order = LESSON_ORDER_MAP.get(lid, ("A1", 1))[1]
        extra = {}
        try:
            extra = json.loads(r["extra_data"]) if r["extra_data"] else {}
        except:
            extra = {}

        q_text = r["question"]
        correct_ans = r["correct_answer"]
        explanation = r["explanation"]
        trans = extra.get("translation", "")

        # Map exercise_type sang các dạng Đấu trường
        raw_type = r["exercise_type"]
        passage = extra.get("passage", "")
        is_doc = (raw_type == "doc") or ("đọc hiểu" in q_text.lower()) or bool(passage)

        opts = []
        if r["options_json"]:
            try:
                opts = json.loads(r["options_json"])
            except:
                opts = []

        if is_doc:
            mapped_type = "doc_hieu"
            if not passage:
                if "Anna" in q_text and ("Vietnam" in q_text or "Hai Phong" in q_text or "34" in q_text or "lời chào" in q_text.lower()):
                    passage = (
                        "Hội thoại tại lớp học tiếng Đức:\n"
                        "- Lehrerin: Guten Morgen! Wie heißen Sie?\n"
                        "- Anna: Guten Morgen! Ich heiße Anna.\n"
                        "- Lehrerin: Woher kommen Sie, Anna?\n"
                        "- Anna: Ich komme aus Vietnam.\n"
                        "- Lehrerin: Und wo wohnen Sie?\n"
                        "- Anna: Ich wohne in Hai Phong. Meine Hausnummer ist vierunddreißig."
                    )
                elif "Marc" in q_text or "Café Kafka" in q_text or "Post" in q_text:
                    passage = (
                        "Marc: Woher kommst du?\n"
                        "Anna: Ich komme aus Brasilien. Das ist mein Freund, er kommt aus Russland.\n"
                        "Marc: Und wo wohnt ihr?\n"
                        "Anna: Wir wohnen in Berlin. Wo arbeitest du?\n"
                        "Marc: Ich arbeite bei der Post."
                    )
                elif "Paula" in q_text or "Bưu thiếp" in q_text or "Cat Bi" in q_text:
                    passage = (
                        "Bưu thiếp gửi từ Hải Phòng (Postkarte aus Hai Phong):\n"
                        "Liebe Anna, viele Grüße aus Hai Phong! Gestern war das Wetter super.\n"
                        "Ich war im Big-C-Supermarkt und Paula war im Theater. Der Cat-Bi-Markt war sehr interessant.\n"
                        "Heute sind wir in Do Son am Meer. Herzliche Grüße, Peter und Paula"
                    )
                elif "Julia" in q_text or "Haus" in q_text or "Balkon" in q_text or "Zimmer" in q_text:
                    passage = (
                        "Bức thư của Julia gửi các bạn (Brief von Julia):\n"
                        "Liebe Freunde, unser Haus ist sehr alt und hat 5 Zimmer. Oben gibt es einen Balkon.\n"
                        "Aber ich finde die Küche zu klein. Das Haus hat einen Flur. Er ist lang und dunkel.\n"
                        "Viele Grüße, Julia"
                    )
        elif opts and len(opts) > 1:
            mapped_type = "trac_nghiem"
        elif raw_type == "dien_khuyet":
            mapped_type = "dien_khuyet"
        elif raw_type == "nghe":
            mapped_type = "nghe_dien"
        elif raw_type == "dich":
            # Phân biệt dịch Việt -> Đức hay Đức -> Việt
            if "Việt" in q_text or "sang tiếng Đức" in q_text:
                mapped_type = "dich_cau_vd"
            else:
                mapped_type = "dich_cau_dv"
        elif raw_type == "sap_xep":
            mapped_type = "dien_tao_cau"
        else:
            mapped_type = "dien_khuyet"

        pts = TYPE_POINTS[mapped_type]

        item = {
            "type": mapped_type,
            "type_label": pts["label"],
            "points_correct": pts["correct"],
            "points_wrong": pts["wrong"],
            "question": q_text,
            "correct_answer": correct_ans,
            "accepted_answers": [correct_ans],
            "explanation": explanation,
            "translation": trans
        }

        if passage:
            item["passage"] = passage

        if opts and len(opts) > 1:
            item["options"] = opts
        elif mapped_type == "nghe_dien":
            item["audio_text"] = extra.get("audio_text", correct_ans)
            item["display_sentence"] = q_text
            item["hint_vi"] = trans
        elif mapped_type == "dien_tao_cau":
            item["display_frame"] = q_text
            item["word_bank_hints"] = [w.strip() for w in correct_ans.replace(",", " ").split() if len(w.strip()) > 1][:5]

        questions.append(item)

    # 2. NGUỒN PROCEDURAL ĐA DẠNG HÓA 9 DẠNG BÀI
    for order in allowed_orders:
        data = ARENA_DATA_BY_LESSON.get(order)
        if not data:
            continue

        # 2.1. Dạng 3: dich_nghia_vd (Việt -> Đức)
        for de_w, vi_w in data.get("vocab_pairs", [])[:4]:
            pts = TYPE_POINTS["dich_nghia_vd"]
            # Tạo các biến thể chấp nhận được (có hoặc không có mạo từ)
            alts = [de_w]
            parts = de_w.split()
            if len(parts) == 2 and parts[0] in ["der", "die", "das", "ein", "eine"]:
                alts.append(parts[1])  # Chỉ gõ danh từ
                indef = "eine" if parts[0] == "die" else "ein"
                alts.append(f"{indef} {parts[1]}")

            questions.append({
                "type": "dich_nghia_vd",
                "type_label": pts["label"],
                "points_correct": pts["correct"],
                "points_wrong": pts["wrong"],
                "question": f"Dịch từ/cụm từ tiếng Việt sau sang tiếng Đức: „{vi_w}“",
                "prompt_vi": vi_w,
                "correct_answer": de_w,
                "accepted_answers": alts,
                "explanation": f"„{vi_w}“ trong tiếng Đức là '{de_w}'.",
                "translation": f"{de_w} = {vi_w}"
            })

        # 2.2. Dạng 4: dich_nghia_dv (Đức -> Việt)
        for de_w, vi_w in data.get("vocab_pairs", [])[2:6]:
            pts = TYPE_POINTS["dich_nghia_dv"]
            questions.append({
                "type": "dich_nghia_dv",
                "type_label": pts["label"],
                "points_correct": pts["correct"],
                "points_wrong": pts["wrong"],
                "question": f"Dịch từ/cụm từ tiếng Đức sau sang tiếng Việt: „{de_w}“",
                "prompt_de": de_w,
                "correct_answer": vi_w,
                "accepted_answers": [vi_w, vi_w.replace("!", ""), vi_w.lower()],
                "explanation": f"'{de_w}' có nghĩa tiếng Việt là: {vi_w}.",
                "translation": f"{de_w} = {vi_w}"
            })

        # 2.3. Dạng 5: noi_o (Nối 4 cặp)
        for pair_set in data.get("noi_o_sets", []):
            pts = TYPE_POINTS["noi_o"]
            # Xáo trộn cột phải
            left_items = [p["left"] for p in pair_set]
            right_items = [p["right"] for p in pair_set]
            shuffled_right = list(right_items)
            random.shuffle(shuffled_right)

            questions.append({
                "type": "noi_o",
                "type_label": pts["label"],
                "points_correct": pts["correct"],
                "points_wrong": pts["wrong"],
                "question": "Nối 4 cặp từ tương ứng ở cột trái và cột phải (Đúng cả 4 cặp: +10đ | Sai ≥1 cặp: -4đ):",
                "pairs": pair_set,
                "left_items": left_items,
                "right_items": shuffled_right,
                "correct_answer": "Nối đúng 4/4 cặp",
                "explanation": "Kiểm tra kỹ các cặp nghĩa tương ứng giữa hai cột.",
                "translation": "Nối cặp từ vựng & ý nghĩa tương ứng"
            })

        # 2.4. Dạng 6: dich_cau_vd (Câu Việt -> Đức)
        for vi_s, de_alts in data.get("sentences_vd", []):
            pts = TYPE_POINTS["dich_cau_vd"]
            questions.append({
                "type": "dich_cau_vd",
                "type_label": pts["label"],
                "points_correct": pts["correct"],
                "points_wrong": pts["wrong"],
                "question": f"Dịch câu hoàn chỉnh sau sang tiếng Đức: „{vi_s}“",
                "prompt_vi": vi_s,
                "correct_answer": de_alts[0],
                "accepted_answers": de_alts,
                "explanation": f"Câu tiếng Đức chuẩn: '{de_alts[0]}'",
                "translation": vi_s
            })

        # 2.5. Dạng 7: dich_cau_dv (Câu Đức -> Việt)
        for de_s, vi_alts in data.get("sentences_dv", []):
            pts = TYPE_POINTS["dich_cau_dv"]
            questions.append({
                "type": "dich_cau_dv",
                "type_label": pts["label"],
                "points_correct": pts["correct"],
                "points_wrong": pts["wrong"],
                "question": f"Dịch câu tiếng Đức sau sang tiếng Việt: „{de_s}“",
                "prompt_de": de_s,
                "correct_answer": vi_alts[0],
                "accepted_answers": vi_alts,
                "explanation": f"Nghĩa tiếng Việt chuẩn: '{vi_alts[0]}'",
                "translation": f"Bản dịch: {vi_alts[0]}"
            })

        # 2.6. Dạng 8: nghe_dien
        for item in data.get("nghe_dien_items", []):
            pts = TYPE_POINTS["nghe_dien"]
            questions.append({
                "type": "nghe_dien",
                "type_label": pts["label"],
                "points_correct": pts["correct"],
                "points_wrong": pts["wrong"],
                "question": "Bấm nút nghe phát âm và điền từ còn thiếu vào chỗ trống:",
                "audio_text": item["audio_text"],
                "display_sentence": item["display_sentence"],
                "hint_vi": item["hint_vi"],
                "correct_answer": item["accepted_answers"][0],
                "accepted_answers": item["accepted_answers"],
                "explanation": f"Từ còn thiếu là: '{item['accepted_answers'][0]}'.",
                "translation": item["hint_vi"]
            })

        # 2.7. Dạng 9: dien_tao_cau
        for item in data.get("dien_tao_cau_items", []):
            pts = TYPE_POINTS["dien_tao_cau"]
            questions.append({
                "type": "dien_tao_cau",
                "type_label": pts["label"],
                "points_correct": pts["correct"],
                "points_wrong": pts["wrong"],
                "question": item["question"],
                "display_frame": item["display_frame"],
                "word_bank_hints": item["word_bank_hints"],
                "correct_answer": item["accepted_answers"][0],
                "accepted_answers": item["accepted_answers"],
                "explanation": item["explanation"],
                "translation": "Hoàn thiện câu chuẩn ngữ pháp tiếng Đức"
            })

    # 2.8. Sinh các câu Đọc hiểu đoạn văn thay đổi từ vựng đã học (Đúng: +12đ | Sai: -4đ)
    doc_hieu_questions = generate_varied_doc_hieu_questions(allowed_orders, count=15)
    questions.extend(doc_hieu_questions)

    # Xáo trộn toàn bộ câu hỏi
    random.shuffle(questions)
    return questions[:count]


# -----------------------------------------------------------------------------
# BÀI 12: Körper - Gesundheit - dürfen - Pronomen im Akkusativ - Imperativ
# -----------------------------------------------------------------------------
LESSON_ORDER_MAP[26] = ("A1", 13, "Bài 12: Körper - Gesundheit - dürfen - Pronomen im Akkusativ - Imperativ")

ARENA_DATA_BY_LESSON[13] = {
    "name": "Bài 12: Körper - Gesundheit - dürfen - Pronomen im Akkusativ - Imperativ",
    "vocab_pairs": [
        ("der Kopf", "cái đầu"),
        ("der Hals", "cổ, họng"),
        ("der Rücken", "cái lưng"),
        ("der Bauch", "cái bụng"),
        ("der Arm", "cánh tay"),
        ("der Finger", "ngón tay"),
        ("der Fuß", "bàn chân"),
        ("der Zahn", "cái răng"),
        ("die Hand", "bàn tay"),
        ("die Nase", "cái mũi"),
        ("die Schulter", "cái vai"),
        ("die Brust", "lồng ngực"),
        ("das Auge", "đôi mắt"),
        ("das Ohr", "cái tai"),
        ("das Bein", "cẳng chân"),
        ("das Herz", "trái tim"),
        ("das Knie", "đầu gối"),
        ("das Medikament", "thuốc men"),
        ("das Rezept", "đơn thuốc"),
        ("das Fieber", "cơn sốt"),
        ("der Schmerz", "cơn đau"),
        ("der Husten", "bệnh ho"),
        ("der Schnupfen", "bệnh sổ mũi"),
        ("die Tablette", "thuốc viên"),
        ("die Apotheke", "hiệu thuốc")
    ],
    "noi_o_sets": [
        [
            {"left": "Mein Kopf tut mir weh.", "right": "Tôi bị đau đầu."},
            {"left": "Ich habe hohes Fieber.", "right": "Tôi bị sốt cao."},
            {"left": "Nehmen Sie diese Tablette!", "right": "Hãy uống viên thuốc này!"},
            {"left": "Hier darf man nicht rauchen.", "right": "Ở đây cấm hút thuốc."}
        ],
        [
            {"left": "Trink viel Wasser!", "right": "Hãy uống nhiều nước! (ngôi du)"},
            {"left": "Trinkt viel Wasser!", "right": "Các bạn hãy uống nhiều nước! (ngôi ihr)"},
            {"left": "Trinken Sie viel Wasser!", "right": "Xin Ngài hãy uống nhiều nước! (ngôi Sie)"},
            {"left": "Bleib im Bett!", "right": "Hãy nằm nghỉ trên giường! (ngôi du)"}
        ]
    ],
    "sentences_vd": [
        ("Xin ngài hãy uống nhiều nước!", ["Trinken Sie bitte viel Wasser!", "Trinken Sie viel Wasser!", "Bitte trinken Sie viel Wasser!"]),
        ("Ở đây người ta không được phép đỗ xe.", ["Hier darf man nicht parken.", "Man darf hier không parken.", "Man darf hier nicht parken."]),
        ("Tôi yêu bạn.", ["Ich liebe dich.", "Ich liebe dich"]),
        ("Hãy uống viên thuốc này!", ["Nimm diese Tablette!", "Nimm diese Tablette", "Nehmen Sie diese Tablette!"])
    ],
    "sentences_dv": [
        ("Mein Bauch tut mir sehr weh.", ["Bụng tôi rất đau", "Bụng tôi đau lắm", "Tôi bị đau bụng rất nhiều"]),
        ("Was fehlt Ihnen denn?", ["Ngài bị làm sao vậy?", "Ngài có vấn đề gì vậy?", "Ngài bị bệnh gì thế?"]),
        ("Hier darf man nicht rauchen.", ["Ở đây cấm hút thuốc", "Ở đây người ta không được phép hút thuốc", "Không được hút thuốc ở đây"])
    ],
    "nghe_dien_items": [
        {
            "audio_text": "Geh jeden Tag spazieren!",
            "display_sentence": "___ jeden Tag spazieren!",
            "hint_vi": "Hãy đi dạo mỗi ngày!",
            "accepted_answers": ["Geh"]
        },
        {
            "audio_text": "Der Arzt verschreibt mir ein Medikament.",
            "display_sentence": "Der Arzt verschreibt mir ein ___.",
            "hint_vi": "Bác sĩ kê cho tôi một loại thuốc.",
            "accepted_answers": ["Medikament"]
        },
        {
            "audio_text": "Hier darf man nicht parken.",
            "display_sentence": "Hier ___ man nicht parken.",
            "hint_vi": "Ở đây người ta không được phép đỗ xe.",
            "accepted_answers": ["darf"]
        }
    ],
    "dien_tao_cau_items": [
        {
            "question": "Điền vào 2 chỗ trống để hoàn thành câu cấm đoán với dürfen:",
            "display_frame": "Hier [1] man nicht [2].",
            "word_bank_hints": ["darf", "rauchen", "dürfen", "raucht"],
            "accepted_answers": ["darf / rauchen", "darf/rauchen", "darf rauchen"],
            "explanation": "man chia dürfen thành darf, động từ nguyên mẫu rauchen ở cuối câu."
        },
        {
            "question": "Điền vào 2 chỗ trống để hoàn thành câu mệnh lệnh và triệu chứng đau:",
            "display_frame": "Mein Kopf tut [1] weh. [2] Sie mir bitte!",
            "word_bank_hints": ["mir", "Helfen", "mich", "Hilf"],
            "accepted_answers": ["mir / Helfen", "mir/Helfen", "mir Helfen"],
            "explanation": "wehtun + mir; mệnh lệnh ngôi Sie: Helfen Sie."
        }
    ]
}

# -----------------------------------------------------------------------------
# BÀI 13: Ôn tập tổng hợp A1 — Động từ bất quy tắc, W-Fragen & Giao tiếp quán Cafe
# -----------------------------------------------------------------------------
LESSON_ORDER_MAP[27] = ("A1", 14, "Bài 13: Ôn tập tổng hợp A1 — Động từ bất quy tắc, W-Fragen & Giao tiếp quán Cafe")

ARENA_DATA_BY_LESSON[14] = {
    "name": "Bài 13: Ôn tập tổng hợp A1 — Động từ bất quy tắc, W-Fragen & Giao tiếp quán Cafe",
    "vocab_pairs": [
        ("der Kaffee", "cà phê"),
        ("der Tee", "trà"),
        ("der Zucker", "đường"),
        ("der Käse", "phô mai"),
        ("der Salat", "rau xà lách"),
        ("der Hund", "con chó"),
        ("der Brief", "bức thư"),
        ("das Eis", "kem, đá"),
        ("das Futter", "thức ăn thú cưng"),
        ("das Hotel", "khách sạn"),
        ("das Rathaus", "tòa thị chính"),
        ("das Gemüse", "rau củ")
    ],
    "noi_o_sets": [
        [
            {"left": "Woher kommen Sie?", "right": "Aus Vietnam."},
            {"left": "Wo wohnen Sie?", "right": "In Berlin."},
            {"left": "Wie heißen Sie?", "right": "Ich bin Anna."},
            {"left": "Was trinken Sie?", "right": "Kaffee, bitte."}
        ],
        [
            {"left": "Ist hier frei?", "right": "Ja klar, bitte."},
            {"left": "Was möchten Sie trinken?", "right": "Einen Tee, bitte."},
            {"left": "Zwei Kaffee, bitte!", "right": "Xin cho hai cà phê!"},
            {"left": "Das Mädchen liest ein Buch.", "right": "Cô bé đọc một cuốn sách."}
        ]
    ],
    "sentences_vd": [
        ("Tôi đến từ nước Đức.", ["Ich komme aus Deutschland.", "Ich komme aus Deutschland"]),
        ("Bạn sống ở đâu?", ["Wo wohnst du?", "Wo wohnst du", "Wo wohnen Sie?", "Wo wohnen Sie"]),
        ("Ông nội tôi đọc báo.", ["Mein Großvater liest die Zeitung.", "Mein Großvater liest die Zeitung", "Mein Opa liest die Zeitung."]),
        ("Các bạn ngủ ở khách sạn phải không?", ["Schlaft ihr im Hotel?", "Schlaft ihr im Hotel"])
    ],
    "sentences_dv": [
        ("Entschuldigung, ist hier frei?", ["Xin lỗi, chỗ này còn trống không?", "Xin lỗi chỗ này còn trống không?", "Xin lỗi, ở đây còn trống không?"]),
        ("Ich trinke Tee mit Zucker.", ["Tôi uống trà với đường.", "Tôi uống trà có đường.", "Tôi uống trà đường."]),
        ("Hannes gibt dem Hund das Futter.", ["Hannes cho chú chó thức ăn.", "Hannes cho chó ăn thức ăn.", "Hannes đưa thức ăn cho chó."]),
        ("Der Lehrer spricht zu leise.", ["Thầy giáo nói quá nhỏ.", "Giáo viên nói quá nhỏ.", "Thầy giáo nói quá khẽ."])
    ],
    "nghe_dien_items": [
        {
            "audio_text": "Der Vater liest die Zeitung.",
            "display_sentence": "Der Vater ___ die Zeitung.",
            "hint_vi": "Người bố đọc báo.",
            "accepted_answers": ["liest"]
        },
        {
            "audio_text": "Ich komme aus Vietnam.",
            "display_sentence": "Ich komme ___ Vietnam.",
            "hint_vi": "Tôi đến từ Việt Nam.",
            "accepted_answers": ["aus"]
        },
        {
            "audio_text": "Das Kind isst ein Eis.",
            "display_sentence": "Das Kind ___ ein Eis.",
            "hint_vi": "Đứa trẻ ăn một cây kem.",
            "accepted_answers": ["isst"]
        },
        {
            "audio_text": "Zwei Kaffee, bitte!",
            "display_sentence": "Zwei ___, bitte!",
            "hint_vi": "Xin cho hai cà phê!",
            "accepted_answers": ["Kaffee"]
        }
    ],
    "dien_tao_cau_items": [
        {
            "question": "Điền vào 2 chỗ trống để hoàn thành câu hỏi tên và xuất xứ:",
            "display_frame": "[1] heißt du und woher [2] du?",
            "word_bank_hints": ["Wie", "kommst", "Wo", "wohnst"],
            "accepted_answers": ["Wie / kommst", "Wie/kommst", "Wie kommst", "wie / kommst"],
            "explanation": "Hỏi tên dùng Wie, chủ ngữ du đi với kommst."
        },
        {
            "question": "Điền vào 2 chỗ trống để hoàn thành câu chia động từ bất quy tắc:",
            "display_frame": "Mein Bruder [1] nach München und [2] dort Freunde.",
            "word_bank_hints": ["fährt", "trifft", "fahrt", "trefft"],
            "accepted_answers": ["fährt / trifft", "fährt/trifft", "fährt trifft"],
            "explanation": "Mein Bruder (er) -> fährt (a→ä) và trifft (e→i)."
        }
    ]
}

# -----------------------------------------------------------------------------
# BÀI 14: Ôn tập A1 (§4 + §5) — Akkusativ, Possessiv, Trennbare Verben, Präteritum & Uhrzeit
# -----------------------------------------------------------------------------
LESSON_ORDER_MAP[28] = ("A1", 15, "Bài 14: Ôn tập A1 — Akkusativ, Possessivartikel, Trennbare Verben, Präteritum (haben/sein) & Uhrzeit")

ARENA_DATA_BY_LESSON[15] = {
    "name": "Bài 14: Ôn tập A1 — Akkusativ, Possessivartikel, Trennbare Verben, Präteritum (haben/sein) & Uhrzeit",
    "vocab_pairs": [
        ("der Film", "bộ phim"),
        ("das Konzert", "buổi hòa nhạc"),
        ("die Zeitung", "tờ báo"),
        ("das Bild", "bức tranh"),
        ("der Chef", "ông / bà chủ, sếp"),
        ("die Arbeit", "công việc"),
        ("der Stress", "căng thẳng"),
        ("die Eltern", "bố mẹ"),
        ("die Tochter", "con gái"),
        ("die Suppe", "món súp"),
        ("einkaufen", "mua sắm"),
        ("mitbringen", "mang theo"),
        ("anfangen", "bắt đầu"),
        ("aufhören", "dừng, kết thúc"),
        ("einladen", "mời")
    ],
    "noi_o_sets": [
        [
            {"left": "ich + die Tochter", "right": "meine Tochter"},
            {"left": "du + der Bruder", "right": "dein Bruder"},
            {"left": "wir + die Kinder", "right": "unsere Kinder"},
            {"left": "ihr + das Haus", "right": "euer Haus"}
        ],
        [
            {"left": "ein Uhr dreißig", "right": "halb zwei"},
            {"left": "vier Uhr fünfundfünfzig", "right": "fünf vor fünf"},
            {"left": "drei Uhr fünfundvierzig", "right": "Viertel vor vier"},
            {"left": "neun Uhr zwanzig", "right": "zwanzig nach neun"}
        ],
        [
            {"left": "ich / er / sie / es (haben)", "right": "hatte"},
            {"left": "du (haben)", "right": "hattest"},
            {"left": "ihr (sein)", "right": "wart"},
            {"left": "wir / sie (sein)", "right": "waren"}
        ]
    ],
    "sentences_vd": [
        ("Anh ấy mua một chiếc máy tính.", ["Er kauft einen Computer.", "Er kauft einen Computer"]),
        ("Nhà của các bạn rất rộng.", ["Euer Haus ist sehr groß.", "Euer Haus ist sehr groß"]),
        ("Tàu hỏa khởi hành lúc bảy giờ rưỡi.", ["Der Zug fährt um halb acht ab.", "Um halb acht fährt der Zug ab."]),
        ("Hôm qua các bạn ở đâu?", ["Wo wart ihr gestern?", "Wo wart ihr gestern"]),
        ("Bây giờ là tám giờ kém mười lăm.", ["Es ist Viertel vor acht.", "Es ist sieben Uhr fünfundvierzig."])
    ],
    "sentences_dv": [
        ("Wir sehen heute Abend einen Film.", ["Tối nay chúng tôi xem một bộ phim.", "Hôm nay buổi tối chúng tôi xem một bộ phim."]),
        ("Unsere Wohnung ist hell und modern.", ["Căn hộ của chúng tôi sáng sủa và hiện đại.", "Căn hộ của chúng tôi sáng và hiện đại."]),
        ("Lan ruft ihre Mutter jeden Abend an.", ["Lan gọi điện cho mẹ mỗi tối.", "Mỗi tối Lan gọi điện cho mẹ của cô ấy."]),
        ("Wir hatten am Montag keinen Stress.", ["Thứ Hai chúng tôi không bị căng thẳng.", "Vào thứ Hai chúng tôi đã không bị căng thẳng."]),
        ("Der Kurs fängt um Viertel nach neun an.", ["Khóa học bắt đầu lúc chín giờ mười lăm.", "Lớp học bắt đầu lúc chín giờ mười lăm."])
    ],
    "nghe_dien_items": [
        {
            "audio_text": "Wir sehen einen Film im Kino.",
            "display_sentence": "Wir sehen ___ Film im Kino.",
            "hint_vi": "Chúng tôi xem một bộ phim ở rạp.",
            "accepted_answers": ["einen"]
        },
        {
            "audio_text": "Eure Wohnung ist groß und hell.",
            "display_sentence": "___ Wohnung ist groß und hell.",
            "hint_vi": "Căn hộ của các bạn rộng và sáng.",
            "accepted_answers": ["Eure"]
        },
        {
            "audio_text": "Der Film fängt um halb acht an.",
            "display_sentence": "Der Film fängt um halb acht ___.",
            "hint_vi": "Bộ phim bắt đầu lúc bảy giờ rưỡi.",
            "accepted_answers": ["an"]
        },
        {
            "audio_text": "Es ist ein Uhr dreißig.",
            "display_sentence": "Es ist ___ Uhr dreißig.",
            "hint_vi": "Bây giờ là một giờ ba mươi.",
            "accepted_answers": ["ein"]
        }
    ],
    "dien_tao_cau_items": [
        {
            "question": "Điền 2 từ (mạo từ sở hữu + Akkusativ): \"Căn hộ của chúng tôi có một khu vườn.\"",
            "display_frame": "[1] Wohnung hat [2] Garten.",
            "word_bank_hints": ["Unsere", "einen", "Unser", "ein", "eine"],
            "accepted_answers": ["Unsere / einen", "Unsere/einen"],
            "explanation": "die Wohnung (f) -> Unsere; der Garten (m, Akk) -> einen."
        },
        {
            "question": "Điền 2 từ (động từ tách anrufen): \"Tôi gọi điện cho bố mẹ tôi.\"",
            "display_frame": "Ich [1] meine Eltern [2].",
            "word_bank_hints": ["rufe", "an", "anrufe", "rufen", "ab"],
            "accepted_answers": ["rufe / an", "rufe/an"],
            "explanation": "anrufen chia ngôi ich: rufe ... an (tiền tố an ở cuối câu)."
        },
        {
            "question": "Điền 2 từ (Präteritum + giờ): \"Tối qua lúc chín giờ kém mười lăm tôi đã ở nhà.\"",
            "display_frame": "Gestern [1] ich um Viertel [2] neun zu Hause.",
            "word_bank_hints": ["war", "vor", "bin", "nach", "hatte"],
            "accepted_answers": ["war / vor", "war/vor"],
            "explanation": "Gestern -> war (ich); 8:45 -> Viertel vor neun."
        }
    ]
}

# =============================================================================
# E8. BỔ SUNG CỘNG DỒN 20 CÂU ĐẤU TRƯỜNG BÀI 13 (§2+3) — CHỈ THÊM, 0 DÒNG XÓA
# (6 mạo từ, 4 sein, 4 quốc gia–ngôn ngữ, 4 phương hướng, 2 trật tự từ)
# =============================================================================
LESSON_ORDER_MAP[27] = ("A1", 14, "Bài 13: Ôn tập A1 — Mạo từ, Động từ sein, Quốc gia – Ngôn ngữ & Phương hướng")

B13_ARENA_EXTENSION_20 = [
    # 6 câu Mạo từ (Nominativ)
    {
        "type": "trac_nghiem",
        "question": "Chọn mạo từ đúng (Nominativ): „Das ist ___ Laptop.“",
        "options": ["ein", "eine", "keine", "einen"],
        "correct_answer": "ein",
        "accepted_answers": ["ein"],
        "explanation": "der Laptop (giống đực) ở Nominativ dùng ein.",
        "translation": "Đây là một chiếc laptop."
    },
    {
        "type": "trac_nghiem",
        "question": "Chọn từ phủ định đúng: „Nein, das ist ___ Lampe. Das ist eine Uhr.“",
        "options": ["keine", "kein", "nicht", "eine"],
        "correct_answer": "keine",
        "accepted_answers": ["keine"],
        "explanation": "die Lampe (giống cái) phủ định dùng keine.",
        "translation": "Không, đây không phải cái đèn. Đây là cái đồng hồ."
    },
    {
        "type": "dien_khuyet",
        "question": "Điền mạo từ phủ định (số nhiều): „Das sind ___ Stühle. Das sind Tische.“",
        "correct_answer": "keine",
        "accepted_answers": ["keine"],
        "explanation": "Số nhiều phủ định luôn dùng keine.",
        "translation": "Đây không phải những cái ghế. Đây là những cái bàn."
    },
    {
        "type": "dien_khuyet",
        "question": "Điền mạo từ xác định (đã nhắc đến): „Ich habe ein Radio. ___ Radio ist alt.“",
        "correct_answer": "Das",
        "accepted_answers": ["Das", "das"],
        "explanation": "das Radio (giống trung), nhắc lại dùng Das Radio.",
        "translation": "Tôi có một cái đài. Cái đài (đó) thì cũ."
    },
    {
        "type": "dich_cau_vd",
        "question": "Dịch sang tiếng Đức: „Đây không phải quyển vở. Đây là một quyển sách.“",
        "correct_answer": "Das ist kein Heft. Das ist ein Buch.",
        "accepted_answers": ["Das ist kein Heft. Das ist ein Buch."],
        "explanation": "das Heft → kein Heft; das Buch → ein Buch.",
        "translation": "Đây không phải quyển vở. Đây là một quyển sách."
    },
    {
        "type": "dich_nghia_vd",
        "question": "Dịch sang tiếng Đức (kèm mạo từ): „cửa ra vào“",
        "correct_answer": "die Tür",
        "accepted_answers": ["die Tür", "Tür"],
        "explanation": "Cửa ra vào là die Tür.",
        "translation": "die Tür = cửa ra vào"
    },
    # 4 câu sein (Präsens & Präteritum)
    {
        "type": "trac_nghiem",
        "question": "Chọn dạng đúng của sein: „Wo ___ ihr gestern?“",
        "options": ["wart", "warst", "seid", "waren"],
        "correct_answer": "wart",
        "accepted_answers": ["wart"],
        "explanation": "gestern → Präteritum; ngôi ihr + sein → wart.",
        "translation": "Hôm qua các bạn ở đâu?"
    },
    {
        "type": "dien_khuyet",
        "question": "Chia sein ở Präteritum: „Wir ___ gestern in der Oper.“",
        "correct_answer": "waren",
        "accepted_answers": ["waren"],
        "explanation": "wir + sein ở Präteritum là waren.",
        "translation": "Hôm qua chúng tôi ở nhà hát opera."
    },
    {
        "type": "dien_khuyet",
        "question": "Chia sein ở Präsens: „Du ___ heute im Deutschkurs.“",
        "correct_answer": "bist",
        "accepted_answers": ["bist"],
        "explanation": "heute → Präsens; du + sein → bist.",
        "translation": "Hôm nay bạn ở lớp tiếng Đức."
    },
    {
        "type": "dich_cau_dv",
        "question": "Dịch sang tiếng Việt: „Warst du schon mal im Theater?“",
        "correct_answer": "Bạn đã từng đến nhà hát chưa?",
        "accepted_answers": ["Bạn đã từng đến nhà hát chưa?", "Bạn đã từng ở nhà hát chưa?"],
        "explanation": "Warst du schon mal ... = Bạn đã từng ... chưa?",
        "translation": "Bạn đã từng đến nhà hát chưa?"
    },
    # 4 câu Quốc gia – Ngôn ngữ
    {
        "type": "trac_nghiem",
        "question": "Chọn mạo từ đúng: „Sie kommt aus ___ Niederlanden.“",
        "options": ["den", "der", "die", "dem"],
        "correct_answer": "den",
        "accepted_answers": ["den"],
        "explanation": "die Niederlande luôn số nhiều, sau aus dùng den → aus den Niederlanden.",
        "translation": "Cô ấy đến từ Hà Lan."
    },
    {
        "type": "trac_nghiem",
        "question": "Ở Ai Cập (Ägypten) ngôn ngữ thông dụng là gì?",
        "options": ["Arabisch", "Ägyptisch", "Türkisch", "Griechisch"],
        "correct_answer": "Arabisch",
        "accepted_answers": ["Arabisch"],
        "explanation": "Ngôn ngữ thông dụng của Ai Cập là Arabisch.",
        "translation": "Ở Ai Cập người ta nói tiếng Ả Rập."
    },
    {
        "type": "dien_khuyet",
        "question": "Điền mạo từ đúng: „Er kommt aus ___ Schweiz und spricht Deutsch.“",
        "correct_answer": "der",
        "accepted_answers": ["der"],
        "explanation": "die Schweiz có mạo từ, sau aus dùng der → aus der Schweiz.",
        "translation": "Anh ấy đến từ Thụy Sĩ và nói tiếng Đức."
    },
    {
        "type": "dich_cau_vd",
        "question": "Dịch sang tiếng Đức: „Cô ấy đến từ Thổ Nhĩ Kỳ và nói tiếng Thổ Nhĩ Kỳ.“",
        "correct_answer": "Sie kommt aus der Türkei und spricht Türkisch.",
        "accepted_answers": ["Sie kommt aus der Türkei und spricht Türkisch."],
        "explanation": "aus der Türkei (có mạo từ) + Türkisch (không mạo từ).",
        "translation": "Cô ấy đến từ Thổ Nhĩ Kỳ và nói tiếng Thổ Nhĩ Kỳ."
    },
    # 4 câu Phương hướng (A6 verified)
    {
        "type": "trac_nghiem",
        "question": "Chọn câu đúng (Berlin nằm trong Đức):",
        "options": [
            "Berlin liegt im Nordosten von Deutschland.",
            "Berlin liegt nordöstlich von Deutschland.",
            "Berlin liegt Nordosten von Deutschland.",
            "Berlin liegt südwestlich von Deutschland."
        ],
        "correct_answer": "Berlin liegt im Nordosten von Deutschland.",
        "accepted_answers": ["Berlin liegt im Nordosten von Deutschland."],
        "explanation": "Berlin nằm trong nước Đức nên dùng im Nordosten von Deutschland.",
        "translation": "Berlin nằm ở miền đông bắc nước Đức."
    },
    {
        "type": "trac_nghiem",
        "question": "Chọn câu đúng (Dresden và Köln tách rời):",
        "options": [
            "Dresden liegt östlich von Köln.",
            "Dresden liegt im Osten von Köln.",
            "Dresden liegt westlich von Köln.",
            "Dresden liegt Osten von Köln."
        ],
        "correct_answer": "Dresden liegt östlich von Köln.",
        "accepted_answers": ["Dresden liegt östlich von Köln."],
        "explanation": "Dresden không nằm trong Köln → dùng tính từ östlich von Köln.",
        "translation": "Dresden nằm ở phía đông của Köln."
    },
    {
        "type": "dien_khuyet",
        "question": "Điền từ còn thiếu: „Hanoi liegt ___ Norden von Vietnam.“",
        "correct_answer": "im",
        "accepted_answers": ["im"],
        "explanation": "Hà Nội nằm trong Việt Nam → im Norden von Vietnam.",
        "translation": "Hà Nội nằm ở miền bắc Việt Nam."
    },
    {
        "type": "dien_khuyet",
        "question": "Điền tính từ chỉ hướng: „Polen liegt ___ von Deutschland.“ (hướng đông)",
        "correct_answer": "östlich",
        "accepted_answers": ["östlich", "oestlich"],
        "explanation": "Ba Lan tách rời Đức → dùng tính từ östlich von Deutschland.",
        "translation": "Ba Lan nằm ở phía đông của nước Đức."
    },
    # 2 câu Trật tự từ (Satzbau)
    {
        "type": "dien_tao_cau",
        "question": "Điền 2 từ theo đúng trật tự câu hỏi: `[1] [2] du schon mal in Wien?`",
        "display_frame": "[1] [2] du schon mal in Wien?",
        "word_bank_hints": ["Warst", "du", "Bist", "in", "schon"],
        "correct_answer": "Warst / du",
        "accepted_answers": ["Warst / du", "Warst/du", "Warst du"],
        "explanation": "Câu hỏi Ja/Nein động từ Warst đứng đầu câu → Warst du schon mal in Wien?",
        "translation": "Bạn đã từng ở Wien chưa?"
    },
    {
        "type": "dien_tao_cau",
        "question": "Điền 2 từ (động từ ở vị trí 2): `Gestern [1] [2] in der Oper.` (chúng tôi)",
        "display_frame": "Gestern [1] [2] in der Oper.",
        "word_bank_hints": ["waren", "wir", "sind", "wart"],
        "correct_answer": "waren / wir",
        "accepted_answers": ["waren / wir", "waren/wir", "waren wir"],
        "explanation": "Trạng ngữ Gestern đứng đầu → động từ waren ở vị trí 2, wir đứng sau.",
        "translation": "Hôm qua chúng tôi ở nhà hát opera."
    }
]

_orig_build_arena_questions_for_user = build_arena_questions_for_user


def build_arena_questions_for_user(user_id, count=70):
    questions = _orig_build_arena_questions_for_user(user_id, count=count)
    allowed_lids = get_user_allowed_lessons(user_id)
    if 27 in allowed_lids:
        ext_items = []
        for raw in B13_ARENA_EXTENSION_20:
            pts = TYPE_POINTS.get(raw["type"], TYPE_POINTS["trac_nghiem"])
            item = dict(raw)
            item["type_label"] = pts["label"]
            item["points_correct"] = pts["correct"]
            item["points_wrong"] = pts["wrong"]
            ext_items.append(item)
        # Trộn thêm tối đa 10 câu mới từ B13_ARENA_EXTENSION_20 vào bộ đề để giữ nguyên phân bổ độ dài
        random.shuffle(ext_items)
        questions = (ext_items[:10] + questions)
        random.shuffle(questions)
        return questions[:count]
    return questions
LESSON_ORDER_MAP[29] = ("A1", 16, "Bài 15: Ôn tập A1 — Akkusativ, Modalverben (können/müssen), Số đếm – Số thứ tự – Ngày tháng & Giới từ chỉ vị trí + Dativ")

B15_ARENA_EXTENSION_20 = [
    # 4 câu Akkusativ
    {
        "type": "trac_nghiem",
        "question": "Chọn mạo từ đúng (Akkusativ): „Wir haben ___ großen Garten.“",
        "options": ["einen", "ein", "eine", "einem"],
        "correct_answer": "einen",
        "accepted_answers": ["einen"],
        "explanation": "der Garten (giống đực) ở Akkusativ đổi sang einen.",
        "translation": "Chúng tôi có một khu vườn rộng."
    },
    {
        "type": "dien_khuyet",
        "question": "Điền sở hữu Akkusativ (unser): „Wir besuchen ___ Onkel in Hamburg.“",
        "sentence": "Wir besuchen ___ Onkel in Hamburg.",
        "correct_answer": "unseren",
        "accepted_answers": ["unseren"],
        "explanation": "der Onkel (giống đực) làm tân ngữ Akkusativ → unseren.",
        "translation": "Chúng tôi thăm chú của chúng tôi ở Hamburg."
    },
    {
        "type": "trac_nghiem",
        "question": "Chọn từ phủ định đúng: „Ich brauche ___ Regenschirm.“",
        "options": ["keinen", "kein", "keine", "keinem"],
        "correct_answer": "keinen",
        "accepted_answers": ["keinen"],
        "explanation": "der Regenschirm (giống đực) ở Akkusativ phủ định bằng keinen.",
        "translation": "Tôi không cần ô."
    },
    {
        "type": "dich_cau_vd",
        "question": "Dịch sang tiếng Đức: „Cô ấy thăm ông của cô ấy.“",
        "correct_answer": "Sie besucht ihren Opa.",
        "accepted_answers": ["Sie besucht ihren Opa.", "Sie besucht ihren Opa"],
        "explanation": "der Opa giống đực Akkusativ, chủ sở hữu sie → ihren Opa.",
        "translation": "Cô ấy thăm ông của cô ấy."
    },
    # 3 câu Modalverben
    {
        "type": "trac_nghiem",
        "question": "Chọn dạng đúng của müssen: „___ ihr am Samstag arbeiten?“",
        "options": ["Müsst", "Musst", "Muss", "Müssen"],
        "correct_answer": "Müsst",
        "accepted_answers": ["Müsst"],
        "explanation": "Ngôi ihr của müssen có umlaut ü → Müsst (du mới là musst).",
        "translation": "Thứ Bảy các bạn có phải làm việc không?"
    },
    {
        "type": "trac_nghiem",
        "question": "Chọn câu đúng với động từ tách + modalverb:",
        "options": [
            "Ich muss um sechs Uhr aufstehen.",
            "Ich muss um sechs Uhr stehe auf.",
            "Ich muss aufstehen um sechs Uhr.",
            "Ich aufstehe muss um sechs Uhr."
        ],
        "correct_answer": "Ich muss um sechs Uhr aufstehen.",
        "accepted_answers": ["Ich muss um sechs Uhr aufstehen."],
        "explanation": "Sau modal, động từ tách ở nguyên mẫu không tách và đứng cuối câu.",
        "translation": "Tôi phải dậy lúc sáu giờ."
    },
    {
        "type": "dien_khuyet",
        "question": "Điền dạng đúng của können: „Er ___ drei Sprachen sprechen.“",
        "sentence": "Er ___ drei Sprachen sprechen.",
        "correct_answer": "kann",
        "accepted_answers": ["kann"],
        "explanation": "Ngôi er của können là kann (không thêm -t).",
        "translation": "Anh ấy nói được ba ngôn ngữ."
    },
    # 4 câu Số đếm / Giá tiền
    {
        "type": "trac_nghiem",
        "question": "Số 10.000 đọc bằng chữ tiếng Đức là gì?",
        "options": ["zehntausend", "hunderttausend", "tausendzehn", "zehnhundert"],
        "correct_answer": "zehntausend",
        "accepted_answers": ["zehntausend"],
        "explanation": "10 × 1.000 = zehntausend.",
        "translation": "Mười nghìn."
    },
    {
        "type": "trac_nghiem",
        "question": "Cách đọc đúng của số 21 là:",
        "options": ["einundzwanzig", "zwanzigundeins", "einsundzwanzig", "zweiundzwanzig"],
        "correct_answer": "einundzwanzig",
        "accepted_answers": ["einundzwanzig"],
        "explanation": "Đơn vị đứng trước: ein + und + zwanzig.",
        "translation": "Hai mươi mốt."
    },
    {
        "type": "dien_khuyet",
        "question": "Viết bằng chữ giá tiền 2,50 €: „Der Kaffee kostet ___“ (zwei Euro ...)",
        "sentence": "Der Kaffee kostet zwei Euro ___",
        "correct_answer": "fünfzig",
        "accepted_answers": ["fünfzig", "fuenfzig", "zwei Euro fünfzig"],
        "explanation": "2,50 € đọc là zwei Euro fünfzig.",
        "translation": "Cà phê giá 2 euro 50 xu."
    },
    {
        "type": "noi_o",
        "question": "Nối số với cách đọc tiếng Đức:",
        "pairs": [
            {"left": "16", "right": "sechzehn"},
            {"left": "17", "right": "siebzehn"},
            {"left": "30", "right": "dreißig"},
            {"left": "101", "right": "einhunderteins"}
        ],
        "correct_answer": "16 ↔ sechzehn; 17 ↔ siebzehn; 30 ↔ dreißig; 101 ↔ einhunderteins",
        "explanation": "sechzehn bỏ s, siebzehn bỏ en, dreißig có ß, 101 cuối số dùng eins.",
        "translation": "mười sáu; mười bảy; ba mươi; một trăm linh một."
    },
    # 4 câu Số thứ tự / Ngày sinh
    {
        "type": "trac_nghiem",
        "question": "Chọn số thứ tự đúng cho 3.: „Ich bin am ___ Mai geboren.“",
        "options": ["dritten", "dritte", "dreiten", "drei"],
        "correct_answer": "dritten",
        "accepted_answers": ["dritten"],
        "explanation": "Sau am (Dativ) số thứ tự thêm -en; 3 bất quy tắc → dritten.",
        "translation": "Tôi sinh ngày 3 tháng 5."
    },
    {
        "type": "trac_nghiem",
        "question": "Chọn số thứ tự đúng (Nominativ): „Heute ist der ___ Dezember.“ (7.)",
        "options": ["siebte", "siebten", "siebzehnte", "sieben"],
        "correct_answer": "siebte",
        "accepted_answers": ["siebte"],
        "explanation": "Sau der (Nominativ) dùng đuôi -e; 7 bất quy tắc là siebte.",
        "translation": "Hôm nay là ngày 7 tháng 12."
    },
    {
        "type": "dien_khuyet",
        "question": "Viết năm 2012 bằng chữ: „Meine Tochter ist ___ geboren.“",
        "sentence": "Meine Tochter ist ___ geboren.",
        "correct_answer": "zweitausendzwölf",
        "accepted_answers": ["zweitausendzwölf", "zweitausend zwölf", "zweitausendzwoelf"],
        "explanation": "Năm từ 2000 trở đi đọc như số đếm thường: zweitausendzwölf.",
        "translation": "Con gái tôi sinh năm 2012."
    },
    {
        "type": "dien_tao_cau",
        "question": "Điền 2 từ (ngày 12.4.1990): `Ich bin am [1] April [2] geboren.`",
        "display_frame": "Ich bin am [1] April [2] geboren.",
        "word_bank_hints": ["zwölften", "neunzehnhundertneunzig", "zwölfte", "neunzehnhundert"],
        "correct_answer": "zwölften / neunzehnhundertneunzig",
        "accepted_answers": ["zwölften / neunzehnhundertneunzig", "zwölften/neunzehnhundertneunzig", "zwölften neunzehnhundertneunzig"],
        "explanation": "12. sau am là zwölften; năm 1990 là neunzehnhundertneunzig.",
        "translation": "Tôi sinh ngày 12 tháng 4 năm 1990."
    },
    # 3 câu Dativ vị trí
    {
        "type": "trac_nghiem",
        "question": "Chọn đáp án đúng: „Das Foto hängt ___ Wand.“",
        "options": ["an der", "auf der", "an dem", "in der"],
        "correct_answer": "an der",
        "accepted_answers": ["an der"],
        "explanation": "Treo sát mặt tường thẳng đứng dùng an + die Wand (Dativ → der) = an der Wand.",
        "translation": "Bức ảnh treo trên tường."
    },
    {
        "type": "trac_nghiem",
        "question": "Chọn đáp án đúng: „Die Flasche steht ___ Tisch.“",
        "options": ["auf dem", "auf der", "an der", "in dem"],
        "correct_answer": "auf dem",
        "accepted_answers": ["auf dem"],
        "explanation": "Trên bề mặt dùng auf; der Tisch ở Dativ → dem.",
        "translation": "Cái chai đứng trên bàn."
    },
    {
        "type": "dien_khuyet",
        "question": "Điền mạo từ Dativ: „Das Glas steht neben ___ Flasche.“",
        "sentence": "Das Glas steht neben ___ Flasche.",
        "correct_answer": "der",
        "accepted_answers": ["der"],
        "explanation": "die Flasche (giống cái) ở Dativ đổi thành der.",
        "translation": "Cái ly đứng cạnh cái chai."
    },
    # 2 câu Tòa nhà (Gebäudeplan)
    {
        "type": "trac_nghiem",
        "question": "Theo sơ đồ tòa nhà: văn phòng ở tầng 1 (erste Etage) bên trái. Câu đúng là:",
        "options": [
            "Das Büro liegt in der ersten Etage links.",
            "Das Büro liegt in dem erste Etage links.",
            "Das Büro liegt im Erdgeschoss links.",
            "Das Büro liegt in der erste Etage links."
        ],
        "correct_answer": "Das Büro liegt in der ersten Etage links.",
        "accepted_answers": ["Das Büro liegt in der ersten Etage links."],
        "explanation": "die Etage giống cái → in der + số thứ tự -en (ersten).",
        "translation": "Văn phòng nằm ở tầng một (1.) bên trái."
    },
    {
        "type": "dien_khuyet",
        "question": "Hoàn thành câu về lối vào ở tầng trệt: „Der Eingang liegt ___ Erdgeschoss links.“",
        "sentence": "Der Eingang liegt ___ Erdgeschoss links.",
        "correct_answer": "im",
        "accepted_answers": ["im", "in dem"],
        "explanation": "das Erdgeschoss ở Dativ → in dem = im Erdgeschoss.",
        "translation": "Lối vào nằm ở tầng trệt bên trái."
    }
]

_prev_build_arena_for_b15 = build_arena_questions_for_user


def build_arena_questions_for_user(user_id, count=70):
    questions = _prev_build_arena_for_b15(user_id, count=count)
    allowed_lids = get_user_allowed_lessons(user_id)
    if 29 in allowed_lids:
        ext_items = []
        for raw in B15_ARENA_EXTENSION_20:
            pts = TYPE_POINTS.get(raw["type"], TYPE_POINTS["trac_nghiem"])
            item = dict(raw)
            item["type_label"] = pts["label"]
            item["points_correct"] = pts["correct"]
            item["points_wrong"] = pts["wrong"]
            ext_items.append(item)
        random.shuffle(ext_items)
        questions = (ext_items[:10] + questions)
        random.shuffle(questions)
        return questions[:count]
    return questions

# =============================================================================
# BỔ SUNG ĐẤU TRƯỜNG BÀI 16 (§8+9 - WEGBESCHREIBUNG · MODALVERBEN · PERFEKT)
# =============================================================================
LESSON_ORDER_MAP[30] = ("A1", 17, "Bài 16: Ôn tập A1 — Wegbeschreibung, Modalverben (wollen, müssen, können) & Perfekt (haben / sein)")

B16_ARENA_EXTENSION_20 = [
    # 6 câu Wegbeschreibung
    {
        "type": "trac_nghiem",
        "question": "Chọn giới từ chỉ đường đúng: „Gehen Sie geradeaus ___ die Brücke.“",
        "options": ["über", "in", "auf", "an"],
        "correct_answer": "über",
        "accepted_answers": ["über"],
        "explanation": "Đi băng qua cầu dùng über + Akkusativ (über die Brücke).",
        "translation": "Ngài hãy đi thẳng qua cây cầu."
    },
    {
        "type": "trac_nghiem",
        "question": "Chọn câu đúng tại ngã tư: „___ der Kreuzung gehen Sie rechts.“",
        "options": ["An", "In", "Auf", "Über"],
        "correct_answer": "An",
        "accepted_answers": ["An"],
        "explanation": "Tại ngã tư dùng giới từ an (Dativ): An der Kreuzung gehen Sie rechts.",
        "translation": "Ở ngã tư ngài rẽ phải."
    },
    {
        "type": "dien_khuyet",
        "question": "Điền số thứ tự: „Nehmen Sie die ___ Straße rechts.“ (thứ hai)",
        "sentence": "Nehmen Sie die ___ Straße rechts.",
        "correct_answer": "zweite",
        "accepted_answers": ["zweite"],
        "explanation": "die Straße ở số ít giống cái dùng số thứ tự zweite.",
        "translation": "Ngài hãy rẽ vào con đường thứ hai bên phải."
    },
    {
        "type": "dien_khuyet",
        "question": "Điền từ chỉ hướng: „Gehen Sie hier ___ bis zum Park.“ (đi thẳng)",
        "sentence": "Gehen Sie hier ___ bis zum Park.",
        "correct_answer": "geradeaus",
        "accepted_answers": ["geradeaus"],
        "explanation": "Đi thẳng là geradeaus.",
        "translation": "Ngài hãy đi thẳng ở đây cho đến công viên."
    },
    {
        "type": "trac_nghiem",
        "question": "Chọn câu hỏi đường đúng: „Wie komme ich ___ Kino?“ (das Kino)",
        "options": ["zum", "zur", "zu der", "zu den"],
        "correct_answer": "zum",
        "accepted_answers": ["zum"],
        "explanation": "das Kino (giống trung) đi với zu + dem = zum Kino.",
        "translation": "Tôi đi đến rạp chiếu phim bằng cách nào?"
    },
    {
        "type": "dich_cau_vd",
        "question": "Dịch sang tiếng Đức: „Xin lỗi, nhà ga ở đâu ạ?“",
        "correct_answer": "Entschuldigung, wo ist der Bahnhof?",
        "accepted_answers": ["Entschuldigung, wo ist der Bahnhof?", "Entschuldigung wo ist der Bahnhof"],
        "explanation": "der Bahnhof dùng Nominativ sau sein → Entschuldigung, wo ist der Bahnhof?",
        "translation": "Xin lỗi, nhà ga ở đâu ạ?"
    },
    # 7 câu Modalverben (wollen, müssen, können)
    {
        "type": "trac_nghiem",
        "question": "Chia wollen: „Mein Bruder ___ nächstes Jahr in Wien studieren.“",
        "options": ["will", "willt", "willst", "wollen"],
        "correct_answer": "will",
        "accepted_answers": ["will"],
        "explanation": "Ngôi er (Mein Bruder) của wollen là will, không thêm -t.",
        "translation": "Anh trai tôi muốn học đại học ở Viên vào năm tới."
    },
    {
        "type": "trac_nghiem",
        "question": "Chia müssen: „Kinder, ihr ___ heute früh schlafen.“",
        "options": ["müsst", "musst", "muss", "müssen"],
        "correct_answer": "müsst",
        "accepted_answers": ["müsst"],
        "explanation": "Ngôi ihr của müssen giữ Umlaut ü → müsst.",
        "translation": "Các con ơi, hôm nay các con phải đi ngủ sớm."
    },
    {
        "type": "dien_khuyet",
        "question": "Chia können lịch sự: „___ Sie das bitte wiederholen?“",
        "sentence": "___ Sie das bitte wiederholen?",
        "correct_answer": "Können",
        "accepted_answers": ["Können", "können"],
        "explanation": "Nhờ vả lịch sự với ngôi Sie dùng Können.",
        "translation": "Ngài có thể vui lòng nhắc lại điều đó không?"
    },
    {
        "type": "dien_khuyet",
        "question": "Chia müssen: „Meine Mutter ist krank. Ich ___ heute Reis kochen.“",
        "sentence": "Meine Mutter ist krank. Ich ___ heute Reis kochen.",
        "correct_answer": "muss",
        "accepted_answers": ["muss"],
        "explanation": "Ngôi ich của müssen là muss (không thêm -e).",
        "translation": "Mẹ tôi bị ốm. Hôm nay tôi phải nấu cơm."
    },
    {
        "type": "trac_nghiem",
        "question": "Chọn trật tự đúng: „(tôi / tối nay / có thể / đón bạn / không?)“",
        "options": [
            "Kannst du mich heute Abend abholen?",
            "Kannst du abholen mich heute Abend?",
            "Du kannst heute Abend abholen mich?",
            "Kannst du mich heute Abend abholst?"
        ],
        "correct_answer": "Kannst du mich heute Abend abholen?",
        "accepted_answers": ["Kannst du mich heute Abend abholen?"],
        "explanation": "Động từ tách đứng cuối câu viết liền dạng nguyên mẫu abholen.",
        "translation": "Tối nay bạn có thể đón tôi được không?"
    },
    {
        "type": "dien_tao_cau",
        "question": "Điền 2 từ (wollen + học đại học): `Wir [1] zusammen Medizin [2].`",
        "display_frame": "Wir [1] zusammen Medizin [2].",
        "word_bank_hints": ["wollen", "studieren", "will", "studiert"],
        "correct_answer": "wollen / studieren",
        "accepted_answers": ["wollen / studieren", "wollen/studieren", "wollen studieren"],
        "explanation": "wir + wollen; động từ chính cuối câu nguyên mẫu studieren.",
        "translation": "Chúng tôi muốn cùng nhau học ngành Y."
    },
    {
        "type": "dich_cau_vd",
        "question": "Dịch sang tiếng Đức: „Bạn có thể giúp tôi không?“ (ngôi du)",
        "correct_answer": "Kannst du mir helfen?",
        "accepted_answers": ["Kannst du mir helfen?", "Kannst du mir bitte helfen?"],
        "explanation": "helfen đi với Dativ mir → Kannst du mir helfen?",
        "translation": "Bạn có thể giúp tôi không?"
    },
    # 7 câu Perfekt (haben / sein & Partizip II)
    {
        "type": "trac_nghiem",
        "question": "Chọn trợ động từ: „Am Wochenende ___ wir nach Dresden gefahren.“",
        "options": ["sind", "haben", "seid", "habt"],
        "correct_answer": "sind",
        "accepted_answers": ["sind"],
        "explanation": "fahren chỉ chuyển động dùng sein; ngôi wir là sind.",
        "translation": "Cuối tuần chúng tôi đã đi đến Dresden."
    },
    {
        "type": "trac_nghiem",
        "question": "Chọn Partizip II đúng của fotografieren: „Sie hat viele Blumen ___.“",
        "options": ["fotografiert", "gefotografiert", "fotografieren", "fotografierte"],
        "correct_answer": "fotografiert",
        "accepted_answers": ["fotografiert"],
        "explanation": "Động từ đuôi -ieren không thêm ge- → fotografiert.",
        "translation": "Cô ấy đã chụp ảnh rất nhiều hoa."
    },
    {
        "type": "trac_nghiem",
        "question": "Chọn Partizip II đúng của arbeiten: „Ich habe bei einer Bank ___.“",
        "options": ["gearbeitet", "gearbeitt", "arbeitete", "arbeitet"],
        "correct_answer": "gearbeitet",
        "accepted_answers": ["gearbeitet"],
        "explanation": "Gốc arbeit- tận cùng -t thêm -et → gearbeitet.",
        "translation": "Tôi đã làm việc tại một ngân hàng."
    },
    {
        "type": "dien_khuyet",
        "question": "Điền trợ động từ Perfekt: „Wann ___ du gestern nach Hause gekommen?“",
        "sentence": "Wann ___ du gestern nach Hause gekommen?",
        "correct_answer": "bist",
        "accepted_answers": ["bist"],
        "explanation": "kommen chỉ chuyển động dùng sein; ngôi du là bist.",
        "translation": "Hôm qua bạn đã về nhà lúc nào?"
    },
    {
        "type": "dien_khuyet",
        "question": "Điền Partizip II của essen: „Zum Mittag haben wir Suppe ___.“",
        "sentence": "Zum Mittag haben wir Suppe ___.",
        "correct_answer": "gegessen",
        "accepted_answers": ["gegessen"],
        "explanation": "essen có Partizip II bất quy tắc gegessen.",
        "translation": "Bữa trưa chúng tôi đã ăn súp."
    },
    {
        "type": "dien_tao_cau",
        "question": "Điền 2 từ (Perfekt của gehen): `Jan und Jenny [1] zur Schule [2].`",
        "display_frame": "Jan und Jenny [1] zur Schule [2].",
        "word_bank_hints": ["sind", "gegangen", "haben", "gegeht"],
        "correct_answer": "sind / gegangen",
        "accepted_answers": ["sind / gegangen", "sind/gegangen", "sind gegangen"],
        "explanation": "gehen dùng sein (số nhiều → sind) + PII bất quy tắc gegangen.",
        "translation": "Jan và Jenny đã đi bộ đến trường."
    },
    {
        "type": "dich_cau_vd",
        "question": "Dịch sang tiếng Đức: „Hôm qua tôi đã đọc một quyển sách.“",
        "correct_answer": "Gestern habe ich ein Buch gelesen.",
        "accepted_answers": ["Gestern habe ich ein Buch gelesen.", "Ich habe gestern ein Buch gelesen."],
        "explanation": "lesen dùng haben + PII gelesen → Gestern habe ich ein Buch gelesen.",
        "translation": "Hôm qua tôi đã đọc một quyển sách."
    }
]

_prev_build_arena_for_b16 = build_arena_questions_for_user


def build_arena_questions_for_user(user_id, count=70):
    questions = _prev_build_arena_for_b16(user_id, count=count)
    allowed_lids = get_user_allowed_lessons(user_id)
    if 30 in allowed_lids:
        ext_items = []
        for raw in B16_ARENA_EXTENSION_20:
            pts = TYPE_POINTS.get(raw["type"], TYPE_POINTS["trac_nghiem"])
            item = dict(raw)
            item["type_label"] = pts["label"]
            item["points_correct"] = pts["correct"]
            item["points_wrong"] = pts["wrong"]
            ext_items.append(item)
        random.shuffle(ext_items)
        questions = (ext_items[:10] + questions)
        random.shuffle(questions)
        return questions[:count]
    return questions
# =============================================================================
# BỔ SUNG ĐẤU TRƯỜNG BÀI 17 (§10+11 - KOMPARATION · DIES-/WELCH- · ADJ IM AKK)
# =============================================================================
LESSON_ORDER_MAP[31] = ("A1", 18, "Bài 17: Ôn tập A1 — Komparativ & Superlativ, Demonstrativ- & Fragepronomen (dies- / welch-) & Adjektive im Akkusativ")

B17_ARENA_EXTENSION_20 = [
    # 5 câu Komparativ
    {
        "type": "trac_nghiem",
        "question": "Chọn dạng đúng: „Ich lese ___ Bücher als Comics.“",
        "options": ["lieber", "gern", "am liebsten", "besser"],
        "correct_answer": "lieber",
        "accepted_answers": ["lieber"],
        "explanation": "So sánh hơn đi với als của gern là lieber.",
        "translation": "Tôi thích đọc sách hơn truyện tranh."
    },
    {
        "type": "trac_nghiem",
        "question": "Chọn Komparativ đúng của teuer: „Dieser Mantel ist ___ als die Jacke.“",
        "options": ["teurer", "teuerer", "am teuersten", "teure"],
        "correct_answer": "teurer",
        "accepted_answers": ["teurer"],
        "explanation": "Tính từ teuer rơi chữ e trước r ở Komparativ → teurer.",
        "translation": "Chiếc áo khoác dài này đắt hơn chiếc áo khoác ngắn."
    },
    {
        "type": "dien_khuyet",
        "question": "Điền Komparativ của gut: „Quynh lernt ___ Deutsch als Manh.“",
        "sentence": "Quynh lernt ___ Deutsch als Manh.",
        "correct_answer": "besser",
        "accepted_answers": ["besser"],
        "explanation": "gut bất quy tắc sang Komparativ là besser.",
        "translation": "Quỳnh học tiếng Đức giỏi hơn Mạnh."
    },
    {
        "type": "dien_khuyet",
        "question": "Điền từ so sánh hơn: „Berlin ist größer ___ Bonn.“",
        "sentence": "Berlin ist größer ___ Bonn.",
        "correct_answer": "als",
        "accepted_answers": ["als"],
        "explanation": "So sánh hơn bắt buộc đi với als (không dùng wie).",
        "translation": "Berlin lớn hơn Bonn."
    },
    {
        "type": "dien_khuyet",
        "question": "Điền Komparativ của dunkel: „Das Schlafzimmer ist ___ als das Wohnzimmer.“",
        "sentence": "Das Schlafzimmer ist ___ als das Wohnzimmer.",
        "correct_answer": "dunkler",
        "accepted_answers": ["dunkler"],
        "explanation": "dunkel rơi chữ e trước l ở Komparativ → dunkler.",
        "translation": "Phòng ngủ tối hơn phòng khách."
    },
    # 5 câu Superlativ
    {
        "type": "trac_nghiem",
        "question": "Chọn Superlativ đúng của groß: „Dieses Zimmer ist ___.“",
        "options": ["am größten", "am größesten", "am großten", "größer"],
        "correct_answer": "am größten",
        "accepted_answers": ["am größten"],
        "explanation": "Ngoại lệ của groß ở Superlativ là am größten (không thêm e).",
        "translation": "Căn phòng này là rộng nhất."
    },
    {
        "type": "trac_nghiem",
        "question": "Chọn Superlativ đúng của gern: „Er trinkt ___ Kamillentee.“",
        "options": ["am liebsten", "am gernsten", "am besten", "lieber"],
        "correct_answer": "am liebsten",
        "accepted_answers": ["am liebsten"],
        "explanation": "Superlativ bất quy tắc của gern là am liebsten.",
        "translation": "Anh ấy thích uống trà hoa cúc nhất."
    },
    {
        "type": "dien_khuyet",
        "question": "Điền Superlativ của viel (có am): „Ich esse viel Gemüse, ___ Weißkohl.“",
        "sentence": "Ich esse viel Gemüse, ___ Weißkohl.",
        "correct_answer": "am meisten",
        "accepted_answers": ["am meisten"],
        "explanation": "viel → mehr → am meisten.",
        "translation": "Tôi ăn nhiều rau củ, nhiều nhất là bắp cải trắng."
    },
    {
        "type": "dien_khuyet",
        "question": "Điền Superlativ của alt (có am): „Meine Oma ist in der Familie ___.“",
        "sentence": "Meine Oma ist in der Familie ___.",
        "correct_answer": "am ältesten",
        "accepted_answers": ["am ältesten", "am aeltesten"],
        "explanation": "alt thêm Umlaut ä và -esten → am ältesten.",
        "translation": "Bà tôi là người lớn tuổi nhất trong gia đình."
    },
    {
        "type": "trac_nghiem",
        "question": "Chọn Superlativ đúng của hoch: „Welcher Berg ist ___?“",
        "options": ["am höchsten", "am höhsten", "am hochsten", "höher"],
        "correct_answer": "am höchsten",
        "accepted_answers": ["am höchsten"],
        "explanation": "Superlativ của hoch giữ nguyên ch → am höchsten.",
        "translation": "Ngọn núi nào cao nhất?"
    },
    # 5 câu welch- / dies-
    {
        "type": "trac_nghiem",
        "question": "Chọn từ đúng: „___ Kühlschrank findest du besser?“",
        "options": ["Welchen", "Welcher", "Welches", "Welche"],
        "correct_answer": "Welchen",
        "accepted_answers": ["Welchen"],
        "explanation": "der Kühlschrank (m) là tân ngữ Akkusativ của finden → Welchen.",
        "translation": "Bạn thấy chiếc tủ lạnh nào tốt hơn?"
    },
    {
        "type": "trac_nghiem",
        "question": "Chọn từ đúng: „___ Kühlschrank ist günstiger?“",
        "options": ["Welcher", "Welchen", "Welches", "Welche"],
        "correct_answer": "Welcher",
        "accepted_answers": ["Welcher"],
        "explanation": "der Kühlschrank làm chủ ngữ Nominativ của ist → Welcher.",
        "translation": "Chiếc tủ lạnh nào rẻ hơn?"
    },
    {
        "type": "dien_khuyet",
        "question": "Điền dạng welch-: „___ Mädchen mag er in der Schule?“",
        "sentence": "___ Mädchen mag er in der Schule?",
        "correct_answer": "Welches",
        "accepted_answers": ["Welches", "welches"],
        "explanation": "das Mädchen là giống trung (đuôi -chen) → Welches.",
        "translation": "Anh ấy thích cô gái nào ở trường?"
    },
    {
        "type": "dien_khuyet",
        "question": "Điền dạng dies- đứng độc lập: „Welchen Pullover nimmst du? — Ich nehme ___.“",
        "sentence": "Welchen Pullover nimmst du? — Ich nehme ___.",
        "correct_answer": "diesen",
        "accepted_answers": ["diesen"],
        "explanation": "der Pullover (m) sau nehmen ở Akkusativ → diesen.",
        "translation": "Bạn lấy chiếc áo len nào? — Tôi lấy chiếc này."
    },
    {
        "type": "dich_cau_vd",
        "question": "Dịch sang tiếng Đức: „Ngài muốn thuê căn hộ nào?“",
        "correct_answer": "Welche Wohnung möchten Sie mieten?",
        "accepted_answers": ["Welche Wohnung möchten Sie mieten?", "Welche Wohnung moechten Sie mieten?"],
        "explanation": "die Wohnung (f) Akkusativ → Welche Wohnung möchten Sie mieten?",
        "translation": "Ngài muốn thuê căn hộ nào?"
    },
    # 5 câu Adjektive im Akkusativ
    {
        "type": "trac_nghiem",
        "question": "Chọn cụm đúng: „Ich möchte ___ Kleid kaufen.“ (grün)",
        "options": ["ein grünes", "ein grüne", "einen grünen", "ein grün"],
        "correct_answer": "ein grünes",
        "accepted_answers": ["ein grünes"],
        "explanation": "das Kleid (n) sau ein ở Akkusativ thêm -es → ein grünes Kleid.",
        "translation": "Tôi muốn mua một chiếc đầm màu xanh lá."
    },
    {
        "type": "trac_nghiem",
        "question": "Chọn cụm đúng: „Er hat ___ Hund gekauft.“ (braun)",
        "options": ["einen braunen", "einen braune", "ein braunes", "ein brauner"],
        "correct_answer": "einen braunen",
        "accepted_answers": ["einen braunen"],
        "explanation": "der Hund (m) ở Akkusativ → einen braunen Hund.",
        "translation": "Anh ấy đã mua một con chó màu nâu."
    },
    {
        "type": "dien_khuyet",
        "question": "Chia tính từ blau: „Anna trägt eine ___ Bluse.“",
        "sentence": "Anna trägt eine ___ Bluse.",
        "correct_answer": "blaue",
        "accepted_answers": ["blaue"],
        "explanation": "die Bluse (f) sau eine ở Akkusativ thêm -e → blaue.",
        "translation": "Anna mặc một chiếc áo sơ mi nữ màu xanh dương."
    },
    {
        "type": "dien_tao_cau",
        "question": "Điền 2 từ (ein + alt): `Heute besuche ich [1] [2] Museum.`",
        "display_frame": "Heute besuche ich [1] [2] Museum.",
        "word_bank_hints": ["ein", "altes", "einen", "alten"],
        "correct_answer": "ein / altes",
        "accepted_answers": ["ein / altes", "ein/altes", "ein altes"],
        "explanation": "das Museum (n) ở Akkusativ → ein altes Museum.",
        "translation": "Hôm nay tôi tham quan một viện bảo tàng cổ."
    },
    {
        "type": "trac_nghiem",
        "question": "Chọn từ đúng: „Ich brauche keine ___ Schuhe.“ (neu)",
        "options": ["neuen", "neue", "neues", "neuer"],
        "correct_answer": "neuen",
        "accepted_answers": ["neuen"],
        "explanation": "Số nhiều có mạo từ phủ định keine → tính từ thêm đuôi -en (keine neuen Schuhe).",
        "translation": "Tôi không cần những đôi giày mới."
    }
]

_prev_build_arena_for_b17 = build_arena_questions_for_user


def build_arena_questions_for_user(user_id, count=70):
    questions = _prev_build_arena_for_b17(user_id, count=count)
    allowed_lids = get_user_allowed_lessons(user_id)
    if 31 in allowed_lids:
        ext_items = []
        for raw in B17_ARENA_EXTENSION_20:
            pts = TYPE_POINTS.get(raw["type"], TYPE_POINTS["trac_nghiem"])
            item = dict(raw)
            item["type_label"] = pts["label"]
            item["points_correct"] = pts["correct"]
            item["points_wrong"] = pts["wrong"]
            ext_items.append(item)
        random.shuffle(ext_items)
        questions = (ext_items[:10] + questions)
        random.shuffle(questions)
        return questions[:count]
    return questions
# =============================================================================
# BỔ SUNG ĐẤU TRƯỜNG BÀI 18 (§12 - MODALVERBEN DÜRFEN/MÜSSEN & IMPERATIV)
# (7 dürfen/nicht dürfen · 6 müssen · 7 Imperativ = 20 câu)
# =============================================================================
LESSON_ORDER_MAP[32] = ("A1", 19, "Bài 18: Ôn tập A1 — Modalverben (dürfen, nicht dürfen & müssen) & Imperativ")

B18_ARENA_EXTENSION_20 = [
    # 7 câu dürfen / nicht dürfen
    {
        "type": "trac_nghiem",
        "question": "Chọn dạng đúng: „In der U-Bahn ___ man nicht rauchen.“",
        "options": ["darf", "muss", "dürfen", "darfst"],
        "correct_answer": "darf",
        "accepted_answers": ["darf"],
        "explanation": "Lệnh cấm nơi công cộng dùng nicht dürfen; chủ ngữ man đi với darf.",
        "translation": "Trong tàu điện ngầm người ta không được phép hút thuốc."
    },
    {
        "type": "trac_nghiem",
        "question": "Chọn dạng đúng: „Mama, ___ ich heute Abend ins Kino gehen?“",
        "options": ["darf", "darfst", "muss", "dürfen"],
        "correct_answer": "darf",
        "accepted_answers": ["darf"],
        "explanation": "Câu hỏi xin phép với ngôi ich → darf.",
        "translation": "Mẹ ơi, tối nay con có được phép đi rạp chiếu phim không?"
    },
    {
        "type": "trac_nghiem",
        "question": "Chọn dạng đúng: „Kinder, ___ ihr hier im Garten spielen?“",
        "options": ["dürft", "dürfen", "darf", "müsst"],
        "correct_answer": "dürft",
        "accepted_answers": ["dürft"],
        "explanation": "Ngôi ihr của dürfen chia là dürft.",
        "translation": "Các em ơi, các em có được phép chơi trong vườn ở đây không?"
    },
    {
        "type": "dien_khuyet",
        "question": "Điền dạng đúng của dürfen: „Frau Meier, Sie ___ hier nicht telefonieren.“",
        "sentence": "Frau Meier, Sie ___ hier nicht telefonieren.",
        "correct_answer": "dürfen",
        "accepted_answers": ["dürfen", "duerfen"],
        "explanation": "Ngôi lịch sự Sie của dürfen chia là dürfen.",
        "translation": "Bà Meier, bà không được phép gọi điện ở đây."
    },
    {
        "type": "dien_khuyet",
        "question": "Điền dạng đúng của dürfen: „___ du heute mit deinen Freunden ausgehen?“",
        "sentence": "___ du heute mit deinen Freunden ausgehen?",
        "correct_answer": "Darfst",
        "accepted_answers": ["Darfst", "darfst"],
        "explanation": "Ngôi du của dürfen chia là darfst.",
        "translation": "Hôm nay bạn có được phép đi chơi với bạn bè không?"
    },
    {
        "type": "dich_cau_vd",
        "question": "Dịch sang tiếng Đức: „Ở đây người ta không được phép đỗ xe.“",
        "correct_answer": "Hier darf man nicht parken.",
        "accepted_answers": ["Hier darf man nicht parken.", "Man darf hier nicht parken."],
        "explanation": "Biển báo cấm dùng nicht dürfen → Hier darf man nicht parken.",
        "translation": "Ở đây người ta không được phép đỗ xe."
    },
    {
        "type": "trac_nghiem",
        "question": "Chọn câu đúng với dürfen:",
        "options": [
            "Die Kinder dürfen im Garten spielen.",
            "Die Kinder dürfen spielen im Garten.",
            "Die Kinder im Garten dürfen spielen.",
            "Die Kinder darfen im Garten spielen."
        ],
        "correct_answer": "Die Kinder dürfen im Garten spielen.",
        "accepted_answers": ["Die Kinder dürfen im Garten spielen."],
        "explanation": "Khung câu Modalverb: dürfen ở vị trí 2, nguyên mẫu spielen ở cuối câu.",
        "translation": "Bọn trẻ được phép chơi trong vườn."
    },
    # 6 câu müssen / nicht müssen
    {
        "type": "trac_nghiem",
        "question": "Chọn dạng đúng: „Ich bin krank. Ich ___ Medikamente einnehmen.“",
        "options": ["muss", "musst", "darf", "müssen"],
        "correct_answer": "muss",
        "accepted_answers": ["muss"],
        "explanation": "Bị ốm bắt buộc uống thuốc; ngôi ich của müssen là muss.",
        "translation": "Tôi bị ốm. Tôi phải uống thuốc."
    },
    {
        "type": "trac_nghiem",
        "question": "Chọn dạng đúng: „Der Kühlschrank ist leer. Wir ___ heute einkaufen.“",
        "options": ["müssen", "dürfen", "musst", "muss"],
        "correct_answer": "müssen",
        "accepted_answers": ["müssen"],
        "explanation": "Ngôi wir của müssen là müssen.",
        "translation": "Tủ lạnh trống rỗng rồi. Hôm nay chúng ta phải đi mua sắm."
    },
    {
        "type": "dien_khuyet",
        "question": "Điền dạng đúng của müssen: „___ du heute Hausaufgaben machen?“",
        "sentence": "___ du heute Hausaufgaben machen?",
        "correct_answer": "Musst",
        "accepted_answers": ["Musst", "musst"],
        "explanation": "Ngôi du của müssen chia là musst.",
        "translation": "Hôm nay bạn có phải làm bài tập về nhà không?"
    },
    {
        "type": "dien_khuyet",
        "question": "Điền dạng đúng của müssen: „Ihr ___ morgen früh aufstehen.“",
        "sentence": "Ihr ___ morgen früh aufstehen.",
        "correct_answer": "müsst",
        "accepted_answers": ["müsst", "muesst"],
        "explanation": "Ngôi ihr của müssen giữ Umlaut ü → müsst.",
        "translation": "Ngày mai các bạn phải dậy sớm."
    },
    {
        "type": "trac_nghiem",
        "question": "Câu „Am Sonntag muss ich nicht arbeiten.“ có nghĩa là gì?",
        "options": [
            "Chủ nhật tôi không cần phải làm việc.",
            "Chủ nhật tôi bị cấm làm việc.",
            "Chủ nhật tôi phải làm việc.",
            "Chủ nhật tôi được phép nghỉ học."
        ],
        "correct_answer": "Chủ nhật tôi không cần phải làm việc.",
        "accepted_answers": ["Chủ nhật tôi không cần phải làm việc."],
        "explanation": "nicht müssen mang nghĩa không cần phải (không bắt buộc), khác hẳn nicht dürfen (cấm).",
        "translation": "Chủ nhật tôi không cần phải làm việc."
    },
    {
        "type": "dien_tao_cau",
        "question": "Điền 2 từ (müssen + einnehmen): `Ich bin krank und [1] Medikamente [2].`",
        "display_frame": "Ich bin krank und [1] Medikamente [2].",
        "word_bank_hints": ["muss", "einnehmen", "nehme", "ein"],
        "correct_answer": "muss / einnehmen",
        "accepted_answers": ["muss / einnehmen", "muss/einnehmen", "muss einnehmen"],
        "explanation": "Ngôi ich → muss; động từ tách đi với Modalverb viết liền nguyên mẫu cuối câu → einnehmen.",
        "translation": "Tôi bị ốm và phải uống thuốc."
    },
    # 7 câu Imperativ (du / ihr / Sie)
    {
        "type": "trac_nghiem",
        "question": "Chọn Imperativ đúng (ngôi du, geben): „___ mir bitte die Butter!“",
        "options": ["Gib", "Geb", "Gebe", "Gibst"],
        "correct_answer": "Gib",
        "accepted_answers": ["Gib"],
        "explanation": "geben đổi nguyên âm e → i ở ngôi du, bỏ -st → Gib.",
        "translation": "Làm ơn đưa cho tôi bơ với!"
    },
    {
        "type": "trac_nghiem",
        "question": "Chọn Imperativ đúng (ngôi du, fahren): „___ bitte langsam!“",
        "options": ["Fahr", "Fähr", "Fährst", "Fahrt"],
        "correct_answer": "Fahr",
        "accepted_answers": ["Fahr"],
        "explanation": "Imperativ ngôi du bỏ Umlaut ä → Fahr.",
        "translation": "Làm ơn lái xe chậm thôi nhé!"
    },
    {
        "type": "trac_nghiem",
        "question": "Chọn Imperativ đúng (ngôi ihr, nehmen): „___ die U-Bahn Linie drei!“",
        "options": ["Nehmt", "Nimmt", "Nimm", "Nehmen"],
        "correct_answer": "Nehmt",
        "accepted_answers": ["Nehmt"],
        "explanation": "Imperativ ngôi ihr lấy dạng chia ihr nehmt bỏ ihr → Nehmt.",
        "translation": "Các bạn hãy đi tàu điện ngầm tuyến số 3!"
    },
    {
        "type": "dien_khuyet",
        "question": "Điền Imperativ ngôi du của warten: „___ bitte fünf Minuten auf mich!“",
        "sentence": "___ bitte fünf Minuten auf mich!",
        "correct_answer": "Warte",
        "accepted_answers": ["Warte", "warte"],
        "explanation": "Gốc wart- tận cùng bằng -t nên thêm -e ở Imperativ ngôi du → Warte.",
        "translation": "Làm ơn đợi mình năm phút nhé!"
    },
    {
        "type": "dien_khuyet",
        "question": "Điền Imperativ ngôi du của sein: „___ bitte pünktlich!“",
        "sentence": "___ bitte pünktlich!",
        "correct_answer": "Sei",
        "accepted_answers": ["Sei", "sei"],
        "explanation": "Ngoại lệ của sein ở Imperativ ngôi du là Sei.",
        "translation": "Làm ơn hãy đúng giờ nhé!"
    },
    {
        "type": "dien_tao_cau",
        "question": "Điền 2 từ (Imperativ ngôi Sie của aussteigen): `[1] Sie am Hauptbahnhof [2]!`",
        "display_frame": "[1] Sie am Hauptbahnhof [2]!",
        "word_bank_hints": ["Steigen", "aus", "Aussteigen", "ein"],
        "correct_answer": "Steigen / aus",
        "accepted_answers": ["Steigen / aus", "Steigen/aus", "Steigen aus"],
        "explanation": "Imperativ ngôi Sie của động từ tách aussteigen: Steigen Sie ... aus!",
        "translation": "Ngài hãy xuống ở nhà ga trung tâm!"
    },
    {
        "type": "dich_cau_vd",
        "question": "Dịch sang tiếng Đức (ngôi ihr): „Các em hãy rửa tay đi!“",
        "correct_answer": "Wascht euch die Hände!",
        "accepted_answers": ["Wascht euch die Hände!", "Wascht euch die Haende!"],
        "explanation": "Imperativ ngôi ihr của waschen (không Umlaut) → Wascht euch die Hände!",
        "translation": "Các em hãy rửa tay đi!"
    }
]

_prev_build_arena_for_b18 = build_arena_questions_for_user


def build_arena_questions_for_user(user_id, count=70):
    questions = _prev_build_arena_for_b18(user_id, count=count)
    allowed_lids = get_user_allowed_lessons(user_id)
    if 32 in allowed_lids:
        ext_items = []
        for raw in B18_ARENA_EXTENSION_20:
            pts = TYPE_POINTS.get(raw["type"], TYPE_POINTS["trac_nghiem"])
            item = dict(raw)
            item["type_label"] = pts["label"]
            item["points_correct"] = pts["correct"]
            item["points_wrong"] = pts["wrong"]
            ext_items.append(item)
        random.shuffle(ext_items)
        questions = (ext_items[:10] + questions)
        random.shuffle(questions)
        return questions[:count]
    return questions
