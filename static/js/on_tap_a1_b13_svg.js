/**
 * DeutschMeister - Module Sơ Đồ Trực Quan V1-V6, Chấm Câu & Bộ Sinh Đề Ngẫu Nhiên Bài 13 (A1)
 * Nội dung: "Ôn tập A1 (§2+3) — Mạo từ, Động từ sein, Quốc gia – Ngôn ngữ & Phương hướng"
 * Scope: CHỈ dành cho Bài 13 (lesson_id = 27). Không ảnh hưởng Bài 1-12 hay Bài 14.
 */
(function (global) {
    'use strict';

    // =========================================================================
    // DỮ LIỆU NGUỒN CHUẨN (SINGLE SOURCE OF TRUTH: PHỤ LỤC A1 - A6)
    // =========================================================================
    const A1_NOUN_POOL = [
        { noun: "Kuli", gender: "m", plural: "Kulis", vi: "bút bi", emoji: "🖊️", adj: "neu" },
        { noun: "Heft", gender: "n", plural: "Hefte", vi: "quyển vở", emoji: "📓", adj: "alt" },
        { noun: "Buch", gender: "n", plural: "Bücher", vi: "quyển sách", emoji: "📘", adj: "alt" },
        { noun: "Bleistift", gender: "m", plural: "Bleistifte", vi: "bút chì", emoji: "✏️", adj: "kurz" },
        { noun: "Füller", gender: "m", plural: "Füller", vi: "bút máy", emoji: "🖋️", adj: "neu" },
        { noun: "Brille", gender: "f", plural: "Brillen", vi: "kính đeo mắt", emoji: "👓", adj: "alt" },
        { noun: "Handy", gender: "n", plural: "Handys", vi: "điện thoại di động", emoji: "📱", adj: "neu" },
        { noun: "Computer", gender: "m", plural: "Computer", vi: "máy tính", emoji: "🖥️", adj: "neu" },
        { noun: "Laptop", gender: "m", plural: "Laptops", vi: "máy tính xách tay", emoji: "💻", adj: "neu" },
        { noun: "Tafel", gender: "f", plural: "Tafeln", vi: "bảng (lớp học)", emoji: "🟩", adj: "groß" },
        { noun: "Whiteboard", gender: "n", plural: "Whiteboards", vi: "bảng trắng", emoji: "⬜", adj: "neu" },
        { noun: "Stuhl", gender: "m", plural: "Stühle", vi: "cái ghế", emoji: "🪑", adj: "alt" },
        { noun: "Tisch", gender: "m", plural: "Tische", vi: "cái bàn", emoji: "🪵", adj: "groß" },
        { noun: "Radio", gender: "n", plural: "Radios", vi: "cái đài", emoji: "📻", adj: "alt" },
        { noun: "Bild", gender: "n", plural: "Bilder", vi: "bức tranh", emoji: "🖼️", adj: "schön" },
        { noun: "Fernseher", gender: "m", plural: "Fernseher", vi: "tivi", emoji: "📺", adj: "groß" },
        { noun: "Tasche", gender: "f", plural: "Taschen", vi: "cái túi", emoji: "👜", adj: "neu" },
        { noun: "Lampe", gender: "f", plural: "Lampen", vi: "cái đèn", emoji: "💡", adj: "neu" },
        { noun: "Uhr", gender: "f", plural: "Uhren", vi: "đồng hồ", emoji: "⌚", adj: "alt" },
        { noun: "Fenster", gender: "n", plural: "Fenster", vi: "cửa sổ", emoji: "🪟", adj: "groß" },
        { noun: "Tür", gender: "f", plural: "Türen", vi: "cửa ra vào", emoji: "🚪", adj: "alt" },
        { noun: "Schrank", gender: "m", plural: "Schränke", vi: "cái tủ", emoji: "🗄️", adj: "neu" },
        { noun: "Wörterbuch", gender: "n", plural: "Wörterbücher", vi: "từ điển", emoji: "📖", adj: "neu" },
        { noun: "Kalender", gender: "m", plural: "Kalender", vi: "quyển lịch", emoji: "📅", adj: "neu" },
        { noun: "Papier", gender: "n", plural: null, vi: "giấy", emoji: "📄", adj: "weiß" },
        { noun: "Rucksack", gender: "m", plural: "Rucksäcke", vi: "chiếc ba lô", emoji: "🎒", adj: "neu" },
        { noun: "Kinder", gender: "pl", plural: "Kinder", vi: "những đứa trẻ", emoji: "🧒", adj: "klein" },
        { noun: "Studenten", gender: "pl", plural: "Studenten", vi: "các sinh viên", emoji: "🎓", adj: "fleißig" }
    ];

    const DEF = { m: "der", f: "die", n: "das", pl: "die" };
    const INDEF = { m: "ein", f: "eine", n: "ein" };
    const NEG = { m: "kein", f: "keine", n: "kein", pl: "keine" };
    const ADJ_VI = {
        neu: "mới", alt: "cũ", groß: "to", klein: "nhỏ",
        schön: "đẹp", kurz: "ngắn", weiß: "trắng", fleißig: "chăm chỉ"
    };

    const A3_LAENDER = [
        { country: "Deutschland", article: null, language: "Deutsch", aus: "aus Deutschland", in: "in Deutschland", vi: "Đức", lang_vi: "tiếng Đức", note: "" },
        { country: "Österreich", article: null, language: "Deutsch", aus: "aus Österreich", in: "in Österreich", vi: "Áo", lang_vi: "tiếng Đức", note: "Áo cũng nói tiếng Đức." },
        { country: "die Schweiz", article: "die", language: "Deutsch, Französisch und Italienisch", aus: "aus der Schweiz", in: "in der Schweiz", vi: "Thụy Sĩ", lang_vi: "tiếng Đức, tiếng Pháp và tiếng Ý", note: "Có mạo từ die: aus der Schweiz / in der Schweiz." },
        { country: "Frankreich", article: null, language: "Französisch", aus: "aus Frankreich", in: "in Frankreich", vi: "Pháp", lang_vi: "tiếng Pháp", note: "Ngoại lệ: Französisch." },
        { country: "Spanien", article: null, language: "Spanisch", aus: "aus Spanien", in: "in Spanien", vi: "Tây Ban Nha", lang_vi: "tiếng Tây Ban Nha", note: "" },
        { country: "Italien", article: null, language: "Italienisch", aus: "aus Italien", in: "in Italien", vi: "Ý", lang_vi: "tiếng Ý", note: "" },
        { country: "Polen", article: null, language: "Polnisch", aus: "aus Polen", in: "in Polen", vi: "Ba Lan", lang_vi: "tiếng Ba Lan", note: "" },
        { country: "Russland", article: null, language: "Russisch", aus: "aus Russland", in: "in Russland", vi: "Nga", lang_vi: "tiếng Nga", note: "" },
        { country: "die Türkei", article: "die", language: "Türkisch", aus: "aus der Türkei", in: "in der Türkei", vi: "Thổ Nhĩ Kỳ", lang_vi: "tiếng Thổ Nhĩ Kỳ", note: "Có mạo từ die: aus der Türkei / in der Türkei." },
        { country: "Griechenland", article: null, language: "Griechisch", aus: "aus Griechenland", in: "in Griechenland", vi: "Hy Lạp", lang_vi: "tiếng Hy Lạp", note: "" },
        { country: "Dänemark", article: null, language: "Dänisch", aus: "aus Dänemark", in: "in Dänemark", vi: "Đan Mạch", lang_vi: "tiếng Đan Mạch", note: "" },
        { country: "Finnland", article: null, language: "Finnisch", aus: "aus Finnland", in: "in Finnland", vi: "Phần Lan", lang_vi: "tiếng Phần Lan", note: "" },
        { country: "die Niederlande", article: "die (Pl)", language: "Niederländisch", aus: "aus den Niederlanden", in: "in den Niederlanden", vi: "Hà Lan", lang_vi: "tiếng Hà Lan", note: "Luôn số nhiều: aus den Niederlanden / in den Niederlanden." },
        { country: "Ägypten", article: null, language: "Arabisch", aus: "aus Ägypten", in: "in Ägypten", vi: "Ai Cập", lang_vi: "tiếng Ả Rập", note: "⚠️ Bảng giảng ghi Ägyptisch; ngôn ngữ thông dụng hiện nay là Arabisch (Ägyptisch chỉ tiếng Ai Cập cổ / phương ngữ)." },
        { country: "Belgien", article: null, language: "Niederländisch, Französisch, Deutsch", aus: "aus Belgien", in: "in Belgien", vi: "Bỉ", lang_vi: "tiếng Hà Lan, tiếng Pháp, tiếng Đức", note: "⚠️ Bảng giảng ghi Belgisch; thực tế Belgisch là tính từ 'thuộc Bỉ', không phải tên ngôn ngữ." },
        { country: "Vietnam", article: null, language: "Vietnamesisch", aus: "aus Vietnam", in: "in Vietnam", vi: "Việt Nam", lang_vi: "tiếng Việt", note: "" },
        { country: "England", article: null, language: "Englisch", aus: "aus England", in: "in England", vi: "Anh", lang_vi: "tiếng Anh", note: "Ngoại lệ: Englisch. (England là một phần của Großbritannien)." },
        { country: "die USA", article: "die (Pl)", language: "Englisch", aus: "aus den USA", in: "in den USA", vi: "Hoa Kỳ", lang_vi: "tiếng Anh", note: "Luôn số nhiều: aus den USA / in den USA." },
        { country: "China", article: null, language: "Chinesisch", aus: "aus China", in: "in China", vi: "Trung Quốc", lang_vi: "tiếng Trung", note: "" },
        { country: "Japan", article: null, language: "Japanisch", aus: "aus Japan", in: "in Japan", vi: "Nhật Bản", lang_vi: "tiếng Nhật", note: "" },
        { country: "Korea", article: null, language: "Koreanisch", aus: "aus Korea", in: "in Korea", vi: "Hàn Quốc", lang_vi: "tiếng Hàn", note: "" },
        { country: "Portugal", article: null, language: "Portugiesisch", aus: "aus Portugal", in: "in Portugal", vi: "Bồ Đào Nha", lang_vi: "tiếng Bồ Đào Nha", note: "" },
        { country: "Schweden", article: null, language: "Schwedisch", aus: "aus Schweden", in: "in Schweden", vi: "Thụy Điển", lang_vi: "tiếng Thụy Điển", note: "" },
        { country: "Ungarn", article: null, language: "Ungarisch", aus: "aus Ungarn", in: "in Ungarn", vi: "Hungary", lang_vi: "tiếng Hungary", note: "" },
        { country: "Tschechien", article: null, language: "Tschechisch", aus: "aus Tschechien", in: "in Tschechien", vi: "Séc", lang_vi: "tiếng Séc", note: "" },
        { country: "Thailand", article: null, language: "Thailändisch", aus: "aus Thailand", in: "in Thailand", vi: "Thái Lan", lang_vi: "tiếng Thái", note: "" }
    ];

    const A4_SEIN_ROWS = [
        { key: "ich", label: "ich", rowKey: "ich", praes: "bin", praet: "war", exPraes: "Ich bin in der Oper.", viPraes: "Tôi đang ở nhà hát opera.", exPraet: "Ich war im Stadttheater.", viPraet: "Tôi đã ở nhà hát thành phố." },
        { key: "du", label: "du", rowKey: "du", praes: "bist", praet: "warst", exPraes: "Wo bist du jetzt?", viPraes: "Bây giờ bạn ở đâu?", exPraet: "Warst du schon mal im Theater?", viPraet: "Bạn đã từng đến nhà hát chưa?" },
        { key: "er", label: "er", rowKey: "er_sie_es", praes: "ist", praet: "war", exPraes: "Er ist hier im Kurs.", viPraes: "Anh ấy ở đây trong lớp.", exPraet: "Er war gestern krank.", viPraet: "Hôm qua anh ấy bị ốm." },
        { key: "sie_sg", label: "sie (cô ấy)", rowKey: "er_sie_es", praes: "ist", praet: "war", exPraes: "Sie ist zu Hause.", viPraes: "Cô ấy ở nhà.", exPraet: "Sie war in Madrid.", viPraet: "Cô ấy đã ở Madrid." },
        { key: "es", label: "es", rowKey: "er_sie_es", praes: "ist", praet: "war", exPraes: "Es ist fantastisch!", viPraes: "Thật tuyệt vời!", exPraet: "Es war sehr schön.", viPraet: "Nó (đã) rất đẹp." },
        { key: "wir", label: "wir", rowKey: "wir", praes: "sind", praet: "waren", exPraes: "Wir sind in der Bar.", viPraes: "Chúng tôi đang ở quán bar.", exPraet: "Wir waren in Hai Phong.", viPraet: "Chúng tôi đã ở Hải Phòng." },
        { key: "ihr", label: "ihr", rowKey: "ihr", praes: "seid", praet: "wart", exPraes: "Seid ihr auch im Deutschkurs?", viPraes: "Các bạn cũng học lớp tiếng Đức à?", exPraet: "Wo wart ihr gestern?", viPraet: "Hôm qua các bạn ở đâu?" },
        { key: "sie_pl", label: "sie (họ)", rowKey: "sie_Sie", praes: "sind", praet: "waren", exPraes: "Sie sind aus Polen.", viPraes: "Họ đến từ Ba Lan.", exPraet: "Sie waren im Park.", viPraet: "Họ đã ở công viên." },
        { key: "Sie", label: "Sie (ngài)", rowKey: "sie_Sie", praes: "sind", praet: "waren", exPraes: "Sind Sie aus der Türkei?", viPraes: "Ngài đến từ Thổ Nhĩ Kỳ phải không?", exPraet: "Waren Sie schon mal in Berlin?", viPraet: "Ngài đã từng ở Berlin chưa?" }
    ];

    const A5_DIRS = [
        { code: "N", vnAbbr: "B", vi: "Bắc", noun: "Norden", artNoun: "der Norden", adj: "nördlich", im: "im Norden", opp: "S", x: 160, y: 34 },
        { code: "NO", vnAbbr: "ĐB", vi: "Đông Bắc", noun: "Nordosten", artNoun: "der Nordosten", adj: "nordöstlich", im: "im Nordosten", opp: "SW", x: 249, y: 71 },
        { code: "O", vnAbbr: "Đ", vi: "Đông", noun: "Osten", artNoun: "der Osten", adj: "östlich", im: "im Osten", opp: "W", x: 286, y: 160 },
        { code: "SO", vnAbbr: "ĐN", vi: "Đông Nam", noun: "Südosten", artNoun: "der Südosten", adj: "südöstlich", im: "im Südosten", opp: "NW", x: 249, y: 249 },
        { code: "S", vnAbbr: "N", vi: "Nam", noun: "Süden", artNoun: "der Süden", adj: "südlich", im: "im Süden", opp: "N", x: 160, y: 286 },
        { code: "SW", vnAbbr: "TN", vi: "Tây Nam", noun: "Südwesten", artNoun: "der Südwesten", adj: "südwestlich", im: "im Südwesten", opp: "NO", x: 71, y: 249 },
        { code: "W", vnAbbr: "T", vi: "Tây", noun: "Westen", artNoun: "der Westen", adj: "westlich", im: "im Westen", opp: "O", x: 34, y: 160 },
        { code: "NW", vnAbbr: "TB", vi: "Tây Bắc", noun: "Nordwesten", artNoun: "der Nordwesten", adj: "nordwestlich", im: "im Nordwesten", opp: "SO", x: 71, y: 71 }
    ];

    const A6_GEO_FACTS = [
        { id: "F01", type: "INSIDE", A: "Hanoi", A_vi: "Hà Nội", dir: "Norden", dirCode: "N", B: "Vietnam", B_vi: "Việt Nam", sentence: "Hanoi liegt im Norden von Vietnam.", vi: "Hà Nội nằm ở miền bắc Việt Nam." },
        { id: "F02", type: "INSIDE", A: "Saigon", A_vi: "Sài Gòn", dir: "Süden", dirCode: "S", B: "Vietnam", B_vi: "Việt Nam", sentence: "Saigon liegt im Süden von Vietnam.", vi: "Sài Gòn nằm ở miền nam Việt Nam." },
        { id: "F03", type: "INSIDE", A: "Da Nang", A_vi: "Đà Nẵng", dir: "Mitte", dirCode: "C", B: "Vietnam", B_vi: "Việt Nam", sentence: "Da Nang liegt in der Mitte von Vietnam.", vi: "Đà Nẵng nằm ở miền trung Việt Nam." },
        { id: "F04", type: "INSIDE", A: "Haiphong", A_vi: "Hải Phòng", dir: "Nordosten", dirCode: "NO", B: "Vietnam", B_vi: "Việt Nam", sentence: "Haiphong liegt im Nordosten von Vietnam.", vi: "Hải Phòng nằm ở phía đông bắc Việt Nam." },
        { id: "F05", type: "INSIDE", A: "München", A_vi: "München", dir: "Süden", dirCode: "S", B: "Deutschland", B_vi: "nước Đức", sentence: "München liegt im Süden von Deutschland.", vi: "München nằm ở miền nam nước Đức." },
        { id: "F06", type: "INSIDE", A: "Köln", A_vi: "Köln", dir: "Westen", dirCode: "W", B: "Deutschland", B_vi: "nước Đức", sentence: "Köln liegt im Westen von Deutschland.", vi: "Köln nằm ở miền tây nước Đức." },
        { id: "F07", type: "INSIDE", A: "Dresden", A_vi: "Dresden", dir: "Osten", dirCode: "O", B: "Deutschland", B_vi: "nước Đức", sentence: "Dresden liegt im Osten von Deutschland.", vi: "Dresden nằm ở miền đông nước Đức." },
        { id: "F08", type: "INSIDE", A: "Berlin", A_vi: "Berlin", dir: "Nordosten", dirCode: "NO", B: "Deutschland", B_vi: "nước Đức", sentence: "Berlin liegt im Nordosten von Deutschland.", vi: "Berlin nằm ở miền đông bắc nước Đức." },
        { id: "F09", type: "INSIDE", A: "Bremen", A_vi: "Bremen", dir: "Nordwesten", dirCode: "NW", B: "Deutschland", B_vi: "nước Đức", sentence: "Bremen liegt im Nordwesten von Deutschland.", vi: "Bremen nằm ở miền tây bắc nước Đức." },
        { id: "F10", type: "INSIDE", A: "Hamburg", A_vi: "Hamburg", dir: "Norden", dirCode: "N", B: "Deutschland", B_vi: "nước Đức", sentence: "Hamburg liegt im Norden von Deutschland.", vi: "Hamburg nằm ở miền bắc nước Đức." },
        { id: "F11", type: "INSIDE", A: "Bonn", A_vi: "Bonn", dir: "Westen", dirCode: "W", B: "Deutschland", B_vi: "nước Đức", sentence: "Bonn liegt im Westen von Deutschland.", vi: "Bonn nằm ở miền tây nước Đức." },
        { id: "F12", type: "INSIDE", A: "Spanien", A_vi: "Tây Ban Nha", dir: "Südwesten", dirCode: "SW", B: "Europa", B_vi: "châu Âu", sentence: "Spanien liegt im Südwesten von Europa.", vi: "Tây Ban Nha nằm ở phía tây nam châu Âu." },
        { id: "F13", type: "INSIDE", A: "Griechenland", A_vi: "Hy Lạp", dir: "Südosten", dirCode: "SO", B: "Europa", B_vi: "châu Âu", sentence: "Griechenland liegt im Südosten von Europa.", vi: "Hy Lạp nằm ở phía đông nam châu Âu." },
        { id: "F14", type: "INSIDE", A: "Finnland", A_vi: "Phần Lan", dir: "Norden", dirCode: "N", B: "Europa", B_vi: "châu Âu", sentence: "Finnland liegt im Norden von Europa.", vi: "Phần Lan nằm ở phía bắc châu Âu." },
        { id: "F15", type: "INSIDE", A: "Portugal", A_vi: "Bồ Đào Nha", dir: "Südwesten", dirCode: "SW", B: "Europa", B_vi: "châu Âu", sentence: "Portugal liegt im Südwesten von Europa.", vi: "Bồ Đào Nha nằm ở phía tây nam châu Âu." },
        { id: "F16", type: "INSIDE", A: "Ägypten", A_vi: "Ai Cập", dir: "Nordosten", dirCode: "NO", B: "Afrika", B_vi: "châu Phi", sentence: "Ägypten liegt im Nordosten von Afrika.", vi: "Ai Cập nằm ở phía đông bắc châu Phi." },
        { id: "F20", type: "OUTSIDE", A: "Hamburg", A_vi: "Hamburg", dir: "nördlich", dirCode: "N", B: "Hannover", B_vi: "Hannover", sentence: "Hamburg liegt nördlich von Hannover.", vi: "Hamburg nằm ở phía bắc của Hannover." },
        { id: "F21", type: "OUTSIDE", A: "Hannover", A_vi: "Hannover", dir: "südlich", dirCode: "S", B: "Hamburg", B_vi: "Hamburg", sentence: "Hannover liegt südlich von Hamburg.", vi: "Hannover nằm ở phía nam của Hamburg." },
        { id: "F22", type: "OUTSIDE", A: "München", A_vi: "München", dir: "südlich", dirCode: "S", B: "Berlin", B_vi: "Berlin", sentence: "München liegt südlich von Berlin.", vi: "München nằm ở phía nam của Berlin." },
        { id: "F23", type: "OUTSIDE", A: "Köln", A_vi: "Köln", dir: "westlich", dirCode: "W", B: "Dresden", B_vi: "Dresden", sentence: "Köln liegt westlich von Dresden.", vi: "Köln nằm ở phía tây của Dresden." },
        { id: "F24", type: "OUTSIDE", A: "Dresden", A_vi: "Dresden", dir: "östlich", dirCode: "O", B: "Köln", B_vi: "Köln", sentence: "Dresden liegt östlich von Köln.", vi: "Dresden nằm ở phía đông của Köln." },
        { id: "F25", type: "OUTSIDE", A: "Rostock", A_vi: "Rostock", dir: "nordöstlich", dirCode: "NO", B: "Köln", B_vi: "Köln", sentence: "Rostock liegt nordöstlich von Köln.", vi: "Rostock nằm ở phía đông bắc của Köln." },
        { id: "F26", type: "OUTSIDE", A: "Bonn", A_vi: "Bonn", dir: "südwestlich", dirCode: "SW", B: "Rostock", B_vi: "Rostock", sentence: "Bonn liegt südwestlich von Rostock.", vi: "Bonn nằm ở phía tây nam của Rostock." },
        { id: "F27", type: "OUTSIDE", A: "Polen", A_vi: "Ba Lan", dir: "östlich", dirCode: "O", B: "Deutschland", B_vi: "nước Đức", sentence: "Polen liegt östlich von Deutschland.", vi: "Ba Lan nằm ở phía đông của nước Đức." },
        { id: "F28", type: "OUTSIDE", A: "Frankreich", A_vi: "Pháp", dir: "westlich", dirCode: "W", B: "Deutschland", B_vi: "nước Đức", sentence: "Frankreich liegt westlich von Deutschland.", vi: "Pháp nằm ở phía tây của nước Đức." },
        { id: "F29", type: "OUTSIDE", A: "Dänemark", A_vi: "Đan Mạch", dir: "nördlich", dirCode: "N", B: "Deutschland", B_vi: "nước Đức", sentence: "Dänemark liegt nördlich von Deutschland.", vi: "Đan Mạch nằm ở phía bắc của nước Đức." },
        { id: "F31", type: "OUTSIDE", A: "Wien", A_vi: "Viên", dir: "östlich", dirCode: "O", B: "Salzburg", B_vi: "Salzburg", sentence: "Wien liegt östlich von Salzburg.", vi: "Viên nằm ở phía đông của Salzburg." },
        { id: "F32", type: "OUTSIDE", A: "Hanoi", A_vi: "Hà Nội", dir: "nördlich", dirCode: "N", B: "Hue", B_vi: "Huế", sentence: "Hanoi liegt nördlich von Hue.", vi: "Hà Nội nằm ở phía bắc của Huế." },
        { id: "F33", type: "OUTSIDE", A: "Saigon", A_vi: "Sài Gòn", dir: "südlich", dirCode: "S", B: "Da Nang", B_vi: "Đà Nẵng", sentence: "Saigon liegt südlich von Da Nang.", vi: "Sài Gòn nằm ở phía nam của Đà Nẵng." },
        { id: "F34", type: "OUTSIDE", A: "Leipzig", A_vi: "Leipzig", dir: "nördlich", dirCode: "N", B: "München", B_vi: "München", sentence: "Leipzig liegt nördlich von München.", vi: "Leipzig nằm ở phía bắc của München." },
        { id: "F35", type: "OUTSIDE", A: "Kiel", A_vi: "Kiel", dir: "nördlich", dirCode: "N", B: "Hamburg", B_vi: "Hamburg", sentence: "Kiel liegt nördlich von Hamburg.", vi: "Kiel nằm ở phía bắc của Hamburg." },
        { id: "F36", type: "OUTSIDE", A: "Haiphong", A_vi: "Hải Phòng", dir: "östlich", dirCode: "O", B: "Hanoi", B_vi: "Hà Nội", sentence: "Haiphong liegt östlich von Hanoi.", vi: "Hải Phòng nằm ở phía đông của Hà Nội." },
        { id: "F37", type: "OUTSIDE", A: "Hue", A_vi: "Huế", dir: "nördlich", dirCode: "N", B: "Da Nang", B_vi: "Đà Nẵng", sentence: "Hue liegt nördlich von Da Nang.", vi: "Huế nằm ở phía bắc của Đà Nẵng." },
        { id: "F38", type: "OUTSIDE", A: "Frankfurt", A_vi: "Frankfurt", dir: "südlich", dirCode: "S", B: "Hannover", B_vi: "Hannover", sentence: "Frankfurt liegt südlich von Hannover.", vi: "Frankfurt nằm ở phía nam của Hannover." }
    ];

    const V6_TURNS = [
        { speaker: "A", de: "Entschuldigung, ist hier frei?", vi: "Xin lỗi, ở đây còn trống không ạ?" },
        { speaker: "B", de: "Ja, bitte. Sind Sie auch im Deutschkurs?", vi: "Vâng, mời bạn. Bạn cũng học lớp tiếng Đức à?" },
        { speaker: "A", de: "Ja. Sagen wir „du“?", vi: "Vâng. Chúng ta xưng „du“ nhé?" },
        { speaker: "B", de: "Okay. Woher kommst du?", vi: "Được. Bạn đến từ đâu?" },
        { speaker: "A", de: "Ich komme aus Espana.", vi: "Mình đến từ Espana (lỗi chính tả cố ý từ tiếng Tây Ban Nha España).", note: "⚠️ Lỗi chính tả cố ý trong hội thoại: 'Espana' là tiếng Tây Ban Nha; tiếng Đức chuẩn phải viết là 'Spanien' (được B sửa ngay ở lượt sau)." },
        { speaker: "B", de: "Ach, aus Spanien.", vi: "À, từ Tây Ban Nha." },
        { speaker: "A", de: "Ja, aus Spanien. Warst du schon mal in Spanien?", vi: "Vâng, từ Tây Ban Nha. Bạn đã từng ở Tây Ban Nha chưa?" },
        { speaker: "B", de: "Ja, ich war in Madrid.", vi: "Rồi, mình đã ở Madrid." }
    ];

    const TYPE_COUNTS = [
        ["trac_nghiem", 16],
        ["dien_khuyet", 16],
        ["dich_nghia_vd", 6],
        ["dich_nghia_dv", 6],
        ["noi_o", 12],
        ["dien_tao_cau", 12],
        ["nghe_dien", 8],
        ["dich_cau_vd", 8],
        ["dich_cau_dv", 8],
        ["sap_xep_cau", 10],
        ["phan_loai_giong", 4],
        ["tim_loi_sai", 10],
        ["dung_sai", 6],
        ["hoi_thoai_sap_xep", 4],
        ["chia_sein_bang", 4],
        ["viet_lai_cau_kein", 6],
        ["chon_huong_la_ban", 6],
        ["chon_cau_dia_ly", 8]
    ];

    // =========================================================================
    // TRẠNG THÁI & PHÁT ÂM SẠCH de-DE
    // =========================================================================
    let v1Idx = 0;
    let v2AskIdx = 1; // Heft
    let v2RealIdx = 2; // Buch
    let v3Tense = "praes";
    let v3PronIdx = 0;
    let v4CountryIdx = 0;
    let v5DirCode = "N";
    let v5Tab = "INSIDE";
    let v5CheckFeedback = "";
    let v6TurnIdx = 0;
    let v6ShowVi = true;
    let v6SeqToken = 0;
    let b13DarkTheme = false;

    function b13_speakGerman(text) {
        v6SeqToken++;
        const clean = String(text || "")
            .replace(/[„“"«»_→↔\[\]\/]/g, " ")
            .replace(/\s+/g, " ")
            .trim();
        if (!clean) return;
        if (typeof global.speakGerman === "function") {
            global.speakGerman(clean);
        } else if (typeof window !== "undefined" && "speechSynthesis" in window) {
            window.speechSynthesis.cancel();
            const u = new SpeechSynthesisUtterance(clean);
            u.lang = "de-DE";
            u.rate = 0.92;
            window.speechSynthesis.speak(u);
        }
    }

    function escAttr(s) {
        return String(s || "").replace(/'/g, "\\'").replace(/"/g, "&quot;");
    }

    function getThemePalette() {
        const isDark = b13DarkTheme || (typeof document !== "undefined" && document.documentElement.classList.contains("dark"));
        return isDark ? {
            isDark: true,
            cardBg: "bg-slate-900 border-slate-700 text-slate-100",
            subBg: "bg-slate-800/90 border-slate-700 text-slate-100",
            muted: "text-slate-300",
            svgBg: "#0f172a",
            svgStroke: "#334155",
            svgText: "#f8fafc",
            svgSubText: "#cbd5e1",
            nodeBg: "#1e293b",
            btnIdle: "bg-slate-800 hover:bg-slate-700 text-slate-200 border-slate-600"
        } : {
            isDark: false,
            cardBg: "bg-white border-slate-200 text-slate-900",
            subBg: "bg-slate-50 border-slate-200 text-slate-800",
            muted: "text-slate-600",
            svgBg: "#ffffff",
            svgStroke: "#cbd5e1",
            svgText: "#0f172a",
            svgSubText: "#475569",
            nodeBg: "#f8fafc",
            btnIdle: "bg-white hover:bg-slate-100 text-slate-700 border-slate-200"
        };
    }

    function b13_toggleDiagramTheme() {
        b13DarkTheme = !b13DarkTheme;
        b13_initReviewSvgDiagrams();
    }

    // =========================================================================
    // SƠ ĐỒ V1: BẢNG MẠO TỪ TƯƠNG TÁC
    // =========================================================================
    const V1_NOUNS = A1_NOUN_POOL.slice(0, 27); // 25 Topic A + Rucksack + Kinder

    function b13_selectV1Noun(idx) {
        v1Idx = (idx + V1_NOUNS.length) % V1_NOUNS.length;
        b13_renderV1();
    }

    function b13_renderV1(containerId) {
        const el = document.getElementById(containerId || "b13-svg-v1-container");
        if (!el) return;
        const p = getThemePalette();
        const item = V1_NOUNS[v1Idx] || V1_NOUNS[0];
        const g = item.gender;

        let sentDe = "";
        let sentVi = "";
        if (g === "pl") {
            sentDe = `Das sind ${item.plural}. Die ${item.plural} sind ${item.adj}.`;
            sentVi = `Đây là ${item.vi}. ${item.vi.charAt(0).toUpperCase() + item.vi.slice(1)} (đó) thì ${ADJ_VI[item.adj] || item.adj}.`;
        } else {
            const defArt = DEF[g].charAt(0).toUpperCase() + DEF[g].slice(1);
            sentDe = `Das ist ${INDEF[g]} ${item.noun}. ${defArt} ${item.noun} ist ${item.adj}.`;
            sentVi = `Đây là một ${item.vi}. ${item.vi.charAt(0).toUpperCase() + item.vi.slice(1)} (đó) thì ${ADJ_VI[item.adj] || item.adj}.`;
        }

        const cols = [
            { key: "m", title: "Maskulinum (đực)" },
            { key: "f", title: "Femininum (cái)" },
            { key: "n", title: "Neutrum (trung)" },
            { key: "pl", title: "Plural (số nhiều)" }
        ];
        const rows = [
            { label: "Xác định (bestimmt)", map: { m: "der", f: "die", n: "das", pl: "die" } },
            { label: "Không xác định (unbestimmt)", map: { m: "ein", f: "eine", n: "ein", pl: "✗ (không có)" } },
            { label: "Phủ định (kein)", map: { m: "kein", f: "keine", n: "kein", pl: "keine" } }
        ];

        const cellWord = (colKey, val) => {
            if (val.startsWith("✗")) return val;
            if (colKey === g) {
                return `${val} ${g === "pl" ? item.plural : item.noun}`;
            }
            const sample = { m: "Tisch", f: "Tafel", n: "Heft", pl: "Tische" }[colKey];
            return `${val} ${sample}`;
        };

        el.innerHTML = `
            <div class="p-4 sm:p-5 rounded-3xl border shadow-sm space-y-4 ${p.cardBg}">
                <div class="flex flex-wrap items-center justify-between gap-2 border-b pb-3 ${p.isDark ? 'border-slate-700' : 'border-slate-200'}">
                    <div>
                        <span class="px-2.5 py-0.5 rounded-full text-[11px] font-black bg-indigo-600 text-white">Sơ đồ V1: Bảng mạo từ tương tác</span>
                        <h4 class="font-black text-base mt-1">Artikel im Nominativ — Mạo từ Cách 1</h4>
                    </div>
                    <div class="flex items-center gap-1.5">
                        <button type="button" onclick="b13_selectV1Noun(${v1Idx - 1})" class="px-2.5 py-1 rounded-lg border text-xs font-bold cursor-pointer ${p.btnIdle}">◀</button>
                        <span class="text-xs font-bold px-2">${v1Idx + 1} / ${V1_NOUNS.length}</span>
                        <button type="button" onclick="b13_selectV1Noun(${v1Idx + 1})" class="px-2.5 py-1 rounded-lg border text-xs font-bold cursor-pointer ${p.btnIdle}">▶</button>
                        <button type="button" onclick="b13_toggleDiagramTheme()" class="ml-1 px-2.5 py-1 rounded-lg border text-xs font-bold cursor-pointer ${p.btnIdle}" title="Đổi giao diện Sáng / Tối">${p.isDark ? '☀️ Light' : '🌙 Dark'}</button>
                    </div>
                </div>

                <div class="flex flex-wrap gap-1.5">
                    ${V1_NOUNS.slice(0, 14).concat([V1_NOUNS[26]]).map((nObj) => {
                        const realIdx = V1_NOUNS.indexOf(nObj);
                        const active = realIdx === v1Idx;
                        const label = nObj.gender === "pl" ? `die ${nObj.plural} (PL)` : `${DEF[nObj.gender]} ${nObj.noun}`;
                        return `<button type="button" onclick="b13_selectV1Noun(${realIdx})" class="px-2.5 py-1 rounded-xl border text-xs font-bold cursor-pointer transition ${active ? 'bg-indigo-600 text-white border-indigo-600 shadow-xs' : p.btnIdle}">${nObj.emoji} ${label}</button>`;
                    }).join("")}
                </div>

                <div class="overflow-x-auto rounded-2xl border ${p.isDark ? 'border-slate-700' : 'border-slate-200'}">
                    <table class="w-full text-left border-collapse text-xs sm:text-sm min-w-[520px]">
                        <thead>
                            <tr class="${p.isDark ? 'bg-slate-800 text-slate-200' : 'bg-slate-100 text-slate-900'}">
                                <th class="px-3 py-2.5 font-extrabold">Loại mạo từ</th>
                                ${cols.map(c => `<th class="px-3 py-2.5 font-extrabold ${c.key === g ? 'bg-indigo-600 text-white' : ''}">${c.title}</th>`).join("")}
                            </tr>
                        </thead>
                        <tbody class="divide-y ${p.isDark ? 'divide-slate-700' : 'divide-slate-200'}">
                            ${rows.map(r => `
                                <tr>
                                    <td class="px-3 py-2.5 font-bold">${r.label}</td>
                                    ${cols.map(c => {
                                        const isHi = c.key === g;
                                        const val = cellWord(c.key, r.map[c.key]);
                                        return `<td class="px-3 py-2.5 font-bold ${isHi ? (p.isDark ? 'bg-indigo-900/50 text-amber-300' : 'bg-indigo-50 text-indigo-900') : ''}">${val}</td>`;
                                    }).join("")}
                                </tr>
                            `).join("")}
                        </tbody>
                    </table>
                </div>

                <div class="p-3.5 rounded-2xl border flex items-center justify-between gap-3 ${p.subBg}">
                    <div class="space-y-0.5">
                        <div class="text-sm font-extrabold">${item.emoji} „${sentDe}“</div>
                        <div class="text-xs ${p.muted}">${sentVi}</div>
                    </div>
                    <button type="button" onclick="b13_speakGerman('${escAttr(sentDe)}')" class="px-3 py-1.5 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-bold shrink-0 cursor-pointer">🔊 Nghe</button>
                </div>
            </div>
        `;
    }

    // =========================================================================
    // SƠ ĐỒ V2: CỖ MÁY HỎI – ĐÁP „Ist das ein …?“
    // =========================================================================
    const V2_PAIRS = [
        [1, 2],   // Heft -> Buch
        [12, 3],  // Tisch -> Bleistift
        [5, 6],   // Brille -> Handy
        [7, 8],   // Computer -> Laptop
        [9, 10],  // Tafel -> Whiteboard
        [4, 3],   // Füller -> Bleistift
        [13, 14], // Radio -> Bild
        [15, 6],  // Fernseher -> Handy
        [11, 12], // Stuhl -> Tisch
        [26, 27]  // Kinder -> Studenten (Plural!)
    ];
    let v2PairIdx = 0;

    function b13_setV2Pair(pairIdx) {
        v2PairIdx = (pairIdx + V2_PAIRS.length) % V2_PAIRS.length;
        v2AskIdx = V2_PAIRS[v2PairIdx][0];
        v2RealIdx = V2_PAIRS[v2PairIdx][1];
        b13_renderV2();
    }

    function b13_setV2Ask(idx) {
        v2AskIdx = Number(idx);
        if (v2AskIdx === v2RealIdx) {
            v2RealIdx = (v2AskIdx + 1) % A1_NOUN_POOL.length;
        }
        b13_renderV2();
    }

    function b13_setV2Real(idx) {
        v2RealIdx = Number(idx);
        if (v2RealIdx === v2AskIdx) {
            v2AskIdx = (v2RealIdx + 1) % A1_NOUN_POOL.length;
        }
        b13_renderV2();
    }

    function b13_renderV2(containerId) {
        const el = document.getElementById(containerId || "b13-svg-v2-container");
        if (!el) return;
        const p = getThemePalette();
        const askObj = A1_NOUN_POOL[v2AskIdx] || A1_NOUN_POOL[1];
        let realObj = A1_NOUN_POOL[v2RealIdx] || A1_NOUN_POOL[2];
        if (askObj.noun === realObj.noun) {
            realObj = A1_NOUN_POOL[(v2AskIdx + 1) % A1_NOUN_POOL.length];
        }

        let qDe = "";
        let aDe = "";
        let qVi = "";
        let aVi = "";
        if (askObj.gender === "pl") {
            const realPl = realObj.plural || realObj.noun;
            qDe = `Sind das ${askObj.plural}?`;
            aDe = `Nein, das sind keine ${askObj.plural}. Das sind ${realPl}.`;
            qVi = `Đây có phải ${askObj.vi} không?`;
            aVi = `Không, đây không phải ${askObj.vi}. Đây là ${realObj.vi}.`;
        } else {
            qDe = `Ist das ${INDEF[askObj.gender]} ${askObj.noun}?`;
            const realPhrase = realObj.gender === "pl" ? realObj.plural : `${INDEF[realObj.gender]} ${realObj.noun}`;
            const realVerb = realObj.gender === "pl" ? "sind" : "ist";
            aDe = `Nein, das ist ${NEG[askObj.gender]} ${askObj.noun}. Das ${realVerb} ${realPhrase}.`;
            qVi = `Đây có phải một ${askObj.vi} không?`;
            aVi = `Không, đây không phải ${askObj.vi}. Đây là ${realObj.gender === "pl" ? "" : "một "}${realObj.vi}.`;
        }
        const fullDe = `${qDe} ${aDe}`;
        const selectable = A1_NOUN_POOL.filter(x => x.plural !== null);

        el.innerHTML = `
            <div class="p-4 sm:p-5 rounded-3xl border shadow-sm space-y-4 ${p.cardBg}">
                <div class="flex flex-wrap items-center justify-between gap-2 border-b pb-3 ${p.isDark ? 'border-slate-700' : 'border-slate-200'}">
                    <div>
                        <span class="px-2.5 py-0.5 rounded-full text-[11px] font-black bg-emerald-600 text-white">Sơ đồ V2: Cỗ máy hỏi – đáp „Ist das ein …?“</span>
                        <h4 class="font-black text-base mt-1">Frage &amp; Verneinung mit „kein“ (Nominativ)</h4>
                    </div>
                    <div class="flex items-center gap-1.5">
                        <button type="button" onclick="b13_setV2Pair(${v2PairIdx - 1})" class="px-2.5 py-1 rounded-lg border text-xs font-bold cursor-pointer ${p.btnIdle}">◀</button>
                        <span class="text-xs font-bold px-2">${v2PairIdx + 1} / ${V2_PAIRS.length}</span>
                        <button type="button" onclick="b13_setV2Pair(${v2PairIdx + 1})" class="px-2.5 py-1 rounded-lg border text-xs font-bold cursor-pointer ${p.btnIdle}">▶</button>
                    </div>
                </div>

                <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 text-xs">
                    <div class="p-3 rounded-2xl border space-y-1.5 ${p.subBg}">
                        <label class="font-extrabold block">1. Vật được hỏi (Frage):</label>
                        <select onchange="b13_setV2Ask(this.value)" class="w-full px-3 py-2 rounded-xl border font-bold text-slate-900 bg-white">
                            ${selectable.map(nObj => {
                                const idx = A1_NOUN_POOL.indexOf(nObj);
                                const lbl = nObj.gender === "pl" ? `die ${nObj.plural} (PL - ${nObj.vi})` : `${DEF[nObj.gender]} ${nObj.noun} (${nObj.vi})`;
                                return `<option value="${idx}" ${idx === v2AskIdx ? "selected" : ""}>${nObj.emoji} ${lbl}</option>`;
                            }).join("")}
                        </select>
                    </div>
                    <div class="p-3 rounded-2xl border space-y-1.5 ${p.subBg}">
                        <label class="font-extrabold block">2. Vật thật (Wirklichkeit):</label>
                        <select onchange="b13_setV2Real(this.value)" class="w-full px-3 py-2 rounded-xl border font-bold text-slate-900 bg-white">
                            ${selectable.map(nObj => {
                                const idx = A1_NOUN_POOL.indexOf(nObj);
                                if (idx === v2AskIdx) return "";
                                const lbl = nObj.gender === "pl" ? `die ${nObj.plural} (PL - ${nObj.vi})` : `${DEF[nObj.gender]} ${nObj.noun} (${nObj.vi})`;
                                return `<option value="${idx}" ${idx === v2RealIdx ? "selected" : ""}>${nObj.emoji} ${lbl}</option>`;
                            }).join("")}
                        </select>
                    </div>
                </div>

                <svg viewBox="0 0 640 120" class="w-full rounded-2xl border ${p.isDark ? 'border-slate-700' : 'border-slate-200'}" style="background:${p.svgBg}">
                    <rect x="14" y="16" width="184" height="88" rx="14" fill="${p.nodeBg}" stroke="#6366f1" stroke-width="2" />
                    <text x="106" y="42" text-anchor="middle" fill="#6366f1" font-size="11" font-weight="800">CÂU HỎI (FRAGE)</text>
                    <text x="106" y="68" text-anchor="middle" fill="${p.svgText}" font-size="15" font-weight="800">${askObj.emoji} ${askObj.noun}</text>
                    <text x="106" y="90" text-anchor="middle" fill="${p.svgSubText}" font-size="11" font-weight="700">${askObj.gender === 'pl' ? 'Plural → keine' : DEF[askObj.gender] + ' → ' + INDEF[askObj.gender] + ' / ' + NEG[askObj.gender]}</text>

                    <path d="M 206 60 L 252 60" stroke="#ef4444" stroke-width="3" marker-end="url(#b13v2arrow)" />
                    <rect x="260" y="16" width="130" height="88" rx="14" fill="${p.isDark ? '#450a0a' : '#fef2f2'}" stroke="#ef4444" stroke-width="2" />
                    <text x="325" y="46" text-anchor="middle" fill="#ef4444" font-size="11" font-weight="900">PHỦ ĐỊNH</text>
                    <text x="325" y="72" text-anchor="middle" fill="${p.svgText}" font-size="14" font-weight="900">Nein, ${NEG[askObj.gender]}</text>
                    <text x="325" y="90" text-anchor="middle" fill="${p.svgSubText}" font-size="11" font-weight="700">${askObj.gender === 'pl' ? askObj.plural : askObj.noun}</text>

                    <path d="M 398 60 L 434 60" stroke="#10b981" stroke-width="3" />
                    <rect x="442" y="16" width="184" height="88" rx="14" fill="${p.isDark ? '#064e3b' : '#ecfdf5'}" stroke="#10b981" stroke-width="2" />
                    <text x="534" y="42" text-anchor="middle" fill="#10b981" font-size="11" font-weight="900">VẬT THẬT</text>
                    <text x="534" y="68" text-anchor="middle" fill="${p.svgText}" font-size="15" font-weight="800">${realObj.emoji} ${realObj.noun}</text>
                    <text x="534" y="90" text-anchor="middle" fill="${p.svgSubText}" font-size="11" font-weight="700">${realObj.gender === 'pl' ? 'Số nhiều: không dùng ein' : DEF[realObj.gender] + ' → ' + INDEF[realObj.gender]}</text>
                    <defs>
                        <marker id="b13v2arrow" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
                            <path d="M0,0 L0,6 L6,3 z" fill="#ef4444" />
                        </marker>
                    </defs>
                </svg>

                <div class="p-3.5 rounded-2xl border flex flex-col sm:flex-row sm:items-center justify-between gap-3 ${p.subBg}">
                    <div class="space-y-1 text-xs sm:text-sm">
                        <div class="font-extrabold">❓ „${qDe}“ <span class="font-normal ${p.muted}">(${qVi})</span></div>
                        <div class="font-extrabold text-emerald-600">💬 „${aDe}“</div>
                        <div class="text-xs ${p.muted}">${aVi}</div>
                    </div>
                    <button type="button" onclick="b13_speakGerman('${escAttr(fullDe)}')" class="px-3.5 py-2 rounded-xl bg-emerald-600 hover:bg-emerald-500 text-white text-xs font-bold shrink-0 cursor-pointer">🔊 Nghe cặp hỏi–đáp</button>
                </div>
            </div>
        `;
    }

    // =========================================================================
    // SƠ ĐỒ V3: ĐƯỜNG THỜI GIAN „sein“
    // =========================================================================
    function b13_setV3Tense(tense) {
        v3Tense = tense === "praet" ? "praet" : "praes";
        b13_renderV3();
    }

    function b13_selectV3Pronoun(idx) {
        v3PronIdx = (idx + A4_SEIN_ROWS.length) % A4_SEIN_ROWS.length;
        b13_renderV3();
    }

    function b13_renderV3(containerId) {
        const el = document.getElementById(containerId || "b13-svg-v3-container");
        if (!el) return;
        const p = getThemePalette();
        const cur = A4_SEIN_ROWS[v3PronIdx] || A4_SEIN_ROWS[0];
        const isPraet = v3Tense === "praet";
        const curForm = isPraet ? cur.praet : cur.praes;
        const curEx = isPraet ? cur.exPraet : cur.exPraes;
        const curVi = isPraet ? cur.viPraet : cur.viPraes;

        const sixRows = [
            { rowKey: "ich", label: "ich" },
            { rowKey: "du", label: "du" },
            { rowKey: "er_sie_es", label: "er / sie / es" },
            { rowKey: "wir", label: "wir" },
            { rowKey: "ihr", label: "ihr" },
            { rowKey: "sie_Sie", label: "sie / Sie" }
        ];
        const formBy6 = {
            ich: isPraet ? "war" : "bin",
            du: isPraet ? "warst" : "bist",
            er_sie_es: isPraet ? "war" : "ist",
            wir: isPraet ? "waren" : "sind",
            ihr: isPraet ? "wart" : "seid",
            sie_Sie: isPraet ? "waren" : "sind"
        };

        el.innerHTML = `
            <div class="p-4 sm:p-5 rounded-3xl border shadow-sm space-y-4 ${p.cardBg}">
                <div class="flex flex-wrap items-center justify-between gap-2 border-b pb-3 ${p.isDark ? 'border-slate-700' : 'border-slate-200'}">
                    <div>
                        <span class="px-2.5 py-0.5 rounded-full text-[11px] font-black bg-purple-600 text-white">Sơ đồ V3: Đường thời gian „sein“</span>
                        <h4 class="font-black text-base mt-1">Präteritum (gestern) ◀ ● ▶ Präsens (heute)</h4>
                    </div>
                    <div class="flex items-center gap-1.5">
                        <button type="button" onclick="b13_selectV3Pronoun(${v3PronIdx - 1})" class="px-2.5 py-1 rounded-lg border text-xs font-bold cursor-pointer ${p.btnIdle}">◀</button>
                        <span class="text-xs font-bold px-2">${v3PronIdx + 1} / ${A4_SEIN_ROWS.length}</span>
                        <button type="button" onclick="b13_selectV3Pronoun(${v3PronIdx + 1})" class="px-2.5 py-1 rounded-lg border text-xs font-bold cursor-pointer ${p.btnIdle}">▶</button>
                    </div>
                </div>

                <!-- Trục thời gian SVG -->
                <svg viewBox="0 0 600 96" class="w-full rounded-2xl border ${p.isDark ? 'border-slate-700' : 'border-slate-200'}" style="background:${p.svgBg}">
                    <line x1="90" y1="48" x2="510" y2="48" stroke="#94a3b8" stroke-width="4" stroke-linecap="round" />
                    <g style="cursor:pointer" onclick="b13_setV3Tense('praet')">
                        <rect x="20" y="20" width="165" height="56" rx="14" fill="${isPraet ? '#d97706' : p.nodeBg}" stroke="#d97706" stroke-width="2" />
                        <text x="102" y="44" text-anchor="middle" fill="${isPraet ? '#ffffff' : p.svgText}" font-size="13" font-weight="900">◀ Präteritum</text>
                        <text x="102" y="63" text-anchor="middle" fill="${isPraet ? '#fef3c7' : p.svgSubText}" font-size="11" font-weight="700">gestern / früher</text>
                    </g>
                    <circle cx="300" cy="48" r="14" fill="#6366f1" stroke="#ffffff" stroke-width="3" />
                    <text x="300" y="53" text-anchor="middle" fill="#ffffff" font-size="11" font-weight="900">${curForm}</text>
                    <g style="cursor:pointer" onclick="b13_setV3Tense('praes')">
                        <rect x="415" y="20" width="165" height="56" rx="14" fill="${!isPraet ? '#4f46e5' : p.nodeBg}" stroke="#4f46e5" stroke-width="2" />
                        <text x="497" y="44" text-anchor="middle" fill="${!isPraet ? '#ffffff' : p.svgText}" font-size="13" font-weight="900">Präsens ▶</text>
                        <text x="497" y="63" text-anchor="middle" fill="${!isPraet ? '#e0e7ff' : p.svgSubText}" font-size="11" font-weight="700">heute / jetzt</text>
                    </g>
                </svg>

                <div class="flex flex-wrap gap-1.5">
                    ${A4_SEIN_ROWS.map((r, idx) => `
                        <button type="button" onclick="b13_selectV3Pronoun(${idx})" class="px-2.5 py-1 rounded-xl border text-xs font-bold cursor-pointer ${idx === v3PronIdx ? 'bg-purple-600 text-white border-purple-600' : p.btnIdle}">${r.label}</button>
                    `).join("")}
                </div>

                <div class="grid grid-cols-1 md:grid-cols-2 gap-3">
                    <div class="rounded-2xl border overflow-hidden ${p.isDark ? 'border-slate-700' : 'border-slate-200'}">
                        <table class="w-full text-xs sm:text-sm text-left">
                            <thead>
                                <tr class="${p.isDark ? 'bg-slate-800' : 'bg-slate-100'}">
                                    <th class="px-3 py-2 font-extrabold">Ngôi</th>
                                    <th class="px-3 py-2 font-extrabold">${isPraet ? 'Präteritum (QK)' : 'Präsens (HT)'}</th>
                                </tr>
                            </thead>
                            <tbody class="divide-y ${p.isDark ? 'divide-slate-700' : 'divide-slate-200'}">
                                ${sixRows.map(sr => {
                                    const active = sr.rowKey === cur.rowKey;
                                    return `<tr class="${active ? (p.isDark ? 'bg-purple-900/50 text-amber-300 font-black' : 'bg-purple-50 text-purple-900 font-black') : ''}">
                                        <td class="px-3 py-1.5">${sr.label}</td>
                                        <td class="px-3 py-1.5">${formBy6[sr.rowKey]}</td>
                                    </tr>`;
                                }).join("")}
                            </tbody>
                        </table>
                    </div>
                    <div class="p-4 rounded-2xl border flex flex-col justify-between gap-3 ${p.subBg}">
                        <div class="space-y-1.5">
                            <span class="px-2 py-0.5 rounded-md text-[11px] font-black ${isPraet ? 'bg-amber-600 text-white' : 'bg-indigo-600 text-white'}">${isPraet ? 'Quá khứ (Präteritum)' : 'Hiện tại (Präsens)'} • ${cur.label} → ${curForm}</span>
                            <div class="text-base font-extrabold pt-1">„${curEx}“</div>
                            <div class="text-xs ${p.muted}">${curVi}</div>
                        </div>
                        <button type="button" onclick="b13_speakGerman('${escAttr(curEx)}')" class="self-start px-3.5 py-2 rounded-xl bg-purple-600 hover:bg-purple-500 text-white text-xs font-bold cursor-pointer">🔊 Nghe câu mẫu</button>
                    </div>
                </div>
            </div>
        `;
    }

    // =========================================================================
    // SƠ ĐỒ V4: BẢN ĐỒ QUỐC GIA – NGÔN NGỮ
    // =========================================================================
    function b13_selectV4Country(idx) {
        v4CountryIdx = (idx + A3_LAENDER.length) % A3_LAENDER.length;
        b13_renderV4();
    }

    function b13_renderV4(containerId) {
        const el = document.getElementById(containerId || "b13-svg-v4-container");
        if (!el) return;
        const p = getThemePalette();
        const c = A3_LAENDER[v4CountryIdx] || A3_LAENDER[0];
        const s1 = `Ich komme ${c.aus}.`;
        const s2 = c.country === "Belgien"
            ? "In Belgien spricht man Niederländisch, Französisch und Deutsch."
            : (c.country === "die Schweiz" ? "In der Schweiz spricht man Deutsch, Französisch und Italienisch." : `Ich spreche ${c.language}.`);
        const s3 = `Ich war ${c.in}.`;

        el.innerHTML = `
            <div class="p-4 sm:p-5 rounded-3xl border shadow-sm space-y-4 ${p.cardBg}">
                <div class="flex flex-wrap items-center justify-between gap-2 border-b pb-3 ${p.isDark ? 'border-slate-700' : 'border-slate-200'}">
                    <div>
                        <span class="px-2.5 py-0.5 rounded-full text-[11px] font-black bg-sky-600 text-white">Sơ đồ V4: Bản đồ quốc gia – ngôn ngữ</span>
                        <h4 class="font-black text-base mt-1">Länder &amp; Sprachen (aus / in + Artikel)</h4>
                    </div>
                    <div class="flex items-center gap-1.5">
                        <button type="button" onclick="b13_selectV4Country(${v4CountryIdx - 1})" class="px-2.5 py-1 rounded-lg border text-xs font-bold cursor-pointer ${p.btnIdle}">◀</button>
                        <span class="text-xs font-bold px-2">${v4CountryIdx + 1} / ${A3_LAENDER.length}</span>
                        <button type="button" onclick="b13_selectV4Country(${v4CountryIdx + 1})" class="px-2.5 py-1 rounded-lg border text-xs font-bold cursor-pointer ${p.btnIdle}">▶</button>
                    </div>
                </div>

                <div class="flex flex-wrap gap-1.5">
                    ${A3_LAENDER.map((item, idx) => {
                        const active = idx === v4CountryIdx;
                        const hasArt = Boolean(item.article);
                        return `<button type="button" onclick="b13_selectV4Country(${idx})" class="px-2.5 py-1 rounded-xl border text-xs font-bold cursor-pointer transition flex items-center gap-1 ${active ? 'bg-sky-600 text-white border-sky-600' : p.btnIdle}">
                            <span>${item.country}</span>
                            ${hasArt ? `<span class="px-1.5 py-0.2 rounded text-[10px] ${active ? 'bg-amber-300 text-slate-900' : 'bg-amber-100 text-amber-800'}">có mạo từ</span>` : ""}
                        </button>`;
                    }).join("")}
                </div>

                <div class="p-4 rounded-2xl border space-y-3 ${p.subBg}">
                    <div class="flex flex-wrap items-center justify-between gap-2">
                        <div class="flex flex-wrap items-center gap-2">
                            <span class="text-lg font-black">${c.country}</span>
                            <span class="text-sm font-bold ${p.muted}">(${c.vi})</span>
                            ${c.article ? `<span class="px-2.5 py-0.5 rounded-full bg-amber-500 text-white text-xs font-black">có mạo từ: ${c.article}</span>` : `<span class="px-2.5 py-0.5 rounded-full bg-slate-200 text-slate-700 text-xs font-bold">không mạo từ</span>`}
                        </div>
                        <span class="px-3 py-1 rounded-xl bg-sky-100 text-sky-900 text-xs font-black">Ngôn ngữ: ${c.language} (${c.lang_vi})</span>
                    </div>

                    ${c.note ? `<div class="p-2.5 rounded-xl bg-amber-50 border border-amber-300 text-amber-950 text-xs font-semibold">${c.note}</div>` : ""}

                    <div class="grid grid-cols-1 md:grid-cols-3 gap-2.5 text-xs">
                        <div class="p-3 rounded-xl border flex items-center justify-between gap-2 ${p.isDark ? 'bg-slate-900 border-slate-700' : 'bg-white border-slate-200'}">
                            <div>
                                <div class="font-extrabold">„${s1}“</div>
                                <div class="${p.muted}">Tôi đến từ ${c.vi}.</div>
                            </div>
                            <button type="button" onclick="b13_speakGerman('${escAttr(s1)}')" class="p-1.5 rounded-lg bg-sky-100 text-sky-900 cursor-pointer shrink-0">🔊</button>
                        </div>
                        <div class="p-3 rounded-xl border flex items-center justify-between gap-2 ${p.isDark ? 'bg-slate-900 border-slate-700' : 'bg-white border-slate-200'}">
                            <div>
                                <div class="font-extrabold">„${s2}“</div>
                                <div class="${p.muted}">${c.country === 'Belgien' ? 'Ở Bỉ' : (c.country === 'die Schweiz' ? 'Ở Thụy Sĩ' : 'Tôi')} nói ${c.lang_vi}.</div>
                            </div>
                            <button type="button" onclick="b13_speakGerman('${escAttr(s2)}')" class="p-1.5 rounded-lg bg-sky-100 text-sky-900 cursor-pointer shrink-0">🔊</button>
                        </div>
                        <div class="p-3 rounded-xl border flex items-center justify-between gap-2 ${p.isDark ? 'bg-slate-900 border-slate-700' : 'bg-white border-slate-200'}">
                            <div>
                                <div class="font-extrabold">„${s3}“</div>
                                <div class="${p.muted}">Tôi đã ở ${c.vi}.</div>
                            </div>
                            <button type="button" onclick="b13_speakGerman('${escAttr(s3)}')" class="p-1.5 rounded-lg bg-sky-100 text-sky-900 cursor-pointer shrink-0">🔊</button>
                        </div>
                    </div>
                </div>
            </div>
        `;
    }

    // =========================================================================
    // SƠ ĐỒ V5: LA BÀN 8 HƯỚNG (HAI TAB INSIDE vs OUTSIDE KHÔNG TRÙNG CẶP)
    // =========================================================================
    const V5_ORDER = ["N", "NO", "O", "SO", "S", "SW", "W", "NW", "C"];

    function b13_selectV5Dir(code) {
        v5DirCode = code;
        v5CheckFeedback = "";
        b13_renderV5();
    }

    function b13_setV5Tab(tab) {
        v5Tab = tab === "OUTSIDE" ? "OUTSIDE" : "INSIDE";
        v5CheckFeedback = "";
        b13_renderV5();
    }

    function b13_stepV5(delta) {
        const idx = V5_ORDER.indexOf(v5DirCode);
        const nextIdx = (idx + delta + V5_ORDER.length) % V5_ORDER.length;
        b13_selectV5Dir(V5_ORDER[nextIdx]);
    }

    function b13_answerV5Check(isInsideChoice) {
        const matchesTab = (v5Tab === "INSIDE") === isInsideChoice;
        if (matchesTab) {
            v5CheckFeedback = isInsideChoice
                ? "✅ Chính xác! A nằm BÊN TRONG B → dùng `im + Danh từ hướng + von` (riêng giữa: `in der Mitte von`)."
                : "✅ Chính xác! A và B TÁCH RỜI nhau → dùng `Tính từ (-lich) + von`, không dùng `im`.";
        } else {
            v5CheckFeedback = "❌ Nhầm rồi! Hãy hỏi: \"A có nằm bên trong B không?\" Có → `im … von`; Không → `…lich von`.";
        }
        b13_renderV5();
    }

    function b13_renderV5(containerId) {
        const el = document.getElementById(containerId || "b13-svg-v5-container");
        if (!el) return;
        const p = getThemePalette();
        const isCenter = v5DirCode === "C";
        const dirObj = isCenter ? { code: "C", vnAbbr: "TT", vi: "Giữa / Trung tâm", noun: "Mitte", artNoun: "die Mitte", adj: null, im: "in der Mitte" } : (A5_DIRS.find(d => d.code === v5DirCode) || A5_DIRS[0]);

        const insideExamples = A6_GEO_FACTS.filter(f => f.type === "INSIDE" && f.dirCode === v5DirCode);
        const outsideExamples = A6_GEO_FACTS.filter(f => f.type === "OUTSIDE" && f.dirCode === v5DirCode);
        const activeList = v5Tab === "INSIDE" ? insideExamples : outsideExamples;
        const stepIdx = V5_ORDER.indexOf(v5DirCode);

        const svgNodes = A5_DIRS.map(n => {
            const active = v5DirCode === n.code;
            const fill = active ? "#4f46e5" : p.nodeBg;
            const stroke = active ? "#312e81" : p.svgStroke;
            const txt = active ? "#ffffff" : p.svgText;
            return `
                <g style="cursor:pointer" onclick="b13_selectV5Dir('${n.code}')">
                    <line x1="160" y1="160" x2="${n.x}" y2="${n.y}" stroke="${active ? '#6366f1' : p.svgStroke}" stroke-width="${active ? 3.5 : 1.5}" stroke-dasharray="${active ? '' : '4 3'}" />
                    <circle cx="${n.x}" cy="${n.y}" r="22" fill="${fill}" stroke="${stroke}" stroke-width="${active ? 3 : 1.5}" />
                    <text x="${n.x}" y="${n.y + 4}" text-anchor="middle" fill="${txt}" font-size="11" font-weight="900">${n.code}</text>
                </g>
            `;
        }).join("");

        el.innerHTML = `
            <div class="p-4 sm:p-5 rounded-3xl border shadow-sm space-y-4 ${p.cardBg}">
                <div class="flex flex-wrap items-center justify-between gap-2 border-b pb-3 ${p.isDark ? 'border-slate-700' : 'border-slate-200'}">
                    <div>
                        <span class="px-2.5 py-0.5 rounded-full text-[11px] font-black bg-indigo-600 text-white">Sơ đồ V5: La bàn 8 hướng</span>
                        <h4 class="font-black text-base mt-1">Himmelsrichtungen: „im … von“ (trong) vs. „…lich von“ (tách rời)</h4>
                    </div>
                    <div class="flex items-center gap-1.5">
                        <button type="button" onclick="b13_stepV5(-1)" class="px-2.5 py-1 rounded-lg border text-xs font-bold cursor-pointer ${p.btnIdle}">◀</button>
                        <span class="text-xs font-bold px-2">${stepIdx + 1} / ${V5_ORDER.length}</span>
                        <button type="button" onclick="b13_stepV5(1)" class="px-2.5 py-1 rounded-lg border text-xs font-bold cursor-pointer ${p.btnIdle}">▶</button>
                    </div>
                </div>

                <div class="grid grid-cols-1 lg:grid-cols-12 gap-4 items-center">
                    <div class="lg:col-span-5 flex flex-col items-center">
                        <svg viewBox="0 0 320 320" class="w-full max-w-[290px] rounded-3xl border p-2 ${p.isDark ? 'border-slate-700' : 'border-slate-200'}" style="background:${p.svgBg}">
                            <circle cx="160" cy="160" r="126" fill="none" stroke="${p.svgStroke}" stroke-width="2" />
                            <circle cx="160" cy="160" r="76" fill="none" stroke="${p.svgStroke}" stroke-width="1" stroke-dasharray="3 3" />
                            ${svgNodes}
                            <g style="cursor:pointer" onclick="b13_selectV5Dir('C')">
                                <circle cx="160" cy="160" r="28" fill="${isCenter ? '#d97706' : p.nodeBg}" stroke="#d97706" stroke-width="2.5" />
                                <text x="160" y="164" text-anchor="middle" fill="${isCenter ? '#ffffff' : p.svgText}" font-size="11" font-weight="900">Mitte</text>
                            </g>
                        </svg>
                    </div>

                    <div class="lg:col-span-7 space-y-3">
                        <div class="p-3 rounded-2xl border grid grid-cols-2 sm:grid-cols-4 gap-2 text-xs ${p.subBg}">
                            <div><span class="${p.muted} block">Tiếng Việt:</span><b>${dirObj.vi}</b></div>
                            <div><span class="${p.muted} block">Danh từ:</span><b>${dirObj.artNoun}</b></div>
                            <div><span class="${p.muted} block">Tính từ:</span><b>${dirObj.adj || "— (không có)"}</b></div>
                            <div><span class="${p.muted} block">Viết tắt (Đức / VN):</span><b>${dirObj.code} / ${dirObj.vnAbbr}</b></div>
                        </div>

                        <!-- Hai tab riêng biệt INSIDE vs OUTSIDE -->
                        <div class="flex gap-2">
                            <button type="button" onclick="b13_setV5Tab('INSIDE')" class="flex-1 py-2 px-3 rounded-xl text-xs font-black border cursor-pointer transition ${v5Tab === 'INSIDE' ? 'bg-blue-600 text-white border-blue-600 shadow-xs' : p.btnIdle}">
                                📍 Nằm trong (im … von)
                            </button>
                            <button type="button" onclick="b13_setV5Tab('OUTSIDE')" class="flex-1 py-2 px-3 rounded-xl text-xs font-black border cursor-pointer transition ${v5Tab === 'OUTSIDE' ? 'bg-emerald-600 text-white border-emerald-600 shadow-xs' : p.btnIdle}">
                                ↔️ Tách rời (…lich von)
                            </button>
                        </div>

                        <div class="space-y-2">
                            ${activeList.length > 0 ? activeList.map(f => `
                                <div class="p-3 rounded-xl border flex items-center justify-between gap-2 text-xs ${p.subBg}">
                                    <div>
                                        <div class="font-extrabold">${f.sentence}</div>
                                        <div class="${p.muted}">${f.vi} <span class="opacity-75">[${f.id}: ${f.type === 'INSIDE' ? f.A + ' trong ' + f.B : f.A + ' ngoài ' + f.B}]</span></div>
                                    </div>
                                    <button type="button" onclick="b13_speakGerman('${escAttr(f.sentence)}')" class="p-1.5 rounded-lg bg-indigo-600 text-white cursor-pointer shrink-0">🔊</button>
                                </div>
                            `).join("") : `
                                <div class="p-3 rounded-xl border text-xs ${p.subBg}">
                                    ${isCenter ? "<code>die Mitte</code> chỉ dùng cho trường hợp nằm bên trong (<code>in der Mitte von …</code>), không có tính từ <code>-lich</code>." : "Hãy chọn hướng khác (ví dụ N, S, O, W, NO, NW, SO, SW) để xem các cặp đã kiểm chứng cho mục này."}
                                </div>
                            `}
                        </div>

                        <div class="p-3 rounded-2xl border space-y-2 text-xs ${p.isDark ? 'bg-amber-950/40 border-amber-700' : 'bg-amber-50 border-amber-200'}">
                            <div class="font-black">🔑 Kiểm tra nhanh: „A có nằm bên trong B không?“</div>
                            <div class="flex flex-wrap gap-2">
                                <button type="button" onclick="b13_answerV5Check(true)" class="px-3 py-1 rounded-lg bg-blue-600 text-white font-bold cursor-pointer">Có (nằm trong B)</button>
                                <button type="button" onclick="b13_answerV5Check(false)" class="px-3 py-1 rounded-lg bg-emerald-600 text-white font-bold cursor-pointer">Không (tách rời B)</button>
                            </div>
                            ${v5CheckFeedback ? `<div class="font-bold pt-1">${v5CheckFeedback}</div>` : ""}
                        </div>
                    </div>
                </div>
            </div>
        `;
    }

    // =========================================================================
    // SƠ ĐỒ V6: HỘI THOẠI „IM DEUTSCHKURS“
    // =========================================================================
    function b13_stepV6(idx) {
        v6TurnIdx = (idx + V6_TURNS.length) % V6_TURNS.length;
        b13_renderV6();
        b13_speakGerman(V6_TURNS[v6TurnIdx].de);
    }

    function b13_toggleV6Translation() {
        v6ShowVi = !v6ShowVi;
        b13_renderV6();
    }

    function b13_playV6Sequence() {
        const token = ++v6SeqToken;
        let idx = 0;
        const playNext = () => {
            if (token !== v6SeqToken || idx >= V6_TURNS.length) return;
            v6TurnIdx = idx;
            b13_renderV6();
            const text = V6_TURNS[idx].de.replace(/[„“"]/g, "").trim();
            if (typeof window !== "undefined" && "speechSynthesis" in window) {
                window.speechSynthesis.cancel();
                const u = new SpeechSynthesisUtterance(text);
                u.lang = "de-DE";
                u.rate = 0.92;
                u.onend = () => {
                    idx++;
                    setTimeout(playNext, 350);
                };
                u.onerror = () => { idx++; setTimeout(playNext, 350); };
                window.speechSynthesis.speak(u);
            } else {
                b13_speakGerman(text);
            }
        };
        playNext();
    }

    function b13_renderV6(containerId) {
        const el = document.getElementById(containerId || "b13-svg-v6-container");
        if (!el) return;
        const p = getThemePalette();

        el.innerHTML = `
            <div class="p-4 sm:p-5 rounded-3xl border shadow-sm space-y-4 ${p.cardBg}">
                <div class="flex flex-wrap items-center justify-between gap-2 border-b pb-3 ${p.isDark ? 'border-slate-700' : 'border-slate-200'}">
                    <div>
                        <span class="px-2.5 py-0.5 rounded-full text-[11px] font-black bg-amber-600 text-white">Sơ đồ V6: Hội thoại „Im Deutschkurs“</span>
                        <h4 class="font-black text-base mt-1">8 lượt thoại tương tác (A ↔ B)</h4>
                    </div>
                    <div class="flex flex-wrap items-center gap-1.5">
                        <button type="button" onclick="b13_playV6Sequence()" class="px-3 py-1.5 rounded-xl bg-amber-600 hover:bg-amber-500 text-white text-xs font-bold cursor-pointer">▶ Phát từng lượt</button>
                        <button type="button" onclick="b13_toggleV6Translation()" class="px-3 py-1.5 rounded-xl border text-xs font-bold cursor-pointer ${p.btnIdle}">${v6ShowVi ? '🙈 Ẩn dịch' : '👁️ Hiện dịch'}</button>
                        <button type="button" onclick="b13_stepV6(${v6TurnIdx - 1})" class="px-2.5 py-1 rounded-lg border text-xs font-bold cursor-pointer ${p.btnIdle}">◀</button>
                        <span class="text-xs font-bold px-1">${v6TurnIdx + 1} / ${V6_TURNS.length}</span>
                        <button type="button" onclick="b13_stepV6(${v6TurnIdx + 1})" class="px-2.5 py-1 rounded-lg border text-xs font-bold cursor-pointer ${p.btnIdle}">▶</button>
                    </div>
                </div>

                <div class="space-y-2.5">
                    ${V6_TURNS.map((t, idx) => {
                        const isA = t.speaker === "A";
                        const active = idx === v6TurnIdx;
                        const bubbleCls = isA
                            ? (active ? "bg-indigo-600 text-white border-indigo-500" : p.subBg)
                            : (active ? "bg-emerald-600 text-white border-emerald-500" : p.subBg);
                        return `
                            <div class="flex ${isA ? 'justify-start' : 'justify-end'}">
                                <div class="max-w-[90%] sm:max-w-[78%] p-3 rounded-2xl border space-y-1 transition ${bubbleCls}">
                                    <div class="flex items-center justify-between gap-3">
                                        <div class="text-xs sm:text-sm font-extrabold">
                                            <span class="opacity-80 mr-1">${t.speaker}:</span> „${t.de}“
                                        </div>
                                        <button type="button" onclick="b13_stepV6(${idx})" class="p-1 rounded-lg ${active ? 'bg-white/20 text-white' : 'bg-indigo-100 text-indigo-800'} text-xs cursor-pointer shrink-0">🔊</button>
                                    </div>
                                    ${v6ShowVi ? `<div class="text-xs ${active ? 'text-white/90' : p.muted}">${t.vi}</div>` : ""}
                                    ${t.note ? `<div class="mt-1 p-2 rounded-xl bg-amber-100 text-amber-950 text-[11px] font-bold">${t.note}</div>` : ""}
                                </div>
                            </div>
                        `;
                    }).join("")}
                </div>
            </div>
        `;
    }

    function b13_initReviewSvgDiagrams() {
        b13_renderV1();
        b13_renderV2();
        b13_renderV3();
        b13_renderV4();
        b13_renderV5();
        b13_renderV6();
    }

    // =========================================================================
    // HÌNH MINH HỌA SVG CHO 4 DẠNG BÀI MỚI (LA BÀN & BẢN ĐỒ ĐỊA LÝ)
    // =========================================================================
    function renderB13ExerciseSvg(ex, extra) {
        if (!ex || !extra) return "";
        if (ex.exercise_type === "chon_huong_la_ban" && extra.direction_code) {
            const target = A5_DIRS.find(d => d.code === extra.direction_code);
            if (!target) return "";
            const svgNodes = A5_DIRS.map(n => {
                const isTarget = n.code === target.code;
                return `
                    <g>
                        <line x1="160" y1="160" x2="${n.x}" y2="${n.y}" stroke="${isTarget ? '#ef4444' : '#cbd5e1'}" stroke-width="${isTarget ? 4.5 : 1.5}" stroke-dasharray="${isTarget ? '' : '4 3'}" />
                        <circle cx="${n.x}" cy="${n.y}" r="${isTarget ? 24 : 18}" fill="${isTarget ? '#ef4444' : '#f8fafc'}" stroke="${isTarget ? '#991b1b' : '#94a3b8'}" stroke-width="${isTarget ? 3 : 1.5}" />
                        <text x="${n.x}" y="${n.y + 4}" text-anchor="middle" fill="${isTarget ? '#ffffff' : '#475569'}" font-size="11" font-weight="900">${n.code}</text>
                    </g>
                `;
            }).join("");
            return `
                <div class="my-3 p-4 rounded-2xl bg-sky-50/80 border border-sky-200 flex flex-col items-center gap-2">
                    <div class="text-xs font-black text-sky-900 uppercase">🧭 La bàn định hướng (${extra.mode === 'noun' ? 'Chọn Danh từ' : 'Chọn Tính từ'})</div>
                    <svg viewBox="0 0 320 320" class="w-full max-w-[240px] bg-white rounded-3xl border border-sky-200 p-2 shadow-xs">
                        <circle cx="160" cy="160" r="126" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2" />
                        ${svgNodes}
                        <circle cx="160" cy="160" r="16" fill="#4f46e5" />
                        <text x="160" y="164" text-anchor="middle" fill="#ffffff" font-size="10" font-weight="900">★</text>
                    </svg>
                </div>
            `;
        }

        if (ex.exercise_type === "chon_cau_dia_ly" && extra.fact_id) {
            const f = A6_GEO_FACTS.find(item => item.id === extra.fact_id);
            if (!f) return "";
            const offsetMap = {
                N: [0, -56], NO: [44, -44], O: [62, 0], SO: [44, 44],
                S: [0, 56], SW: [-44, 44], W: [-62, 0], NW: [-44, -44], C: [0, 0]
            };
            const off = offsetMap[f.dirCode] || [0, -56];
            if (f.type === "INSIDE") {
                const ax = 160 + off[0];
                const ay = 135 + off[1];
                return `
                    <div class="my-3 p-4 rounded-2xl bg-indigo-50/80 border border-indigo-200 flex flex-col items-center gap-2">
                        <div class="text-xs font-black text-indigo-900">🗺️ Bản đồ: <span class="text-blue-700">${f.A}</span> nằm BÊN TRONG <span class="text-indigo-700">${f.B}</span></div>
                        <svg viewBox="0 0 320 260" class="w-full max-w-[280px] bg-white rounded-2xl border border-indigo-200 shadow-xs">
                            <rect x="44" y="34" width="232" height="196" rx="28" fill="#eef2ff" stroke="#6366f1" stroke-width="2.5" />
                            <line x1="160" y1="34" x2="160" y2="230" stroke="#c7d2fe" stroke-dasharray="4 3" />
                            <line x1="44" y1="135" x2="276" y2="135" stroke="#c7d2fe" stroke-dasharray="4 3" />
                            <text x="160" y="22" text-anchor="middle" fill="#4338ca" font-size="11" font-weight="900">N (Bắc)</text>
                            <text x="160" y="249" text-anchor="middle" fill="#4338ca" font-size="11" font-weight="900">S (Nam)</text>
                            <text x="22" y="139" text-anchor="middle" fill="#4338ca" font-size="11" font-weight="900">W</text>
                            <text x="298" y="139" text-anchor="middle" fill="#4338ca" font-size="11" font-weight="900">O</text>
                            <text x="160" y="140" text-anchor="middle" fill="#6366f1" font-size="13" font-weight="800" opacity="0.55">${f.B}</text>
                            <circle cx="${ax}" cy="${ay}" r="9" fill="#ef4444" stroke="#991b1b" stroke-width="2" />
                            <text x="${ax}" y="${ay - 13}" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="900">📍 ${f.A}</text>
                        </svg>
                    </div>
                `;
            }
            const bx = 160, by = 135;
            const ax = 160 + off[0] * 1.45;
            const ay = 135 + off[1] * 1.45;
            return `
                <div class="my-3 p-4 rounded-2xl bg-emerald-50/80 border border-emerald-200 flex flex-col items-center gap-2">
                    <div class="text-xs font-black text-emerald-900">🗺️ Bản đồ: <span class="text-rose-700">${f.A}</span> &amp; <span class="text-emerald-700">${f.B}</span> là HAI NƠI TÁCH RỜI</div>
                    <svg viewBox="0 0 320 260" class="w-full max-w-[280px] bg-white rounded-2xl border border-emerald-200 shadow-xs">
                        <text x="160" y="20" text-anchor="middle" fill="#047857" font-size="11" font-weight="900">N (Bắc)</text>
                        <text x="160" y="250" text-anchor="middle" fill="#047857" font-size="11" font-weight="900">S (Nam)</text>
                        <text x="20" y="139" text-anchor="middle" fill="#047857" font-size="11" font-weight="900">W</text>
                        <text x="300" y="139" text-anchor="middle" fill="#047857" font-size="11" font-weight="900">O</text>
                        <circle cx="${bx}" cy="${by}" r="26" fill="#ecfdf5" stroke="#10b981" stroke-width="2" />
                        <text x="${bx}" y="${by + 4}" text-anchor="middle" fill="#065f46" font-size="11" font-weight="900">${f.B}</text>
                        <line x1="${bx}" y1="${by}" x2="${ax}" y2="${ay}" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4 3" />
                        <circle cx="${ax}" cy="${ay}" r="10" fill="#ef4444" stroke="#991b1b" stroke-width="2" />
                        <text x="${ax}" y="${ay - 14}" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="900">📍 ${f.A}</text>
                    </svg>
                </div>
            `;
        }

        if (ex.exercise_type === "viet_lai_cau_kein" && extra.real_object) {
            const ro = extra.real_object;
            const qDe = extra.question_de || "";
            return `
                <div class="my-3 p-3.5 rounded-2xl bg-indigo-50/80 border border-indigo-200 flex flex-wrap items-center justify-between gap-3">
                    <div class="space-y-1 text-xs sm:text-sm">
                        <div class="font-bold text-indigo-900">❓ Câu hỏi: <span class="font-black">„${qDe}“</span></div>
                        <div class="font-bold text-emerald-800">👉 Vật thật: <span class="text-base">${ro.emoji || "📦"}</span> <b>${ro.noun}</b> <span class="font-normal text-slate-600">(${ro.meaning_vi || ""})</span></div>
                    </div>
                    <button type="button" onclick="b13_speakGerman('${escAttr(qDe)}')" class="px-3 py-1.5 rounded-xl bg-white hover:bg-indigo-100 text-indigo-700 border border-indigo-200 text-xs font-bold cursor-pointer shrink-0">🔊 Nghe câu hỏi</button>
                </div>
            `;
        }

        return "";
    }

    // =========================================================================
    // ĐÁNH GIÁ DỊCH ĐỨC -> VIỆT LINH HOẠT (CÂU 39-44 & 85-92)
    // =========================================================================
    function cleanVi(str) {
        return String(str || "")
            .toLowerCase()
            .normalize("NFC")
            .replace(/[.,!?;:"'„“”«»‘`’–—\-\(\)\[\]\{\}\/\\~]+/g, " ")
            .replace(/\s+/g, " ")
            .trim();
    }

    function evaluateLesson13DVTranslation(userAns, qNum) {
        if (!userAns || typeof userAns !== "string") return false;
        const c = cleanVi(userAns);
        if (!c) return false;
        if (qNum === 39) return c.includes("từ điển");
        if (qNum === 40) return c.includes("tivi") || c.includes("ti vi");
        if (qNum === 41) return c.includes("bắc");
        if (qNum === 42) return c.includes("tiếng ba lan");
        if (qNum === 43) return c.includes("hôm qua") && c.includes("ở đâu");
        if (qNum === 44) return c.includes("đã từng") && c.includes("ý");
        if (qNum === 85) return c.includes("đài") && (c.includes("tivi") || c.includes("ti vi"));
        if (qNum === 86) return c.includes("hôm qua") && c.includes("bar") && (c.includes("tuyệt") || c.includes("đẹp"));
        if (qNum === 87) return c.includes("cuối tuần") && c.includes("các bạn") && c.includes("ở đâu");
        if (qNum === 88) return c.includes("hà lan") && c.includes("tiếng hà lan");
        if (qNum === 89) return c.includes("xin lỗi") && c.includes("thụy sĩ");
        if (qNum === 90) return (c.includes("viên") || c.includes("wien")) && c.includes("đông") && c.includes("salzburg");
        if (qNum === 91) return c.includes("tây ban nha") && c.includes("tây nam") && c.includes("châu âu");
        if (qNum === 92) return (c.includes("xưng") || c.includes("gọi")) && c.includes("du") && (c.includes("sẵn lòng") || c.includes("được"));
        return false;
    }

    // =========================================================================
    // BỘ SINH ĐỀ NGẪU NHIÊN VÔ HẠN TRONG TRÌNH DUYỆT (E1 - E7)
    // =========================================================================
    function createRng(seed) {
        let a = seed >>> 0;
        return function () {
            a |= 0;
            a = (a + 0x6D2B79F5) | 0;
            let t = Math.imul(a ^ (a >>> 15), 1 | a);
            t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
            return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
        };
    }

    function pick(rng, arr) {
        return arr[Math.floor(rng() * arr.length)];
    }

    function sample(rng, arr, k) {
        const copy = arr.slice();
        for (let i = copy.length - 1; i > 0; i--) {
            const j = Math.floor(rng() * (i + 1));
            const tmp = copy[i];
            copy[i] = copy[j];
            copy[j] = tmp;
        }
        return copy.slice(0, k);
    }

    function shuffleArr(rng, arr) {
        return sample(rng, arr, arr.length);
    }

    function normQ(s) {
        return String(s || "")
            .replace(/^Câu\s+\d+\s*[:\.]?\s*/i, "")
            .toLowerCase()
            .replace(/[.,!?;:"'„“”«»‘`’–—\-\(\)\[\]\{\}\/\\~_]+/g, " ")
            .replace(/\s+/g, " ")
            .trim();
    }

    const PRAES_MAP = { ich: "bin", du: "bist", er: "ist", sie_sg: "ist", es: "ist", wir: "sind", ihr: "seid", sie_pl: "sind", Sie: "sind" };
    const PRAET_MAP = { ich: "war", du: "warst", er: "war", sie_sg: "war", es: "war", wir: "waren", ihr: "wart", sie_pl: "waren", Sie: "waren" };
    const PLACES_LIST = [
        ["in der Oper", "ở nhà hát opera"],
        ["in der Bar", "ở quán bar"],
        ["im Theater", "ở nhà hát"],
        ["im Deutschkurs", "ở lớp tiếng Đức"],
        ["in Köln", "ở Köln"],
        ["zu Hause", "ở nhà"],
        ["im Park", "ở công viên"]
    ];
    const SUBJ_LIST = [
        { key: "ich", de: "ich", cap: "Ich", vi: "tôi" },
        { key: "du", de: "du", cap: "Du", vi: "bạn" },
        { key: "er", de: "er", cap: "Er", vi: "anh ấy" },
        { key: "sie_sg", de: "sie", cap: "Sie", vi: "cô ấy" },
        { key: "es", de: "es", cap: "Es", vi: "nó" },
        { key: "wir", de: "wir", cap: "Wir", vi: "chúng tôi" },
        { key: "ihr", de: "ihr", cap: "Ihr", vi: "các bạn" },
        { key: "sie_pl", de: "sie", cap: "Sie", vi: "họ" },
        { key: "Sie", de: "Sie", cap: "Sie", vi: "ngài" }
    ];
    const SINGLE_LANG = A3_LAENDER.filter(c => c.country !== "Belgien" && c.country !== "die Schweiz");
    const ART_COUNTRIES = A3_LAENDER.filter(c => c.article !== null);
    const GEO_SET = new Set(A6_GEO_FACTS.map(f => f.sentence.toLowerCase()));

    function markViLabel(m) {
        const mp = { jetzt: "bây giờ", heute: "hôm nay", hier: "ở đây", gestern: "hôm qua", "letzte Woche": "tuần trước", "am Samstag": "vào thứ Bảy", früher: "trước đây" };
        return mp[m] || m;
    }

    function genGeoDistractors(fact) {
        const a = fact.A, b = fact.B;
        const cands = [];
        if (fact.dirCode === "C") {
            cands.push(`${a} liegt zentral von ${b}.`, `${a} liegt im Norden von ${b}.`, `${a} liegt Mitte von ${b}.`);
        } else {
            const d = A5_DIRS.find(x => x.code === fact.dirCode);
            const opp = A5_DIRS.find(x => x.code === d.opp);
            if (fact.type === "INSIDE") {
                cands.push(`${a} liegt ${d.adj} von ${b}.`, `${a} liegt ${opp.im} von ${b}.`, `${a} liegt ${d.noun} von ${b}.`);
            } else {
                cands.push(`${a} liegt ${d.im} von ${b}.`, `${a} liegt ${opp.adj} von ${b}.`, `${a} liegt ${d.adj} ${b}.`);
            }
        }
        const out = cands.filter(s => s !== fact.sentence && !GEO_SET.has(s.toLowerCase()));
        const fbs = [`${a} liegt ${b} im.`, `${a} liegt von ${b}.`, `${a} ist Richtung ${b}.`];
        for (const fb of fbs) {
            if (out.length >= 3) break;
            if (!out.includes(fb) && !GEO_SET.has(fb.toLowerCase())) out.push(fb);
        }
        return out.slice(0, 3);
    }

    function buildEx(type, question, options, correct, explanation, extra) {
        return {
            lesson_id: 27,
            exercise_type: type,
            question,
            options: options || [],
            options_json: options ? JSON.stringify(options) : null,
            correct_answer: correct,
            explanation,
            exp_reward: 10,
            extra_data: JSON.stringify(extra || {}),
            _isDynamicallyRandomized: true
        };
    }

    function genSingleByType(rng, type) {
        const singNouns = A1_NOUN_POOL.filter(n => n.gender !== "pl");
        if (type === "trac_nghiem") {
            const mode = pick(rng, ["indef", "neg", "sein", "lang", "geo"]);
            if (mode === "indef") {
                const n = pick(rng, singNouns);
                const ans = INDEF[n.gender];
                const opts = shuffleArr(rng, ["ein", "eine", "der", "das"]);
                const sent = `Das ist ${ans} ${n.noun}.`;
                return buildEx(type, `Chọn mạo từ không xác định đúng: "${`Das ist ___ ${n.noun}.`}"`, opts, ans, `Danh từ ${DEF[n.gender]} ${n.noun} dùng ${ans}: ${sent}`, { translation: `Đây là một ${n.vi}.`, audio_text: sent });
            }
            if (mode === "neg") {
                const n = pick(rng, singNouns);
                const ans = NEG[n.gender];
                const opts = shuffleArr(rng, ["kein", "keine", "nicht", "ein"]);
                const sent = `Nein, das ist ${ans} ${n.noun}.`;
                return buildEx(type, `Chọn từ phủ định đúng: "Nein, das ist ___ ${n.noun}."`, opts, ans, `Phủ định ${DEF[n.gender]} ${n.noun} dùng ${ans}: ${sent}`, { translation: `Không, đây không phải ${n.vi}.`, audio_text: sent });
            }
            if (mode === "sein") {
                const s = pick(rng, SUBJ_LIST);
                const isPast = rng() > 0.5;
                const mark = pick(rng, isPast ? ["gestern", "letzte Woche", "früher"] : ["jetzt", "heute"]);
                const pl = pick(rng, PLACES_LIST);
                const ans = isPast ? PRAET_MAP[s.key] : PRAES_MAP[s.key];
                const pool = isPast ? ["war", "warst", "waren", "wart", "bin", "sind"] : ["bin", "bist", "ist", "sind", "seid", "war"];
                const opts = shuffleArr(rng, [ans, ...sample(rng, pool.filter(x => x !== ans), 3)]);
                const sent = `${s.cap} ${ans} ${mark} ${pl[0]}.`;
                return buildEx(type, `Chọn dạng sein đúng: "${s.cap} ___ ${mark} ${pl[0]}."`, opts, ans, `Ngôi ${s.de} (${isPast ? "quá khứ" : "hiện tại"}) → ${ans}: ${sent}`, { translation: `${s.vi} ${markViLabel(mark)} ${pl[1]}.`, audio_text: sent });
            }
            if (mode === "lang") {
                const c = pick(rng, SINGLE_LANG);
                const wrongs = sample(rng, SINGLE_LANG.filter(x => x.language !== c.language).map(x => x.language), 3);
                const opts = shuffleArr(rng, [c.language, ...wrongs]);
                const sent = `Man spricht ${c.language} ${c.in}.`;
                return buildEx(type, `Ở ${c.vi} (${c.country}) người ta nói ngôn ngữ nào?`, opts, c.language, `Ngôn ngữ của ${c.country} là ${c.language}.`, { translation: `Ở ${c.vi} người ta nói ${c.lang_vi}.`, audio_text: sent });
            }
            const f = pick(rng, A6_GEO_FACTS.filter(x => x.dirCode !== "C"));
            const d = A5_DIRS.find(x => x.code === f.dirCode);
            const opp = A5_DIRS.find(x => x.code === d.opp);
            const ans = f.type === "INSIDE" ? d.im : d.adj;
            const opts = shuffleArr(rng, f.type === "INSIDE" ? [ans, d.adj, opp.im, d.noun] : [ans, d.im, opp.adj, d.noun]);
            return buildEx(type, `Chọn cụm phương hướng đúng: "${f.A} liegt ___ von ${f.B}."`, opts, ans, `Đáp án đúng là ${ans}: ${f.sentence}`, { translation: f.vi, audio_text: f.sentence, fact_id: f.id });
        }

        if (type === "dien_khuyet") {
            const mode = pick(rng, ["indef", "neg", "sein", "aus", "geo"]);
            if (mode === "indef") {
                const n = pick(rng, singNouns);
                const ans = INDEF[n.gender];
                const sent = `Hier ist ${ans} ${n.noun}.`;
                return buildEx(type, `Điền mạo từ không xác định: "Hier ist ___ ${n.noun}."`, null, ans, `${DEF[n.gender]} ${n.noun} → ${ans} ${n.noun}.`, { translation: `Ở đây có một ${n.vi}.`, audio_text: sent, accepted_answers: [ans] });
            }
            if (mode === "neg") {
                const n = pick(rng, A1_NOUN_POOL);
                const ans = NEG[n.gender];
                const nounForm = n.gender === "pl" ? n.plural : n.noun;
                const verb = n.gender === "pl" ? "sind" : "ist";
                const sent = `Das ${verb} ${ans} ${nounForm}.`;
                return buildEx(type, `Điền mạo từ phủ định: "Das ${verb} ___ ${nounForm}."`, null, ans, `Phủ định dùng ${ans} → ${sent}`, { translation: `Đây không phải ${n.vi}.`, audio_text: sent, accepted_answers: [ans] });
            }
            if (mode === "sein") {
                const s = pick(rng, SUBJ_LIST);
                const isPast = rng() > 0.5;
                const mark = pick(rng, isPast ? ["Gestern", "Letzte Woche"] : ["Heute", "Jetzt"]);
                const pl = pick(rng, PLACES_LIST);
                const ans = isPast ? PRAET_MAP[s.key] : PRAES_MAP[s.key];
                const subjDe = s.key === "Sie" ? "Sie" : s.de;
                const sent = `${mark} ${ans} ${subjDe} ${pl[0]}.`;
                return buildEx(type, `Chia sein: "${mark} ___ ${subjDe} ${pl[0]}."`, null, ans, `Dấu hiệu ${mark} với ${subjDe} → ${ans}.`, { translation: `${markViLabel(mark.toLowerCase())}, ${s.vi} ${pl[1]}.`, audio_text: sent, accepted_answers: [ans] });
            }
            if (mode === "aus") {
                const c = pick(rng, ART_COUNTRIES);
                const art = c.article === "die" ? "der" : "den";
                const short = c.country.replace(/^die\s+/, "");
                const sent = `Sie kommt aus ${art} ${short}.`;
                return buildEx(type, `Điền mạo từ sau aus: "Sie kommt aus ___ ${short}."`, null, art, `${c.country} sau aus dùng ${art} → ${c.aus}.`, { translation: `Cô ấy đến từ ${c.vi}.`, audio_text: sent, accepted_answers: [art] });
            }
            const f = pick(rng, A6_GEO_FACTS.filter(x => x.dirCode !== "C"));
            const d = A5_DIRS.find(x => x.code === f.dirCode);
            if (f.type === "INSIDE") {
                return buildEx(type, `Điền từ còn thiếu: "${f.A} liegt ___ ${d.noun} von ${f.B}."`, null, "im", `${f.A} nằm trong ${f.B} → im ${d.noun}.`, { translation: f.vi, audio_text: f.sentence, accepted_answers: ["im"], fact_id: f.id });
            }
            return buildEx(type, `Điền tính từ chỉ hướng: "${f.A} liegt ___ von ${f.B}."`, null, d.adj, `Hai nơi tách rời → ${d.adj} von ${f.B}.`, { translation: f.vi, audio_text: f.sentence, accepted_answers: [d.adj], fact_id: f.id });
        }

        if (type === "dich_nghia_vd") {
            const n = pick(rng, singNouns);
            const full = `${DEF[n.gender]} ${n.noun}`;
            return buildEx(type, `Dịch sang tiếng Đức (kèm mạo từ): "${n.vi}"`, null, full, `${n.vi} = ${full}.`, { translation: `${n.vi} = ${full}`, audio_text: full, accepted_answers: [full, n.noun] });
        }

        if (type === "dich_nghia_dv") {
            const n = pick(rng, singNouns);
            const full = `${DEF[n.gender]} ${n.noun}`;
            return buildEx(type, `Dịch sang tiếng Việt: "${full}"`, null, n.vi, `${full} nghĩa là ${n.vi}.`, { translation: n.vi, audio_text: full, accepted_answers: [n.vi] });
        }

        if (type === "noi_o") {
            const mode = pick(rng, ["noun", "country", "dir", "sein"]);
            let pairs = [], trans = "", exp = "";
            if (mode === "noun") {
                const picked = sample(rng, singNouns, 4);
                pairs = picked.map(x => ({ left: `${DEF[x.gender]} ${x.noun}`, right: x.vi }));
                trans = picked.map(x => x.vi).join("; ");
                exp = pairs.map(p => `${p.left} ↔ ${p.right}`).join("; ");
            } else if (mode === "country") {
                const picked = sample(rng, SINGLE_LANG, 4);
                pairs = picked.map(c => ({ left: c.country, right: c.language }));
                trans = picked.map(c => c.lang_vi).join("; ");
                exp = pairs.map(p => `${p.left} ↔ ${p.right}`).join("; ");
            } else if (mode === "dir") {
                const picked = sample(rng, A5_DIRS, 4);
                pairs = picked.map(d => ({ left: d.artNoun, right: d.adj }));
                trans = picked.map(d => d.vi).join("; ");
                exp = pairs.map(p => `${p.left} ↔ ${p.right}`).join("; ");
            } else {
                const picked = sample(rng, A4_SEIN_ROWS.slice(0, 6), 4);
                const isPast = rng() > 0.5;
                pairs = picked.map(r => ({ left: r.label, right: isPast ? r.praet : r.praes }));
                trans = pairs.map(p => `${p.left} ${p.right}`).join("; ");
                exp = pairs.map(p => `${p.left} ↔ ${p.right}`).join("; ");
            }
            return buildEx(type, `Nối 4 cặp tương ứng (${pairs.map(p => p.left).join(" | ")}):`, null, exp, `Đáp án đúng: ${exp}`, { noi_o_pairs: pairs, translation: trans });
        }

        if (type === "dien_tao_cau") {
            const n = pick(rng, singNouns);
            const a1 = INDEF[n.gender], a2 = NEG[n.gender];
            const sent = `Ist das ${a1} ${n.noun}? Nein, das ist ${a2} ${n.noun}.`;
            return buildEx(type, `Điền 2 từ: Ist das [1] ${n.noun}? Nein, das ist [2] ${n.noun}.`, null, `${a1} / ${a2}`, `Đáp án đúng là ${a1} / ${a2}.`, { translation: `Đây có phải một ${n.vi} không? Không, đây không phải ${n.vi}.`, audio_text: sent, accepted_answers: [`${a1} / ${a2}`, `${a1}/${a2}`, `${a1} ${a2}`] });
        }

        if (type === "nghe_dien") {
            const f = pick(rng, A6_GEO_FACTS.filter(x => x.dirCode !== "C"));
            const d = A5_DIRS.find(x => x.code === f.dirCode);
            const ans = f.type === "INSIDE" ? d.noun : d.adj;
            const disp = f.type === "INSIDE" ? `${f.A} liegt im ___ von ${f.B}.` : `${f.A} liegt ___ von ${f.B}.`;
            return buildEx(type, `Nghe audio và điền từ còn thiếu: "${disp}"`, null, ans, `Từ còn thiếu trong câu "${f.sentence}" là ${ans}.`, { audio_text: f.sentence, display_sentence: disp, full_sentence: f.sentence, translation: f.vi, accepted_answers: [ans], fact_id: f.id });
        }

        if (type === "dich_cau_vd") {
            const f = pick(rng, A6_GEO_FACTS);
            return buildEx(type, `Dịch sang tiếng Đức: "${f.vi}"`, null, f.sentence, `Câu chuẩn: ${f.sentence}`, { translation: f.vi, audio_text: f.sentence, accepted_answers: [f.sentence], fact_id: f.id });
        }

        if (type === "dich_cau_dv") {
            const f = pick(rng, A6_GEO_FACTS);
            return buildEx(type, `Dịch sang tiếng Việt: "${f.sentence}"`, null, f.vi, `Bản dịch chuẩn: ${f.vi}`, { translation: f.vi, audio_text: f.sentence, accepted_answers: [f.vi], fact_id: f.id });
        }

        if (type === "sap_xep_cau") {
            const f = pick(rng, A6_GEO_FACTS.filter(x => x.dirCode !== "C"));
            const d = A5_DIRS.find(x => x.code === f.dirCode);
            const tokens = f.type === "INSIDE" ? [f.A, "liegt", d.im, `von ${f.B}`] : [f.A, "liegt", d.adj, `von ${f.B}`];
            let shuffled = shuffleArr(rng, tokens);
            if (shuffled.join(" ") === tokens.join(" ")) shuffled = tokens.slice(1).concat(tokens[0]);
            return buildEx(type, `Sắp xếp: [${shuffled.join(" | ")}]`, null, f.sentence, `Động từ ở vị trí 2: ${f.sentence}`, { tokens: shuffled, translation: f.vi, audio_text: f.sentence, accepted_answers: [f.sentence] });
        }

        if (type === "phan_loai_giong") {
            const picked = sample(rng, singNouns, 4);
            const items = picked.map(x => ({ noun: x.noun, article: DEF[x.gender], meaning_vi: x.vi }));
            const ans = items.map(it => it.article).join(", ");
            return buildEx(type, `Xếp 4 danh từ vào đúng mạo từ: ${picked.map(x => x.noun).join(" | ")}`, null, ans, items.map(it => `${it.article} ${it.noun}`).join(", "), { items, translation: picked.map(x => x.vi).join("; "), audio_text: items.map(it => `${it.article} ${it.noun}`).join(", ") });
        }

        if (type === "tim_loi_sai") {
            const f = pick(rng, A6_GEO_FACTS.filter(x => x.dirCode !== "C"));
            const d = A5_DIRS.find(x => x.code === f.dirCode);
            const wrong = f.type === "INSIDE" ? `${f.A} liegt ${d.adj} von ${f.B}.` : `${f.A} liegt ${d.im} von ${f.B}.`;
            return buildEx(type, `Câu sai: "${wrong}" Hãy sửa lại.`, null, f.sentence, `Sửa đúng: ${f.sentence}`, { translation: f.vi, audio_text: f.sentence, accepted_answers: [f.sentence], fact_id: f.id });
        }

        if (type === "dung_sai") {
            const c = pick(rng, SINGLE_LANG.filter(x => x.article === null && x.country !== "Deutschland"));
            const city = pick(rng, ["Berlin", "Köln", "München", "Hamburg"]);
            const person = pick(rng, ["Lan", "Lukas", "Sofia", "Klara"]);
            const passage = `Hallo, ich bin ${person}. Ich komme ${c.aus} und wohne jetzt in ${city}. Meine Muttersprache ist ${c.language}.`;
            const passageVi = `Chào, mình là ${person}. Mình đến từ ${c.vi} và hiện sống ở ${city}. Tiếng mẹ đẻ của mình là ${c.lang_vi}.`;
            const isTrue = rng() > 0.5;
            const stmt = isTrue ? `${person} kommt ${c.aus}.` : `${person} wohnt in Wien.`;
            const stmtVi = isTrue ? `${person} đến từ ${c.vi}.` : `${person} sống ở Wien.`;
            const ans = isTrue ? "Richtig" : "Falsch";
            return buildEx(type, `Đọc đoạn văn và chọn Richtig / Falsch: "${stmt}"`, ["Richtig", "Falsch"], ans, `${ans} — ${passageVi}`, { reading_text: passage, reading_translation_vi: passageVi, translation: stmtVi, audio_text: passage });
        }

        if (type === "hoi_thoai_sap_xep") {
            const c1 = pick(rng, SINGLE_LANG);
            const pl = pick(rng, PLACES_LIST);
            const person = pick(rng, ["Lena", "Tom", "Mai", "Jonas", "Klara", "Lukas"]);
            const lines = [
                { id: 1, speaker: "A", text: `Hallo ${person}! Ist hier frei?` },
                { id: 2, speaker: "B", text: "Ja, bitte. Sagen wir „du“?" },
                { id: 3, speaker: "A", text: `Gern! Ich komme ${c1.aus}.` },
                { id: 4, speaker: "B", text: "Wo warst du gestern?" },
                { id: 5, speaker: "A", text: `Ich war ${pl[0]}.` }
            ];
            const trans = `1. A: Chào ${person}! Ở đây trống không?\n2. B: Vâng, mời bạn. Xưng du nhé?\n3. A: Rất sẵn lòng! Mình từ ${c1.vi}.\n4. B: Hôm qua bạn ở đâu?\n5. A: Mình ở ${pl[1].replace("ở ", "")}.`;
            return buildEx(type, `Sắp xếp hội thoại (với ${person} từ ${c1.vi}, ở ${pl[0]}):`, null, "1, 2, 3, 4, 5", "Thứ tự đúng: 1 → 2 → 3 → 4 → 5.", { lines, correct_order: [1, 2, 3, 4, 5], translation: trans, audio_text: lines.map(l => l.text).join(" ") });
        }

        if (type === "chia_sein_bang") {
            const isPast = rng() > 0.5;
            const tense = isPast ? "Präteritum" : "Präsens";
            const mp = isPast ? PRAET_MAP : PRAES_MAP;
            const pls = sample(rng, PLACES_LIST, 6);
            const mark = isPast ? pick(rng, ["Gestern", "Letzte Woche", "Am Samstag"]) : pick(rng, ["Heute", "Jetzt"]);
            const name3 = pick(rng, ["Tom", "Lan", "Anna", "David", "Lena"]);
            const rows = [
                { pronoun: "ich", label: `${mark} [ich] ___ ${pls[0][0]}`, accepted_answers: [mp.ich] },
                { pronoun: "du", label: `[du] ___ ${pls[1][0]}`, accepted_answers: [mp.du] },
                { pronoun: "er/sie/es", label: `[${name3}] ___ ${pls[2][0]}`, accepted_answers: [mp.er] },
                { pronoun: "wir", label: `[wir] ___ ${pls[3][0]}`, accepted_answers: [mp.wir] },
                { pronoun: "ihr", label: `[ihr] ___ ${pls[4][0]}`, accepted_answers: [mp.ihr] },
                { pronoun: "sie/Sie", label: `[Sie] ___ ${pls[5][0]}`, accepted_answers: [mp.Sie] }
            ];
            const ans = rows.map(r => `${r.pronoun} = ${r.accepted_answers[0]}`).join("; ");
            return buildEx(type, `Điền bảng chia sein ở ${tense} (${mark}, ${name3}, ${pls[0][0]}):`, null, ans, `${tense} của sein: ${rows.map(r => r.accepted_answers[0]).join(", ")}.`, { tense, rows, translation: `Chia động từ sein ở ${tense}.`, audio_text: `${mark} ${mp.ich} ich ${pls[0][0]}.` });
        }

        if (type === "viet_lai_cau_kein") {
            const pair = sample(rng, singNouns, 2);
            const asked = pair[0], real = pair[1];
            const qDe = `Ist das ${INDEF[asked.gender]} ${asked.noun}?`;
            const ans = `Nein, das ist ${NEG[asked.gender]} ${asked.noun}. Das ist ${INDEF[real.gender]} ${real.noun}.`;
            return buildEx(type, `Câu hỏi: "${qDe}" — Vật thật: ${DEF[real.gender]} ${real.noun}. Hãy trả lời phủ định rồi nêu vật đúng.`, null, ans, `Đáp án đúng: ${ans}`, { question_de: qDe, real_object: { noun: `${DEF[real.gender]} ${real.noun}`, emoji: real.emoji, meaning_vi: real.vi }, accepted_answers: [ans], translation: `Không, đây không phải ${asked.vi}. Đây là một ${real.vi}.`, audio_text: ans });
        }

        if (type === "chon_huong_la_ban") {
            const d = pick(rng, A5_DIRS);
            const mode = rng() > 0.5 ? "noun" : "adjective";
            const others = sample(rng, A5_DIRS.filter(x => x.code !== d.code), 3);
            const ans = mode === "noun" ? d.artNoun : d.adj;
            const opts = shuffleArr(rng, [ans, ...others.map(x => mode === "noun" ? x.artNoun : x.adj)]);
            return buildEx(type, `La bàn tô sáng hướng ${d.vi} (${d.code}). Chọn ${mode === "noun" ? "danh từ" : "tính từ"} đúng.`, opts, ans, `Hướng ${d.vi} là ${ans}.`, { direction_code: d.code, mode, translation: `${mode === "noun" ? "Phía" : "Ở phía"} ${d.vi.toLowerCase()}.`, audio_text: ans });
        }

        // chon_cau_dia_ly
        const fact = pick(rng, A6_GEO_FACTS);
        const dists = genGeoDistractors(fact);
        const opts = shuffleArr(rng, [fact.sentence, ...dists]);
        const rel = fact.type === "INSIDE" ? "nằm trong" : "hai nơi tách rời";
        return buildEx("chon_cau_dia_ly", `Bản đồ (A = ${fact.A}, B = ${fact.B}; ${rel}): ${fact.vi} Chọn câu đúng.`, opts, fact.sentence, `Đáp án đúng: ${fact.sentence}`, { fact_id: fact.id, translation: fact.vi, audio_text: fact.sentence });
    }

    function b13_generateRandomSet(fixedExercises, seedInput) {
        const seed = seedInput || (Date.now() % 2147483647);
        const rng = createRng(seed);
        const forbidden = new Set((fixedExercises || []).map(x => normQ(x.question)));
        const used = new Set();
        const result = [];
        let qNum = 1;

        for (const [exType, count] of TYPE_COUNTS) {
            for (let k = 0; k < count; k++) {
                let chosen = null;
                for (let att = 0; att < 25; att++) {
                    const cand = genSingleByType(rng, exType);
                    let key = normQ(cand.question);
                    if (exType === "noi_o" || exType === "hoi_thoai_sap_xep" || exType === "chia_sein_bang") {
                        key = `${exType}::${key}::${normQ(cand.correct_answer)}`;
                    }
                    if (!used.has(key) && !forbidden.has(key)) {
                        chosen = cand;
                        used.add(key);
                        break;
                    }
                }
                if (!chosen) chosen = genSingleByType(rng, exType);
                chosen.question = `Câu ${qNum}: ${chosen.question}`;
                const ed = JSON.parse(chosen.extra_data || "{}");
                ed.seed = seed;
                chosen.extra_data = JSON.stringify(ed);
                result.push(chosen);
                qNum++;
            }
        }
        return { seed, questions: result };
    }

    function b13_generateSingleQuestion(exType, qIndex) {
        const seed = (Date.now() + (qIndex || 0) * 997) % 2147483647;
        const rng = createRng(seed);
        const cand = genSingleByType(rng, exType);
        cand.question = `Câu ${(qIndex || 0) + 1}: ${cand.question}`;
        return cand;
    }

    // Export globals
    global.b13_selectV1Noun = b13_selectV1Noun;
    global.b13_setV2Pair = b13_setV2Pair;
    global.b13_setV2Ask = b13_setV2Ask;
    global.b13_setV2Real = b13_setV2Real;
    global.b13_setV3Tense = b13_setV3Tense;
    global.b13_selectV3Pronoun = b13_selectV3Pronoun;
    global.b13_selectV4Country = b13_selectV4Country;
    global.b13_selectV5Dir = b13_selectV5Dir;
    global.b13_setV5Tab = b13_setV5Tab;
    global.b13_stepV5 = b13_stepV5;
    global.b13_answerV5Check = b13_answerV5Check;
    global.b13_stepV6 = b13_stepV6;
    global.b13_toggleV6Translation = b13_toggleV6Translation;
    global.b13_playV6Sequence = b13_playV6Sequence;
    global.b13_toggleDiagramTheme = b13_toggleDiagramTheme;
    global.b13_speakGerman = b13_speakGerman;
    global.b13_initReviewSvgDiagrams = b13_initReviewSvgDiagrams;
    global.initReviewSvgDiagrams = b13_initReviewSvgDiagrams;
    global.renderB13ExerciseSvg = renderB13ExerciseSvg;
    global.evaluateLesson13DVTranslation = evaluateLesson13DVTranslation;
    global.b13_generateRandomSet = b13_generateRandomSet;
    global.b13_generateSingleQuestion = b13_generateSingleQuestion;
    global.B13_GEO_FACTS = A6_GEO_FACTS;
})(typeof window !== "undefined" ? window : globalThis);
