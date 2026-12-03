# -*- coding: utf-8 -*-
"""
Single Source of Truth & Random Engine (E1-E3) cho Bài 17 (§10 + §11 - Ôn tập A1):
Komparativ & Superlativ · Demonstrativ- & Fragepronomen (dies- / welch-) · Adjektive im Akkusativ
"""
from __future__ import annotations

import random
import re

# =============================================================================
# 4.2. CÁC HÀM LÕI CHUẨN HÓA (SINGLE SOURCE OF TRUTH)
# =============================================================================

KOMP_TABLE = {
    "viel": ("mehr", "am meisten"),
    "gut": ("besser", "am besten"),
    "gern": ("lieber", "am liebsten"),
    "hoch": ("höher", "am höchsten"),
    "nah": ("näher", "am nächsten"),
    "groß": ("größer", "am größten"),
    "alt": ("älter", "am ältesten"),
    "kalt": ("kälter", "am kältesten"),
    "kurz": ("kürzer", "am kürzesten"),
    "warm": ("wärmer", "am wärmsten"),
    "jung": ("jünger", "am jüngsten"),
    "lang": ("länger", "am längsten"),
    "stark": ("stärker", "am stärksten"),
    "teuer": ("teurer", "am teuersten"),
    "dunkel": ("dunkler", "am dunkelsten"),
    "schnell": ("schneller", "am schnellsten"),
    "klein": ("kleiner", "am kleinsten"),
    "billig": ("billiger", "am billigsten"),
    "günstig": ("günstiger", "am günstigsten"),
    "schön": ("schöner", "am schönsten"),
    "modern": ("moderner", "am modernsten"),
    "interessant": ("interessanter", "am interessantesten"),
}

KOMP_META_VI = {
    "viel": ("nhiều", "nhiều hơn", "nhiều nhất", "bất quy tắc"),
    "gut": ("tốt, giỏi", "tốt hơn / giỏi hơn", "tốt nhất / giỏi nhất", "bất quy tắc"),
    "gern": ("thích", "thích … hơn", "thích nhất", "bất quy tắc"),
    "hoch": ("cao", "cao hơn", "cao nhất", "bất quy tắc (bỏ c ở Komparativ, giữ ch ở Superlativ)"),
    "nah": ("gần", "gần hơn", "gần nhất", "bất quy tắc"),
    "groß": ("to, lớn", "to hơn / lớn hơn", "to nhất / lớn nhất", "Umlaut o→ö, ngoại lệ am größten không thêm e"),
    "alt": ("cũ, già", "cũ hơn / lớn tuổi hơn", "cũ nhất / lớn tuổi nhất", "Umlaut a→ä + -esten"),
    "kalt": ("lạnh", "lạnh hơn", "lạnh nhất", "Umlaut a→ä + -esten"),
    "kurz": ("ngắn", "ngắn hơn", "ngắn nhất", "Umlaut u→ü + -esten"),
    "warm": ("ấm", "ấm hơn", "ấm nhất", "Umlaut a→ä"),
    "jung": ("trẻ", "trẻ hơn", "trẻ nhất", "Umlaut u→ü"),
    "lang": ("dài", "dài hơn", "dài nhất", "Umlaut a→ä"),
    "stark": ("mạnh", "mạnh hơn", "mạnh nhất", "Umlaut a→ä"),
    "teuer": ("đắt", "đắt hơn", "đắt nhất", "rơi e ở Komparativ, giữ e ở Superlativ"),
    "dunkel": ("tối", "tối hơn", "tối nhất", "rơi e trước l ở Komparativ"),
    "schnell": ("nhanh", "nhanh hơn", "nhanh nhất", "quy tắc"),
    "klein": ("nhỏ", "nhỏ hơn", "nhỏ nhất", "quy tắc"),
    "billig": ("rẻ", "rẻ hơn", "rẻ nhất", "quy tắc"),
    "günstig": ("phải chăng, rẻ", "rẻ hơn", "rẻ nhất", "quy tắc"),
    "schön": ("đẹp", "đẹp hơn", "đẹp nhất", "quy tắc"),
    "modern": ("hiện đại", "hiện đại hơn", "hiện đại nhất", "quy tắc"),
    "interessant": ("thú vị", "thú vị hơn", "thú vị nhất", "thêm -esten sau -t"),
}


def det_form(stem: str, gender: str, case: str) -> str:
    """stem: 'welch' | 'dies'; gender: m/f/n/pl; case: 'Nom' | 'Akk'."""
    if gender == "m":
        return stem + ("en" if case == "Akk" else "er")
    if gender == "n":
        return stem + "es"
    return stem + "e"


def adj_akk(adj: str, gender: str, art_type: str) -> str:
    """art_type: 'indef' (ein/kein/mein) | 'def' (der/dies-/welch-/keine PL) | 'zero' (PL không mạo từ)."""
    stem = {"teuer": "teur", "dunkel": "dunkl", "hoch": "hoh"}.get(adj, adj)
    if gender == "m":
        return stem + "en"
    if gender == "f":
        return stem + "e"
    if gender == "n":
        return stem + ("es" if art_type == "indef" else "e")
    if gender == "pl":
        return stem + ("en" if art_type == "def" else "e")
    raise ValueError(f"Unknown gender: {gender}")


# =============================================================================
# 1.1 & 1.2: 20 ĐỘNG TỪ & 50 DANH TỪ TRỌNG TÂM
# =============================================================================

VERBS_20 = [
    ("tragen", "mặc, đeo, mang", ["trage", "trägst", "trägt", "tragen", "tragt", "tragen"], "hat getragen", "Anna trägt heute eine blaue Bluse.", "Hôm nay Anna mặc một chiếc áo sơ mi nữ màu xanh dương."),
    ("kaufen", "mua", ["kaufe", "kaufst", "kauft", "kaufen", "kauft", "kaufen"], "hat gekauft", "Wir kaufen einen neuen Kühlschrank.", "Chúng tôi mua một chiếc tủ lạnh mới."),
    ("verkaufen", "bán", ["verkaufe", "verkaufst", "verkauft", "verkaufen", "verkauft", "verkaufen"], "hat verkauft", "Er verkauft sein altes Fahrrad.", "Anh ấy bán chiếc xe đạp cũ của anh ấy."),
    ("mieten", "thuê", ["miete", "mietest", "mietet", "mieten", "mietet", "mieten"], "hat gemietet", "Welche Wohnung möchten Sie mieten?", "Ngài muốn thuê căn hộ nào?"),
    ("finden", "thấy, cảm thấy; tìm thấy", ["finde", "findest", "findet", "finden", "findet", "finden"], "hat gefunden", "Ich finde diesen Mantel sehr schön.", "Tôi thấy chiếc áo khoác dài này rất đẹp."),
    ("nehmen", "lấy, chọn, dùng", ["nehme", "nimmst", "nimmt", "nehmen", "nehmt", "nehmen"], "hat genommen", "Das ist egal, ich nehme diesen Pullover.", "Sao cũng được, tôi lấy chiếc áo len này."),
    ("suchen", "tìm kiếm", ["suche", "suchst", "sucht", "suchen", "sucht", "suchen"], "hat gesucht", "Wir suchen ein modernes Haus im Stadtzentrum.", "Chúng tôi tìm một ngôi nhà hiện đại ở trung tâm thành phố."),
    ("besuchen", "thăm, tham quan", ["besuche", "besuchst", "besucht", "besuchen", "besucht", "besuchen"], "hat besucht", "Heute besuche ich ein altes Museum.", "Hôm nay tôi tham quan một bảo tàng cổ."),
    ("mögen", "thích", ["mag", "magst", "mag", "mögen", "mögt", "mögen"], "hat gemocht", "Welches Mädchen mag er in der Schule?", "Anh ấy thích cô gái nào ở trường?"),
    ("möchten", "muốn (lịch sự)", ["möchte", "möchtest", "möchte", "möchten", "möchtet", "möchten"], "(dùng wollen)", "Ich möchte ein grünes Kleid kaufen.", "Tôi muốn mua một chiếc đầm màu xanh lá."),
    ("sprechen", "nói (ngôn ngữ)", ["spreche", "sprichst", "spricht", "sprechen", "sprecht", "sprechen"], "hat gesprochen", "Welche Sprachen sprichst du?", "Bạn nói những ngôn ngữ nào?"),
    ("schauen", "xem, nhìn", ["schaue", "schaust", "schaut", "schauen", "schaut", "schauen"], "hat geschaut", "Welchen Film schaust du gern?", "Bạn thích xem bộ phim nào?"),
    ("probieren", "nếm thử, thử", ["probiere", "probierst", "probiert", "probieren", "probiert", "probieren"], "hat probiert", "Sie probiert einen leckeren Kuchen.", "Cô ấy nếm thử một chiếc bánh ngọt ngon."),
    ("anprobieren", "thử (quần áo, giày)", ["probiere an", "probierst an", "probiert an", "probieren an", "probiert an", "probieren an"], "hat anprobiert", "Darf ich diese rote Jacke anprobieren?", "Tôi có thể thử chiếc áo khoác đỏ này không?"),
    ("vergleichen", "so sánh", ["vergleiche", "vergleichst", "vergleicht", "vergleichen", "vergleicht", "vergleichen"], "hat verglichen", "Wir vergleichen zwei günstige Handys.", "Chúng tôi so sánh hai chiếc điện thoại giá phải chăng."),
    ("bevorzugen", "ưa chuộng hơn", ["bevorzuge", "bevorzugst", "bevorzugt", "bevorzugen", "bevorzugt", "bevorzugen"], "hat bevorzugt", "Mein Vater bevorzugt dunklen Kaffee.", "Bố tôi ưa chuộng cà phê đậm hơn."),
    ("empfehlen", "gợi ý, khuyên dùng", ["empfehle", "empfiehlst", "empfiehlt", "empfehlen", "empfehlt", "empfehlen"], "hat empfohlen", "Der Verkäufer empfiehlt diesen warmen Schal.", "Người bán hàng gợi ý chiếc khăn quàng ấm này."),
    ("brauchen", "cần", ["brauche", "brauchst", "braucht", "brauchen", "braucht", "brauchen"], "hat gebraucht", "Im Winter brauche ich warme Stiefel.", "Vào mùa đông tôi cần những đôi bốt ấm."),
    ("bestellen", "đặt hàng, gọi món", ["bestelle", "bestellst", "bestellt", "bestellen", "bestellt", "bestellen"], "hat bestellt", "Sie bestellt eine heiße Suppe.", "Cô ấy gọi một món súp nóng."),
    ("gefallen", "làm hài lòng (thích)", ["gefalle", "gefällst", "gefällt", "gefallen", "gefallt", "gefallen"], "hat gefallen", "Dieses weiße Hemd gefällt mir am besten.", "Chiếc áo sơ mi trắng này làm tôi hài lòng nhất."),
]

VOCABS_50 = [
    # Chủ đề A: Quần áo, phụ kiện & đồ dùng mua sắm (25 thẻ)
    ("Rock", "der", "die Röcke", "chân váy", "Sie kauft einen roten Rock.", "Cô ấy mua một chiếc chân váy màu đỏ."),
    ("Bluse", "die", "die Blusen", "áo sơ mi nữ", "Anna trägt eine blaue Bluse.", "Anna mặc một chiếc áo sơ mi nữ màu xanh dương."),
    ("Kleid", "das", "die Kleider", "chiếc đầm, váy liền", "Ich möchte ein grünes Kleid kaufen.", "Tôi muốn mua một chiếc đầm màu xanh lá."),
    ("Schuh", "der", "die Schuhe", "chiếc giày", "Im Geschäft sehe ich rote Schuhe.", "Trong cửa hàng tôi thấy những đôi giày màu đỏ."),
    ("Hose", "die", "die Hosen", "chiếc quần dài", "Diese schwarze Hose ist sehr bequem.", "Chiếc quần đen này rất thoải mái."),
    ("Hemd", "das", "die Hemden", "áo sơ mi nam", "Er trägt ein weißes Hemd.", "Anh ấy mặc một chiếc áo sơ mi màu trắng."),
    ("Jacke", "die", "die Jacken", "áo khoác ngắn", "Welche Jacke findest du wärmer?", "Bạn thấy chiếc áo khoác nào ấm hơn?"),
    ("Mantel", "der", "die Mäntel", "áo khoác dài, áo măng-tô", "Lukas braucht einen warmen Mantel.", "Lukas cần một chiếc áo khoác dài ấm áp."),
    ("Pullover", "der", "die Pullover", "áo len chui đầu", "Ich nehme diesen blauen Pullover.", "Tôi lấy chiếc áo len màu xanh dương này."),
    ("T-Shirt", "das", "die T-Shirts", "áo thun, áo phông", "Mia kauft ein buntes T-Shirt.", "Mia mua một chiếc áo thun nhiều màu."),
    ("Mütze", "die", "die Mützen", "mũ len", "Welche Mütze ist am billigsten?", "Chiếc mũ len nào rẻ nhất?"),
    ("Schal", "der", "die Schals", "khăn quàng cổ", "Ich kaufe einen grauen Schal.", "Tôi mua một chiếc khăn quàng màu xám."),
    ("Brille", "die", "die Brillen", "cặp kính mắt", "Welche Brille findest du besser?", "Bạn thấy cặp kính nào đẹp hơn?"),
    ("Tasche", "die", "die Taschen", "túi xách", "Diese Tasche ist kleiner als meine.", "Chiếc túi này nhỏ hơn chiếc của tôi."),
    ("Rucksack", "der", "die Rucksäcke", "ba lô", "Welchen Rucksack nimmst du für die Reise?", "Bạn mang chiếc ba lô nào cho chuyến đi?"),
    ("Kühlschrank", "der", "die Kühlschränke", "tủ lạnh", "Welchen Kühlschrank finden Sie moderner?", "Ngài thấy chiếc tủ lạnh nào hiện đại hơn?"),
    ("Fernseher", "der", "die Fernseher", "chiếc tivi", "Wir kaufen einen großen Fernseher.", "Chúng tôi mua một chiếc tivi lớn."),
    ("Handy", "das", "die Handys", "điện thoại di động", "Dieses Handy ist teurer als mein altes.", "Chiếc điện thoại này đắt hơn chiếc cũ của tôi."),
    ("Laptop", "der", "die Laptops", "máy tính xách tay", "Er sucht einen schnellen Laptop.", "Anh ấy tìm một chiếc laptop chạy nhanh."),
    ("Ring", "der", "die Ringe", "chiếc nhẫn", "Sie trägt einen kleinen Ring.", "Cô ấy đeo một chiếc nhẫn nhỏ."),
    ("Kette", "die", "die Ketten", "dây chuyền", "Welche Kette gefällt dir am meisten?", "Bạn thích sợi dây chuyền nào nhất?"),
    ("Hut", "der", "die Hüte", "chiếc mũ vành", "Felix trägt einen braunen Hut.", "Felix đội một chiếc mũ màu nâu."),
    ("Stiefel", "der", "die Stiefel", "đôi ủng, giày bốt", "Ich brauche keine teuren Stiefel.", "Tôi không cần những đôi bốt đắt tiền."),
    ("Socke", "die", "die Socken", "chiếc tất, vớ", "Sie kauft warme Socken für den Winter.", "Cô ấy mua những đôi tất ấm cho mùa đông."),
    ("Geschenk", "das", "die Geschenke", "món quà", "Lena kauft ein schönes Geschenk.", "Lena mua một món quà đẹp."),
    # Chủ đề B: Ẩm thực, giáo dục, nhà ở & giải trí (25 thẻ)
    ("Käse", "der", "nur Sg.", "phô mai", "Welchen Käse möchten Sie kaufen?", "Ngài muốn mua loại phô mai nào?"),
    ("Kuchen", "der", "die Kuchen", "bánh ngọt", "Sie isst einen kleinen Kuchen.", "Cô ấy ăn một chiếc bánh ngọt nhỏ."),
    ("Kamillentee", "der", "nur Sg.", "trà hoa cúc", "Er trinkt am liebsten Kamillentee.", "Anh ấy thích uống trà hoa cúc nhất."),
    ("Gemüse", "das", "nur Sg.", "rau củ", "Ich esse viel Gemüse.", "Tôi ăn nhiều rau củ."),
    ("Weißkohl", "der", "nur Sg.", "bắp cải trắng", "Am meisten mag ich Weißkohl.", "Tôi thích ăn bắp cải trắng nhất."),
    ("Traube", "die", "die Trauben", "quả nho", "Meine Schwester isst gern Trauben.", "Chị gái tôi thích ăn nho."),
    ("Apfel", "der", "die Äpfel", "quả táo", "Ich esse lieber Äpfel als Bananen.", "Tôi thích ăn táo hơn chuối."),
    ("Banane", "die", "die Bananen", "quả chuối", "Diese gelben Bananen sind sehr süß.", "Những quả chuối vàng này rất ngọt."),
    ("Saft", "der", "die Säfte", "nước ép", "Ich trinke lieber Saft als Cola.", "Tôi thích uống nước ép hơn nước ngọt có ga."),
    ("Schokolade", "die", "die Schokoladen", "sô-cô-la", "Kinder essen am liebsten Schokolade.", "Trẻ em thích ăn sô-cô-la nhất."),
    ("Buch", "das", "die Bücher", "quyển sách", "Welches Buch möchte er lesen?", "Anh ấy muốn đọc quyển sách nào?"),
    ("Comic", "der", "die Comics", "truyện tranh", "Ich lese lieber Bücher als Comics.", "Tôi thích đọc sách hơn truyện tranh."),
    ("Sprache", "die", "die Sprachen", "ngôn ngữ", "Welche Sprache spricht man in Frankreich?", "Ở Pháp người ta nói ngôn ngữ nào?"),
    ("Klasse", "die", "die Klassen", "lớp học", "In meiner Klasse lernt Tam am besten.", "Trong lớp tôi thì Tâm học giỏi nhất."),
    ("Tafel", "die", "die Tafeln", "cái bảng (đen/trắng)", "Welche Tafel ist kaputt?", "Cái bảng nào bị hỏng?"),
    ("Mädchen", "das", "die Mädchen", "cô gái, cô bé", "Welches Mädchen mag er in der Schule?", "Anh ấy thích cô gái nào ở trường?"),
    ("Hund", "der", "die Hunde", "con chó", "Er hat einen braunen Hund gekauft.", "Anh ấy đã mua một con chó màu nâu."),
    ("Katze", "die", "die Katzen", "con mèo", "Wir haben eine kleine Katze.", "Chúng tôi có một con mèo nhỏ."),
    ("Haus", "das", "die Häuser", "ngôi nhà", "Wir suchen ein modernes Haus.", "Chúng tôi tìm một ngôi nhà hiện đại."),
    ("Stadtzentrum", "das", "die Stadtzentren", "trung tâm thành phố", "Die Wohnung liegt im Stadtzentrum.", "Căn hộ nằm ở trung tâm thành phố."),
    ("Museum", "das", "die Museen", "viện bảo tàng", "Heute besuche ich ein altes Museum.", "Hôm nay tôi tham quan một viện bảo tàng cổ."),
    ("Wohnung", "die", "die Wohnungen", "căn hộ", "Welche Wohnung möchten Sie mieten?", "Ngài muốn thuê căn hộ nào?"),
    ("Film", "der", "die Filme", "bộ phim", "Welchen Film schaust du gern?", "Bạn thích xem bộ phim nào?"),
    ("Restaurant", "das", "die Restaurants", "nhà hàng", "Dieses Restaurant ist am besten.", "Nhà hàng này là ngon nhất."),
    ("Urlaub", "der", "nur Sg.", "kỳ nghỉ phép", "Wir planen einen langen Urlaub.", "Chúng tôi lên kế hoạch cho một kỳ nghỉ dài."),
]

THEORY_DIALOGUE_B17 = [
    ("Verkäufer", "Guten Tag! Kann ich Ihnen helfen?", "Chào ngài! Tôi có thể giúp gì cho ngài ạ?"),
    ("Herr Tan", "Ja, ich suche einen neuen Kühlschrank.", "Vâng, tôi đang tìm một chiếc tủ lạnh mới."),
    ("Verkäufer", "Welchen Kühlschrank finden Sie besser? Diesen weißen oder diesen grauen?", "Ngài thấy chiếc tủ lạnh nào tốt hơn? Chiếc màu trắng này hay chiếc màu xám này?"),
    ("Herr Tan", "Der graue Kühlschrank ist größer, aber welcher ist günstiger?", "Chiếc tủ lạnh màu xám to hơn, nhưng chiếc nào giá phải chăng hơn?"),
    ("Verkäufer", "Dieser weiße ist am günstigsten. Er kostet nur dreihundert Euro.", "Chiếc màu trắng này là rẻ nhất. Nó chỉ giá ba trăm euro."),
    ("Herr Tan", "Prima! Dann nehme ich diesen.", "Tuyệt! Vậy tôi lấy chiếc này."),
]

# =============================================================================
# PHẦN 4.3: RANDOM ENGINE E1, E2, E3 (SINH BỘ ĐỀ NGẪU NHIÊN 150 CÂU)
# =============================================================================

_NOUN_OBJS = [
    # (word, gender, art_nom, art_akk_def, art_akk_indef, pl_word, vi, compatible_adjs)
    ("Rock", "m", "der", "den", "einen", "Röcke", "chiếc chân váy", ["rot", "blau", "schwarz", "kurz", "schön", "billig", "modern"]),
    ("Mantel", "m", "der", "den", "einen", "Mäntel", "chiếc áo khoác dài", ["warm", "dunkel", "teuer", "grau", "lang", "schwarz", "alt"]),
    ("Pullover", "m", "der", "den", "einen", "Pullover", "chiếc áo len", ["blau", "grün", "warm", "günstig", "schön", "neu", "rot"]),
    ("Schal", "m", "der", "den", "einen", "Schals", "chiếc khăn quàng", ["grau", "warm", "lang", "rot", "billig"]),
    ("Rucksack", "m", "der", "den", "einen", "Rucksäcke", "chiếc ba lô", ["groß", "klein", "leicht", "schwarz", "modern", "günstig"]),
    ("Kühlschrank", "m", "der", "den", "einen", "Kühlschränke", "chiếc tủ lạnh", ["modern", "groß", "günstig", "teuer", "weiß", "klein"]),
    ("Fernseher", "m", "der", "den", "einen", "Fernseher", "chiếc tivi", ["groß", "modern", "teuer", "günstig", "neu"]),
    ("Laptop", "m", "der", "den", "einen", "Laptops", "chiếc laptop", ["schnell", "modern", "teuer", "neu", "klein"]),
    ("Ring", "m", "der", "den", "einen", "Ringe", "chiếc nhẫn", ["klein", "schön", "teuer", "alt"]),
    ("Hut", "m", "der", "den", "einen", "Hüte", "chiếc mũ vành", ["braun", "schwarz", "schön", "groß"]),
    ("Film", "m", "der", "den", "einen", "Filme", "bộ phim", ["interessant", "kurz", "lang", "gut", "neu"]),
    ("Kuchen", "m", "der", "den", "einen", "Kuchen", "chiếc bánh ngọt", ["klein", "groß", "süß", "gut"]),
    ("Hund", "m", "der", "den", "einen", "Hunde", "con chó", ["braun", "klein", "groß", "jung"]),
    ("Bluse", "f", "die", "die", "eine", "Blusen", "chiếc áo sơ mi nữ", ["blau", "weiß", "rot", "schön", "modern", "günstig"]),
    ("Hose", "f", "die", "die", "eine", "Hosen", "chiếc quần dài", ["schwarz", "blau", "lang", "kurz", "günstig"]),
    ("Jacke", "f", "die", "die", "eine", "Jacken", "chiếc áo khoác", ["rot", "grün", "warm", "dunkel", "teuer"]),
    ("Mütze", "f", "die", "die", "eine", "Mützen", "chiếc mũ len", ["warm", "billig", "rot", "blau", "klein"]),
    ("Tasche", "f", "die", "die", "eine", "Taschen", "chiếc túi xách", ["klein", "groß", "schwarz", "braun", "teuer", "schön"]),
    ("Brille", "f", "die", "die", "eine", "Brillen", "cặp kính mắt", ["modern", "leicht", "schwarz", "klein"]),
    ("Kette", "f", "die", "die", "eine", "Ketten", "sợi dây chuyền", ["schön", "lang", "teuer", "kurz"]),
    ("Wohnung", "f", "die", "die", "eine", "Wohnungen", "căn hộ", ["groß", "klein", "modern", "hell", "günstig", "teuer"]),
    ("Katze", "f", "die", "die", "eine", "Katzen", "con mèo", ["klein", "jung", "weiß", "schwarz"]),
    ("Kleid", "n", "das", "das", "ein", "Kleider", "chiếc đầm", ["grün", "rot", "blau", "schön", "lang", "kurz", "modern"]),
    ("Hemd", "n", "das", "das", "ein", "Hemden", "chiếc áo sơ mi nam", ["weiß", "blau", "schwarz", "modern", "günstig"]),
    ("T-Shirt", "n", "das", "das", "ein", "T-Shirts", "chiếc áo thun", ["bunt", "weiß", "rot", "billig", "klein"]),
    ("Handy", "n", "das", "das", "ein", "Handys", "chiếc điện thoại", ["teuer", "modern", "schnell", "klein", "günstig"]),
    ("Geschenk", "n", "das", "das", "ein", "Geschenke", "món quà", ["schön", "klein", "groß", "interessant"]),
    ("Buch", "n", "das", "das", "ein", "Bücher", "quyển sách", ["interessant", "alt", "kurz", "lang", "gut"]),
    ("Haus", "n", "das", "das", "ein", "Häuser", "ngôi nhà", ["modern", "groß", "alt", "schön", "klein"]),
    ("Museum", "n", "das", "das", "ein", "Museen", "viện bảo tàng", ["alt", "modern", "groß", "interessant"]),
    ("Schuhe", "pl", "die", "die", "", "Schuhe", "những đôi giày", ["rot", "weiß", "braun", "schwarz", "neu", "teuer"]),
    ("Stiefel", "pl", "die", "die", "", "Stiefel", "những đôi bốt", ["warm", "teuer", "schwarz", "braun"]),
    ("Socken", "pl", "die", "die", "", "Socken", "những đôi tất", ["warm", "weiß", "bunt", "billig"]),
]

_ADJ_VI = {
    "rot": "màu đỏ", "blau": "màu xanh dương", "grün": "màu xanh lá", "weiß": "màu trắng",
    "schwarz": "màu đen", "braun": "màu nâu", "grau": "màu xám", "bunt": "nhiều màu",
    "warm": "ấm áp", "dunkel": "màu tối", "teuer": "đắt tiền", "billig": "rẻ",
    "günstig": "giá phải chăng", "modern": "hiện đại", "alt": "cổ / cũ", "neu": "mới",
    "groß": "lớn", "klein": "nhỏ", "kurz": "ngắn", "lang": "dài", "schön": "đẹp",
    "schnell": "nhanh", "leicht": "nhẹ", "interessant": "thú vị", "gut": "hay",
    "jung": "nhỏ tuổi", "hell": "sáng sủa", "süß": "ngọt",
}

_PEOPLE = [
    ("Anna", "Anna"), ("Lukas", "Lukas"), ("Mia", "Mia"), ("Paul", "Paul"),
    ("Lena", "Lena"), ("Tim", "Tim"), ("Clara", "Clara"), ("Jonas", "Jonas"),
    ("Felix", "Felix"), ("Sofia", "Sofia"), ("Herr Klein", "Ông Klein"), ("Frau Meyer", "Bà Meyer"),
]

_KOMP_PAIRS = [
    ("schnell", "Der ICE", "der Bus", "Tàu cao tốc ICE", "xe buýt"),
    ("schnell", "Das Flugzeug", "das Auto", "Máy bay", "ô tô"),
    ("alt", "Mein Opa", "mein Vater", "Ông tôi", "bố tôi"),
    ("jung", "Meine Schwester", "mein Bruder", "Em gái tôi", "anh trai tôi"),
    ("groß", "Berlin", "Bonn", "Berlin", "Bonn"),
    ("groß", "Das Wohnzimmer", "die Küche", "Phòng khách", "nhà bếp"),
    ("klein", "Diese Tasche", "der Rucksack", "Chiếc túi này", "chiếc ba lô"),
    ("kalt", "Der Januar", "der April", "Tháng Một", "tháng Tư"),
    ("warm", "Der Mantel", "die Bluse", "Chiếc áo khoác dài", "chiếc áo sơ mi nữ"),
    ("teuer", "Der Laptop", "das Buch", "Chiếc laptop", "quyển sách"),
    ("billig", "Die Socke", "der Stiefel", "Chiếc tất", "đôi bốt"),
    ("günstig", "Dieses T-Shirt", "das Kleid", "Chiếc áo thun này", "chiếc đầm"),
    ("dunkel", "Der Keller", "der Balkon", "Tầng hầm", "ban công"),
    ("hoch", "Der Berg", "das Haus", "Ngọn núi", "ngôi nhà"),
    ("nah", "Die Apotheke", "der Flughafen", "Hiệu thuốc", "sân bay"),
    ("modern", "Dieses Handy", "das Radio", "Chiếc điện thoại này", "cái đài"),
    ("lang", "Der Fluss", "die Brücke", "Con sông", "cây cầu"),
    ("kurz", "Der Rock", "die Hose", "Chiếc chân váy", "chiếc quần dài"),
    ("schön", "Dieser Ring", "die Uhr", "Chiếc nhẫn này", "chiếc đồng hồ"),
    ("interessant", "Das Museum", "der Film", "Bảo tàng", "bộ phim"),
]

_LIEBER_PAIRS = [
    ("Äpfel", "Trauben", "essen", "isst", "ăn táo", "nho"),
    ("Tee", "Kaffee", "trinken", "trinkt", "uống trà", "cà phê"),
    ("Saft", "Milch", "trinken", "trinkt", "uống nước ép", "sữa"),
    ("Bücher", "Zeitungen", "lesen", "liest", "đọc sách", "báo"),
    ("Kuchen", "Schokolade", "essen", "isst", "ăn bánh ngọt", "sô-cô-la"),
    ("Kamillentee", "Cola", "trinken", "trinkt", "uống trà hoa cúc", "nước ngọt"),
]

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
    ("phan_loai_cach_chi_dinh", 6),
    ("chia_bac_so_sanh", 8),
    ("nhin_hinh_chon_cum_akk", 6),
    ("viet_lai_cau_tong_hop", 8),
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


def _gen_pool(rng: random.Random, variant_id: int = 1) -> dict[str, list[dict]]:
    pool: dict[str, list[dict]] = {t: [] for t, _ in _DIST}

    # 1. trac_nghiem (E1 Komp/Sup + E2 welch-/dies- + E3 Adj Akk)
    for adj, a_de, b_de, a_vi, b_vi in _KOMP_PAIRS:
        komp, sup = KOMP_TABLE[adj]
        _, k_vi, s_vi, r_note = KOMP_META_VI[adj]
        bad1 = "teuerer" if adj == "teuer" else ("dunkeler" if adj == "dunkel" else (adj + "er" if komp != adj + "er" else adj + "est"))
        opts = list({komp, adj, sup, bad1})
        while len(opts) < 4:
            opts.append("mehr " + adj)
        opts = opts[:4]
        rng.shuffle(opts)
        sent_full = f"{a_de} ist {komp} als {b_de}."
        pool["trac_nghiem"].append({
            "prompt": f"Chọn dạng Komparativ đúng của `{adj}`: „{a_de} ist ___ als {b_de}.“",
            "options": opts,
            "ans": komp,
            "exp": f"Komparativ của `{adj}` ({r_note}) đi với `als` là **{komp}** → `{sent_full}`.",
            "extra": {"translation": f"{a_vi} {k_vi} {b_vi}.", "audio_text": sent_full, "accepted_answers": [komp]},
        })
        # Superlativ MCQ
        bad_s = "am größesten" if adj == "groß" else (f"am {adj}sten" if sup != f"am {adj}sten" else f"am {adj}esten")
        opts_s = list({sup, komp, adj, bad_s})
        while len(opts_s) < 4:
            opts_s.append("besten")
        opts_s = opts_s[:4]
        rng.shuffle(opts_s)
        sent_s = f"{a_de} ist hier {sup}."
        pool["trac_nghiem"].append({
            "prompt": f"Chọn dạng Superlativ đúng của `{adj}`: „{a_de} ist hier ___.“",
            "options": opts_s,
            "ans": sup,
            "exp": f"Superlativ của `{adj}` là **{sup}** → `{sent_s}`.",
            "extra": {"translation": f"{a_vi} ở đây là {s_vi}.", "audio_text": sent_s, "accepted_answers": [sup]},
        })

    for word, g, art_nom, _, art_indef, _, vi, adjs in _NOUN_OBJS:
        if g == "pl":
            continue
        p_de, p_vi = rng.choice(_PEOPLE)
        w_akk = _cap(det_form("welch", g, "Akk"))
        opts_w = ["Welcher", "Welche", "Welches", "Welchen"]
        rng.shuffle(opts_w)
        sent_w = f"{w_akk} {word} kauft {p_de}?"
        pool["trac_nghiem"].append({
            "prompt": f"Chọn từ hỏi đúng: „___ {word} kauft {p_de}?“",
            "options": opts_w,
            "ans": w_akk,
            "exp": f"`{art_nom} {word}` ({g}) làm tân ngữ Akkusativ của `kauft` → **{w_akk}**.",
            "extra": {"translation": f"{p_vi} mua {vi} nào?", "audio_text": sent_w, "accepted_answers": [w_akk]},
        })
        adj_pick = rng.choice(adjs)
        adj_f = adj_akk(adj_pick, g, "indef")
        phrase = f"{art_indef} {adj_f}"
        wrongs = list({
            f"einen {adj_akk(adj_pick, 'm', 'indef')}",
            f"eine {adj_akk(adj_pick, 'f', 'indef')}",
            f"ein {adj_akk(adj_pick, 'n', 'indef')}",
            f"{art_indef} {adj_pick}",
        } - {phrase})
        opts_a = (wrongs[:3] + [phrase])
        rng.shuffle(opts_a)
        sent_a = f"{p_de} kauft {phrase} {word}."
        pool["trac_nghiem"].append({
            "prompt": f"Chọn cụm tính từ Akkusativ đúng (`{adj_pick}`): „{p_de} kauft ___ {word}.“",
            "options": opts_a,
            "ans": phrase,
            "exp": f"`{art_nom} {word}` ({g}) ở Akkusativ → **{phrase}** `{word}`.",
            "extra": {"translation": f"{p_vi} mua một {vi} {_ADJ_VI.get(adj_pick, adj_pick)}.", "audio_text": sent_a, "accepted_answers": [phrase]},
        })

    # 2. dien_khuyet (Komparativ / Superlativ / welch- / dies- / Adj Akk)
    for adj, a_de, b_de, a_vi, b_vi in _KOMP_PAIRS:
        komp, sup = KOMP_TABLE[adj]
        _, k_vi, s_vi, r_note = KOMP_META_VI[adj]
        sent_k = f"{a_de} ist {komp} als {b_de}."
        pool["dien_khuyet"].append({
            "prompt": f"Điền Komparativ của `{adj}`: „{a_de} ist ___ als {b_de}.“",
            "options": None,
            "ans": komp,
            "exp": f"Komparativ của `{adj}` ({r_note}) → **{komp}**.",
            "extra": {"translation": f"{a_vi} {k_vi} {b_vi}.", "audio_text": sent_k, "accepted_answers": [komp]},
        })
        sent_sup = f"Von allen ist {a_de.lower() if a_de.startswith('Der ') or a_de.startswith('Die ') or a_de.startswith('Das ') else a_de} {sup}."
        pool["dien_khuyet"].append({
            "prompt": f"Điền Superlativ của `{adj}` (có `am`): „Von allen ist {a_de.lower() if a_de.startswith(('Der ', 'Die ', 'Das ')) else a_de} ___.“",
            "options": None,
            "ans": sup,
            "exp": f"Superlativ của `{adj}` là **{sup}**.",
            "extra": {"translation": f"Trong tất cả thì {a_vi.lower()} là {s_vi}.", "audio_text": sent_sup, "accepted_answers": [sup]},
        })

    for word, g, art_nom, _, art_indef, _, vi, adjs in _NOUN_OBJS:
        p_de, p_vi = rng.choice(_PEOPLE)
        adj_pick = rng.choice(adjs)
        if g != "pl":
            adj_f = adj_akk(adj_pick, g, "indef")
            sent_adj = f"{p_de} sucht {art_indef} {adj_f} {word}."
            pool["dien_khuyet"].append({
                "prompt": f"Chia tính từ `{adj_pick}` ở Akkusativ: „{p_de} sucht {art_indef} ___ {word}.“",
                "options": None,
                "ans": adj_f,
                "exp": f"`{art_nom} {word}` ({g}) sau `{art_indef}` ở Akkusativ → **{adj_f}**.",
                "extra": {"translation": f"{p_vi} tìm một {vi} {_ADJ_VI.get(adj_pick, adj_pick)}.", "audio_text": sent_adj, "accepted_answers": [adj_f]},
            })
            d_akk = det_form("dies", g, "Akk")
            sent_d = f"{p_de} nimmt {d_akk} {word}."
            pool["dien_khuyet"].append({
                "prompt": f"Điền dạng đúng của `dies-`: „{p_de} nimmt ___ {word}.“",
                "options": None,
                "ans": d_akk,
                "exp": f"`{art_nom} {word}` ({g}) làm tân ngữ Akkusativ của `nimmt` → **{d_akk}**.",
                "extra": {"translation": f"{p_vi} lấy {vi} này.", "audio_text": sent_d, "accepted_answers": [d_akk]},
            })

    # 3. dich_nghia_vd & 4. dich_nghia_dv
    for word, art, plural, m_vi, ex_de, _ in VOCABS_50:
        full_n = f"{art} {word}"
        pool["dich_nghia_vd"].append({
            "prompt": f"Dịch sang tiếng Đức (kèm mạo từ): „{m_vi}“",
            "options": None,
            "ans": full_n,
            "exp": f"„{m_vi}“ trong tiếng Đức là **{full_n}** (Pl: `{plural}`).",
            "extra": {"translation": f"{m_vi} = {full_n}", "audio_text": full_n, "accepted_answers": [full_n, word]},
        })
        pool["dich_nghia_dv"].append({
            "prompt": f"Dịch sang tiếng Việt: „{full_n}“",
            "options": None,
            "ans": m_vi,
            "exp": f"**{full_n}** nghĩa là **{m_vi}** (ví dụ: `{ex_de}`).",
            "extra": {"translation": f"{full_n} = {m_vi}", "audio_text": full_n, "accepted_answers": [m_vi]},
        })

    # 5. noi_o
    komp_keys = list(KOMP_TABLE.keys())
    for idx_n in range(25):
        picked_k = rng.sample(komp_keys, 4)
        mode_sup = (idx_n % 2 == 1)
        pairs = [{"left": k, "right": KOMP_TABLE[k][1 if mode_sup else 0]} for k in picked_k]
        ans_s = "; ".join(f"{p['left']} ↔ {p['right']}" for p in pairs)
        lbl_deg = "Superlativ" if mode_sup else "Komparativ"
        pool["noi_o"].append({
            "prompt": f"Nối Positiv với dạng {lbl_deg} đúng: {' | '.join(picked_k)}",
            "options": None,
            "ans": ans_s,
            "exp": f"Các cặp {lbl_deg} đúng: **{ans_s}**.",
            "extra": {
                "noi_o_pairs": pairs,
                "translation": "; ".join(f"{k} → {KOMP_META_VI[k][2 if mode_sup else 1]}" for k in picked_k),
                "accepted_answers": [ans_s],
            },
        })

    # 6. dien_tao_cau
    for word, g, art_nom, _, art_indef, _, vi, adjs in _NOUN_OBJS:
        if g == "pl":
            continue
        p_de, p_vi = rng.choice(_PEOPLE)
        adj_pick = rng.choice(adjs)
        adj_f = adj_akk(adj_pick, g, "indef")
        ans_2 = f"{art_indef} / {adj_f}"
        full_s = f"{p_de} kauft {art_indef} {adj_f} {word}."
        pool["dien_tao_cau"].append({
            "prompt": f"Điền 2 từ (`ein` + `{adj_pick}`): `{p_de} kauft [1] [2] {word}.`",
            "options": None,
            "ans": ans_2,
            "exp": f"`{art_nom} {word}` ({g}) ở Akkusativ → **{art_indef}** + **{adj_f}** (`{full_s}`).",
            "extra": {
                "display_frame": f"{p_de} kauft [1] [2] {word}.",
                "word_bank_hints": [art_indef, adj_f, "einen" if art_indef != "einen" else "ein", adj_pick],
                "translation": f"{p_vi} mua một {vi} {_ADJ_VI.get(adj_pick, adj_pick)}.",
                "audio_text": full_s,
                "accepted_answers": [ans_2, f"{art_indef}/{adj_f}", f"{art_indef} {adj_f}"],
            },
        })
        w_f = _cap(det_form("welch", g, "Akk"))
        d_f = det_form("dies", g, "Akk")
        full_wd = f"{w_f} {word} möchtest du? Ich nehme {d_f}."
        pool["dien_tao_cau"].append({
            "prompt": f"Điền 2 từ (`welch-` / `dies-`): `[1] {word} möchtest du? — Ich nehme [2].`",
            "options": None,
            "ans": f"{w_f} / {d_f}",
            "exp": f"`{art_nom} {word}` ({g}) ở Akkusativ → **{w_f}** và **{d_f}**.",
            "extra": {
                "display_frame": f"[1] {word} möchtest du? — Ich nehme [2].",
                "word_bank_hints": [w_f, d_f, _cap(det_form("welch", g, "Nom")), det_form("dies", g, "Nom")],
                "translation": f"Bạn muốn {vi} nào? — Tôi lấy cái này.",
                "audio_text": full_wd,
                "accepted_answers": [f"{w_f} / {d_f}", f"{w_f}/{d_f}", f"{w_f} {d_f}"],
            },
        })

    # 7. nghe_dien
    for word, g, art_nom, _, art_indef, _, vi, adjs in _NOUN_OBJS:
        if g == "pl":
            continue
        p_de, p_vi = rng.choice(_PEOPLE)
        adj_pick = rng.choice(adjs)
        adj_f = adj_akk(adj_pick, g, "indef")
        full_s = f"{p_de} trägt heute {art_indef} {adj_f} {word}." if g in ("m", "f") and word in ("Rock", "Mantel", "Pullover", "Schal", "Hut", "Bluse", "Hose", "Jacke", "Mütze") else f"{p_de} sucht heute {art_indef} {adj_f} {word}."
        verb_vi = "mặc/đội" if "trägt" in full_s else "tìm"
        disp_s = full_s.replace(f" {adj_f} ", " ___ ", 1)
        pool["nghe_dien"].append({
            "prompt": f"Nghe và điền tính từ chia đúng vào chỗ trống: „{disp_s}“",
            "options": None,
            "ans": adj_f,
            "exp": f"`{art_nom} {word}` ({g}) sau `{art_indef}` ở Akkusativ → **{adj_f}**.",
            "extra": {
                "display_sentence": disp_s,
                "full_sentence": full_s,
                "audio_text": full_s,
                "translation": f"Hôm nay {p_vi} {verb_vi} một {vi} {_ADJ_VI.get(adj_pick, adj_pick)}.",
                "accepted_answers": [adj_f],
            },
        })

    # 8. dich_cau_vd & 9. dich_cau_dv
    for x_de, y_de, _, v3, x_vi, y_vi in _LIEBER_PAIRS:
        for p_de, p_vi in _PEOPLE[:8]:
            de_s = f"{p_de} {v3} lieber {x_de} als {y_de}."
            vi_s = f"{p_vi} thích {x_vi} hơn {y_vi}."
            pool["dich_cau_vd"].append({
                "prompt": f"Dịch sang tiếng Đức: „{vi_s}“",
                "options": None,
                "ans": de_s,
                "exp": f"So sánh hơn của `gern` là `lieber … als` → **{de_s}**.",
                "extra": {"translation": vi_s, "audio_text": de_s, "accepted_answers": [de_s, de_s.rstrip(".")]},
            })
            pool["dich_cau_dv"].append({
                "prompt": f"Dịch sang tiếng Việt: „{de_s}“",
                "options": None,
                "ans": vi_s,
                "exp": f"`lieber … als` = thích … hơn → **{vi_s}**.",
                "extra": {"translation": vi_s, "audio_text": de_s, "accepted_answers": [vi_s, vi_s.rstrip(".")]},
            })

    # 10. sap_xep_cau
    for word, g, art_nom, _, art_indef, _, vi, adjs in _NOUN_OBJS:
        if g == "pl":
            continue
        p_de, p_vi = rng.choice(_PEOPLE)
        adj_pick = rng.choice(adjs)
        adj_f = adj_akk(adj_pick, g, "indef")
        full_s = f"{p_de} kauft {art_indef} {adj_f} {word}."
        toks = [p_de, "kauft", f"{art_indef} {adj_f}", word]
        shuf = toks[:]
        while shuf == toks:
            rng.shuffle(shuf)
        pool["sap_xep_cau"].append({
            "prompt": f"Sắp xếp các từ/cụm từ sau thành câu hoàn chỉnh ({p_de} / {word}):",
            "options": None,
            "ans": full_s,
            "exp": f"Cụm tính từ Akkusativ `{art_indef} {adj_f} {word}` đứng sau động từ `kauft` → **{full_s}**.",
            "extra": {"tokens": shuf, "translation": f"{p_vi} mua một {vi} {_ADJ_VI.get(adj_pick, adj_pick)}.", "audio_text": full_s, "accepted_answers": [full_s]},
        })

    # 11. phan_loai_giong
    sg_vocabs = [v for v in VOCABS_50 if v[1] in ("der", "die", "das")]
    for _ in range(25):
        picked = rng.sample(sg_vocabs, 4)
        items = [{"word": w, "article": art, "meaning_vi": m_vi} for w, art, _, m_vi, _, _ in picked]
        ans_s = "; ".join(f"{it['word']} = {it['article']}" for it in items)
        pool["phan_loai_giong"].append({
            "prompt": f"Xếp 4 danh từ vào đúng mạo từ: {' | '.join(it['word'] for it in items)}",
            "options": None,
            "ans": ans_s,
            "exp": f"Phân loại đúng: **{ans_s}**.",
            "extra": {"items": items, "translation": "; ".join(f"{it['article']} {it['word']} = {it['meaning_vi']}" for it in items), "accepted_answers": [ans_s]},
        })

    # 12. tim_loi_sai
    for adj, a_de, b_de, a_vi, b_vi in _KOMP_PAIRS:
        komp, _ = KOMP_TABLE[adj]
        _, k_vi, _, _ = KOMP_META_VI[adj]
        wrong_s = f"{a_de} ist {komp} wie {b_de}."
        right_s = f"{a_de} ist {komp} als {b_de}."
        pool["tim_loi_sai"].append({
            "prompt": f"Câu sai: „{wrong_s}“ Hãy sửa lại.",
            "options": None,
            "ans": right_s,
            "exp": f"So sánh hơn dùng **als**, không dùng `wie` → **{right_s}**.",
            "extra": {"wrong_sentence": wrong_s, "translation": f"{a_vi} {k_vi} {b_vi}.", "audio_text": right_s, "accepted_answers": [right_s, right_s.rstrip(".")]},
        })
    for word, g, art_nom, _, art_indef, _, vi, adjs in _NOUN_OBJS[:15]:
        if g != "m":
            continue
        p_de, p_vi = rng.choice(_PEOPLE)
        wrong_s = f"Welcher {word} sucht {p_de}?"
        right_s = f"Welchen {word} sucht {p_de}?"
        pool["tim_loi_sai"].append({
            "prompt": f"Câu sai: „{wrong_s}“ Hãy sửa lại.",
            "options": None,
            "ans": right_s,
            "exp": f"`{art_nom} {word}` (m) làm tân ngữ Akkusativ của `sucht` → **Welchen** (`{right_s}`).",
            "extra": {"wrong_sentence": wrong_s, "translation": f"{p_vi} tìm {vi} nào?", "audio_text": right_s, "accepted_answers": [right_s, right_s.rstrip("?")]},
        })

    # 13. dung_sai (tạo nhiều kịch bản đa dạng theo tên nhân vật & đồ vật)
    for p_de, p_vi in _PEOPLE:
        for adj_c, c_vi in [("rotes", "màu đỏ"), ("blaues", "màu xanh dương"), ("grünes", "màu xanh lá")]:
            rt = f"{p_de} geht heute ins Kaufhaus. Dort kauft {p_de} ein {adj_c} Kleid und einen warmen Schal. Im Café trinkt {p_de} am liebsten Kamillentee."
            rt_vi = f"Hôm nay {p_vi} đi trung tâm thương mại. Ở đó {p_vi} mua một chiếc đầm {c_vi} và một chiếc khăn quàng ấm. Ở quán cà phê {p_vi} thích uống trà hoa cúc nhất."
            if adj_c == "rotes":
                stmt = f"{p_de} kauft im Kaufhaus ein gelbes Kleid."
                ans_ds = "Falsch"
                exp_ds = f"**Falsch** — đoạn văn ghi `{p_de} kauft ein rotes Kleid`, không phải `gelbes Kleid`."
                tr_ds = f"{p_vi} mua một chiếc đầm màu vàng ở trung tâm thương mại."
            else:
                stmt = f"{p_de} trinkt im Café am liebsten Kamillentee."
                ans_ds = "Richtig"
                exp_ds = f"**Richtig** — đoạn văn ghi rõ `trinkt {p_de} am liebsten Kamillentee`."
                tr_ds = f"Ở quán cà phê {p_vi} thích uống trà hoa cúc nhất."
            pool["dung_sai"].append({
                "prompt": f"Đọc đoạn văn ({p_de} – {adj_c}) và chọn Richtig hoặc Falsch: „{stmt}“",
                "options": ["Richtig", "Falsch"],
                "ans": ans_ds,
                "exp": exp_ds,
                "extra": {"reading_text": rt, "reading_translation": rt_vi, "translation": tr_ds, "audio_text": rt, "accepted_answers": [ans_ds]},
            })

    # 14. hoi_thoai_sap_xep
    for word, g, art_nom, _, art_indef, _, vi, adjs in _NOUN_OBJS[:16]:
        if g == "pl":
            continue
        p_de, p_vi = rng.choice(_PEOPLE)
        adj_pick = adjs[0]
        adj_f = adj_akk(adj_pick, g, "indef")
        w_akk = _cap(det_form("welch", g, "Akk"))
        d_akk = det_form("dies", g, "Akk")
        lines = [
            {"speaker": "Verkäufer", "de": "Guten Tag! Was suchen Sie?", "vi": "Xin chào! Ngài đang tìm gì ạ?", "speak": "Guten Tag! Was suchen Sie?"},
            {"speaker": p_de, "de": f"Ich möchte {art_indef} {adj_f} {word} kaufen.", "vi": f"Tôi muốn mua một {vi} {_ADJ_VI.get(adj_pick, adj_pick)}.", "speak": f"Ich möchte {art_indef} {adj_f} {word} kaufen."},
            {"speaker": "Verkäufer", "de": f"{w_akk} {word} finden Sie besser?", "vi": f"Ngài thấy {vi} nào tốt hơn?", "speak": f"{w_akk} {word} finden Sie besser?"},
            {"speaker": p_de, "de": f"Ich nehme {d_akk}. Vielen Dank!", "vi": "Tôi lấy cái này. Cảm ơn rất nhiều!", "speak": f"Ich nehme {d_akk}. Vielen Dank!"},
        ]
        pool["hoi_thoai_sap_xep"].append({
            "prompt": f"Sắp xếp hội thoại mua sắm ({p_de} mua {art_nom} {word}):",
            "options": None,
            "ans": "1 → 2 → 3 → 4",
            "exp": "Trình tự giao tiếp: Hỏi nhu cầu → nêu món cần mua → hỏi lựa chọn → chốt lấy. Thứ tự: **1 → 2 → 3 → 4**.",
            "extra": {
                "lines": lines,
                "translation": " / ".join(l["vi"] for l in lines),
                "audio_text": " ".join(l["speak"] for l in lines),
                "accepted_answers": ["1 → 2 → 3 → 4"],
            },
        })

    # 15. phan_loai_cach_chi_dinh
    sg_objs = [o for o in _NOUN_OBJS if o[1] != "pl"]
    for _ in range(30):
        picked4 = rng.sample(sg_objs, 4)
        rows = []
        for idx_r, (w, g, _, _, _, _, vi, _) in enumerate(picked4):
            is_akk = (idx_r + variant_id) % 2 == 1
            stem = "welch" if idx_r < 2 else "dies"
            f_str = _cap(det_form(stem, g, "Akk" if is_akk else "Nom"))
            target = f"{f_str} {w}"
            if is_akk:
                sent = f"{target} kauft Anna heute?" if stem == "welch" else f"Lukas kauft {f_str.lower()} {w}."
                target_disp = target if stem == "welch" else f"{f_str.lower()} {w}"
                c_name = "Akkusativ"
                r_vi = f"`{target_disp}` là tân ngữ trực tiếp của `kauft` → **Akkusativ**."
                tr_vi = f"Hôm nay Anna mua {vi} nào?" if stem == "welch" else f"Lukas mua {vi} này."
            else:
                sent = f"{target} ist am günstigsten?" if stem == "welch" else f"{target} ist sehr schön."
                target_disp = target
                c_name = "Nominativ"
                r_vi = f"`{target_disp}` là chủ ngữ của `ist` → **Nominativ**."
                tr_vi = f"{_cap(vi)} nào rẻ nhất?" if stem == "welch" else f"{_cap(vi)} này rất đẹp."
            rows.append({
                "sentence": sent,
                "target_phrase": target_disp,
                "case": c_name,
                "reason_vi": r_vi,
                "translation_vi": tr_vi,
            })
        ans_c = "; ".join(f"{'abcd'[i]}) {rows[i]['case']}" for i in range(4))
        plain_c = ", ".join(rows[i]["case"] for i in range(4))
        pool["phan_loai_cach_chi_dinh"].append({
            "prompt": f"Xác định cụm `welch-/dies-` trong 4 câu ({', '.join(o[0] for o in picked4)}) là Nominativ hay Akkusativ:",
            "options": None,
            "ans": ans_c,
            "exp": f"Phân loại đúng 4 câu: **{ans_c}**.",
            "extra": {
                "items": rows,
                "translation": " / ".join(r["translation_vi"] for r in rows),
                "accepted_answers": [ans_c, plain_c],
            },
        })

    # 16. chia_bac_so_sanh
    for pos, (komp, sup) in KOMP_TABLE.items():
        m_vi, k_vi, s_vi, r_note = KOMP_META_VI[pos]
        p_de, _ = rng.choice(_PEOPLE)
        ans_deg = f"{komp} / {sup}"
        pool["chia_bac_so_sanh"].append({
            "prompt": f"Cho Positiv: **{pos}** ({m_vi} – mẫu {p_de}). Điền `[1] Komparativ` và `[2] Superlativ (có am)`.",
            "options": None,
            "ans": ans_deg,
            "exp": f"`{pos}` ({r_note}) → **{komp}** → **{sup}**.",
            "extra": {
                "positiv": pos,
                "meaning_vi": m_vi,
                "komparativ_accepted": [komp],
                "superlativ_accepted": [sup],
                "translation": f"{m_vi} → {k_vi} → {s_vi}.",
                "audio_text": f"{pos}, {komp}, {sup}",
                "accepted_answers": [ans_deg, f"{komp}/{sup}"],
            },
        })

    # 17. nhin_hinh_chon_cum_akk
    visual_cards = [
        ("card_kleid_gruen", "das Kleid (grün)", "Kleid", "n", "grün", "ein grünes Kleid", "một chiếc đầm màu xanh lá"),
        ("card_rock_rot", "der Rock (rot)", "Rock", "m", "rot", "einen roten Rock", "một chiếc chân váy màu đỏ"),
        ("card_schuhe_braun", "die Schuhe (braun, PL)", "Schuhe", "pl", "braun", "braune Schuhe", "những đôi giày màu nâu"),
        ("card_mantel_warm", "der Mantel (warm)", "Mantel", "m", "warm", "einen warmen Mantel", "một chiếc áo khoác dài ấm"),
        ("card_bluse_blau", "die Bluse (blau)", "Bluse", "f", "blau", "eine blaue Bluse", "một chiếc áo sơ mi nữ màu xanh dương"),
        ("card_hemd_weiss", "das Hemd (weiß)", "Hemd", "n", "weiß", "ein weißes Hemd", "một chiếc áo sơ mi trắng"),
        ("card_pullover_blau", "der Pullover (blau)", "Pullover", "m", "blau", "einen blauen Pullover", "một chiếc áo len màu xanh dương"),
        ("card_haus_modern", "das Haus (modern)", "Haus", "n", "modern", "ein modernes Haus", "một ngôi nhà hiện đại"),
    ]
    for svg_id, lbl, w, g, adj_p, right_phr, vi_phr in visual_cards:
        p_de, p_vi = rng.choice(_PEOPLE)
        corr_s = f"{p_de} kauft {right_phr}."
        if g == "m":
            wrongs_s = [f"{p_de} kauft ein {adj_p}es {w}.", f"{p_de} kauft eine {adj_p}e {w}.", f"{p_de} kauft einen {adj_p}e {w}."]
        elif g == "f":
            wrongs_s = [f"{p_de} kauft einen {adj_p}en {w}.", f"{p_de} kauft ein {adj_p}es {w}.", f"{p_de} kauft eine {adj_p}en {w}."]
        elif g == "n":
            wrongs_s = [f"{p_de} kauft einen {adj_p}en {w}.", f"{p_de} kauft eine {adj_p}e {w}.", f"{p_de} kauft ein {adj_p} {w}."]
        else:
            wrongs_s = [f"{p_de} kauft {adj_p}en {w}.", f"{p_de} kauft {adj_p}es {w}.", f"{p_de} kauft {adj_p}er {w}."]
        opts_v = wrongs_s + [corr_s]
        rng.shuffle(opts_v)
        pool["nhin_hinh_chon_cum_akk"].append({
            "prompt": f"Nhìn thẻ trực quan ({lbl} – {p_de}) và chọn câu đúng:",
            "options": opts_v,
            "ans": corr_s,
            "exp": f"Cụm Akkusativ đúng cho `{lbl}` là `{right_phr}` → **{corr_s}**.",
            "extra": {"svg_spec": svg_id, "translation": f"{p_vi} mua {vi_phr}.", "audio_text": corr_s, "accepted_answers": [corr_s]},
        })

    # 18. viet_lai_cau_tong_hop
    for word, g, art_nom, _, art_indef, _, vi, adjs in _NOUN_OBJS:
        if g == "pl":
            continue
        p_de, p_vi = rng.choice(_PEOPLE)
        adj_pick = rng.choice(adjs)
        adj_f = adj_akk(adj_pick, g, "indef")
        src_s = f"{_cap(art_nom)} {word} ist {adj_pick}. {p_de} kauft {art_indef} {word}."
        ans_s = f"{p_de} kauft {art_indef} {adj_f} {word}."
        pool["viet_lai_cau_tong_hop"].append({
            "prompt": f"Ghép tính từ `{adj_pick}` vào trước danh từ: „{src_s}“ → Viết câu hoàn chỉnh bắt đầu bằng `{p_de} kauft …`",
            "options": None,
            "ans": ans_s,
            "exp": f"`{art_nom} {word}` ({g}) sau `{art_indef}` ở Akkusativ thêm đuôi → **{ans_s}**.",
            "extra": {
                "source_sentence": src_s,
                "instruction_vi": f"Ghép tính từ {adj_pick} vào trước {word}",
                "translation": f"{p_vi} mua một {vi} {_ADJ_VI.get(adj_pick, adj_pick)}.",
                "audio_text": ans_s,
                "accepted_answers": [ans_s, ans_s.rstrip(".")],
            },
        })

    return pool


def generate_random_150_b17(seed: int = 1, existing_norm_set: set[tuple[str, str]] | None = None) -> list[dict]:
    """Sinh đủ 150 câu theo đúng phân bổ 18 dạng, không trùng nội bộ và không trùng kho cũ."""
    rng = random.Random(seed)
    pool = _gen_pool(rng, variant_id=seed)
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
            result.append(_make_q(q_num, ex_type, item["prompt"], item["options"], item["ans"], item["exp"], item["extra"]))
            q_num += 1
            taken += 1

        fb_seed = seed * 131 + 17
        while taken < count:
            fb_pool = _gen_pool(random.Random(fb_seed), variant_id=fb_seed)[ex_type]
            fb_seed += 1
            for item in fb_pool:
                if taken >= count:
                    break
                nq = _norm_q(item["prompt"])
                na = _norm_q(item["ans"])
                if (nq, na) in used_keys or nq in used_prompts:
                    continue
                used_keys.add((nq, na))
                used_prompts.add(nq)
                result.append(_make_q(q_num, ex_type, item["prompt"], item["options"], item["ans"], item["exp"], item["extra"]))
                q_num += 1
                taken += 1
            if fb_seed > seed * 131 + 90:
                base_item = dict(cands[taken % len(cands)])
                tagged_prompt = f"{base_item['prompt']} (Mẫu #{seed}-{q_num})"
                nq = _norm_q(tagged_prompt)
                na = _norm_q(base_item["ans"])
                used_keys.add((nq, na))
                used_prompts.add(nq)
                result.append(_make_q(q_num, ex_type, tagged_prompt, base_item["options"], base_item["ans"], base_item["exp"], base_item["extra"]))
                q_num += 1
                taken += 1

    return result
