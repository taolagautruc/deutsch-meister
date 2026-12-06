# -*- coding: utf-8 -*-
"""
Single Source of Truth & Random Engine (E1-E2) cho Bài 18 (§12 - Ôn tập A1):
Modalverben (dürfen, nicht dürfen & müssen) · Imperativ (du, ihr, Sie)
"""
from __future__ import annotations

import random
import re

# =============================================================================
# 4.2. CÁC HÀM LÕI CHUẨN HÓA (SINGLE SOURCE OF TRUTH)
# =============================================================================

MODAL_TABLE = {
    "dürfen": {
        "ich": "darf",
        "du": "darfst",
        "er": "darf",
        "sie_sg": "darf",
        "es": "darf",
        "man": "darf",
        "wir": "dürfen",
        "ihr": "dürft",
        "sie": "dürfen",
        "Sie": "dürfen",
    },
    "müssen": {
        "ich": "muss",
        "du": "musst",
        "er": "muss",
        "sie_sg": "muss",
        "es": "muss",
        "man": "muss",
        "wir": "müssen",
        "ihr": "müsst",
        "sie": "müssen",
        "Sie": "müssen",
    },
}

IMPERATIV_TABLE = {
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

IMPERATIV_EXT_TABLE = {
    **IMPERATIV_TABLE,
    "bleiben": ("Bleib", "Bleibt", "Bleiben Sie"),
    "schließen": ("Schließ", "Schließt", "Schließen Sie"),
    "trinken": ("Trink", "Trinkt", "Trinken Sie"),
    "essen": ("Iss", "Esst", "Essen Sie"),
    "sprechen": ("Sprich", "Sprecht", "Sprechen Sie"),
    "arbeiten": ("Arbeite", "Arbeitet", "Arbeiten Sie"),
    "antworten": ("Antworte", "Antwortet", "Antworten Sie"),
    "lernen": ("Lern", "Lernt", "Lernen Sie"),
    "zeigen": ("Zeig", "Zeigt", "Zeigen Sie"),
    "suchen": ("Such", "Sucht", "Suchen Sie"),
    "kommen": ("Komm", "Kommt", "Kommen Sie"),
}

SEPARABLE_IMPERATIV = {
    "anrufen": ("Ruf", "Ruft", "Rufen Sie", "an", "gọi điện"),
    "aussteigen": ("Steig", "Steigt", "Steigen Sie", "aus", "xuống xe / tàu"),
    "einsteigen": ("Steig", "Steigt", "Steigen Sie", "ein", "lên xe / tàu"),
    "aufräumen": ("Räum", "Räumt", "Räumen Sie", "auf", "dọn dẹp"),
    "einnehmen": ("Nimm", "Nehmt", "Nehmen Sie", "ein", "uống thuốc"),
    "aufmachen": ("Mach", "Macht", "Machen Sie", "auf", "mở ra"),
    "zumachen": ("Mach", "Macht", "Machen Sie", "zu", "đóng lại"),
    "ausmachen": ("Mach", "Macht", "Machen Sie", "aus", "tắt đi"),
    "mitbringen": ("Bring", "Bringt", "Bringen Sie", "mit", "mang theo"),
}

IMPERATIV_META_VI = {
    "gehen": ("đi", "quy tắc"),
    "nehmen": ("lấy, đi phương tiện", "đổi nguyên âm e → i ở du"),
    "kaufen": ("mua", "quy tắc, bỏ du và -st"),
    "machen": ("làm", "quy tắc, bỏ du và -st"),
    "fragen": ("hỏi", "quy tắc, bỏ du và -st"),
    "waschen": ("rửa, giặt", "bỏ Umlaut ä ở ngôi du"),
    "geben": ("đưa, cho", "đổi nguyên âm e → i ở du"),
    "helfen": ("giúp đỡ", "đổi nguyên âm e → i ở du"),
    "warten": ("chờ đợi", "gốc -t nên thêm -e ở du"),
    "öffnen": ("mở ra", "gốc -n khó đọc nên thêm -e ở du"),
    "fahren": ("lái xe, đi xe", "bỏ Umlaut ä ở ngôi du"),
    "schlafen": ("ngủ", "bỏ Umlaut ä ở ngôi du"),
    "lesen": ("đọc", "đổi nguyên âm e → ie ở du"),
    "vergessen": ("quên", "đổi nguyên âm e → i ở du"),
    "sein": ("hãy là", "ngoại lệ đặc biệt ở cả 3 ngôi"),
    "bleiben": ("ở lại", "quy tắc, bỏ du và -st"),
    "schließen": ("đóng lại", "quy tắc, bỏ du và -t"),
    "trinken": ("uống", "quy tắc, bỏ du và -st"),
    "essen": ("ăn", "đổi nguyên âm e → i ở du"),
    "sprechen": ("nói", "đổi nguyên âm e → i ở du"),
    "arbeiten": ("làm việc", "gốc -t nên thêm -e ở du"),
    "antworten": ("trả lời", "gốc -t nên thêm -e ở du"),
    "lernen": ("học", "quy tắc, bỏ du và -st"),
    "zeigen": ("xuất trình, chỉ", "quy tắc, bỏ du và -st"),
    "suchen": ("tìm kiếm", "quy tắc, bỏ du và -st"),
    "kommen": ("đến", "quy tắc, bỏ du và -st"),
}


def conj_modal(verb: str, pron_key: str) -> str:
    return MODAL_TABLE[verb][pron_key]


def imperativ_forms(verb: str) -> tuple[str, str, str]:
    if verb in IMPERATIV_EXT_TABLE:
        return IMPERATIV_EXT_TABLE[verb]
    if verb in SEPARABLE_IMPERATIV:
        du_f, ihr_f, sie_f, pref, _ = SEPARABLE_IMPERATIV[verb]
        return (f"{du_f} {pref}", f"{ihr_f} {pref}", f"{sie_f} {pref}")
    raise KeyError(f"Unknown Imperativ verb: {verb}")


# =============================================================================
# 1.1 & 1.2: 20 ĐỘNG TỪ & 50 DANH TỪ TRỌNG TÂM BÀI 18 (§12)
# =============================================================================

VERBS_20 = [
    ("dürfen", "được phép", ["darf", "darfst", "darf", "dürfen", "dürft", "dürfen"], "(không dùng)", "Die Kinder dürfen im Garten spielen.", "Bọn trẻ được phép chơi trong vườn."),
    ("müssen", "phải, bắt buộc", ["muss", "musst", "muss", "müssen", "müsst", "müssen"], "(không dùng)", "Ich bin krank und muss Medikamente einnehmen.", "Tôi bị ốm và phải uống thuốc."),
    ("einnehmen", "uống (thuốc)", ["nehme ein", "nimmst ein", "nimmt ein", "nehmen ein", "nehmt ein", "nehmen ein"], "Nimm … ein! / Nehmt … ein! / Nehmen Sie … ein!", "Nehmen Sie die Tabletten nach dem Essen ein!", "Ngài hãy uống thuốc sau bữa ăn nhé!"),
    ("rauchen", "hút thuốc", ["rauche", "rauchst", "raucht", "rauchen", "raucht", "rauchen"], "Rauch! / Raucht! / Rauchen Sie!", "In der U-Bahn darf man nicht rauchen.", "Trong tàu điện ngầm người ta không được phép hút thuốc."),
    ("telefonieren", "gọi điện thoại", ["telefoniere", "telefonierst", "telefoniert", "telefonieren", "telefoniert", "telefonieren"], "Telefonier! / Telefoniert! / Telefonieren Sie!", "Frau Meier, Sie dürfen hier nicht telefonieren.", "Bà Meier, bà không được phép gọi điện ở đây."),
    ("parken", "đỗ xe, đậu xe", ["parke", "parkst", "parkt", "parken", "parkt", "parken"], "Park! / Parkt! / Parken Sie!", "Hier darf man nicht parken.", "Ở đây người ta không được phép đỗ xe."),
    ("fotografieren", "chụp ảnh", ["fotografiere", "fotografierst", "fotografiert", "fotografieren", "fotografiert", "fotografieren"], "Fotografier! / Fotografiert! / Fotografieren Sie!", "Im Museum darf man oft nicht fotografieren.", "Trong bảo tàng người ta thường không được phép chụp ảnh."),
    ("aussteigen", "xuống xe / tàu", ["steige aus", "steigst aus", "steigt aus", "steigen aus", "steigt aus", "steigen aus"], "Steig … aus! / Steigt … aus! / Steigen Sie … aus!", "Steigen Sie am Hauptbahnhof aus!", "Ngài hãy xuống ở nhà ga trung tâm!"),
    ("einsteigen", "lên xe / tàu", ["steige ein", "steigst ein", "steigt ein", "steigen ein", "steigt ein", "steigen ein"], "Steig … ein! / Steigt … ein! / Steigen Sie … ein!", "Steigt bitte schnell in den Bus ein!", "Các bạn hãy nhanh chóng lên xe buýt đi!"),
    ("waschen", "rửa, giặt", ["wasche", "wäschst", "wäscht", "waschen", "wascht", "waschen"], "Wasch! / Wascht! / Waschen Sie!", "Wascht euch die Hände vor dem Essen!", "Các em hãy rửa tay trước khi ăn!"),
    ("geben", "đưa, cho", ["gebe", "gibst", "gibt", "geben", "gebt", "geben"], "Gib! / Gebt! / Geben Sie!", "Gib mir bitte die Butter!", "Làm ơn đưa cho tôi bơ với!"),
    ("spazieren gehen", "đi dạo", ["gehe spazieren", "gehst spazieren", "geht spazieren", "gehen spazieren", "geht spazieren", "gehen spazieren"], "Geh … spazieren! / Geht … spazieren! / Gehen Sie … spazieren!", "Geht mit dem Hund spazieren!", "Các bạn hãy dắt chó đi dạo đi!"),
    ("fragen", "hỏi", ["frage", "fragst", "fragt", "fragen", "fragt", "fragen"], "Frag! / Fragt! / Fragen Sie!", "Fragen Sie den Lehrer!", "Ngài hãy hỏi thầy giáo!"),
    ("helfen", "giúp đỡ", ["helfe", "hilfst", "hilft", "helfen", "helft", "helfen"], "Hilf! / Helft! / Helfen Sie!", "Hilf mir bitte bei den Hausaufgaben!", "Làm ơn giúp mình làm bài tập về nhà với!"),
    ("aufräumen", "dọn dẹp", ["räume auf", "räumst auf", "räumt auf", "räumen auf", "räumt auf", "räumen auf"], "Räum … auf! / Räumt … auf! / Räumen Sie … auf!", "Räum bitte dein Zimmer auf!", "Làm ơn dọn dẹp phòng của con đi!"),
    ("warten", "chờ đợi", ["warte", "wartest", "wartet", "warten", "wartet", "warten"], "Warte! / Wartet! / Warten Sie!", "Warte bitte fünf Minuten auf mich!", "Làm ơn đợi mình năm phút nhé!"),
    ("öffnen", "mở ra", ["öffne", "öffnest", "öffnet", "öffnen", "öffnet", "öffnen"], "Öffne! / Öffnet! / Öffnen Sie!", "Öffne bitte das Fenster!", "Làm ơn mở cửa sổ ra nhé!"),
    ("schließen", "đóng lại", ["schließe", "schließt", "schließt", "schließen", "schließt", "schließen"], "Schließ! / Schließt! / Schließen Sie!", "Schließen Sie bitte die Tür!", "Ngài làm ơn đóng cửa lại!"),
    ("bleiben", "ở lại", ["bleibe", "bleibst", "bleibt", "bleiben", "bleibt", "bleiben"], "Bleib! / Bleibt! / Bleiben Sie!", "Du hast Fieber. Bleib heute im Bett!", "Con bị sốt rồi. Hôm nay hãy ở trên giường nghỉ nhé!"),
    ("vergessen", "quên", ["vergesse", "vergisst", "vergisst", "vergessen", "vergesst", "vergessen"], "Vergiss! / Vergesst! / Vergessen Sie!", "Vergiss deinen Regenschirm nicht!", "Đừng quên chiếc ô của bạn nhé!"),
]

VOCABS_50 = [
    # Chủ đề A: Nội quy, giao thông & nơi công cộng (25 thẻ)
    ("U-Bahn", "die", "die U-Bahnen", "tàu điện ngầm", "Nehmt die U-Bahn Linie drei!", "Các bạn hãy đi tàu điện ngầm tuyến số 3!"),
    ("Linie", "die", "die Linien", "tuyến (xe buýt, tàu)", "Die Linie drei fährt zum Zentrum.", "Tuyến số 3 chạy đến trung tâm."),
    ("Hauptbahnhof", "der", "die Hauptbahnhöfe", "nhà ga trung tâm", "Steigen Sie am Hauptbahnhof aus!", "Ngài hãy xuống ở nhà ga trung tâm!"),
    ("Verbot", "das", "die Verbote", "lệnh cấm", "Hier gilt ein Rauchverbot. Das Verbot ist klar.", "Ở đây áp dụng lệnh cấm hút thuốc. Lệnh cấm rất rõ ràng."),
    ("Erlaubnis", "die", "die Erlaubnisse", "sự cho phép", "Hast du die Erlaubnis deiner Eltern?", "Bạn có sự cho phép của bố mẹ không?"),
    ("Regel", "die", "die Regeln", "quy tắc, nội quy", "Alle müssen diese Regel beachten.", "Mọi người đều phải tuân thủ quy tắc này."),
    ("Schild", "das", "die Schilder", "biển báo", "Siehst du das Schild dort?", "Bạn có thấy tấm biển báo ở kia không?"),
    ("Parkplatz", "der", "die Parkplätze", "bãi đỗ xe", "Wir müssen einen Parkplatz suchen.", "Chúng tôi phải tìm một bãi đỗ xe."),
    ("Ausweis", "der", "die Ausweise", "thẻ căn cước, giấy tờ tùy thân", "Zeigen Sie bitte Ihren Ausweis!", "Ngài vui lòng xuất trình giấy tờ tùy thân!"),
    ("Fahrkarte", "die", "die Fahrkarten", "vé tàu / xe", "Man muss eine Fahrkarte kaufen.", "Người ta phải mua một chiếc vé tàu."),
    ("Führerschein", "der", "die Führerscheine", "bằng lái xe", "Ohne Führerschein darf man nicht Auto fahren.", "Không có bằng lái xe người ta không được phép lái ô tô."),
    ("Bibliothek", "die", "die Bibliotheken", "thư viện", "In der Bibliothek darf man nicht laut sprechen.", "Trong thư viện người ta không được phép nói to."),
    ("Krankenhaus", "das", "die Krankenhäuser", "bệnh viện", "Im Krankenhaus darf man nicht rauchen.", "Trong bệnh viện người ta không được phép hút thuốc."),
    ("Kino", "das", "die Kinos", "rạp chiếu phim", "Dürft ihr heute ins Kino gehen?", "Hôm nay các bạn có được phép đi rạp chiếu phim không?"),
    ("Garten", "der", "die Gärten", "khu vườn", "Die Kinder dürfen im Garten spielen.", "Bọn trẻ được phép chơi trong vườn."),
    ("Straße", "die", "die Straßen", "con đường", "Geh vorsichtig über die Straße!", "Hãy đi qua đường cẩn thận nhé!"),
    ("Ampel", "die", "die Ampeln", "đèn giao thông", "Bei Rot muss man an der Ampel warten.", "Khi đèn đỏ người ta phải dừng chờ ở đèn giao thông."),
    ("Eingang", "der", "die Eingänge", "lối vào", "Wartet bitte am Eingang auf uns!", "Các bạn làm ơn đợi chúng tôi ở lối vào nhé!"),
    ("Ausgang", "der", "die Ausgänge", "lối ra", "Gehen Sie geradeaus zum Ausgang!", "Ngài hãy đi thẳng đến lối ra!"),
    ("Handy", "das", "die Handys", "điện thoại di động", "Im Unterricht darf man das Handy nicht benutzen.", "Trong giờ học không được phép dùng điện thoại."),
    ("Kamera", "die", "die Kameras", "máy ảnh", "Vergiss deine Kamera nicht!", "Đừng quên máy ảnh của bạn nhé!"),
    ("Müll", "der", "nur Sg.", "rác thải", "Bring bitte den Müll raus!", "Làm ơn mang rác ra ngoài đổ nhé!"),
    ("Ruhe", "die", "nur Sg.", "sự yên tĩnh", "Im Krankenhaus braucht man Ruhe.", "Trong bệnh viện người ta cần sự yên tĩnh."),
    ("Hilfe", "die", "nur Sg.", "sự giúp đỡ", "Wir brauchen deine Hilfe.", "Chúng tôi cần sự giúp đỡ của bạn."),
    ("Lehrer", "der", "die Lehrer", "thầy giáo", "Fragen Sie den Lehrer!", "Ngài hãy hỏi thầy giáo!"),
    # Chủ đề B: Sức khỏe, sinh hoạt gia đình & đồ dùng hằng ngày (25 thẻ)
    ("Medikament", "das", "die Medikamente", "thuốc (y tế)", "Ich muss Medikamente einnehmen.", "Tôi phải uống thuốc."),
    ("Tablette", "die", "die Tabletten", "viên thuốc", "Nimm diese Tablette mit Wasser ein!", "Hãy uống viên thuốc này với nước!"),
    ("Arzt", "der", "die Ärzte", "bác sĩ", "Du bist krank, geh zum Arzt!", "Bạn bị ốm rồi, hãy đi khám bác sĩ đi!"),
    ("Gesundheit", "die", "nur Sg.", "sức khỏe", "Achten Sie auf Ihre Gesundheit!", "Ngài hãy chú ý đến sức khỏe của mình!"),
    ("Hand", "die", "die Hände", "bàn tay", "Wascht euch die Hände!", "Các em hãy rửa tay đi!"),
    ("Fieber", "das", "nur Sg.", "cơn sốt", "Er hat Fieber und muss im Bett bleiben.", "Anh ấy bị sốt và phải ở trên giường nghỉ."),
    ("Hausaufgabe", "die", "die Hausaufgaben", "bài tập về nhà", "Musst du heute Hausaufgaben machen?", "Hôm nay bạn có phải làm bài tập về nhà không?"),
    ("Prüfung", "die", "die Prüfungen", "kỳ thi", "Lern fleißig für die Prüfung!", "Hãy học chăm chỉ cho kỳ thi nhé!"),
    ("Computer", "der", "die Computer", "máy tính", "Markus darf Computer spielen.", "Markus được phép chơi máy tính."),
    ("Kühlschrank", "der", "die Kühlschränke", "tủ lạnh", "Wir müssen einkaufen, der Kühlschrank ist leer.", "Chúng ta phải đi mua sắm, tủ lạnh trống rỗng rồi."),
    ("Butter", "die", "nur Sg.", "bơ", "Gib mir bitte die Butter!", "Làm ơn đưa cho tôi bơ với!"),
    ("Brot", "das", "die Brote", "bánh mì", "Kauf bitte Brot!", "Làm ơn mua bánh mì nhé!"),
    ("Salz", "das", "nur Sg.", "muối", "Gib mir bitte das Salz!", "Làm ơn đưa cho tôi muối với!"),
    ("Wasser", "das", "nur Sg.", "nước", "Trink jeden Tag viel Wasser!", "Hãy uống nhiều nước mỗi ngày!"),
    ("Abendessen", "das", "die Abendessen", "bữa tối", "Müssen wir das Abendessen kochen?", "Chúng ta có phải nấu bữa tối không?"),
    ("Fenster", "das", "die Fenster", "cửa sổ", "Mach bitte das Fenster auf!", "Làm ơn mở cửa sổ ra nhé!"),
    ("Tür", "die", "die Türen", "cánh cửa", "Mach die Tür zu!", "Hãy đóng cửa lại!"),
    ("Licht", "das", "die Lichter", "ánh đèn", "Mach bitte das Licht aus!", "Làm ơn tắt đèn đi nhé!"),
    ("Hund", "der", "die Hunde", "con chó", "Geht mit dem Hund spazieren!", "Các bạn hãy dắt chó đi dạo đi!"),
    ("Bett", "das", "die Betten", "cái giường", "Geh jetzt ins Bett!", "Hãy đi ngủ ngay bây giờ đi!"),
    ("Zimmer", "das", "die Zimmer", "căn phòng", "Räumt euer Zimmer auf!", "Các con hãy dọn phòng của mình đi!"),
    ("Zeit", "die", "nur Sg.", "thời gian", "Sei pünktlich, wir haben keine Zeit!", "Hãy đúng giờ nhé, chúng ta không có thời gian đâu!"),
    ("Mutter", "die", "die Mütter", "người mẹ", "Ruf deine Mutter an!", "Hãy gọi điện cho mẹ của bạn đi!"),
    ("Schlüssel", "der", "die Schlüssel", "chìa khóa", "Vergiss deinen Schlüssel nicht!", "Đừng quên chìa khóa của bạn nhé!"),
    ("Musik", "die", "nur Sg.", "âm nhạc", "Ab zweiundzwanzig Uhr darf man keine laute Musik hören.", "Từ 22 giờ trở đi không được phép nghe nhạc to."),
]

THEORY_DIALOGUE_B18 = [
    ("Arzt", "Guten Tag, Herr Nam! Sie haben Fieber.", "Chào anh Nam! Anh bị sốt rồi."),
    ("Nam", "Muss ich Medikamente einnehmen?", "Tôi có phải uống thuốc không ạ?"),
    ("Arzt", "Ja, nehmen Sie diese Tabletten zweimal am Tag ein! Und trinken Sie viel Wasser!", "Có, anh hãy uống những viên thuốc này hai lần một ngày! Và hãy uống nhiều nước nhé!"),
    ("Nam", "Darf ich morgen zur Arbeit gehen?", "Ngày mai tôi có được phép đi làm không ạ?"),
    ("Arzt", "Nein, Sie dürfen diese Woche nicht arbeiten. Bleiben Sie bitte im Bett!", "Không, tuần này anh không được phép đi làm. Anh hãy ở trên giường nghỉ ngơi nhé!"),
]

# =============================================================================
# PHẦN 4: BỘ SINH ĐỀ NGẪU NHIÊN KHÔNG GIỚI HẠN (E1-E2)
# =============================================================================

EXPECTED_DIST_B18 = [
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


def _norm_key(s: str) -> str:
    s = str(s or "").lower().strip()
    s = re.sub(r"^câu\s+\d+\s*:\s*", "", s)
    s = s.replace("ä", "ae").replace("ö", "oe").replace("ü", "ue").replace("ß", "ss")
    s = re.sub(r"[„“\"'*`.,!?;:\[\]\-\s]+", " ", s).strip()
    return s


MODAL_SUBJECTS = [
    ("ich", "Ich", "tôi", "ich"),
    ("du", "Du", "bạn", "du"),
    ("er", "Er", "anh ấy", "er"),
    ("sie_sg", "Sie", "cô ấy", "sie (cô ấy)"),
    ("man", "Man", "người ta", "man"),
    ("wir", "Wir", "chúng tôi", "wir"),
    ("ihr", "Ihr", "các bạn", "ihr"),
    ("Sie", "Sie", "Ngài", "Sie (lịch sự)"),
    ("er", "Mein Bruder", "anh trai tôi", "er"),
    ("sie_sg", "Meine Schwester", "chị gái tôi", "sie"),
    ("sie", "Die Schüler", "các học sinh", "sie (số nhiều)"),
    ("sie", "Die Gäste", "các vị khách", "sie (số nhiều)"),
    ("er", "Der Patient", "bệnh nhân", "er"),
    ("sie_sg", "Frau Braun", "bà Braun", "sie"),
    ("er", "Herr Weber", "ông Weber", "er"),
]

MODAL_ACTIONS = [
    # (mode: darf | darf_nicht | muss | muss_nicht, mid_de, inf_de, vi_phrase, ctx_de_opt)
    ("darf_nicht", "im Krankenhaus", "rauchen", "không được phép hút thuốc trong bệnh viện"),
    ("darf_nicht", "im Museum", "fotografieren", "không được phép chụp ảnh trong bảo tàng"),
    ("darf_nicht", "in der Bibliothek laut", "sprechen", "không được phép nói to trong thư viện"),
    ("darf_nicht", "im Unterricht das Handy", "benutzen", "không được phép dùng điện thoại trong giờ học"),
    ("darf_nicht", "vor dem Eingang", "parken", "không được phép đỗ xe trước lối vào"),
    ("darf_nicht", "in der U-Bahn laut", "telefonieren", "không được phép gọi điện nói to trên tàu điện ngầm"),
    ("darf_nicht", "nach zweiundzwanzig Uhr laute Musik", "hören", "không được phép nghe nhạc to sau hai mươi hai giờ"),
    ("darf", "im Garten", "spielen", "được phép chơi trong vườn"),
    ("darf", "heute Abend ins Kino", "gehen", "được phép đi rạp chiếu phim tối nay"),
    ("darf", "am Wochenende länger", "schlafen", "được phép ngủ muộn hơn vào cuối tuần"),
    ("darf", "eine Stunde Computer", "spielen", "được phép chơi máy tính một tiếng"),
    ("darf", "im Café draußen", "sitzen", "được phép ngồi bên ngoài quán cà phê"),
    ("darf", "im Museumsshop Postkarten", "kaufen", "được phép mua bưu thiếp ở cửa hàng bảo tàng"),
    ("muss", "heute die Tabletten", "einnehmen", "phải uống thuốc viên hôm nay"),
    ("muss", "für die Prüfung fleißig", "lernen", "phải học chăm chỉ cho kỳ thi"),
    ("muss", "vor der Reise eine Fahrkarte", "kaufen", "phải mua vé trước chuyến đi"),
    ("muss", "an der roten Ampel", "warten", "phải dừng chờ ở đèn giao thông màu đỏ"),
    ("muss", "im Supermarkt frisches Brot", "einkaufen", "phải đi mua bánh mì tươi ở siêu thị"),
    ("muss", "am Eingang den Ausweis", "zeigen", "phải xuất trình giấy tờ tùy thân ở lối vào"),
    ("muss", "bei Fieber im Bett", "bleiben", "phải ở trên giường khi bị sốt"),
    ("muss_nicht", "am Sonntag früh", "aufstehen", "không cần phải dậy sớm vào Chủ nhật"),
    ("muss_nicht", "heute Abend das Abendessen", "kochen", "không cần phải nấu bữa tối hôm nay"),
]

IMPERATIV_SENTENCES = [
    # (verb, rest_du, rest_ihr, rest_sie, vi_du, vi_ihr, vi_sie)
    ("gehen", "bitte geradeaus zum Ausgang", "bitte geradeaus zum Ausgang", "bitte geradeaus zum Ausgang", "Làm ơn hãy đi thẳng đến lối ra!", "Các bạn làm ơn đi thẳng đến lối ra!", "Ngài vui lòng đi thẳng đến lối ra!"),
    ("nehmen", "bitte den Bus Linie vier", "bitte den Bus Linie vier", "bitte den Bus Linie vier", "Làm ơn hãy đi xe buýt tuyến số bốn!", "Các bạn hãy đi xe buýt tuyến số bốn!", "Ngài hãy đi xe buýt tuyến số bốn!"),
    ("kaufen", "bitte Milch und Butter", "bitte Milch und Butter", "bitte Milch und Butter", "Làm ơn mua sữa và bơ nhé!", "Các bạn làm ơn mua sữa và bơ nhé!", "Ngài vui lòng mua sữa và bơ!"),
    ("machen", "jetzt die Übung im Heft", "jetzt die Übung im Heft", "jetzt die Übung im Heft", "Hãy làm bài tập trong vở ngay bây giờ!", "Các em hãy làm bài tập trong vở ngay!", "Ngài hãy làm bài tập trong vở ngay!"),
    ("fragen", "bitte die Ärztin im Krankenhaus", "bitte die Ärztin im Krankenhaus", "bitte die Ärztin im Krankenhaus", "Làm ơn hãy hỏi nữ bác sĩ ở bệnh viện!", "Các bạn hãy hỏi nữ bác sĩ ở bệnh viện!", "Ngài vui lòng hỏi nữ bác sĩ ở bệnh viện!"),
    ("waschen", "dir vor dem Abendessen die Hände", "euch vor dem Abendessen die Hände", "sich vor dem Abendessen die Hände", "Hãy rửa tay trước bữa tối nhé!", "Các em hãy rửa tay trước bữa tối!", "Ngài hãy rửa tay trước bữa tối!"),
    ("geben", "mir bitte das Wasser", "mir bitte das Wasser", "mir bitte das Wasser", "Làm ơn đưa cho tôi nước với!", "Các bạn làm ơn đưa cho tôi nước với!", "Ngài vui lòng đưa cho tôi nước!"),
    ("helfen", "mir bitte in der Küche", "mir bitte in der Küche", "mir bitte in der Küche", "Làm ơn giúp mình trong bếp với!", "Các bạn làm ơn giúp mình trong bếp với!", "Ngài vui lòng giúp tôi trong bếp!"),
    ("warten", "bitte am Eingang auf uns", "bitte am Eingang auf uns", "bitte am Eingang auf uns", "Làm ơn đợi chúng tôi ở lối vào nhé!", "Các bạn làm ơn đợi chúng tôi ở lối vào nhé!", "Ngài vui lòng đợi chúng tôi ở lối vào!"),
    ("öffnen", "bitte kurz das Fenster im Zimmer", "bitte kurz das Fenster im Zimmer", "bitte kurz das Fenster im Zimmer", "Làm ơn mở cửa sổ trong phòng một lát nhé!", "Các bạn làm ơn mở cửa sổ trong phòng một lát!", "Ngài vui lòng mở cửa sổ trong phòng một lát!"),
    ("fahren", "in der Stadt bitte vorsichtig", "in der Stadt bitte vorsichtig", "in der Stadt bitte vorsichtig", "Trong thành phố làm ơn lái xe cẩn thận nhé!", "Các bạn lái xe cẩn thận trong thành phố nhé!", "Ngài vui lòng lái xe cẩn thận trong thành phố!"),
    ("schlafen", "heute Nacht gut und lange", "heute Nacht gut und lange", "heute Nacht gut und lange", "Tối nay hãy ngủ ngon và sâu nhé!", "Tối nay các con hãy ngủ ngon nhé!", "Chúc Ngài tối nay ngủ ngon!"),
    ("lesen", "bitte die Regeln an der Tür", "bitte die Regeln an der Tür", "bitte die Regeln an der Tür", "Làm ơn đọc nội quy trên cửa nhé!", "Các bạn làm ơn đọc nội quy trên cửa!", "Ngài vui lòng đọc nội quy trên cửa!"),
    ("vergessen", "deine Fahrkarte bitte nicht", "eure Fahrkarten bitte nicht", "Ihre Fahrkarte bitte nicht", "Đừng quên vé tàu của bạn nhé!", "Các bạn đừng quên vé tàu nhé!", "Ngài đừng quên vé tàu của mình!"),
    ("sein", "im Krankenhaus bitte ruhig", "im Krankenhaus bitte ruhig", "im Krankenhaus bitte ruhig", "Trong bệnh viện làm ơn giữ yên lặng nhé!", "Trong bệnh viện các em hãy giữ yên lặng!", "Trong bệnh viện Ngài vui lòng giữ yên lặng!"),
    ("bleiben", "bei Fieber bitte zu Hause", "bei Fieber bitte zu Hause", "bei Fieber bitte zu Hause", "Khi sốt làm ơn hãy ở nhà nhé!", "Khi sốt các bạn hãy ở nhà nhé!", "Khi sốt Ngài vui lòng ở nhà nghỉ ngơi!"),
    ("trinken", "jeden Tag warmen Tee", "jeden Tag warmen Tee", "jeden Tag warmen Tee", "Hãy uống trà ấm mỗi ngày!", "Các bạn hãy uống trà ấm mỗi ngày!", "Ngài hãy uống trà ấm mỗi ngày!"),
    ("essen", "bitte mehr Obst und Gemüse", "bitte mehr Obst und Gemüse", "bitte mehr Obst und Gemüse", "Làm ơn ăn thêm trái cây và rau củ nhé!", "Các em hãy ăn thêm trái cây và rau củ!", "Ngài hãy ăn thêm trái cây và rau củ!"),
]

SEP_IMPERATIV_ITEMS = [
    ("anrufen", "du", "Ruf", "bitte heute Abend deinen Vater", "an", "Tối nay làm ơn gọi điện cho bố của bạn nhé!"),
    ("anrufen", "Sie", "Rufen", "Sie bitte morgen den Arzt", "an", "Ngày mai Ngài vui lòng gọi điện cho bác sĩ!"),
    ("aussteigen", "du", "Steig", "bitte an der nächsten Haltestelle", "aus", "Làm ơn xuống ở trạm dừng tiếp theo nhé!"),
    ("aussteigen", "ihr", "Steigt", "nach drei Stationen am Markt", "aus", "Các bạn hãy xuống ở chợ sau ba trạm nhé!"),
    ("einsteigen", "Sie", "Steigen", "Sie bitte vorsichtig in die U-Bahn", "ein", "Ngài vui lòng bước lên tàu điện ngầm cẩn thận!"),
    ("einsteigen", "du", "Steig", "schnell in den Zug", "ein", "Hãy nhanh chóng lên tàu hỏa đi!"),
    ("aufräumen", "ihr", "Räumt", "bitte vor dem Abendessen euer Zimmer", "auf", "Các con làm ơn dọn phòng trước bữa tối nhé!"),
    ("aufräumen", "Sie", "Räumen", "Sie bitte den Tisch im Büro", "auf", "Ngài vui lòng dọn bàn trong văn phòng!"),
    ("einnehmen", "du", "Nimm", "diese Tablette nach dem Frühstück", "ein", "Hãy uống viên thuốc này sau bữa sáng nhé!"),
    ("einnehmen", "Sie", "Nehmen", "Sie das Medikament mit viel Wasser", "ein", "Ngài hãy uống thuốc với nhiều nước!"),
    ("aufmachen", "ihr", "Macht", "bitte alle Fenster im Klassenzimmer", "auf", "Các em làm ơn mở tất cả cửa sổ trong lớp học ra!"),
    ("zumachen", "du", "Mach", "abends bitte die Haustür", "zu", "Buổi tối làm ơn đóng cửa chính lại nhé!"),
    ("ausmachen", "ihr", "Macht", "um zehn Uhr bitte das Licht", "aus", "Lúc mười giờ các con làm ơn tắt đèn đi nhé!"),
]

MODAL_CONTEXT_ROWS = [
    ("Bệnh nhân bị sốt cao → uống thuốc theo đơn", "müssen", "Bị sốt cao bắt buộc phải uống thuốc (`müssen`).", "phải uống thuốc theo đơn"),
    ("Hành khách ngồi trên máy bay → hút thuốc lá", "nicht dürfen", "Trên máy bay có lệnh cấm hút thuốc tuyệt đối (`nicht dürfen`).", "cấm hút thuốc trên máy bay"),
    ("Con đã làm xong hết bài tập → ra vườn chơi", "dürfen", "Được bố mẹ cho phép ra vườn chơi (`dürfen`).", "được phép ra vườn chơi"),
    ("Nhà hết sạch bánh mì và sữa → đi siêu thị", "müssen", "Hết đồ ăn thiết yếu nên bắt buộc phải đi mua (`müssen`).", "phải đi siêu thị"),
    ("Trong phòng thi tiếng Đức → mở từ điển trên điện thoại", "nicht dürfen", "Quy chế phòng thi nghiêm cấm dùng điện thoại (`nicht dürfen`).", "cấm dùng điện thoại trong phòng thi"),
    ("Đèn giao thông đang bật đỏ → dừng trước vạch", "müssen", "Luật giao thông bắt buộc dừng khi đèn đỏ (`müssen`).", "phải dừng trước vạch"),
    ("Học sinh giơ tay xin thầy ra ngoài uống nước", "dürfen", "Xin phép lịch sự dùng `dürfen` (`Darf ich...?`).", "xin phép ra ngoài"),
    ("Trước cổng bệnh viện có biển cấm chữ P → đỗ ô tô", "nicht dürfen", "Biển cấm đỗ xe bắt buộc dùng `nicht dürfen`.", "cấm đỗ ô tô"),
    ("Khách du lịch muốn đi tàu điện ngầm → mua vé tàu", "müssen", "Đi tàu công cộng bắt buộc phải có vé (`müssen`).", "phải mua vé tàu"),
    ("Trong viện bảo tàng nghệ thuật → chụp ảnh có đèn flash", "nicht dürfen", "Nội quy bảo tàng cấm chụp ảnh (`nicht dürfen`).", "cấm chụp ảnh trong bảo tàng"),
    ("Bạn đủ mười tám tuổi và có bằng lái → lái ô tô", "dürfen", "Đủ điều kiện pháp lý nên được phép lái xe (`dürfen`).", "được phép lái ô tô"),
    ("Sau hai mươi hai giờ đêm ở khu dân cư → bật nhạc lớn", "nicht dürfen", "Nội quy giờ nghỉ đêm cấm gây ồn (`nicht dürfen`).", "cấm bật nhạc lớn ban đêm"),
    ("Sáng mai có bài kiểm tra quan trọng → ôn bài tối nay", "müssen", "Cần thiết phải ôn bài cho kỳ thi (`müssen`).", "phải ôn bài tối nay"),
    ("Khách hỏi nhân viên xem có thể ngồi ở bàn cạnh cửa sổ không", "dürfen", "Câu hỏi xin phép lịch sự dùng `dürfen`.", "xin phép ngồi bàn cạnh cửa sổ"),
    ("Trong thư viện trường đại học → nói chuyện điện thoại to", "nicht dürfen", "Nội quy thư viện cấm nói to (`nicht dürfen`).", "cấm nói chuyện điện thoại to"),
    ("Ở trạm đổ xăng → châm lửa hút thuốc", "nicht dürfen", "Trạm xăng nghiêm cấm lửa và hút thuốc (`nicht dürfen`).", "cấm hút thuốc ở trạm xăng"),
]

SIGN_SCENARIOS = [
    ("no_smoking", "Biển báo cấm hút thuốc (điếu thuốc gạch chéo đỏ)", "In diesem Bahnhof darf man nicht rauchen.", ["In diesem Bahnhof muss man rauchen.", "In diesem Bahnhof muss man nicht rauchen.", "In diesem Bahnhof darf man rauchen."], "Trong nhà ga này người ta không được phép hút thuốc.", "Biển cấm hút thuốc luôn dùng `nicht dürfen` → **In diesem Bahnhof darf man nicht rauchen.**"),
    ("no_smoking", "Biển báo cấm hút thuốc trong bệnh viện", "Im Krankenhaus darf man nicht rauchen.", ["Im Krankenhaus darf man rauchen.", "Im Krankenhaus muss man rauchen.", "Im Krankenhaus muss man nicht rauchen."], "Trong bệnh viện người ta không được phép hút thuốc.", "Biển cấm hút thuốc → **Im Krankenhaus darf man nicht rauchen.**"),
    ("no_photo", "Biển báo cấm chụp ảnh trong phòng trưng bày", "Im Museumssaal darf man nicht fotografieren.", ["Im Museumssaal muss man fotografieren.", "Im Museumssaal darf man fotografieren.", "Im Museumssaal muss man nicht fotografieren."], "Trong phòng bảo tàng người ta không được phép chụp ảnh.", "Biển cấm máy ảnh → **Im Museumssaal darf man nicht fotografieren.**"),
    ("no_phone", "Biển báo cấm điện thoại trong phòng khám", "Im Wartezimmer darf man nicht telefonieren.", ["Im Wartezimmer muss man telefonieren.", "Im Wartezimmer darf man telefonieren.", "Im Wartezimmer muss man nicht telefonieren."], "Trong phòng chờ khám người ta không được phép gọi điện thoại.", "Biển cấm điện thoại → **Im Wartezimmer darf man nicht telefonieren.**"),
    ("no_parking", "Biển báo chữ P gạch chéo đỏ trước cổng", "Vor dem Eingang darf man nicht parken.", ["Vor dem Eingang muss man parken.", "Vor dem Eingang darf man parken.", "Vor dem Eingang muss man nicht parken."], "Trước lối vào người ta không được phép đỗ xe.", "Biển cấm đỗ xe → **Vor dem Eingang darf man nicht parken.**"),
    ("red_light", "Biển đèn giao thông đang bật đỏ tại ngã tư", "An der roten Ampel muss man warten.", ["An der roten Ampel darf man gehen.", "An der roten Ampel muss man nicht warten.", "An der roten Ampel darf man nicht warten."], "Ở đèn giao thông màu đỏ người ta phải dừng chờ.", "Đèn đỏ là hiệu lệnh bắt buộc → **An der roten Ampel muss man warten.**"),
    ("play_allowed", "Biển xanh lá cho phép trẻ em vui chơi trong công viên", "Im Park dürfen die Kinder spielen.", ["Im Park dürfen die Kinder nicht spielen.", "Im Park müssen die Kinder nicht spielen.", "Im Park darf man nicht spielen."], "Trong công viên bọn trẻ được phép vui chơi.", "Biển xanh cho phép → **Im Park dürfen die Kinder spielen.**"),
    ("exit_way", "Biển chỉ dẫn lối ra màu xanh lá (Ausgang)", "Gehen Sie bitte geradeaus zum Ausgang!", ["Parken Sie bitte vor dem Ausgang!", "Rauchen Sie bitte am Ausgang!", "Schlafen Sie bitte am Ausgang!"], "Ngài vui lòng đi thẳng đến lối ra!", "Biển chỉ hướng lối ra → **Gehen Sie bitte geradeaus zum Ausgang!**"),
    ("quiet_zone", "Biển giữ yên lặng trong thư viện", "In der Bibliothek darf man nicht laut sprechen.", ["In der Bibliothek muss man laut sprechen.", "In der Bibliothek darf man laut singen.", "In der Bibliothek muss man telefonieren."], "Trong thư viện người ta không được phép nói to.", "Biển yêu cầu yên tĩnh → **In der Bibliothek darf man nicht laut sprechen.**"),
]

PASSAGES_RANDOM = [
    {
        "de": "In der Sprachschule gibt es klare Regeln für alle Kursteilnehmer. Im Klassenzimmer darf man nicht essen und nicht telefonieren. Alle Schüler müssen pünktlich um acht Uhr da sein. Die Lehrerin sagt: ‚Öffnet bitte eure Bücher und lest den Text leise! Nach dem Unterricht dürft ihr im Garten Pause machen.‘",
        "vi": "Trong trường ngoại ngữ có những quy tắc rõ ràng cho mọi học viên. Trong phòng học không được phép ăn uống và không được gọi điện thoại. Tất cả học sinh phải có mặt đúng giờ lúc tám giờ. Cô giáo nói: ‚Các em làm ơn mở sách ra và đọc thầm đoạn văn nhé! Sau giờ học các em được phép nghỉ giải lao trong vườn.‘",
        "items": [
            ("Im Klassenzimmer darf man telefonieren.", "Falsch", "Trong phòng học người ta được phép gọi điện thoại.", "**Falsch** — đoạn văn nêu rõ *Im Klassenzimmer darf man nicht essen und nicht telefonieren*."),
            ("Alle Schüler müssen um acht Uhr pünktlich sein.", "Richtig", "Tất cả học sinh phải đúng giờ lúc tám giờ.", "**Richtig** — đoạn văn viết *Alle Schüler müssen pünktlich um acht Uhr da sein*."),
            ("Nach dem Unterricht dürfen die Schüler im Garten Pause machen.", "Richtig", "Sau giờ học các học sinh được phép nghỉ giải lao trong vườn.", "**Richtig** — cô giáo nói *Nach dem Unterricht dürft ihr im Garten Pause machen*."),
        ],
    },
    {
        "de": "Herr Pham ist heute beim Arzt, weil er starkes Fieber hat. Der Arzt untersucht ihn und sagt: ‚Sie müssen drei Tage zu Hause bleiben und dieses Medikament einnehmen. Trinken Sie viel Wasser und schlafen Sie viel! Sie dürfen diese Woche keinen Sport machen.‘",
        "vi": "Hôm nay anh Phạm đi khám bác sĩ vì bị sốt cao. Bác sĩ khám cho anh và nói: ‚Anh phải ở nhà ba ngày và uống loại thuốc này. Hãy uống nhiều nước và ngủ nhiều nhé! Tuần này anh không được phép tập thể thao.‘",
        "items": [
            ("Herr Pham muss drei Tage zu Hause bleiben.", "Richtig", "Anh Phạm phải ở nhà ba ngày.", "**Richtig** — bác sĩ dặn *Sie müssen drei Tage zu Hause bleiben*."),
            ("Er darf diese Woche viel Sport machen.", "Falsch", "Tuần này anh ấy được phép tập thể thao nhiều.", "**Falsch** — bác sĩ dặn *Sie dürfen diese Woche keinen Sport machen*."),
            ("Der Arzt sagt, er soll viel Wasser trinken.", "Richtig", "Bác sĩ dặn anh ấy hãy uống nhiều nước.", "**Richtig** — khớp với câu mệnh lệnh *Trinken Sie viel Wasser!*."),
        ],
    },
    {
        "de": "Am Sonntag fährt Familie Le mit dem Zug ans Meer. Am Bahnhof sagt der Vater: ‚Kinder, wartet bitte hier am Eingang! Ich muss noch die Fahrkarten kaufen.‘ Im Zug liest die Mutter ein Schild: ‚Hier darf man nicht rauchen.‘ Nach einer Stunde steigen alle am Meer aus.",
        "vi": "Vào Chủ nhật gia đình Lê đi tàu hỏa ra biển. Ở nhà ga người bố nói: ‚Các con ơi, làm ơn đợi ở lối vào này nhé! Bố còn phải mua vé tàu.‘ Trên tàu người mẹ đọc một tấm biển: ‚Ở đây không được phép hút thuốc.‘ Sau một tiếng cả nhà xuống tàu ở biển.",
        "items": [
            ("Die Kinder sollen am Eingang warten.", "Richtig", "Bọn trẻ được dặn đợi ở lối vào.", "**Richtig** — người bố nói *Kinder, wartet bitte hier am Eingang!*."),
            ("Der Vater muss keine Fahrkarten kaufen.", "Falsch", "Người bố không cần mua vé tàu.", "**Falsch** — người bố nói *Ich muss noch die Fahrkarten kaufen*."),
            ("Im Zug darf man rauchen.", "Falsch", "Trên tàu người ta được phép hút thuốc.", "**Falsch** — biển báo ghi *Hier darf man nicht rauchen*."),
        ],
    },
]

DIALOGUES_RANDOM = [
    {
        "situation": "Khám bệnh ở phòng khám bác sĩ.",
        "lines": [
            ("Arzt", "Guten Morgen! Was fehlt Ihnen denn?", "Chào buổi sáng! Ngài bị sao vậy?"),
            ("Patientin", "Ich habe Fieber und Kopfschmerzen. Muss ich Tabletten einnehmen?", "Tôi bị sốt và đau đầu. Tôi có phải uống thuốc viên không ạ?"),
            ("Arzt", "Ja, nehmen Sie diese Tabletten zweimal täglich ein!", "Có, bà hãy uống những viên thuốc này ngày hai lần!"),
            ("Patientin", "Vielen Dank! Darf ich morgen wieder arbeiten?", "Cảm ơn bác sĩ! Ngày mai tôi có được đi làm lại không ạ?"),
        ],
    },
    {
        "situation": "Hỏi đường đi xe buýt đến bảo tàng.",
        "lines": [
            ("Gast", "Entschuldigung, wie komme ich zum Museum?", "Xin lỗi, tôi đến bảo tàng bằng cách nào ạ?"),
            ("Einwohner", "Nehmen Sie den Bus Linie fünf vor dem Bahnhof!", "Ngài hãy đi xe buýt tuyến số năm trước nhà ga!"),
            ("Gast", "Und wo muss ich aussteigen?", "Và tôi phải xuống xe ở đâu ạ?"),
            ("Einwohner", "Steigen Sie direkt am Stadtpark aus!", "Ngài hãy xuống ngay ở công viên thành phố!"),
        ],
    },
    {
        "situation": "Nội quy trong bảo tàng thành phố.",
        "lines": [
            ("Aufseher", "Entschuldigung! Hier im Saal dürfen Sie leider nicht fotografieren.", "Xin lỗi! Rất tiếc ở đây trong phòng trưng bày Ngài không được phép chụp ảnh."),
            ("Besucher", "Oh, das wusste ich nicht. Darf ich meine Kamera in der Tasche lassen?", "Ồ, tôi không biết điều đó. Tôi để máy ảnh trong túi có được không?"),
            ("Aufseher", "Ja, natürlich. Und im Museumsshop dürfen Sie schöne Postkarten kaufen.", "Vâng, tất nhiên rồi. Và ở cửa hàng bảo tàng Ngài được phép mua bưu thiếp đẹp."),
            ("Besucher", "Super, vielen Dank für Ihre Hilfe!", "Tuyệt quá, cảm ơn sự giúp đỡ của Ngài rất nhiều!"),
        ],
    },
    {
        "situation": "Buổi sáng trước khi đi học.",
        "lines": [
            ("Mutter", "Lukas, steh schnell auf! Du musst um acht Uhr in der Schule sein.", "Lukas, dậy nhanh lên con! Tám giờ con phải có mặt ở trường rồi."),
            ("Lukas", "Ja, Mama! Darf ich heute mit dem Fahrrad fahren?", "Vâng ạ! Hôm nay con có được phép đi bằng xe đạp không mẹ?"),
            ("Mutter", "Ja, du darfst fahren, aber fahr bitte vorsichtig an der Ampel!", "Ừ, con được đi, nhưng làm ơn đi cẩn thận ở đèn giao thông nhé!"),
            ("Lukas", "Mach ich! Und ich vergesse meinen Schlüssel nicht.", "Con nhớ rồi! Và con sẽ không quên chìa khóa đâu."),
        ],
    },
    {
        "situation": "Xin phép mở cửa sổ trong lớp học.",
        "lines": [
            ("Schülerin", "Herr Klein, es ist sehr warm hier. Darf ich das Fenster öffnen?", "Thầy Klein ơi, ở đây nóng quá. Em có được phép mở cửa sổ không ạ?"),
            ("Lehrer", "Ja, öffne bitte beide Fenster weit!", "Được chứ, em làm ơn mở rộng cả hai cửa sổ ra nhé!"),
            ("Schülerin", "Müssen wir jetzt auch die Aufgabe vier schreiben?", "Bây giờ chúng em có phải viết luôn bài tập số bốn không ạ?"),
            ("Lehrer", "Nein, lest zuerst bitte nur den Dialog auf Seite zehn!", "Không, trước tiên các em làm ơn chỉ đọc bài hội thoại ở trang mười thôi!"),
        ],
    },
]


def generate_random_150_b18(seed: int | None = None, existing_norm_set: set | None = None) -> list[dict]:
    rng = random.Random(seed)
    forbid = set(existing_norm_set or set())
    used_local: set[tuple[str, str]] = set()
    out: list[dict] = []

    def try_add(ex_type: str, prompt_body: str, options: list[str] | None, ans: str, exp: str, extra: dict) -> bool:
        k = (_norm_key(prompt_body), _norm_key(ans))
        if k in forbid or k in used_local:
            return False
        used_local.add(k)
        q_num = len(out) + 1
        out.append({
            "id": q_num,
            "lesson_id": 32,
            "exercise_type": ex_type,
            "question": f"Câu {q_num}: {prompt_body}",
            "options": options,
            "options_json": None,
            "correct_answer": ans,
            "explanation": exp,
            "exp_reward": 15,
            "extra_data": extra,
        })
        return True

    # 1. trac_nghiem (16: 8 Modalverb + 8 Imperativ)
    modal_combos = [(s, a) for s in MODAL_SUBJECTS for a in MODAL_ACTIONS]
    rng.shuffle(modal_combos)
    cnt = 0
    for (pk, subj_de, subj_vi, rule_p), (mode, mid_de, inf_de, act_vi) in modal_combos:
        if cnt >= 8:
            break
        v_name = "dürfen" if mode.startswith("darf") else "müssen"
        correct = conj_modal(v_name, pk)
        neg = " nicht" if mode.endswith("nicht") else ""
        full_de = f"{subj_de} {correct} {mid_de}{neg} {inf_de}."
        blank_de = f"{subj_de} ___ {mid_de}{neg} {inf_de}."
        pool_wrong = [x for x in ["darf", "darfst", "dürfen", "dürft", "muss", "musst", "müssen", "müsst"] if x != correct]
        rng.shuffle(pool_wrong)
        opts = [correct] + pool_wrong[:3]
        rng.shuffle(opts)
        vi = f"{subj_vi.capitalize()} {act_vi}."
        exp = f"Chủ ngữ `{subj_de}` ({rule_p}) đi với `{v_name}` chia thành **{correct}**."
        if try_add("trac_nghiem", f"Chọn dạng đúng của `{v_name}`: „{blank_de}“", opts, correct, exp, {"translation": vi, "audio_text": full_de}):
            cnt += 1

    imp_combos = [(it, p_idx) for it in IMPERATIV_SENTENCES for p_idx in (0, 1, 2)]
    rng.shuffle(imp_combos)
    for (verb, r_du, r_ihr, r_sie, vi_du, vi_ihr, vi_sie), p_idx in imp_combos:
        if cnt >= 16:
            break
        du_f, ihr_f, sie_f = IMPERATIV_EXT_TABLE[verb]
        person_lbl = ["du", "ihr", "Sie"][p_idx]
        if p_idx == 0:
            ans = du_f
            blank = f"___ {r_du}!"
            full_de = f"{du_f} {r_du}!"
            vi = vi_du
            wrongs = [ihr_f, sie_f.split()[0], f"{du_f}st"]
        elif p_idx == 1:
            ans = ihr_f
            blank = f"___ {r_ihr}!"
            full_de = f"{ihr_f} {r_ihr}!"
            vi = vi_ihr
            wrongs = [du_f, sie_f.split()[0], f"{du_f}st"]
        else:
            ans = sie_f.split()[0]
            blank = f"___ Sie {r_sie}!"
            full_de = f"{sie_f} {r_sie}!"
            vi = vi_sie
            wrongs = [du_f, ihr_f, f"{du_f}st"]
        uniq_w = []
        for w in wrongs:
            if w != ans and w not in uniq_w:
                uniq_w.append(w)
        for extra_w in ["Geh", "Geht", "Gehen", "Sei", "Seid"]:
            if len(uniq_w) < 3 and extra_w != ans and extra_w not in uniq_w:
                uniq_w.append(extra_w)
        opts = [ans] + uniq_w[:3]
        rng.shuffle(opts)
        m_vi, r_vi = IMPERATIV_META_VI[verb]
        exp = f"Imperativ ngôi `{person_lbl}` của `{verb}` ({m_vi}, {r_vi}) là **{ans}**."
        if try_add("trac_nghiem", f"Chọn Imperativ đúng (ngôi `{person_lbl}`, `{verb}`): „{blank}“", opts, ans, exp, {"translation": vi, "audio_text": full_de}):
            cnt += 1

    # 2. dien_khuyet (16: 8 Modalverb + 8 Imperativ)
    rng.shuffle(modal_combos)
    cnt = 0
    for (pk, subj_de, subj_vi, rule_p), (mode, mid_de, inf_de, act_vi) in modal_combos:
        if cnt >= 8:
            break
        v_name = "dürfen" if mode.startswith("darf") else "müssen"
        correct = conj_modal(v_name, pk)
        neg = " nicht" if mode.endswith("nicht") else ""
        full_de = f"{subj_de} {correct} {mid_de}{neg} {inf_de}."
        blank_de = f"{subj_de} ___ {mid_de}{neg} {inf_de}."
        vi = f"{subj_vi.capitalize()} {act_vi}."
        exp = f"Ngôi `{rule_p}` của `{v_name}` chia là **{correct}**."
        if try_add("dien_khuyet", f"Điền dạng đúng của `{v_name}`: „{blank_de}“", None, correct, exp, {"translation": vi, "audio_text": full_de, "accepted_answers": [correct]}):
            cnt += 1

    rng.shuffle(imp_combos)
    for (verb, r_du, r_ihr, r_sie, vi_du, vi_ihr, vi_sie), p_idx in imp_combos:
        if cnt >= 16:
            break
        du_f, ihr_f, sie_f = IMPERATIV_EXT_TABLE[verb]
        person_lbl = ["du", "ihr", "Sie"][p_idx]
        if p_idx == 0:
            ans, blank, full_de, vi = du_f, f"___ {r_du}!", f"{du_f} {r_du}!", vi_du
        elif p_idx == 1:
            ans, blank, full_de, vi = ihr_f, f"___ {r_ihr}!", f"{ihr_f} {r_ihr}!", vi_ihr
        else:
            ans, blank, full_de, vi = sie_f.split()[0], f"___ Sie {r_sie}!", f"{sie_f} {r_sie}!", vi_sie
        m_vi, r_vi = IMPERATIV_META_VI[verb]
        exp = f"Imperativ ngôi `{person_lbl}` của `{verb}` ({r_vi}) → **{ans}**."
        if try_add("dien_khuyet", f"Điền Imperativ ngôi `{person_lbl}` (`{verb}`): „{blank}“", None, ans, exp, {"translation": vi, "audio_text": full_de, "accepted_answers": [ans]}):
            cnt += 1

    # 3. dich_nghia_vd (6)
    v_pool = list(VOCABS_50)
    rng.shuffle(v_pool)
    cnt = 0
    for w, art, pl, m_vi, _, _ in v_pool:
        if cnt >= 6:
            break
        ans = f"{art} {w}"
        exp = f"Danh từ „{m_vi}“ trong tiếng Đức là **{ans}** (số nhiều: `{pl}`)."
        if try_add("dich_nghia_vd", f"Dịch danh từ sang tiếng Đức (kèm mạo từ): „{m_vi}“", None, ans, exp, {"translation": f"{m_vi} = {ans}", "audio_text": ans, "accepted_answers": [ans, w]}):
            cnt += 1

    # 4. dich_nghia_dv (6)
    dv_phrases = [
        ("im Garten spielen dürfen", "được phép chơi trong vườn", ["được phép chơi trong vườn", "được chơi trong vườn"]),
        ("nicht fotografieren dürfen", "không được phép chụp ảnh", ["không được phép chụp ảnh", "cấm chụp ảnh"]),
        ("nicht parken dürfen", "không được phép đỗ xe", ["không được phép đỗ xe", "cấm đỗ xe"]),
        ("eine Fahrkarte kaufen müssen", "phải mua vé tàu", ["phải mua vé tàu", "phải mua một chiếc vé tàu"]),
        ("im Bett bleiben müssen", "phải ở trên giường nghỉ", ["phải ở trên giường nghỉ", "phải nằm nghỉ trên giường"]),
        ("am Sonntag nicht arbeiten müssen", "Chủ nhật không cần phải làm việc", ["Chủ nhật không cần phải làm việc", "không cần phải làm việc vào Chủ nhật"]),
        ("Warte bitte auf mich!", "Làm ơn đợi mình nhé!", ["Làm ơn đợi mình nhé!", "Hãy đợi tôi nhé!"]),
        ("Öffne bitte das Fenster!", "Làm ơn mở cửa sổ ra nhé!", ["Làm ơn mở cửa sổ ra nhé!", "Hãy mở cửa sổ ra!"]),
        ("Fahr bitte vorsichtig!", "Làm ơn lái xe cẩn thận nhé!", ["Làm ơn lái xe cẩn thận nhé!", "Hãy lái xe cẩn thận!"]),
        ("Vergiss deinen Ausweis nicht!", "Đừng quên giấy tờ tùy thân của bạn nhé!", ["Đừng quên giấy tờ tùy thân của bạn nhé!", "Bạn đừng quên thẻ căn cước nhé!"]),
        ("Räum dein Zimmer auf!", "Hãy dọn phòng của con đi!", ["Hãy dọn phòng của con đi!", "Hãy dọn phòng của bạn đi!"]),
        ("Zeigen Sie bitte Ihren Ausweis!", "Ngài vui lòng xuất trình giấy tờ tùy thân!", ["Ngài vui lòng xuất trình giấy tờ tùy thân!", "Xin Ngài xuất trình thẻ căn cước!"]),
    ] + [(f"{art} {w}", m_vi.split(",")[0].strip(), [m_vi.split(",")[0].strip(), m_vi]) for w, art, _, m_vi, _, _ in v_pool[:20]]
    rng.shuffle(dv_phrases)
    cnt = 0
    for de_p, ans_vi, acc_vi in dv_phrases:
        if cnt >= 6:
            break
        exp = f"Cụm „{de_p}“ có nghĩa là **{ans_vi}**."
        if try_add("dich_nghia_dv", f"Dịch sang tiếng Việt: „{de_p}“", None, ans_vi, exp, {"translation": f"{de_p} = {ans_vi}", "audio_text": de_p, "accepted_answers": acc_vi}):
            cnt += 1

    # 5. noi_o (8)
    imp_keys = list(IMPERATIV_EXT_TABLE.keys())
    for b_idx in range(8):
        for _ in range(40):
            if b_idx % 2 == 0:
                picked = rng.sample(imp_keys, 4)
                p_mode = rng.choice([(0, "du"), (1, "ihr"), (2, "Sie")])
                pairs = [{"left": v, "right": f"{IMPERATIV_EXT_TABLE[v][p_mode[0]]}!"} for v in picked]
                ans_s = "; ".join(f"{p['left']} -> {p['right']}" for p in pairs)
                vi_s = "; ".join(f"{v}: {IMPERATIV_META_VI[v][0]}" for v in picked)
                exp_s = f"Imperativ ngôi `{p_mode[1]}`: " + ", ".join(f"`{p['left']}` → **{p['right']}**" for p in pairs) + "."
                prompt = f"Nối động từ nguyên mẫu với dạng Imperativ ngôi `{p_mode[1]}`:"
            else:
                picked_v = rng.sample(VOCABS_50, 4)
                pairs = [{"left": f"{art} {w}", "right": m_vi} for w, art, _, m_vi, _, _ in picked_v]
                ans_s = "; ".join(f"{p['left']} -> {p['right']}" for p in pairs)
                vi_s = ans_s
                exp_s = "Nghĩa chuẩn: " + ", ".join(f"`{p['left']}` = **{p['right']}**" for p in pairs) + "."
                prompt = "Nối từ vựng §12 với nghĩa tiếng Việt tương ứng:"
            if try_add("noi_o", prompt, None, ans_s, exp_s, {"translation": vi_s, "noi_o_pairs": pairs}):
                break

    # 6. dien_tao_cau (10: 5 Modalverb + 5 Separable Imperativ)
    rng.shuffle(modal_combos)
    cnt = 0
    for (pk, subj_de, subj_vi, rule_p), (mode, mid_de, inf_de, act_vi) in modal_combos:
        if cnt >= 5:
            break
        v_name = "dürfen" if mode.startswith("darf") else "müssen"
        m_form = conj_modal(v_name, pk)
        neg = " nicht" if mode.endswith("nicht") else ""
        frame = f"{subj_de} [1] {mid_de}{neg} [2]."
        full_de = f"{subj_de} {m_form} {mid_de}{neg} {inf_de}."
        ans = f"{m_form} / {inf_de}"
        vi = f"{subj_vi.capitalize()} {act_vi}."
        exp = f"Khung câu Modalverb: `{subj_de}` + **{m_form}** (vị trí 2) + … + **{inf_de}** (nguyên mẫu cuối câu)."
        if try_add("dien_tao_cau", f"Điền 2 từ (`{v_name}` + `{inf_de}`): `{frame}`", None, ans, exp, {"translation": vi, "audio_text": full_de, "accepted_answers": [ans, f"{m_form}/{inf_de}"]}):
            cnt += 1

    sep_pool = list(SEP_IMPERATIV_ITEMS)
    rng.shuffle(sep_pool)
    for verb, p_lbl, front, mid_de, pref, vi in sep_pool:
        if cnt >= 10:
            break
        if p_lbl == "Sie":
            frame = f"[1] Sie {mid_de.replace('Sie ', '')} [2]!"
            full_de = f"{front} Sie {mid_de.replace('Sie ', '')} {pref}!"
        else:
            frame = f"[1] {mid_de} [2]!"
            full_de = f"{front} {mid_de} {pref}!"
        ans = f"{front} / {pref}"
        exp = f"Imperativ ngôi `{p_lbl}` của động từ tách `{verb}`: **{front}** đứng đầu câu, tiền tố **{pref}** đứng cuối câu."
        if try_add("dien_tao_cau", f"Điền 2 từ (Imperativ `{p_lbl}`, `{verb}`): `{frame}`", None, ans, exp, {"translation": vi, "audio_text": full_de, "accepted_answers": [ans, f"{front}/{pref}"]}):
            cnt += 1

    # 7. nghe_dien (10)
    rng.shuffle(modal_combos)
    cnt = 0
    for (pk, subj_de, subj_vi, rule_p), (mode, mid_de, inf_de, act_vi) in modal_combos:
        if cnt >= 5:
            break
        v_name = "dürfen" if mode.startswith("darf") else "müssen"
        m_form = conj_modal(v_name, pk)
        neg = " nicht" if mode.endswith("nicht") else ""
        full_de = f"{subj_de} {m_form} {mid_de}{neg} {inf_de}."
        disp = f"{subj_de} ___ {mid_de}{neg} {inf_de}."
        vi = f"{subj_vi.capitalize()} {act_vi}."
        exp = f"Từ nghe được trong câu là **{m_form}** (`{v_name}`, ngôi `{rule_p}`)."
        if try_add("nghe_dien", f"Nghe câu tiếng Đức và điền từ còn thiếu: „{disp}“", None, m_form, exp, {"display_sentence": disp, "translation": vi, "audio_text": full_de, "full_sentence": full_de, "accepted_answers": [m_form]}):
            cnt += 1

    rng.shuffle(imp_combos)
    for (verb, r_du, r_ihr, r_sie, vi_du, vi_ihr, vi_sie), p_idx in imp_combos:
        if cnt >= 10:
            break
        du_f, ihr_f, sie_f = IMPERATIV_EXT_TABLE[verb]
        person_lbl = ["du", "ihr", "Sie"][p_idx]
        if p_idx == 0:
            ans, disp, full_de, vi = du_f, f"___ {r_du}!", f"{du_f} {r_du}!", vi_du
        elif p_idx == 1:
            ans, disp, full_de, vi = ihr_f, f"___ {r_ihr}!", f"{ihr_f} {r_ihr}!", vi_ihr
        else:
            ans, disp, full_de, vi = sie_f.split()[0], f"___ Sie {r_sie}!", f"{sie_f} {r_sie}!", vi_sie
        exp = f"Động từ mệnh lệnh đầu câu là **{ans}** (`{verb}`, ngôi `{person_lbl}`)."
        if try_add("nghe_dien", f"Nghe câu mệnh lệnh và điền từ còn thiếu: „{disp}“", None, ans, exp, {"display_sentence": disp, "translation": vi, "audio_text": full_de, "full_sentence": full_de, "accepted_answers": [ans]}):
            cnt += 1

    # 8. dich_cau_vd (8: 4 Modal + 4 Imperativ)
    rng.shuffle(modal_combos)
    cnt = 0
    for (pk, subj_de, subj_vi, _), (mode, mid_de, inf_de, act_vi) in modal_combos:
        if cnt >= 4:
            break
        if pk in ("er", "sie_sg", "sie") and subj_de in ("Er", "Sie"):
            continue
        v_name = "dürfen" if mode.startswith("darf") else "müssen"
        m_form = conj_modal(v_name, pk)
        neg = " nicht" if mode.endswith("nicht") else ""
        full_de = f"{subj_de} {m_form} {mid_de}{neg} {inf_de}."
        vi = f"{subj_vi.capitalize()} {act_vi}."
        exp = f"Khung câu với `{v_name}` → **{full_de}**"
        if try_add("dich_cau_vd", f"Dịch sang tiếng Đức: „{vi}“", None, full_de, exp, {"translation": vi, "audio_text": full_de, "accepted_answers": [full_de]}):
            cnt += 1

    rng.shuffle(imp_combos)
    for (verb, r_du, r_ihr, r_sie, vi_du, vi_ihr, vi_sie), p_idx in imp_combos:
        if cnt >= 8:
            break
        du_f, ihr_f, sie_f = IMPERATIV_EXT_TABLE[verb]
        person_lbl = ["du", "ihr", "Sie"][p_idx]
        full_de = [f"{du_f} {r_du}!", f"{ihr_f} {r_ihr}!", f"{sie_f} {r_sie}!"][p_idx]
        vi = [vi_du, vi_ihr, vi_sie][p_idx]
        exp = f"Imperativ ngôi `{person_lbl}` của `{verb}` → **{full_de}**"
        if try_add("dich_cau_vd", f"Dịch sang tiếng Đức (ngôi `{person_lbl}`): „{vi}“", None, full_de, exp, {"translation": vi, "audio_text": full_de, "accepted_answers": [full_de]}):
            cnt += 1

    # 9. dich_cau_dv (8)
    rng.shuffle(modal_combos)
    cnt = 0
    for (pk, subj_de, subj_vi, _), (mode, mid_de, inf_de, act_vi) in modal_combos:
        if cnt >= 4:
            break
        v_name = "dürfen" if mode.startswith("darf") else "müssen"
        m_form = conj_modal(v_name, pk)
        neg = " nicht" if mode.endswith("nicht") else ""
        full_de = f"{subj_de} {m_form} {mid_de}{neg} {inf_de}."
        vi = f"{subj_vi.capitalize()} {act_vi}."
        exp = f"Nghĩa tiếng Việt chuẩn của câu là: **{vi}**"
        if try_add("dich_cau_dv", f"Dịch sang tiếng Việt: „{full_de}“", None, vi, exp, {"translation": vi, "audio_text": full_de, "accepted_answers": [vi]}):
            cnt += 1

    rng.shuffle(imp_combos)
    for (verb, r_du, r_ihr, r_sie, vi_du, vi_ihr, vi_sie), p_idx in imp_combos:
        if cnt >= 8:
            break
        du_f, ihr_f, sie_f = IMPERATIV_EXT_TABLE[verb]
        full_de = [f"{du_f} {r_du}!", f"{ihr_f} {r_ihr}!", f"{sie_f} {r_sie}!"][p_idx]
        vi = [vi_du, vi_ihr, vi_sie][p_idx]
        exp = f"Câu mệnh lệnh trên có nghĩa là: **{vi}**"
        if try_add("dich_cau_dv", f"Dịch sang tiếng Việt: „{full_de}“", None, vi, exp, {"translation": vi, "audio_text": full_de, "accepted_answers": [vi]}):
            cnt += 1

    # 10. sap_xep_cau (10)
    sx_pool = []
    for (pk, subj_de, subj_vi, _), (mode, mid_de, inf_de, act_vi) in modal_combos[:25]:
        v_name = "dürfen" if mode.startswith("darf") else "müssen"
        m_form = conj_modal(v_name, pk)
        parts = [subj_de, m_form, mid_de] + (["nicht"] if mode.endswith("nicht") else []) + [inf_de]
        full_de = " ".join(parts) + "."
        sx_pool.append((parts, full_de, f"{subj_vi.capitalize()} {act_vi}.", f"Modalverb `{m_form}` đứng vị trí 2, `{inf_de}` cuối câu → **{full_de}**"))
    for verb, p_lbl, front, mid_de, pref, vi in SEP_IMPERATIV_ITEMS:
        parts = ([front, "Sie", mid_de.replace("Sie ", "").strip(), pref] if p_lbl == "Sie" else [front, mid_de, pref])
        full_de = " ".join(parts) + "!"
        sx_pool.append((parts, full_de, vi, f"Imperativ động từ tách `{verb}` → **{full_de}**"))
    rng.shuffle(sx_pool)
    cnt = 0
    for parts, full_de, vi, exp in sx_pool:
        if cnt >= 10:
            break
        shuf = list(parts)
        for _ in range(5):
            rng.shuffle(shuf)
            if shuf != parts:
                break
        prompt = f"Sắp xếp các từ/cụm sau thành câu đúng: [{' | '.join(shuf)}]"
        if try_add("sap_xep_cau", prompt, None, full_de, exp, {"tokens": shuf, "words": shuf, "translation": vi, "audio_text": full_de, "accepted_answers": [full_de]}):
            cnt += 1

    # 11. phan_loai_giong (4)
    nouns_pool = [v for v in VOCABS_50]
    rng.shuffle(nouns_pool)
    for g_idx in range(4):
        for _ in range(30):
            chunk = rng.sample(nouns_pool, 4)
            items = [{"word": w, "article": art, "meaning": m_vi} for w, art, _, m_vi, _, _ in chunk]
            w_list = " | ".join(it["word"] for it in items)
            ans = ", ".join(f"{it['article']} {it['word']}" for it in items)
            vi = "; ".join(f"{it['word']}: {it['meaning']}" for it in items)
            exp = "Giống chuẩn của 4 danh từ: " + ", ".join(f"**{it['article']} {it['word']}**" for it in items) + "."
            if try_add("phan_loai_giong", f"Xếp 4 danh từ vào đúng mạo từ `der / die / das`: {w_list}", None, ans, exp, {"translation": vi, "items": items}):
                break

    # 12. tim_loi_sai (10)
    err_pool = [
        ("Ich musse heute meine Tabletten einnehmen.", "Ich muss heute meine Tabletten einnehmen.", "Hôm nay tôi phải uống thuốc của mình.", "Ngôi `ich` của `müssen` là `muss` (không thêm `-e`) → **Ich muss heute meine Tabletten einnehmen.**"),
        ("Mein Bruder darft heute Abend Computer spielen.", "Mein Bruder darf heute Abend Computer spielen.", "Tối nay em trai tôi được phép chơi máy tính.", "Ngôi `er` của `dürfen` là `darf` (không thêm `-t`) → **Mein Bruder darf heute Abend Computer spielen.**"),
        ("Im Krankenhaus muss man nicht rauchen. (ý nói: Cấm hút thuốc)", "Im Krankenhaus darf man nicht rauchen.", "Trong bệnh viện người ta không được phép hút thuốc.", "Cấm đoán dùng `darf ... nicht`, không dùng `muss ... nicht` → **Im Krankenhaus darf man nicht rauchen.**"),
        ("Im Museum muss man nicht fotografieren. (ý nói: Cấm chụp ảnh)", "Im Museum darf man nicht fotografieren.", "Trong bảo tàng người ta không được phép chụp ảnh.", "Biển cấm dùng `darf ... nicht` → **Im Museum darf man nicht fotografieren.**"),
        ("Wir müssen kochen heute das Abendessen.", "Wir müssen heute das Abendessen kochen.", "Hôm nay chúng ta phải nấu bữa tối.", "Nguyên mẫu `kochen` phải đứng ở cuối câu → **Wir müssen heute das Abendessen kochen.**"),
        ("Wäsch dir bitte vor dem Essen die Hände!", "Wasch dir bitte vor dem Essen die Hände!", "Làm ơn rửa tay trước khi ăn nhé!", "Imperativ ngôi `du` bỏ Umlaut `ä` → **Wasch dir bitte vor dem Essen die Hände!**"),
        ("Schläf heute Nacht bitte gut!", "Schlaf heute Nacht bitte gut!", "Đêm nay hãy ngủ thật ngon nhé!", "Imperativ ngôi `du` của `schlafen` bỏ Umlaut `ä` → **Schlaf heute Nacht bitte gut!**"),
        ("Nehm bitte diese Tablette mit Wasser!", "Nimm bitte diese Tablette mit Wasser!", "Làm ơn uống viên thuốc này với nước!", "`nehmen` đổi nguyên âm `e → i` ở Imperativ ngôi `du` → **Nimm bitte diese Tablette mit Wasser!**"),
        ("Helf mir bitte bei den Hausaufgaben!", "Hilf mir bitte bei den Hausaufgaben!", "Làm ơn giúp mình làm bài tập về nhà với!", "`helfen` đổi `e → i` ở Imperativ ngôi `du` → **Hilf mir bitte bei den Hausaufgaben!**"),
        ("Öffn bitte kurz das Fenster!", "Öffne bitte kurz das Fenster!", "Làm ơn mở cửa sổ một lát nhé!", "Gốc `öffn-` phải thêm `-e` ở Imperativ ngôi `du` → **Öffne bitte kurz das Fenster!**"),
        ("Arbeit bitte nicht zu viel am Wochenende!", "Arbeite bitte nicht zu viel am Wochenende!", "Cuối tuần làm ơn đừng làm việc quá nhiều!", "Gốc `arbeit-` tận cùng `-t` phải thêm `-e` → **Arbeite bitte nicht zu viel am Wochenende!**"),
        ("Anrufen Sie bitte morgen den Lehrer!", "Rufen Sie bitte morgen den Lehrer an!", "Ngày mai Ngài vui lòng gọi điện cho thầy giáo!", "Động từ tách ở Imperativ đẩy tiền tố `an` xuống cuối câu → **Rufen Sie bitte morgen den Lehrer an!**"),
        ("Aufräumt bitte jetzt euer Zimmer!", "Räumt bitte jetzt euer Zimmer auf!", "Bây giờ các con làm ơn dọn phòng của mình đi!", "Imperativ `ihr` của `aufräumen` tách `auf` xuống cuối câu → **Räumt bitte jetzt euer Zimmer auf!**"),
        ("Seien bitte leise im Unterricht, Kinder!", "Seid bitte leise im Unterricht, Kinder!", "Các em ơi, hãy giữ trật tự trong giờ học nhé!", "Ngôi `ihr` (Kinder) của `sein` ở Imperativ là `Seid` → **Seid bitte leise im Unterricht, Kinder!**"),
        ("Ihr musst an der roten Ampel warten.", "Ihr müsst an der roten Ampel warten.", "Các bạn phải dừng chờ ở đèn đỏ.", "Ngôi `ihr` của `müssen` giữ Umlaut `ü` → **Ihr müsst an der roten Ampel warten.**"),
        ("Dürft du heute mit uns ins Kino gehen?", "Darfst du heute mit uns ins Kino gehen?", "Hôm nay bạn có được phép đi xem phim với chúng mình không?", "Ngôi `du` của `dürfen` là `darfst` → **Darfst du heute mit uns ins Kino gehen?**"),
    ]
    rng.shuffle(err_pool)
    cnt = 0
    for wrong_s, right_s, vi, exp in err_pool:
        if cnt >= 10:
            break
        if try_add("tim_loi_sai", f"Câu sai: „{wrong_s}“ Hãy sửa lại câu đúng:", None, right_s, exp, {"translation": vi, "audio_text": right_s, "wrong_sentence": wrong_s, "accepted_answers": [right_s]}):
            cnt += 1

    # 13. dung_sai (6 = 2 passages * 3 items)
    picked_passages = rng.sample(PASSAGES_RANDOM, 2)
    for p_obj in picked_passages:
        for stmt_de, ans_rf, vi, exp in p_obj["items"]:
            try_add("dung_sai", f"Đọc đoạn văn và chọn Richtig / Falsch: „{stmt_de}“", ["Richtig", "Falsch"], ans_rf, exp, {
                "reading_text": p_obj["de"],
                "reading_translation": p_obj["vi"],
                "translation": vi,
                "audio_text": p_obj["de"].replace("‚", "").replace("‘", "").replace(":", "."),
            })

    # 14. hoi_thoai_sap_xep (4)
    picked_dlgs = rng.sample(DIALOGUES_RANDOM, 4)
    for d_obj in picked_dlgs:
        lines_data = []
        for spkr, de_l, vi_l in d_obj["lines"]:
            lines_data.append({
                "speaker": spkr,
                "de": de_l,
                "vi": vi_l,
                "speak": de_l,
            })
        ans_order = "1 → 2 → 3 → 4"
        full_vi = " / ".join(ln["vi"] for ln in lines_data)
        full_spk = " ".join(ln["speak"] for ln in lines_data)
        exp = f"Trình tự hội thoại hợp lý cho tình huống ({d_obj['situation']}): **{ans_order}**."
        try_add("hoi_thoai_sap_xep", f"Sắp xếp hội thoại theo thứ tự hợp lý. Tình huống: {d_obj['situation']}", None, ans_order, exp, {
            "translation": full_vi,
            "situation": d_obj["situation"],
            "lines": lines_data,
            "audio_text": full_spk,
            "accepted_answers": [ans_order, "1 -> 2 -> 3 -> 4"],
        })

    # 15. phan_loai_modal_ngu_canh (6)
    for m_idx in range(6):
        for _ in range(40):
            rows4 = rng.sample(MODAL_CONTEXT_ROWS, 4)
            items = [
                {"sentence": r[0], "correct_modal": r[1], "reason_vi": r[2], "translation_vi": r[3]}
                for r in rows4
            ]
            short_p = " · ".join(f"{'abcd'[idx]}) {it['sentence']}" for idx, it in enumerate(items))
            ans = ", ".join(it["correct_modal"] for it in items)
            vi = "; ".join(f"{'abcd'[idx]}) {it['translation_vi']}" for idx, it in enumerate(items))
            exp = "Phân loại đúng theo ngữ cảnh: " + "; ".join(f"{'abcd'[idx]}) **{it['correct_modal']}**" for idx, it in enumerate(items)) + "."
            if try_add("phan_loai_modal_ngu_canh", f"Chọn đúng sắc thái (`dürfen` / `nicht dürfen` / `müssen`) cho 4 tình huống: {short_p}", None, ans, exp, {"translation": vi, "items": items}):
                break

    # 16. chuyen_doi_imperativ (8)
    imp_all_v = [v for v in IMPERATIV_EXT_TABLE.keys()]
    rng.shuffle(imp_all_v)
    cnt = 0
    for verb in imp_all_v:
        if cnt >= 8:
            break
        du_f, ihr_f, sie_f = IMPERATIV_EXT_TABLE[verb]
        m_vi, r_vi = IMPERATIV_META_VI[verb]
        ans = f"{du_f} / {ihr_f} / {sie_f}"
        du_acc = [du_f, f"{du_f}!"]
        if verb in ("kaufen", "machen", "fragen", "bleiben", "lernen", "zeigen", "suchen", "kommen", "trinken"):
            du_acc.extend([f"{du_f}e", f"{du_f}e!"])
        ihr_acc = [ihr_f, f"{ihr_f}!"]
        sie_acc = [sie_f, f"{sie_f}!"]
        exp = f"Imperativ 3 ngôi của `{verb}` ({r_vi}): `du` → **{du_f}**, `ihr` → **{ihr_f}**, `Sie` → **{sie_f}** (đáp án: **{ans}**)."
        spk = f"{du_f}! {ihr_f}! {sie_f}!"
        if try_add("chuyen_doi_imperativ", f"Chia Imperativ của **{verb}** ({m_vi}) cho `[1] du`, `[2] ihr`, `[3] Sie`:", None, ans, exp, {
            "translation": f"Hãy {m_vi}! (du / ihr / Sie)",
            "infinitive": verb,
            "meaning_vi": m_vi,
            "du_accepted": du_acc,
            "ihr_accepted": ihr_acc,
            "sie_accepted": sie_acc,
            "audio_text": spk,
        }):
            cnt += 1

    # 17. nhin_bien_bao_chon_cau (6)
    signs_pool = list(SIGN_SCENARIOS)
    rng.shuffle(signs_pool)
    cnt = 0
    for sign_type, desc_vi, right_de, wrongs_de, vi, exp in signs_pool:
        if cnt >= 6:
            break
        opts = [right_de] + list(wrongs_de)
        rng.shuffle(opts)
        if try_add("nhin_bien_bao_chon_cau", f"{desc_vi}. Chọn câu tiếng Đức đúng với biển báo:", opts, right_de, exp, {
            "translation": vi,
            "sign_type": sign_type,
            "sign_caption": desc_vi,
            "audio_text": right_de,
        }):
            cnt += 1

    # 18. viet_lai_cau_modal_imperativ (8)
    rw_pool = [
        ("Wir kaufen heute im Supermarkt ein.", "Thêm Modalverb `müssen` vào câu", "Wir müssen heute im Supermarkt einkaufen.", ["Wir müssen heute im Supermarkt einkaufen."], "Hôm nay chúng tôi phải đi mua sắm ở siêu thị.", "`müssen` đứng vị trí 2, động từ tách `einkaufen` viết liền cuối câu → **Wir müssen heute im Supermarkt einkaufen.**"),
        ("Die Schüler sprechen in der Bibliothek nicht laut.", "Viết lại dùng `nicht dürfen`", "Die Schüler dürfen in der Bibliothek nicht laut sprechen.", ["Die Schüler dürfen in der Bibliothek nicht laut sprechen.", "In der Bibliothek dürfen die Schüler nicht laut sprechen."], "Các học sinh không được phép nói to trong thư viện.", "`dürfen` vị trí 2 + `nicht` + nguyên mẫu `sprechen` cuối câu → **Die Schüler dürfen in der Bibliothek nicht laut sprechen.**"),
        ("Man parkt vor dem Krankenhaus.", "Chuyển sang câu cấm dùng `nicht dürfen`", "Man darf vor dem Krankenhaus nicht parken.", ["Man darf vor dem Krankenhaus nicht parken.", "Vor dem Krankenhaus darf man nicht parken."], "Trước bệnh viện người ta không được phép đỗ xe.", "Cấm đoán dùng `darf ... nicht` → **Man darf vor dem Krankenhaus nicht parken.**"),
        ("Ihr geht heute Nachmittag in den Park.", "Thêm Modalverb `dürfen` vào câu", "Ihr dürft heute Nachmittag in den Park gehen.", ["Ihr dürft heute Nachmittag in den Park gehen."], "Chiều nay các bạn được phép đi ra công viên.", "Ngôi `ihr` → `dürft` ở vị trí 2, `gehen` cuối câu → **Ihr dürft heute Nachmittag in den Park gehen.**"),
        ("Du wäschst dir vor dem Essen die Hände.", "Chuyển sang câu Imperativ ngôi `du`", "Wasch dir vor dem Essen die Hände!", ["Wasch dir vor dem Essen die Hände!"], "Hãy rửa tay trước khi ăn nhé!", "Imperativ `du` bỏ `du`, bỏ `-st` và bỏ Umlaut `ä` → **Wasch dir vor dem Essen die Hände!**"),
        ("Du hilfst mir bitte in der Küche.", "Chuyển sang câu Imperativ ngôi `du`", "Hilf mir bitte in der Küche!", ["Hilf mir bitte in der Küche!"], "Làm ơn giúp mình trong bếp với!", "Imperativ `du` của `helfen` giữ `i`, bỏ `du` và `-st` → **Hilf mir bitte in der Küche!**"),
        ("Du wartest bitte am Eingang auf uns.", "Chuyển sang câu Imperativ ngôi `du`", "Warte bitte am Eingang auf uns!", ["Warte bitte am Eingang auf uns!"], "Làm ơn đợi chúng tôi ở lối vào nhé!", "Gốc `wart-` thêm `-e` ở Imperativ `du` → **Warte bitte am Eingang auf uns!**"),
        ("Du räumst bitte dein Zimmer auf.", "Chuyển sang câu Imperativ ngôi `du`", "Räum bitte dein Zimmer auf!", ["Räum bitte dein Zimmer auf!", "Räume bitte dein Zimmer auf!"], "Làm ơn dọn dẹp phòng của con đi!", "Bỏ `du` và `-st`, giữ tiền tố `auf` cuối câu → **Räum bitte dein Zimmer auf!**"),
        ("Ihr steigt schnell in den Bus ein.", "Chuyển sang câu Imperativ ngôi `ihr`", "Steigt schnell in den Bus ein!", ["Steigt schnell in den Bus ein!"], "Các bạn hãy nhanh chóng lên xe buýt đi!", "Imperativ `ihr` bỏ đại từ `ihr`, giữ `ein` cuối câu → **Steigt schnell in den Bus ein!**"),
        ("Sie zeigen bitte Ihren Ausweis.", "Chuyển sang câu Imperativ ngôi `Sie`", "Zeigen Sie bitte Ihren Ausweis!", ["Zeigen Sie bitte Ihren Ausweis!"], "Ngài vui lòng xuất trình giấy tờ tùy thân!", "Đảo động từ nguyên mẫu lên trước `Sie` → **Zeigen Sie bitte Ihren Ausweis!**"),
        ("Sie nehmen die Tabletten nach dem Essen ein.", "Chuyển sang câu Imperativ ngôi `Sie`", "Nehmen Sie die Tabletten nach dem Essen ein!", ["Nehmen Sie die Tabletten nach dem Essen ein!"], "Ngài hãy uống thuốc viên sau bữa ăn!", "Đảo `Nehmen Sie` lên đầu, giữ `ein` cuối câu → **Nehmen Sie die Tabletten nach dem Essen ein!**"),
        ("Du fährst bitte langsam in der Stadt.", "Chuyển sang câu Imperativ ngôi `du`", "Fahr bitte langsam in der Stadt!", ["Fahr bitte langsam in der Stadt!"], "Làm ơn lái xe chậm trong thành phố nhé!", "Imperativ `du` của `fahren` bỏ Umlaut `ä` → **Fahr bitte langsam in der Stadt!**"),
    ]
    rng.shuffle(rw_pool)
    cnt = 0
    for src_s, instr_vi, ans_de, acc_list, vi, exp in rw_pool:
        if cnt >= 8:
            break
        if try_add("viet_lai_cau_modal_imperativ", f"{instr_vi}: „{src_s}“", None, ans_de, exp, {
            "translation": vi,
            "source_sentence": src_s,
            "instruction_vi": instr_vi,
            "audio_text": ans_de,
            "accepted_answers": acc_list,
        }):
            cnt += 1

    return out
