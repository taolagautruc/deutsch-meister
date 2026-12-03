# -*- coding: utf-8 -*-
"""
Single Source of Truth & Random Engine (E1-E3) cho Bài 16 (§8 + §9 - Ôn tập A1):
Wegbeschreibung · Modalverben (wollen, müssen, können) · Perfekt (haben / sein & Partizip II)
"""
from __future__ import annotations

import json
import random
import re

# =============================================================================
# 4.2. DỮ LIỆU NGUỒN CHUẨN (SINGLE SOURCE OF TRUTH)
# =============================================================================

MODAL_CONJ = {
    "wollen": {"ich": "will", "du": "willst", "er": "will", "wir": "wollen", "ihr": "wollt", "sie": "wollen"},
    "können": {"ich": "kann", "du": "kannst", "er": "kann", "wir": "können", "ihr": "könnt", "sie": "können"},
    "müssen": {"ich": "muss", "du": "musst", "er": "muss", "wir": "müssen", "ihr": "müsst", "sie": "müssen"},
}

HABEN_PRES = {"ich": "habe", "du": "hast", "er": "hat", "wir": "haben", "ihr": "habt", "sie": "haben"}
SEIN_PRES = {"ich": "bin", "du": "bist", "er": "ist", "wir": "sind", "ihr": "seid", "sie": "sind"}

PERF_VERBS = {
    # inf: (aux, partizip_ii, rule_type, meaning_vi)
    "machen": ("haben", "gemacht", "reg", "làm"),
    "arbeiten": ("haben", "gearbeitet", "reg_t", "làm việc"),
    "lernen": ("haben", "gelernt", "reg", "học"),
    "hören": ("haben", "gehört", "reg", "nghe"),
    "fotografieren": ("haben", "fotografiert", "ieren", "chụp ảnh"),
    "studieren": ("haben", "studiert", "ieren", "học đại học"),
    "essen": ("haben", "gegessen", "irreg", "ăn"),
    "finden": ("haben", "gefunden", "irreg", "tìm thấy"),
    "sprechen": ("haben", "gesprochen", "irreg", "nói chuyện"),
    "lesen": ("haben", "gelesen", "irreg", "đọc"),
    "schlafen": ("haben", "geschlafen", "irreg", "ngủ"),
    "geben": ("haben", "gegeben", "irreg", "đưa"),
    "gehen": ("sein", "gegangen", "irreg", "đi bộ"),
    "fahren": ("sein", "gefahren", "irreg", "đi xe"),
    "laufen": ("sein", "gelaufen", "irreg", "chạy"),
    "kommen": ("sein", "gekommen", "irreg", "đến"),
    "fliegen": ("sein", "geflogen", "irreg", "bay"),
    "bleiben": ("sein", "geblieben", "irreg", "ở lại"),
}

# 20 động từ trọng tâm mục 1.1 (dùng cho QA & đối chiếu bảng)
VERBS_20 = [
    ("wollen", "Modal", "muốn", {"ich": "will", "du": "willst", "er_sie_es": "will", "wir": "wollen", "ihr": "wollt", "sie_Sie": "wollen"}, "hat gewollt", "Mein Bruder will in Berlin studieren.", "Anh trai tôi muốn học đại học ở Berlin."),
    ("müssen", "Modal", "phải", {"ich": "muss", "du": "musst", "er_sie_es": "muss", "wir": "müssen", "ihr": "müsst", "sie_Sie": "müssen"}, "hat gemusst", "Wir müssen heute früh aufstehen.", "Hôm nay chúng tôi phải dậy sớm."),
    ("können", "Modal", "có thể", {"ich": "kann", "du": "kannst", "er_sie_es": "kann", "wir": "können", "ihr": "könnt", "sie_Sie": "können"}, "hat gekonnt", "Kannst du mir bitte helfen?", "Bạn có thể giúp tôi không?"),
    ("machen", "Quy tắc", "làm", {"ich": "mache", "du": "machst", "er_sie_es": "macht", "wir": "machen", "ihr": "macht", "sie_Sie": "machen"}, "hat gemacht", "Julia hat eine Prüfung gemacht.", "Julia đã làm một bài kiểm tra."),
    ("arbeiten", "Quy tắc (-t)", "làm việc", {"ich": "arbeite", "du": "arbeitest", "er_sie_es": "arbeitet", "wir": "arbeiten", "ihr": "arbeitet", "sie_Sie": "arbeiten"}, "hat gearbeitet", "Ich habe bei einer Bank gearbeitet.", "Tôi đã làm việc tại một ngân hàng."),
    ("lernen", "Quy tắc", "học", {"ich": "lerne", "du": "lernst", "er_sie_es": "lernt", "wir": "lernen", "ihr": "lernt", "sie_Sie": "lernen"}, "hat gelernt", "Hannes hat gestern Englisch gelernt.", "Hôm qua Hannes đã học tiếng Anh."),
    ("hören", "Quy tắc", "nghe", {"ich": "höre", "du": "hörst", "er_sie_es": "hört", "wir": "hören", "ihr": "hört", "sie_Sie": "hören"}, "hat gehört", "Hast du heute Musik gehört?", "Hôm nay bạn có nghe nhạc không?"),
    ("fotografieren", "Đuôi -ieren", "chụp ảnh", {"ich": "fotografiere", "du": "fotografierst", "er_sie_es": "fotografiert", "wir": "fotografieren", "ihr": "fotografiert", "sie_Sie": "fotografieren"}, "hat fotografiert", "Frau Müller hat die Blumen fotografiert.", "Bà Müller đã chụp ảnh những bông hoa."),
    ("studieren", "Đuôi -ieren", "học đại học", {"ich": "studiere", "du": "studierst", "er_sie_es": "studiert", "wir": "studieren", "ihr": "studiert", "sie_Sie": "studieren"}, "hat studiert", "Meine Schwester hat in München studiert.", "Chị gái tôi đã học đại học ở München."),
    ("wiederholen", "Không tách", "nhắc lại", {"ich": "wiederhole", "du": "wiederholst", "er_sie_es": "wiederholt", "wir": "wiederholen", "ihr": "wiederholt", "sie_Sie": "wiederholen"}, "hat wiederholt", "Können Sie das bitte wiederholen?", "Ngài có thể nhắc lại điều đó không?"),
    ("gehen", "BQT (sein)", "đi (bộ)", {"ich": "gehe", "du": "gehst", "er_sie_es": "geht", "wir": "gehen", "ihr": "geht", "sie_Sie": "gehen"}, "ist gegangen", "Ich bin gestern ins Kino gegangen.", "Hôm qua tôi đã đi xem phim."),
    ("fahren", "BQT (sein)", "đi (xe), lái xe", {"ich": "fahre", "du": "fährst", "er_sie_es": "fährt", "wir": "fahren", "ihr": "fahrt", "sie_Sie": "fahren"}, "ist gefahren", "Wir sind nach Hamburg gefahren.", "Chúng tôi đã đi đến Hamburg."),
    ("laufen", "BQT (sein)", "chạy, đi bộ", {"ich": "laufe", "du": "läufst", "er_sie_es": "läuft", "wir": "laufen", "ihr": "lauft", "sie_Sie": "laufen"}, "ist gelaufen", "Die Kinder sind zur Schule gelaufen.", "Bọn trẻ đã chạy đến trường."),
    ("kommen", "BQT (sein)", "đến", {"ich": "komme", "du": "kommst", "er_sie_es": "kommt", "wir": "kommen", "ihr": "kommt", "sie_Sie": "kommen"}, "ist gekommen", "Wann bist du nach Deutschland gekommen?", "Bạn đã đến Đức khi nào?"),
    ("essen", "BQT (haben)", "ăn", {"ich": "esse", "du": "isst", "er_sie_es": "isst", "wir": "essen", "ihr": "esst", "sie_Sie": "essen"}, "hat gegessen", "Herr Meier hat einen Kuchen gegessen.", "Ông Meier đã ăn một chiếc bánh ngọt."),
    ("finden", "BQT (haben)", "tìm thấy", {"ich": "finde", "du": "findest", "er_sie_es": "findet", "wir": "finden", "ihr": "findet", "sie_Sie": "finden"}, "hat gefunden", "Sie hat ihre Brille gefunden.", "Cô ấy đã tìm thấy chiếc kính của mình."),
    ("sprechen", "BQT (haben)", "nói chuyện", {"ich": "spreche", "du": "sprichst", "er_sie_es": "spricht", "wir": "sprechen", "ihr": "sprecht", "sie_Sie": "sprechen"}, "hat gesprochen", "Wir haben mit Julia gesprochen.", "Chúng tôi đã nói chuyện với Julia."),
    ("lesen", "BQT (haben)", "đọc", {"ich": "lese", "du": "liest", "er_sie_es": "liest", "wir": "lesen", "ihr": "lest", "sie_Sie": "lesen"}, "hat gelesen", "Das Mädchen hat das Buch gelesen.", "Cô bé đã đọc quyển sách."),
    ("schlafen", "BQT (haben)", "ngủ", {"ich": "schlafe", "du": "schläfst", "er_sie_es": "schläft", "wir": "schlafen", "ihr": "schlaft", "sie_Sie": "schlafen"}, "hat geschlafen", "Haben Sie gut geschlafen?", "Ngài có ngủ ngon không?"),
    ("geben", "BQT (haben)", "đưa, cho", {"ich": "gebe", "du": "gibst", "er_sie_es": "gibt", "wir": "geben", "ihr": "gebt", "sie_Sie": "geben"}, "hat gegeben", "Hast du dem Lehrer den Test gegeben?", "Bạn đã nộp bài kiểm tra cho thầy giáo chưa?"),
]

# 40 thẻ danh từ mục 1.2: (word, article, plural, meaning_vi, example_de, example_vi)
VOCABS_40 = [
    # Chủ đề A: Chỉ đường & Địa điểm trong thành phố (20 thẻ)
    ("Kreuzung", "die", "die Kreuzungen", "ngã tư", "An der Kreuzung gehen Sie rechts.", "Ở ngã tư ngài rẽ phải."),
    ("Brücke", "die", "die Brücken", "cây cầu", "Gehen Sie geradeaus über die Brücke.", "Ngài đi thẳng qua cây cầu."),
    ("Straße", "die", "die Straßen", "con đường", "Nehmen Sie die zweite Straße rechts.", "Ngài rẽ vào con đường thứ hai bên phải."),
    ("Ampel", "die", "die Ampeln", "đèn giao thông", "An der Ampel gehen Sie links.", "Ở đèn giao thông ngài rẽ trái."),
    ("Bahnhof", "der", "die Bahnhöfe", "nhà ga", "Entschuldigung, wo ist der Bahnhof?", "Xin lỗi, nhà ga ở đâu ạ?"),
    ("Park", "der", "die Parks", "công viên", "Da vorne ist der Park.", "Phía trước là công viên."),
    ("Kino", "das", "die Kinos", "rạp chiếu phim", "Wir sind gestern ins Kino gegangen.", "Hôm qua chúng tôi đã đi rạp chiếu phim."),
    ("Hotel", "das", "die Hotels", "khách sạn", "Ich suche das Hotel Zentral.", "Tôi đang tìm khách sạn Zentral."),
    ("Fischmarkt", "der", "die Fischmärkte", "chợ cá", "Der Fischmarkt ist gleich hier links.", "Chợ cá ở ngay bên trái đây."),
    ("Bank", "die", "die Banken", "ngân hàng", "Mein Vater arbeitet bei einer Bank.", "Bố tôi làm việc ở một ngân hàng."),
    ("Apotheke", "die", "die Apotheken", "hiệu thuốc", "Die Apotheke ist neben dem Park.", "Hiệu thuốc nằm cạnh công viên."),
    ("Post", "die", "nur Sg.", "bưu điện", "Gehen Sie geradeaus bis zur Post.", "Ngài đi thẳng đến bưu điện."),
    ("Supermarkt", "der", "die Supermärkte", "siêu thị", "Der Supermarkt ist sehr groß.", "Siêu thị rất lớn."),
    ("Restaurant", "das", "die Restaurants", "nhà hàng", "Das Restaurant liegt rechts.", "Nhà hàng nằm ở bên phải."),
    ("Kirche", "die", "die Kirchen", "nhà thờ", "Hinter der Kirche ist das Museum.", "Phía sau nhà thờ là bảo tàng."),
    ("Krankenhaus", "das", "die Krankenhäuser", "bệnh viện", "Das Krankenhaus ist nicht weit.", "Bệnh viện không xa đâu."),
    ("Flughafen", "der", "die Flughäfen", "sân bay", "Wir fahren zum Flughafen.", "Chúng tôi đi ra sân bay."),
    ("Haltestelle", "die", "die Haltestellen", "trạm dừng (xe buýt)", "Die Haltestelle ist an der Ecke.", "Trạm dừng ở ngay góc đường."),
    ("Platz", "der", "die Plätze", "quảng trường; chỗ", "Der Platz ist im Zentrum.", "Quảng trường nằm ở trung tâm."),
    ("Weg", "der", "die Wege", "con đường, lối đi", "Der Weg zum Bahnhof ist einfach.", "Đường đến nhà ga rất đơn giản."),
    # Chủ đề B: Học tập, Đời sống & Đồ vật trong Perfekt / Modalverben (20 thẻ)
    ("Prüfung", "die", "die Prüfungen", "kỳ thi, bài thi", "Morgen habe ich eine Prüfung.", "Ngày mai tôi có một kỳ thi."),
    ("Test", "der", "die Tests", "bài kiểm tra", "Hast du den Test schon geschrieben?", "Bạn đã làm bài kiểm tra chưa?"),
    ("Lehrer", "der", "die Lehrer", "thầy giáo", "Der Lehrer erklärt die Grammatik.", "Thầy giáo giải thích ngữ pháp."),
    ("Ticket", "das", "die Tickets", "vé", "Ein Ticket kostet neunzig Euro.", "Một chiếc vé giá chín mươi euro."),
    ("Konzert", "das", "die Konzerte", "buổi hòa nhạc", "Tam will das Konzert sehen.", "Tâm muốn xem buổi hòa nhạc."),
    ("Blume", "die", "die Blumen", "bông hoa", "Sie hat die Blumen fotografiert.", "Cô ấy đã chụp ảnh những bông hoa."),
    ("Brille", "die", "die Brillen", "cặp kính", "Er hat seine Brille gefunden.", "Anh ấy đã tìm thấy chiếc kính của mình."),
    ("Reis", "der", "nur Sg.", "cơm, gạo", "Ich muss heute Reis kochen.", "Hôm nay tôi phải nấu cơm."),
    ("Auto", "das", "die Autos", "ô tô", "Mein Auto ist leider kaputt.", "Ô tô của tôi tiếc là bị hỏng rồi."),
    ("Musik", "die", "nur Sg.", "âm nhạc", "Wir haben zusammen Musik gehört.", "Chúng tôi đã cùng nhau nghe nhạc."),
    ("Kuchen", "der", "die Kuchen", "bánh ngọt", "Herr Meier hat Kuchen gegessen.", "Ông Meier đã ăn bánh ngọt."),
    ("Buch", "das", "die Bücher", "quyển sách", "Das Mädchen hat ein Buch gelesen.", "Cô bé đã đọc một quyển sách."),
    ("Schule", "die", "die Schulen", "trường học", "Die Kinder sind zur Schule gelaufen.", "Bọn trẻ đã chạy đến trường."),
    ("Abend", "der", "die Abende", "buổi tối", "Kannst du mich heute Abend abholen?", "Tối nay bạn đón tôi được không?"),
    ("Schwester", "die", "die Schwestern", "chị / em gái", "Meine Schwester will Deutsch lernen.", "Em gái tôi muốn học tiếng Đức."),
    ("Mutter", "die", "die Mütter", "mẹ", "Meine Mutter ist heute krank.", "Hôm nay mẹ tôi bị ốm."),
    ("Land", "das", "die Länder", "đất nước", "Deutschland ist ein schönes Land.", "Đức là một đất nước xinh đẹp."),
    ("Sprache", "die", "die Sprachen", "ngôn ngữ", "Deutsch ist eine interessante Sprache.", "Tiếng Đức là một ngôn ngữ thú vị."),
    ("Urlaub", "der", "nur Sg.", "kỳ nghỉ", "Im Urlaub sind wir nach Italien gefahren.", "Trong kỳ nghỉ chúng tôi đã đi Ý."),
    ("Hilfe", "die", "nur Sg.", "sự giúp đỡ", "Ich brauche deine Hilfe.", "Tôi cần sự giúp đỡ của bạn."),
]

# Các câu thoại cho Lý thuyết 5.2
THEORY_DIALOGUE_B16 = [
    ("Minh", "Hallo Lisa! Hast du heute die Deutschprüfung gemacht?", "Chào Lisa! Hôm nay bạn đã thi tiếng Đức chưa?", "Hallo Lisa! Hast du heute die Deutschprüfung gemacht?"),
    ("Lisa", "Ja, ich habe die ganze Woche gelernt. Es war gut!", "Rồi, mình đã học suốt cả tuần. Bài thi ổn lắm!", "Ja, ich habe die ganze Woche gelernt. Es war gut!"),
    ("Minh", "Super! Willst du heute Abend ins Kino gehen?", "Tuyệt quá! Tối nay bạn có muốn đi xem phim không?", "Super! Willst du heute Abend ins Kino gehen?"),
    ("Lisa", "Gern! Aber wo ist das Kino? Kannst du mir den Weg erklären?", "Rất sẵn lòng! Nhưng rạp phim ở đâu? Bạn chỉ đường cho mình được không?", "Gern! Aber wo ist das Kino? Kannst du mir den Weg erklären?"),
    ("Minh", "Ganz einfach: Geh geradeaus bis zum Park, dann links. Ich kann dich aber auch um 19 Uhr abholen.", "Dễ lắm: đi thẳng đến công viên rồi rẽ trái. Nhưng mình cũng có thể đón bạn lúc 19 giờ.", "Ganz einfach: Geh geradeaus bis zum Park, dann links. Ich kann dich aber auch um neunzehn Uhr abholen."),
    ("Lisa", "Perfekt, danke Minh!", "Tuyệt vời, cảm ơn Minh!", "Perfekt, danke Minh!"),
]

# =============================================================================
# PHẦN RANDOM ENGINE (E1, E2, E3) - SINH 150 CÂU ĐỘC LẬP ĐÚNG CHUYÊN MÔN
# =============================================================================

_PRONOUN_META = [
    ("ich", "ich", "tôi", "ich"),
    ("du", "du", "bạn", "du"),
    ("er", "er", "anh ấy", "er"),
    ("sie (cô ấy)", "sie", "cô ấy", "er"),
    ("Paul", "Paul", "Paul", "er"),
    ("Julia", "Julia", "Julia", "er"),
    ("wir", "wir", "chúng tôi", "wir"),
    ("ihr", "ihr", "các bạn", "ihr"),
    ("sie (họ)", "sie", "họ", "sie"),
    ("Sie", "Sie", "ngài", "sie"),
]

_MODAL_ACTIONS = [
    ("Deutsch lernen", "học tiếng Đức", "lernen"),
    ("heute Abend kochen", "nấu ăn tối nay", "kochen"),
    ("das Konzert besuchen", "đi xem buổi hòa nhạc", "besuchen"),
    ("nach Bremen fahren", "đi đến Bremen", "fahren"),
    ("die Hausaufgaben machen", "làm bài tập về nhà", "machen"),
    ("eine Prüfung schreiben", "làm bài kiểm tra", "schreiben"),
    ("am Sonntag früh aufstehen", "dậy sớm vào Chủ Nhật", "aufstehen"),
    ("den Text laut lesen", "đọc to đoạn văn", "lesen"),
    ("im Park spazieren gehen", "đi dạo trong công viên", "gehen"),
    ("am Wochenende Reis kochen", "nấu cơm vào cuối tuần", "kochen"),
]

_MODAL_MEANINGS = {
    "wollen": "muốn",
    "müssen": "phải",
    "können": "có thể",
}

_PERF_SCENARIOS = [
    ("machen", "eine Hausaufgabe", "làm một bài tập về nhà", "eine Hausaufgabe"),
    ("machen", "eine Pause", "nghỉ giải lao một chút", "eine Pause"),
    ("arbeiten", "in einer Apotheke", "làm việc ở một hiệu thuốc", "in einer Apotheke"),
    ("arbeiten", "bei einer Firma", "làm việc ở một công ty", "bei einer Firma"),
    ("lernen", "viele neue Wörter", "học nhiều từ mới", "viele neue Wörter"),
    ("lernen", "für den Test", "học cho bài kiểm tra", "für den Test"),
    ("hören", "klassische Musik", "nghe nhạc cổ điển", "klassische Musik"),
    ("hören", "die Nachrichten", "nghe tin tức", "die Nachrichten"),
    ("fotografieren", "das Museum", "chụp ảnh viện bảo tàng", "das Museum"),
    ("fotografieren", "die Brücke", "chụp ảnh cây cầu", "die Brücke"),
    ("studieren", "Informatik", "học ngành Công nghệ thông tin", "Informatik"),
    ("studieren", "Mathematik", "học ngành Toán", "Mathematik"),
    ("essen", "ein Brot mit Käse", "ăn bánh mì với phô mai", "ein Brot mit Käse"),
    ("essen", "einen frischen Salat", "ăn một món salad tươi", "einen frischen Salat"),
    ("finden", "den Weg zum Hotel", "tìm thấy đường đến khách sạn", "den Weg zum Hotel"),
    ("finden", "ein schönes Ticket", "tìm thấy một chiếc vé đẹp", "ein schönes Ticket"),
    ("sprechen", "mit dem Chef", "nói chuyện với sếp", "mit dem Chef"),
    ("sprechen", "mit der Lehrerin", "nói chuyện với cô giáo", "mit der Lehrerin"),
    ("lesen", "einen Artikel", "đọc một bài báo", "einen Artikel"),
    ("lesen", "eine Geschichte", "đọc một câu chuyện", "eine Geschichte"),
    ("schlafen", "acht Stunden", "ngủ tám tiếng", "acht Stunden"),
    ("schlafen", "bis neun Uhr", "ngủ đến chín giờ", "bis neun Uhr"),
    ("geben", "dem Kind einen Apfel", "đưa cho đứa trẻ một quả táo", "dem Kind einen Apfel"),
    ("geben", "der Freundin ein Buch", "tặng cho bạn gái một quyển sách", "der Freundin ein Buch"),
    ("gehen", "zum Supermarkt", "đi bộ tới siêu thị", "zum Supermarkt"),
    ("gehen", "in den Park", "đi vào công viên", "in den Park"),
    ("fahren", "nach Salzburg", "đi đến Salzburg", "nach Salzburg"),
    ("fahren", "mit dem Zug nach Köln", "đi tàu hỏa tới Köln", "mit dem Zug nach Köln"),
    ("laufen", "über den Platz", "chạy qua quảng trường", "über den Platz"),
    ("laufen", "nach Hause", "chạy về nhà", "nach Hause"),
    ("kommen", "aus dem Kino", "từ rạp chiếu phim ra", "aus dem Kino"),
    ("kommen", "pünktlich zum Kurs", "đến lớp học đúng giờ", "pünktlich zum Kurs"),
    ("fliegen", "nach Frankreich", "bay sang Pháp", "nach Frankreich"),
    ("fliegen", "nach Berlin", "bay đến Berlin", "nach Berlin"),
    ("bleiben", "drei Tage im Hotel", "ở lại khách sạn ba ngày", "drei Tage im Hotel"),
    ("bleiben", "am Abend zu Hause", "ở nhà vào buổi tối", "am Abend zu Hause"),
]

_WEG_DESTINATIONS = [
    ("das Kino", "rạp chiếu phim", "Kino", "map_kino"),
    ("der Bahnhof", "nhà ga", "Bahnhof", "map_bahnhof"),
    ("das Hotel", "khách sạn", "Hotel", "map_hotel"),
    ("die Post", "bưu điện", "Post", "map_post"),
    ("der Fischmarkt", "chợ cá", "Fischmarkt", "map_fischmarkt"),
    ("die Apotheke", "hiệu thuốc", "Apotheke", "map_apotheke"),
]

_TIME_MARKERS = [
    ("Gestern", "Hôm qua"),
    ("Am Montag", "Vào thứ Hai"),
    ("Am Wochenende", "Vào cuối tuần"),
    ("Letzte Woche", "Tuần trước"),
    ("Am Freitag", "Vào thứ Sáu"),
    ("Vorgestern", "Hôm kia"),
]


def _cap(s: str) -> str:
    return s[0].upper() + s[1:] if s else ""


def _norm_q(s: str) -> str:
    s = str(s or "").lower().strip()
    s = re.sub(r"^câu\s+\d+\s*:\s*", "", s)
    s = s.replace("ä", "ae").replace("ö", "oe").replace("ü", "ue").replace("ß", "ss")
    s = re.sub(r"[„“\"'*`.,!?;:\[\]\-\s]+", " ", s).strip()
    return s


def _make_q(
    q_num: int,
    ex_type: str,
    prompt: str,
    options: list[str] | None,
    ans: str,
    exp: str,
    extra: dict,
    xp: int = 15,
) -> dict:
    return {
        "exercise_type": ex_type,
        "question": f"Câu {q_num}: {prompt}",
        "options": options,
        "correct_answer": ans,
        "explanation": exp,
        "exp_reward": xp,
        "extra_data": extra,
    }


_PRES_CONJ = {
    "lernen": {"ich": "lerne", "du": "lernst", "er": "lernt", "wir": "lernen", "ihr": "lernt", "sie": "lernen"},
    "kochen": {"ich": "koche", "du": "kochst", "er": "kocht", "wir": "kochen", "ihr": "kocht", "sie": "kochen"},
    "besuchen": {"ich": "besuche", "du": "besuchst", "er": "besucht", "wir": "besuchen", "ihr": "besucht", "sie": "besuchen"},
    "machen": {"ich": "mache", "du": "machst", "er": "macht", "wir": "machen", "ihr": "macht", "sie": "machen"},
    "lesen": {"ich": "lese", "du": "liest", "er": "liest", "wir": "lesen", "ihr": "lest", "sie": "lesen"},
    "arbeiten": {"ich": "arbeite", "du": "arbeitest", "er": "arbeitet", "wir": "arbeiten", "ihr": "arbeitet", "sie": "arbeiten"},
    "hören": {"ich": "höre", "du": "hörst", "er": "hört", "wir": "hören", "ihr": "hört", "sie": "hören"},
    "fotografieren": {"ich": "fotografiere", "du": "fotografierst", "er": "fotografiert", "wir": "fotografieren", "ihr": "fotografiert", "sie": "fotografieren"},
    "studieren": {"ich": "studiere", "du": "studierst", "er": "studiert", "wir": "studieren", "ihr": "studiert", "sie": "studieren"},
    "finden": {"ich": "finde", "du": "findest", "er": "findet", "wir": "finden", "ihr": "findet", "sie": "finden"},
    "gehen": {"ich": "gehe", "du": "gehst", "er": "geht", "wir": "gehen", "ihr": "geht", "sie": "gehen"},
    "kommen": {"ich": "komme", "du": "kommst", "er": "kommt", "wir": "kommen", "ihr": "kommt", "sie": "kommen"},
    "fliegen": {"ich": "fliege", "du": "fliegst", "er": "fliegt", "wir": "fliegen", "ihr": "fliegt", "sie": "fliegen"},
    "bleiben": {"ich": "bleibe", "du": "bleibst", "er": "bleibt", "wir": "bleiben", "ihr": "bleibt", "sie": "bleiben"},
}


def _gen_pool(rng: random.Random) -> dict[str, list[dict]]:
    """Sinh pool phong phú cho đủ 18 dạng bài từ Single Source of Truth."""
    pool: dict[str, list[dict]] = {t: [] for t in [
        "trac_nghiem", "dien_khuyet", "dich_nghia_vd", "dich_nghia_dv",
        "noi_o", "dien_tao_cau", "nghe_dien", "dich_cau_vd", "dich_cau_dv",
        "sap_xep_cau", "phan_loai_giong", "tim_loi_sai", "dung_sai",
        "hoi_thoai_sap_xep", "chon_haben_sein", "chia_partizip_ii",
        "ban_do_chi_duong", "chuyen_doi_modal_perfekt",
    ]}

    # 1. trac_nghiem: trộn E1 (Weg) + E2 (Modal) + E3 (Perfekt)
    for modal, conj in MODAL_CONJ.items():
        for subj_label, subj_tok, subj_vi, conj_key in _PRONOUN_META:
            form = conj[conj_key]
            act_de, act_vi, _ = rng.choice(_MODAL_ACTIONS)
            wrong_forms = list({v for v in conj.values() if v != form})
            if len(wrong_forms) < 3:
                wrong_forms += [form + "t", form + "e"]
            opts = rng.sample(wrong_forms, 3) + [form]
            rng.shuffle(opts)
            full_sent = f"{_cap(subj_tok)} {form} {act_de}."
            pool["trac_nghiem"].append({
                "prompt": f"Chọn dạng chia đúng của `{modal}`: „{_cap(subj_tok)} ___ {act_de}.“ ({subj_label})",
                "options": opts,
                "ans": form,
                "exp": f"Ngôi `{subj_label}` của **{modal}** là **{form}** → `{full_sent}`.",
                "extra": {"translation": f"{_cap(subj_vi)} {_MODAL_MEANINGS[modal]} {act_vi}.", "audio_text": full_sent, "accepted_answers": [form]},
            })

    for verb, (aux, pii, rtype, mean_vi) in PERF_VERBS.items():
        scens = [s for s in _PERF_SCENARIOS if s[0] == verb]
        if not scens:
            continue
        _, obj_de, obj_vi, _ = rng.choice(scens)
        subj_label, subj_tok, subj_vi, conj_key = rng.choice(_PRONOUN_META)
        aux_form = (HABEN_PRES if aux == "haben" else SEIN_PRES)[conj_key]
        tm_de, tm_vi = rng.choice(_TIME_MARKERS)
        full_sent = f"{tm_de} {aux_form} {subj_tok} {obj_de} {pii}."
        # Câu chọn PII
        wrong_pii = [f"ge{verb[:-2]}te", f"ge{verb[:-2]}t", verb]
        if pii in wrong_pii:
            wrong_pii = [f"ge{verb}", f"{verb}te", f"{verb}st"]
        if rtype == "ieren":
            wrong_pii = [f"ge{pii}", verb, f"{verb[:-2]}te"]
        elif rtype == "reg_t":
            wrong_pii = [f"ge{verb[:-2]}t", f"{verb[:-2]}t", verb]
        opts = []
        for x in wrong_pii + [pii]:
            if x not in opts:
                opts.append(x)
        while len(opts) < 4:
            opts.append(f"ge{verb}en")
        opts = opts[:4]
        rng.shuffle(opts)
        pool["trac_nghiem"].append({
            "prompt": f"Chọn Partizip II đúng của `{verb}`: „{tm_de} {aux_form} {subj_tok} {obj_de} ___.“",
            "options": opts,
            "ans": pii,
            "exp": f"`{verb}` có Partizip II là **{pii}** → `{full_sent}`.",
            "extra": {"translation": f"{tm_vi}, {subj_vi} đã {obj_vi}.", "audio_text": full_sent, "accepted_answers": [pii]},
        })

    # 2. dien_khuyet
    for modal, conj in MODAL_CONJ.items():
        for subj_label, subj_tok, subj_vi, conj_key in _PRONOUN_META:
            form = conj[conj_key]
            act_de, act_vi, _ = rng.choice(_MODAL_ACTIONS)
            full_sent = f"{_cap(subj_tok)} {form} {act_de}."
            pool["dien_khuyet"].append({
                "prompt": f"Chia `{modal}` ({subj_label}): „{_cap(subj_tok)} ___ {act_de}.“",
                "options": None,
                "ans": form,
                "exp": f"Ngôi `{subj_label}` của **{modal}** chia là **{form}** → `{full_sent}`.",
                "extra": {"translation": f"{_cap(subj_vi)} {_MODAL_MEANINGS[modal]} {act_vi}.", "audio_text": full_sent, "accepted_answers": [form]},
            })

    for verb, obj_de, obj_vi, _ in _PERF_SCENARIOS:
        aux, pii, _, _ = PERF_VERBS[verb]
        subj_label, subj_tok, subj_vi, conj_key = rng.choice(_PRONOUN_META)
        aux_form = (HABEN_PRES if aux == "haben" else SEIN_PRES)[conj_key]
        tm_de, tm_vi = rng.choice(_TIME_MARKERS)
        full_sent = f"{tm_de} {aux_form} {subj_tok} {obj_de} {pii}."
        pool["dien_khuyet"].append({
            "prompt": f"Điền trợ động từ (`haben` hoặc `sein`): „{tm_de} ___ {subj_tok} {obj_de} {pii}.“",
            "options": None,
            "ans": aux_form,
            "exp": f"`{verb}` đi với **{aux}**, ngôi `{subj_label}` là **{aux_form}** → `{full_sent}`.",
            "extra": {"translation": f"{tm_vi}, {subj_vi} đã {obj_vi}.", "audio_text": full_sent, "accepted_answers": [aux_form]},
        })

    # 3. dich_nghia_vd & 4. dich_nghia_dv
    for word, art, plural, m_vi, ex_de, ex_vi in VOCABS_40:
        full_noun = f"{art} {word}"
        pool["dich_nghia_vd"].append({
            "prompt": f"Dịch sang tiếng Đức (kèm mạo từ): „{m_vi}“",
            "options": None,
            "ans": full_noun,
            "exp": f"„{m_vi}“ trong tiếng Đức là **{full_noun}** (Pl: `{plural}`).",
            "extra": {"translation": f"{m_vi} = {full_noun}", "audio_text": full_noun, "accepted_answers": [full_noun, word]},
        })
        pool["dich_nghia_dv"].append({
            "prompt": f"Dịch sang tiếng Việt: „{full_noun}“",
            "options": None,
            "ans": m_vi,
            "exp": f"**{full_noun}** nghĩa là **{m_vi}** (ví dụ: `{ex_de}`).",
            "extra": {"translation": f"{full_noun} = {m_vi}", "audio_text": full_noun, "accepted_answers": [m_vi]},
        })

    # 5. noi_o
    verb_items = list(PERF_VERBS.items())
    for _ in range(18):
        picked = rng.sample(verb_items, 4)
        pairs = [{"left": v, "right": info[1]} for v, info in picked]
        ans_s = "; ".join(f"{p['left']} ↔ {p['right']}" for p in pairs)
        pool["noi_o"].append({
            "prompt": f"Nối 4 động từ nguyên mẫu với dạng Partizip II đúng: {' | '.join(p['left'] for p in pairs)}",
            "options": None,
            "ans": ans_s,
            "exp": f"Các cặp đúng: **{ans_s}**.",
            "extra": {
                "translation": "; ".join(f"{v} → đã {info[3]} ({info[1]})" for v, info in picked),
                "noi_o_pairs": pairs,
                "accepted_answers": [ans_s],
            },
        })

    # 6. dien_tao_cau
    for verb, obj_de, obj_vi, _ in _PERF_SCENARIOS:
        aux, pii, _, _ = PERF_VERBS[verb]
        subj_label, subj_tok, subj_vi, conj_key = rng.choice(_PRONOUN_META)
        aux_form = (HABEN_PRES if aux == "haben" else SEIN_PRES)[conj_key]
        tm_de, tm_vi = rng.choice(_TIME_MARKERS)
        full_sent = f"{tm_de} {aux_form} {subj_tok} {obj_de} {pii}."
        pool["dien_tao_cau"].append({
            "prompt": f"Điền 2 từ (Perfekt của `{verb}`, {subj_label}): `{tm_de} [1] {subj_tok} {obj_de} [2].`",
            "options": None,
            "ans": f"{aux_form} / {pii}",
            "exp": f"`{verb}` dùng trợ động từ **{aux_form}** + Partizip II **{pii}** → `{full_sent}`.",
            "extra": {
                "display_frame": f"{tm_de} [1] {subj_tok} {obj_de} [2].",
                "word_bank_hints": [aux_form, pii, "habe" if aux_form != "habe" else "bin", f"ge{verb}t"],
                "translation": f"{tm_vi}, {subj_vi} đã {obj_vi}.",
                "audio_text": full_sent,
                "accepted_answers": [f"{aux_form} / {pii}", f"{aux_form}/{pii}", f"{aux_form} {pii}"],
            },
        })

    # 7. nghe_dien
    for verb, obj_de, obj_vi, _ in _PERF_SCENARIOS[:24]:
        aux, pii, _, _ = PERF_VERBS[verb]
        subj_label, subj_tok, subj_vi, conj_key = rng.choice(_PRONOUN_META)
        aux_form = (HABEN_PRES if aux == "haben" else SEIN_PRES)[conj_key]
        full_sent = f"{_cap(subj_tok)} {aux_form} gestern {obj_de} {pii}."
        pool["nghe_dien"].append({
            "prompt": f"Nghe và điền Partizip II còn thiếu: „{_cap(subj_tok)} {aux_form} gestern {obj_de} ___.“",
            "options": None,
            "ans": pii,
            "exp": f"Câu đầy đủ là `{full_sent}` → Partizip II cần điền: **{pii}**.",
            "extra": {
                "display_sentence": f"{_cap(subj_tok)} {aux_form} gestern {obj_de} ___.",
                "full_sentence": full_sent,
                "audio_text": full_sent,
                "hint": f"Động từ nguyên mẫu: {verb}",
                "translation": f"Hôm qua {subj_vi} đã {obj_vi}.",
                "accepted_answers": [pii],
            },
        })

    # 8. dich_cau_vd & 9. dich_cau_dv
    for modal, conj in MODAL_CONJ.items():
        for subj_label, subj_tok, subj_vi, conj_key in _PRONOUN_META:
            form = conj[conj_key]
            act_de, act_vi, _ = rng.choice(_MODAL_ACTIONS)
            de_s = f"{_cap(subj_tok)} {form} {act_de}."
            vi_s = f"{_cap(subj_vi)} {_MODAL_MEANINGS[modal]} {act_vi}."
            pool["dich_cau_vd"].append({
                "prompt": f"Dịch sang tiếng Đức ({subj_label}): „{vi_s}“",
                "options": None,
                "ans": de_s,
                "exp": f"Modalverb `{modal}` ngôi `{subj_label}` = **{form}**, nguyên mẫu cuối câu → **{de_s}**.",
                "extra": {"translation": vi_s, "audio_text": de_s, "accepted_answers": [de_s, de_s.rstrip(".")]},
            })
            pool["dich_cau_dv"].append({
                "prompt": f"Dịch sang tiếng Việt: „{de_s}“",
                "options": None,
                "ans": vi_s,
                "exp": f"`{de_s}` nghĩa là **{vi_s}**.",
                "extra": {"translation": vi_s, "audio_text": de_s, "accepted_answers": [vi_s, vi_s.rstrip(".")]},
            })

    # 10. sap_xep_cau
    for verb, obj_de, obj_vi, _ in _PERF_SCENARIOS[:20]:
        aux, pii, _, _ = PERF_VERBS[verb]
        subj_label, subj_tok, subj_vi, conj_key = rng.choice(_PRONOUN_META)
        aux_form = (HABEN_PRES if aux == "haben" else SEIN_PRES)[conj_key]
        tm_de, tm_vi = rng.choice(_TIME_MARKERS)
        full_sent = f"{_cap(subj_tok)} {aux_form} {tm_de.lower()} {obj_de} {pii}."
        alt_sent = f"{tm_de} {aux_form} {subj_tok} {obj_de} {pii}."
        tokens = [_cap(subj_tok), aux_form, tm_de.lower(), obj_de, pii]
        shuffled = tokens[:]
        while shuffled == tokens:
            rng.shuffle(shuffled)
        pool["sap_xep_cau"].append({
            "prompt": "Sắp xếp các từ/cụm từ sau thành câu Perfekt hoàn chỉnh:",
            "options": None,
            "ans": full_sent,
            "exp": f"Trợ động từ `{aux_form}` đứng vị trí 2, Partizip II `{pii}` ở cuối câu → **{full_sent}**.",
            "extra": {"tokens": shuffled, "translation": f"{tm_vi}, {subj_vi} đã {obj_vi}.", "audio_text": full_sent, "accepted_answers": [full_sent, alt_sent]},
        })

    # 11. phan_loai_giong
    for _ in range(10):
        picked = rng.sample(VOCABS_40, 4)
        items = [{"word": w, "article": art, "meaning_vi": m_vi} for w, art, _, m_vi, _, _ in picked]
        ans_s = "; ".join(f"{it['word']} = {it['article']}" for it in items)
        pool["phan_loai_giong"].append({
            "prompt": f"Phân loại giống (der / die / das) cho 4 danh từ: {' | '.join(it['word'] for it in items)}",
            "options": None,
            "ans": ans_s,
            "exp": f"Phân loại đúng: **{ans_s}**.",
            "extra": {"items": items, "translation": "; ".join(f"{it['article']} {it['word']} = {it['meaning_vi']}" for it in items), "accepted_answers": [ans_s]},
        })

    # 12. tim_loi_sai (modal / perf error)
    for verb, obj_de, obj_vi, _ in _PERF_SCENARIOS[:18]:
        aux, pii, rtype, _ = PERF_VERBS[verb]
        subj_label, subj_tok, subj_vi, conj_key = rng.choice(_PRONOUN_META)
        right_aux = (HABEN_PRES if aux == "haben" else SEIN_PRES)[conj_key]
        wrong_aux = (SEIN_PRES if aux == "haben" else HABEN_PRES)[conj_key]
        right_sent = f"{_cap(subj_tok)} {right_aux} gestern {obj_de} {pii}."
        if rtype == "ieren":
            wrong_sent = f"{_cap(subj_tok)} {right_aux} gestern {obj_de} ge{pii}."
            reason = f"Động từ đuôi `-ieren` không thêm `ge-` → **{pii}**"
        elif rtype == "reg_t":
            wrong_sent = f"{_cap(subj_tok)} {right_aux} gestern {obj_de} {pii[:-2]}t."
            reason = f"Gốc kết thúc bằng `-t` phải thêm `-et` → **{pii}**"
        else:
            wrong_sent = f"{_cap(subj_tok)} {wrong_aux} gestern {obj_de} {pii}."
            reason = f"`{verb}` dùng trợ động từ `{aux}` → **{right_aux}**"
        pool["tim_loi_sai"].append({
            "prompt": f"Câu sai: „{wrong_sent}“ Hãy viết lại câu đúng.",
            "options": None,
            "ans": right_sent,
            "exp": f"Sửa lỗi ({reason}): **{right_sent}**.",
            "extra": {"translation": f"Hôm qua {subj_vi} đã {obj_vi}.", "audio_text": right_sent, "accepted_answers": [right_sent, right_sent.rstrip(".")]},
        })

    # 13. dung_sai
    ds_cases = [
        ("Am Samstag wollen Lukas und Emma nach Köln fahren. Leider ist das Auto kaputt, deshalb fahren sie mit dem Zug.",
         "Thứ Bảy Lukas và Emma muốn đi Köln. Tiếc là ô tô hỏng nên họ đi bằng tàu hỏa.",
         "Lukas und Emma fahren mit dem Auto nach Köln.", "Falsch",
         "Đoạn văn nói xe ô tô bị hỏng (*das Auto ist kaputt*) nên họ đi bằng tàu hỏa → **Falsch**."),
        ("Gestern hat Clara den ganzen Tag für ihre Prüfung gelernt. Am Abend hat sie mit Anna gesprochen.",
         "Hôm qua Clara đã học cả ngày cho kỳ thi. Buổi tối cô ấy đã nói chuyện với Anna.",
         "Clara hat gestern für ihre Prüfung gelernt.", "Richtig",
         "Đoạn văn ghi rõ *Clara hat ... für ihre Prüfung gelernt* → **Richtig**."),
        ("Tom sucht die Post. Ein Mann sagt: ‚Gehen Sie an der Ampel rechts, dann über die Brücke. Da ist die Post.‘",
         "Tom đang tìm bưu điện. Một người đàn ông nói: 'Ngài đi đến đèn giao thông rẽ phải, rồi qua cầu. Kia là bưu điện.'",
         "An der Ampel muss Tom rechts gehen.", "Richtig",
         "Đoạn văn chỉ rõ *an der Ampel rechts* → **Richtig**."),
        ("Am Sonntag sind wir ins Museum gegangen und haben dort alte Kameras fotografiert.",
         "Chủ nhật chúng tôi đã đi vào bảo tàng và chụp ảnh những chiếc máy ảnh cũ.",
         "Am Sonntag haben wir im Museum fotografiert.", "Richtig",
         "Họ đã chụp ảnh trong bảo tàng → **Richtig**."),
        ("Meine Schwester will Medizin studieren. Sie muss sehr gut lernen.",
         "Em gái tôi muốn học ngành Y. Nó phải học rất chăm.",
         "Meine Schwester studiert schon fünf Jahre.", "Falsch",
         "Cô ấy mới **muốn** (*will ... studieren*), chưa phải đã học 5 năm → **Falsch**."),
        ("Hannes hat seine Brille im Büro gesucht, aber er hat sie in der Küche gefunden.",
         "Hannes đã tìm cặp kính ở văn phòng nhưng lại tìm thấy nó trong nhà bếp.",
         "Hannes hat seine Brille in der Küche gefunden.", "Richtig",
         "Cậu ấy tìm thấy kính trong nhà bếp (*in der Küche gefunden*) → **Richtig**."),
    ]
    for p_de, p_vi, stmt, ans, exp in ds_cases:
        pool["dung_sai"].append({
            "prompt": f"Đọc đoạn văn và chọn Richtig (Đúng) hoặc Falsch (Sai): „{stmt}“",
            "options": ["Richtig", "Falsch"],
            "ans": ans,
            "exp": exp,
            "extra": {"reading_text": p_de, "reading_translation": p_vi, "translation": stmt, "audio_text": p_de, "accepted_answers": [ans]},
        })

    # 14. hoi_thoai_sap_xep
    dialog_pool = [
        ("hỏi đường đến hiệu thuốc", [
            {"speaker": "A", "de": "Entschuldigung, wo ist die Apotheke?", "vi": "Xin lỗi, hiệu thuốc ở đâu ạ?"},
            {"speaker": "B", "de": "Gehen Sie hier geradeaus bis zur Ampel.", "vi": "Ngài đi thẳng ở đây tới đèn giao thông."},
            {"speaker": "A", "de": "Und an der Ampel?", "vi": "Và ở đèn giao thông thì sao ạ?"},
            {"speaker": "B", "de": "Da gehen Sie links. Gleich rechts sehen Sie die Apotheke.", "vi": "Ở đó ngài rẽ trái. Ngay bên phải ngài sẽ thấy hiệu thuốc."},
            {"speaker": "A", "de": "Vielen Dank für Ihre Hilfe!", "vi": "Cảm ơn ngài rất nhiều vì đã giúp!"},
        ]),
        ("nhờ bạn giúp ôn thi", [
            {"speaker": "Lan", "de": "Kannst du mir heute Abend beim Lernen helfen?", "vi": "Tối nay bạn giúp mình học bài được không?"},
            {"speaker": "Tim", "de": "Warum? Hast du morgen eine Prüfung?", "vi": "Sao vậy? Ngày mai bạn có kỳ thi à?"},
            {"speaker": "Lan", "de": "Ja, morgen schreibe ich den Deutschtest.", "vi": "Ừ, ngày mai mình làm bài kiểm tra tiếng Đức."},
            {"speaker": "Tim", "de": "Kein Problem! Um achtzehn Uhr komme ich zu dir.", "vi": "Không vấn đề gì! Mười tám giờ mình sẽ sang nhà bạn."},
            {"speaker": "Lan", "de": "Super, danke Tim!", "vi": "Tuyệt quá, cảm ơn Tim!"},
        ]),
        ("kể về chuyến đi Lübeck", [
            {"speaker": "A", "de": "Was habt ihr am Wochenende gemacht?", "vi": "Cuối tuần các bạn đã làm gì?"},
            {"speaker": "B", "de": "Wir sind mit dem Zug nach Lübeck gefahren.", "vi": "Chúng mình đã đi tàu hỏa tới Lübeck."},
            {"speaker": "A", "de": "Was habt ihr dort gesehen?", "vi": "Các bạn đã xem gì ở đó?"},
            {"speaker": "B", "de": "Wir haben die Altstadt besucht und viele Fotos fotografiert.", "vi": "Chúng mình đã thăm phố cổ và chụp nhiều ảnh."},
            {"speaker": "A", "de": "Das klingt wunderschön!", "vi": "Nghe thật tuyệt vời!"},
        ]),
        ("rủ bạn đi xem hòa nhạc", [
            {"speaker": "Mia", "de": "Willst du morgen ins Konzert gehen?", "vi": "Ngày mai bạn có muốn đi hòa nhạc không?"},
            {"speaker": "Ben", "de": "Ich will gern, aber ich muss bis neunzehn Uhr arbeiten.", "vi": "Mình rất muốn, nhưng mình phải làm việc đến mười chín giờ."},
            {"speaker": "Mia", "de": "Kein Problem, das Konzert beginnt erst um zwanzig Uhr.", "vi": "Không sao đâu, buổi hòa nhạc tận hai mươi giờ mới bắt đầu."},
            {"speaker": "Ben", "de": "Perfekt! Dann komme ich direkt dorthin.", "vi": "Tuyệt vời! Vậy mình sẽ đến thẳng đó."},
            {"speaker": "Mia", "de": "Alles klar, bis morgen!", "vi": "Nhất trí, hẹn ngày mai nhé!"},
        ]),
    ]
    for topic_vi, lines in dialog_pool:
        trans_j = " / ".join(l["vi"] for l in lines)
        pool["hoi_thoai_sap_xep"].append({
            "prompt": f"Sắp xếp các lượt lời thành hội thoại đúng (Tình huống: {topic_vi}):",
            "options": None,
            "ans": "1 → 2 → 3 → 4 → 5",
            "exp": "Hội thoại theo đúng trình tự giao tiếp hợp lý: **1 → 2 → 3 → 4 → 5**.",
            "extra": {"lines": lines, "translation": trans_j, "audio_text": " ".join(l["de"] for l in lines), "accepted_answers": ["1 → 2 → 3 → 4 → 5"]},
        })

    # 15. chon_haben_sein (4 hàng mỗi câu)
    sein_list = [v for v, info in PERF_VERBS.items() if info[0] == "sein"]
    haben_list = [v for v, info in PERF_VERBS.items() if info[0] == "haben"]
    for _ in range(16):
        picked_v = rng.sample(sein_list, 2) + rng.sample(haben_list, 2)
        rng.shuffle(picked_v)
        rows = []
        for idx_r, v in enumerate(picked_v):
            aux, pii, _, m_vi = PERF_VERBS[v]
            sc = [s for s in _PERF_SCENARIOS if s[0] == v][0]
            subj_label, subj_tok, subj_vi, conj_key = rng.choice(_PRONOUN_META)
            aux_form = (HABEN_PRES if aux == "haben" else SEIN_PRES)[conj_key]
            sent_blank = f"{_cap(subj_tok)} ___ {sc[1]} {pii}."
            reason_vi = (
                f"`{v}` ({m_vi}) chỉ chuyển động/ngoại lệ đổi vị trí → dùng **{aux}** ({aux_form})."
                if aux == "sein"
                else f"`{v}` ({m_vi}) không chuyển đổi vị trí / có tân ngữ → dùng **{aux}** ({aux_form})."
            )
            rows.append({
                "sentence": sent_blank,
                "verb": v,
                "aux": aux,
                "aux_form": aux_form,
                "reason_vi": reason_vi,
                "translation_vi": f"{_cap(subj_vi)} đã {sc[2]}.",
            })
        ans_str = "; ".join(f"{'abcd'[k]}) {rows[k]['aux']}" for k in range(4))
        pool["chon_haben_sein"].append({
            "prompt": f"Chọn trợ động từ đúng (`haben` hoặc `sein`) cho 4 câu Perfekt ({', '.join(picked_v)}):",
            "options": None,
            "ans": ans_str,
            "exp": f"Đáp án đúng 4 câu: **{ans_str}**.",
            "extra": {
                "items": rows,
                "translation": " / ".join(r["translation_vi"] for r in rows),
                "accepted_answers": [ans_str, ", ".join(r["aux"] for r in rows)],
            },
        })

    # 16. chia_partizip_ii
    for verb, obj_de, obj_vi, _ in _PERF_SCENARIOS[:16]:
        aux, pii, rtype, _ = PERF_VERBS[verb]
        subj_label, subj_tok, subj_vi, conj_key = rng.choice(_PRONOUN_META)
        aux_form = (HABEN_PRES if aux == "haben" else SEIN_PRES)[conj_key]
        full_sent = f"{_cap(subj_tok)} {aux_form} gestern {obj_de} {pii}."
        rule_hint = {
            "reg": "quy tắc `ge + gốc + t`",
            "reg_t": "gốc tận cùng `-t` thêm `-et`",
            "ieren": "đuôi `-ieren` **không** thêm `ge-`",
            "irreg": "bất quy tắc (đuôi `-en`)",
        }[rtype]
        pool["chia_partizip_ii"].append({
            "prompt": f"Viết Partizip II của **`{verb}`**: „{_cap(subj_tok)} {aux_form} gestern {obj_de} ___.“",
            "options": None,
            "ans": pii,
            "exp": f"`{verb}` ({rule_hint}) → **{pii}** (`{full_sent}`).",
            "extra": {"infinitive": verb, "translation": f"Hôm qua {subj_vi} đã {obj_vi}.", "audio_text": full_sent, "accepted_answers": [pii]},
        })

    # 17. ban_do_chi_duong
    weg_scenarios = [
        ("map_kino", "das Kino",
         "Bản đồ: Đi thẳng, qua cây cầu, tới công viên rồi rẽ trái để vào **das Kino**.",
         "Gehen Sie geradeaus über die Brücke und am Park links.",
         ["Gehen Sie rechts über die Brücke und am Park links.", "Gehen Sie links, dann geradeaus bis zur Post.", "Gehen Sie an der Kreuzung rechts und wieder rechts."],
         "Ngài đi thẳng qua cây cầu và ở công viên thì rẽ trái.",
         "Lộ trình trên bản đồ đi thẳng (`geradeaus`), qua cầu (`über die Brücke`), rồi rẽ trái tại công viên (`am Park links`) → **Gehen Sie geradeaus über die Brücke und am Park links.**"),
        ("map_bahnhof", "der Bahnhof",
         "Bản đồ: Rẽ phải ở ngã đầu, rồi rẽ trái để tới **der Bahnhof**.",
         "Gehen Sie rechts und dann links.",
         ["Gehen Sie links und dann rechts.", "Gehen Sie immer geradeaus über die Brücke.", "Gehen Sie zweimal rechts zum Park."],
         "Ngài rẽ phải rồi sau đó rẽ trái.",
         "Mũi tên rẽ phải rồi rẽ trái → **Gehen Sie rechts und dann links.**"),
        ("map_hotel", "das Hotel",
         "Bản đồ: Đi thẳng gặp công viên, rẽ trái rồi ngay lập tức rẽ phải lại để tới **das Hotel**.",
         "Gehen Sie geradeaus, am Park links und gleich wieder rechts.",
         ["Gehen Sie geradeaus, am Park rechts und wieder links.", "Gehen Sie links und immer geradeaus.", "Nehmen Sie die zweite Straße rechts über die Brücke."],
         "Ngài đi thẳng, ở công viên rẽ trái rồi ngay lập tức rẽ phải lại.",
         "Đường vẽ đi thẳng tới công viên, rẽ trái rồi rẽ phải ngay → **Gehen Sie geradeaus, am Park links und gleich wieder rechts.**"),
        ("map_post", "die Post",
         "Bản đồ: Ở ngã tư rẽ phải, bỏ qua ngã thứ nhất, rẽ vào con đường thứ hai bên phải để tới **die Post**.",
         "An der Kreuzung rechts, dann die zweite Straße rechts.",
         ["An der Kreuzung links, dann die zweite Straße rechts.", "An der Kreuzung rechts, dann die erste Straße rechts.", "Geradeaus bis zur Ampel, dann links."],
         "Ở ngã tư rẽ phải, sau đó rẽ vào con đường thứ hai bên phải.",
         "Bước 1 `An der Kreuzung rechts`, bước 2 `die zweite Straße rechts` → **An der Kreuzung rechts, dann die zweite Straße rechts.**"),
        ("map_fischmarkt", "der Fischmarkt",
         "Bản đồ: Ngay đây rẽ trái, đi thẳng dọc phố rồi rẽ phải tới **der Fischmarkt**.",
         "Hier gleich links, dann geradeaus, dann rechts.",
         ["Hier gleich rechts, dann geradeaus, dann links.", "Hier geradeaus, dann links und wieder links.", "Über die Brücke geradeaus bis zum Hotel."],
         "Ngay đây rẽ trái, sau đó đi thẳng rồi rẽ phải.",
         "Khớp mũi tên `gleich links → geradeaus → rechts` → **Hier gleich links, dann geradeaus, dann rechts.**"),
        ("map_apotheke", "die Apotheke",
         "Bản đồ: Đi thẳng tới đèn giao thông (`Ampel`), rồi rẽ trái để thấy **die Apotheke**.",
         "Gehen Sie geradeaus bis zur Ampel, dann links.",
         ["Gehen Sie links bis zur Ampel, dann rechts.", "Gehen Sie geradeaus über die Brücke, dann rechts.", "Gehen Sie an der Ampel geradeaus zum Bahnhof."],
         "Ngài đi thẳng đến đèn giao thông, sau đó rẽ trái.",
         "Mũi tên tới `Ampel` rồi rẽ trái → **Gehen Sie geradeaus bis zur Ampel, dann links.**"),
    ]
    for m_id, target, prm, corr, wrongs, tr, exp in weg_scenarios:
        opts = [corr] + wrongs
        rng.shuffle(opts)
        pool["ban_do_chi_duong"].append({
            "prompt": prm,
            "options": opts,
            "ans": corr,
            "exp": exp,
            "extra": {"map_id": m_id, "target": target, "translation": tr, "audio_text": corr, "accepted_answers": [corr]},
        })

    # 18. chuyen_doi_modal_perfekt
    for modal, conj in MODAL_CONJ.items():
        for subj_label, subj_tok, subj_vi, conj_key in _PRONOUN_META[:6]:
            form = conj[conj_key]
            act_de, act_vi, inf = rng.choice(_MODAL_ACTIONS[:5])
            src_pref = act_de.rsplit(" ", 1)[0]
            if inf in _PRES_CONJ:
                pres_v = _PRES_CONJ[inf][conj_key]
                src = f"{_cap(subj_tok)} {pres_v} {src_pref}."
                target_sent = f"{_cap(subj_tok)} {form} {act_de}."
                pool["chuyen_doi_modal_perfekt"].append({
                    "prompt": f"Thêm động từ khuyết **`{modal}`** vào câu: „{src}“",
                    "options": None,
                    "ans": target_sent,
                    "exp": f"Chia `{modal}` ở ngôi `{subj_label}` (**{form}**) tại vị trí 2, đưa `{inf}` xuống cuối câu → **{target_sent}**.",
                    "extra": {"source_sentence": src, "instruction": f"Thêm {modal}", "translation": f"{_cap(subj_vi)} {_MODAL_MEANINGS[modal]} {act_vi}.", "audio_text": target_sent, "accepted_answers": [target_sent, target_sent.rstrip(".")]},
                })

    for verb, obj_de, obj_vi, _ in _PERF_SCENARIOS:
        if verb not in _PRES_CONJ:
            continue
        aux, pii, _, _ = PERF_VERBS[verb]
        subj_label, subj_tok, subj_vi, conj_key = rng.choice(_PRONOUN_META[:6])
        aux_form = (HABEN_PRES if aux == "haben" else SEIN_PRES)[conj_key]
        pres_v = _PRES_CONJ[verb][conj_key]
        src = f"{_cap(subj_tok)} {pres_v} {obj_de}."
        target_sent = f"{_cap(subj_tok)} {aux_form} {obj_de} {pii}."
        pool["chuyen_doi_modal_perfekt"].append({
            "prompt": f"Chuyển câu sang thì **Perfekt**: „{src}“",
            "options": None,
            "ans": target_sent,
            "exp": f"`{verb}` dùng trợ động từ `{aux}` (**{aux_form}**) + Partizip II **{pii}** → **{target_sent}**.",
            "extra": {"source_sentence": src, "instruction": "Chuyển sang Perfekt", "translation": f"{_cap(subj_vi)} đã {obj_vi}.", "audio_text": target_sent, "accepted_answers": [target_sent, target_sent.rstrip(".")]},
        })

    return pool


_DIST = [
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


def generate_random_150_b16(seed: int = 1, existing_norm_set: set[tuple[str, str]] | None = None) -> list[dict]:
    """Sinh 150 câu ngẫu nhiên đúng phân bổ 18 dạng, không trùng nội bộ và không trùng kho cũ."""
    rng = random.Random(seed)
    pool = _gen_pool(rng)
    used_keys: set[tuple[str, str]] = set(existing_norm_set) if existing_norm_set else set()
    used_prompts: set[str] = set()
    result: list[dict] = []
    q_num = 1

    for ex_type, count in _DIST:
        cands = pool[ex_type][:]
        rng.shuffle(cands)
        taken = 0
        for item in cands:
            if taken >= count:
                break
            nq = _norm_q(item["prompt"])
            na = _norm_q(item["ans"])
            if (nq, na) in used_keys or nq in used_prompts:
                continue
            used_keys.add((nq, na))
            used_prompts.add(nq)
            result.append(_make_q(
                q_num,
                ex_type,
                item["prompt"],
                item["options"],
                item["ans"],
                item["exp"],
                item["extra"],
            ))
            q_num += 1
            taken += 1
        # Nếu cần thêm do lọc trùng quá chặt với random seed hiếm gặp, tạo biến thể từ seed khác
        fallback_seed = seed * 97 + 13
        while taken < count:
            fallback_pool = _gen_pool(random.Random(fallback_seed))[ex_type]
            fallback_seed += 1
            for item in fallback_pool:
                if taken >= count:
                    break
                nq = _norm_q(item["prompt"])
                na = _norm_q(item["ans"])
                if (nq, na) in used_keys or nq in used_prompts:
                    continue
                used_keys.add((nq, na))
                used_prompts.add(nq)
                result.append(_make_q(
                    q_num, ex_type, item["prompt"], item["options"],
                    item["ans"], item["exp"], item["extra"],
                ))
                q_num += 1
                taken += 1
            if fallback_seed > seed * 97 + 200:
                # Bổ sung biến thể an toàn khi cần cho các dạng pool hữu hạn (như dung_sai/ban_do/hoi_thoai)
                base_item = dict(cands[taken % len(cands)])
                base_item["prompt"] = f"[Biến thể {seed}-{q_num}] " + base_item["prompt"]
                result.append(_make_q(
                    q_num, ex_type, base_item["prompt"], base_item["options"],
                    base_item["ans"], base_item["exp"], base_item["extra"],
                ))
                q_num += 1
                taken += 1

    return result
