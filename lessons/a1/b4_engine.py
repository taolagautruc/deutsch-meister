# -*- coding: utf-8 -*-
"""
Single Source of Truth & Infinite Random Engine (E1–E3) cho Bài 4 (A1):
"Menschen und Häuser" — Nhà ở & Nội thất (Möbel) · Cách 1 (Nominativ) vs. Cách 4 (Akkusativ)
· Mạo từ sở hữu (9 ngôi) · 9 cặp tính từ đối lập.

Tuân thủ tuyệt đối Phần 3 của đặc tả kỹ thuật Bài 4 (125 câu · 16 dạng).
"""
from __future__ import annotations

import random
import re

# =============================================================================
# 3.2. DỮ LIỆU NGUỒN CHUẨN BÀI 4 (SINGLE SOURCE OF TRUTH)
# =============================================================================

# Tuple: (Maskulinum_Nom, Femininum_Nom, Neutrum_Nom, Plural_Nom)
POSSESSIV_NOM: dict[str, tuple[str, str, str, str]] = {
    "ich": ("mein", "meine", "mein", "meine"),
    "du":  ("dein", "deine", "dein", "deine"),
    "er":  ("sein", "seine", "sein", "seine"),
    "sie": ("ihr",  "ihre",  "ihr",  "ihre"),
    "wir": ("unser", "unsere", "unser", "unsere"),
    "ihr": ("euer", "eure",  "euer", "eure"),
    "Sie": ("Ihr",  "Ihre",  "Ihr",  "Ihre"),
}

POSSESSIV_AKK_MASK: dict[str, str] = {
    "ich": "meinen",
    "du":  "deinen",
    "er":  "seinen",
    "sie": "ihren",
    "wir": "unseren",
    "ihr": "euren",
    "Sie": "Ihren",
}

# Mở rộng đầy đủ 9 ngôi (thêm es và sie_pl) nhưng vẫn giữ nguyên bảng chuẩn POSSESSIV_NOM / POSSESSIV_AKK_MASK
POSSESSIV_9_PERSONS: dict[str, dict[str, str]] = {
    "ich":    {"base": "mein-",  "m_nom": "mein",  "f": "meine",  "n": "mein",  "pl": "meine",  "m_akk": "meinen",  "vi": "của tôi"},
    "du":     {"base": "dein-",  "m_nom": "dein",  "f": "deine",  "n": "dein",  "pl": "deine",  "m_akk": "deinen",  "vi": "của bạn"},
    "er":     {"base": "sein-",  "m_nom": "sein",  "f": "seine",  "n": "sein",  "pl": "seine",  "m_akk": "seinen",  "vi": "của anh ấy"},
    "es":     {"base": "sein-",  "m_nom": "sein",  "f": "seine",  "n": "sein",  "pl": "seine",  "m_akk": "seinen",  "vi": "của nó"},
    "sie":    {"base": "ihr-",   "m_nom": "ihr",   "f": "ihre",   "n": "ihr",   "pl": "ihre",   "m_akk": "ihren",   "vi": "của cô ấy"},
    "wir":    {"base": "unser-", "m_nom": "unser", "f": "unsere", "n": "unser", "pl": "unsere", "m_akk": "unseren", "vi": "của chúng tôi"},
    "ihr":    {"base": "euer-",  "m_nom": "euer",  "f": "eure",   "n": "euer",  "pl": "eure",   "m_akk": "euren",   "vi": "của các bạn"},
    "sie_pl": {"base": "ihr-",   "m_nom": "ihr",   "f": "ihre",   "n": "ihr",   "pl": "ihre",   "m_akk": "ihren",   "vi": "của họ"},
    "Sie":    {"base": "Ihr-",   "m_nom": "Ihr",   "f": "Ihre",   "n": "Ihr",   "pl": "Ihre",   "m_akk": "Ihren",   "vi": "của Ngài"},
}

B4_NOUNS: dict[str, tuple[str, str, str, str]] = {
    # noun: (art, plural, vi_meaning, category)
    "Garten":       ("der", "Gärten",       "khu vườn",      "house"),
    "Balkon":       ("der", "Balkone",      "ban công",      "house"),
    "Flur":         ("der", "Flure",        "hành lang",     "house"),
    "Keller":       ("der", "Keller",       "tầng hầm",      "house"),
    "Wohnung":      ("die", "Wohnungen",    "căn hộ",        "house"),
    "Küche":        ("die", "Küchen",       "phòng bếp",     "house"),
    "Garage":       ("die", "Garagen",      "ga-ra",         "house"),
    "Terrasse":     ("die", "Terrassen",    "sân hiên",      "house"),
    "Toilette":     ("die", "Toiletten",    "nhà vệ sinh",   "house"),
    "Haus":         ("das", "Häuser",       "ngôi nhà",      "house"),
    "Zimmer":       ("das", "Zimmer",       "căn phòng",     "house"),
    "Fenster":      ("das", "Fenster",      "cửa sổ",        "house"),
    "Bad":          ("das", "Bäder",        "phòng tắm",     "house"),
    "Schrank":      ("der", "Schränke",     "chiếc tủ",      "moebel"),
    "Kühlschrank":  ("der", "Kühlschränke", "tủ lạnh",       "moebel"),
    "Tisch":        ("der", "Tische",       "cái bàn",       "moebel"),
    "Stuhl":        ("der", "Stühle",       "cái ghế",       "moebel"),
    "Fernseher":    ("der", "Fernseher",    "chiếc tivi",    "moebel"),
    "Teppich":      ("der", "Teppiche",     "tấm thảm",      "moebel"),
    "Spiegel":      ("der", "Spiegel",      "chiếc gương",   "moebel"),
    "Lampe":        ("die", "Lampen",       "cây đèn",       "moebel"),
    "Spüle":        ("die", "Spülen",       "bồn rửa bát",   "moebel"),
    "Bett":         ("das", "Betten",       "chiếc giường",  "moebel"),
    "Regal":        ("das", "Regale",       "cái kệ",        "moebel"),
    "Bücherregal":  ("das", "Bücherregale", "kệ sách",       "moebel"),
    "Sofa":         ("das", "Sofas",        "ghế sofa",      "moebel"),
}

# Các danh từ không gian sống thuộc Lý thuyết Bài 4 bổ sung cho kho từ vựng & phân loại giống
B4_EXTRA_NOUNS: dict[str, tuple[str, str, str, str]] = {
    "Stock":         ("der", "Stockwerke",    "tầng lầu",       "house"),
    "Wohnheim":      ("das", "Wohnheime",     "ký túc xá",      "house"),
    "Wohnzimmer":    ("das", "Wohnzimmer",    "phòng khách",    "house"),
    "Schlafzimmer":  ("das", "Schlafzimmer",  "phòng ngủ",      "house"),
    "Badezimmer":    ("das", "Badezimmer",    "phòng tắm",      "house"),
    "Arbeitszimmer": ("das", "Arbeitszimmer", "phòng làm việc", "house"),
    "Esszimmer":     ("das", "Esszimmer",     "phòng ăn",       "house"),
    "Kinderzimmer":  ("das", "Kinderzimmer",  "phòng trẻ em",   "house"),
}

ALL_B4_SINGULAR_NOUNS: dict[str, tuple[str, str, str, str]] = {
    **B4_NOUNS,
    **B4_EXTRA_NOUNS,
}

B4_ADJ_PAIRS: list[tuple[str, str]] = [
    ("hell", "dunkel"),
    ("groß", "klein"),
    ("ruhig", "laut"),
    ("leise", "laut"),
    ("lang", "kurz"),
    ("neu", "alt"),
    ("billig", "teuer"),
    ("günstig", "teuer"),
    ("schön", "hässlich"),
    ("modern", "altmodisch"),
    ("gemütlich", "ungemütlich"),
]

B4_ADJ_VI: dict[str, str] = {
    "hell": "sáng sủa",
    "dunkel": "tối tăm",
    "groß": "rộng lớn",
    "klein": "nhỏ",
    "ruhig": "yên tĩnh",
    "leise": "nhỏ tiếng",
    "laut": "ồn ào",
    "lang": "dài",
    "kurz": "ngắn",
    "neu": "mới",
    "alt": "cũ",
    "billig": "rẻ",
    "günstig": "giá phải chăng",
    "teuer": "đắt đỏ",
    "schön": "đẹp",
    "hässlich": "xấu xí",
    "modern": "hiện đại",
    "altmodisch": "lỗi thời",
    "gemütlich": "ấm cúng",
    "ungemütlich": "không ấm cúng",
}

EXPECTED_DIST_B4: list[tuple[str, int]] = [
    ("trac_nghiem", 14),
    ("dien_khuyet", 14),
    ("dich_nghia_vd", 6),
    ("dich_nghia_dv", 6),
    ("noi_o", 6),
    ("dien_tao_cau", 10),
    ("nghe_dien", 10),
    ("dich_cau_vd", 8),
    ("dich_cau_dv", 8),
    ("sap_xep_cau", 8),
    ("phan_loai_giong", 5),
    ("tim_loi_sai", 8),
    ("dung_sai", 6),
    ("hoi_thoai_sap_xep", 4),
    ("phan_loai_cach", 6),
    ("viet_lai_cau", 6),
]


# =============================================================================
# CÁC HÀM NGỮ PHÁP LÕI (DÙNG CHUNG CHO CẢ ENGINE VÀ QA VERIFIER)
# =============================================================================

def indef_art(art: str, case: str) -> str:
    if art == "der":
        return "ein" if case == "Nom" else "einen"
    if art == "die":
        return "eine"
    return "ein"


def def_art(art: str, case: str) -> str:
    if art == "der":
        return "der" if case == "Nom" else "den"
    return art


def kein_art(art: str, case: str, is_plural: bool = False) -> str:
    if is_plural or art == "die":
        return "keine"
    if art == "der":
        return "kein" if case == "Nom" else "keinen"
    return "kein"


def possessiv_form(person: str, art: str, case: str, is_plural: bool = False) -> str:
    p = POSSESSIV_9_PERSONS[person]
    if is_plural:
        return p["pl"]
    if art == "die":
        return p["f"]
    if art == "das":
        return p["n"]
    return p["m_nom"] if case == "Nom" else p["m_akk"]


def pronoun_for_art(art: str, capitalize: bool = True) -> str:
    mapping = {"der": "er", "die": "sie", "das": "es"}
    val = mapping[art]
    return val.capitalize() if capitalize else val


def norm_key(s: str) -> str:
    s = str(s or "").lower().strip()
    s = re.sub(r"^câu\s+\d+\s*:\s*", "", s)
    s = s.replace("ä", "ae").replace("ö", "oe").replace("ü", "ue").replace("ß", "ss")
    s = re.sub(r"[„“\"'‚‘*`.,!?;:\[\]\-\s]+", " ", s).strip()
    return s


# =============================================================================
# KHO ĐỌC HIỂU & HỘI THOẠI PHỤC VỤ ENGINE SINH NGẪU NHIÊN (E3)
# =============================================================================

RANDOM_PASSAGES_B4 = [
    {
        "title": "Haus in Hamburg",
        "de": (
            "Hallo Markus, wir wohnen jetzt in Hamburg. Unser Haus ist neu und modern. "
            "Es hat vier Zimmer, eine Küche und ein Bad. Unten gibt es eine Terrasse und einen Garten, "
            "aber leider keinen Keller. Mein Arbeitszimmer ist sehr ruhig und hell. Viele Grüße, Thomas"
        ),
        "vi": (
            "Chào Markus, bây giờ chúng mình sống ở Hamburg. Ngôi nhà của chúng mình mới và hiện đại. "
            "Nó có bốn phòng, một phòng bếp và một phòng tắm. Ở phía dưới có một sân hiên và một khu vườn, "
            "nhưng tiếc là không có tầng hầm. Phòng làm việc của mình rất yên tĩnh và sáng sủa. Thân ái, Thomas"
        ),
        "statements": [
            ("Das Haus von Thomas in Hamburg ist neu und modern.", "Richtig", "Ngôi nhà của Thomas ở Hamburg mới và hiện đại.", "`Richtig` — đoạn văn ghi `Unser Haus ist neu und modern`."),
            ("Unten hat das Haus einen großen Keller.", "Falsch", "Ở phía dưới ngôi nhà có một tầng hầm rộng.", "`Falsch` — đoạn văn ghi rõ `leider keinen Keller`."),
            ("Sein Arbeitszimmer ist ruhig und hell.", "Richtig", "Phòng làm việc của anh ấy yên tĩnh và sáng sủa.", "`Richtig` — trùng khớp với `Mein Arbeitszimmer ist sehr ruhig und hell`."),
            ("Das Haus hat keinen Garten.", "Falsch", "Ngôi nhà không có khu vườn nào.", "`Falsch` — đoạn văn viết `Unten gibt es eine Terrasse und einen Garten`."),
        ],
    },
    {
        "title": "Wohnung in Köln",
        "de": (
            "Sabine und Max mieten eine Wohnung in Köln. Ihre Wohnung hat ein Wohnzimmer, ein Schlafzimmer "
            "und ein Kinderzimmer. Im Wohnzimmer gibt es ein Sofa, einen Teppich und einen Fernseher. "
            "Die Straße draußen ist ein bisschen laut, aber die Wohnung ist sehr günstig."
        ),
        "vi": (
            "Sabine và Max thuê một căn hộ ở Köln. Căn hộ của họ có một phòng khách, một phòng ngủ "
            "và một phòng trẻ em. Trong phòng khách có một ghế sofa, một tấm thảm và một chiếc tivi. "
            "Con đường bên ngoài hơi ồn một chút, nhưng căn hộ có giá rất phải chăng."
        ),
        "statements": [
            ("Sabine und Max haben eine Wohnung mit Kinderzimmer.", "Richtig", "Sabine và Max có một căn hộ kèm phòng trẻ em.", "`Richtig` — đoạn văn nêu `ein Wohnzimmer, ein Schlafzimmer und ein Kinderzimmer`."),
            ("Im Wohnzimmer gibt es keinen Fernseher.", "Falsch", "Trong phòng khách không có tivi.", "`Falsch` — đoạn văn viết `ein Sofa, einen Teppich und einen Fernseher`."),
            ("Die Wohnung in Köln ist zu teuer.", "Falsch", "Căn hộ ở Köln quá đắt.", "`Falsch` — đoạn văn viết `die Wohnung ist sehr günstig`."),
            ("Die Straße vor der Wohnung ist ein bisschen laut.", "Richtig", "Con đường trước căn hộ hơi ồn một chút.", "`Richtig` — khớp với `Die Straße draußen ist ein bisschen laut`."),
        ],
    },
    {
        "title": "Studentenwohnheim in Wien",
        "de": (
            "Lukas studiert in Wien und wohnt im Wohnheim. Sein Zimmer ist klein, aber gemütlich und billig. "
            "Das Zimmer hat ein Bett, einen Tisch, einen Stuhl und ein Bücherregal. "
            "Einen Balkon hat sein Zimmer leider nicht, aber das Fenster ist groß und hell."
        ),
        "vi": (
            "Lukas học đại học ở Viên và sống trong ký túc xá. Phòng của cậu ấy nhỏ, nhưng ấm cúng và rẻ. "
            "Căn phòng có một chiếc giường, một cái bàn, một cái ghế và một kệ sách. "
            "Tiếc là phòng cậu ấy không có ban công, nhưng cửa sổ thì rộng và sáng."
        ),
        "statements": [
            ("Lukas wohnt in einem großen Haus in Wien.", "Falsch", "Lukas sống trong một ngôi nhà lớn ở Viên.", "`Falsch` — đoạn văn viết `wohnt im Wohnheim` và `Sein Zimmer ist klein`."),
            ("Sein Zimmer hat ein Bett und ein Bücherregal.", "Richtig", "Phòng của cậu ấy có một chiếc giường và một kệ sách.", "`Richtig` — khớp với `ein Bett, einen Tisch, einen Stuhl und ein Bücherregal`."),
            ("Das Zimmer von Lukas hat einen Balkon.", "Falsch", "Phòng của Lukas có một ban công.", "`Falsch` — đoạn văn ghi `Einen Balkon hat sein Zimmer leider nicht`."),
            ("Das Fenster im Zimmer ist groß und hell.", "Richtig", "Cửa sổ trong phòng rộng và sáng.", "`Richtig` — khớp với `das Fenster ist groß und hell`."),
        ],
    },
    {
        "title": "Möbelkauf in Frankfurt",
        "de": (
            "Frau Weber kauft neue Möbel für ihre Wohnung in Frankfurt. Für das Esszimmer kauft sie einen Tisch "
            "und vier Stühle. Sie findet das Sofa im Geschäft zu altmodisch, deshalb kauft sie kein Sofa. "
            "Für das Bad kauft sie noch einen Spiegel und eine Lampe."
        ),
        "vi": (
            "Bà Weber mua đồ nội thất mới cho căn hộ của bà ở Frankfurt. Cho phòng ăn, bà mua một cái bàn "
            "và bốn cái ghế. Bà thấy chiếc ghế sofa ở cửa hàng quá lỗi thời, vì vậy bà không mua ghế sofa. "
            "Cho phòng tắm, bà mua thêm một chiếc gương và một cây đèn."
        ),
        "statements": [
            ("Frau Weber kauft einen Tisch und vier Stühle für das Esszimmer.", "Richtig", "Bà Weber mua một cái bàn và bốn cái ghế cho phòng ăn.", "`Richtig` — khớp với câu `Für das Esszimmer kauft sie einen Tisch und vier Stühle`."),
            ("Sie findet das Sofa modern und kauft es sofort.", "Falsch", "Bà thấy chiếc ghế sofa hiện đại và mua ngay.", "`Falsch` — bà thấy nó `zu altmodisch` và `kauft sie kein Sofa`."),
            ("Für das Bad kauft Frau Weber einen Spiegel und eine Lampe.", "Richtig", "Cho phòng tắm, bà Weber mua một chiếc gương và một cây đèn.", "`Richtig` — khớp hoàn toàn với câu cuối đoạn văn."),
        ],
    },
    {
        "title": "Wohnung in Leipzig",
        "de": (
            "Familie Bauer hat eine Wohnung in Leipzig. Die Wohnung hat einen Flur, und er ist kurz und hell. "
            "In der Küche gibt es schon einen Kühlschrank und eine Spüle. "
            "Unten hat das Haus auch eine Garage für ihr Auto. Alle Zimmer sind sehr ruhig."
        ),
        "vi": (
            "Gia đình Bauer có một căn hộ ở Leipzig. Căn hộ có một hành lang, và nó ngắn và sáng. "
            "Trong phòng bếp đã có sẵn một tủ lạnh và một bồn rửa bát. "
            "Ở phía dưới tòa nhà cũng có một ga-ra cho xe của họ. Tất cả các phòng đều rất yên tĩnh."
        ),
        "statements": [
            ("Der Flur in der Wohnung ist lang und dunkel.", "Falsch", "Hành lang trong căn hộ dài và tối.", "`Falsch` — đoạn văn ghi `er ist kurz und hell`."),
            ("In der Küche gibt es einen Kühlschrank und eine Spüle.", "Richtig", "Trong bếp có một tủ lạnh và một bồn rửa bát.", "`Richtig` — khớp với `einen Kühlschrank und eine Spüle`."),
            ("Unten gibt es eine Garage.", "Richtig", "Ở phía dưới có một ga-ra.", "`Richtig` — khớp với `Unten hat das Haus auch eine Garage`."),
        ],
    },
    {
        "title": "Ferienhaus am See",
        "de": (
            "Paul und Clara besuchen ihre Freunde in Dresden. Ihr Haus hat eine große Terrasse und zwei Bäder. "
            "Im Schlafzimmer stehen zwei Betten und ein Schrank. Der Schrank ist alt, aber sehr schön. "
            "Leider gibt es im Schlafzimmer keinen Fernseher."
        ),
        "vi": (
            "Paul và Clara đến thăm bạn của họ ở Dresden. Ngôi nhà của họ có một sân hiên rộng và hai phòng tắm. "
            "Trong phòng ngủ có hai chiếc giường và một chiếc tủ. Chiếc tủ tuy cũ nhưng rất đẹp. "
            "Tiếc là trong phòng ngủ không có chiếc tivi nào."
        ),
        "statements": [
            ("Das Haus in Dresden hat eine große Terrasse.", "Richtig", "Ngôi nhà ở Dresden có một sân hiên rộng.", "`Richtig` — khớp với `Ihr Haus hat eine große Terrasse`."),
            ("Der Schrank im Schlafzimmer ist neu und hässlich.", "Falsch", "Chiếc tủ trong phòng ngủ mới và xấu.", "`Falsch` — đoạn văn viết `Der Schrank ist alt, aber sehr schön`."),
            ("Im Schlafzimmer gibt es einen Fernseher.", "Falsch", "Trong phòng ngủ có một chiếc tivi.", "`Falsch` — câu cuối ghi `keinen Fernseher`."),
        ],
    },
]

RANDOM_DIALOGUES_B4 = [
    {
        "situation": "hỏi thăm phòng ký túc xá mới của David",
        "lines": [
            ("A", "Hallo David! Wohnst du jetzt im Wohnheim?", "Chào David! Bây giờ bạn sống ở ký túc xá à?"),
            ("B", "Ja, mein Zimmer liegt oben. Es ist klein, aber sehr ruhig.", "Ừ, phòng mình nằm ở tầng trên. Nó nhỏ nhưng rất yên tĩnh."),
            ("A", "Hat dein Zimmer schon Möbel?", "Phòng của bạn đã có đồ nội thất chưa?"),
            ("B", "Ja, es gibt ein Bett, einen Schrank und einen Tisch.", "Có rồi, có một chiếc giường, một chiếc tủ và một cái bàn."),
        ],
        "explanation": "Hỏi nơi ở ký túc xá → mô tả phòng nhỏ nhưng yên tĩnh → hỏi đồ nội thất → liệt kê giường, tủ, bàn. (Thứ tự đúng: **1 → 2 → 3 → 4**.)",
    },
    {
        "situation": "chọn mua ghế sofa và tấm thảm ở cửa hàng nội thất",
        "lines": [
            ("A", "Schau mal, Lisa! Wie findest du das Sofa dort?", "Nhìn kìa Lisa! Bạn thấy chiếc ghế sofa đằng kia thế nào?"),
            ("B", "Ich finde das Sofa zu teuer und ein bisschen altmodisch.", "Mình thấy chiếc sofa đó quá đắt và hơi lỗi thời."),
            ("A", "Stimmt. Und wie findest du den Teppich hier?", "Đúng vậy. Thế bạn thấy tấm thảm ở đây thế nào?"),
            ("B", "Der Teppich ist modern und günstig. Wir kaufen den Teppich!", "Tấm thảm này hiện đại và giá phải chăng. Chúng mình mua tấm thảm này đi!"),
        ],
        "explanation": "Hỏi nhận xét ghế sofa → chê đắt và lỗi thời → hỏi sang tấm thảm → khen hiện đại, phải chăng và chốt mua. (Thứ tự đúng: **1 → 2 → 3 → 4**.)",
    },
    {
        "situation": "khách hỏi thuê căn hộ có ga-ra và phòng tắm sáng sủa",
        "lines": [
            ("A", "Guten Tag, Herr Klein! Hat Ihre Wohnung hier eine Garage?", "Xin chào ông Klein! Căn hộ của ông ở đây có ga-ra không?"),
            ("B", "Nein, sie hat leider keine Garage, aber unten gibt es einen Keller.", "Không, tiếc là không có ga-ra, nhưng phía dưới có một tầng hầm."),
            ("A", "Und wie ist das Badezimmer? Hat es ein Fenster?", "Thế còn phòng tắm thì sao? Nó có cửa sổ không?"),
            ("B", "Ja, das Badezimmer hat ein Fenster und einen Spiegel. Es ist sehr hell!", "Có, phòng tắm có một cửa sổ và một chiếc gương. Nó rất sáng sủa!"),
        ],
        "explanation": "Hỏi ga-ra → báo không có ga-ra nhưng có tầng hầm → hỏi cửa sổ phòng tắm → xác nhận có cửa sổ và gương rất sáng. (Thứ tự đúng: **1 → 2 → 3 → 4**.)",
    },
    {
        "situation": "hai vợ chồng bàn mua tủ lạnh và đèn cho bếp mới",
        "lines": [
            ("A", "Unsere Küche ist fertig, aber wir brauchen noch einen Kühlschrank.", "Phòng bếp của chúng mình xong rồi, nhưng chúng mình vẫn cần một chiếc tủ lạnh."),
            ("B", "Ja, und die Küche ist abends zu dunkel. Wir brauchen auch eine Lampe.", "Ừ, và buổi tối bếp tối quá. Chúng mình cũng cần một cây đèn nữa."),
            ("A", "Wie findest du den Kühlschrank hier? Er ist groß und modern.", "Em thấy chiếc tủ lạnh này thế nào? Nó rộng và hiện đại đấy."),
            ("B", "Super, und er ist nicht teuer! Wir nehmen den Kühlschrank und die Lampe.", "Tuyệt quá, mà nó lại không đắt! Chúng mình lấy chiếc tủ lạnh và cây đèn này nhé."),
        ],
        "explanation": "Nêu thiếu tủ lạnh → bổ sung thiếu đèn vì bếp tối → giới thiệu mẫu tủ lạnh → khen giá tốt và chốt lấy cả hai. (Thứ tự đúng: **1 → 2 → 3 → 4**.)",
    },
    {
        "situation": "hỏi mượn ghế và nhận diện đồ đạc của hàng xóm",
        "lines": [
            ("A", "Hallo Maria, hallo Lukas! Ist das euer Garten?", "Chào Maria, chào Lukas! Đó là khu vườn của hai bạn à?"),
            ("B", "Ja, das ist unser Garten, und dort oben ist unser Balkon.", "Đúng rồi, đó là vườn của tụi mình, còn phía trên kia là ban công của tụi mình."),
            ("A", "Eure Terrasse ist auch toll! Sind die Stühle dort neu?", "Sân hiên của hai bạn cũng tuyệt thật! Mấy chiếc ghế đằng kia là mới à?"),
            ("B", "Ja, die Möbel sind ganz neu und sehr gemütlich!", "Ừ, đồ nội thất hoàn toàn mới và rất thoải mái!"),
        ],
        "explanation": "Hỏi khu vườn của hai bạn → xác nhận vườn và ban công → khen sân hiên và hỏi ghế → xác nhận nội thất mới. (Thứ tự đúng: **1 → 2 → 3 → 4**.)",
    },
    {
        "situation": "tìm phòng cho con và kiểm tra kệ sách",
        "lines": [
            ("A", "Wo ist denn das Kinderzimmer in eurer Wohnung?", "Phòng trẻ em trong căn hộ của các bạn nằm ở đâu vậy?"),
            ("B", "Hier links! Der Flur ist kurz, und das Kinderzimmer ist sehr hell.", "Ở bên trái này! Hành lang ngắn, và phòng trẻ em rất sáng sủa."),
            ("A", "Oh, habt ihr schon ein Bücherregal für eure Kinder?", "Ồ, các bạn đã có kệ sách cho các con của các bạn chưa?"),
            ("B", "Noch nicht. Morgen kaufen wir ein Bücherregal und einen Teppich.", "Vẫn chưa. Ngày mai chúng mình sẽ mua một kệ sách và một tấm thảm."),
        ],
        "explanation": "Hỏi vị trí phòng trẻ em → chỉ hướng và mô tả sáng sủa → hỏi kệ sách cho con → trả lời mai sẽ mua. (Thứ tự đúng: **1 → 2 → 3 → 4**.)",
    },
    {
        "situation": "nhận xét phòng ăn và sân hiên nhà ông Müller",
        "lines": [
            ("A", "Herr Müller, Ihr Esszimmer ist wirklich groß und hell!", "Ông Müller, phòng ăn của ông thực sự rộng và sáng sủa!"),
            ("B", "Vielen Dank! Wir essen hier jeden Tag. Und hier draußen ist unsere Terrasse.", "Cảm ơn nhiều! Chúng tôi ăn ở đây mỗi ngày. Và ngoài này là sân hiên của chúng tôi."),
            ("A", "Ich finde Ihre Terrasse wunderschön. Ist die Straße hier ruhig?", "Tôi thấy sân hiên của ông đẹp quá. Con đường ở đây có yên tĩnh không?"),
            ("B", "Ja, die Straße ist sehr leise und ruhig.", "Vâng, con đường rất êm ả và yên tĩnh."),
        ],
        "explanation": "Khen phòng ăn của ông Müller → cảm ơn và giới thiệu sân hiên → khen sân hiên và hỏi đường → xác nhận yên tĩnh. (Thứ tự đúng: **1 → 2 → 3 → 4**.)",
    },
    {
        "situation": "sinh viên tìm mua bàn ghế cũ giá rẻ",
        "lines": [
            ("A", "Hallo Paul! Was suchst du hier im Möbelhaus?", "Chào Paul! Bạn đang tìm gì ở cửa hàng nội thất này vậy?"),
            ("B", "Ich suche einen Tisch und einen Stuhl für mein Arbeitszimmer.", "Mình đang tìm một cái bàn và một cái ghế cho phòng làm việc của mình."),
            ("A", "Der Tisch dort kostet viel. Findest du den Tisch nicht zu teuer?", "Cái bàn đằng kia đắt lắm. Bạn không thấy cái bàn đó quá đắt sao?"),
            ("B", "Doch, er ist zu teuer. Ich brauche einen Tisch, aber billig!", "Có chứ, nó đắt quá. Mình cần một cái bàn nhưng phải rẻ!"),
        ],
        "explanation": "Hỏi tìm mua gì → nêu cần bàn ghế cho phòng làm việc → cảnh báo mẫu bàn đắt → đồng ý và nói cần bàn rẻ. (Thứ tự đúng: **1 → 2 → 3 → 4**.)",
    },
]


# =============================================================================
# BỘ SINH ĐỀ NGẪU NHIÊN 125 CÂU (E1 + E2 + E3)
# =============================================================================

def generate_random_125_b4(seed: int = 1, forbidden_pairs: set[tuple[str, str]] | None = None) -> list[dict]:
    rng = random.Random(seed)
    forbidden = set(forbidden_pairs or set())
    used_pairs: set[tuple[str, str]] = set()
    result_by_type: dict[str, list[dict]] = {t: [] for t, _ in EXPECTED_DIST_B4}

    noun_keys = list(B4_NOUNS.keys())
    all_noun_keys = list(ALL_B4_SINGULAR_NOUNS.keys())
    masc_nouns = [n for n in noun_keys if B4_NOUNS[n][0] == "der"]
    fem_nouns = [n for n in noun_keys if B4_NOUNS[n][0] == "die"]
    neut_nouns = [n for n in noun_keys if B4_NOUNS[n][0] == "das"]

    def try_add(ex_type: str, prompt_body: str, options: list[str] | None, ans: str, exp: str, extra: dict, xp: int = 15) -> bool:
        k = (norm_key(prompt_body), norm_key(ans))
        if k in forbidden or k in used_pairs:
            return False
        used_pairs.add(k)
        opts_out = list(options) if options else None
        if opts_out and ex_type != "dung_sai":
            rng.shuffle(opts_out)
        result_by_type[ex_type].append({
            "exercise_type": ex_type,
            "question_body": prompt_body,
            "options": opts_out,
            "correct_answer": ans,
            "explanation": exp,
            "exp_reward": xp,
            "extra_data": extra,
        })
        return True

    # -------------------------------------------------------------------------
    # 1. TRẮC NGHIỆM (14 câu — kết hợp E1 Nom/Akk + E2 Possessiv + Đại từ)
    # -------------------------------------------------------------------------
    mc_candidates: list[tuple[str, list[str], str, str, dict]] = []
    # E1: sein (Nom) vs. es gibt / brauchen / suchen / kaufen / finden (Akk)
    e1_mc_frames = [
        ("Nom", "Hier steht ___ {n}.", "Ở đây có đặt một {vi}.", "Động từ `steht` đi với chủ ngữ Cách 1 (Nominativ)"),
        ("Nom", "Schau mal, ist das ___ {n}?", "Nhìn kìa, đó có phải là một {vi} không?", "Sau `sein` (`ist`) luôn là Cách 1 (Nominativ)"),
        ("Akk", "Unten gibt es ___ {n}.", "Ở phía dưới có một {vi}.", "Cấu trúc `es gibt` luôn đi với Cách 4 (Akkusativ)"),
        ("Akk", "Für die Wohnung brauchen wir ___ {n}.", "Cho căn hộ, chúng tôi cần một {vi}.", "Động từ `brauchen` đòi hỏi tân ngữ Cách 4 (Akkusativ)"),
        ("Akk", "Mein Bruder sucht ___ {n}.", "Anh trai tôi đang tìm một {vi}.", "Động từ `suchen` đòi hỏi tân ngữ Cách 4 (Akkusativ)"),
        ("Akk", "Heute kaufen wir ___ {n}.", "Hôm nay chúng tôi mua một {vi}.", "Động từ `kaufen` đòi hỏi tân ngữ Cách 4 (Akkusativ)"),
    ]
    for n in rng.sample(noun_keys, len(noun_keys)):
        art, _, vi, _ = B4_NOUNS[n]
        frame_case, tpl_de, tpl_vi, rule_vi = rng.choice(e1_mc_frames)
        ans = indef_art(art, frame_case)
        opts = ["ein", "einen", "eine", "den"]
        if ans not in opts:
            opts[3] = ans
        prompt = f"Chọn mạo từ đúng: \"{tpl_de.format(n=n)}\""
        audio = tpl_de.format(n=n).replace("___", ans)
        exp = f"{rule_vi}; `{art} {n}` dùng `{ans}`."
        mc_candidates.append((prompt, opts, ans, exp, {"translation": tpl_vi.format(vi=vi), "audio_text": audio}))

    # E2: Possessiv 9 ngôi trắc nghiệm
    e2_owners = [
        ("ihr", "Kinder, ist das ___ {n}?", "Các con ơi, đó có phải là {vi} của các con không?", "Nom"),
        ("ihr", "Anna und Tom, wir finden ___ {n} super!", "Anna và Tom ơi, chúng mình thấy {vi} của hai bạn tuyệt lắm!", "Akk"),
        ("Sie", "Frau Weber, ich finde ___ {n} sehr schön.", "Bà Weber, tôi thấy {vi} của bà rất đẹp.", "Akk"),
        ("er", "Das ist Markus. Er kauft ___ {n} heute.", "Đây là Markus. Hôm nay anh ấy mua {vi} của mình.", "Akk"),
        ("sie", "Das ist Clara. ___ {n} ist ganz neu.", "Đây là Clara. {vi_cap} của cô ấy hoàn toàn mới.", "Nom"),
        ("wir", "Wir wohnen hier. ___ {n} ist sehr ruhig.", "Chúng tôi sống ở đây. {vi_cap} của chúng tôi rất yên tĩnh.", "Nom"),
    ]
    for person, tpl_de, tpl_vi, c_mode in e2_owners:
        for n in rng.sample(noun_keys, 6):
            art, _, vi, _ = B4_NOUNS[n]
            raw_ans = possessiv_form(person, art, c_mode)
            is_start = tpl_de.startswith("___") or ". ___" in tpl_de
            ans = raw_ans[0].upper() + raw_ans[1:] if (is_start and person != "Sie") else raw_ans
            base_stem = POSSESSIV_9_PERSONS[person]["m_nom"]
            trap_set = {
                raw_ans,
                POSSESSIV_9_PERSONS[person]["m_nom"],
                POSSESSIV_9_PERSONS[person]["f"],
                POSSESSIV_9_PERSONS[person]["m_akk"],
            }
            if person == "ihr":
                trap_set.update(["euere", "eueren"])
            else:
                trap_set.update([POSSESSIV_9_PERSONS["er"]["m_akk"], POSSESSIV_9_PERSONS["sie"]["f"]])
            distractors = [ (d[0].upper() + d[1:] if is_start else d) for d in trap_set if (d[0].upper() + d[1:] if is_start else d) != ans ]
            rng.shuffle(distractors)
            opts = [ans] + distractors[:3]
            while len(opts) < 4:
                cand_fill = "meinen" if not is_start else "Meinen"
                if cand_fill not in opts:
                    opts.append(cand_fill)
                else:
                    opts.append("deine" if not is_start else "Deine")
            prompt = f"Chọn mạo từ sở hữu đúng: \"{tpl_de.format(n=n)}\""
            audio = tpl_de.format(n=n).replace("___", ans)
            vi_cap = vi[0].upper() + vi[1:]
            exp = f"Ngôi `{person}` (`{base_stem}-`) đi với `{art} {n}` ở {c_mode}. → `{ans}`."
            mc_candidates.append((prompt, opts, ans, exp, {"translation": tpl_vi.format(vi=vi, vi_cap=vi_cap), "audio_text": audio}))

    rng.shuffle(mc_candidates)
    for prm, opts, ans, exp, ext in mc_candidates:
        if len(result_by_type["trac_nghiem"]) >= 14:
            break
        try_add("trac_nghiem", prm, opts, ans, exp, ext)

    # -------------------------------------------------------------------------
    # 2. ĐIỀN KHUYẾT (14 câu — bất định, phủ định kein-, phó từ zu, sở hữu)
    # -------------------------------------------------------------------------
    dk_candidates: list[tuple[str, str, str, dict]] = []
    for n in rng.sample(noun_keys, len(noun_keys)):
        art, _, vi, _ = B4_NOUNS[n]
        # Mẫu 1: kein- ở Akkusativ
        k_ans = kein_art(art, "Akk")
        s_de = f"Leider hat unsere Wohnung ___ {n}."
        dk_candidates.append((
            f"Điền mạo từ phủ định (`kein-`): \"{s_de}\"",
            k_ans,
            f"`{art} {n}` đứng sau `hat` (Akkusativ) → phủ định là `{k_ans}`.",
            {"translation": f"Tiếc là căn hộ của chúng tôi không có {vi}.", "audio_text": s_de.replace("___", k_ans), "accepted_answers": [k_ans]},
        ))
        # Mẫu 2: ein/einen/eine ở Akkusativ
        i_ans = indef_art(art, "Akk")
        s_de2 = f"Für das Zimmer kaufen wir ___ {n}."
        dk_candidates.append((
            f"Điền mạo từ bất định: \"{s_de2}\"",
            i_ans,
            f"`{art} {n}` đứng sau `kaufen` (Akkusativ) → `{i_ans}`.",
            {"translation": f"Cho căn phòng, chúng tôi mua một {vi}.", "audio_text": s_de2.replace("___", i_ans), "accepted_answers": [i_ans]},
        ))

    # Mẫu 3: phó từ zu + tính từ phàn nàn
    for n, adj_neg in [("Sofa", "altmodisch"), ("Wohnung", "teuer"), ("Flur", "dunkel"), ("Zimmer", "laut"), ("Tisch", "klein")]:
        art, _, vi, _ = B4_NOUNS[n]
        d_akk = def_art(art, "Akk")
        s_de3 = f"Wir kaufen {d_akk} {n} nicht. Ich finde {d_akk} {n} ___ {adj_neg}."
        dk_candidates.append((
            f"Điền phó từ mang sắc thái phàn nàn (\"quá mức\"): \"{s_de3}\"",
            "zu",
            f"Phó từ `zu` + `{adj_neg}` diễn tả mức độ quá mức mong muốn (`zu {adj_neg}`).",
            {"translation": f"Chúng tôi không mua {vi} đó. Tôi thấy {vi} đó quá {B4_ADJ_VI[adj_neg]}.", "audio_text": s_de3.replace("___", "zu"), "accepted_answers": ["zu"]},
        ))

    # Mẫu 4: sở hữu các ngôi
    poss_dk_specs = [
        ("wir", "Garten", "Akk", "Wir lieben ___ Garten sehr.", "Chúng tôi rất yêu khu vườn của chúng tôi."),
        ("ihr", "Balkon", "Akk", "Freunde, ich finde ___ Balkon toll!", "Các bạn ơi, mình thấy ban công của các bạn tuyệt lắm!"),
        ("du", "Sofa", "Nom", "Tom, ist das ___ Sofa?", "Tom, đó có phải là ghế sofa của bạn không?"),
        ("Sie", "Küche", "Nom", "Herr Braun, ist ___ Küche groß?", "Ông Braun, phòng bếp của ông có rộng không?"),
        ("sie", "Teppich", "Akk", "Julia sucht ___ Teppich.", "Julia đang tìm tấm thảm của cô ấy."),
        ("er", "Kühlschrank", "Akk", "Peter verkauft ___ Kühlschrank.", "Peter bán chiếc tủ lạnh của anh ấy."),
    ]
    for person, n, c_mode, s_de4, tr4 in poss_dk_specs:
        art = B4_NOUNS[n][0]
        p_ans = possessiv_form(person, art, c_mode)
        dk_candidates.append((
            f"Điền mạo từ sở hữu của ngôi `{person}`: \"{s_de4}\"",
            p_ans,
            f"Ngôi `{person}` + `{art} {n}` ({c_mode}.) → `{p_ans}`.",
            {"translation": tr4, "audio_text": s_de4.replace("___", p_ans), "accepted_answers": [p_ans]},
        ))

    rng.shuffle(dk_candidates)
    for prm, ans, exp, ext in dk_candidates:
        if len(result_by_type["dien_khuyet"]) >= 14:
            break
        try_add("dien_khuyet", prm, None, ans, exp, ext)

    # -------------------------------------------------------------------------
    # 3. DỊCH TỪ: VIỆT → ĐỨC (6 câu — tránh 6 từ cố định Câu 29-34)
    # -------------------------------------------------------------------------
    fixed_vd_words = {"Kühlschrank", "Arbeitszimmer", "Spüle", "Keller", "Terrasse", "gemütlich"}
    vd_pool: list[tuple[str, str, str, dict]] = []
    for n, (art, pl, vi, _) in ALL_B4_SINGULAR_NOUNS.items():
        if n in fixed_vd_words:
            continue
        ans = f"{art} {n}"
        vd_pool.append((
            f"Dịch sang tiếng Đức (kèm mạo từ `der / die / das`): \"{vi}\"",
            ans,
            f"Danh từ \"{vi}\" trong tiếng Đức là `{ans}` (số nhiều: `die {pl}`).",
            {"translation": f"{vi} = {ans}", "audio_text": ans, "accepted_answers": [ans]},
        ))
    for adj, vi_adj in B4_ADJ_VI.items():
        if adj in ("gemütlich", "altmodisch", "günstig", "billig", "ruhig", "leise"):
            continue
        vd_pool.append((
            f"Dịch tính từ sang tiếng Đức: \"{vi_adj}\"",
            adj,
            f"Tính từ \"{vi_adj}\" trong tiếng Đức là `{adj}`.",
            {"translation": f"{vi_adj} = {adj}", "audio_text": adj, "accepted_answers": [adj]},
        ))
    rng.shuffle(vd_pool)
    for prm, ans, exp, ext in vd_pool:
        if len(result_by_type["dich_nghia_vd"]) >= 6:
            break
        if any(norm_key(ext["translation"].split("=")[0]) == norm_key(x["extra_data"]["translation"].split("=")[0]) for x in result_by_type["dich_nghia_vd"]):
            continue
        try_add("dich_nghia_vd", prm, None, ans, exp, ext)

    # -------------------------------------------------------------------------
    # 4. DỊCH TỪ: ĐỨC → VIỆT (6 câu — tránh 6 từ cố định Câu 35-40)
    # -------------------------------------------------------------------------
    fixed_dv_words = {"Wohnheim", "Teppich", "Bücherregal", "Möbel", "altmodisch", "günstig"}
    dv_synonyms: dict[str, list[str]] = {
        "Garten": ["khu vườn", "vườn", "cái vườn"],
        "Balkon": ["ban công"],
        "Flur": ["hành lang", "lối đi hành lang"],
        "Wohnung": ["căn hộ", "chung cư"],
        "Küche": ["phòng bếp", "nhà bếp", "bếp", "căn bếp"],
        "Garage": ["ga-ra", "gara", "nhà để xe"],
        "Toilette": ["nhà vệ sinh", "phòng vệ sinh", "toilet"],
        "Fenster": ["cửa sổ", "ô cửa sổ"],
        "Schrank": ["chiếc tủ", "cái tủ", "tủ"],
        "Tisch": ["cái bàn", "chiếc bàn", "bàn"],
        "Stuhl": ["cái ghế", "chiếc ghế", "ghế"],
        "Fernseher": ["chiếc tivi", "cái tivi", "tivi", "máy thu hình"],
        "Spiegel": ["chiếc gương", "cái gương", "gương"],
        "Lampe": ["cây đèn", "chiếc đèn", "cái đèn", "đèn"],
        "Bett": ["chiếc giường", "cái giường", "giường"],
        "Sofa": ["ghế sofa", "ghế sô-pha", "sofa"],
        "Kinderzimmer": ["phòng trẻ em", "phòng cho trẻ em", "phòng của bé"],
        "Esszimmer": ["phòng ăn", "nhà ăn gia đình"],
    }
    dv_pool: list[tuple[str, str, str, dict]] = []
    for n, syns in dv_synonyms.items():
        if n in fixed_dv_words:
            continue
        art, pl, vi, _ = ALL_B4_SINGULAR_NOUNS[n]
        de_term = f"{art} {n}"
        dv_pool.append((
            f"Dịch sang tiếng Việt: \"{de_term}\"",
            vi,
            f"`{de_term}` (số nhiều: `die {pl}`) có nghĩa là **{vi}**.",
            {"translation": f"{de_term} = {vi}", "audio_text": de_term, "accepted_answers": syns},
        ))
    for adj, syns in [
        ("ungemütlich", ["không ấm cúng", "không thoải mái", "khó chịu"]),
        ("hässlich", ["xấu xí", "xấu"]),
        ("dunkel", ["tối tăm", "tối"]),
        ("ruhig", ["yên tĩnh", "thanh bình", "tĩnh lặng"]),
        ("leise", ["nhỏ tiếng", "khẽ", "êm ái"]),
        ("teuer", ["đắt đỏ", "đắt", "mắc"]),
    ]:
        vi = syns[0]
        dv_pool.append((
            f"Dịch sang tiếng Việt: \"{adj}\"",
            vi,
            f"Tính từ `{adj}` có nghĩa là **{vi}**.",
            {"translation": f"{adj} = {vi}", "audio_text": adj, "accepted_answers": syns},
        ))
    rng.shuffle(dv_pool)
    for prm, ans, exp, ext in dv_pool:
        if len(result_by_type["dich_nghia_dv"]) >= 6:
            break
        try_add("dich_nghia_dv", prm, None, ans, exp, ext)

    # -------------------------------------------------------------------------
    # 5. NỐI Ô (6 câu — mỗi bài 4 cặp từ dữ liệu nguồn Bài 4)
    # -------------------------------------------------------------------------
    noi_o_templates: list[tuple[str, list[tuple[str, str]], str]] = []
    # Tạo nhiều tổ hợp 4 cặp danh từ ↔ số nhiều, danh từ ↔ nghĩa Việt, ngôi ↔ mạo từ sở hữu Akkusativ, tính từ đối lập
    pl_nouns = [n for n in rng.sample(noun_keys, len(noun_keys)) if B4_NOUNS[n][1] != n]
    for start in range(0, len(pl_nouns) - 3, 2):
        chunk = pl_nouns[start:start + 4]
        if len(chunk) == 4:
            pairs = [(f"{B4_NOUNS[w][0]} {w}", f"die {B4_NOUNS[w][1]}") for w in chunk]
            tr = "; ".join(B4_NOUNS[w][2] for w in chunk) + "."
            noi_o_templates.append(("Nối 4 danh từ Bài 4 với dạng số nhiều (Plural) chuẩn", pairs, tr))

    shuffled_nouns_vi = rng.sample(noun_keys, len(noun_keys))
    for start in range(0, len(shuffled_nouns_vi) - 3, 4):
        chunk = shuffled_nouns_vi[start:start + 4]
        if len(chunk) == 4:
            pairs = [(f"{B4_NOUNS[w][0]} {w}", B4_NOUNS[w][2]) for w in chunk]
            tr = "; ".join(f"{B4_NOUNS[w][0]} {w} = {B4_NOUNS[w][2]}" for w in chunk) + "."
            noi_o_templates.append(("Nối 4 danh từ nhà ở & nội thất với nghĩa tiếng Việt", pairs, tr))

    poss_akk_sets = [
        [("ich + der Garten (Akk.)", "meinen Garten"), ("du + der Tisch (Akk.)", "deinen Tisch"), ("ihr + der Balkon (Akk.)", "euren Balkon"), ("Sie + der Schrank (Akk.)", "Ihren Schrank")],
        [("er + die Wohnung (Nom.)", "seine Wohnung"), ("sie + das Bett (Akk.)", "ihr Bett"), ("wir + der Flur (Akk.)", "unseren Flur"), ("ihr + die Kinder (Pl.)", "eure Kinder")],
    ]
    for idx_p, pairs in enumerate(poss_akk_sets, start=1):
        tr = "; ".join(f"{l} → {r}" for l, r in pairs) + "."
        noi_o_templates.append((f"Nối chủ sở hữu & danh từ với cụm Mạo từ sở hữu đúng (Bộ {idx_p})", pairs, tr))

    adj_ant_sets = [
        [("ruhig", "laut"), ("billig", "teuer"), ("hell", "dunkel"), ("modern", "altmodisch")],
        [("leise", "laut"), ("gemütlich", "ungemütlich"), ("groß", "klein"), ("schön", "hässlich")],
    ]
    for idx_a, pairs in enumerate(adj_ant_sets, start=1):
        tr = "; ".join(f"{B4_ADJ_VI[l]} – {B4_ADJ_VI[r]}" for l, r in pairs) + "."
        noi_o_templates.append((f"Nối 4 cặp tính từ trái nghĩa Bài 4 (Bộ mở rộng {idx_a})", pairs, tr))

    rng.shuffle(noi_o_templates)
    for title_prm, pairs, tr in noi_o_templates:
        if len(result_by_type["noi_o"]) >= 6:
            break
        left_str = " | ".join(l for l, _ in pairs)
        right_shuffled = [r for _, r in pairs]
        rng.shuffle(right_shuffled)
        prm = f"{title_prm}. Cột trái: {left_str}. Cột phải: {' | '.join(right_shuffled)}."
        ans = "; ".join(f"{l} ↔ {r}" for l, r in pairs)
        is_vi_right = "nghĩa tiếng Việt" in title_prm
        exp = "Các cặp nối đúng: " + ", ".join(
            (f"`{l}` ↔ **{r}**" if is_vi_right else f"`{l}` ↔ `{r}`") for l, r in pairs
        ) + "."
        ext = {"noi_o_pairs": [{"left": l, "right": r} for l, r in pairs], "translation": tr}
        try_add("noi_o", prm, None, ans, exp, ext)

    # -------------------------------------------------------------------------
    # 6. ĐIỀN 2 CHỖ TRỐNG TẠO CÂU (10 câu — E1 + E2 + E3)
    # -------------------------------------------------------------------------
    dt_candidates: list[tuple[str, str, str, dict]] = []
    # Lần 1 bất định -> lần 2 xác định (giống đực)
    for n in rng.sample(masc_nouns, len(masc_nouns)):
        _, _, vi, _ = B4_NOUNS[n]
        adj = rng.choice(["modern", "schön", "groß", "günstig", "praktisch" if False else "neu"])
        prm = f"Lần 1 bất định → Lần 2 xác định: \"Julia kauft [1] {n} und findet [2] {n} sehr {adj}.\""
        ans = "einen, den"
        audio = f"Julia kauft einen {n} und findet den {n} sehr {adj}."
        tr = f"Julia mua một {vi} và thấy {vi} đó rất {B4_ADJ_VI[adj]}."
        exp = f"`der {n}` ở Akkusativ: nhắc lần 1 dùng `einen`, nhắc lần 2 đã xác định dùng `den`."
        dt_candidates.append((prm, ans, exp, {"translation": tr, "audio_text": audio, "accepted_answers": ["einen, den", "einen / den"]}))

    # Bẫy Nominativ + Akkusativ
    for n1 in rng.sample(neut_nouns, len(neut_nouns)):
        for n2 in rng.sample(masc_nouns, 3):
            vi1 = B4_NOUNS[n1][2]
            vi2 = B4_NOUNS[n2][2]
            prm = f"Phân biệt Nominativ & Akkusativ: \"Hier ist [1] {n1}, und wir suchen noch [2] {n2}.\""
            ans = "ein, einen"
            audio = f"Hier ist ein {n1}, und wir suchen noch einen {n2}."
            tr = f"Ở đây là một {vi1}, và chúng tôi vẫn đang tìm một {vi2}."
            exp = f"`das {n1}` sau `ist` là Nominativ (`ein`); `der {n2}` sau `suchen` là Akkusativ (`einen`)."
            dt_candidates.append((prm, ans, exp, {"translation": tr, "audio_text": audio, "accepted_answers": ["ein, einen", "ein / einen"]}))

    # Bẫy euer vs euren / eure
    for n_neut in ["Zimmer", "Sofa", "Bett", "Bad"]:
        for n_masc in ["Balkon", "Flur", "Tisch", "Kühlschrank"]:
            prm = f"Ngôi `ihr` (giữ `e` vs. rụng `e`): \"Freunde, ist das [1] {n_neut}? Wir finden [2] {n_masc} super!\""
            ans = "euer, euren"
            audio = f"Freunde, ist das euer {n_neut}? Wir finden euren {n_masc} super!"
            tr = f"Các bạn ơi, đó là {B4_NOUNS[n_neut][2]} của các bạn à? Chúng mình thấy {B4_NOUNS[n_masc][2]} của các bạn tuyệt lắm!"
            exp = f"`das {n_neut}` (Nom.) giữ nguyên `euer`; `der {n_masc}` (Akk.) thêm `-en` rụng `e` thành `euren`."
            dt_candidates.append((prm, ans, exp, {"translation": tr, "audio_text": audio, "accepted_answers": ["euer, euren", "euer / euren"]}))

    # Mạo từ bất định + Đại từ thay thế
    for n in ["Keller", "Spiegel", "Teppich", "Balkon", "Lampe", "Garage", "Sofa", "Bett"]:
        art, _, vi, _ = B4_NOUNS[n]
        a1 = indef_art(art, "Akk")
        pr = pronoun_for_art(art, capitalize=True)
        adj = "groß" if art != "die" else "hell"
        prm = f"Mạo từ bất định + đại từ thay thế: \"Die Wohnung hat [1] {n}. [2] ist sehr {adj}.\""
        ans = f"{a1}, {pr}"
        audio = f"Die Wohnung hat {a1} {n}. {pr} ist sehr {adj}."
        tr = f"Căn hộ có một {vi}. Nó rất {B4_ADJ_VI[adj]}."
        exp = f"`{art} {n}` sau `hat` dùng `{a1}`; đại từ chủ ngữ thay cho `{art}` ở đầu câu sau là `{pr}`."
        dt_candidates.append((prm, ans, exp, {"translation": tr, "audio_text": audio, "accepted_answers": [ans, f"{a1} / {pr}"]}))

    rng.shuffle(dt_candidates)
    for prm, ans, exp, ext in dt_candidates:
        if len(result_by_type["dien_tao_cau"]) >= 10:
            break
        try_add("dien_tao_cau", prm, None, ans, exp, ext)

    # -------------------------------------------------------------------------
    # 7. NGHE de-DE VÀ ĐIỀN TỪ / CHÉP CÂU (10 câu: 7 điền từ + 3 chép câu)
    # -------------------------------------------------------------------------
    nghe_gap_pool: list[tuple[str, str, str, dict]] = []
    for n in rng.sample(masc_nouns, len(masc_nouns)):
        vi = B4_NOUNS[n][2]
        full_s = f"Im Wohnzimmer gibt es einen {n}."
        disp_s = f"Im Wohnzimmer gibt es ___ {n}."
        nghe_gap_pool.append((
            f"Nghe và điền mạo từ còn thiếu: \"{disp_s}\"",
            "einen",
            f"`es gibt` + Akkusativ giống đực `der {n}` → `einen`.",
            {"audio_text": full_s, "full_sentence": full_s, "display_sentence": disp_s, "translation": f"Trong phòng khách có một {vi}.", "accepted_answers": ["einen"]},
        ))
    for n in ["Terrasse", "Wohnung", "Spüle", "Lampe", "Bücherregal", "Teppich", "Fernseher", "Spiegel"]:
        art, _, vi, _ = B4_NOUNS[n]
        ia = indef_art(art, "Akk")
        full_s = f"Wir kaufen heute {ia} {n}."
        disp_s = f"Wir kaufen heute {ia} ___."
        nghe_gap_pool.append((
            f"Nghe và điền danh từ: \"{disp_s}\"",
            n,
            f"Danh từ nghe được là `{n}` (`{art} {n}` = {vi}).",
            {"audio_text": full_s, "full_sentence": full_s, "display_sentence": disp_s, "translation": f"Hôm nay chúng tôi mua một {vi}.", "accepted_answers": [n]},
        ))
    for adj in ["altmodisch", "ungemütlich", "günstig", "hell", "dunkel", "modern"]:
        full_s = f"Ich finde das Zimmer sehr {adj}."
        disp_s = "Ich finde das Zimmer sehr ___."
        nghe_gap_pool.append((
            f"Nghe và điền tính từ: \"{disp_s}\"",
            adj,
            f"Tính từ nghe được là `{adj}` ({B4_ADJ_VI[adj]}).",
            {"audio_text": full_s, "full_sentence": full_s, "display_sentence": disp_s, "translation": f"Tôi thấy căn phòng rất {B4_ADJ_VI[adj]}.", "accepted_answers": [adj]},
        ))

    rng.shuffle(nghe_gap_pool)
    for prm, ans, exp, ext in nghe_gap_pool:
        if len(result_by_type["nghe_dien"]) >= 7:
            break
        try_add("nghe_dien", prm, None, ans, exp, ext)

    nghe_dict_pool = [
        ("Unser Esszimmer ist groß und gemütlich.", "Phòng ăn của chúng tôi rộng và ấm cúng."),
        ("Das Schlafzimmer hat ein Bett und einen Schrank.", "Phòng ngủ có một chiếc giường và một chiếc tủ."),
        ("Die Wohnung hat leider keine Garage.", "Căn hộ tiếc là không có ga-ra."),
        ("Ich finde Ihren Garten sehr schön.", "Tôi thấy khu vườn của Ngài rất đẹp."),
        ("Unten gibt es einen Keller und eine Toilette.", "Ở phía dưới có một tầng hầm và một nhà vệ sinh."),
        ("Wir brauchen einen Tisch und vier Stühle.", "Chúng tôi cần một cái bàn và bốn cái ghế."),
        ("Sein Arbeitszimmer ist ruhig und modern.", "Phòng làm việc của anh ấy yên tĩnh và hiện đại."),
        ("Die Möbel im Wohnzimmer sind neu und günstig.", "Đồ nội thất trong phòng khách mới và có giá phải chăng."),
    ]
    rng.shuffle(nghe_dict_pool)
    for full_s, tr in nghe_dict_pool:
        if len(result_by_type["nghe_dien"]) >= 10:
            break
        try_add(
            "nghe_dien",
            "Nghe và viết lại câu hoàn chỉnh bằng tiếng Đức:",
            None,
            full_s,
            f"Câu hoàn chỉnh nghe được: `{full_s}`",
            {"audio_text": full_s, "full_sentence": full_s, "dictation_mode": True, "translation": tr, "accepted_answers": [full_s]},
        )

    # -------------------------------------------------------------------------
    # 8. DỊCH CÂU: VIỆT → ĐỨC (8 câu)
    # -------------------------------------------------------------------------
    vd_sent_pool = [
        ("Căn hộ của chúng tôi rộng và yên tĩnh.", "Unsere Wohnung ist groß und ruhig.", ["Unsere Wohnung ist groß und ruhig.", "Unsere Wohnung ist ruhig und groß."], "`die Wohnung` (giống cái, Nom.) → `Unsere Wohnung` → Câu chuẩn: `Unsere Wohnung ist groß und ruhig.`"),
        ("Trong phòng khách có một ghế sofa và một tấm thảm.", "Im Wohnzimmer gibt es ein Sofa und einen Teppich.", ["Im Wohnzimmer gibt es ein Sofa und einen Teppich.", "Im Wohnzimmer gibt es einen Teppich und ein Sofa."], "`es gibt` + Akkusativ: `ein Sofa` (`das`), `einen Teppich` (`der`) → Câu chuẩn: `Im Wohnzimmer gibt es ein Sofa und einen Teppich.`"),
        ("Tôi cần một chiếc giường và một chiếc tủ.", "Ich brauche ein Bett und einen Schrank.", ["Ich brauche ein Bett und einen Schrank.", "Ich brauche einen Schrank und ein Bett."], "`brauchen` + Akkusativ: `ein Bett` (`das`), `einen Schrank` (`der`) → Câu chuẩn: `Ich brauche ein Bett und einen Schrank.`"),
        ("Ngôi nhà không có tầng hầm và không có ga-ra.", "Das Haus hat keinen Keller und keine Garage.", ["Das Haus hat keinen Keller und keine Garage.", "Das Haus hat keine Garage und keinen Keller."], "Phủ định Akkusativ: `keinen Keller` (`der`), `keine Garage` (`die`) → Câu chuẩn: `Das Haus hat keinen Keller und keine Garage.`"),
        ("Tôi thấy chiếc ghế sofa quá đắt.", "Ich finde das Sofa zu teuer.", ["Ich finde das Sofa zu teuer."], "`finden` + Akkusativ (`das Sofa`) + `zu teuer` → Câu chuẩn: `Ich finde das Sofa zu teuer.`"),
        ("Phòng tắm của tôi sáng sủa và có một chiếc gương.", "Mein Badezimmer ist hell und hat einen Spiegel.", ["Mein Badezimmer ist hell und hat einen Spiegel.", "Mein Bad ist hell und hat einen Spiegel.", "Mein Badezimmer ist hell und es hat einen Spiegel."], "`das Badezimmer` → `Mein Badezimmer`; `der Spiegel` (Akk.) → `einen Spiegel` → Câu chuẩn: `Mein Badezimmer ist hell und hat einen Spiegel.`"),
        ("Các bạn thấy căn hộ của chúng tôi thế nào?", "Wie findet ihr unsere Wohnung?", ["Wie findet ihr unsere Wohnung?"], "`finden` ngôi `ihr` là `findet`; `die Wohnung` + `wir` → `unsere Wohnung` → Câu chuẩn: `Wie findet ihr unsere Wohnung?`"),
        ("Cô ấy đang tìm một căn phòng ở München.", "Sie sucht ein Zimmer in München.", ["Sie sucht ein Zimmer in München."], "`das Zimmer` ở Akkusativ giữ nguyên `ein Zimmer` → Câu chuẩn: `Sie sucht ein Zimmer in München.`"),
        ("Họ mua một cái kệ và một cây đèn.", "Sie kaufen ein Regal und eine Lampe.", ["Sie kaufen ein Regal und eine Lampe.", "Sie kaufen eine Lampe und ein Regal."], "`das Regal` → `ein Regal`; `die Lampe` → `eine Lampe` → Câu chuẩn: `Sie kaufen ein Regal und eine Lampe.`"),
        ("Phòng ăn của anh ấy nhỏ nhưng rất ấm cúng.", "Sein Esszimmer ist klein, aber sehr gemütlich.", ["Sein Esszimmer ist klein, aber sehr gemütlich."], "`das Esszimmer` + ngôi `er` → `Sein Esszimmer` → Câu chuẩn: `Sein Esszimmer ist klein, aber sehr gemütlich.`"),
        ("Ở phía dưới có một tầng hầm, nhưng nó tối.", "Unten gibt es einen Keller, aber er ist dunkel.", ["Unten gibt es einen Keller, aber er ist dunkel."], "`der Keller` sau `gibt es` là `einen Keller`, đại từ thay thế là `er` → Câu chuẩn: `Unten gibt es einen Keller, aber er ist dunkel.`"),
        ("Ông Müller, tôi thấy ngôi nhà của ông rất đẹp.", "Herr Müller, ich finde Ihr Haus sehr schön.", ["Herr Müller, ich finde Ihr Haus sehr schön."], "Ngôi lịch sự `Sie` với `das Haus` (Akk.) giữ nguyên `Ihr Haus` → Câu chuẩn: `Herr Müller, ich finde Ihr Haus sehr schön.`"),
    ]
    rng.shuffle(vd_sent_pool)
    for vi_s, de_s, acc, exp in vd_sent_pool:
        if len(result_by_type["dich_cau_vd"]) >= 8:
            break
        try_add(
            "dich_cau_vd",
            f"Dịch sang tiếng Đức: \"{vi_s}\"",
            None,
            de_s,
            exp,
            {"translation": vi_s, "audio_text": de_s, "accepted_answers": acc},
        )

    # -------------------------------------------------------------------------
    # 9. DỊCH CÂU: ĐỨC → VIỆT (8 câu)
    # -------------------------------------------------------------------------
    dv_sent_pool = [
        ("Unser Badezimmer hat ein Fenster und ist sehr hell.", "Phòng tắm của chúng tôi có một cửa sổ và rất sáng sủa.", ["Phòng tắm của chúng tôi có một cửa sổ và rất sáng sủa.", "Phòng tắm của chúng tôi có một cửa sổ và rất sáng."], "`Unser Badezimmer` = phòng tắm của chúng tôi; `sehr hell` = rất sáng sủa → Dịch chuẩn: **Phòng tắm của chúng tôi có một cửa sổ và rất sáng sủa.**"),
        ("Wir kaufen keinen Schrank, denn er ist zu teuer.", "Chúng tôi không mua tủ, vì nó quá đắt.", ["Chúng tôi không mua tủ, vì nó quá đắt.", "Chúng tôi không mua chiếc tủ nào, vì nó quá đắt."], "`keinen Schrank` = không mua tủ; `zu teuer` = quá đắt → Dịch chuẩn: **Chúng tôi không mua tủ, vì nó quá đắt.**"),
        ("Eure Terrasse ist groß, und euer Garten ist ruhig.", "Sân hiên của các bạn rộng, và khu vườn của các bạn yên tĩnh.", ["Sân hiên của các bạn rộng, và khu vườn của các bạn yên tĩnh.", "Sân hiên của các bạn lớn và khu vườn của các bạn yên tĩnh."], "`Eure Terrasse` (giống cái) vs. `euer Garten` (giống đực) → Dịch chuẩn: **Sân hiên của các bạn rộng, và khu vườn của các bạn yên tĩnh.**"),
        ("Im Schlafzimmer gibt es ein Bett, aber keinen Fernseher.", "Trong phòng ngủ có một chiếc giường, nhưng không có tivi.", ["Trong phòng ngủ có một chiếc giường, nhưng không có tivi.", "Trong phòng ngủ có một cái giường nhưng không có tivi."], "`ein Bett` = một chiếc giường; `keinen Fernseher` = không có tivi → Dịch chuẩn: **Trong phòng ngủ có một chiếc giường, nhưng không có tivi.**"),
        ("Lisa sucht ihren Tisch und ihre Lampe.", "Lisa đang tìm cái bàn và cây đèn của cô ấy.", ["Lisa đang tìm cái bàn và cây đèn của cô ấy.", "Lisa tìm chiếc bàn và chiếc đèn của mình."], "`ihren Tisch` (Akk. giống đực) và `ihre Lampe` (Akk. giống cái) → Dịch chuẩn: **Lisa đang tìm cái bàn và cây đèn của cô ấy.**"),
        ("Der Keller unten ist alt, dunkel und ungemütlich.", "Tầng hầm ở phía dưới cũ, tối và không ấm cúng.", ["Tầng hầm ở phía dưới cũ, tối và không ấm cúng.", "Tầng hầm bên dưới cũ, tối tăm và không thoải mái."], "`unten` = ở phía dưới; `ungemütlich` = không ấm cúng → Dịch chuẩn: **Tầng hầm ở phía dưới cũ, tối và không ấm cúng.**"),
        ("Frau Weber findet ihre Küche modern, aber ein bisschen klein.", "Bà Weber thấy phòng bếp của bà hiện đại, nhưng hơi nhỏ một chút.", ["Bà Weber thấy phòng bếp của bà hiện đại, nhưng hơi nhỏ một chút.", "Bà Weber thấy nhà bếp của mình hiện đại nhưng hơi nhỏ."], "`ein bisschen klein` = hơi nhỏ một chút → Dịch chuẩn: **Bà Weber thấy phòng bếp của bà hiện đại, nhưng hơi nhỏ một chút.**"),
        ("Mein Kinderzimmer hat ein Bücherregal und einen Teppich.", "Phòng trẻ em của tôi có một kệ sách và một tấm thảm.", ["Phòng trẻ em của tôi có một kệ sách và một tấm thảm.", "Phòng trẻ em của tôi có một giá sách và một cái thảm."], "`ein Bücherregal` = kệ sách; `einen Teppich` = tấm thảm → Dịch chuẩn: **Phòng trẻ em của tôi có một kệ sách và một tấm thảm.**"),
        ("Hier oben gibt es zwei Zimmer und eine Toilette.", "Ở phía trên này có hai căn phòng và một nhà vệ sinh.", ["Ở phía trên này có hai căn phòng và một nhà vệ sinh.", "Ở trên đây có hai phòng và một nhà vệ sinh."], "`Hier oben` = ở phía trên này; `zwei Zimmer` = hai căn phòng → Dịch chuẩn: **Ở phía trên này có hai căn phòng và một nhà vệ sinh.**"),
        ("Sein Haus hat eine Garage, und der Garten ist sehr schön.", "Ngôi nhà của anh ấy có một ga-ra, và khu vườn rất đẹp.", ["Ngôi nhà của anh ấy có một ga-ra, và khu vườn rất đẹp.", "Nhà của anh ấy có một gara và khu vườn rất đẹp."], "`Sein Haus` = ngôi nhà của anh ấy; `eine Garage` = một ga-ra → Dịch chuẩn: **Ngôi nhà của anh ấy có một ga-ra, và khu vườn rất đẹp.**"),
    ]
    rng.shuffle(dv_sent_pool)
    for de_s, vi_s, acc, exp in dv_sent_pool:
        if len(result_by_type["dich_cau_dv"]) >= 8:
            break
        try_add(
            "dich_cau_dv",
            f"Dịch sang tiếng Việt: \"{de_s}\"",
            None,
            vi_s,
            exp,
            {"translation": vi_s, "audio_text": de_s, "accepted_answers": acc},
        )

    # -------------------------------------------------------------------------
    # 10. SẮP XẾP TỪ THÀNH CÂU (8 câu)
    # -------------------------------------------------------------------------
    sx_pool = [
        (["Unten", "es", "gibt", "einen Keller", "und", "eine Garage"], "Unten gibt es einen Keller und eine Garage.", "Ở phía dưới có một tầng hầm và một ga-ra."),
        (["finde", "Ich", "das Sofa", "modern", "und", "sehr gemütlich"], "Ich finde das Sofa modern und sehr gemütlich.", "Tôi thấy chiếc ghế sofa hiện đại và rất ấm cúng."),
        (["Ist", "euer", "das", "Wohnzimmer,", "Anna und Tom", "?"], "Ist das euer Wohnzimmer, Anna und Tom?", "Anna và Tom, đó có phải là phòng khách của hai bạn không?"),
        (["hat", "Unsere Küche", "einen Kühlschrank", "und", "eine Spüle"], "Unsere Küche hat einen Kühlschrank und eine Spüle.", "Phòng bếp của chúng tôi có một tủ lạnh và một bồn rửa bát."),
        (["Im Schlafzimmer", "es", "gibt", "ein Bett,", "aber", "keinen Fernseher"], "Im Schlafzimmer gibt es ein Bett, aber keinen Fernseher.", "Trong phòng ngủ có một chiếc giường, nhưng không có tivi."),
        (["kaufen", "Wir", "einen Tisch", "für", "unser Esszimmer"], "Wir kaufen einen Tisch für unser Esszimmer.", "Chúng tôi mua một cái bàn cho phòng ăn của chúng tôi."),
        (["Sein Arbeitszimmer", "klein,", "ist", "aber", "ruhig und hell"], "Sein Arbeitszimmer ist klein, aber ruhig und hell.", "Phòng làm việc của anh ấy nhỏ, nhưng yên tĩnh và sáng sủa."),
        (["sucht", "Lisa", "ihren Spiegel", "und", "ihre Lampe"], "Lisa sucht ihren Spiegel und ihre Lampe.", "Lisa đang tìm chiếc gương và cây đèn của cô ấy."),
        (["finden", "Wir", "euren Balkon", "wirklich", "sehr schön"], "Wir finden euren Balkon wirklich sehr schön.", "Chúng tôi thấy ban công của các bạn thực sự rất đẹp."),
        (["Die Wohnung", "keinen Balkon,", "hat", "aber", "eine Terrasse"], "Die Wohnung hat keinen Balkon, aber eine Terrasse.", "Căn hộ không có ban công, nhưng có một sân hiên."),
    ]
    rng.shuffle(sx_pool)
    for words, ans, tr in sx_pool:
        if len(result_by_type["sap_xep_cau"]) >= 8:
            break
        shuf_w = list(words)
        rng.shuffle(shuf_w)
        if shuf_w == words and len(shuf_w) > 1:
            shuf_w[0], shuf_w[1] = shuf_w[1], shuf_w[0]
        prm = f"Sắp xếp ({tr}): [{' | '.join(shuf_w)}]"
        exp = f"Trật tự câu chuẩn tiếng Đức: `{ans}`"
        try_add("sap_xep_cau", prm, None, ans, exp, {
            "tokens": shuf_w, "words": shuf_w, "translation": tr, "audio_text": ans, "accepted_answers": [ans],
        })

    # -------------------------------------------------------------------------
    # 11. PHÂN LOẠI der / die / das (5 câu × 6 danh từ = 30 danh từ)
    # -------------------------------------------------------------------------
    all_der = [w for w, v in ALL_B4_SINGULAR_NOUNS.items() if v[0] == "der"]
    all_die = [w for w, v in ALL_B4_SINGULAR_NOUNS.items() if v[0] == "die"]
    all_das = [w for w, v in ALL_B4_SINGULAR_NOUNS.items() if v[0] == "das"]
    attempts_plg = 0
    while len(result_by_type["phan_loai_giong"]) < 5 and attempts_plg < 60:
        attempts_plg += 1
        pick = rng.sample(all_der, 2) + rng.sample(all_die, 2) + rng.sample(all_das, 2)
        rng.shuffle(pick)
        prm = "Xếp 6 danh từ vào đúng mạo từ: " + " | ".join(pick)
        ans = ", ".join(f"{ALL_B4_SINGULAR_NOUNS[w][0]} {w}" for w in pick)
        tr = "; ".join(ALL_B4_SINGULAR_NOUNS[w][2] for w in pick) + "."
        exp = ", ".join(f"`{ALL_B4_SINGULAR_NOUNS[w][0]} {w}`" for w in pick) + "."
        items = [{"word": w, "article": ALL_B4_SINGULAR_NOUNS[w][0], "meaning_vi": ALL_B4_SINGULAR_NOUNS[w][2]} for w in pick]
        try_add("phan_loai_giong", prm, None, ans, exp, {
            "items": items,
            "instruction_vi": "Bấm chọn mạo từ (der / die / das) tương ứng cho 6 danh từ dưới đây:",
            "translation": tr,
        })

    # -------------------------------------------------------------------------
    # 12. TÌM LỖI VÀ SỬA CÂU (8 câu — E1 + E2 + E3)
    # -------------------------------------------------------------------------
    tls_pool = [
        ("Das ist einen Tisch.", "Das ist ein Tisch.", "Đó là một cái bàn.", "Sau `sein` (`ist`) luôn là Nominativ → `Das ist ein Tisch.`"),
        ("Hier steht einen Stuhl.", "Hier steht ein Stuhl.", "Ở đây có một cái ghế.", "Chủ ngữ của `steht` ở Nominativ → `Hier steht ein Stuhl.`"),
        ("Unten gibt es ein Keller.", "Unten gibt es einen Keller.", "Ở phía dưới có một tầng hầm.", "`es gibt` đòi hỏi Akkusativ (`der Keller` → `einen Keller`) → `Unten gibt es einen Keller.`"),
        ("Im Bad gibt es ein Spiegel.", "Im Bad gibt es einen Spiegel.", "Trong phòng tắm có một chiếc gương.", "`es gibt` đi với Akkusativ (`der Spiegel` → `einen Spiegel`) → `Im Bad gibt es einen Spiegel.`"),
        ("Wir kaufen der Teppich.", "Wir kaufen den Teppich.", "Chúng tôi mua tấm thảm đó.", "`kaufen` đi với Akkusativ (`der` → `den`) → `Wir kaufen den Teppich.`"),
        ("Ist das euere Wohnung, Anna und Tom?", "Ist das eure Wohnung, Anna und Tom?", "Anna và Tom, đó có phải là căn hộ của hai bạn không?", "`euer-` thêm `-e` phải rụng chữ `e` ở giữa (`eure`) → `Ist das eure Wohnung, Anna und Tom?`"),
        ("Wir finden eueren Balkon sehr schön.", "Wir finden euren Balkon sehr schön.", "Chúng tôi thấy ban công của các bạn rất đẹp.", "`euer-` + `-en` rụng chữ `e` ở giữa thành `euren` → `Wir finden euren Balkon sehr schön.`"),
        ("Das Wohnzimmer ist moderne.", "Das Wohnzimmer ist modern.", "Phòng khách thì hiện đại.", "Tính từ đứng sau `sein` giữ nguyên không chia đuôi → `Das Wohnzimmer ist modern.`"),
        ("Die Küche hat einen Kühlschrank. Es ist neu.", "Die Küche hat einen Kühlschrank. Er ist neu.", "Phòng bếp có một tủ lạnh. Nó còn mới.", "`der Kühlschrank` là giống đực nên đại từ thay thế phải là `Er` → `Die Küche hat einen Kühlschrank. Er ist neu.`"),
        ("Das Zimmer hat keinen Fenster.", "Das Zimmer hat kein Fenster.", "Căn phòng không có cửa sổ.", "`das Fenster` là giống trung nên phủ định ở Akkusativ là `kein` → `Das Zimmer hat kein Fenster.`"),
        ("Sie sucht seinen Lampe.", "Sie sucht ihre Lampe.", "Cô ấy đang tìm cây đèn của cô ấy.", "Chủ sở hữu là `sie` (cô ấy) + `die Lampe` (giống cái) → `Sie sucht ihre Lampe.`"),
    ]
    rng.shuffle(tls_pool)
    for wrong_s, right_s, tr, exp in tls_pool:
        if len(result_by_type["tim_loi_sai"]) >= 8:
            break
        try_add(
            "tim_loi_sai",
            f"Câu sai: \"{wrong_s}\" Hãy sửa lại.",
            None,
            right_s,
            exp,
            {"wrong_sentence": wrong_s, "translation": tr, "audio_text": right_s, "accepted_answers": [right_s]},
        )

    # -------------------------------------------------------------------------
    # 13. ĐỌC HIỂU ĐÚNG / SAI (6 câu: 2 đoạn văn × 3 mệnh đề)
    # -------------------------------------------------------------------------
    chosen_passages = rng.sample(RANDOM_PASSAGES_B4, len(RANDOM_PASSAGES_B4))
    for p_obj in chosen_passages:
        if len(result_by_type["dung_sai"]) >= 6:
            break
        stmts = list(p_obj["statements"])
        rng.shuffle(stmts)
        added_here = 0
        for stmt_de, ans, stmt_vi, exp in stmts:
            if added_here >= 3 or len(result_by_type["dung_sai"]) >= 6:
                break
            ok = try_add(
                "dung_sai",
                f"Mệnh đề: \"{stmt_de}\"",
                ["Richtig", "Falsch"],
                ans,
                exp,
                {
                    "reading_title": p_obj["title"],
                    "reading_text": p_obj["de"],
                    "reading_vi": p_obj["vi"],
                    "audio_text": p_obj["de"],
                    "translation": stmt_vi,
                    "accepted_answers": [ans],
                },
            )
            if ok:
                added_here += 1

    # -------------------------------------------------------------------------
    # 14. SẮP XẾP HỘI THOẠI (4 câu)
    # -------------------------------------------------------------------------
    dlg_pool = list(RANDOM_DIALOGUES_B4)
    rng.shuffle(dlg_pool)
    for dlg in dlg_pool:
        if len(result_by_type["hoi_thoai_sap_xep"]) >= 4:
            break
        lines_objs = [
            {"id": idx + 1, "speaker": sp, "text": de, "de": de, "vi": vi, "speak": de}
            for idx, (sp, de, vi) in enumerate(dlg["lines"])
        ]
        ans = "1 → 2 → 3 → 4"
        tr = " | ".join(f"{sp}: {vi}" for sp, _, vi in dlg["lines"])
        full_spk = " ".join(de for _, de, _ in dlg["lines"])
        try_add(
            "hoi_thoai_sap_xep",
            f"Sắp xếp các lượt lời thành hội thoại đúng. Tình huống: {dlg['situation']}.",
            None,
            ans,
            dlg["explanation"],
            {
                "situation": dlg["situation"],
                "lines": lines_objs,
                "correct_order": [1, 2, 3, 4],
                "translation": tr,
                "audio_text": full_spk,
                "accepted_answers": [ans, "1, 2, 3, 4", "1 -> 2 -> 3 -> 4"],
            },
        )

    # -------------------------------------------------------------------------
    # 15. PHÂN LOẠI NOMINATIV / AKKUSATIV (6 câu × 4 mệnh đề, 2 cột Nom/Akk)
    # -------------------------------------------------------------------------
    clause_pool = []
    for n in noun_keys:
        art, _, vi, _ = B4_NOUNS[n]
        adj = rng.choice(["neu", "groß", "schön", "modern", "hell", "günstig"])
        d_nom = def_art(art, "Nom").capitalize()
        d_akk = def_art(art, "Akk")
        i_nom = indef_art(art, "Nom")
        i_akk = indef_art(art, "Akk")
        k_akk = kein_art(art, "Akk")
        clause_pool.append({
            "sentence": f"{d_nom} {n} ist {adj}.",
            "disp_md": f"**{d_nom} {n}** ist {adj}.",
            "target_phrase": f"{d_nom} {n}",
            "case": "Nominativ",
            "translation_vi": f"{vi.capitalize()} thì {B4_ADJ_VI[adj]}.",
            "reason_vi": f"`{d_nom} {n}` làm chủ ngữ đứng trước `ist` → `Nominativ`.",
        })
        clause_pool.append({
            "sentence": f"Das ist {i_nom} {n}.",
            "disp_md": f"Das ist **{i_nom} {n}**.",
            "target_phrase": f"{i_nom} {n}",
            "case": "Nominativ",
            "translation_vi": f"Đó là một {vi}.",
            "reason_vi": f"Đứng sau động từ `sein` (`ist`) luôn là `Nominativ`.",
        })
        clause_pool.append({
            "sentence": f"Wir kaufen {i_akk} {n}.",
            "disp_md": f"Wir kaufen **{i_akk} {n}**.",
            "target_phrase": f"{i_akk} {n}",
            "case": "Akkusativ",
            "translation_vi": f"Chúng tôi mua một {vi}.",
            "reason_vi": f"Tân ngữ trực tiếp sau `kaufen` → `Akkusativ`.",
        })
        clause_pool.append({
            "sentence": f"Ich finde {d_akk} {n} {adj}.",
            "disp_md": f"Ich finde **{d_akk} {n}** {adj}.",
            "target_phrase": f"{d_akk} {n}",
            "case": "Akkusativ",
            "translation_vi": f"Tôi thấy {vi} đó {B4_ADJ_VI[adj]}.",
            "reason_vi": f"Tân ngữ trực tiếp sau `finden` → `Akkusativ`.",
        })
        clause_pool.append({
            "sentence": f"Hier gibt es {k_akk} {n}.",
            "disp_md": f"Hier gibt es **{k_akk} {n}**.",
            "target_phrase": f"{k_akk} {n}",
            "case": "Akkusativ",
            "translation_vi": f"Ở đây không có {vi}.",
            "reason_vi": f"Cấu trúc `es gibt` luôn đòi hỏi `Akkusativ`.",
        })

    nom_clauses = [q for q in clause_pool if q["case"] == "Nominativ"]
    akk_clauses = [q for q in clause_pool if q["case"] == "Akkusativ"]
    rng.shuffle(nom_clauses)
    rng.shuffle(akk_clauses)
    plc_patterns = [
        "NAAN", "AANN", "NNAA", "ANNA",
        "NNAN", "NANN", "NNNA", "AANA",
        "ANAA", "AAAN", "NAAA", "ANNN",
    ]
    rng.shuffle(plc_patterns)
    nom_i = 0
    akk_i = 0
    for pat in plc_patterns:
        if len(result_by_type["phan_loai_cach"]) >= 6:
            break
        need_n = pat.count("N")
        need_a = pat.count("A")
        if nom_i + need_n > len(nom_clauses) or akk_i + need_a > len(akk_clauses):
            continue
        quad = []
        for ch_p in pat:
            if ch_p == "N":
                quad.append(nom_clauses[nom_i])
                nom_i += 1
            else:
                quad.append(akk_clauses[akk_i])
                akk_i += 1
        prm = "Phân loại Nominativ / Akkusativ cho 4 cụm từ được gạch chân:"
        ans = ", ".join(q["case"] for q in quad)
        labeled_ans = "; ".join(f"{'abcd'[j]}) {quad[j]['case']}" for j in range(4))
        ans_pills = ", ".join(f"`{q['case']}`" for q in quad)
        labeled_pills = "; ".join(f"{'abcd'[j]}) `{quad[j]['case']}`" for j in range(4))
        tr = "; ".join(q["translation_vi"].rstrip(".") for q in quad) + "."
        exp = "Phân tích: chủ ngữ và vị ngữ sau `sein` là `Nominativ`; tân ngữ sau `kaufen` / `finden` / `es gibt` là `Akkusativ`. Đáp án: " + ans_pills + " (" + labeled_pills + ")."
        try_add("phan_loai_cach", prm, None, ans, exp, {
            "case_pair": "NomAkk",
            "items": [
                {
                    "sentence": q["sentence"],
                    "target_phrase": q["target_phrase"],
                    "case": q["case"],
                    "translation_vi": q["translation_vi"],
                    "reason_vi": q["reason_vi"],
                }
                for q in quad
            ],
            "translation": tr,
            "accepted_answers": [ans, labeled_ans],
        })

    # -------------------------------------------------------------------------
    # 16. VIẾT LẠI & BIẾN ĐỔI CÂU (6 câu — E1 + E2 + E3)
    # -------------------------------------------------------------------------
    rw_pool: list[tuple[str, str, str, str, str, list[str]]] = []
    # 1. Nom -> Akk
    for n in rng.sample(masc_nouns, len(masc_nouns)):
        vi = B4_NOUNS[n][2]
        src = f"Das ist ein {n}."
        ins = "Chuyển sang Akkusativ (bắt đầu bằng `Ich kaufe ...`)"
        ans = f"Ich kaufe einen {n}."
        rw_pool.append((f"{ins}: \"{src}\"", src, ins, ans, f"Tôi mua một {vi}.", [ans]))
    # 2. Phủ định kein-
    for n in ["Balkon", "Keller", "Spiegel", "Tisch", "Garage", "Fenster"]:
        art, _, vi, _ = B4_NOUNS[n]
        ia = indef_art(art, "Akk")
        ka = kein_art(art, "Akk")
        src = f"Die Wohnung hat {ia} {n}."
        ins = "Chuyển sang dạng phủ định với `kein-`"
        ans = f"Die Wohnung hat {ka} {n}."
        rw_pool.append((f"{ins}: \"{src}\"", src, ins, ans, f"Căn hộ không có {vi}.", [ans]))
    # 3. von + Tên -> sở hữu
    for name, person, vi_owner in [("Clara", "sie", "cô ấy"), ("Markus", "er", "anh ấy")]:
        for n in ["Sofa", "Kühlschrank", "Lampe", "Schrank", "Wohnung"]:
            art, _, vi, _ = B4_NOUNS[n]
            da = def_art(art, "Akk")
            pa = possessiv_form(person, art, "Akk")
            src = f"Wir finden {da} {n} von {name} schön."
            ins = f"Thay cụm `von {name}` bằng mạo từ sở hữu thích hợp"
            ans = f"Wir finden {pa} {n} schön."
            rw_pool.append((f"{ins}: \"{src}\"", src, ins, ans, f"Chúng tôi thấy {vi} của {vi_owner} đẹp.", [ans]))
    # 4. Đổi chủ ngữ wir -> ihr
    for n in ["Garten", "Balkon", "Tisch", "Wohnung"]:
        art, _, vi, _ = B4_NOUNS[n]
        p_wir = possessiv_form("wir", art, "Akk")
        p_ihr = possessiv_form("ihr", art, "Akk")
        src = f"Wir brauchen {p_wir} {n}."
        ins = "Đổi chủ ngữ sang `ihr` (các bạn) và chia lại động từ + mạo từ sở hữu"
        ans = f"Ihr braucht {p_ihr} {n}."
        rw_pool.append((f"{ins}: \"{src}\"", src, ins, ans, f"Các bạn cần {vi} của các bạn.", [ans]))
    # 5. Đổi sang số nhiều zwei (2)
    for n1, n2 in [("Tisch", "Stuhl"), ("Sofa", "Regal"), ("Lampe", "Spiegel"), ("Fenster", "Balkon")]:
        a1, pl1, vi1, _ = B4_NOUNS[n1]
        a2, pl2, vi2, _ = B4_NOUNS[n2]
        src = f"Das Haus hat {indef_art(a1, 'Akk')} {n1} und {indef_art(a2, 'Akk')} {n2}."
        ins = "Đổi số lượng cả hai đồ vật sang số nhiều **2 (`zwei`)**"
        ans = f"Das Haus hat zwei {pl1} und zwei {pl2}."
        ans_num = f"Das Haus hat 2 {pl1} und 2 {pl2}."
        rw_pool.append((f"{ins}: \"{src}\"", src, ins, ans, f"Ngôi nhà có hai {vi1} và hai {vi2}.", [ans, ans_num]))

    rng.shuffle(rw_pool)
    for prm, src, ins, ans, tr, acc in rw_pool:
        if len(result_by_type["viet_lai_cau"]) >= 6:
            break
        exp = f"Biến đổi đúng quy tắc ngữ pháp Bài 4 → `{ans}`"
        try_add("viet_lai_cau", prm, None, ans, exp, {
            "source_sentence": src,
            "instruction_vi": ins,
            "translation": tr,
            "audio_text": ans,
            "accepted_answers": acc,
        }, xp=20)

    # Ghép đủ 125 câu theo đúng thứ tự STT 1 -> 16 và đánh số Câu 1 -> Câu 125
    ordered_questions: list[dict] = []
    q_num = 1
    for ex_type, expected_cnt in EXPECTED_DIST_B4:
        items = result_by_type[ex_type]
        assert len(items) == expected_cnt, f"Type {ex_type}: got {len(items)} != {expected_cnt}"
        for it in items:
            ordered_questions.append({
                "exercise_type": ex_type,
                "question": f"Câu {q_num}: {it['question_body']}",
                "options": it["options"],
                "correct_answer": it["correct_answer"],
                "explanation": it["explanation"],
                "exp_reward": it["exp_reward"],
                "extra_data": it["extra_data"],
            })
            q_num += 1

    return ordered_questions
