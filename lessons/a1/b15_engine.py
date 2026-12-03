# -*- coding: utf-8 -*-
"""Single Source of Truth & Engine E1-E8 cho Bài 15 (Ôn tập A1 §6+7)."""
from __future__ import annotations

import json
import random
import re
from typing import Any

# =============================================================================
# 1. PHỤ LỤC A2-A8: MẠO TỪ, SỞ HỮU, MODAL, SỐ ĐẾM, SỐ THỨ TỰ, NGÀY THÁNG
# =============================================================================

ART = {  # (Nom, Akk, Dat)
    "def": {"m": ("der", "den", "dem"), "f": ("die", "die", "der"), "n": ("das", "das", "dem"), "pl": ("die", "die", "den")},
    "indef": {"m": ("ein", "einen", "einem"), "f": ("eine", "eine", "einer"), "n": ("ein", "ein", "einem"), "pl": (None, None, None)},
    "kein": {"m": ("kein", "keinen", "keinem"), "f": ("keine", "keine", "keiner"), "n": ("kein", "kein", "keinem"), "pl": ("keine", "keine", "keinen")},
}

CONTRACT = {("an", "dem"): "am", ("in", "dem"): "im"}


def dative_plural(noun_pl: str) -> str:
    """Thêm -n cho danh từ số nhiều ở Dativ nếu chưa kết thúc bằng n hoặc s."""
    raw = str(noun_pl or "").strip()
    if raw.lower().startswith("die "):
        core = raw[4:].strip()
        if not core:
            return raw
        return f"die {core if core[-1] in 'ns' else core + 'n'}"
    if not raw:
        return raw
    return raw if raw[-1] in "ns" else raw + "n"


POSS_STEM = {
    "ich": "mein",
    "du": "dein",
    "er": "sein",
    "sie_f": "ihr",
    "es": "sein",
    "wir": "unser",
    "ihr": "euer",
    "sie_pl": "ihr",
    "Sie": "Ihr",
}

POSS_LABEL_VI = {
    "ich": "của tôi",
    "du": "của bạn",
    "er": "của anh ấy",
    "sie_f": "của cô ấy",
    "es": "của nó",
    "wir": "của chúng tôi",
    "ihr": "của các bạn",
    "sie_pl": "của họ",
    "Sie": "của ngài",
}

POSS_SUBJECT_META = [
    ("ich", "Ich", "Tôi"),
    ("du", "Du", "Bạn"),
    ("er", "Er", "Anh ấy"),
    ("sie_f", "Sie", "Cô ấy"),
    ("wir", "Wir", "Chúng tôi"),
    ("ihr", "Ihr", "Các bạn"),
    ("sie_pl", "Sie", "Họ"),
    ("Sie", "Sie", "Ngài"),
]

AKK_END = {"m": "en", "f": "e", "n": "", "pl": "e"}
NOM_END = {"m": "", "f": "e", "n": "", "pl": "e"}


def possessive(owner: str, gender: str, case: str = "akk") -> str:
    stem = POSS_STEM[owner]
    end = (AKK_END if case == "akk" else NOM_END)[gender]
    if end and stem == "euer":
        stem = "eur"
    return stem + end


MODAL = {
    "können": ["kann", "kannst", "kann", "können", "könnt", "können"],
    "müssen": ["muss", "musst", "muss", "müssen", "müsst", "müssen"],
}

PERSON_IDX = {
    "ich": 0, "du": 1, "er": 2, "sie_f": 2, "es": 2, "wir": 3, "ihr": 4, "sie_pl": 5, "Sie": 5,
}

PERSON_LIST = [
    ("ich", "ich", "Tôi"),
    ("du", "du", "Bạn"),
    ("er", "er", "Anh ấy"),
    ("sie_f", "sie", "Cô ấy"),
    ("es", "es", "Nó"),
    ("wir", "wir", "Chúng tôi"),
    ("ihr", "ihr", "Các bạn"),
    ("sie_pl", "sie (họ)", "Họ"),
    ("Sie", "Sie", "Ngài"),
]

# Appendix A5: 14 động từ
VERBS_6 = {
    "können": ("có thể, biết (làm gì)", ["kann", "kannst", "kann", "können", "könnt", "können"]),
    "müssen": ("phải", ["muss", "musst", "muss", "müssen", "müsst", "müssen"]),
    "sprechen": ("nói", ["spreche", "sprichst", "spricht", "sprechen", "sprecht", "sprechen"]),
    "kochen": ("nấu ăn", ["koche", "kochst", "kocht", "kochen", "kocht", "kochen"]),
    "arbeiten": ("làm việc", ["arbeite", "arbeitest", "arbeitet", "arbeiten", "arbeitet", "arbeiten"]),
    "kosten": ("có giá, tốn", ["koste", "kostest", "kostet", "kosten", "kostet", "kosten"]),
    "funktionieren": ("hoạt động, chạy tốt", ["funktioniere", "funktionierst", "funktioniert", "funktionieren", "funktioniert", "funktionieren"]),
    "brauchen": ("cần", ["brauche", "brauchst", "braucht", "brauchen", "braucht", "brauchen"]),
    "essen": ("ăn", ["esse", "isst", "isst", "essen", "esst", "essen"]),
    "hängen": ("treo", ["hänge", "hängst", "hängt", "hängen", "hängt", "hängen"]),
    "stehen": ("đứng", ["stehe", "stehst", "steht", "stehen", "steht", "stehen"]),
    "liegen": ("nằm", ["liege", "liegst", "liegt", "liegen", "liegt", "liegen"]),
    "feiern": ("ăn mừng, tổ chức", ["feiere", "feierst", "feiert", "feiern", "feiert", "feiern"]),
    "kaufen": ("mua", ["kaufe", "kaufst", "kauft", "kaufen", "kauft", "kaufen"]),
    # Common auxiliary verbs used in E1/E5/examples
    "haben": ("có", ["habe", "hast", "hat", "haben", "habt", "haben"]),
    "suchen": ("tìm kiếm", ["suche", "suchst", "sucht", "suchen", "sucht", "suchen"]),
    "besuchen": ("thăm", ["besuche", "besuchst", "besucht", "besuchen", "besucht", "besuchen"]),
    "lesen": ("đọc", ["lese", "liest", "liest", "lesen", "lest", "lesen"]),
    "finden": ("thấy", ["finde", "findest", "findet", "finden", "findet", "finden"]),
}

# Appendix A6: Số đếm
ONES = [
    "null", "ein", "zwei", "drei", "vier", "fünf", "sechs", "sieben", "acht", "neun", "zehn",
    "elf", "zwölf", "dreizehn", "vierzehn", "fünfzehn", "sechzehn", "siebzehn", "achtzehn", "neunzehn",
]
TENS = {
    20: "zwanzig", 30: "dreißig", 40: "vierzig", 50: "fünfzig",
    60: "sechzig", 70: "siebzig", 80: "achtzig", 90: "neunzig",
}


def below100(n: int, final: bool = False) -> str:
    if n < 20:
        return "eins" if (n == 1 and final) else ONES[n]
    t, u = n // 10 * 10, n % 10
    return TENS[t] if u == 0 else ("ein" if u == 1 else ONES[u]) + "und" + TENS[t]


def below1000(n: int, final: bool = False) -> str:
    h, r = divmod(n, 100)
    s = ""
    if h:
        s += ("ein" if h == 1 else ONES[h]) + "hundert"
    if r:
        s += below100(r, final)
    return s


def cardinal(n: int, before_noun: bool = False) -> str:
    if n == 0:
        return "null"
    th, r = divmod(n, 1000)
    s = ""
    if th:
        s += ("ein" if th == 1 else below1000(th)) + "tausend"
    if r:
        s += below1000(r, True)
    if before_noun and s.endswith("eins"):
        s = s[:-1]
    return s


def price_words(euro: int, cent: int = 0) -> str:
    s = cardinal(euro, True) + " Euro"
    return s + (" " + cardinal(cent) if cent else "")


def format_de_number(n: int) -> str:
    return f"{n:,}".replace(",", ".")


def cardinal_accepted_variants(n: int, with_euro: bool = False) -> list[str]:
    base = cardinal(n, before_noun=with_euro)
    cands = [base]
    if base.startswith("einhundert"):
        cands.append(base[len("ein"):])
    if base.startswith("eintausend"):
        cands.append(base[len("ein"):])
    # Giá tiền 1100..1999: cho phép dạng zwölfhundert...
    if with_euro and 1100 <= n <= 1999:
        h, r = divmod(n, 100)
        alt_h = below100(h) + "hundert" + (below100(r, True) if r else "")
        if alt_h not in cands:
            cands.append(alt_h)
    out: list[str] = []
    if with_euro:
        for c in cands:
            out.append(f"{c} Euro")
            out.append(c)
    else:
        out.extend(cands)
    return list(dict.fromkeys(out))


# Appendix A7: Số thứ tự
IRR_ORD = {1: "erste", 3: "dritte", 7: "siebte", 8: "achte"}


def ordinal(n: int, ending: str = "e") -> str:
    stem = IRR_ORD[n] if n in IRR_ORD else (cardinal(n) + "te" if n < 20 else cardinal(n) + "ste")
    return stem[:-1] + ending


# Appendix A8: Năm và ngày tháng
MONTHS = [
    "Januar", "Februar", "März", "April", "Mai", "Juni",
    "Juli", "August", "September", "Oktober", "November", "Dezember",
]


def year_words(y: int) -> str:
    if 1100 <= y <= 1999:
        h, r = divmod(y, 100)
        return below100(h) + "hundert" + (below100(r, True) if r else "")
    return cardinal(y)


def date_words(d: int, m: int, y: int | None = None, month_as_ordinal: bool = False) -> str:
    mon = ordinal(m, "en").capitalize() if month_as_ordinal else MONTHS[m - 1]
    s = f"{ordinal(d, 'en')} {mon}"
    return s + (" " + year_words(y) if y else "")


def date_nom_words(d: int, m: int) -> str:
    return f"{ordinal(d, 'e')} {MONTHS[m - 1]}"


def days_in_month(m: int, y: int = 2000) -> int:
    if m == 2:
        leap = (y % 4 == 0 and (y % 100 != 0 or y % 400 == 0))
        return 29 if leap else 28
    if m in (4, 6, 9, 11):
        return 30
    return 31


# =============================================================================
# 2. DANH MỤC 40 DANH TỪ LEXIKON BÀI 15 + A1 NOUN_POOL + A9 + A10 + GEBÄUDEPLAN
# =============================================================================

# Format: (word, article, plural, meaning_vi, example_de, example_vi)
VOCABS_40: list[tuple[str, str, str, str, str, str]] = [
    # Chủ đề A (1–20)
    ("Erdgeschoss", "das", "die Erdgeschosse", "tầng trệt", "Der Eingang liegt im Erdgeschoss.", "Lối vào nằm ở tầng trệt."),
    ("Etage", "die", "die Etagen", "tầng (từ tầng 2 VN trở lên)", "Das Büro liegt in der ersten Etage.", "Văn phòng nằm ở tầng một (tầng 2 theo cách đếm VN)."),
    ("Eingang", "der", "die Eingänge", "lối vào", "Der Eingang ist links.", "Lối vào ở bên trái."),
    ("Ausgang", "der", "die Ausgänge", "lối ra", "Der Ausgang ist rechts.", "Lối ra ở bên phải."),
    ("Toilette", "die", "die Toiletten", "nhà vệ sinh", "Wo ist die Toilette?", "Nhà vệ sinh ở đâu?"),
    ("Bibliothek", "die", "die Bibliotheken", "thư viện", "Die Bibliothek ist sehr groß.", "Thư viện rất rộng."),
    ("Lesesaal", "der", "die Lesesäle", "phòng đọc", "Der Lesesaal liegt rechts.", "Phòng đọc nằm bên phải."),
    ("Garderobe", "die", "die Garderoben", "chỗ gửi / treo áo khoác", "Meine Jacke hängt an der Garderobe.", "Áo khoác của tôi treo ở chỗ treo áo."),
    ("Post", "die", "nur Sg.", "bưu điện", "Die Post liegt in der vierten Etage.", "Bưu điện nằm ở tầng bốn."),
    ("Café", "das", "die Cafés", "quán cà phê", "Wir trinken Kaffee im Café.", "Chúng tôi uống cà phê trong quán cà phê."),
    ("Büro", "das", "die Büros", "văn phòng", "Mein Büro ist klein.", "Văn phòng của tôi nhỏ."),
    ("Fernseher", "der", "die Fernseher", "ti vi", "Unser Fernseher ist neu.", "Ti vi của chúng tôi còn mới."),
    ("Wand", "die", "die Wände", "bức tường", "Das Foto hängt an der Wand.", "Bức ảnh treo trên tường."),
    ("Fenster", "das", "die Fenster", "cửa sổ", "Der Tisch steht am Fenster.", "Cái bàn đứng cạnh cửa sổ."),
    ("Boden", "der", "die Böden", "sàn nhà, mặt đất", "Die Flasche liegt auf dem Boden.", "Cái chai nằm trên sàn."),
    ("Flasche", "die", "die Flaschen", "cái chai", "Der Wein ist in der Flasche.", "Rượu vang ở trong chai."),
    ("Wein", "der", "die Weine", "rượu vang", "Wir trinken heute Wein.", "Hôm nay chúng tôi uống rượu vang."),
    ("Becher", "der", "die Becher", "cái cốc (không quai)", "Der Becher steht neben dem Glas.", "Cái cốc đứng cạnh cái ly."),
    ("Glas", "das", "die Gläser", "cái ly thủy tinh", "Das Glas steht neben der Flasche.", "Cái ly đứng cạnh cái chai."),
    ("Aufzug", "der", "die Aufzüge", "thang máy", "Der Aufzug ist links.", "Thang máy ở bên trái."),
    # Chủ đề B (21–40)
    ("Geburtstag", "der", "die Geburtstage", "sinh nhật, ngày sinh", "Mein Geburtstag ist am dritten März.", "Sinh nhật tôi vào ngày 3 tháng 3."),
    ("Datum", "das", "die Daten", "ngày tháng", "Wie ist das Datum heute?", "Hôm nay là ngày bao nhiêu?"),
    ("Jahr", "das", "die Jahre", "năm", "Ein Jahr hat zwölf Monate.", "Một năm có mười hai tháng."),
    ("Monat", "der", "die Monate", "tháng", "Der Dezember ist der zwölfte Monat.", "Tháng Mười hai là tháng thứ mười hai."),
    ("Woche", "die", "die Wochen", "tuần", "Eine Woche hat sieben Tage.", "Một tuần có bảy ngày."),
    ("Tag", "der", "die Tage", "ngày", "Der erste Tag im Jahr ist der erste Januar.", "Ngày đầu tiên của năm là mùng 1 tháng 1."),
    ("Wochenende", "das", "die Wochenenden", "cuối tuần", "Am Wochenende muss ich nicht arbeiten.", "Cuối tuần tôi không phải làm việc."),
    ("Sprache", "die", "die Sprachen", "ngôn ngữ", "Mein Lehrer spricht vier Sprachen.", "Thầy giáo tôi nói bốn ngôn ngữ."),
    ("Lehrer", "der", "die Lehrer", "thầy giáo", "Unser Lehrer kommt um acht Uhr.", "Thầy giáo của chúng tôi đến lúc tám giờ."),
    ("Lehrerin", "die", "die Lehrerinnen", "cô giáo", "Meine Tochter ist Lehrerin.", "Con gái tôi là giáo viên."),
    ("Telefon", "das", "die Telefone", "điện thoại bàn / cuộc gọi", "Am Telefon muss ich freundlich sein.", "Khi nghe điện thoại tôi phải thân thiện."),
    ("Reis", "der", "nur Sg.", "cơm, gạo", "Meine Tochter kocht gern Reis.", "Con gái tôi thích nấu cơm."),
    ("Tochter", "die", "die Töchter", "con gái", "Unsere Tochter ist zehn Jahre alt.", "Con gái chúng tôi mười tuổi."),
    ("Sohn", "der", "die Söhne", "con trai", "Mein Sohn ist am vierten Juli geboren.", "Con trai tôi sinh ngày 4 tháng 7."),
    ("Onkel", "der", "die Onkel", "chú / bác / cậu", "Mein Onkel wohnt in Hamburg.", "Chú tôi sống ở Hamburg."),
    ("Preis", "der", "die Preise", "giá", "Der Preis ist sehr gut.", "Giá rất tốt."),
    ("Euro", "der", "die Euro", "đồng euro", "Das Buch kostet zwanzig Euro.", "Quyển sách giá hai mươi euro."),
    ("Zahl", "die", "die Zahlen", "con số", "Ich lerne die Zahlen von eins bis hundert.", "Tôi học các con số từ một đến một trăm."),
    ("Nummer", "die", "die Nummern", "số (thứ tự, số phòng)", "Welche Nummer hat dein Zimmer?", "Phòng của bạn số mấy?"),
    ("Kind", "das", "die Kinder", "đứa trẻ", "Das Kind hat ein Fahrrad.", "Đứa trẻ có một chiếc xe đạp."),
]

# A1 NOUN_POOL đầy đủ (Lexikon 40 + danh từ mở rộng A1 dùng cho Engine E1-E8 & kiểm thử)
# key -> {"word", "article", "gender", "plural", "meaning_vi", "meaning_pl_vi"}
NOUN_POOL: dict[str, dict[str, str]] = {}

for _w, _art, _pl, _vi, _, _ in VOCABS_40:
    _g = "m" if _art == "der" else ("f" if _art == "die" else "n")
    NOUN_POOL[_w] = {
        "word": _w,
        "article": _art,
        "gender": _g,
        "plural": _pl,
        "meaning_vi": _vi,
    }

EXTRA_POOL_ITEMS = [
    ("Hund", "der", "m", "die Hunde", "con chó"),
    ("Katze", "die", "f", "die Katzen", "con mèo"),
    ("Bruder", "der", "m", "die Brüder", "anh / em trai"),
    ("Schwester", "die", "f", "die Schwestern", "chị / em gái"),
    ("Oma", "die", "f", "die Omas", "bà"),
    ("Opa", "der", "m", "die Opas", "ông"),
    ("Mutter", "die", "f", "die Mütter", "mẹ"),
    ("Vater", "der", "m", "die Väter", "bố"),
    ("Mann", "der", "m", "die Männer", "chồng / người đàn ông"),
    ("Chef", "der", "m", "die Chefs", "sếp"),
    ("Handy", "das", "n", "die Handys", "điện thoại di động"),
    ("Sofa", "das", "n", "die Sofas", "ghế sofa"),
    ("Tür", "die", "f", "die Türen", "cánh cửa"),
    ("Tisch", "der", "m", "die Tische", "cái bàn"),
    ("Stuhl", "der", "m", "die Stühle", "cái ghế"),
    ("Schrank", "der", "m", "die Schränke", "cái tủ"),
    ("Computer", "der", "m", "die Computer", "máy tính"),
    ("Kuli", "der", "m", "die Kulis", "bút bi"),
    ("Heft", "das", "n", "die Hefte", "quyển vở"),
    ("Buch", "das", "n", "die Bücher", "quyển sách"),
    ("Bild", "das", "n", "die Bilder", "bức tranh"),
    ("Foto", "das", "n", "die Fotos", "bức ảnh"),
    ("Lampe", "die", "f", "die Lampen", "cái đèn"),
    ("Zeitung", "die", "f", "die Zeitungen", "tờ báo"),
    ("Tasche", "die", "f", "die Taschen", "cái túi"),
    ("Rucksack", "der", "m", "die Rucksäcke", "cái ba lô"),
    ("Auto", "das", "n", "die Autos", "ô tô"),
    ("Fahrrad", "das", "n", "die Fahrräder", "xe đạp"),
    ("Garten", "der", "m", "die Gärten", "khu vườn"),
    ("Haus", "das", "n", "die Häuser", "ngôi nhà"),
    ("Fensterbrett", "das", "n", "die Fensterbretter", "bệ cửa sổ"),
    ("Kuchen", "der", "m", "die Kuchen", "cái bánh ngọt"),
    ("Apfel", "der", "m", "die Äpfel", "quả táo"),
    ("Suppe", "die", "f", "die Suppen", "món súp"),
    ("Käse", "der", "m", "nur Sg.", "phô mai"),
    ("Brot", "das", "n", "die Brote", "bánh mì"),
    ("Regenschirm", "der", "m", "die Regenschirme", "cái ô / dù"),
    ("Bett", "das", "n", "die Betten", "cái giường"),
    ("Museum", "das", "n", "die Museen", "viện bảo tàng"),
    ("Brief", "der", "m", "die Briefe", "bức thư"),
    ("Jacke", "die", "f", "die Jacken", "áo khoác"),
    ("Küche", "die", "f", "die Küchen", "nhà bếp"),
    ("Wohnung", "die", "f", "die Wohnungen", "căn hộ"),
    ("Stadt", "die", "f", "die Städte", "thành phố"),
    ("Zeit", "die", "f", "nur Sg.", "thời gian"),
    ("Hunger", "der", "m", "nur Sg.", "cơn đói"),
    ("Geschwister", "die", "pl", "die Geschwister", "anh chị em"),
    ("Eltern", "die", "pl", "die Eltern", "bố mẹ"),
    ("Kinder", "die", "pl", "die Kinder", "những đứa trẻ"),
    ("Töchter", "die", "pl", "die Töchter", "những người con gái"),
    ("Sprachen", "die", "pl", "die Sprachen", "những ngôn ngữ"),
    ("Taschen", "die", "pl", "die Taschen", "những cái túi"),
]
for _w, _art, _g, _pl, _vi in EXTRA_POOL_ITEMS:
    NOUN_POOL[_w] = {
        "word": _w,
        "article": _art,
        "gender": _g,
        "plural": _pl,
        "meaning_vi": _vi,
    }

# Appendix A9: VERB_NOUN_PAIRS
VERB_NOUN_PAIRS: dict[str, dict[str, Any]] = {
    "haben": {
        "meaning_vi": "có",
        "nouns": ["Garten", "Auto", "Fahrrad", "Computer", "Hund", "Katze", "Bruder", "Schwester", "Handy", "Fernseher", "Sofa"],
    },
    "brauchen": {
        "meaning_vi": "cần",
        "nouns": ["Regenschirm", "Heft", "Kuli", "Tasche", "Schrank", "Bett", "Computer", "Stuhl", "Lampe", "Rucksack", "Handy"],
    },
    "kaufen": {
        "meaning_vi": "mua",
        "nouns": ["Haus", "Fahrrad", "Auto", "Tisch", "Stuhl", "Lampe", "Rucksack", "Tasche", "Computer", "Fernseher", "Sofa", "Kuchen"],
    },
    "suchen": {
        "meaning_vi": "tìm",
        "nouns": ["Bild", "Lampe", "Stuhl", "Tasche", "Rucksack", "Kuli", "Heft", "Handy"],
    },
    "besuchen": {
        "meaning_vi": "thăm",
        "nouns": ["Museum", "Oma", "Opa", "Onkel", "Bruder", "Schwester"],
    },
    "essen": {
        "meaning_vi": "ăn",
        "nouns": ["Apfel", "Suppe", "Kuchen", "Käse", "Brot", "Reis"],
    },
    "kochen": {
        "meaning_vi": "nấu",
        "nouns": ["Reis", "Suppe"],
    },
    "lesen": {
        "meaning_vi": "đọc",
        "nouns": ["Buch", "Zeitung", "Brief", "Heft"],
    },
}

# Appendix A10: POS_OBJECTS — vật + động từ vị trí + giới từ hợp lý
PREP_VI = {
    "in": "trong",
    "auf": "trên",
    "an": "sát / trên",
    "über": "phía trên",
    "unter": "dưới",
    "vor": "trước",
    "hinter": "phía sau",
    "neben": "bên cạnh",
    "zwischen": "giữa",
}

POS_RELATIONS: list[dict[str, Any]] = [
    # lying objects
    {"obj": "Buch", "verb": "liegt", "alts": [], "prep": "auf", "ground": "Tisch"},
    {"obj": "Buch", "verb": "liegt", "alts": [], "prep": "auf", "ground": "Sofa"},
    {"obj": "Buch", "verb": "liegt", "alts": [], "prep": "unter", "ground": "Heft"},
    {"obj": "Buch", "verb": "liegt", "alts": [], "prep": "unter", "ground": "Stuhl"},
    {"obj": "Zeitung", "verb": "liegt", "alts": [], "prep": "auf", "ground": "Sofa"},
    {"obj": "Zeitung", "verb": "liegt", "alts": [], "prep": "in", "ground": "Tasche"},
    {"obj": "Handy", "verb": "liegt", "alts": [], "prep": "auf", "ground": "Tisch"},
    {"obj": "Handy", "verb": "liegt", "alts": [], "prep": "unter", "ground": "Sofa"},
    {"obj": "Handy", "verb": "liegt", "alts": [], "prep": "neben", "ground": "Computer"},
    {"obj": "Kuli", "verb": "liegt", "alts": [], "prep": "auf", "ground": "Heft"},
    {"obj": "Kuli", "verb": "liegt", "alts": [], "prep": "in", "ground": "Tasche"},
    {"obj": "Brief", "verb": "liegt", "alts": [], "prep": "auf", "ground": "Tisch"},
    {"obj": "Heft", "verb": "liegt", "alts": [], "prep": "unter", "ground": "Buch"},
    # standing containers / furniture
    {"obj": "Becher", "verb": "steht", "alts": [], "prep": "auf", "ground": "Tisch"},
    {"obj": "Becher", "verb": "steht", "alts": [], "prep": "neben", "ground": "Glas"},
    {"obj": "Glas", "verb": "steht", "alts": [], "prep": "auf", "ground": "Fensterbrett"},
    {"obj": "Glas", "verb": "steht", "alts": [], "prep": "neben", "ground": "Flasche"},
    {"obj": "Flasche", "verb": "steht", "alts": ["liegt"], "prep": "auf", "ground": "Boden"},
    {"obj": "Flasche", "verb": "steht", "alts": ["liegt"], "prep": "neben", "ground": "Computer"},
    {"obj": "Flasche", "verb": "steht", "alts": ["liegt"], "prep": "hinter", "ground": "Glas"},
    {"obj": "Stuhl", "verb": "steht", "alts": [], "prep": "neben", "ground": "Schrank"},
    {"obj": "Tisch", "verb": "steht", "alts": [], "prep": "vor", "ground": "Fenster"},
    {"obj": "Tisch", "verb": "steht", "alts": [], "prep": "an", "ground": "Fenster"},
    {"obj": "Schrank", "verb": "steht", "alts": [], "prep": "an", "ground": "Wand"},
    {"obj": "Sofa", "verb": "steht", "alts": [], "prep": "vor", "ground": "Wand"},
    # hanging objects
    {"obj": "Bild", "verb": "hängt", "alts": [], "prep": "an", "ground": "Wand"},
    {"obj": "Foto", "verb": "hängt", "alts": [], "prep": "an", "ground": "Tür"},
    {"obj": "Fernseher", "verb": "hängt", "alts": [], "prep": "an", "ground": "Wand"},
    {"obj": "Lampe", "verb": "hängt", "alts": [], "prep": "über", "ground": "Tisch"},
    {"obj": "Lampe", "verb": "hängt", "alts": [], "prep": "über", "ground": "Sofa"},
    {"obj": "Jacke", "verb": "hängt", "alts": [], "prep": "an", "ground": "Garderobe"},
    # animals
    {"obj": "Katze", "verb": "liegt", "alts": ["steht"], "prep": "auf", "ground": "Sofa"},
    {"obj": "Katze", "verb": "liegt", "alts": ["steht"], "prep": "unter", "ground": "Tisch"},
    {"obj": "Hund", "verb": "liegt", "alts": ["steht"], "prep": "vor", "ground": "Tür"},
    {"obj": "Hund", "verb": "liegt", "alts": ["steht"], "prep": "hinter", "ground": "Tür"},
    # liquid
    {"obj": "Wein", "verb": "ist", "alts": [], "prep": "in", "ground": "Flasche"},
]

# Bảng 6.1: GEBÄUDEPLAN (5 tầng × 2 phía)
GEBAEUDE_PLAN: list[dict[str, Any]] = [
    {"floor": 0, "floor_label_de": "das Erdgeschoss", "floor_vi": "tầng trệt", "side": "links", "side_vi": "bên trái", "room": "der Eingang", "room_vi": "lối vào"},
    {"floor": 0, "floor_label_de": "das Erdgeschoss", "floor_vi": "tầng trệt", "side": "rechts", "side_vi": "bên phải", "room": "der Ausgang", "room_vi": "lối ra"},
    {"floor": 1, "floor_label_de": "erste Etage", "floor_vi": "tầng 1 (1. Etage)", "side": "links", "side_vi": "bên trái", "room": "das Büro", "room_vi": "văn phòng"},
    {"floor": 1, "floor_label_de": "erste Etage", "floor_vi": "tầng 1 (1. Etage)", "side": "rechts", "side_vi": "bên phải", "room": "die Toilette", "room_vi": "nhà vệ sinh"},
    {"floor": 2, "floor_label_de": "zweite Etage", "floor_vi": "tầng 2 (2. Etage)", "side": "links", "side_vi": "bên trái", "room": "die Bibliothek", "room_vi": "thư viện"},
    {"floor": 2, "floor_label_de": "zweite Etage", "floor_vi": "tầng 2 (2. Etage)", "side": "rechts", "side_vi": "bên phải", "room": "der Lesesaal", "room_vi": "phòng đọc"},
    {"floor": 3, "floor_label_de": "dritte Etage", "floor_vi": "tầng 3 (3. Etage)", "side": "links", "side_vi": "bên trái", "room": "die Garderobe", "room_vi": "chỗ treo áo"},
    {"floor": 3, "floor_label_de": "dritte Etage", "floor_vi": "tầng 3 (3. Etage)", "side": "rechts", "side_vi": "bên phải", "room": "die Zeitung", "room_vi": "quầy báo"},
    {"floor": 4, "floor_label_de": "vierte Etage", "floor_vi": "tầng 4 (4. Etage)", "side": "links", "side_vi": "bên trái", "room": "die Post", "room_vi": "bưu điện"},
    {"floor": 4, "floor_label_de": "vierte Etage", "floor_vi": "tầng 4 (4. Etage)", "side": "rechts", "side_vi": "bên phải", "room": "das Café", "room_vi": "quán cà phê"},
]


def building_phrase(floor: int, side: str | None = None, capital_in: bool = False) -> str:
    prefix = "Im" if capital_in else "im"
    prefix_e = "In der" if capital_in else "in der"
    if floor == 0:
        base = f"{prefix} Erdgeschoss"
    else:
        base = f"{prefix_e} {ordinal(floor, 'en')} Etage"
    return f"{base} {side}" if side else base


# Phân bổ chuẩn 18 dạng = 150 câu
TYPE_COUNTS: list[tuple[str, int]] = [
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


def norm_key(text: str) -> str:
    s = str(text or "").strip().lower()
    s = re.sub(r"^câu\s+\d+\s*:\s*", "", s)
    s = re.sub(r"[„“\"'.,!?;:\s]+", " ", s).strip()
    return s


def _make_ex(
    q_num: int,
    ex_type: str,
    question: str,
    options: list[str] | None,
    correct_answer: str,
    explanation: str,
    extra_data: dict[str, Any],
    exp_reward: int = 15,
) -> dict[str, Any]:
    return {
        "id": q_num,
        "exercise_type": ex_type,
        "question": f"Câu {q_num}: {question}",
        "options": options,
        "options_json": json.dumps(options, ensure_ascii=False) if options else None,
        "correct_answer": correct_answer,
        "explanation": explanation,
        "exp_reward": exp_reward,
        "extra_data": extra_data,
        "extra_data_json": json.dumps(extra_data, ensure_ascii=False),
    }


def _dative_prep_phrase(prep: str, ground_word: str) -> tuple[str, list[str], str]:
    info = NOUN_POOL[ground_word]
    g = info["gender"]
    dat_art = ART["def"][g][2]
    full = f"{prep} {dat_art} {ground_word}"
    accepted = [full]
    if (prep, dat_art) in CONTRACT:
        c_full = f"{CONTRACT[(prep, dat_art)]} {ground_word}"
        accepted.insert(0, c_full)
        return c_full, accepted, dat_art
    return full, accepted, dat_art


def _cap_first(s: str) -> str:
    return s[0].upper() + s[1:] if s else s


# =============================================================================
# 3. BỘ SINH ĐỀ NGẪU NHIÊN VÔ HẠN (E1-E8) — 150 CÂU / BỘ
# =============================================================================

READING_PASSAGES_RANDOM = [
    {
        "title": "Steckbrief: Minh",
        "text": "Minh ist am vierzehnten Juli zweitausendzwei geboren. Er wohnt in der dritten Etage. Er hat keinen Hund, aber er hat eine Katze. Minh kann drei Sprachen sprechen: Vietnamesisch, Deutsch und Englisch. Am Sonntag muss er nicht arbeiten.",
        "vi": "Minh sinh ngày 14 tháng 7 năm 2002. Anh ấy sống ở tầng ba (3.). Anh ấy không có chó nhưng có một con mèo. Minh nói được ba ngôn ngữ: tiếng Việt, tiếng Đức và tiếng Anh. Chủ nhật anh ấy không phải làm việc.",
        "statements": [
            ("Minh ist am vierzehnten Juli geboren.", "Richtig", "Minh sinh ngày 14 tháng 7.", "Đoạn văn nói *Minh ist am vierzehnten Juli zweitausendzwei geboren.* → **Richtig**."),
            ("Minh hat einen Hund.", "Falsch", "Minh có một con chó.", "Đoạn văn nói *Er hat keinen Hund* → **Falsch**."),
            ("Minh kann drei Sprachen sprechen.", "Richtig", "Minh nói được ba ngôn ngữ.", "Minh nói được tiếng Việt, Đức, Anh → **Richtig**."),
        ],
    },
    {
        "title": "Das Kulturhaus",
        "text": "Das Haus hat ein Erdgeschoss und drei Etagen. Im Erdgeschoss ist der Eingang links und das Café rechts. In der ersten Etage links liegt das Büro und rechts liegt die Garderobe. In der zweiten Etage links liegt die Bibliothek.",
        "vi": "Tòa nhà có một tầng trệt và ba tầng. Ở tầng trệt, lối vào bên trái và quán cà phê bên phải. Tầng một (1.) bên trái là văn phòng và bên phải là chỗ treo áo. Tầng hai (2.) bên trái là thư viện.",
        "statements": [
            ("Das Café ist im Erdgeschoss rechts.", "Richtig", "Quán cà phê ở tầng trệt bên phải.", "*Im Erdgeschoss ist der Eingang links und das Café rechts.* → **Richtig**."),
            ("Die Garderobe liegt in der zweiten Etage.", "Falsch", "Chỗ treo áo nằm ở tầng hai (2.).", "Chỗ treo áo nằm ở *der ersten Etage rechts* → **Falsch**."),
            ("Die Bibliothek liegt in der zweiten Etage links.", "Richtig", "Thư viện nằm ở tầng hai (2.) bên trái.", "*In der zweiten Etage links liegt die Bibliothek.* → **Richtig**."),
        ],
    },
    {
        "title": "Familie Weber",
        "text": "Herr Weber ist am einundzwanzigsten Mai neunzehnhundertachtzig geboren. Seine Frau kann sehr gut kochen. Ihre Tochter Lena lernt Deutsch und muss am Montag um sieben Uhr aufstehen. Das Familienauto steht vor dem Haus.",
        "vi": "Ông Weber sinh ngày 21 tháng 5 năm 1980. Vợ ông nấu ăn rất giỏi. Con gái họ là Lena học tiếng Đức và thứ Hai phải dậy lúc bảy giờ. Xe ô tô gia đình đỗ trước nhà.",
        "statements": [
            ("Herr Weber ist am einundzwanzigsten Mai geboren.", "Richtig", "Ông Weber sinh ngày 21 tháng 5.", "*Herr Weber ist am einundzwanzigsten Mai neunzehnhundertachtzig geboren.* → **Richtig**."),
            ("Lena muss am Montag um acht Uhr aufstehen.", "Falsch", "Thứ Hai Lena phải dậy lúc tám giờ.", "Lena phải dậy lúc *sieben Uhr* → **Falsch**."),
            ("Das Auto steht vor dem Haus.", "Richtig", "Ô tô đỗ trước nhà.", "*Das Familienauto steht vor dem Haus.* → **Richtig**."),
        ],
    },
]

MODAL_INF_POOL = [
    ("arbeiten", "làm việc", "am Wochenende", "vào cuối tuần"),
    ("früh aufstehen", "dậy sớm", "am Montag", "vào thứ Hai"),
    ("Deutsch lernen", "học tiếng Đức", "heute", "hôm nay"),
    ("Reis kochen", "nấu cơm", "am Abend", "vào buổi tối"),
    ("eine Zeitung lesen", "đọc một tờ báo", "morgen", "ngày mai"),
    ("drei Sprachen sprechen", "nói ba ngôn ngữ", "", ""),
    ("eine Lampe kaufen", "mua một cái đèn", "heute", "hôm nay"),
]

# Candidates for fixed-sentence E1/E5 that remain clean and unambiguous
CASE_METADATA_TEMPLATES: list[tuple[str, str, str, str, str]] = [
    # (sentence, target_phrase, case_full, reason_vi, translation_vi)
    ("Der Schüler braucht ein Heft.", "Der Schüler", "Nominativ", "`Wer braucht?` → chủ ngữ = **Nominativ**.", "Học sinh nam cần một quyển vở."),
    ("Der Schüler braucht ein Heft.", "ein Heft", "Akkusativ", "`Was braucht der Schüler?` → tân ngữ = **Akkusativ**.", "Học sinh nam cần một quyển vở."),
    ("Das Heft liegt auf dem Tisch.", "dem Tisch", "Dativ", "Sau giới từ vị trí `auf` (`Wo?`) = **Dativ**.", "Quyển vở nằm trên bàn."),
    ("Meine Oma besucht meinen Onkel.", "Meine Oma", "Nominativ", "`Wer besucht?` → chủ ngữ = **Nominativ**.", "Bà tôi thăm chú của tôi."),
    ("Meine Oma besucht meinen Onkel.", "meinen Onkel", "Akkusativ", "`Wen besucht meine Oma?` → tân ngữ giống đực `-en` = **Akkusativ**.", "Bà tôi thăm chú của tôi."),
    ("Mein Onkel wohnt in der Stadt.", "der Stadt", "Dativ", "Sau giới từ vị trí `in` (`Wo?`) = **Dativ**.", "Chú tôi sống ở trong thành phố."),
    ("Wir kaufen einen Schrank.", "Wir", "Nominativ", "`Wer kauft?` → chủ ngữ = **Nominativ**.", "Chúng tôi mua một cái tủ."),
    ("Wir kaufen einen Schrank.", "einen Schrank", "Akkusativ", "`Was kaufen wir?` → tân ngữ = **Akkusativ**.", "Chúng tôi mua một cái tủ."),
    ("Der Schrank steht an der Wand.", "der Wand", "Dativ", "Sau `an` (`Wo?`) → `die Wand` = **Dativ**.", "Cái tủ đứng sát bức tường."),
    ("Die Lampe hängt über dem Sofa.", "Die Lampe", "Nominativ", "`Was hängt?` → chủ ngữ = **Nominativ**.", "Cái đèn treo phía trên ghế sofa."),
    ("Die Lampe hängt über dem Sofa.", "dem Sofa", "Dativ", "Sau `über` (`Wo?`) → `das Sofa` = **Dativ**.", "Cái đèn treo phía trên ghế sofa."),
    ("Der Lehrer sucht seinen Kuli.", "seinen Kuli", "Akkusativ", "`Was sucht der Lehrer?` → tân ngữ giống đực = **Akkusativ**.", "Thầy giáo tìm bút bi của mình."),
    ("Das Glas steht neben der Flasche.", "Das Glas", "Nominativ", "`Was steht?` → chủ ngữ = **Nominativ**.", "Cái ly đứng cạnh cái chai."),
    ("Das Glas steht neben der Flasche.", "der Flasche", "Dativ", "Sau `neben` (`Wo?`) → `die Flasche` = **Dativ**.", "Cái ly đứng cạnh cái chai."),
    ("Sie liest die Zeitung.", "die Zeitung", "Akkusativ", "`Was liest sie?` → tân ngữ = **Akkusativ**.", "Cô ấy đọc tờ báo."),
    ("Das Bild hängt über dem Bett.", "dem Bett", "Dativ", "Sau `über` (`Wo?`) → `das Bett` = **Dativ**.", "Bức tranh treo phía trên giường."),
    ("Unser Vater kocht eine Suppe.", "eine Suppe", "Akkusativ", "`Was kocht unser Vater?` → tân ngữ = **Akkusativ**.", "Bố chúng tôi nấu một món súp."),
    ("Unser Vater kocht eine Suppe.", "Unser Vater", "Nominativ", "`Wer kocht?` → chủ ngữ = **Nominativ**.", "Bố chúng tôi nấu một món súp."),
]


def _pick_random_date(rng: random.Random, y_min: int = 1955, y_max: int = 2024) -> tuple[int, int, int]:
    y = rng.randint(y_min, y_max)
    m = rng.randint(1, 12)
    d = rng.randint(1, days_in_month(m, y))
    return d, m, y


def _generate_random_question_for_type(
    rng: random.Random,
    ex_type: str,
    q_num: int,
    slot_idx: int,
    fixed_dialogs: list[dict[str, Any]],
) -> dict[str, Any]:
    # -------------------------------------------------------------------------
    # 1. trac_nghiem (E1 Akk, E2 Modal, E3 Numbers, E4 Ordinals, E5 Dativ)
    # -------------------------------------------------------------------------
    if ex_type == "trac_nghiem":
        mode = slot_idx % 5
        if mode == 0:  # E1: Artikel/Possessiv Akkusativ
            verb = rng.choice(["haben", "brauchen", "kaufen", "suchen", "besuchen"])
            noun_key = rng.choice(VERB_NOUN_PAIRS[verb]["nouns"])
            info = NOUN_POOL[noun_key]
            g = info["gender"]
            sub_kind = rng.choice(["indef", "kein", "poss"])
            owner, subj_raw, subj_vi = rng.choice(POSS_SUBJECT_META)
            v_form = VERBS_6[verb][1][PERSON_IDX[owner]]
            v_vi = VERB_NOUN_PAIRS[verb]["meaning_vi"]
            if sub_kind == "poss":
                ans = possessive(owner, g, "akk")
                stem = POSS_STEM[owner] if owner != "ihr" else "eur"
                distrs = list({possessive(owner, gg, "akk") for gg in ("m", "f", "n")} | {f"{stem}em"})
                prompt = f"Chọn mạo từ sở hữu đúng ({POSS_STEM[owner]}): „{subj_raw} {v_form} ___ {noun_key}.“"
                trans = f"{subj_vi} {v_vi} {info['meaning_vi']} {POSS_LABEL_VI[owner]}."
                exp = f"`{info['article']} {noun_key}` giống `{g}` ở Akkusativ → **{ans}** {noun_key}."
            else:
                ans = ART[sub_kind][g][1] or "keine"
                base = "ein" if sub_kind == "indef" else "kein"
                distrs = [base, f"{base}e", f"{base}en", f"{base}em"]
                prompt = f"Chọn từ đúng: „{subj_raw} {v_form} ___ {noun_key}.“"
                neg_vi = "không " if sub_kind == "kein" else ""
                art_vi = "một " if sub_kind == "indef" else ""
                trans = f"{subj_vi} {neg_vi}{v_vi} {art_vi}{info['meaning_vi']}."
                exp = f"`{info['article']} {noun_key}` ({g}), tân ngữ Akkusativ → **{ans}** {noun_key}."
            opts = [ans] + [x for x in distrs if x != ans][:3]
            while len(opts) < 4:
                for pad in ("der", "den", "dem", "die"):
                    if pad not in opts:
                        opts.append(pad)
                    if len(opts) == 4:
                        break
            rng.shuffle(opts)
            full_s = prompt.split("„")[1].rstrip("“.").replace("___", ans) + "."
            return _make_ex(q_num, ex_type, prompt, opts, ans, exp, {"translation": trans, "audio_text": full_s})

        if mode == 1:  # E2: Modal verb conjugation
            mv = rng.choice(["können", "müssen"])
            pkey, praw, pvi = rng.choice([p for p in PERSON_LIST if p[0] != "es"])
            ans = MODAL[mv][PERSON_IDX[pkey]]
            inf, inf_vi, adv, adv_vi = rng.choice(MODAL_INF_POOL)
            subj_cap = _cap_first(praw.split()[0])
            adv_part = f" {adv}" if adv else ""
            prompt = f"Chọn dạng chia đúng của `{mv}`: „{subj_cap} ___{adv_part} {inf}.“"
            mv_vi = "có thể" if mv == "können" else "phải"
            adv_vi_part = f" {adv_vi}" if adv_vi else ""
            trans = f"{pvi} {mv_vi}{adv_vi_part} {inf_vi}."
            all_forms = list(dict.fromkeys(MODAL[mv] + ["kannst", "müsst", "musst", "kannt", "könnst"]))
            distrs = [f for f in all_forms if f != ans]
            rng.shuffle(distrs)
            opts = [ans] + distrs[:3]
            rng.shuffle(opts)
            exp = f"Ngôi `{praw}` của `{mv}` là **{ans}**."
            full_s = f"{subj_cap} {ans}{adv_part} {inf}."
            return _make_ex(q_num, ex_type, prompt, opts, ans, exp, {"translation": trans, "audio_text": full_s})

        if mode == 2:  # E3: Cardinal number MC with A6 distractors
            n = rng.choice([rng.randint(21, 99), rng.randint(102, 999), rng.randint(2, 49) * 1000 + rng.choice([0, 150, 250, 500])])
            ans = cardinal(n)
            cands = set()
            if 21 <= n <= 99:
                t, u = n // 10 * 10, n % 10
                if u:
                    cands.add(f"{TENS[t]}und{ONES[u] if u != 1 else 'eins'}")
                swap_t = u * 10 if u >= 2 else 30
                if swap_t in TENS and t // 10 != swap_t // 10:
                    cands.add(cardinal(swap_t + t // 10))
                cands.add(cardinal(min(99, n + 10 if n < 90 else n - 10)))
            else:
                cands.add(cardinal(n + 100 if n < 900 else n + 1000))
                cands.add(cardinal(max(11, n - 10)))
                cands.add(cardinal(n + 200))
            distrs = [c for c in cands if c != ans]
            while len(distrs) < 3:
                d_alt = cardinal(n + rng.randint(3, 55))
                if d_alt != ans and d_alt not in distrs:
                    distrs.append(d_alt)
            opts = [ans] + distrs[:3]
            rng.shuffle(opts)
            prompt = f"Chọn cách đọc đúng của số {format_de_number(n)}:"
            exp = f"Số {format_de_number(n)} đọc là **{ans}**."
            return _make_ex(q_num, ex_type, prompt, opts, ans, exp, {"translation": f"Số {format_de_number(n)}", "audio_text": ans})

        if mode == 3:  # E4: Ordinal MC (am + -en vs Heute ist der + -e)
            d = rng.choice([1, 2, 3, 4, 5, 6, 7, 8, 12, 16, 17, 20, 21, 24, 30, 31])
            m = rng.randint(1, 12)
            mon = MONTHS[m - 1]
            is_am = (slot_idx % 2 == 0)
            if is_am:
                ans = ordinal(d, "en")
                wrong = {ordinal(d, "e"), f"{cardinal(d)}ten", f"{cardinal(d)}en", ordinal(7 if d == 17 else 17, "en")}
                prompt = f"Chọn số thứ tự đúng cho ngày {d}.: „Mein Geburtstag ist am ___ {mon}.“"
                trans = f"Sinh nhật tôi vào ngày {d} tháng {m}."
                full_s = f"Mein Geburtstag ist am {ans} {mon}."
                exp = f"Sau `am` (Dativ) thêm `-en` → am **{ans}** {mon}."
            else:
                ans = ordinal(d, "e")
                wrong = {ordinal(d, "en"), cardinal(d), f"{cardinal(d)}ste" if d < 20 else f"{cardinal(d)}te"}
                prompt = f"Chọn số thứ tự đúng cho ngày {d}.: „Heute ist der ___ {mon}.“"
                trans = f"Hôm nay là ngày {d} tháng {m}."
                full_s = f"Heute ist der {ans} {mon}."
                exp = f"Sau `der` (Nominativ) dùng đuôi `-e` → der **{ans}** {mon}."
            distrs = [w for w in wrong if w != ans]
            while len(distrs) < 3:
                distrs.append(ordinal(((d + len(distrs) + 1) % 28) + 1, "en" if not is_am else "e"))
            opts = [ans] + distrs[:3]
            rng.shuffle(opts)
            return _make_ex(q_num, ex_type, prompt, opts, ans, exp, {"translation": trans, "audio_text": full_s})

        # mode == 4: E5 Dativ-Lokal MC
        rel = rng.choice(POS_RELATIONS)
        obj, v_pos, prep, ground = rel["obj"], rel["verb"], rel["prep"], rel["ground"]
        o_info = NOUN_POOL[obj]
        g_info = NOUN_POOL[ground]
        ans_dat = ART["def"][g_info["gender"]][2]
        ans = f"{prep} {ans_dat}"
        wrong_arts = [a for a in ("dem", "der", "den", "das") if a != ans_dat]
        opts = [ans] + [f"{prep} {wa}" for wa in wrong_arts[:3]]
        rng.shuffle(opts)
        prompt = f"Chọn cụm giới từ + mạo từ đúng: „{o_info['article'].capitalize()} {obj} {v_pos} ___ {ground}.“"
        trans = f"{_cap_first(o_info['meaning_vi'])} ở {PREP_VI[prep]} {g_info['meaning_vi']}."
        full_s = f"{o_info['article'].capitalize()} {obj} {v_pos} {ans} {ground}."
        exp = f"`{g_info['article']} {ground}` ({g_info['gender']}), đứng sau `{prep}` (`Wo?`) → Dativ → **{ans}** {ground}."
        return _make_ex(q_num, ex_type, prompt, opts, ans, exp, {"translation": trans, "audio_text": full_s})

    # -------------------------------------------------------------------------
    # 2. dien_khuyet
    # -------------------------------------------------------------------------
    if ex_type == "dien_khuyet":
        mode = slot_idx % 4
        if mode == 0:  # Possessive / Artikel Akkusativ fill-in
            verb = rng.choice(["haben", "brauchen", "kaufen", "suchen", "besuchen"])
            noun_key = rng.choice(VERB_NOUN_PAIRS[verb]["nouns"])
            info = NOUN_POOL[noun_key]
            g = info["gender"]
            if slot_idx % 2 == 0:
                owner, subj_raw, subj_vi = rng.choice(POSS_SUBJECT_META)
                v_form = VERBS_6[verb][1][PERSON_IDX[owner]]
                ans = possessive(owner, g, "akk")
                prompt = f"Điền mạo từ sở hữu ({POSS_STEM[owner]}): „{subj_raw} {v_form} ___ {noun_key}.“"
                trans = f"{subj_vi} {VERB_NOUN_PAIRS[verb]['meaning_vi']} {info['meaning_vi']} {POSS_LABEL_VI[owner]}."
                exp = f"`{info['article']} {noun_key}` ({g}) ở Akkusativ → **{ans}** {noun_key}."
            else:
                owner, subj_raw, subj_vi = rng.choice(POSS_SUBJECT_META)
                v_form = VERBS_6[verb][1][PERSON_IDX[owner]]
                ans = ART["kein"][g][1]
                prompt = f"Điền dạng của `kein-`: „{subj_raw} {v_form} ___ {noun_key}.“"
                trans = f"{subj_vi} không {VERB_NOUN_PAIRS[verb]['meaning_vi']} {info['meaning_vi']}."
                exp = f"`{info['article']} {noun_key}` ({g}) phủ định ở Akkusativ → **{ans}** {noun_key}."
            full_s = prompt.split("„")[1].rstrip("“.").replace("___", ans) + "."
            return _make_ex(q_num, ex_type, prompt, None, ans, exp, {"translation": trans, "audio_text": full_s, "accepted_answers": [ans]})

        if mode == 1:  # Modal verb conjugation
            mv = rng.choice(["können", "müssen"])
            pkey, praw, pvi = rng.choice([p for p in PERSON_LIST if p[0] != "es"])
            ans = MODAL[mv][PERSON_IDX[pkey]]
            inf, inf_vi, adv, adv_vi = rng.choice(MODAL_INF_POOL)
            is_q = (slot_idx % 3 == 0)
            if is_q:
                ans_q = _cap_first(ans)
                subj_mid = praw.split()[0] if pkey != "Sie" else "Sie"
                adv_p = f" {adv}" if adv else ""
                prompt = f"Điền dạng chia của `{mv}`: „___ {subj_mid}{adv_p} {inf}?“"
                mv_vi = "có thể" if mv == "können" else "phải"
                trans = f"{pvi} {mv_vi}{' ' + adv_vi if adv_vi else ''} {inf_vi} không?"
                full_s = f"{ans_q} {subj_mid}{adv_p} {inf}?"
                exp = f"Ngôi `{praw}` của `{mv}` ở đầu câu hỏi → **{ans_q}**."
                return _make_ex(q_num, ex_type, prompt, None, ans_q, exp, {"translation": trans, "audio_text": full_s, "accepted_answers": [ans_q, ans]})
            subj_cap = _cap_first(praw.split()[0])
            adv_p = f" {adv}" if adv else ""
            prompt = f"Điền dạng chia của `{mv}`: „{subj_cap} ___{adv_p} {inf}.“"
            mv_vi = "có thể" if mv == "können" else "phải"
            trans = f"{pvi} {mv_vi}{' ' + adv_vi if adv_vi else ''} {inf_vi}."
            full_s = f"{subj_cap} {ans}{adv_p} {inf}."
            exp = f"Ngôi `{praw}` của `{mv}` là **{ans}**."
            return _make_ex(q_num, ex_type, prompt, None, ans, exp, {"translation": trans, "audio_text": full_s, "accepted_answers": [ans]})

        if mode == 2:  # Ordinal fill-in
            d = rng.randint(1, 31)
            m = rng.randint(1, 12)
            d = min(d, days_in_month(m, 2024))
            mon = MONTHS[m - 1]
            ans = ordinal(d, "en")
            prompt = f"Điền số thứ tự ({d}.): „Das Fest ist am ___ {mon}.“"
            trans = f"Lễ hội diễn ra vào ngày {d} tháng {m}."
            full_s = f"Das Fest ist am {ans} {mon}."
            exp = f"Sau `am` (Dativ) thêm `-en` cho số thứ tự {d}. → am **{ans}** {mon}."
            return _make_ex(q_num, ex_type, prompt, None, ans, exp, {"translation": trans, "audio_text": full_s, "accepted_answers": [ans]})

        # mode == 3: Dativ article fill-in
        rel = rng.choice(POS_RELATIONS)
        obj, v_pos, prep, ground = rel["obj"], rel["verb"], rel["prep"], rel["ground"]
        o_info = NOUN_POOL[obj]
        g_info = NOUN_POOL[ground]
        ans = ART["def"][g_info["gender"]][2]
        prompt = f"Điền mạo từ Dativ: „{o_info['article'].capitalize()} {obj} {v_pos} {prep} ___ {ground}.“"
        trans = f"{_cap_first(o_info['meaning_vi'])} ở {PREP_VI[prep]} {g_info['meaning_vi']}."
        full_s = f"{o_info['article'].capitalize()} {obj} {v_pos} {prep} {ans} {ground}."
        exp = f"`{g_info['article']} {ground}` ({g_info['gender']}) sau `{prep}` (`Wo?`) → Dativ **{ans}**."
        return _make_ex(q_num, ex_type, prompt, None, ans, exp, {"translation": trans, "audio_text": full_s, "accepted_answers": [ans]})

    # -------------------------------------------------------------------------
    # 3. dich_nghia_vd
    # -------------------------------------------------------------------------
    if ex_type == "dich_nghia_vd":
        pool = [
            (f"{v[0]}", v[1], v[3], v[2])
            for v in VOCABS_40
            if v[0] not in ("Erdgeschoss", "Geburtstag", "Flasche", "Etage")
        ]
        word, art, vi, pl = rng.choice(pool)
        full = f"{art} {word}"
        prompt = f"Dịch sang tiếng Đức (kèm mạo từ): „{vi}“"
        exp = f"`{vi}` là **{full}** (số nhiều: `{pl}`)."
        return _make_ex(q_num, ex_type, prompt, None, full, exp, {"translation": f"{vi} = {full}", "audio_text": full, "accepted_answers": [full, word]})

    # -------------------------------------------------------------------------
    # 4. dich_nghia_dv
    # -------------------------------------------------------------------------
    if ex_type == "dich_nghia_dv":
        pool = [
            ("rechts", "bên phải / phải / phía bên phải", "rechts = bên phải", ["bên phải", "phải", "phía bên phải"]),
            ("vor", "phía trước / trước", "vor = phía trước", ["phía trước", "trước", "ở trước"]),
            ("über", "phía trên / bên trên", "über = phía trên", ["phía trên", "bên trên", "trên"]),
            ("unter", "phía dưới / dưới", "unter = phía dưới", ["phía dưới", "dưới", "ở dưới"]),
            ("zwischen", "ở giữa / giữa", "zwischen = ở giữa", ["ở giữa", "giữa"]),
            ("der Aufzug", "thang máy", "der Aufzug = thang máy", ["thang máy", "cái thang máy"]),
            ("die Bibliothek", "thư viện", "die Bibliothek = thư viện", ["thư viện"]),
            ("der Preis", "giá / giá cả", "der Preis = giá", ["giá", "giá cả", "mức giá"]),
            ("funktionieren", "hoạt động / chạy tốt", "funktionieren = hoạt động", ["hoạt động", "chạy tốt", "vận hành"]),
            ("feiern", "ăn mừng / tổ chức", "feiern = ăn mừng, tổ chức", ["ăn mừng", "tổ chức", "chúc mừng"]),
            ("der Becher", "cái cốc", "der Becher = cái cốc (không quai)", ["cái cốc", "cốc", "ly không quai"]),
            ("das Datum", "ngày tháng", "das Datum = ngày tháng", ["ngày tháng", "ngày"]),
        ]
        de, ans, trans, acc = rng.choice(pool)
        prompt = f"Dịch sang tiếng Việt: „{de}“"
        exp = f"`{de}` nghĩa là **{ans}**."
        return _make_ex(q_num, ex_type, prompt, None, ans, exp, {"translation": trans, "audio_text": de, "accepted_answers": acc})

    # -------------------------------------------------------------------------
    # 5. noi_o
    # -------------------------------------------------------------------------
    if ex_type == "noi_o":
        mode = slot_idx % 4
        if mode == 0:  # Số đếm
            nums = rng.sample([11, 12, 14, 15, 16, 18, 19, 21, 30, 42, 50, 70, 80, 90, 200, 1000], 4)
            pairs = [{"left": str(n), "right": cardinal(n)} for n in nums]
            prompt = "Nối số với cách đọc:"
            trans = "; ".join(f"{n} = {cardinal(n)}" for n in nums)
            exp = "Quy tắc ghép số hàng chục: " + ", ".join(f"{n} = **{cardinal(n)}**" for n in nums) + "."
        elif mode == 1:  # Số thứ tự sau am
            ords = rng.sample([1, 2, 3, 4, 5, 6, 7, 8, 12, 15, 17, 20, 21, 25, 30, 31], 4)
            pairs = [{"left": f"am {d}.", "right": f"am {ordinal(d, 'en')}"} for d in ords]
            prompt = "Nối ngày (thứ tự) với dạng đúng sau `am`:"
            trans = "; ".join(f"ngày thứ {d}" for d in ords)
            exp = "Sau `am` (Dativ) số thứ tự thêm `-en`: " + ", ".join(f"**am {ordinal(d, 'en')}**" for d in ords) + "."
        elif mode == 2:  # Sở hữu Akkusativ
            owners = rng.sample([("ich", "tôi"), ("du", "bạn"), ("er", "anh ấy"), ("wir", "chúng tôi"), ("ihr", "các bạn"), ("Sie", "ngài")], 4)
            nouns = rng.sample(["Bruder", "Tasche", "Auto", "Kind", "Computer", "Schwester", "Eltern"], 4)
            pairs = []
            vis = []
            for (ow, ow_vi), nw in zip(owners, nouns):
                n_info = NOUN_POOL[nw]
                p_word = possessive(ow, n_info["gender"], "akk")
                pairs.append({"left": f"{ow} + {n_info['article']} {nw}", "right": f"{p_word} {nw}"})
                vis.append(f"{n_info['meaning_vi']} {ow_vi}")
            prompt = "Nối chủ sở hữu + danh từ với cụm Akkusativ đúng:"
            trans = "; ".join(vis)
            exp = "Đáp án khớp đuôi Akkusativ: " + ", ".join(f"**{p['right']}**" for p in pairs) + "."
        else:  # Giới từ + danh từ (Dativ)
            chosen_rels = rng.sample(POS_RELATIONS, 4)
            pairs = []
            vis = []
            for r in chosen_rels:
                gw = r["ground"]
                gi = NOUN_POOL[gw]
                phrase, _, _ = _dative_prep_phrase(r["prep"], gw)
                pairs.append({"left": f"{r['prep']} + {gi['article']} {gw}", "right": phrase})
                vis.append(f"{PREP_VI[r['prep']]} {gi['meaning_vi']}")
            prompt = "Nối giới từ + danh từ với cụm Dativ đúng:"
            trans = "; ".join(vis)
            exp = "Dativ chỉ vị trí (`Wo?`): " + ", ".join(f"**{p['right']}**" for p in pairs) + "."
        ans_str = "; ".join(f"{p['left']} ↔ {p['right']}" for p in pairs)
        return _make_ex(q_num, ex_type, prompt, None, ans_str, exp, {"noi_o_pairs": pairs, "translation": trans})

    # -------------------------------------------------------------------------
    # 6. dien_tao_cau (2 slots)
    # -------------------------------------------------------------------------
    if ex_type == "dien_tao_cau":
        mode = slot_idx % 4
        if mode == 0:  # Date birth [1] ordinal-en, [2] year_words
            d, m, y = _pick_random_date(rng, 1960, 2022)
            mon = MONTHS[m - 1]
            o_word = ordinal(d, "en")
            y_word = year_words(y)
            subj = rng.choice(["Ich bin", "Mein Sohn ist", "Meine Tochter ist", "Lara ist", "Tom ist"])
            subj_vi = {"Ich bin": "Tôi", "Mein Sohn ist": "Con trai tôi", "Meine Tochter ist": "Con gái tôi", "Lara ist": "Lara", "Tom ist": "Tom"}[subj]
            prompt = f"Điền 2 từ (ngày {d}.{m}.{y}): `{subj} am [1] {mon} [2] geboren.`"
            ans = f"{o_word} / {y_word}"
            full_s = f"{subj} am {o_word} {mon} {y_word} geboren."
            trans = f"{subj_vi} sinh ngày {d} tháng {m} năm {y}."
            exp = f"Ngày {d}. sau `am` là **{o_word}**; năm {y} đọc là **{y_word}**."
            return _make_ex(q_num, ex_type, prompt, None, ans, exp, {
                "translation": trans, "audio_text": full_s,
                "accepted_answers": [ans, f"{o_word} {y_word}"],
            })
        if mode == 1:  # kein vs ein
            n1, n2 = rng.sample(["Auto", "Fahrrad", "Haus", "Computer", "Rucksack", "Fernseher", "Handy"], 2)
            g1, g2 = NOUN_POOL[n1]["gender"], NOUN_POOL[n2]["gender"]
            k1 = ART["kein"][g1][1]
            e2 = ART["indef"][g2][1]
            prompt = f"Điền 2 từ: `Meine Freundin hat [1] {n1}, aber sie hat [2] {n2}.`"
            ans = f"{k1} / {e2}"
            full_s = f"Meine Freundin hat {k1} {n1}, aber sie hat {e2} {n2}."
            trans = f"Bạn gái tôi không có {NOUN_POOL[n1]['meaning_vi']}, nhưng cô ấy có một {NOUN_POOL[n2]['meaning_vi']}."
            exp = f"`{n1}` ({g1}) → **{k1}**; `{n2}` ({g2}) → **{e2}**."
            return _make_ex(q_num, ex_type, prompt, None, ans, exp, {"translation": trans, "audio_text": full_s, "accepted_answers": [ans, f"{k1} {e2}"]})
        if mode == 2:  # Two Dativ phrases
            r1, r2 = rng.sample(POS_RELATIONS, 2)
            a1 = ART["def"][NOUN_POOL[r1["ground"]]["gender"]][2]
            a2 = ART["def"][NOUN_POOL[r2["ground"]]["gender"]][2]
            s1 = f"{NOUN_POOL[r1['obj']]['article'].capitalize()} {r1['obj']} {r1['verb']} {r1['prep']}"
            s2 = f"{NOUN_POOL[r2['obj']]['article']} {r2['obj']} {r2['verb']} {r2['prep']}"
            prompt = f"Điền 2 từ Dativ: `{s1} [1] {r1['ground']} und {s2} [2] {r2['ground']}.`"
            ans = f"{a1} / {a2}"
            full_s = f"{s1} {a1} {r1['ground']} und {s2} {a2} {r2['ground']}."
            trans = (f"{_cap_first(NOUN_POOL[r1['obj']]['meaning_vi'])} ở {PREP_VI[r1['prep']]} {NOUN_POOL[r1['ground']]['meaning_vi']} "
                     f"và {NOUN_POOL[r2['obj']]['meaning_vi']} ở {PREP_VI[r2['prep']]} {NOUN_POOL[r2['ground']]['meaning_vi']}.")
            exp = f"`{r1['ground']}` → **{a1}**; `{r2['ground']}` → **{a2}**."
            return _make_ex(q_num, ex_type, prompt, None, ans, exp, {"translation": trans, "audio_text": full_s, "accepted_answers": [ans, f"{a1} {a2}"]})
        # mode == 3: Price words [1] and [2]
        p1 = rng.choice([5000, 8000, 15000, 18000, 22000, 35000])
        p2 = rng.choice([120, 180, 240, 320, 450, 600])
        w1, w2 = cardinal(p1, True), cardinal(p2, True)
        prompt = f"Điền 2 từ (viết số bằng chữ): `Das Auto kostet [1] ({format_de_number(p1)}) Euro, das Fahrrad nur [2] ({format_de_number(p2)}) Euro.`"
        ans = f"{w1} / {w2}"
        full_s = f"Das Auto kostet {w1} Euro, das Fahrrad nur {w2} Euro."
        trans = f"Chiếc ô tô giá {format_de_number(p1)} euro, chiếc xe đạp chỉ {format_de_number(p2)} euro."
        exp = f"{format_de_number(p1)} = **{w1}**; {format_de_number(p2)} = **{w2}**."
        return _make_ex(q_num, ex_type, prompt, None, ans, exp, {"translation": trans, "audio_text": full_s, "accepted_answers": [ans, f"{w1} {w2}"]})

    # -------------------------------------------------------------------------
    # 7. nghe_dien (chú ý audio_text phải dùng chữ cho mọi số/năm/ngày)
    # -------------------------------------------------------------------------
    if ex_type == "nghe_dien":
        mode = slot_idx % 4
        if mode == 0:
            d = rng.randint(1, 28)
            m = rng.randint(1, 12)
            mon = MONTHS[m - 1]
            ans = ordinal(d, "en")
            audio = f"Mein Bruder ist am {ans} {mon} geboren."
            disp_s = f"Mein Bruder ist am ___ {mon} geboren."
            prompt = f"Nghe audio và điền từ còn thiếu: „{disp_s}“"
            trans = f"Anh trai tôi sinh ngày {d} tháng {m}."
            exp = f"Nghe ngày thứ tự sau `am`: **{ans}**."
            return _make_ex(q_num, ex_type, prompt, None, ans, exp, {
                "audio_text": audio, "translation": trans, "display_sentence": disp_s, "accepted_answers": [ans],
            })
        if mode == 1:
            price = rng.choice([15, 16, 17, 25, 30, 35, 50, 60, 70, 80, 90])
            ans = cardinal(price, True)
            noun = rng.choice(["Buch", "Tasche", "Rucksack", "Lampe"])
            art = NOUN_POOL[noun]["article"].capitalize()
            audio = f"{art} {noun} kostet {ans} Euro."
            disp_s = f"{art} {noun} kostet ___ Euro."
            prompt = f"Nghe audio và điền từ còn thiếu: „{disp_s}“"
            trans = f"{_cap_first(NOUN_POOL[noun]['meaning_vi'])} giá {price} euro."
            exp = f"Nghe số tiền: **{ans}** (= {price})."
            return _make_ex(q_num, ex_type, prompt, None, ans, exp, {
                "audio_text": audio, "translation": trans, "display_sentence": disp_s, "accepted_answers": [ans],
            })
        if mode == 2:
            mv = rng.choice(["können", "müssen"])
            pkey, praw, pvi = rng.choice([("ich", "ich", "Tôi"), ("du", "du", "Bạn"), ("er", "er", "Anh ấy"), ("wir", "wir", "Chúng tôi"), ("ihr", "ihr", "Các bạn")])
            ans = MODAL[mv][PERSON_IDX[pkey]]
            inf, inf_vi, adv, adv_vi = rng.choice(MODAL_INF_POOL)
            adv_p = f" {adv}" if adv else ""
            subj_cap = _cap_first(praw)
            audio = f"{subj_cap} {ans}{adv_p} {inf}."
            disp_s = f"{subj_cap} ___{adv_p} {inf}."
            prompt = f"Nghe audio và điền từ còn thiếu: „{disp_s}“"
            mv_vi = "có thể" if mv == "können" else "phải"
            trans = f"{pvi} {mv_vi}{' ' + adv_vi if adv_vi else ''} {inf_vi}."
            exp = f"Ngôi `{praw}` của `{mv}` nghe được là **{ans}**."
            return _make_ex(q_num, ex_type, prompt, None, ans, exp, {
                "audio_text": audio, "translation": trans, "display_sentence": disp_s, "accepted_answers": [ans],
            })
        # mode == 3: Dativ room floor
        row = rng.choice([r for r in GEBAEUDE_PLAN if r["floor"] > 0])
        ans = ordinal(row["floor"], "en")
        room = row["room"]
        audio = f"{_cap_first(room)} liegt in der {ans} Etage {row['side']}."
        disp_s = f"{_cap_first(room)} liegt in der ___ Etage {row['side']}."
        prompt = f"Nghe audio và điền từ còn thiếu: „{disp_s}“"
        trans = f"{_cap_first(row['room_vi'])} nằm ở {row['floor_vi']} {row['side_vi']}."
        exp = f"Tầng {row['floor']} sau `in der` → **{ans}** Etage."
        return _make_ex(q_num, ex_type, prompt, None, ans, exp, {
            "audio_text": audio, "translation": trans, "display_sentence": disp_s, "accepted_answers": [ans],
        })

    # -------------------------------------------------------------------------
    # 8. dich_cau_vd
    # -------------------------------------------------------------------------
    if ex_type == "dich_cau_vd":
        mode = slot_idx % 4
        if mode == 0:
            d = rng.randint(1, 28)
            m = rng.randint(1, 12)
            mon = MONTHS[m - 1]
            ord_w = ordinal(d, "en")
            ans = f"Ich bin am {ord_w} {mon} geboren."
            alts = [ans, f"Ich bin am {d}. {mon} geboren.", f"Ich bin am {ord_w} {ordinal(m, 'en').capitalize()} geboren."]
            vi = f"Tôi sinh ngày {d} tháng {m}."
            prompt = f"Dịch sang tiếng Đức: „{vi}“"
            exp = f"`am` + số thứ tự `-en` → **{ans}**"
            return _make_ex(q_num, ex_type, prompt, None, ans, exp, {"translation": vi, "audio_text": ans, "accepted_answers": alts})
        if mode == 1:
            row = rng.choice([r for r in GEBAEUDE_PLAN if r["floor"] > 0])
            ans = f"{_cap_first(row['room'])} liegt {building_phrase(row['floor'], row['side'])}."
            vi = f"{_cap_first(row['room_vi'])} nằm ở tầng {row['floor']} ({row['floor']}.) {row['side_vi']}."
            prompt = f"Dịch sang tiếng Đức: „{vi}“"
            exp = f"`die Etage` f Dativ → **{ans}**"
            return _make_ex(q_num, ex_type, prompt, None, ans, exp, {"translation": vi, "audio_text": ans, "accepted_answers": [ans]})
        if mode == 2:
            verb = rng.choice(["brauchen", "kaufen", "suchen"])
            nk = rng.choice(VERB_NOUN_PAIRS[verb]["nouns"])
            ni = NOUN_POOL[nk]
            art_akk = ART["indef"][ni["gender"]][1]
            owner, subj_raw, subj_vi = rng.choice([("wir", "Wir", "Chúng tôi"), ("ich", "Ich", "Tôi"), ("er", "Er", "Anh ấy"), ("sie_f", "Sie", "Cô ấy")])
            v_form = VERBS_6[verb][1][PERSON_IDX[owner]]
            ans = f"{subj_raw} {v_form} {art_akk} {nk}."
            vi = f"{subj_vi} {VERB_NOUN_PAIRS[verb]['meaning_vi']} một {ni['meaning_vi']}."
            prompt = f"Dịch sang tiếng Đức: „{vi}“"
            exp = f"`{ni['article']} {nk}` ({ni['gender']}) ở Akkusativ → **{ans}**"
            return _make_ex(q_num, ex_type, prompt, None, ans, exp, {"translation": vi, "audio_text": ans, "accepted_answers": [ans]})
        rel = rng.choice(POS_RELATIONS)
        obj, v_pos, prep, ground = rel["obj"], rel["verb"], rel["prep"], rel["ground"]
        o_info = NOUN_POOL[obj]
        g_info = NOUN_POOL[ground]
        phrase, alts_prep, _ = _dative_prep_phrase(prep, ground)
        ans = f"{o_info['article'].capitalize()} {obj} {v_pos} {phrase}."
        vi = f"{_cap_first(o_info['meaning_vi'])} ở {PREP_VI[prep]} {g_info['meaning_vi']}."
        alts = [f"{o_info['article'].capitalize()} {obj} {vv} {ap}." for vv in ([v_pos] + rel["alts"]) for ap in alts_prep]
        prompt = f"Dịch sang tiếng Đức: „{vi}“"
        exp = f"`{g_info['article']} {ground}` ({g_info['gender']}) Dativ sau `{prep}` → **{ans}**"
        return _make_ex(q_num, ex_type, prompt, None, ans, exp, {"translation": vi, "audio_text": ans, "accepted_answers": list(dict.fromkeys(alts))})

    # -------------------------------------------------------------------------
    # 9. dich_cau_dv
    # -------------------------------------------------------------------------
    if ex_type == "dich_cau_dv":
        mode = slot_idx % 3
        if mode == 0:
            age = rng.randint(21, 95)
            age_w = cardinal(age)
            who_de, who_vi = rng.choice([("Mein Opa", "Ông tôi"), ("Meine Oma", "Bà tôi"), ("Mein Onkel", "Chú tôi"), ("Unsere Lehrerin", "Cô giáo chúng tôi")])
            de_s = f"{who_de} ist {age_w} Jahre alt."
            ans = f"{who_vi} {age} tuổi."
            alts = [ans, f"{who_vi} {age_w} tuổi."]
            prompt = f"Dịch sang tiếng Việt: „{de_s}“"
            exp = f"**{age_w}** = {age} → **{ans}**"
            return _make_ex(q_num, ex_type, prompt, None, ans, exp, {"translation": ans, "audio_text": de_s, "accepted_answers": alts})
        if mode == 1:
            rel = rng.choice(POS_RELATIONS)
            obj, v_pos, prep, ground = rel["obj"], rel["verb"], rel["prep"], rel["ground"]
            o_info = NOUN_POOL[obj]
            g_info = NOUN_POOL[ground]
            phrase, _, _ = _dative_prep_phrase(prep, ground)
            de_s = f"{o_info['article'].capitalize()} {obj} {v_pos} {phrase}."
            ans = f"{_cap_first(o_info['meaning_vi'])} ở {PREP_VI[prep]} {g_info['meaning_vi']}."
            alts = [ans, f"{_cap_first(o_info['meaning_vi'])} {PREP_VI[prep]} {g_info['meaning_vi']}."]
            prompt = f"Dịch sang tiếng Việt: „{de_s}“"
            exp = f"`{phrase}` = {PREP_VI[prep]} {g_info['meaning_vi']} → **{ans}**"
            return _make_ex(q_num, ex_type, prompt, None, ans, exp, {"translation": ans, "audio_text": de_s, "accepted_answers": alts})
        verb = rng.choice(["haben", "brauchen", "kaufen"])
        nk = rng.choice(VERB_NOUN_PAIRS[verb]["nouns"])
        ni = NOUN_POOL[nk]
        owner, subj_raw, subj_vi = rng.choice([("ich", "Ich", "Tôi"), ("wir", "Wir", "Chúng tôi"), ("er", "Er", "Anh ấy")])
        v_form = VERBS_6[verb][1][PERSON_IDX[owner]]
        k_art = ART["kein"][ni["gender"]][1]
        de_s = f"{subj_raw} {v_form} {k_art} {nk}."
        ans = f"{subj_vi} không {VERB_NOUN_PAIRS[verb]['meaning_vi']} {ni['meaning_vi']}."
        prompt = f"Dịch sang tiếng Việt: „{de_s}“"
        exp = f"`{k_art} {nk}` = không {ni['meaning_vi']} → **{ans}**"
        return _make_ex(q_num, ex_type, prompt, None, ans, exp, {"translation": ans, "audio_text": de_s, "accepted_answers": [ans]})

    # -------------------------------------------------------------------------
    # 10. sap_xep_cau
    # -------------------------------------------------------------------------
    if ex_type == "sap_xep_cau":
        mode = slot_idx % 3
        if mode == 0:  # Modal sentence
            mv = rng.choice(["können", "müssen"])
            pkey, praw, pvi = rng.choice([("ich", "Ich", "Tôi"), ("wir", "Wir", "Chúng tôi"), ("er", "Er", "Anh ấy"), ("ihr", "Ihr", "Các bạn")])
            v_m = MODAL[mv][PERSON_IDX[pkey]]
            inf, inf_vi, adv, adv_vi = rng.choice([x for x in MODAL_INF_POOL if x[2]])
            parts = [praw, v_m, adv, inf]
            ans = f"{praw} {v_m} {adv} {inf}."
            alt = f"{_cap_first(adv)} {v_m} {praw.lower()} {inf}."
            mv_vi = "có thể" if mv == "können" else "phải"
            trans = f"{pvi} {mv_vi} {adv_vi} {inf_vi}."
            exp = f"`{v_m}` vị trí 2, nguyên mẫu `{inf}` cuối câu: **{ans}**"
            alts = [ans, alt]
        elif mode == 1:  # Building location
            row = rng.choice([r for r in GEBAEUDE_PLAN if r["floor"] > 0])
            subj = _cap_first(row["room"])
            fl_p = f"in der {ordinal(row['floor'], 'en')} Etage"
            parts = [subj, "liegt", fl_p, row["side"]]
            ans = f"{subj} liegt {fl_p} {row['side']}."
            trans = f"{_cap_first(row['room_vi'])} nằm ở {row['floor_vi']} {row['side_vi']}."
            exp = f"`{row['side']}` đứng cuối câu: **{ans}**"
            alts = [ans]
        else:  # Geboren date
            d = rng.randint(1, 28)
            m = rng.randint(1, 12)
            mon = MONTHS[m - 1]
            am_p = f"am {ordinal(d, 'en')} {mon}"
            subj, verb_s, s_vi = rng.choice([("Ich", "bin", "Tôi"), ("Er", "ist", "Anh ấy"), ("Sie", "ist", "Cô ấy"), ("Wir", "sind", "Chúng tôi")])
            parts = [subj, verb_s, am_p, "geboren"]
            ans = f"{subj} {verb_s} {am_p} geboren."
            trans = f"{s_vi} sinh ngày {d} tháng {m}."
            exp = f"`geboren` đứng cuối câu: **{ans}**"
            alts = [ans]
        toks = list(parts)
        rng.shuffle(toks)
        if toks == parts:
            toks.reverse()
        prompt = f"Sắp xếp: [{' | '.join(toks)}]"
        return _make_ex(q_num, ex_type, prompt, None, ans, exp, {
            "tokens": toks, "translation": trans, "audio_text": ans, "accepted_answers": alts,
        })

    # -------------------------------------------------------------------------
    # 11. phan_loai_giong
    # -------------------------------------------------------------------------
    if ex_type == "phan_loai_giong":
        nouns = rng.sample([v for v in VOCABS_40], 4)
        items = [{"noun": n[0], "article": n[1], "meaning_vi": n[3]} for n in nouns]
        prompt = f"Xếp 4 danh từ vào đúng mạo từ: {' | '.join(n[0] for n in nouns)}"
        ans = "; ".join(f"{n[0]} = {n[1]}" for n in nouns)
        trans = "; ".join(n[3] for n in nouns)
        exp = ", ".join(f"**{n[1]} {n[0]}**" for n in nouns) + "."
        return _make_ex(q_num, ex_type, prompt, None, ans, exp, {"items": items, "translation": trans})

    # -------------------------------------------------------------------------
    # 12. tim_loi_sai
    # -------------------------------------------------------------------------
    if ex_type == "tim_loi_sai":
        mode = slot_idx % 4
        if mode == 0:  # Sai Akk giống đực
            nk = rng.choice(["Bruder", "Hund", "Computer", "Rucksack", "Schrank", "Garten", "Fernseher"])
            v = "haben" if nk in VERB_NOUN_PAIRS["haben"]["nouns"] else "brauchen"
            subj, vf, s_vi = rng.choice([("Ich", VERBS_6[v][1][0], "Tôi"), ("Wir", VERBS_6[v][1][3], "Chúng tôi")])
            wrong_s = f"{subj} {vf} ein {nk}."
            ans = f"{subj} {vf} einen {nk}."
            trans = f"{s_vi} {VERB_NOUN_PAIRS[v]['meaning_vi']} một {NOUN_POOL[nk]['meaning_vi']}."
            exp = f"Lỗi **mạo từ Akkusativ**: `der {nk}` giống đực → **einen** {nk}. Câu đúng: **{ans}**"
        elif mode == 1:  # Sai du musst / ihr müsst
            if slot_idx % 2 == 0:
                wrong_s = "Du müsst heute arbeiten."
                ans = "Du musst heute arbeiten."
                trans = "Hôm nay bạn phải làm việc."
                exp = "Lỗi **chia động từ**: ngôi `du` → **musst** (không `ü`). Câu đúng: **Du musst heute arbeiten.**"
            else:
                wrong_s = "Ihr musst am Samstag arbeiten."
                ans = "Ihr müsst am Samstag arbeiten."
                trans = "Thứ Bảy các bạn phải làm việc."
                exp = "Lỗi **chia động từ**: ngôi `ihr` → **müsst** (có `ü`). Câu đúng: **Ihr müsst am Samstag arbeiten.**"
        elif mode == 2:  # Sai đuôi số thứ tự sau am
            d = rng.choice([2, 4, 5, 6, 9, 10, 12, 14, 15, 20, 22, 25, 30])
            m = rng.randint(1, 12)
            mon = MONTHS[m - 1]
            wrong_o = ordinal(d, "e")
            right_o = ordinal(d, "en")
            wrong_s = f"Mein Geburtstag ist am {wrong_o} {mon}."
            ans = f"Mein Geburtstag ist am {right_o} {mon}."
            trans = f"Sinh nhật tôi vào ngày {d} tháng {m}."
            exp = f"Lỗi **đuôi số thứ tự**: sau `am` thêm `-en` → **{right_o}**. Câu đúng: **{ans}**"
        else:  # Sai mạo từ Dativ
            rel = rng.choice([r for r in POS_RELATIONS if r["prep"] in ("auf", "an", "vor", "hinter", "neben", "unter")])
            obj, vp, prep, ground = rel["obj"], rel["verb"], rel["prep"], rel["ground"]
            gi = NOUN_POOL[ground]
            wrong_art = "den" if gi["gender"] == "m" else ("dem" if gi["gender"] == "f" else "der")
            right_art = ART["def"][gi["gender"]][2]
            o_art = NOUN_POOL[obj]["article"].capitalize()
            wrong_s = f"{o_art} {obj} {vp} {prep} {wrong_art} {ground}."
            ans = f"{o_art} {obj} {vp} {prep} {right_art} {ground}."
            trans = f"{_cap_first(NOUN_POOL[obj]['meaning_vi'])} ở {PREP_VI[prep]} {gi['meaning_vi']}."
            exp = f"Lỗi **Dativ**: `{gi['article']} {ground}` ({gi['gender']}) → **{right_art}**. Câu đúng: **{ans}**"
        prompt = f"Câu sai: „{wrong_s}“ Hãy sửa lại."
        return _make_ex(q_num, ex_type, prompt, None, ans, exp, {"translation": trans, "audio_text": ans, "accepted_answers": [ans]})

    # -------------------------------------------------------------------------
    # 13. dung_sai (từ 3 văn bản đọc hiểu)
    # -------------------------------------------------------------------------
    if ex_type == "dung_sai":
        p_idx = (slot_idx // 3) % len(READING_PASSAGES_RANDOM)
        s_idx = slot_idx % 3
        pas = READING_PASSAGES_RANDOM[p_idx]
        stmt, ans, stmt_vi, exp = pas["statements"][s_idx]
        prompt = f"Mệnh đề: „{stmt}“"
        return _make_ex(q_num, ex_type, prompt, ["Richtig", "Falsch"], ans, exp, {
            "reading_text": pas["text"], "reading_title": pas["title"], "reading_vi": pas["vi"],
            "audio_text": pas["text"], "translation": stmt_vi,
        })

    # -------------------------------------------------------------------------
    # 14. hoi_thoai_sap_xep
    # -------------------------------------------------------------------------
    if ex_type == "hoi_thoai_sap_xep":
        tpl = fixed_dialogs[slot_idx % len(fixed_dialogs)]
        lines = [dict(ln) for ln in tpl["lines"]]
        orig_ids = [ln["id"] for ln in lines]
        shuffled = list(lines)
        rng.shuffle(shuffled)
        if [ln["id"] for ln in shuffled] == orig_ids:
            shuffled.reverse()
        correct_order = orig_ids
        ans = ", ".join(str(x) for x in correct_order)
        prompt = tpl["question_base"]
        trans = tpl["translation"]
        exp = tpl["explanation"]
        audio_txt = " ".join(ln["text"] for ln in lines)
        return _make_ex(q_num, ex_type, prompt, None, ans, exp, {
            "lines": shuffled, "correct_order": correct_order, "translation": trans, "audio_text": audio_txt,
        })

    # -------------------------------------------------------------------------
    # 15. phan_loai_cach (4 câu/bài; luôn có ít nhất 1 Nom và 1 Akk/Dat; đa số đủ 3 cách)
    # -------------------------------------------------------------------------
    if ex_type == "phan_loai_cach":
        noms = [x for x in CASE_METADATA_TEMPLATES if x[2] == "Nominativ"]
        akks = [x for x in CASE_METADATA_TEMPLATES if x[2] == "Akkusativ"]
        dats = [x for x in CASE_METADATA_TEMPLATES if x[2] == "Dativ"]
        pick = [rng.choice(noms), rng.choice(akks), rng.choice(dats), rng.choice(noms + akks + dats)]
        rng.shuffle(pick)
        items = [
            {"sentence": s, "target_phrase": tp, "case": c, "reason_vi": r, "translation_vi": tr}
            for s, tp, c, r, tr in pick
        ]
        letters = ["a", "b", "c", "d"]
        desc_parts = [f"{lt}) „{it['sentence'].replace(it['target_phrase'], '**' + it['target_phrase'] + '**')}“" for lt, it in zip(letters, items)]
        prompt = " · ".join(desc_parts)
        ans = " / ".join(it["case"] for it in items)
        trans = " ".join(f"{lt}) {it['translation_vi']}" for lt, it in zip(letters, items))
        exp = " ".join(f"{lt}) {it['reason_vi']}" for lt, it in zip(letters, items))
        return _make_ex(q_num, ex_type, prompt, None, ans, exp, {
            "items": items, "categories": ["Nominativ", "Akkusativ", "Dativ"], "translation": trans,
        })

    # -------------------------------------------------------------------------
    # 16. viet_so_bang_chu
    # -------------------------------------------------------------------------
    if ex_type == "viet_so_bang_chu":
        mode = slot_idx % 4
        if mode == 0:
            n = rng.randint(21, 99)
            n_fmt = format_de_number(n)
            ans = cardinal(n)
            alts = cardinal_accepted_variants(n, with_euro=False)
            prompt = f"Viết bằng chữ: **{n_fmt}**"
            trans = f"Số {n_fmt}"
            audio = ans
            exp = f"{n_fmt} đọc là **{ans}**."
            return _make_ex(q_num, ex_type, prompt, None, ans, exp, {"number": n, "accepted_answers": alts, "translation": trans, "audio_text": audio})
        if mode == 1:
            n = rng.randint(102, 999)
            n_fmt = format_de_number(n)
            ans = cardinal(n)
            alts = cardinal_accepted_variants(n, with_euro=False)
            prompt = f"Viết bằng chữ: **{n_fmt}**"
            trans = f"Số {n_fmt}"
            exp = f"{n_fmt} đọc là **{ans}**."
            return _make_ex(q_num, ex_type, prompt, None, ans, exp, {"number": n, "accepted_answers": alts, "translation": trans, "audio_text": ans})
        if mode == 2:
            euro = rng.choice([rng.randint(2, 9) * 1000 + rng.choice([150, 250, 500]), rng.randint(11, 89) * 1000])
            n_fmt = f"{format_de_number(euro)} Euro"
            ans = price_words(euro)
            alts = cardinal_accepted_variants(euro, with_euro=True)
            prompt = f"Viết bằng chữ (giá tiền): **{n_fmt}**"
            trans = f"{format_de_number(euro)} euro"
            exp = f"{n_fmt} đọc là **{ans}**."
            return _make_ex(q_num, ex_type, prompt, None, ans, exp, {"euro": euro, "cent": 0, "accepted_answers": alts, "translation": trans, "audio_text": ans})
        euro = rng.randint(1, 29)
        cent = rng.choice([10, 20, 30, 40, 50, 60, 75, 80, 90, 99])
        n_fmt = f"{euro},{cent:02d} €"
        ans = price_words(euro, cent)
        alts = [ans]
        prompt = f"Viết bằng chữ (giá tiền): **{n_fmt}**"
        trans = f"{euro} euro {cent} xu"
        exp = f"{n_fmt} đọc là **{ans}**."
        return _make_ex(q_num, ex_type, prompt, None, ans, exp, {"euro": euro, "cent": cent, "accepted_answers": alts, "translation": trans, "audio_text": ans})

    # -------------------------------------------------------------------------
    # 17. viet_ngay_thang
    # -------------------------------------------------------------------------
    if ex_type == "viet_ngay_thang":
        d, m, y = _pick_random_date(rng, 1955, 2024)
        if slot_idx == 6:  # Nominativ date like Câu 143
            ans = date_nom_words(d, m)
            alt_ord = f"{ordinal(d, 'e')} {ordinal(m, 'e').capitalize()}"
            prompt = f"Viết phần sau `Heute ist der` (Nominativ, không có năm): „Heute ist der **{d}.{m}.**“"
            trans = f"Hôm nay là ngày {d} tháng {m}."
            audio = f"Heute ist der {ans}."
            exp = f"`Heute ist der` là Nominativ (đuôi `-e`) → **{ans}**."
            return _make_ex(q_num, ex_type, prompt, None, ans, exp, {
                "day": d, "month": m, "year": None, "case": "nom",
                "accepted_answers": [ans, alt_ord], "translation": trans, "audio_text": audio,
            })
        ans = date_words(d, m, y, month_as_ordinal=False)
        ans_ord = date_words(d, m, y, month_as_ordinal=True)
        subj = rng.choice(["Ich bin", "Mein Freund ist", "Meine Mutter ist", "Unser Kind ist"])
        subj_vi = {"Ich bin": "Tôi", "Mein Freund ist": "Bạn tôi", "Meine Mutter ist": "Mẹ tôi", "Unser Kind ist": "Con chúng tôi"}[subj]
        prompt = f"Viết phần sau `am`: „{subj} am **{d}.{m}.{y}** geboren.“"
        trans = f"{subj_vi} sinh ngày {d} tháng {m} năm {y}."
        audio = f"{subj} am {ans} geboren."
        exp = f"`am` + số thứ tự `-en` → **{ans}**."
        return _make_ex(q_num, ex_type, prompt, None, ans, exp, {
            "day": d, "month": m, "year": y, "case": "dat",
            "accepted_answers": [ans, ans_ord], "translation": trans, "audio_text": audio,
        })

    # -------------------------------------------------------------------------
    # 18. toa_nha_vi_tri
    # -------------------------------------------------------------------------
    row = GEBAEUDE_PLAN[slot_idx % len(GEBAEUDE_PLAN)]
    floor = row["floor"]
    side = row["side"]
    room = row["room"]
    room_core = room.split()[-1]
    if floor == 0:
        ans = building_phrase(0, side, capital_in=True) + "."
        prompt = f"Theo sơ đồ: `{room}` ở **tầng trệt (Erdgeschoss), {row['side_vi']}**. Wo ist {room}?"
        other_side = "rechts" if side == "links" else "links"
        opts = [
            ans,
            building_phrase(0, other_side, capital_in=True) + ".",
            building_phrase(1, side, capital_in=True) + ".",
            building_phrase(2, side, capital_in=True) + ".",
        ]
        trans = f"{_cap_first(row['room_vi'])} ở đâu? — Ở tầng trệt {row['side_vi']}."
        exp = f"{room_core} = tầng trệt + {row['side_vi']}; `das Erdgeschoss` dùng `im` → **{ans}**"
    else:
        ans = building_phrase(floor, side, capital_in=True) + "."
        prompt = f"Theo sơ đồ: `{room}` ở **tầng {floor} ({ordinal(floor, 'e')} Etage), {row['side_vi']}**. Wo liegt {room}?"
        other_side = "rechts" if side == "links" else "links"
        alt_floor = floor + 1 if floor < 4 else floor - 1
        opts = [
            ans,
            building_phrase(floor, other_side, capital_in=True) + ".",
            building_phrase(alt_floor, side, capital_in=True) + ".",
            f"In dem {ordinal(floor, 'e')} Etage {side}.",
        ]
        trans = f"{_cap_first(row['room_vi'])} nằm ở đâu? — Ở tầng {floor} ({floor}.) {row['side_vi']}."
        exp = f"{room_core} = tầng {floor} + {row['side_vi']}; `die Etage` f Dativ → **{ans}**"
    rng.shuffle(opts)
    return _make_ex(q_num, "toa_nha_vi_tri", prompt, opts, ans, exp, {
        "room": room, "floor": floor, "side": side,
        "translation": trans, "audio_text": ans, "accepted_answers": [ans],
    })


FIXED_DIALOGUES_B15 = [
    {
        "question_base": "Sắp xếp các lượt lời thành hội thoại đúng. Tình huống: hỏi ngày sinh nhật.",
        "lines": [
            {"id": 1, "speaker": "A", "text": "Wann hast du Geburtstag?"},
            {"id": 2, "speaker": "B", "text": "Am dritten Mai. Und du?"},
            {"id": 3, "speaker": "A", "text": "Ich habe am einunddreißigsten Mai Geburtstag."},
            {"id": 4, "speaker": "B", "text": "Dann feiern wir im Mai zweimal!"},
        ],
        "translation": "1. A: Khi nào bạn sinh nhật?\n2. B: Ngày 3 tháng 5. Còn bạn?\n3. A: Mình sinh nhật vào ngày 31 tháng 5.\n4. B: Vậy chúng ta mừng hai lần trong tháng Năm!",
        "explanation": "Hỏi (Wann hast du Geburtstag?) → trả lời (am dritten Mai) → hỏi lại và trả lời (am einunddreißigsten Mai) → nhận xét. Thứ tự **1, 2, 3, 4**.",
    },
    {
        "question_base": "Sắp xếp các lượt lời thành hội thoại đúng. Tình huống: hỏi đường trong tòa nhà.",
        "lines": [
            {"id": 1, "speaker": "A", "text": "Entschuldigung, wo ist die Bibliothek?"},
            {"id": 2, "speaker": "B", "text": "Sie liegt in der zweiten Etage."},
            {"id": 3, "speaker": "A", "text": "Links oder rechts?"},
            {"id": 4, "speaker": "B", "text": "Links. Der Lesesaal ist rechts."},
            {"id": 5, "speaker": "A", "text": "Vielen Dank!"},
            {"id": 6, "speaker": "B", "text": "Gern geschehen."},
        ],
        "translation": "1. A: Xin lỗi, thư viện ở đâu ạ?\n2. B: Nó nằm ở tầng hai (2.).\n3. A: Bên trái hay bên phải?\n4. B: Bên trái. Phòng đọc ở bên phải.\n5. A: Cảm ơn nhiều!\n6. B: Không có gì.",
        "explanation": "Hỏi vị trí → trả lời tầng → hỏi trái/phải → trả lời → cảm ơn → đáp lại. Thứ tự **1, 2, 3, 4, 5, 6**.",
    },
    {
        "question_base": "Sắp xếp các lượt lời thành hội thoại đúng. Tình huống: phỏng vấn xin việc.",
        "lines": [
            {"id": 1, "speaker": "Chef", "text": "Können Sie gut Deutsch sprechen?"},
            {"id": 2, "speaker": "Frau Kim", "text": "Ja, ich kann auch Englisch sprechen."},
            {"id": 3, "speaker": "Chef", "text": "Sehr gut. Sie müssen am Telefon immer freundlich sein."},
            {"id": 4, "speaker": "Frau Kim", "text": "Kein Problem. Muss ich am Samstag arbeiten?"},
            {"id": 5, "speaker": "Chef", "text": "Nein, am Samstag müssen Sie nicht arbeiten."},
        ],
        "translation": "1. Chef: Bà có nói tiếng Đức giỏi không?\n2. Frau Kim: Có, tôi còn nói được cả tiếng Anh.\n3. Chef: Rất tốt. Bà phải luôn thân thiện khi nghe điện thoại.\n4. Frau Kim: Không vấn đề gì. Tôi có phải làm việc vào thứ Bảy không?\n5. Chef: Không, thứ Bảy bà không phải làm việc.",
        "explanation": "Hỏi khả năng (`Können Sie ...?`) → trả lời (`ich kann`) → yêu cầu (`Sie müssen`) → hỏi lại (`Muss ich ...?`) → trả lời (`müssen Sie nicht`). Thứ tự **1, 2, 3, 4, 5**.",
    },
    {
        "question_base": "Sắp xếp các lượt lời thành hội thoại đúng. Tình huống: tìm điện thoại.",
        "lines": [
            {"id": 1, "speaker": "Mai", "text": "Wo ist mein Handy?"},
            {"id": 2, "speaker": "Tom", "text": "Es liegt auf dem Tisch."},
            {"id": 3, "speaker": "Mai", "text": "Nein, da liegt nur eine Zeitung."},
            {"id": 4, "speaker": "Tom", "text": "Dann liegt es vielleicht unter dem Sofa."},
            {"id": 5, "speaker": "Mai", "text": "Da ist es! Danke!"},
        ],
        "translation": "1. Mai: Điện thoại của mình đâu rồi?\n2. Tom: Nó nằm trên bàn.\n3. Mai: Không, ở đó chỉ có một tờ báo.\n4. Tom: Vậy có lẽ nó nằm dưới ghế sofa.\n5. Mai: Đây rồi! Cảm ơn!",
        "explanation": "Hỏi vị trí (`Wo ist ...?`) → đoán (`auf dem Tisch`) → phủ nhận → đoán tiếp (`unter dem Sofa`) → tìm thấy. Thứ tự **1, 2, 3, 4, 5**.",
    },
]


def generate_random_150_set(
    seed: int | None = None,
    forbidden_keys: set[str] | None = None,
) -> dict[str, Any]:
    """Sinh 150 câu ngẫu nhiên Bài 15 theo đúng 18 dạng (16,16,6,6,8,10,10,8,8,10,4,10,6,4,6,8,8,6)."""
    if seed is None:
        seed = random.SystemRandom().randint(100000, 99999999)
    rng = random.Random(seed)
    seen: set[str] = set(forbidden_keys or set())

    questions: list[dict[str, Any]] = []
    q_num = 1
    for ex_type, count in TYPE_COUNTS:
        for slot_idx in range(count):
            picked = None
            for attempt in range(40):
                cand = _generate_random_question_for_type(rng, ex_type, q_num, slot_idx + attempt * 7, FIXED_DIALOGUES_B15)
                key = norm_key(f"{cand['exercise_type']}::{cand['question']}::{cand['correct_answer']}")
                if key not in seen or ex_type in ("dung_sai", "hoi_thoai_sap_xep"):
                    # dung_sai & hoi_thoai_sap_xep have finite template pools by design (see 4.3 E8)
                    if ex_type not in ("dung_sai", "hoi_thoai_sap_xep"):
                        seen.add(key)
                    elif key not in seen:
                        seen.add(key)
                    else:
                        if attempt < 15:
                            continue
                    picked = cand
                    break
            if picked is None:
                picked = cand  # pragma: no cover
            questions.append(picked)
            q_num += 1

    return {"seed": seed, "questions": questions}
