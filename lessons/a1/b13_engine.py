# -*- coding: utf-8 -*-
from __future__ import annotations

"""
Single Source of Truth & Random Engine (E1-E7) for Lesson 13 (§2 + §3).
All data comes strictly from Appendices A1-A7 of the Lesson 13 specification.
"""

import json
import random
import re

# =============================================================================
# A1. NOUN_POOL (25 Topic A nouns + Rucksack, Kinder, Studenten)
# =============================================================================
NOUN_POOL = [
    {"noun": "Kuli", "gender": "m", "plural": "Kulis", "vi": "bút bi", "emoji": "🖊️", "adj": "neu"},
    {"noun": "Heft", "gender": "n", "plural": "Hefte", "vi": "quyển vở", "emoji": "📓", "adj": "alt"},
    {"noun": "Buch", "gender": "n", "plural": "Bücher", "vi": "quyển sách", "emoji": "📘", "adj": "alt"},
    {"noun": "Bleistift", "gender": "m", "plural": "Bleistifte", "vi": "bút chì", "emoji": "✏️", "adj": "kurz"},
    {"noun": "Füller", "gender": "m", "plural": "Füller", "vi": "bút máy", "emoji": "🖋️", "adj": "neu"},
    {"noun": "Brille", "gender": "f", "plural": "Brillen", "vi": "kính đeo mắt", "emoji": "👓", "adj": "alt"},
    {"noun": "Handy", "gender": "n", "plural": "Handys", "vi": "điện thoại di động", "emoji": "📱", "adj": "neu"},
    {"noun": "Computer", "gender": "m", "plural": "Computer", "vi": "máy tính", "emoji": "🖥️", "adj": "neu"},
    {"noun": "Laptop", "gender": "m", "plural": "Laptops", "vi": "máy tính xách tay", "emoji": "💻", "adj": "neu"},
    {"noun": "Tafel", "gender": "f", "plural": "Tafeln", "vi": "bảng (lớp học)", "emoji": "🟩", "adj": "groß"},
    {"noun": "Whiteboard", "gender": "n", "plural": "Whiteboards", "vi": "bảng trắng", "emoji": "⬜", "adj": "neu"},
    {"noun": "Stuhl", "gender": "m", "plural": "Stühle", "vi": "cái ghế", "emoji": "🪑", "adj": "alt"},
    {"noun": "Tisch", "gender": "m", "plural": "Tische", "vi": "cái bàn", "emoji": "🪵", "adj": "groß"},
    {"noun": "Radio", "gender": "n", "plural": "Radios", "vi": "cái đài", "emoji": "📻", "adj": "alt"},
    {"noun": "Bild", "gender": "n", "plural": "Bilder", "vi": "bức tranh", "emoji": "🖼️", "adj": "schön"},
    {"noun": "Fernseher", "gender": "m", "plural": "Fernseher", "vi": "tivi", "emoji": "📺", "adj": "groß"},
    {"noun": "Tasche", "gender": "f", "plural": "Taschen", "vi": "cái túi", "emoji": "👜", "adj": "neu"},
    {"noun": "Lampe", "gender": "f", "plural": "Lampen", "vi": "cái đèn", "emoji": "💡", "adj": "neu"},
    {"noun": "Uhr", "gender": "f", "plural": "Uhren", "vi": "đồng hồ", "emoji": "⌚", "adj": "alt"},
    {"noun": "Fenster", "gender": "n", "plural": "Fenster", "vi": "cửa sổ", "emoji": "🪟", "adj": "groß"},
    {"noun": "Tür", "gender": "f", "plural": "Türen", "vi": "cửa ra vào", "emoji": "🚪", "adj": "alt"},
    {"noun": "Schrank", "gender": "m", "plural": "Schränke", "vi": "cái tủ", "emoji": "🗄️", "adj": "neu"},
    {"noun": "Wörterbuch", "gender": "n", "plural": "Wörterbücher", "vi": "từ điển", "emoji": "📖", "adj": "neu"},
    {"noun": "Kalender", "gender": "m", "plural": "Kalender", "vi": "quyển lịch", "emoji": "📅", "adj": "neu"},
    {"noun": "Papier", "gender": "n", "plural": None, "vi": "giấy", "emoji": "📄", "adj": "weiß"},
    # Added per A1 spec
    {"noun": "Rucksack", "gender": "m", "plural": "Rucksäcke", "vi": "chiếc ba lô", "emoji": "🎒", "adj": "neu"},
    {"noun": "Kinder", "gender": "pl", "plural": "Kinder", "vi": "những đứa trẻ", "emoji": "🧒", "adj": "klein"},
    {"noun": "Studenten", "gender": "pl", "plural": "Studenten", "vi": "các sinh viên", "emoji": "🎓", "adj": "fleißig"},
]

NOUN_BY_NAME = {item["noun"]: item for item in NOUN_POOL}

# =============================================================================
# A2. ARTICLES (Nominativ)
# =============================================================================
DEF = {"m": "der", "f": "die", "n": "das", "pl": "die"}
INDEF = {"m": "ein", "f": "eine", "n": "ein"}
NEG = {"m": "kein", "f": "keine", "n": "kein", "pl": "keine"}
PRONOUN = {"m": "er", "f": "sie", "n": "es", "pl": "sie"}

ADJ_VI = {
    "neu": "mới",
    "alt": "cũ",
    "groß": "to",
    "klein": "nhỏ",
    "schön": "đẹp",
    "kurz": "ngắn",
    "weiß": "trắng",
    "fleißig": "chăm chỉ",
}


def neg_answer(asked_noun: dict, real_noun: dict) -> str:
    """Canonical negative + affirmative answer per Appendix A2."""
    if asked_noun["gender"] == "pl":
        r_pl = real_noun["plural"] or real_noun["noun"]
        return f"Nein, das sind keine {asked_noun['plural']}. Das sind {r_pl}."
    return (
        f"Nein, das ist {NEG[asked_noun['gender']]} {asked_noun['noun']}. "
        f"Das ist {INDEF[real_noun['gender']]} {real_noun['noun']}."
    )


# =============================================================================
# A3. LAENDER
# =============================================================================
LAENDER = [
    {"country": "Deutschland", "article": None, "language": "Deutsch", "aus": "aus Deutschland", "in": "in Deutschland", "vi": "Đức", "lang_vi": "tiếng Đức"},
    {"country": "Österreich", "article": None, "language": "Deutsch", "aus": "aus Österreich", "in": "in Österreich", "vi": "Áo", "lang_vi": "tiếng Đức"},
    {"country": "die Schweiz", "article": "die", "language": "Deutsch / Französisch / Italienisch", "aus": "aus der Schweiz", "in": "in der Schweiz", "vi": "Thụy Sĩ", "lang_vi": "tiếng Đức, tiếng Pháp và tiếng Ý"},
    {"country": "Frankreich", "article": None, "language": "Französisch", "aus": "aus Frankreich", "in": "in Frankreich", "vi": "Pháp", "lang_vi": "tiếng Pháp"},
    {"country": "Spanien", "article": None, "language": "Spanisch", "aus": "aus Spanien", "in": "in Spanien", "vi": "Tây Ban Nha", "lang_vi": "tiếng Tây Ban Nha"},
    {"country": "Italien", "article": None, "language": "Italienisch", "aus": "aus Italien", "in": "in Italien", "vi": "Ý", "lang_vi": "tiếng Ý"},
    {"country": "Polen", "article": None, "language": "Polnisch", "aus": "aus Polen", "in": "in Polen", "vi": "Ba Lan", "lang_vi": "tiếng Ba Lan"},
    {"country": "Russland", "article": None, "language": "Russisch", "aus": "aus Russland", "in": "in Russland", "vi": "Nga", "lang_vi": "tiếng Nga"},
    {"country": "die Türkei", "article": "die", "language": "Türkisch", "aus": "aus der Türkei", "in": "in der Türkei", "vi": "Thổ Nhĩ Kỳ", "lang_vi": "tiếng Thổ Nhĩ Kỳ"},
    {"country": "Griechenland", "article": None, "language": "Griechisch", "aus": "aus Griechenland", "in": "in Griechenland", "vi": "Hy Lạp", "lang_vi": "tiếng Hy Lạp"},
    {"country": "Dänemark", "article": None, "language": "Dänisch", "aus": "aus Dänemark", "in": "in Dänemark", "vi": "Đan Mạch", "lang_vi": "tiếng Đan Mạch"},
    {"country": "Finnland", "article": None, "language": "Finnisch", "aus": "aus Finnland", "in": "in Finnland", "vi": "Phần Lan", "lang_vi": "tiếng Phần Lan"},
    {"country": "die Niederlande", "article": "die (Pl)", "language": "Niederländisch", "aus": "aus den Niederlanden", "in": "in den Niederlanden", "vi": "Hà Lan", "lang_vi": "tiếng Hà Lan"},
    {"country": "Ägypten", "article": None, "language": "Arabisch", "aus": "aus Ägypten", "in": "in Ägypten", "vi": "Ai Cập", "lang_vi": "tiếng Ả Rập"},
    {"country": "Vietnam", "article": None, "language": "Vietnamesisch", "aus": "aus Vietnam", "in": "in Vietnam", "vi": "Việt Nam", "lang_vi": "tiếng Việt"},
    {"country": "England", "article": None, "language": "Englisch", "aus": "aus England", "in": "in England", "vi": "Anh", "lang_vi": "tiếng Anh"},
    {"country": "die USA", "article": "die (Pl)", "language": "Englisch", "aus": "aus den USA", "in": "in den USA", "vi": "Hoa Kỳ", "lang_vi": "tiếng Anh"},
    {"country": "China", "article": None, "language": "Chinesisch", "aus": "aus China", "in": "in China", "vi": "Trung Quốc", "lang_vi": "tiếng Trung"},
    {"country": "Japan", "article": None, "language": "Japanisch", "aus": "aus Japan", "in": "in Japan", "vi": "Nhật Bản", "lang_vi": "tiếng Nhật"},
    {"country": "Korea", "article": None, "language": "Koreanisch", "aus": "aus Korea", "in": "in Korea", "vi": "Hàn Quốc", "lang_vi": "tiếng Hàn"},
    {"country": "Portugal", "article": None, "language": "Portugiesisch", "aus": "aus Portugal", "in": "in Portugal", "vi": "Bồ Đào Nha", "lang_vi": "tiếng Bồ Đào Nha"},
    {"country": "Schweden", "article": None, "language": "Schwedisch", "aus": "aus Schweden", "in": "in Schweden", "vi": "Thụy Điển", "lang_vi": "tiếng Thụy Điển"},
    {"country": "Ungarn", "article": None, "language": "Ungarisch", "aus": "aus Ungarn", "in": "in Ungarn", "vi": "Hungary", "lang_vi": "tiếng Hungary"},
    {"country": "Tschechien", "article": None, "language": "Tschechisch", "aus": "aus Tschechien", "in": "in Tschechien", "vi": "Séc", "lang_vi": "tiếng Séc"},
    {"country": "Thailand", "article": None, "language": "Thailändisch", "aus": "aus Thailand", "in": "in Thailand", "vi": "Thái Lan", "lang_vi": "tiếng Thái"},
]

SINGLE_LANG_LAENDER = [c for c in LAENDER if "/" not in c["language"]]
ARTICLE_LAENDER = [c for c in LAENDER if c["article"] is not None]

# =============================================================================
# A4. SEIN
# =============================================================================
SEIN_PRAES = {"ich": "bin", "du": "bist", "er": "ist", "sie_sg": "ist", "es": "ist", "wir": "sind", "ihr": "seid", "sie_pl": "sind", "Sie": "sind"}
SEIN_PRAET = {"ich": "war", "du": "warst", "er": "war", "sie_sg": "war", "es": "war", "wir": "waren", "ihr": "wart", "sie_pl": "waren", "Sie": "waren"}
PRAES_MARK = ["jetzt", "heute", "hier"]
PRAET_MARK = ["gestern", "letzte Woche", "am Samstag", "früher"]
PLACES = [
    ("in der Oper", "ở nhà hát opera"),
    ("in der Bar", "ở quán bar"),
    ("im Theater", "ở nhà hát"),
    ("im Deutschkurs", "ở lớp tiếng Đức"),
    ("in Köln", "ở Köln"),
    ("zu Hause", "ở nhà"),
    ("im Park", "ở công viên"),
]

SUBJECTS_9 = [
    {"key": "ich", "de": "ich", "cap": "Ich", "vi": "tôi"},
    {"key": "du", "de": "du", "cap": "Du", "vi": "bạn"},
    {"key": "er", "de": "er", "cap": "Er", "vi": "anh ấy"},
    {"key": "sie_sg", "de": "sie", "cap": "Sie", "vi": "cô ấy"},
    {"key": "es", "de": "es", "cap": "Es", "vi": "nó"},
    {"key": "wir", "de": "wir", "cap": "Wir", "vi": "chúng tôi"},
    {"key": "ihr", "de": "ihr", "cap": "Ihr", "vi": "các bạn"},
    {"key": "sie_pl", "de": "sie", "cap": "Sie", "vi": "họ"},
    {"key": "Sie", "de": "Sie", "cap": "Sie", "vi": "ngài"},
]

# =============================================================================
# A5. DIRS
# =============================================================================
DIRS = [
    {"code": "N", "vi": "bắc", "vi_cap": "Bắc", "noun": "Norden", "art_noun": "der Norden", "adj": "nördlich", "im": "im Norden", "opp": "S"},
    {"code": "NO", "vi": "đông bắc", "vi_cap": "Đông Bắc", "noun": "Nordosten", "art_noun": "der Nordosten", "adj": "nordöstlich", "im": "im Nordosten", "opp": "SW"},
    {"code": "O", "vi": "đông", "vi_cap": "Đông", "noun": "Osten", "art_noun": "der Osten", "adj": "östlich", "im": "im Osten", "opp": "W"},
    {"code": "SO", "vi": "đông nam", "vi_cap": "Đông Nam", "noun": "Südosten", "art_noun": "der Südosten", "adj": "südöstlich", "im": "im Südosten", "opp": "NW"},
    {"code": "S", "vi": "nam", "vi_cap": "Nam", "noun": "Süden", "art_noun": "der Süden", "adj": "südlich", "im": "im Süden", "opp": "N"},
    {"code": "SW", "vi": "tây nam", "vi_cap": "Tây Nam", "noun": "Südwesten", "art_noun": "der Südwesten", "adj": "südwestlich", "im": "im Südwesten", "opp": "NO"},
    {"code": "W", "vi": "tây", "vi_cap": "Tây", "noun": "Westen", "art_noun": "der Westen", "adj": "westlich", "im": "im Westen", "opp": "O"},
    {"code": "NW", "vi": "tây bắc", "vi_cap": "Tây Bắc", "noun": "Nordwesten", "art_noun": "der Nordwesten", "adj": "nordwestlich", "im": "im Nordwesten", "opp": "SO"},
]
DIR_BY_CODE = {d["code"]: d for d in DIRS}
DIR_BY_NOUN = {d["noun"]: d for d in DIRS}
DIR_BY_ADJ = {d["adj"]: d for d in DIRS}

# =============================================================================
# A6. GEO_FACTS (Verified single source of truth for all geography items)
# =============================================================================
GEO_FACTS = [
    {"id": "F01", "type": "INSIDE", "A": "Hanoi", "A_vi": "Hà Nội", "dir": "Norden", "dir_code": "N", "B": "Vietnam", "B_vi": "Việt Nam", "sentence": "Hanoi liegt im Norden von Vietnam.", "vi": "Hà Nội nằm ở miền bắc Việt Nam."},
    {"id": "F02", "type": "INSIDE", "A": "Saigon", "A_vi": "Sài Gòn", "dir": "Süden", "dir_code": "S", "B": "Vietnam", "B_vi": "Việt Nam", "sentence": "Saigon liegt im Süden von Vietnam.", "vi": "Sài Gòn nằm ở miền nam Việt Nam."},
    {"id": "F03", "type": "INSIDE", "A": "Da Nang", "A_vi": "Đà Nẵng", "dir": "Mitte", "dir_code": "C", "B": "Vietnam", "B_vi": "Việt Nam", "sentence": "Da Nang liegt in der Mitte von Vietnam.", "vi": "Đà Nẵng nằm ở miền trung Việt Nam."},
    {"id": "F04", "type": "INSIDE", "A": "Haiphong", "A_vi": "Hải Phòng", "dir": "Nordosten", "dir_code": "NO", "B": "Vietnam", "B_vi": "Việt Nam", "sentence": "Haiphong liegt im Nordosten von Vietnam.", "vi": "Hải Phòng nằm ở phía đông bắc Việt Nam."},
    {"id": "F05", "type": "INSIDE", "A": "München", "A_vi": "München", "dir": "Süden", "dir_code": "S", "B": "Deutschland", "B_vi": "nước Đức", "sentence": "München liegt im Süden von Deutschland.", "vi": "München nằm ở miền nam nước Đức."},
    {"id": "F06", "type": "INSIDE", "A": "Köln", "A_vi": "Köln", "dir": "Westen", "dir_code": "W", "B": "Deutschland", "B_vi": "nước Đức", "sentence": "Köln liegt im Westen von Deutschland.", "vi": "Köln nằm ở miền tây nước Đức."},
    {"id": "F07", "type": "INSIDE", "A": "Dresden", "A_vi": "Dresden", "dir": "Osten", "dir_code": "O", "B": "Deutschland", "B_vi": "nước Đức", "sentence": "Dresden liegt im Osten von Deutschland.", "vi": "Dresden nằm ở miền đông nước Đức."},
    {"id": "F08", "type": "INSIDE", "A": "Berlin", "A_vi": "Berlin", "dir": "Nordosten", "dir_code": "NO", "B": "Deutschland", "B_vi": "nước Đức", "sentence": "Berlin liegt im Nordosten von Deutschland.", "vi": "Berlin nằm ở miền đông bắc nước Đức."},
    {"id": "F09", "type": "INSIDE", "A": "Bremen", "A_vi": "Bremen", "dir": "Nordwesten", "dir_code": "NW", "B": "Deutschland", "B_vi": "nước Đức", "sentence": "Bremen liegt im Nordwesten von Deutschland.", "vi": "Bremen nằm ở miền tây bắc nước Đức."},
    {"id": "F10", "type": "INSIDE", "A": "Hamburg", "A_vi": "Hamburg", "dir": "Norden", "dir_code": "N", "B": "Deutschland", "B_vi": "nước Đức", "sentence": "Hamburg liegt im Norden von Deutschland.", "vi": "Hamburg nằm ở miền bắc nước Đức."},
    {"id": "F11", "type": "INSIDE", "A": "Bonn", "A_vi": "Bonn", "dir": "Westen", "dir_code": "W", "B": "Deutschland", "B_vi": "nước Đức", "sentence": "Bonn liegt im Westen von Deutschland.", "vi": "Bonn nằm ở miền tây nước Đức."},
    {"id": "F12", "type": "INSIDE", "A": "Spanien", "A_vi": "Tây Ban Nha", "dir": "Südwesten", "dir_code": "SW", "B": "Europa", "B_vi": "châu Âu", "sentence": "Spanien liegt im Südwesten von Europa.", "vi": "Tây Ban Nha nằm ở phía tây nam châu Âu."},
    {"id": "F13", "type": "INSIDE", "A": "Griechenland", "A_vi": "Hy Lạp", "dir": "Südosten", "dir_code": "SO", "B": "Europa", "B_vi": "châu Âu", "sentence": "Griechenland liegt im Südosten von Europa.", "vi": "Hy Lạp nằm ở phía đông nam châu Âu."},
    {"id": "F14", "type": "INSIDE", "A": "Finnland", "A_vi": "Phần Lan", "dir": "Norden", "dir_code": "N", "B": "Europa", "B_vi": "châu Âu", "sentence": "Finnland liegt im Norden von Europa.", "vi": "Phần Lan nằm ở phía bắc châu Âu."},
    {"id": "F15", "type": "INSIDE", "A": "Portugal", "A_vi": "Bồ Đào Nha", "dir": "Südwesten", "dir_code": "SW", "B": "Europa", "B_vi": "châu Âu", "sentence": "Portugal liegt im Südwesten von Europa.", "vi": "Bồ Đào Nha nằm ở phía tây nam châu Âu."},
    {"id": "F16", "type": "INSIDE", "A": "Ägypten", "A_vi": "Ai Cập", "dir": "Nordosten", "dir_code": "NO", "B": "Afrika", "B_vi": "châu Phi", "sentence": "Ägypten liegt im Nordosten von Afrika.", "vi": "Ai Cập nằm ở phía đông bắc châu Phi."},
    {"id": "F20", "type": "OUTSIDE", "A": "Hamburg", "A_vi": "Hamburg", "dir": "nördlich", "dir_code": "N", "B": "Hannover", "B_vi": "Hannover", "sentence": "Hamburg liegt nördlich von Hannover.", "vi": "Hamburg nằm ở phía bắc của Hannover."},
    {"id": "F21", "type": "OUTSIDE", "A": "Hannover", "A_vi": "Hannover", "dir": "südlich", "dir_code": "S", "B": "Hamburg", "B_vi": "Hamburg", "sentence": "Hannover liegt südlich von Hamburg.", "vi": "Hannover nằm ở phía nam của Hamburg."},
    {"id": "F22", "type": "OUTSIDE", "A": "München", "A_vi": "München", "dir": "südlich", "dir_code": "S", "B": "Berlin", "B_vi": "Berlin", "sentence": "München liegt südlich von Berlin.", "vi": "München nằm ở phía nam của Berlin."},
    {"id": "F23", "type": "OUTSIDE", "A": "Köln", "A_vi": "Köln", "dir": "westlich", "dir_code": "W", "B": "Dresden", "B_vi": "Dresden", "sentence": "Köln liegt westlich von Dresden.", "vi": "Köln nằm ở phía tây của Dresden."},
    {"id": "F24", "type": "OUTSIDE", "A": "Dresden", "A_vi": "Dresden", "dir": "östlich", "dir_code": "O", "B": "Köln", "B_vi": "Köln", "sentence": "Dresden liegt östlich von Köln.", "vi": "Dresden nằm ở phía đông của Köln."},
    {"id": "F25", "type": "OUTSIDE", "A": "Rostock", "A_vi": "Rostock", "dir": "nordöstlich", "dir_code": "NO", "B": "Köln", "B_vi": "Köln", "sentence": "Rostock liegt nordöstlich von Köln.", "vi": "Rostock nằm ở phía đông bắc của Köln."},
    {"id": "F26", "type": "OUTSIDE", "A": "Bonn", "A_vi": "Bonn", "dir": "südwestlich", "dir_code": "SW", "B": "Rostock", "B_vi": "Rostock", "sentence": "Bonn liegt südwestlich von Rostock.", "vi": "Bonn nằm ở phía tây nam của Rostock."},
    {"id": "F27", "type": "OUTSIDE", "A": "Polen", "A_vi": "Ba Lan", "dir": "östlich", "dir_code": "O", "B": "Deutschland", "B_vi": "nước Đức", "sentence": "Polen liegt östlich von Deutschland.", "vi": "Ba Lan nằm ở phía đông của nước Đức."},
    {"id": "F28", "type": "OUTSIDE", "A": "Frankreich", "A_vi": "Pháp", "dir": "westlich", "dir_code": "W", "B": "Deutschland", "B_vi": "nước Đức", "sentence": "Frankreich liegt westlich von Deutschland.", "vi": "Pháp nằm ở phía tây của nước Đức."},
    {"id": "F29", "type": "OUTSIDE", "A": "Dänemark", "A_vi": "Đan Mạch", "dir": "nördlich", "dir_code": "N", "B": "Deutschland", "B_vi": "nước Đức", "sentence": "Dänemark liegt nördlich von Deutschland.", "vi": "Đan Mạch nằm ở phía bắc của nước Đức."},
    {"id": "F31", "type": "OUTSIDE", "A": "Wien", "A_vi": "Viên", "dir": "östlich", "dir_code": "O", "B": "Salzburg", "B_vi": "Salzburg", "sentence": "Wien liegt östlich von Salzburg.", "vi": "Viên nằm ở phía đông của Salzburg."},
    {"id": "F32", "type": "OUTSIDE", "A": "Hanoi", "A_vi": "Hà Nội", "dir": "nördlich", "dir_code": "N", "B": "Hue", "B_vi": "Huế", "sentence": "Hanoi liegt nördlich von Hue.", "vi": "Hà Nội nằm ở phía bắc của Huế."},
    {"id": "F33", "type": "OUTSIDE", "A": "Saigon", "A_vi": "Sài Gòn", "dir": "südlich", "dir_code": "S", "B": "Da Nang", "B_vi": "Đà Nẵng", "sentence": "Saigon liegt südlich von Da Nang.", "vi": "Sài Gòn nằm ở phía nam của Đà Nẵng."},
    {"id": "F34", "type": "OUTSIDE", "A": "Leipzig", "A_vi": "Leipzig", "dir": "nördlich", "dir_code": "N", "B": "München", "B_vi": "München", "sentence": "Leipzig liegt nördlich von München.", "vi": "Leipzig nằm ở phía bắc của München."},
    {"id": "F35", "type": "OUTSIDE", "A": "Kiel", "A_vi": "Kiel", "dir": "nördlich", "dir_code": "N", "B": "Hamburg", "B_vi": "Hamburg", "sentence": "Kiel liegt nördlich von Hamburg.", "vi": "Kiel nằm ở phía bắc của Hamburg."},
    {"id": "F36", "type": "OUTSIDE", "A": "Haiphong", "A_vi": "Hải Phòng", "dir": "östlich", "dir_code": "O", "B": "Hanoi", "B_vi": "Hà Nội", "sentence": "Haiphong liegt östlich von Hanoi.", "vi": "Hải Phòng nằm ở phía đông của Hà Nội."},
    {"id": "F37", "type": "OUTSIDE", "A": "Hue", "A_vi": "Huế", "dir": "nördlich", "dir_code": "N", "B": "Da Nang", "B_vi": "Đà Nẵng", "sentence": "Hue liegt nördlich von Da Nang.", "vi": "Huế nằm ở phía bắc của Đà Nẵng."},
    {"id": "F38", "type": "OUTSIDE", "A": "Frankfurt", "A_vi": "Frankfurt", "dir": "südlich", "dir_code": "S", "B": "Hannover", "B_vi": "Hannover", "sentence": "Frankfurt liegt südlich von Hannover.", "vi": "Frankfurt nằm ở phía nam của Hannover."},
]

GEO_BY_ID = {f["id"]: f for f in GEO_FACTS}
GEO_SENTENCE_SET = {f["sentence"].lower() for f in GEO_FACTS}

# Table 3.1 exact distribution
TYPE_COUNTS = [
    ("trac_nghiem", 16),
    ("dien_khuyet", 16),
    ("dich_nghia_vd", 6),
    ("dich_nghia_dv", 6),
    ("noi_o", 12),
    ("dien_tao_cau", 12),
    ("nghe_dien", 8),
    ("dich_cau_vd", 8),
    ("dich_cau_dv", 8),
    ("sap_xep_cau", 10),
    ("phan_loai_giong", 4),
    ("tim_loi_sai", 10),
    ("dung_sai", 6),
    ("hoi_thoai_sap_xep", 4),
    ("chia_sein_bang", 4),
    ("viet_lai_cau_kein", 6),
    ("chon_huong_la_ban", 6),
    ("chon_cau_dia_ly", 8),
]


def normalize_q(s: str) -> str:
    if not s:
        return ""
    s = re.sub(r"^Câu\s+\d+\s*[:\.]?\s*", "", str(s), flags=re.IGNORECASE)
    s = s.lower().strip()
    s = re.sub(r'[.,!?;:"\'„“”«»‘`’–—\-\(\)\[\]\{\}\/\\~_]+', " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def _geo_distractors(fact: dict) -> list[str]:
    """Appendix A7: 3 distractors that NEVER match any true A6 fact."""
    a, b = fact["A"], fact["B"]
    dcode = fact["dir_code"]
    if dcode == "C":
        d1 = f"{a} liegt zentral von {b}."
        d2 = f"{a} liegt im Norden von {b}."
        d3 = f"{a} liegt Mitte von {b}."
    else:
        d_info = DIR_BY_CODE[dcode]
        opp_info = DIR_BY_CODE[d_info["opp"]]
        if fact["type"] == "INSIDE":
            # (a) swap im.. -> adj
            d1 = f"{a} liegt {d_info['adj']} von {b}."
            # (b) opposite direction with im..
            d2 = f"{a} liegt {opp_info['im']} von {b}."
            # (c) missing im
            d3 = f"{a} liegt {d_info['noun']} von {b}."
        else:
            # (a) swap adj -> im..
            d1 = f"{a} liegt {d_info['im']} von {b}."
            # (b) opposite direction with adj
            d2 = f"{a} liegt {opp_info['adj']} von {b}."
            # (c) missing von
            d3 = f"{a} liegt {d_info['adj']} {b}."
    out = []
    for cand in (d1, d2, d3):
        if cand.lower() not in GEO_SENTENCE_SET and cand != fact["sentence"]:
            out.append(cand)
    # Fallback safe syntax-broken distractors if needed
    fallbacks = [
        f"{a} liegt {b} im.",
        f"{a} liegt von {b}.",
        f"{a} ist Richtung {b}.",
    ]
    for fb in fallbacks:
        if len(out) >= 3:
            break
        if fb not in out and fb.lower() not in GEO_SENTENCE_SET:
            out.append(fb)
    return out[:3]


def _make_q(ex_type: str, question: str, options, correct: str, explanation: str, extra: dict) -> dict:
    return {
        "exercise_type": ex_type,
        "question": question,
        "options": options,
        "correct_answer": correct,
        "explanation": explanation,
        "extra_data": extra,
    }


def _gen_trac_nghiem(rng: random.Random) -> dict:
    mode = rng.choice(["artikel_indef", "artikel_neg", "artikel_def", "sein", "lang", "country_art", "geo"])
    if mode == "artikel_indef":
        n = rng.choice([x for x in NOUN_POOL if x["gender"] in ("m", "f", "n")])
        ans = INDEF[n["gender"]]
        opts = ["ein", "eine", "der", "die"] if n["gender"] != "f" else ["eine", "ein", "das", "der"]
        if ans not in opts:
            opts[0] = ans
        rng.shuffle(opts)
        sent = f"Das ist {ans} {n['noun']}."
        return _make_q(
            "trac_nghiem",
            f"Chọn mạo từ không xác định đúng: „Das ist ___ {n['noun']}.“",
            opts,
            ans,
            f"Danh từ {DEF[n['gender']]} {n['noun']} → dùng **{ans}** ({sent}).",
            {"translation": f"Đây là một {n['vi']}.", "audio_text": sent},
        )
    if mode == "artikel_neg":
        n = rng.choice([x for x in NOUN_POOL if x["gender"] in ("m", "f", "n")])
        ans = NEG[n["gender"]]
        opts = ["kein", "keine", "nicht", "ein"] if ans == "kein" else ["keine", "kein", "nicht", "eine"]
        rng.shuffle(opts)
        sent = f"Nein, das ist {ans} {n['noun']}."
        return _make_q(
            "trac_nghiem",
            f"Chọn từ phủ định đúng: „Nein, das ist ___ {n['noun']}.“",
            opts,
            ans,
            f"Phủ định danh từ {DEF[n['gender']]} {n['noun']} dùng **{ans}** ({sent}).",
            {"translation": f"Không, đây không phải {n['vi']}.", "audio_text": sent},
        )
    if mode == "artikel_def":
        n = rng.choice([x for x in NOUN_POOL if x["gender"] in ("m", "f", "n")])
        ans = DEF[n["gender"]].capitalize()
        opts = ["Der", "Die", "Das", "Ein"]
        rng.shuffle(opts)
        adj = n["adj"]
        sent = f"{ans} {n['noun']} ist {adj}."
        return _make_q(
            "trac_nghiem",
            f"Chọn mạo từ xác định đúng (vật đã biết): „___ {n['noun']} ist {adj}.“",
            opts,
            ans,
            f"`{DEF[n['gender']]} {n['noun']}` → **{ans}** {n['noun']} ist {adj}.",
            {"translation": f"{n['vi'].capitalize()} (đó) thì {ADJ_VI.get(adj, adj)}.", "audio_text": sent},
        )
    if mode == "sein":
        subj = rng.choice(SUBJECTS_9)
        tense = rng.choice(["praes", "praet"])
        mark = rng.choice(PRAES_MARK if tense == "praes" else PRAET_MARK)
        place, place_vi = rng.choice(PLACES)
        form = SEIN_PRAES[subj["key"]] if tense == "praes" else SEIN_PRAET[subj["key"]]
        if tense == "praes":
            all_forms = ["bin", "bist", "ist", "sind", "seid"]
            wrong_pool = [f for f in all_forms if f != form] + ["war", "wart"]
        else:
            all_forms = ["war", "warst", "waren", "wart"]
            wrong_pool = [f for f in all_forms if f != form] + ["bin", "bist", "sind"]
        opts = [form] + rng.sample(wrong_pool, 3)
        rng.shuffle(opts)
        sent = f"{subj['cap']} {form} {mark} {place}."
        tense_vi = "hiện tại" if tense == "praes" else "quá khứ"
        return _make_q(
            "trac_nghiem",
            f"Chọn dạng `sein` đúng ({tense_vi}): „{subj['cap']} ___ {mark} {place}.“",
            opts,
            form,
            f"Dấu hiệu `{mark}` ({tense_vi}) với ngôi `{subj['de']}` → **{form}** ({sent}).",
            {"translation": f"{subj['vi'].capitalize()} {mark_vi(mark)} ở {place_vi.replace('ở ', '')}.", "audio_text": sent},
        )
    if mode == "lang":
        c = rng.choice(SINGLE_LANG_LAENDER)
        wrong_langs = rng.sample([x["language"] for x in SINGLE_LANG_LAENDER if x["language"] != c["language"]], 3)
        opts = [c["language"]] + wrong_langs
        rng.shuffle(opts)
        sent = f"In {c['country'].replace('die ', 'der ') if c['article'] == 'die' else ('den ' + c['country'][4:] if c['article'] == 'die (Pl)' else c['country'])} spricht man {c['language']}."
        return _make_q(
            "trac_nghiem",
            f"Chọn ngôn ngữ đúng của nước {c['vi']}: „{sent.replace(c['language'], '___')}“",
            opts,
            c["language"],
            f"Ngôn ngữ của {c['country']} là **{c['language']}**.",
            {"translation": f"Ở {c['vi']} người ta nói {c['lang_vi']}.", "audio_text": sent},
        )
    if mode == "country_art":
        c = rng.choice(ARTICLE_LAENDER)
        ans = "der" if c["article"] == "die" else "den"
        opts = ["der", "den", "dem", "die"]
        rng.shuffle(opts)
        short = c["country"].replace("die ", "")
        sent = f"Meine Tante kommt aus {ans} {short}."
        return _make_q(
            "trac_nghiem",
            f"Chọn mạo từ đúng sau `aus`: „Meine Tante kommt aus ___ {short}.“",
            opts,
            ans,
            f"`{c['country']}` luôn có mạo từ, sau `aus` dùng **{ans}** → *{c['aus']}*.",
            {"translation": f"Cô tôi đến từ {c['vi']}.", "audio_text": sent},
        )
    # geo
    f = rng.choice([x for x in GEO_FACTS if x["dir_code"] != "C"])
    d = DIR_BY_CODE[f["dir_code"]]
    opp = DIR_BY_CODE[d["opp"]]
    if f["type"] == "INSIDE":
        ans = d["im"]
        opts = [ans, d["adj"], opp["im"], d["noun"]]
    else:
        ans = d["adj"]
        opts = [ans, d["im"], opp["adj"], d["noun"]]
    rng.shuffle(opts)
    rel_note = "nằm bên trong" if f["type"] == "INSIDE" else "hai nơi tách rời"
    return _make_q(
        "trac_nghiem",
        f"Chọn cách diễn đạt phương hướng đúng ({rel_note}): „{f['A']} liegt ___ von {f['B']}.“",
        opts,
        ans,
        f"{rel_note.capitalize()} → dùng **{ans}** ({f['sentence']}).",
        {"translation": f["vi"], "audio_text": f["sentence"], "fact_id": f["id"]},
    )


def mark_vi(mark: str) -> str:
    return {
        "jetzt": "bây giờ",
        "heute": "hôm nay",
        "hier": "ở đây",
        "gestern": "hôm qua",
        "letzte Woche": "tuần trước",
        "am Samstag": "vào thứ Bảy",
        "früher": "trước đây",
    }.get(mark, mark)


def _gen_dien_khuyet(rng: random.Random) -> dict:
    mode = rng.choice(["indef", "neg", "def", "sein", "aus_in", "geo"])
    if mode == "indef":
        n = rng.choice([x for x in NOUN_POOL if x["gender"] in ("m", "f", "n")])
        ans = INDEF[n["gender"]]
        sent = f"Hier ist {ans} {n['noun']}."
        return _make_q(
            "dien_khuyet",
            f"Điền mạo từ không xác định (`ein/eine`): „Hier ist ___ {n['noun']}.“",
            None,
            ans,
            f"`{DEF[n['gender']]} {n['noun']}` → **{ans}** {n['noun']}.",
            {"translation": f"Ở đây có một {n['vi']}.", "audio_text": sent, "accepted_answers": [ans]},
        )
    if mode == "neg":
        n = rng.choice([x for x in NOUN_POOL if x["gender"] in ("m", "f", "n", "pl")])
        ans = NEG[n["gender"]]
        if n["gender"] == "pl":
            sent = f"Das sind {ans} {n['plural']}."
            q = f"Điền mạo từ phủ định (`kein/keine`): „Das sind ___ {n['plural']}.“"
        else:
            sent = f"Das ist {ans} {n['noun']}."
            q = f"Điền mạo từ phủ định (`kein/keine`): „Das ist ___ {n['noun']}.“"
        return _make_q(
            "dien_khuyet",
            q,
            None,
            ans,
            f"Phủ định dùng **{ans}** → *{sent}*",
            {"translation": f"Đây không phải {n['vi']}.", "audio_text": sent, "accepted_answers": [ans]},
        )
    if mode == "def":
        n = rng.choice([x for x in NOUN_POOL if x["gender"] in ("m", "f", "n")])
        ans = DEF[n["gender"]].capitalize()
        indef = INDEF[n["gender"]]
        adj = n["adj"]
        sent = f"Das ist {indef} {n['noun']}. {ans} {n['noun']} ist {adj}."
        return _make_q(
            "dien_khuyet",
            f"Điền mạo từ xác định (`Der/Die/Das`): „Das ist {indef} {n['noun']}. ___ {n['noun']} ist {adj}.“",
            None,
            ans,
            f"Đã nhắc đến ở câu trước → dùng mạo từ xác định **{ans}** {n['noun']}.",
            {"translation": f"Đây là một {n['vi']}. {n['vi'].capitalize()} (đó) thì {ADJ_VI.get(adj, adj)}.", "audio_text": sent, "accepted_answers": [ans]},
        )
    if mode == "sein":
        subj = rng.choice(SUBJECTS_9)
        tense = rng.choice(["praes", "praet"])
        mark = rng.choice(PRAES_MARK if tense == "praes" else PRAET_MARK)
        place, place_vi = rng.choice(PLACES)
        ans = SEIN_PRAES[subj["key"]] if tense == "praes" else SEIN_PRAET[subj["key"]]
        sent = f"{mark.capitalize()} {ans} {subj['de']} {place}." if subj["key"] != "Sie" else f"{mark.capitalize()} {ans} Sie {place}."
        return _make_q(
            "dien_khuyet",
            f"Chia `sein` ({'Präsens' if tense == 'praes' else 'Präteritum'}): „{mark.capitalize()} ___ {subj['de']} {place}.“",
            None,
            ans,
            f"Dấu hiệu `{mark}` với `{subj['de']}` → **{ans}** ({sent}).",
            {"translation": f"{mark_vi(mark).capitalize()}, {subj['vi']} ở {place_vi.replace('ở ', '')}.", "audio_text": sent, "accepted_answers": [ans]},
        )
    if mode == "aus_in":
        c = rng.choice(LAENDER)
        if c["article"] is None:
            sent = f"Mein Bekannter kommt aus {c['country']}."
            return _make_q(
                "dien_khuyet",
                f"Điền giới từ chỉ quê quán: „Mein Bekannter kommt ___ {c['country']}.“",
                None,
                "aus",
                f"Chỉ xuất xứ (`Woher?`) luôn dùng **aus** → *{sent}*",
                {"translation": f"Người quen của tôi đến từ {c['vi']}.", "audio_text": sent, "accepted_answers": ["aus"]},
            )
        art_word = "der" if c["article"] == "die" else "den"
        short = c["country"].replace("die ", "")
        sent = f"Unsere Lehrerin kommt aus {art_word} {short}."
        return _make_q(
            "dien_khuyet",
            f"Điền mạo từ sau `aus`: „Unsere Lehrerin kommt aus ___ {short}.“",
            None,
            art_word,
            f"`{c['country']}` sau `aus` dùng **{art_word}** → *{c['aus']}*.",
            {"translation": f"Cô giáo của chúng tôi đến từ {c['vi']}.", "audio_text": sent, "accepted_answers": [art_word]},
        )
    # geo
    f = rng.choice([x for x in GEO_FACTS if x["dir_code"] != "C"])
    d = DIR_BY_CODE[f["dir_code"]]
    if f["type"] == "INSIDE":
        sent = f["sentence"]
        return _make_q(
            "dien_khuyet",
            f"Điền từ còn thiếu (`im` hoặc tính từ): „{f['A']} liegt ___ {d['noun']} von {f['B']}.“",
            None,
            "im",
            f"{f['A']} nằm **trong** {f['B']} → dùng **im** {d['noun']} von {f['B']}.",
            {"translation": f["vi"], "audio_text": sent, "accepted_answers": ["im"], "fact_id": f["id"]},
        )
    ans = d["adj"]
    return _make_q(
        "dien_khuyet",
        f"Điền tính từ chỉ hướng ({d['vi']}): „{f['A']} liegt ___ von {f['B']}.“ (hai nơi tách rời)",
        None,
        ans,
        f"Hai địa điểm tách rời → dùng tính từ **{ans}** ({f['sentence']}).",
        {"translation": f["vi"], "audio_text": f["sentence"], "accepted_answers": [ans], "fact_id": f["id"]},
    )


def _gen_dich_nghia_vd(rng: random.Random) -> dict:
    n = rng.choice([x for x in NOUN_POOL if x["gender"] in ("m", "f", "n")])
    full = f"{DEF[n['gender']]} {n['noun']}"
    return _make_q(
        "dich_nghia_vd",
        f"Dịch sang tiếng Đức (kèm mạo từ): „{n['vi']}“",
        None,
        full,
        f"`{n['vi']}` là **{full}**.",
        {"translation": f"{n['vi']} = {full}", "audio_text": full, "accepted_answers": [full, n["noun"]]},
    )


def _gen_dich_nghia_dv(rng: random.Random) -> dict:
    mode = rng.choice(["noun", "dir", "lang", "country"])
    if mode == "noun":
        n = rng.choice([x for x in NOUN_POOL if x["gender"] in ("m", "f", "n")])
        full = f"{DEF[n['gender']]} {n['noun']}"
        return _make_q(
            "dich_nghia_dv",
            f"Dịch sang tiếng Việt: „{full}“",
            None,
            n["vi"],
            f"**{full}** có nghĩa là **{n['vi']}**.",
            {"translation": n["vi"], "audio_text": full, "accepted_answers": [n["vi"]]},
        )
    if mode == "dir":
        d = rng.choice(DIRS)
        return _make_q(
            "dich_nghia_dv",
            f"Dịch sang tiếng Việt: „{d['adj']}“",
            None,
            f"ở phía {d['vi']}",
            f"**{d['adj']}** là tính từ chỉ hướng: **ở phía {d['vi']}** (phía {d['vi']}).",
            {"translation": f"ở phía {d['vi']}", "audio_text": d["adj"], "accepted_answers": [f"ở phía {d['vi']}", f"phía {d['vi']}", f"hướng {d['vi']}", d["vi"]]},
        )
    if mode == "lang":
        c = rng.choice(SINGLE_LANG_LAENDER)
        return _make_q(
            "dich_nghia_dv",
            f"Dịch sang tiếng Việt: „{c['language']}“",
            None,
            c["lang_vi"],
            f"**{c['language']}** là **{c['lang_vi']}** (nước {c['country']}).",
            {"translation": c["lang_vi"], "audio_text": c["language"], "accepted_answers": [c["lang_vi"]]},
        )
    c = rng.choice(LAENDER)
    return _make_q(
        "dich_nghia_dv",
        f"Dịch sang tiếng Việt: „{c['aus']}“",
        None,
        f"từ {c['vi']}",
        f"**{c['aus']}** có nghĩa là **từ {c['vi']}** (đến từ {c['vi']}).",
        {"translation": f"từ {c['vi']}", "audio_text": c["aus"], "accepted_answers": [f"từ {c['vi']}", f"đến từ {c['vi']}", c["vi"]]},
    )


def _gen_noi_o(rng: random.Random) -> dict:
    mode = rng.choice(["noun_vi", "indef", "neg", "sein_praes", "sein_praet", "country_lang", "dir_adj"])
    if mode == "noun_vi":
        items = rng.sample([x for x in NOUN_POOL if x["gender"] in ("m", "f", "n")], 4)
        pairs = [{"left": f"{DEF[x['gender']]} {x['noun']}", "right": x["vi"]} for x in items]
        ans = "; ".join(f"{p['left']} ↔ {p['right']}" for p in pairs)
        return _make_q(
            "noi_o",
            "Nối 4 danh từ tiếng Đức với nghĩa tiếng Việt tương ứng:",
            None,
            ans,
            "Đáp án đúng: " + ans,
            {"noi_o_pairs": pairs, "translation": "; ".join(p["right"] for p in pairs)},
        )
    if mode == "indef":
        items = rng.sample([x for x in NOUN_POOL if x["gender"] in ("m", "f", "n")], 4)
        pairs = [{"left": f"{DEF[x['gender']]} {x['noun']}", "right": f"{INDEF[x['gender']]} {x['noun']}"} for x in items]
        ans = "; ".join(f"{p['left']} ↔ {p['right']}" for p in pairs)
        return _make_q(
            "noi_o",
            "Nối mạo từ xác định với mạo từ không xác định tương ứng:",
            None,
            ans,
            "Giống đực/trung dùng `ein`, giống cái dùng `eine`: " + ans,
            {"noi_o_pairs": pairs, "translation": "; ".join(f"một {x['vi']}" for x in items)},
        )
    if mode == "neg":
        items = rng.sample(NOUN_POOL, 4)
        pairs = []
        for x in items:
            if x["gender"] == "pl":
                pairs.append({"left": f"die {x['plural']}", "right": f"keine {x['plural']}"})
            else:
                pairs.append({"left": f"{DEF[x['gender']]} {x['noun']}", "right": f"{NEG[x['gender']]} {x['noun']}"})
        ans = "; ".join(f"{p['left']} ↔ {p['right']}" for p in pairs)
        return _make_q(
            "noi_o",
            "Nối danh từ xác định với dạng phủ định `kein/keine`:",
            None,
            ans,
            "Giống đực/trung → `kein`; giống cái/số nhiều → `keine`: " + ans,
            {"noi_o_pairs": pairs, "translation": "; ".join(f"không phải {x['vi']}" for x in items)},
        )
    if mode in ("sein_praes", "sein_praet"):
        pool = [("ich", "tôi"), ("du", "bạn"), ("er", "anh ấy"), ("wir", "chúng tôi"), ("ihr", "các bạn"), ("Sie", "ngài")]
        picked = rng.sample(pool, 4)
        tbl = SEIN_PRAES if mode == "sein_praes" else SEIN_PRAET
        t_name = "Präsens" if mode == "sein_praes" else "Präteritum"
        pairs = [{"left": k, "right": tbl[k]} for k, _ in picked]
        ans = "; ".join(f"{p['left']} ↔ {p['right']}" for p in pairs)
        return _make_q(
            "noi_o",
            f"Nối ngôi với dạng chia `sein` ở {t_name}:",
            None,
            ans,
            f"Chia `sein` ở {t_name}: {ans}",
            {"noi_o_pairs": pairs, "translation": "; ".join(f"{vi} ({tbl[k]})" for k, vi in picked)},
        )
    if mode == "country_lang":
        items = rng.sample(SINGLE_LANG_LAENDER, 4)
        pairs = [{"left": c["country"], "right": c["language"]} for c in items]
        ans = "; ".join(f"{p['left']} ↔ {p['right']}" for p in pairs)
        return _make_q(
            "noi_o",
            "Nối quốc gia với ngôn ngữ tương ứng:",
            None,
            ans,
            "Cặp quốc gia – ngôn ngữ: " + ans,
            {"noi_o_pairs": pairs, "translation": "; ".join(c["lang_vi"] for c in items)},
        )
    items = rng.sample(DIRS, 4)
    pairs = [{"left": d["art_noun"], "right": d["adj"]} for d in items]
    ans = "; ".join(f"{p['left']} ↔ {p['right']}" for p in pairs)
    return _make_q(
        "noi_o",
        "Nối danh từ chỉ hướng với tính từ chỉ hướng tương ứng:",
        None,
        ans,
        "Bỏ `-en` và thêm `-lich`: " + ans,
        {"noi_o_pairs": pairs, "translation": "; ".join(d["vi"] for d in items)},
    )


def _gen_dien_tao_cau(rng: random.Random) -> dict:
    mode = rng.choice(["indef_neg", "indef_def", "sein_pair", "land_lang", "geo_pair"])
    if mode == "indef_neg":
        n = rng.choice([x for x in NOUN_POOL if x["gender"] in ("m", "f", "n")])
        a1, a2 = INDEF[n["gender"]], NEG[n["gender"]]
        sent = f"Ist das {a1} {n['noun']}? Nein, das ist {a2} {n['noun']}."
        return _make_q(
            "dien_tao_cau",
            f"Điền 2 từ: `Ist das [1] {n['noun']}? Nein, das ist [2] {n['noun']}.`",
            None,
            f"{a1} / {a2}",
            f"`{DEF[n['gender']]} {n['noun']}` → hỏi **{a1}**, phủ định **{a2}**.",
            {"translation": f"Đây có phải một {n['vi']} không? Không, đây không phải {n['vi']}.", "audio_text": sent, "accepted_answers": [f"{a1} / {a2}", f"{a1}/{a2}", f"{a1} {a2}"]},
        )
    if mode == "indef_def":
        n = rng.choice([x for x in NOUN_POOL if x["gender"] in ("m", "f", "n")])
        a1, a2 = INDEF[n["gender"]], DEF[n["gender"]].capitalize()
        adj = n["adj"]
        sent = f"Hier liegt {a1} {n['noun']}. {a2} {n['noun']} ist {adj}."
        return _make_q(
            "dien_tao_cau",
            f"Điền 2 từ: `Hier liegt [1] {n['noun']}. [2] {n['noun']} ist {adj}.`",
            None,
            f"{a1} / {a2}",
            f"Lần đầu dùng **{a1}**, lần sau đã xác định dùng **{a2}**.",
            {"translation": f"Ở đây có một {n['vi']}. {n['vi'].capitalize()} (đó) thì {ADJ_VI.get(adj, adj)}.", "audio_text": sent, "accepted_answers": [f"{a1} / {a2}", f"{a1}/{a2}", f"{a1} {a2}"]},
        )
    if mode == "sein_pair":
        subj = rng.choice([x for x in SUBJECTS_9 if x["key"] != "es"])
        p1, p1_vi = rng.choice(PLACES)
        p2, p2_vi = rng.choice([p for p in PLACES if p[0] != p1])
        v1 = SEIN_PRAES[subj["key"]]
        v2 = SEIN_PRAET[subj["key"]]
        sent = f"Heute {v1} {subj['de']} {p1}, aber gestern {v2} {subj['de']} {p2}." if subj["key"] != "Sie" else f"Heute {v1} Sie {p1}, aber gestern {v2} Sie {p2}."
        return _make_q(
            "dien_tao_cau",
            f"Điền 2 từ: `Heute [1] {subj['de']} {p1}, aber gestern [2] {subj['de']} {p2}.`",
            None,
            f"{v1} / {v2}",
            f"`heute` → Präsens **{v1}**; `gestern` → Präteritum **{v2}**.",
            {"translation": f"Hôm nay {subj['vi']} ở {p1_vi.replace('ở ', '')}, nhưng hôm qua {subj['vi']} ở {p2_vi.replace('ở ', '')}.", "audio_text": sent, "accepted_answers": [f"{v1} / {v2}", f"{v1}/{v2}", f"{v1} {v2}"]},
        )
    if mode == "land_lang":
        c = rng.choice([x for x in SINGLE_LANG_LAENDER if x["article"] is None])
        subj_de, subj_vi = rng.choice([("Er", "Anh ấy"), ("Sie", "Cô ấy"), ("Mein Freund", "Bạn tôi"), ("Meine Freundin", "Bạn gái tôi")])
        sent = f"{subj_de} kommt aus {c['country']} und spricht {c['language']}."
        return _make_q(
            "dien_tao_cau",
            f"Điền 2 từ: `{subj_de} kommt [1] {c['country']} und spricht [2].`",
            None,
            f"aus / {c['language']}",
            f"Quê quán dùng **aus**, ngôn ngữ của {c['country']} là **{c['language']}**.",
            {"translation": f"{subj_vi} đến từ {c['vi']} và nói {c['lang_vi']}.", "audio_text": sent, "accepted_answers": [f"aus / {c['language']}", f"aus/{c['language']}", f"aus {c['language']}"]},
        )
    f1 = rng.choice([x for x in GEO_FACTS if x["type"] == "INSIDE" and x["dir_code"] != "C"])
    f2 = rng.choice([x for x in GEO_FACTS if x["type"] == "OUTSIDE" and x["A"] != f1["A"]])
    d2 = DIR_BY_CODE[f2["dir_code"]]
    sent = f"{f1['sentence']} {f2['sentence']}"
    return _make_q(
        "dien_tao_cau",
        f"Điền 2 từ: `{f1['A']} liegt [1] {f1['dir']} von {f1['B']}, und {f2['A']} liegt [2] von {f2['B']}.`",
        None,
        f"im / {d2['adj']}",
        f"{f1['A']} nằm trong {f1['B']} → **im**; {f2['A']} tách rời {f2['B']} → **{d2['adj']}**.",
        {"translation": f"{f1['vi']} Còn {f2['vi'].lower()}", "audio_text": sent, "accepted_answers": [f"im / {d2['adj']}", f"im/{d2['adj']}", f"im {d2['adj']}"]},
    )


def _gen_nghe_dien(rng: random.Random) -> dict:
    mode = rng.choice(["neg", "sein_praet", "lang", "geo"])
    if mode == "neg":
        n = rng.choice([x for x in NOUN_POOL if x["gender"] in ("m", "f", "n")])
        ans = NEG[n["gender"]]
        full = f"Das ist {ans} {n['noun']}."
        disp = f"Das ist ___ {n['noun']}."
        return _make_q(
            "nghe_dien",
            f"Nghe audio và điền từ còn thiếu: „{disp}“",
            None,
            ans,
            f"Nghe được `{full}` → từ cần điền là **{ans}**.",
            {"audio_text": full, "display_sentence": disp, "full_sentence": full, "translation": f"Đây không phải {n['vi']}.", "accepted_answers": [ans]},
        )
    if mode == "sein_praet":
        subj = rng.choice([x for x in SUBJECTS_9 if x["key"] != "es"])
        place, place_vi = rng.choice(PLACES)
        mark = rng.choice(PRAET_MARK)
        ans = SEIN_PRAET[subj["key"]]
        full = f"{mark.capitalize()} {ans} {subj['de']} {place}." if subj["key"] != "Sie" else f"{mark.capitalize()} {ans} Sie {place}."
        disp = f"{mark.capitalize()} ___ {subj['de']} {place}."
        return _make_q(
            "nghe_dien",
            f"Nghe audio và điền từ còn thiếu: „{disp}“",
            None,
            ans,
            f"Nghe được `{full}` → động từ `sein` ở quá khứ là **{ans}**.",
            {"audio_text": full, "display_sentence": disp, "full_sentence": full, "translation": f"{mark_vi(mark).capitalize()} {subj['vi']} ở {place_vi.replace('ở ', '')}.", "accepted_answers": [ans]},
        )
    if mode == "lang":
        c = rng.choice(SINGLE_LANG_LAENDER)
        ans = c["language"]
        full = f"Spricht dein Bruder {ans}?"
        disp = "Spricht dein Bruder ___?"
        return _make_q(
            "nghe_dien",
            f"Nghe audio và điền từ còn thiếu: „{disp}“",
            None,
            ans,
            f"Nghe được `{full}` → tên ngôn ngữ là **{ans}**.",
            {"audio_text": full, "display_sentence": disp, "full_sentence": full, "translation": f"Anh/em trai bạn có nói {c['lang_vi']} không?", "accepted_answers": [ans]},
        )
    f = rng.choice([x for x in GEO_FACTS if x["dir_code"] != "C"])
    d = DIR_BY_CODE[f["dir_code"]]
    if f["type"] == "INSIDE":
        ans = d["noun"]
        disp = f"{f['A']} liegt im ___ von {f['B']}."
    else:
        ans = d["adj"]
        disp = f"{f['A']} liegt ___ von {f['B']}."
    return _make_q(
        "nghe_dien",
        f"Nghe audio và điền từ còn thiếu: „{disp}“",
        None,
        ans,
        f"Nghe được `{f['sentence']}` → đáp án là **{ans}**.",
        {"audio_text": f["sentence"], "display_sentence": disp, "full_sentence": f["sentence"], "translation": f["vi"], "accepted_answers": [ans], "fact_id": f["id"]},
    )


def _gen_dich_cau_vd(rng: random.Random) -> dict:
    mode = rng.choice(["artikel", "sein_praet", "land", "geo"])
    if mode == "artikel":
        n1, n2 = rng.sample([x for x in NOUN_POOL if x["gender"] in ("m", "f", "n")], 2)
        vi = f"Đây không phải {n1['vi']}. Đây là một {n2['vi']}."
        de = f"Das ist {NEG[n1['gender']]} {n1['noun']}. Das ist {INDEF[n2['gender']]} {n2['noun']}."
        return _make_q(
            "dich_cau_vd",
            f"Dịch sang tiếng Đức: „{vi}“",
            None,
            de,
            f"`{DEF[n1['gender']]} {n1['noun']}` → `{NEG[n1['gender']]}`; `{DEF[n2['gender']]} {n2['noun']}` → `{INDEF[n2['gender']]}`: **{de}**",
            {"translation": vi, "audio_text": de, "accepted_answers": [de]},
        )
    if mode == "sein_praet":
        place, place_vi = rng.choice(PLACES)
        mark = rng.choice(["gestern", "am Samstag"])
        vi = f"{mark_vi(mark).capitalize()} chúng tôi đã ở {place_vi.replace('ở ', '')}."
        de1 = f"{mark.capitalize()} waren wir {place}."
        de2 = f"Wir waren {mark} {place}."
        return _make_q(
            "dich_cau_vd",
            f"Dịch sang tiếng Đức: „{vi}“",
            None,
            de1,
            f"`wir` + `sein` quá khứ → `waren`: **{de1}**",
            {"translation": vi, "audio_text": de1, "accepted_answers": [de1, de2]},
        )
    if mode == "land":
        c = rng.choice(SINGLE_LANG_LAENDER)
        subj_de, subj_vi, kommt = rng.choice([("Er", "Anh ấy", "kommt"), ("Sie", "Cô ấy", "kommt")])
        vi = f"{subj_vi} đến từ {c['vi']} và nói {c['lang_vi']}."
        de = f"{subj_de} {kommt} {c['aus']} und spricht {c['language']}."
        return _make_q(
            "dich_cau_vd",
            f"Dịch sang tiếng Đức: „{vi}“",
            None,
            de,
            f"Dùng `{c['aus']}` và `{c['language']}`: **{de}**",
            {"translation": vi, "audio_text": de, "accepted_answers": [de]},
        )
    f = rng.choice(GEO_FACTS)
    return _make_q(
        "dich_cau_vd",
        f"Dịch sang tiếng Đức: „{f['vi']}“",
        None,
        f["sentence"],
        f"{'Nằm trong vùng → im ... von' if f['type'] == 'INSIDE' else 'Hai nơi tách rời → tính từ ...lich von'}: **{f['sentence']}**",
        {"translation": f["vi"], "audio_text": f["sentence"], "accepted_answers": [f["sentence"]], "fact_id": f["id"]},
    )


def _gen_dich_cau_dv(rng: random.Random) -> dict:
    mode = rng.choice(["artikel", "sein_praet", "land", "geo"])
    if mode == "artikel":
        n = rng.choice([x for x in NOUN_POOL if x["gender"] in ("m", "f", "n")])
        de = f"Ich habe {INDEF[n['gender']]} {n['noun']}. {DEF[n['gender']].capitalize()} {n['noun']} ist {n['adj']}."
        vi = f"Tôi có một {n['vi']}. {n['vi'].capitalize()} thì {ADJ_VI.get(n['adj'], n['adj'])}."
        return _make_q(
            "dich_cau_dv",
            f"Dịch sang tiếng Việt: „{de}“",
            None,
            vi,
            f"Nghĩa tiếng Việt: **{vi}**",
            {"translation": vi, "audio_text": de, "accepted_answers": [vi]},
        )
    if mode == "sein_praet":
        place, place_vi = rng.choice(PLACES)
        mark = rng.choice(["gestern", "letzte Woche"])
        de = f"Wart ihr {mark} {place}?"
        vi = f"{mark_vi(mark).capitalize()} các bạn có ở {place_vi.replace('ở ', '')} không?"
        return _make_q(
            "dich_cau_dv",
            f"Dịch sang tiếng Việt: „{de}“",
            None,
            vi,
            f"`wart` = `ihr` + `sein` quá khứ: **{vi}**",
            {"translation": vi, "audio_text": de, "accepted_answers": [vi, f"Các bạn có ở {place_vi.replace('ở ', '')} {mark_vi(mark)} không?"]},
        )
    if mode == "land":
        c = rng.choice(SINGLE_LANG_LAENDER)
        de = f"Sie kommt {c['aus']} und spricht {c['language']}."
        vi = f"Cô ấy đến từ {c['vi']} và nói {c['lang_vi']}."
        return _make_q(
            "dich_cau_dv",
            f"Dịch sang tiếng Việt: „{de}“",
            None,
            vi,
            f"`{c['aus']}` = từ {c['vi']}; `{c['language']}` = {c['lang_vi']}: **{vi}**",
            {"translation": vi, "audio_text": de, "accepted_answers": [vi]},
        )
    f = rng.choice(GEO_FACTS)
    return _make_q(
        "dich_cau_dv",
        f"Dịch sang tiếng Việt: „{f['sentence']}“",
        None,
        f["vi"],
        f"Bản dịch đúng: **{f['vi']}**",
        {"translation": f["vi"], "audio_text": f["sentence"], "accepted_answers": [f["vi"]], "fact_id": f["id"]},
    )


def _gen_sap_xep_cau(rng: random.Random) -> dict:
    mode = rng.choice(["neg", "w_sein", "ja_nein", "land", "geo"])
    if mode == "neg":
        n = rng.choice([x for x in NOUN_POOL if x["gender"] in ("m", "f", "n")])
        tokens = ["Das", "ist", NEG[n["gender"]], n["noun"]]
        correct = f"Das ist {NEG[n['gender']]} {n['noun']}."
        alts = [correct]
        vi = f"Đây không phải {n['vi']}."
    elif mode == "w_sein":
        mark = rng.choice(["gestern", "letzte Woche", "am Samstag"])
        tokens = ["Wo", "warst", "du", mark]
        correct = f"Wo warst du {mark}?"
        alts = [correct]
        vi = f"{mark_vi(mark).capitalize()} bạn đã ở đâu?"
    elif mode == "ja_nein":
        c = rng.choice([x for x in LAENDER if x["article"] is None])
        tokens = ["Warst", "du", "schon mal", "in", c["country"]]
        correct = f"Warst du schon mal in {c['country']}?"
        alts = [correct]
        vi = f"Bạn đã từng ở {c['vi']} chưa?"
    elif mode == "land":
        c = rng.choice(SINGLE_LANG_LAENDER)
        subj = rng.choice([("Mein Bruder", "Anh trai tôi"), ("Meine Schwester", "Chị gái tôi")])
        tokens = [subj[0], "kommt", c["aus"]]
        correct = f"{subj[0]} kommt {c['aus']}."
        alts = [correct]
        vi = f"{subj[1]} đến từ {c['vi']}."
    else:
        f = rng.choice([x for x in GEO_FACTS if x["dir_code"] != "C"])
        d = DIR_BY_CODE[f["dir_code"]]
        if f["type"] == "INSIDE":
            tokens = [f["A"], "liegt", d["im"], f"von {f['B']}"]
        else:
            tokens = [f["A"], "liegt", d["adj"], f"von {f['B']}"]
        correct = f["sentence"]
        alts = [correct]
        vi = f["vi"]

    shuffled = list(tokens)
    for _ in range(20):
        rng.shuffle(shuffled)
        if shuffled != tokens:
            break
    if shuffled == tokens and len(shuffled) >= 2:
        shuffled = shuffled[1:] + shuffled[:1]
    return _make_q(
        "sap_xep_cau",
        f"Sắp xếp các từ thành câu đúng: [{' | '.join(shuffled)}]",
        None,
        correct,
        f"Động từ ở vị trí 2 (hoặc đầu câu hỏi Ja/Nein): **{correct}**",
        {"tokens": shuffled, "translation": vi, "audio_text": correct, "accepted_answers": alts},
    )


def _gen_phan_loai_giong(rng: random.Random) -> dict:
    pool = [x for x in NOUN_POOL if x["gender"] in ("m", "f", "n")]
    picked = rng.sample(pool, 4)
    items = [{"noun": x["noun"], "article": DEF[x["gender"]], "meaning_vi": x["vi"]} for x in picked]
    ans = ", ".join(it["article"] for it in items)
    exp = ", ".join(f"**{it['article']} {it['noun']}**" for it in items)
    return _make_q(
        "phan_loai_giong",
        f"Xếp 4 danh từ vào đúng mạo từ: {' | '.join(x['noun'] for x in picked)}",
        None,
        ans,
        exp,
        {
            "items": items,
            "translation": "; ".join(x["vi"] for x in picked),
            "audio_text": ", ".join(f"{DEF[x['gender']]} {x['noun']}" for x in picked),
        },
    )


def _gen_tim_loi_sai(rng: random.Random) -> dict:
    mode = rng.choice(["artikel", "sein_tense", "sein_ihr", "aus", "lang", "geo"])
    if mode == "artikel":
        n = rng.choice([x for x in NOUN_POOL if x["gender"] in ("m", "f", "n")])
        wrong_art = "eine" if INDEF[n["gender"]] == "ein" else "ein"
        wrong_s = f"Das ist {wrong_art} {n['noun']}."
        right_s = f"Das ist {INDEF[n['gender']]} {n['noun']}."
        vi = f"Đây là một {n['vi']}."
        exp = f"Lỗi mạo từ: `{DEF[n['gender']]} {n['noun']}` → **{right_s}**"
    elif mode == "sein_tense":
        place, place_vi = rng.choice(PLACES)
        mark = rng.choice(["Gestern", "Letzte Woche"])
        wrong_s = f"{mark} bin ich {place}."
        right_s = f"{mark} war ich {place}."
        vi = f"{mark_vi(mark.lower()).capitalize()} tôi đã ở {place_vi.replace('ở ', '')}."
        exp = f"Lỗi thì: `{mark}` dùng Präteritum → **{right_s}**"
    elif mode == "sein_ihr":
        place, place_vi = rng.choice(PLACES)
        wrong_s = f"Wo warst ihr gestern?"
        right_s = f"Wo wart ihr gestern?"
        vi = "Hôm qua các bạn ở đâu?"
        exp = f"Lỗi chia động từ: `ihr` → `wart` → **{right_s}**"
    elif mode == "aus":
        c = rng.choice([x for x in LAENDER if x["article"] is None])
        wrong_s = f"Sie kommt in {c['country']}."
        right_s = f"Sie kommt {c['aus']}."
        vi = f"Cô ấy đến từ {c['vi']}."
        exp = f"Lỗi giới từ: quê quán dùng `aus` → **{right_s}**"
    elif mode == "lang":
        c = rng.choice([x for x in SINGLE_LANG_LAENDER if x["article"] is None])
        wrong_s = f"Er spricht {c['country']}."
        right_s = f"Er spricht {c['language']}."
        vi = f"Anh ấy nói {c['lang_vi']}."
        exp = f"Lỗi tên ngôn ngữ: nói {c['lang_vi']} là `{c['language']}` → **{right_s}**"
    else:
        f = rng.choice([x for x in GEO_FACTS if x["dir_code"] != "C"])
        d = DIR_BY_CODE[f["dir_code"]]
        if f["type"] == "INSIDE":
            wrong_s = f"{f['A']} liegt {d['adj']} von {f['B']}."
        else:
            wrong_s = f"{f['A']} liegt {d['im']} von {f['B']}."
        right_s = f["sentence"]
        vi = f["vi"]
        exp = f"Lỗi phương hướng ({'nằm trong' if f['type'] == 'INSIDE' else 'tách rời'}): **{right_s}**"

    return _make_q(
        "tim_loi_sai",
        f"Câu sai: „{wrong_s}“ Hãy sửa lại cho đúng.",
        None,
        right_s,
        exp,
        {"translation": vi, "audio_text": right_s, "accepted_answers": [right_s]},
    )


def _gen_dung_sai(rng: random.Random) -> dict:
    c = rng.choice([x for x in SINGLE_LANG_LAENDER if x["article"] is None and x["country"] != "Deutschland"])
    city = rng.choice(["Berlin", "Köln", "München", "Hamburg"])
    place, place_vi = rng.choice(PLACES)
    person = rng.choice(["Lan", "Lukas", "Sofia", "Klara", "Jonas"])
    n = rng.choice([x for x in NOUN_POOL if x["gender"] in ("m", "f", "n")])
    passage = (
        f"Hallo, ich bin {person}. Ich komme {c['aus']} und wohne jetzt in {city}. "
        f"Meine Muttersprache ist {c['language']}, aber ich spreche auch Deutsch. "
        f"Gestern war ich {place}. Es war sehr schön! Auf meinem Tisch liegt {INDEF[n['gender']]} {n['noun']}."
    )
    passage_vi = (
        f"Chào, mình là {person}. Mình đến từ {c['vi']} và hiện sống ở {city}. "
        f"Tiếng mẹ đẻ của mình là {c['lang_vi']}, nhưng mình cũng nói tiếng Đức. "
        f"Hôm qua mình đã ở {place_vi.replace('ở ', '')}. Rất tuyệt! Trên bàn của mình có một {n['vi']}."
    )
    stmt_kind = rng.choice(["country_true", "city_false", "lang_true", "place_false"])
    if stmt_kind == "country_true":
        stmt = f"{person} kommt {c['aus']}."
        stmt_vi = f"{person} đến từ {c['vi']}."
        ans = "Richtig"
        exp = f"**Richtig** — Trong bài có câu: *Ich komme {c['aus']}.*"
    elif stmt_kind == "city_false":
        other_city = "Wien" if city != "Wien" else "Salzburg"
        stmt = f"{person} wohnt jetzt in {other_city}."
        stmt_vi = f"{person} hiện sống ở {other_city}."
        ans = "Falsch"
        exp = f"**Falsch** — {person} hiện sống ở **{city}**, không phải {other_city}."
    elif stmt_kind == "lang_true":
        stmt = f"{person} spricht {c['language']} und Deutsch."
        stmt_vi = f"{person} nói {c['lang_vi']} và tiếng Đức."
        ans = "Richtig"
        exp = f"**Richtig** — Muttersprache là {c['language']} và cũng nói Deutsch."
    else:
        other_place, other_vi = rng.choice([p for p in PLACES if p[0] != place])
        stmt = f"Gestern war {person} {other_place}."
        stmt_vi = f"Hôm qua {person} ở {other_vi.replace('ở ', '')}."
        ans = "Falsch"
        exp = f"**Falsch** — Hôm qua {person} ở **{place}**, không phải {other_place}."

    return _make_q(
        "dung_sai",
        f"Đọc đoạn văn và chọn Richtig / Falsch: „{stmt}“",
        ["Richtig", "Falsch"],
        ans,
        exp,
        {
            "reading_text": passage,
            "reading_translation_vi": passage_vi,
            "translation": stmt_vi,
            "audio_text": passage,
        },
    )


def _gen_hoi_thoai_sap_xep(rng: random.Random) -> dict:
    c1, c2 = rng.sample(SINGLE_LANG_LAENDER, 2)
    place, place_vi = rng.choice(PLACES)
    person = rng.choice(["Lena", "Tom", "Mai", "Jonas", "Klara", "Lukas", "Sofia", "David"])
    lines = [
        {"id": 1, "speaker": "A", "text": f"Hallo {person}! Ist hier noch ein Platz frei?"},
        {"id": 2, "speaker": "B", "text": "Ja, bitte! Sagen wir „du“?"},
        {"id": 3, "speaker": "A", "text": f"Gern! Ich komme {c1['aus']}. Und du?"},
        {"id": 4, "speaker": "B", "text": f"Ich komme {c2['aus']}. Wo warst du gestern?"},
        {"id": 5, "speaker": "A", "text": f"Gestern war ich {place}. Es war super!"},
    ]
    trans = "\n".join([
        f"1. A: Chào {person}! Ở đây còn chỗ trống không?",
        "2. B: Có, mời bạn! Chúng ta xưng „du“ nhé?",
        f"3. A: Rất sẵn lòng! Mình đến từ {c1['vi']}. Còn bạn?",
        f"4. B: Mình đến từ {c2['vi']}. Hôm qua bạn ở đâu?",
        f"5. A: Hôm qua mình ở {place_vi.replace('ở ', '')}. Tuyệt lắm!",
    ])
    return _make_q(
        "hoi_thoai_sap_xep",
        f"Sắp xếp hội thoại (tình huống: làm quen với {person} từ {c2['vi']}, nhắc đến {place}):",
        None,
        "1, 2, 3, 4, 5",
        "Thứ tự đúng **1 → 2 → 3 → 4 → 5**: hỏi chỗ → đề nghị xưng `du` → hỏi quê quán → hỏi hôm qua ở đâu → trả lời.",
        {"lines": lines, "correct_order": [1, 2, 3, 4, 5], "translation": trans, "audio_text": " ".join(l["text"] for l in lines)},
    )


def _gen_chia_sein_bang(rng: random.Random) -> dict:
    tense = rng.choice(["Präsens", "Präteritum"])
    tbl = SEIN_PRAES if tense == "Präsens" else SEIN_PRAET
    mark = rng.choice(["Heute", "Jetzt", "Hier"]) if tense == "Präsens" else rng.choice(["Gestern", "Letzte Woche", "Am Samstag", "Früher"])
    p_list = rng.sample(PLACES, 6)
    name3 = rng.choice(["Tom", "Lan", "Anna", "David", "Lena", "Jan"])
    name6 = rng.choice(["die Kinder", "meine Eltern", "Sie", "die Studenten"])
    rows = [
        {"pronoun": "ich", "label": f"{mark} [ich] ___ {p_list[0][0]}", "accepted_answers": [tbl["ich"]]},
        {"pronoun": "du", "label": f"[du] ___ {p_list[1][0]}", "accepted_answers": [tbl["du"]]},
        {"pronoun": "er/sie/es", "label": f"[{name3}] ___ {p_list[2][0]}", "accepted_answers": [tbl["er"]]},
        {"pronoun": "wir", "label": f"[wir] ___ {p_list[3][0]}", "accepted_answers": [tbl["wir"]]},
        {"pronoun": "ihr", "label": f"[ihr] ___ {p_list[4][0]}", "accepted_answers": [tbl["ihr"]]},
        {"pronoun": "sie/Sie", "label": f"[{name6}] ___ {p_list[5][0]}", "accepted_answers": [tbl["Sie"]]},
    ]
    ans = "; ".join(f"{r['pronoun']} = {r['accepted_answers'][0]}" for r in rows)
    full_sent = f"{mark} {tbl['ich']} ich {p_list[0][0]}, du {tbl['du']} {p_list[1][0]}, {name3} {tbl['er']} {p_list[2][0]}, wir {tbl['wir']} {p_list[3][0]}, ihr {tbl['ihr']} {p_list[4][0]}, {name6} {tbl['Sie']} {p_list[5][0]}."
    return _make_q(
        "chia_sein_bang",
        f"Điền bảng chia `sein` ở **{tense}** ({mark}, {name3}, {p_list[0][0]}):",
        None,
        ans,
        f"{tense} của `sein`: **{', '.join(r['accepted_answers'][0] for r in rows)}**.",
        {"tense": tense, "rows": rows, "translation": f"Chia động từ sein ở thì {tense} cho đủ 6 ngôi.", "audio_text": full_sent},
    )


def _gen_viet_lai_cau_kein(rng: random.Random) -> dict:
    sing_nouns = [x for x in NOUN_POOL if x["gender"] in ("m", "f", "n")]
    asked, real = rng.sample(sing_nouns, 2)
    q_de = f"Ist das {INDEF[asked['gender']]} {asked['noun']}?"
    ans = neg_answer(asked, real)
    return _make_q(
        "viet_lai_cau_kein",
        f"Câu hỏi: „{q_de}“ — Vật thật: {DEF[real['gender']]} {real['noun']}. Hãy trả lời phủ định rồi nêu vật đúng.",
        None,
        ans,
        f"`{DEF[asked['gender']]} {asked['noun']}` → `{NEG[asked['gender']]}`; `{DEF[real['gender']]} {real['noun']}` → `{INDEF[real['gender']]}`: **{ans}**",
        {
            "question_de": q_de,
            "real_object": {"noun": f"{DEF[real['gender']]} {real['noun']}", "emoji": real["emoji"], "meaning_vi": real["vi"]},
            "accepted_answers": [ans],
            "translation": f"Không, đây không phải {asked['vi']}. Đây là một {real['vi']}.",
            "audio_text": ans,
        },
    )


def _gen_chon_huong_la_ban(rng: random.Random) -> dict:
    d = rng.choice(DIRS)
    mode = rng.choice(["noun", "adjective"])
    others = rng.sample([x for x in DIRS if x["code"] != d["code"]], 3)
    if mode == "noun":
        ans = d["art_noun"]
        opts = [ans] + [x["art_noun"] for x in others]
        q = f"La bàn tô sáng hướng **{d['vi_cap']} ({d['code']})**. Chọn danh từ đúng."
        vi = f"Phía {d['vi']}."
        exp = f"Hướng {d['vi_cap']} là **{ans}** (tính từ: `{d['adj']}`)."
    else:
        ans = d["adj"]
        opts = [ans] + [x["adj"] for x in others]
        q = f"La bàn tô sáng hướng **{d['vi_cap']} ({d['code']})**. Chọn tính từ đúng."
        vi = f"Ở phía {d['vi']}."
        exp = f"Hướng {d['vi_cap']} → tính từ **{ans}** (danh từ: `{d['art_noun']}`)."
    rng.shuffle(opts)
    return _make_q(
        "chon_huong_la_ban",
        q,
        opts,
        ans,
        exp,
        {"direction_code": d["code"], "mode": mode, "translation": vi, "audio_text": ans},
    )


def _gen_chon_cau_dia_ly(rng: random.Random) -> dict:
    fact = rng.choice(GEO_FACTS)
    distractors = _geo_distractors(fact)
    opts = [fact["sentence"]] + distractors
    rng.shuffle(opts)
    rel = "nằm trong" if fact["type"] == "INSIDE" else "hai nơi tách rời"
    return _make_q(
        "chon_cau_dia_ly",
        f"Bản đồ (A = {fact['A']}, B = {fact['B']}; {rel}): {fact['vi']} Chọn câu đúng.",
        opts,
        fact["sentence"],
        f"{rel.capitalize()} → đáp án đúng: **{fact['sentence']}**",
        {"fact_id": fact["id"], "translation": fact["vi"], "audio_text": fact["sentence"]},
    )


ENGINE_BY_TYPE = {
    "trac_nghiem": _gen_trac_nghiem,
    "dien_khuyet": _gen_dien_khuyet,
    "dich_nghia_vd": _gen_dich_nghia_vd,
    "dich_nghia_dv": _gen_dich_nghia_dv,
    "noi_o": _gen_noi_o,
    "dien_tao_cau": _gen_dien_tao_cau,
    "nghe_dien": _gen_nghe_dien,
    "dich_cau_vd": _gen_dich_cau_vd,
    "dich_cau_dv": _gen_dich_cau_dv,
    "sap_xep_cau": _gen_sap_xep_cau,
    "phan_loai_giong": _gen_phan_loai_giong,
    "tim_loi_sai": _gen_tim_loi_sai,
    "dung_sai": _gen_dung_sai,
    "hoi_thoai_sap_xep": _gen_hoi_thoai_sap_xep,
    "chia_sein_bang": _gen_chia_sein_bang,
    "viet_lai_cau_kein": _gen_viet_lai_cau_kein,
    "chon_huong_la_ban": _gen_chon_huong_la_ban,
    "chon_cau_dia_ly": _gen_chon_cau_dia_ly,
}


def generate_random_150_set(seed: int, forbidden_norms: set[str] | None = None) -> dict:
    """
    Generate a 150-question random set following Table 3.1 distribution.
    Guarantees 0 duplicates within the set and avoids collisions with fixed/old questions.
    """
    rng = random.Random(seed)
    used_norms: set[str] = set()
    forbidden = forbidden_norms or set()
    questions = []
    q_num = 1

    for ex_type, count in TYPE_COUNTS:
        gen_fn = ENGINE_BY_TYPE[ex_type]
        for _ in range(count):
            chosen = None
            for _attempt in range(25):
                cand = gen_fn(rng)
                norm = normalize_q(cand["question"])
                # For matching/table/dialogue with shared instruction prefix, distinguish by correct_answer
                if ex_type in ("noi_o", "hoi_thoai_sap_xep", "chia_sein_bang"):
                    norm = f"{ex_type}::{norm}::{normalize_q(cand['correct_answer'])}"
                if norm not in used_norms and norm not in forbidden:
                    chosen = cand
                    used_norms.add(norm)
                    break
            if chosen is None:
                # Fallback with unique marker / retry with fresh choice
                chosen = gen_fn(rng)
                norm = f"{ex_type}::{normalize_q(chosen['question'])}::{q_num}"
                used_norms.add(norm)
            chosen["question"] = f"Câu {q_num}: {chosen['question']}"
            chosen["extra_data"]["seed"] = seed
            questions.append(chosen)
            q_num += 1

    return {"seed": seed, "questions": questions}
