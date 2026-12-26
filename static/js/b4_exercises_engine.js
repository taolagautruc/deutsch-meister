/* -*- coding: utf-8 -*-
 * Single Source of Truth, Strict German/Vietnamese Grading & Infinite Random Engine (E1-E3)
 * cho Phần Bài tập Bài 4 (A1): "Menschen und Häuser" (125 câu · 16 dạng).
 * Cô lập tuyệt đối: chỉ kích hoạt cho Bài 4 (lesson_id = 18).
 */
(function (global) {
    "use strict";

    const POSSESSIV_NOM = {
        ich: ["mein", "meine", "mein", "meine"],
        du:  ["dein", "deine", "dein", "deine"],
        er:  ["sein", "seine", "sein", "seine"],
        sie: ["ihr",  "ihre",  "ihr",  "ihre"],
        wir: ["unser", "unsere", "unser", "unsere"],
        ihr: ["euer", "eure",  "euer", "eure"],
        Sie: ["Ihr",  "Ihre",  "Ihr",  "Ihre"]
    };

    const POSSESSIV_AKK_MASK = {
        ich: "meinen",
        du:  "deinen",
        er:  "seinen",
        sie: "ihren",
        wir: "unseren",
        ihr: "euren",
        Sie: "Ihren"
    };

    const B4_NOUNS = {
        Garten:      ["der", "Gärten",       "khu vườn",      "house"],
        Balkon:      ["der", "Balkone",      "ban công",      "house"],
        Flur:        ["der", "Flure",        "hành lang",     "house"],
        Keller:      ["der", "Keller",       "tầng hầm",      "house"],
        Wohnung:     ["die", "Wohnungen",    "căn hộ",        "house"],
        "Küche":     ["die", "Küchen",       "phòng bếp",     "house"],
        Garage:      ["die", "Garagen",      "ga-ra",         "house"],
        Terrasse:    ["die", "Terrassen",    "sân hiên",      "house"],
        Toilette:    ["die", "Toiletten",    "nhà vệ sinh",   "house"],
        Haus:        ["das", "Häuser",       "ngôi nhà",      "house"],
        Zimmer:      ["das", "Zimmer",       "căn phòng",     "house"],
        Fenster:     ["das", "Fenster",      "cửa sổ",        "house"],
        Bad:         ["das", "Bäder",        "phòng tắm",     "house"],
        Schrank:     ["der", "Schränke",     "chiếc tủ",      "moebel"],
        "Kühlschrank":["der","Kühlschränke", "tủ lạnh",       "moebel"],
        Tisch:       ["der", "Tische",       "cái bàn",       "moebel"],
        Stuhl:       ["der", "Stühle",       "cái ghế",       "moebel"],
        Fernseher:   ["der", "Fernseher",    "chiếc tivi",    "moebel"],
        Teppich:     ["der", "Teppiche",     "tấm thảm",      "moebel"],
        Spiegel:     ["der", "Spiegel",      "chiếc gương",   "moebel"],
        Lampe:       ["die", "Lampen",       "cây đèn",       "moebel"],
        "Spüle":     ["die", "Spülen",       "bồn rửa bát",   "moebel"],
        Bett:        ["das", "Betten",       "chiếc giường",  "moebel"],
        Regal:       ["das", "Regale",       "cái kệ",        "moebel"],
        "Bücherregal":["das","Bücherregale", "kệ sách",       "moebel"],
        Sofa:        ["das", "Sofas",        "ghế sofa",      "moebel"]
    };

    const B4_EXTRA_NOUNS = {
        Stock:         ["der", "Stockwerke",    "tầng lầu",       "house"],
        Wohnheim:      ["das", "Wohnheime",     "ký túc xá",      "house"],
        Wohnzimmer:    ["das", "Wohnzimmer",    "phòng khách",    "house"],
        Schlafzimmer:  ["das", "Schlafzimmer",  "phòng ngủ",      "house"],
        Badezimmer:    ["das", "Badezimmer",    "phòng tắm",      "house"],
        Arbeitszimmer: ["das", "Arbeitszimmer", "phòng làm việc", "house"],
        Esszimmer:     ["das", "Esszimmer",     "phòng ăn",       "house"],
        Kinderzimmer:  ["das", "Kinderzimmer",  "phòng trẻ em",   "house"]
    };

    const ALL_B4_NOUNS = Object.assign({}, B4_NOUNS, B4_EXTRA_NOUNS);

    const B4_ADJ_VI = {
        hell: "sáng sủa",
        dunkel: "tối tăm",
        "groß": "rộng lớn",
        klein: "nhỏ",
        ruhig: "yên tĩnh",
        leise: "nhỏ tiếng",
        laut: "ồn ào",
        lang: "dài",
        kurz: "ngắn",
        neu: "mới",
        alt: "cũ",
        billig: "rẻ",
        "günstig": "giá phải chăng",
        teuer: "đắt đỏ",
        "schön": "đẹp",
        "hässlich": "xấu xí",
        modern: "hiện đại",
        altmodisch: "lỗi thời",
        "gemütlich": "ấm cúng",
        "ungemütlich": "không ấm cúng"
    };

    const DIST_B4 = [
        ["trac_nghiem", 14],
        ["dien_khuyet", 14],
        ["dich_nghia_vd", 6],
        ["dich_nghia_dv", 6],
        ["noi_o", 6],
        ["dien_tao_cau", 10],
        ["nghe_dien", 10],
        ["dich_cau_vd", 8],
        ["dich_cau_dv", 8],
        ["sap_xep_cau", 8],
        ["phan_loai_giong", 5],
        ["tim_loi_sai", 8],
        ["dung_sai", 6],
        ["hoi_thoai_sap_xep", 4],
        ["phan_loai_cach", 6],
        ["viet_lai_cau", 6]
    ];

    function indefArt(art, cMode) {
        if (art === "der") return cMode === "Nom" ? "ein" : "einen";
        if (art === "die") return "eine";
        return "ein";
    }

    function defArt(art, cMode) {
        if (art === "der") return cMode === "Nom" ? "der" : "den";
        return art;
    }

    function keinArt(art, cMode) {
        if (art === "die") return "keine";
        if (art === "der") return cMode === "Nom" ? "kein" : "keinen";
        return "kein";
    }

    function possessivForm(person, art, cMode) {
        const nom = POSSESSIV_NOM[person];
        if (art === "die") return nom[1];
        if (art === "das") return nom[2];
        return cMode === "Nom" ? nom[0] : POSSESSIV_AKK_MASK[person];
    }

    function pronounForArt(art) {
        if (art === "der") return "Er";
        if (art === "die") return "Sie";
        return "Es";
    }

    // -------------------------------------------------------------------------
    // CHẤM ĐIỂM TIẾNG ĐỨC BÀI 4: NFC, BỎ DẤU CÂU & DẤU NGOẶC KÉP,
    // KHÔNG PHÂN BIỆT HOA/THƯỜNG, TƯƠNG ĐƯƠNG SỐ = CHỮ (2=zwei, 5=fünf...),
    // NHƯNG VẪN KIỂM TRA CHẶT UMLAUT (ä, ö, ü) VÀ ß
    // -------------------------------------------------------------------------
    const B4_NUM_WORDS_DE = {
        "0": "null", "1": "eins", "2": "zwei", "3": "drei", "4": "vier",
        "5": "fünf", "6": "sechs", "7": "sieben", "8": "acht", "9": "neun",
        "10": "zehn", "11": "elf", "12": "zwölf", "13": "dreizehn", "14": "vierzehn",
        "15": "fünfzehn", "16": "sechzehn", "17": "siebzehn", "18": "achtzehn",
        "19": "neunzehn", "20": "zwanzig"
    };

    function b4NormalizeGermanNumToken(tok) {
        const s = String(tok || "").trim().toLowerCase();
        return Object.prototype.hasOwnProperty.call(B4_NUM_WORDS_DE, s) ? B4_NUM_WORDS_DE[s] : s;
    }

    function cleanGermanStrict(str) {
        return String(str || "")
            .normalize("NFC")
            .replace(/\s+([.,!?;:])/g, "$1")
            .toLowerCase()
            .replace(/[.,!?;:"'„“”‚‘«»`´()\[\]–—]+/g, " ")
            .replace(/(?<![\p{L}\p{N}])([0-9]|1[0-9]|20)(?![\p{L}\p{N}])/gu, (_, d) => B4_NUM_WORDS_DE[d] || d)
            .replace(/\s+/g, " ")
            .trim();
    }

    function foldGermanLoose(str) {
        return cleanGermanStrict(str)
            .replace(/ä/g, "ae")
            .replace(/ö/g, "oe")
            .replace(/ü/g, "ue")
            .replace(/ß/g, "ss");
    }

    function stripUmlautPlain(str) {
        return cleanGermanStrict(str)
            .replace(/ä/g, "a")
            .replace(/ö/g, "o")
            .replace(/ü/g, "u")
            .replace(/ß/g, "s");
    }

    function b4CheckStrictGerman(userAns, candAns) {
        if (userAns === undefined || userAns === null || candAns === undefined || candAns === null) return false;
        const u = cleanGermanStrict(userAns);
        const c = cleanGermanStrict(candAns);
        return Boolean(u) && u === c;
    }

    function b4DetectUmlautEszettMismatch(userAns, candidates) {
        if (!userAns || !Array.isArray(candidates)) return null;
        const uFold = foldGermanLoose(userAns);
        const uPlain = stripUmlautPlain(userAns);
        for (let i = 0; i < candidates.length; i++) {
            const cand = candidates[i];
            if (!cand || !/[äöüßÄÖÜ]/.test(cand)) continue;
            if (!b4CheckStrictGerman(userAns, cand) && (uFold === foldGermanLoose(cand) || uPlain === stripUmlautPlain(cand))) {
                return 'Chú ý chính tả tiếng Đức: vui lòng viết đúng dấu biến âm Umlaut (ä, ö, ü) hoặc chữ ß (bạn có thể bấm thanh phím ảo phía trên ô nhập).';
            }
        }
        return null;
    }

    // -------------------------------------------------------------------------
    // CHẤM DỊCH ĐỨC → VIỆT LINH HOẠT CHO BÀI 4 (Câu 35–40 & Câu 75–82)
    // - Chuẩn hóa NFC, bỏ qua dấu câu/ngoặc kép, chuẩn hóa 2 kiểu đặt dấu (hòa/hoà...)
    //   và tương đương i/y (ký/kí, kỹ/kĩ, lý/lí...)
    // -------------------------------------------------------------------------
    function replaceViPhrase(text, pattern, replacement) {
        const re = new RegExp(`(?<![\\p{L}\\p{N}])(?:${pattern})(?![\\p{L}\\p{N}])`, "giu");
        return text.replace(re, replacement);
    }

    function normalizeViToneAndIY(str) {
        let s = String(str || "").normalize("NFC").toLowerCase();
        // 1. Chuẩn hóa 2 kiểu đặt dấu thanh điệu tiếng Việt (kiểu cũ òa/óe/úy ↔ kiểu mới oà/oé/uý)
        const tonePairs = [
            ["òa", "oà"], ["óa", "oá"], ["ỏa", "oả"], ["õa", "oã"], ["ọa", "oạ"],
            ["òe", "oè"], ["óe", "oé"], ["ỏe", "oẻ"], ["õe", "oẽ"], ["ọe", "oẹ"],
            ["qùy", "quỳ"], ["qúy", "quý"], ["qủy", "quỷ"], ["qũy", "quỹ"], ["qụy", "quỵ"]
        ];
        for (let i = 0; i < tonePairs.length; i++) {
            s = s.split(tonePairs[i][0]).join(tonePairs[i][1]);
        }
        // Với uy không đi sau q (tùy/tuỳ, thúy/thuý, ủy/uỷ, lũy/luỹ, tụy/tuỵ)
        s = s
            .replace(/(^|[^q])ùy/gu, "$1uỳ")
            .replace(/(^|[^q])úy/gu, "$1uý")
            .replace(/(^|[^q])ủy/gu, "$1uỷ")
            .replace(/(^|[^q])ũy/gu, "$1uỹ")
            .replace(/(^|[^q])ụy/gu, "$1uỵ");

        // 2. Chuẩn hóa tương đương i/y ở âm tiết mở (ký↔kí, kỹ↔kĩ, lý↔lí, mỹ↔mĩ, sỹ↔sĩ, tỷ↔tỉ, quý↔quí, hy↔hi...)
        const yToI = { "y": "i", "ỳ": "ì", "ý": "í", "ỷ": "ỉ", "ỹ": "ĩ", "ỵ": "ị" };
        s = s.replace(
            /(?<![\p{L}\p{N}])(k|l|m|h|s|t|v|d|b|qu)([yỳýỷỹỵ])(?![\p{L}\p{N}])/giu,
            (_, cons, vowel) => cons.toLowerCase() + (yToI[vowel.toLowerCase()] || vowel)
        );
        return s;
    }

    function cleanViBasicB4(str) {
        let s = String(str || "").normalize("NFC").toLowerCase();
        s = s.replace(/\s+([.,!?;:])/g, "$1");
        s = s.replace(/ga\s*-\s*ra/gi, "gara");
        s = s.replace(/sô\s*-\s*pha/gi, "sô pha");
        s = s.replace(/[.,!?;:"'„“”‚‘«»`´()\[\]–—/]+/g, " ");
        s = s.replace(/-/g, " ");
        s = normalizeViToneAndIY(s);
        s = s.replace(/\s+/g, " ").trim();
        return s;
    }

    // BNF Regex chuẩn hóa theo Mục 6 (đã qua cleanViBasicB4 nên y→i: kí, kĩ, lí)
    const B4_FIXED_DV_PATTERNS = [
        // Câu 35: das Wohnheim -> {ký túc xá|khu ký túc xá|ký túc|KTX} (+ sinh viên / nhà nội trú sinh viên)
        {
            deKey: "das wohnheim",
            re: /^(?:(?:khu\s+)?(?:kí túc(?:\s+xá)?|ktx)(?:\s+sinh viên)?|nhà nội trú(?:\s+sinh viên)?)$/u
        },
        // Câu 36: der Teppich -> [{tấm|cái|chiếc}] thảm | thảm trải sàn
        {
            deKey: "der teppich",
            re: /^(?:(?:(?:tấm|cái|chiếc)\s+)?thảm(?:\s+trải sàn)?)$/u
        },
        // Câu 37: das Bücherregal -> [cái|chiếc] {kệ|giá|tủ} [để|đựng] sách
        {
            deKey: "das bücherregal",
            re: /^(?:(?:cái|chiếc)\s+)?(?:kệ|giá|tủ)(?:\s+(?:để|đựng))?\s+sách$/u
        },
        // Câu 38: die Möbel -> {đồ nội thất|nội thất|đồ đạc [trong nhà]}
        {
            deKey: "die möbel",
            re: /^(?:(?:đồ\s+)?nội thất|đồ đạc(?:\s+trong nhà)?)$/u
        },
        // Câu 39: altmodisch -> {lỗi thời|lỗi mốt|kiểu cũ|cổ lỗ|cũ kỹ|lạc hậu}
        {
            deKey: "altmodisch",
            re: /^(?:lỗi thời|lỗi mốt|kiểu cũ|cổ lỗ|cũ kĩ|lạc hậu)$/u
        },
        // Câu 40: günstig -> {giá phải chăng|phải chăng|hợp lý|giá hợp lý|rẻ|giá rẻ|giá tốt|giá cả phải chăng|vừa túi tiền}
        {
            deKey: "günstig",
            re: /^(?:(?:có\s+)?(?:giá(?:\s+cả)?\s+)?(?:phải chăng|hợp lí)|(?:có\s+)?giá\s+(?:rẻ|tốt)|rẻ|vừa túi tiền)$/u
        },
        // Câu 75: Wir haben auch einen Garten. Ich finde den Garten sehr schön.
        {
            deKey: "wir haben auch einen garten",
            re: /^(?:chúng tôi|chúng mình|chúng ta|bọn mình|tụi mình)\s+cũng\s+có\s+(?:(?:1|một)\s+)?(?:(?:khu|cái|mảnh)\s+)?vườn\s+(?:tôi|mình)\s+(?:cảm\s+)?thấy\s+(?:(?:(?:khu|cái|mảnh)\s+)?vườn(?:\s+(?:đó|ấy|này))?|nó)\s+rất\s+đẹp$/u
        },
        // Câu 76: Das Wohnzimmer ist groß, aber ich finde die Küche zu klein.
        {
            deKey: "das wohnzimmer ist groß",
            re: /^(?:(?:cái|căn)\s+)?phòng khách(?:\s+thì)?\s+(?:rộng(?:\s+lớn)?|lớn|to(?:\s+lớn)?)\s+(?:nhưng|mà)\s+(?:tôi|mình)\s+(?:cảm\s+)?thấy\s+(?:(?:căn\s+)?(?:phòng\s+|nhà\s+)?bếp)(?:\s+thì)?\s+(?:quá\s+(?:nhỏ|chật|bé|hẹp)|(?:nhỏ|chật|bé|hẹp)\s+quá)$/u
        },
        // Câu 77: David wohnt im Studentenwohnheim. Sein Zimmer ist klein, aber ruhig.
        {
            deKey: "david wohnt im studentenwohnheim",
            re: /^david\s+(?:sống\s+(?:ở|tại|trong)|ở(?:\s+trong|\s+tại)?)\s+(?:khu\s+)?(?:kí túc(?:\s+xá)?|ktx)(?:\s+sinh viên)?\s+(?:căn\s+)?phòng(?:\s+của)?\s+(?:anh ấy|cậu ấy|bạn ấy)(?:\s+thì)?\s+(?:nhỏ|bé|hẹp)\s+(?:nhưng|mà)\s+(?:yên tĩnh|yên ắng)$/u
        },
        // Câu 78: Die Wohnung liegt im ersten Stock und hat keine Garage.
        {
            deKey: "die wohnung liegt im ersten stock",
            re: /^(?:căn\s+)?hộ\s+(?:nằm\s+(?:ở|tại)|ở)\s+(?:lầu\s+(?:1|một)|tầng\s+(?:2|hai))(?:\s+(?:miền bắc gọi là\s+)?tầng\s+(?:2|hai))?\s+và\s+không\s+có\s+(?:gara|ga ra|nhà để xe|nhà xe)$/u
        },
        // Câu 79: Ich finde das Sofa ein bisschen altmodisch und zu teuer.
        {
            deKey: "ich finde das sofa ein bisschen altmodisch",
            re: /^(?:tôi|mình)\s+(?:cảm\s+)?thấy\s+(?:(?:chiếc|cái|bộ)\s+)?(?:ghế\s+)?(?:sofa|sô pha)(?:\s+(?:đó|ấy|này))?(?:\s+thì)?\s+(?:(?:có\s+)?(?:hơi|một chút|1 chút)\s+(?:lỗi thời|lỗi mốt|kiểu cũ|cũ kĩ|cổ lỗ|lạc hậu)|(?:lỗi thời|lỗi mốt|kiểu cũ|cũ kĩ|cổ lỗ|lạc hậu)\s+(?:một chút|1 chút))\s+và\s+(?:quá\s+(?:đắt(?:\s+đỏ)?|mắc)|(?:đắt(?:\s+đỏ)?|mắc)\s+quá)$/u
        },
        // Câu 80: Die Straße ist sehr laut, aber unser Haus ist ruhig und gemütlich.
        {
            deKey: "die straße ist sehr laut",
            re: /^(?:con đường|đường|con phố|đường phố)(?:\s+thì)?\s+rất\s+(?:ồn ào|ồn)\s+(?:nhưng|mà)\s+(?:(?:ngôi|căn)\s+)?nhà(?:\s+của)?\s+(?:chúng tôi|chúng mình|chúng ta|bọn mình|tụi mình)(?:\s+thì)?\s+(?:yên tĩnh|yên ắng)\s+và\s+ấm cúng$/u
        },
        // Câu 81: Die Möbel sind neu und günstig.
        {
            deKey: "die möbel sind neu und günstig",
            re: /^(?:(?:đồ\s+)?nội thất|đồ đạc(?:\s+trong nhà)?)(?:\s+thì)?(?:\s+(?:còn|đều))?\s+mới\s+và(?:\s+có)?\s+(?:(?:giá(?:\s+cả)?\s+)?(?:phải chăng|hợp lí)|giá\s+(?:rẻ|tốt)|rẻ|vừa túi tiền)$/u
        },
        // Câu 82: Wir essen im Esszimmer und sitzen auf der Terrasse.
        {
            deKey: "wir essen im esszimmer",
            re: /^(?:chúng tôi|chúng mình|chúng ta|bọn mình|tụi mình)\s+(?:ăn(?:\s+cơm)?|dùng bữa)\s+(?:ở\s+trong|trong|ở)\s+phòng ăn\s+và\s+ngồi\s+(?:ở\s+trên|ở\s+ngoài|trên|ở|ngoài)\s+(?:sân hiên|hiên nhà|hiên)$/u
        }
    ];

    function normViB4(str) {
        let s = cleanViBasicB4(str);

        // Cụm từ ghép (thực hiện TRƯỚC khi chuẩn hóa từ đơn như "nhà")
        s = replaceViPhrase(s, "khu kí túc xá|kí túc xá|kí túc|ktx", "kí túc xá");
        s = replaceViPhrase(s, "nhà để xe|nhà xe|ga ra|gara", "gara");
        s = replaceViPhrase(s, "nhà vệ sinh|phòng vệ sinh|toilet", "nhà vệ sinh");
        s = replaceViPhrase(s, "nhà bếp|phòng bếp|căn bếp|bếp", "phòng bếp");
        s = replaceViPhrase(s, "bộ ghế sô pha|bộ ghế sofa|ghế sô pha|sô pha|ghế sofa|sofa", "sofa");
        s = replaceViPhrase(s, "giá để sách|kệ để sách|giá sách|tủ sách|kệ sách", "kệ sách");
        s = replaceViPhrase(s, "sân hiên|hiên nhà|hiên", "sân hiên");
        s = replaceViPhrase(s, "thảm trải sàn|cái thảm|chiếc thảm|tấm thảm|thảm", "tấm thảm");
        s = replaceViPhrase(s, "đồ nội thất|đồ đạc trong nhà|đồ đạc|nội thất", "đồ nội thất");

        // Đại từ
        s = replaceViPhrase(s, "chúng mình|chúng ta|bọn mình|tụi mình|nhà mình", "chúng tôi");
        s = replaceViPhrase(s, "mình|tớ", "tôi");
        s = replaceViPhrase(s, "cậu ấy|bạn ấy|anh ta|ông ấy", "anh ấy");
        s = replaceViPhrase(s, "cảm thấy|thấy", "thấy");
        s = replaceViPhrase(s, "nhưng|mà", "nhưng");

        // Động từ, giới từ & cụm giá cả / tính từ đồng nghĩa
        s = replaceViPhrase(s, "lỗi mốt|kiểu cũ|cũ kĩ|cổ lỗ|lạc hậu|lỗi thời", "lỗi thời");
        s = replaceViPhrase(s, "có giá cả phải chăng|có giá phải chăng|có giá hợp lí|có giá rẻ|có giá tốt|giá cả phải chăng|giá phải chăng|giá hợp lí|hợp lí|phải chăng|giá rẻ|giá tốt|vừa túi tiền|rẻ", "giá phải chăng");
        s = replaceViPhrase(s, "quá đắt đỏ|đắt đỏ quá|quá đắt|đắt quá|quá mắc|mắc quá", "quá đắt");
        s = replaceViPhrase(s, "đắt đỏ|đắt|mắc", "đắt");
        s = replaceViPhrase(s, "quá nhỏ|nhỏ quá|quá chật|chật quá", "quá nhỏ");
        s = replaceViPhrase(s, "rộng lớn|to lớn|rộng|to|lớn", "rộng");
        s = replaceViPhrase(s, "nhỏ nhắn|nhỏ|bé|hẹp", "nhỏ");
        s = replaceViPhrase(s, "ồn ào|ồn|ầm ĩ", "ồn ào");
        s = replaceViPhrase(s, "yên tĩnh|yên ắng", "yên tĩnh");
        s = replaceViPhrase(s, "sáng sủa|sáng", "sáng");
        s = replaceViPhrase(s, "tối tăm|tối", "tối");
        s = replaceViPhrase(s, "miền bắc gọi là tầng 2|miền bắc gọi là tầng hai", " ");
        s = replaceViPhrase(s, "lầu một|lầu 1|tầng hai|tầng 2", "lầu 1");
        s = replaceViPhrase(s, "1|một", "một");
        s = replaceViPhrase(s, "2|hai", "hai");
        s = replaceViPhrase(s, "3|ba", "ba");
        s = replaceViPhrase(s, "4|bốn", "bốn");
        s = replaceViPhrase(s, "5|năm", "năm");
        s = replaceViPhrase(s, "ăn cơm|dùng bữa|ăn", "ăn");
        s = replaceViPhrase(s, "ở trong|trong|ở", "ở");
        s = replaceViPhrase(s, "ở ngoài|ngoài|ở trên|trên", "trên");
        s = replaceViPhrase(s, "ở phía dưới|phía dưới|bên dưới", "phía dưới");
        s = replaceViPhrase(s, "ở phía trên|phía trên|bên trên", "phía trên");
        s = replaceViPhrase(s, "căn nhà|ngôi nhà|nhà", "nhà");
        s = replaceViPhrase(s, "con phố|đường phố|con đường|đường", "con đường");
        s = replaceViPhrase(s, "có hơi|một chút|hơi", "hơi");
        s = replaceViPhrase(s, "một chiếc|một cái|một cây|một tấm|một khu|một mảnh|một bộ|một căn|một ngôi|một", " ");
        s = replaceViPhrase(s, "thì|là|còn|đều|chiếc|cái|cây|tấm|khu|mảnh|bộ|căn|ngôi|đó|ấy|này", " ");
        s = replaceViPhrase(s, "ở sân hiên|trên sân hiên", "trên sân hiên");
        s = replaceViPhrase(s, "ở phòng ăn|trong phòng ăn", "ở phòng ăn");
        s = s.replace(/\s+/g, " ").trim();
        return s;
    }

    function evaluateLesson4DVTranslation(userAns, ex) {
        if (!userAns || !ex) return false;
        const uBasic = cleanViBasicB4(userAns);
        if (!uBasic) return false;

        let extra = {};
        try {
            extra = typeof ex.extra_data === "string" ? JSON.parse(ex.extra_data) : (ex.extra_data || {});
        } catch (e) {}

        const qSource = String((extra && extra.audio_text) || ex.question || "").normalize("NFC").toLowerCase();
        for (let k = 0; k < B4_FIXED_DV_PATTERNS.length; k++) {
            const rule = B4_FIXED_DV_PATTERNS[k];
            if (qSource.indexOf(rule.deKey) !== -1) {
                if (rule.re.test(uBasic)) return true;
            }
        }

        // Chặn các bẫy sai nghĩa đặc thù của Bài 4 (Câu 76 phòng ở, Câu 78 tầng 1, Câu 79 hiện đại)
        if (qSource.indexOf("das wohnzimmer ist groß") !== -1 && !/phòng khách/u.test(uBasic)) {
            return false;
        }
        if (qSource.indexOf("die wohnung liegt im ersten stock") !== -1 && /tầng\s+(?:1|một)(?![0-9])/u.test(uBasic)) {
            return false;
        }

        const u = normViB4(userAns);
        if (!u) return false;
        const pool = [ex.correct_answer].concat(Array.isArray(extra.accepted_answers) ? extra.accepted_answers : []);
        for (let i = 0; i < pool.length; i++) {
            const cand = pool[i];
            if (!cand) continue;
            const parts = String(cand).split(/\s*\/\s*/);
            for (let j = 0; j < parts.length; j++) {
                const cNorm = normViB4(parts[j]);
                if (cNorm && u === cNorm) return true;
            }
        }
        return false;
    }

    // -------------------------------------------------------------------------
    // JS RANDOM ENGINE (b4_generateRandomSet / b4_generateSingleQuestion)
    // -------------------------------------------------------------------------
    function makeRng(seed) {
        let s = (Number(seed) || 1) % 2147483647;
        if (s <= 0) s += 2147483646;
        return function () {
            s = (s * 16807) % 2147483647;
            return (s - 1) / 2147483646;
        };
    }

    function shuffleWith(rng, arr) {
        const copy = arr.slice();
        for (let i = copy.length - 1; i > 0; i--) {
            const j = Math.floor(rng() * (i + 1));
            const t = copy[i];
            copy[i] = copy[j];
            copy[j] = t;
        }
        return copy;
    }

    function normKey(s) {
        return String(s || "")
            .toLowerCase()
            .replace(/^câu\s+\d+\s*:\s*/i, "")
            .replace(/ä/g, "ae").replace(/ö/g, "oe").replace(/ü/g, "ue").replace(/ß/g, "ss")
            .replace(/[„“"'‚‘*`.,!?;:\[\]\-\s]+/g, " ")
            .trim();
    }

    const JS_PASSAGES_B4 = [
        {
            title: "Haus in Hamburg",
            de: "Hallo Markus, wir wohnen jetzt in Hamburg. Unser Haus ist neu und modern. Es hat vier Zimmer, eine Küche und ein Bad. Unten gibt es eine Terrasse und einen Garten, aber leider keinen Keller. Mein Arbeitszimmer ist sehr ruhig und hell. Viele Grüße, Thomas",
            vi: "Chào Markus, bây giờ chúng mình sống ở Hamburg. Ngôi nhà của chúng mình mới và hiện đại. Nó có bốn phòng, một phòng bếp và một phòng tắm. Ở phía dưới có một sân hiên và một khu vườn, nhưng tiếc là không có tầng hầm. Phòng làm việc của mình rất yên tĩnh và sáng sủa. Thân ái, Thomas",
            stmts: [
                ["Das Haus von Thomas in Hamburg ist neu und modern.", "Richtig", "Ngôi nhà của Thomas ở Hamburg mới và hiện đại.", "`Richtig` — đoạn văn ghi `Unser Haus ist neu und modern`."],
                ["Unten hat das Haus einen großen Keller.", "Falsch", "Ở phía dưới ngôi nhà có một tầng hầm rộng.", "`Falsch` — đoạn văn ghi rõ `leider keinen Keller`."],
                ["Sein Arbeitszimmer ist ruhig und hell.", "Richtig", "Phòng làm việc của anh ấy yên tĩnh và sáng sủa.", "`Richtig` — trùng khớp với `Mein Arbeitszimmer ist sehr ruhig und hell`."]
            ]
        },
        {
            title: "Wohnung in Köln",
            de: "Sabine und Max mieten eine Wohnung in Köln. Ihre Wohnung hat ein Wohnzimmer, ein Schlafzimmer und ein Kinderzimmer. Im Wohnzimmer gibt es ein Sofa, einen Teppich und einen Fernseher. Die Straße draußen ist ein bisschen laut, aber die Wohnung ist sehr günstig.",
            vi: "Sabine và Max thuê một căn hộ ở Köln. Căn hộ của họ có một phòng khách, một phòng ngủ và một phòng trẻ em. Trong phòng khách có một ghế sofa, một tấm thảm và một chiếc tivi. Con đường bên ngoài hơi ồn một chút, nhưng căn hộ có giá rất phải chăng.",
            stmts: [
                ["Sabine und Max haben eine Wohnung mit Kinderzimmer.", "Richtig", "Sabine và Max có một căn hộ kèm phòng trẻ em.", "`Richtig` — đoạn văn nêu `ein Wohnzimmer, ein Schlafzimmer und ein Kinderzimmer`."],
                ["Im Wohnzimmer gibt es keinen Fernseher.", "Falsch", "Trong phòng khách không có tivi.", "`Falsch` — đoạn văn viết `ein Sofa, einen Teppich und einen Fernseher`."],
                ["Die Wohnung in Köln ist zu teuer.", "Falsch", "Căn hộ ở Köln quá đắt.", "`Falsch` — đoạn văn viết `die Wohnung ist sehr günstig`."]
            ]
        },
        {
            title: "Studentenwohnheim in Wien",
            de: "Lukas studiert in Wien und wohnt im Wohnheim. Sein Zimmer ist klein, aber gemütlich und billig. Das Zimmer hat ein Bett, einen Tisch, einen Stuhl und ein Bücherregal. Einen Balkon hat sein Zimmer leider nicht, aber das Fenster ist groß und hell.",
            vi: "Lukas học đại học ở Viên và sống trong ký túc xá. Phòng của cậu ấy nhỏ, nhưng ấm cúng và rẻ. Căn phòng có một chiếc giường, một cái bàn, một cái ghế và một kệ sách. Tiếc là phòng cậu ấy không có ban công, nhưng cửa sổ thì rộng và sáng.",
            stmts: [
                ["Lukas wohnt in einem großen Haus in Wien.", "Falsch", "Lukas sống trong một ngôi nhà lớn ở Viên.", "`Falsch` — đoạn văn viết `wohnt im Wohnheim` và `Sein Zimmer ist klein`."],
                ["Sein Zimmer hat ein Bett und ein Bücherregal.", "Richtig", "Phòng của cậu ấy có một chiếc giường và một kệ sách.", "`Richtig` — khớp với `ein Bett, einen Tisch, einen Stuhl und ein Bücherregal`."],
                ["Das Zimmer von Lukas hat einen Balkon.", "Falsch", "Phòng của Lukas có một ban công.", "`Falsch` — đoạn văn ghi `Einen Balkon hat sein Zimmer leider nicht`."]
            ]
        }
    ];

    const JS_DIALOGUES_B4 = [
        {
            situation: "hỏi thăm phòng ký túc xá mới của David",
            lines: [
                ["A", "Hallo David! Wohnst du jetzt im Wohnheim?", "Chào David! Bây giờ bạn sống ở ký túc xá à?"],
                ["B", "Ja, mein Zimmer liegt oben. Es ist klein, aber sehr ruhig.", "Ừ, phòng mình nằm ở tầng trên. Nó nhỏ nhưng rất yên tĩnh."],
                ["A", "Hat dein Zimmer schon Möbel?", "Phòng của bạn đã có đồ nội thất chưa?"],
                ["B", "Ja, es gibt ein Bett, einen Schrank und einen Tisch.", "Có rồi, có một chiếc giường, một chiếc tủ và một cái bàn."]
            ],
            explanation: "Hỏi nơi ở ký túc xá → mô tả phòng nhỏ nhưng yên tĩnh → hỏi đồ nội thất → liệt kê giường, tủ, bàn."
        },
        {
            situation: "chọn mua ghế sofa và tấm thảm ở cửa hàng nội thất",
            lines: [
                ["A", "Schau mal, Lisa! Wie findest du das Sofa dort?", "Nhìn kìa Lisa! Bạn thấy chiếc ghế sofa đằng kia thế nào?"],
                ["B", "Ich finde das Sofa zu teuer und ein bisschen altmodisch.", "Mình thấy chiếc sofa đó quá đắt và hơi lỗi thời."],
                ["A", "Stimmt. Und wie findest du den Teppich hier?", "Đúng vậy. Thế bạn thấy tấm thảm ở đây thế nào?"],
                ["B", "Der Teppich ist modern und günstig. Wir kaufen den Teppich!", "Tấm thảm này hiện đại và giá phải chăng. Chúng mình mua tấm thảm này đi!"]
            ],
            explanation: "Hỏi nhận xét ghế sofa → chê đắt và lỗi thời → hỏi sang tấm thảm → khen hiện đại, phải chăng và chốt mua."
        },
        {
            situation: "khách hỏi thuê căn hộ có ga-ra và phòng tắm sáng sủa",
            lines: [
                ["A", "Guten Tag, Herr Klein! Hat Ihre Wohnung hier eine Garage?", "Xin chào ông Klein! Căn hộ của ông ở đây có ga-ra không?"],
                ["B", "Nein, sie hat leider keine Garage, aber unten gibt es einen Keller.", "Không, tiếc là không có ga-ra, nhưng phía dưới có một tầng hầm."],
                ["A", "Und wie ist das Badezimmer? Hat es ein Fenster?", "Thế còn phòng tắm thì sao? Nó có cửa sổ không?"],
                ["B", "Ja, das Badezimmer hat ein Fenster und einen Spiegel. Es ist sehr hell!", "Có, phòng tắm có một cửa sổ và một chiếc gương. Nó rất sáng sủa!"]
            ],
            explanation: "Hỏi ga-ra → báo không có ga-ra nhưng có tầng hầm → hỏi cửa sổ phòng tắm → xác nhận có cửa sổ và gương rất sáng."
        },
        {
            situation: "hai vợ chồng bàn mua tủ lạnh và đèn cho bếp mới",
            lines: [
                ["A", "Unsere Küche ist fertig, aber wir brauchen noch einen Kühlschrank.", "Phòng bếp của chúng mình xong rồi, nhưng chúng mình vẫn cần một chiếc tủ lạnh."],
                ["B", "Ja, und die Küche ist abends zu dunkel. Wir brauchen auch eine Lampe.", "Ừ, và buổi tối bếp tối quá. Chúng mình cũng cần một cây đèn nữa."],
                ["A", "Wie findest du den Kühlschrank hier? Er ist groß und modern.", "Em thấy chiếc tủ lạnh này thế nào? Nó rộng và hiện đại đấy."],
                ["B", "Super, und er ist nicht teuer! Wir nehmen den Kühlschrank und die Lampe.", "Tuyệt quá, mà nó lại không đắt! Chúng mình lấy chiếc tủ lạnh và cây đèn này nhé."]
            ],
            explanation: "Nêu thiếu tủ lạnh → bổ sung thiếu đèn vì bếp tối → giới thiệu mẫu tủ lạnh → khen giá tốt và chốt lấy cả hai."
        },
        {
            situation: "hỏi thăm sân hiên và đồ nội thất mới của hàng xóm",
            lines: [
                ["A", "Hallo Maria, hallo Lukas! Ist das euer Garten?", "Chào Maria, chào Lukas! Đó là khu vườn của hai bạn à?"],
                ["B", "Ja, das ist unser Garten, und dort oben ist unser Balkon.", "Đúng rồi, đó là vườn của tụi mình, còn phía trên kia là ban công của tụi mình."],
                ["A", "Eure Terrasse ist auch toll! Sind die Stühle dort neu?", "Sân hiên của hai bạn cũng tuyệt thật! Mấy chiếc ghế đằng kia là mới à?"],
                ["B", "Ja, die Möbel sind ganz neu und sehr gemütlich!", "Ừ, đồ nội thất hoàn toàn mới và rất thoải mái!"]
            ],
            explanation: "Hỏi khu vườn → xác nhận vườn và ban công → khen sân hiên và hỏi ghế → xác nhận nội thất mới."
        }
    ];

    function fmtTrViDe(viSent, deSent) {
        let v = String(viSent || "").trim();
        if (v && !/[.!?]$/.test(v)) v += ".";
        return `${v} (${String(deSent || "").trim()})`;
    }

    function b4_generateRandomSet(baseExercises, customSeed) {
        const seed = customSeed || (Math.floor(Date.now() % 1000000) + 29);
        const rng = makeRng(seed);
        const forbidden = new Set();
        (baseExercises || []).forEach(ex => {
            if (ex && ex.question && ex.correct_answer) {
                forbidden.add(normKey(ex.question) + "||" + normKey(ex.correct_answer));
            }
        });

        const used = new Set();
        const buckets = {};
        DIST_B4.forEach(([t]) => { buckets[t] = []; });

        function pushQ(type, body, options, ans, exp, extra, xp) {
            const key = normKey(body) + "||" + normKey(ans);
            if (forbidden.has(key) || used.has(key)) return false;
            used.add(key);
            const opts = Array.isArray(options) ? (type === "dung_sai" ? options.slice() : shuffleWith(rng, options)) : null;
            const extCopy = Object.assign({}, extra || {});
            if (opts) {
                const cIdx = opts.indexOf(ans);
                if (cIdx !== -1) extCopy.correct_option_index = cIdx;
            }
            buckets[type].push({
                lesson_id: 18,
                exercise_type: type,
                question_body: body,
                options: opts,
                correct_answer: ans,
                explanation: exp,
                exp_reward: xp || 15,
                extra_data: extCopy
            });
            return true;
        }

        const nounKeys = shuffleWith(rng, Object.keys(B4_NOUNS));
        const mascNouns = nounKeys.filter(n => B4_NOUNS[n][0] === "der");
        const neutNouns = nounKeys.filter(n => B4_NOUNS[n][0] === "das");

        // 1. trac_nghiem (14)
        const mcFrames = [
            ["Nom", "Hier steht ___ {n}.", "Ở đây có đặt một {vi}.", "Động từ `steht` đi với Cách 1 (Nominativ)"],
            ["Nom", "Schau mal, ist das ___ {n}?", "Nhìn kìa, đó có phải là một {vi} không?", "Sau `sein` (`ist`) luôn là Cách 1 (Nominativ)"],
            ["Akk", "Unten gibt es ___ {n}.", "Ở phía dưới có một {vi}.", "Cấu trúc `es gibt` luôn đi với Cách 4 (Akkusativ)"],
            ["Akk", "Für die Wohnung brauchen wir ___ {n}.", "Cho căn hộ, chúng tôi cần một {vi}.", "Động từ `brauchen` đòi hỏi Cách 4 (Akkusativ)"],
            ["Akk", "Heute kaufen wir ___ {n}.", "Hôm nay chúng tôi mua một {vi}.", "Động từ `kaufen` đòi hỏi Cách 4 (Akkusativ)"]
        ];
        nounKeys.forEach((n, idx) => {
            if (buckets.trac_nghiem.length >= 8) return;
            const [art, , vi] = B4_NOUNS[n];
            const [cMode, tDe, tVi, rule] = mcFrames[idx % mcFrames.length];
            const ans = indefArt(art, cMode);
            const opts = ["ein", "einen", "eine", "den"];
            const prm = `Chọn mạo từ đúng: "${tDe.replace("{n}", n)}"`;
            const aud = tDe.replace("{n}", n).replace("___", ans);
            pushQ("trac_nghiem", prm, opts, ans, `${rule}; \`${art} ${n}\` dùng \`${ans}\`.`, { translation: fmtTrViDe(tVi.replace("{vi}", vi), aud), audio_text: aud });
        });

        const possMc = [
            ["ihr", "Kinder, ist das ___ {n}?", "Các con ơi, đó có phải là {vi} của các con không?", "Nom"],
            ["ihr", "Anna und Tom, wir finden ___ {n} super!", "Anna và Tom ơi, chúng mình thấy {vi} của hai bạn tuyệt lắm!", "Akk"],
            ["Sie", "Frau Weber, ich finde ___ {n} sehr schön.", "Bà Weber, tôi thấy {vi} của bà rất đẹp.", "Akk"],
            ["er", "Das ist Markus. Er kauft ___ {n} heute.", "Đây là Markus. Hôm nay anh ấy mua {vi} của mình.", "Akk"],
            ["sie", "Das ist Clara. ___ {n} ist ganz neu.", "Đây là Clara. {viCap} của cô ấy hoàn toàn mới.", "Nom"],
            ["wir", "Wir wohnen hier. ___ {n} ist sehr ruhig.", "Chúng tôi sống ở đây. {viCap} của chúng tôi rất yên tĩnh.", "Nom"]
        ];
        possMc.forEach(([p, tDe, tVi, cMode], pIdx) => {
            if (buckets.trac_nghiem.length >= 14) return;
            const n = nounKeys[(pIdx * 3 + 1) % nounKeys.length];
            const [art, , vi] = B4_NOUNS[n];
            let ans = possessivForm(p, art, cMode);
            const isStart = tDe.indexOf(". ___") !== -1;
            if (isStart && p !== "Sie") ans = ans.charAt(0).toUpperCase() + ans.slice(1);
            const candSet = p === "Sie"
                ? [ans, "Ihr", "Ihre", "Ihren", "deinen", "seinen"]
                : [ans, POSSESSIV_NOM[p][0], POSSESSIV_NOM[p][1], POSSESSIV_AKK_MASK[p], p === "ihr" ? "eurer" : "seinen", "deinen"];
            const uniq = [];
            candSet.forEach(x => {
                const fx = (isStart && x !== "Ihr" && x !== "Ihre" && x !== "Ihren") ? (x.charAt(0).toUpperCase() + x.slice(1)) : x;
                if (uniq.indexOf(fx) === -1 && uniq.length < 4) uniq.push(fx);
            });
            while (uniq.length < 4) uniq.push(isStart ? "Deine" : "deinen");
            const viCap = vi.charAt(0).toUpperCase() + vi.slice(1);
            const aud = tDe.replace("{n}", n).replace("___", ans);
            pushQ("trac_nghiem", `Chọn mạo từ sở hữu đúng: "${tDe.replace("{n}", n)}"`, uniq, ans, `Ngôi \`${p}\` đi với \`${art} ${n}\` (${cMode}.) → \`${ans}\`.`, {
                translation: fmtTrViDe(tVi.replace("{vi}", vi).replace("{viCap}", viCap), aud),
                audio_text: aud
            });
        });

        // 2. dien_khuyet (14)
        nounKeys.forEach((n, idx) => {
            if (buckets.dien_khuyet.length >= 10) return;
            const [art, pl, vi] = B4_NOUNS[n];
            if (idx % 2 === 0) {
                const ans = keinArt(art, "Akk");
                const sDe = `Leider hat unsere Wohnung ___ ${n}.`;
                const aud = sDe.replace("___", ans);
                const sgNote = (pl === n) ? " (danh từ số ít)" : "";
                pushQ("dien_khuyet", `Điền mạo từ phủ định (\`kein-\`): "${sDe}"${sgNote}`, null, ans, `\`${art} ${n}\` sau \`hat\` (Akkusativ) → \`${ans}\`.`, {
                    translation: fmtTrViDe(`Tiếc là căn hộ của chúng tôi không có ${vi}.`, aud),
                    audio_text: aud,
                    accepted_answers: [ans]
                });
            } else {
                const ans = indefArt(art, "Akk");
                const sDe = `Für das Zimmer kaufen wir ___ ${n}.`;
                const aud = sDe.replace("___", ans);
                pushQ("dien_khuyet", `Điền mạo từ bất định: "${sDe}"`, null, ans, `\`${art} ${n}\` sau \`kaufen\` (Akkusativ) → \`${ans}\`.`, {
                    translation: fmtTrViDe(`Cho căn phòng, chúng tôi mua một ${vi}.`, aud),
                    audio_text: aud,
                    accepted_answers: [ans]
                });
            }
        });
        [
            ["wir", "Garten", "Akk", "Wir lieben ___ Garten sehr.", "Chúng tôi rất yêu khu vườn của chúng tôi."],
            ["ihr", "Balkon", "Akk", "Freunde, ich finde ___ Balkon toll!", "Các bạn ơi, mình thấy ban công của các bạn tuyệt lắm!"],
            ["du", "Sofa", "Nom", "Tom, ist das ___ Sofa?", "Tom, đó có phải là ghế sofa của bạn không?"],
            ["Sie", "Küche", "Nom", "Herr Braun, ist ___ Küche groß?", "Ông Braun, phòng bếp của ông có rộng không?"],
            ["sie", "Teppich", "Akk", "Julia sucht ___ Teppich.", "Julia đang tìm tấm thảm của cô ấy."]
        ].forEach(([p, n, cMode, sDe, tr]) => {
            if (buckets.dien_khuyet.length >= 14) return;
            const art = B4_NOUNS[n][0];
            const ans = possessivForm(p, art, cMode);
            const aud = sDe.replace("___", ans);
            pushQ("dien_khuyet", `Điền mạo từ sở hữu của ngôi \`${p}\`: "${sDe}"`, null, ans, `Ngôi \`${p}\` + \`${art} ${n}\` (${cMode}.) → \`${ans}\`.`, {
                translation: fmtTrViDe(tr, aud), audio_text: aud, accepted_answers: [ans]
            });
        });

        // 3. dich_nghia_vd (6)
        const fixedVd = { "Kühlschrank": 1, Arbeitszimmer: 1, "Spüle": 1, Keller: 1, Terrasse: 1 };
        shuffleWith(rng, Object.keys(ALL_B4_NOUNS)).forEach(n => {
            if (buckets.dich_nghia_vd.length >= 6 || fixedVd[n]) return;
            const [art, pl, vi] = ALL_B4_NOUNS[n];
            if (buckets.dich_nghia_vd.some(x => x.extra_data.translation.indexOf(vi + " =") === 0)) return;
            const ans = `${art} ${n}`;
            pushQ("dich_nghia_vd", `Dịch sang tiếng Đức (kèm mạo từ \`der / die / das\`): "${vi}"`, null, ans, `Danh từ "${vi}" là \`${ans}\` (số nhiều: \`die ${pl}\`).`, {
                translation: `${vi} = ${ans}`, audio_text: ans, accepted_answers: [ans]
            });
        });

        // 4. dich_nghia_dv (6)
        const dvPool = shuffleWith(rng, [
            ["der Garten", "khu vườn", ["khu vườn", "vườn"]],
            ["der Balkon", "ban công", ["ban công"]],
            ["der Flur", "hành lang", ["hành lang"]],
            ["die Garage", "ga-ra", ["ga-ra", "gara", "nhà để xe"]],
            ["das Fenster", "cửa sổ", ["cửa sổ"]],
            ["der Schrank", "chiếc tủ", ["chiếc tủ", "cái tủ", "tủ"]],
            ["der Spiegel", "chiếc gương", ["chiếc gương", "cái gương", "gương"]],
            ["die Lampe", "cây đèn", ["cây đèn", "chiếc đèn", "đèn"]],
            ["das Sofa", "ghế sofa", ["ghế sofa", "sofa"]],
            ["ungemütlich", "không ấm cúng", ["không ấm cúng", "không thoải mái"]],
            ["hässlich", "xấu xí", ["xấu xí", "xấu"]]
        ]);
        dvPool.forEach(([deTerm, vi, syns]) => {
            if (buckets.dich_nghia_dv.length >= 6) return;
            pushQ("dich_nghia_dv", `Dịch sang tiếng Việt: "${deTerm}"`, null, vi, `\`${deTerm}\` có nghĩa là **${vi}**.`, {
                translation: `${deTerm} = ${vi}`, audio_text: deTerm, accepted_answers: syns
            });
        });

        // 5. noi_o (6)
        const noiSets = shuffleWith(rng, [
            ["Nối 4 danh từ Bài 4 với dạng số nhiều chuẩn", [["der Garten", "die Gärten"], ["das Haus", "die Häuser"], ["der Stuhl", "die Stühle"], ["die Lampe", "die Lampen"]], "khu vườn; ngôi nhà; cái ghế; cây đèn."],
            ["Nối 4 danh từ nội thất với nghĩa tiếng Việt", [["der Kühlschrank", "tủ lạnh"], ["die Spüle", "bồn rửa bát"], ["der Spiegel", "chiếc gương"], ["der Teppich", "tấm thảm"]], "tủ lạnh; bồn rửa bát; chiếc gương; tấm thảm."],
            ["Nối 4 danh từ không gian sống với nghĩa tiếng Việt", [["der Flur", "hành lang"], ["der Keller", "tầng hầm"], ["die Terrasse", "sân hiên"], ["die Garage", "ga-ra"]], "hành lang; tầng hầm; sân hiên; ga-ra."],
            ["Nối chủ sở hữu & danh từ với cụm Mạo từ sở hữu Akkusativ", [["ich + der Garten", "meinen Garten"], ["du + der Tisch", "deinen Tisch"], ["ihr + der Balkon", "euren Balkon"], ["Sie + der Schrank", "Ihren Schrank"]], "vườn của tôi; bàn của bạn; ban công của các bạn; tủ của Ngài."],
            ["Nối 4 cặp tính từ trái nghĩa (Bộ mở rộng 1)", [["ruhig", "laut"], ["billig", "teuer"], ["hell", "dunkel"], ["modern", "altmodisch"]], "yên tĩnh – ồn ào; rẻ – đắt; sáng – tối; hiện đại – lỗi thời."],
            ["Nối 4 danh từ với dạng phủ định Akkusativ", [["der Fernseher", "keinen Fernseher"], ["die Garage", "keine Garage"], ["das Fenster", "kein Fenster"], ["der Keller", "keinen Keller"]], "không có tivi; không có ga-ra; không có cửa sổ; không có tầng hầm."],
            ["Nối 4 danh từ với đại từ nhân xưng thay thế ở Nominativ", [["der Balkon", "er"], ["die Wohnung", "sie"], ["das Sofa", "es"], ["der Kühlschrank", "er"]], "ban công (er); căn hộ (sie); ghế sofa (es); tủ lạnh (er)."]
        ]);
        noiSets.forEach(([titlePrm, pairs, tr]) => {
            if (buckets.noi_o.length >= 6) return;
            const ans = pairs.map(p => `${p[0]} ↔ ${p[1]}`).join("; ");
            const isViRight = titlePrm.indexOf("nghĩa tiếng Việt") !== -1;
            const exp = "Các cặp đúng: " + pairs.map(p => isViRight ? `\`${p[0]}\` ↔ **${p[1]}**` : `\`${p[0]}\` ↔ \`${p[1]}\``).join(", ") + ".";
            pushQ("noi_o", `${titlePrm}.`, null, ans, exp, {
                noi_o_pairs: pairs.map(p => ({ left: p[0], right: p[1] })),
                translation: tr
            });
        });

        // 6. dien_tao_cau (10)
        mascNouns.slice(0, 4).forEach(n => {
            const vi = B4_NOUNS[n][2];
            const aud = `Julia kauft einen ${n} und findet den ${n} sehr modern.`;
            pushQ("dien_tao_cau", `Lần 1 bất định → Lần 2 xác định: "Julia kauft [1] ${n} und findet [2] ${n} sehr modern."`, null, "einen, den",
                `\`der ${n}\` ở Akkusativ: nhắc lần 1 dùng \`einen\`, nhắc lần 2 dùng \`den\`.`, {
                    translation: fmtTrViDe(`Julia mua một ${vi} và thấy ${vi} đó rất hiện đại.`, aud),
                    audio_text: aud,
                    multi_slot_hint_type: "b4_two_words",
                    accepted_answers: ["einen, den", "einen / den"]
                });
        });
        neutNouns.slice(0, 3).forEach((n1, idx) => {
            const n2 = mascNouns[(idx + 4) % mascNouns.length];
            const aud = `Hier ist ein ${n1}, und wir suchen noch einen ${n2}.`;
            pushQ("dien_tao_cau", `Phân biệt Nominativ & Akkusativ: "Hier ist [1] ${n1}, und wir suchen noch [2] ${n2}."`, null, "ein, einen",
                `\`das ${n1}\` sau \`ist\` là Nominativ (\`ein\`); \`der ${n2}\` sau \`suchen\` là Akkusativ (\`einen\`).`, {
                    translation: fmtTrViDe(`Ở đây là một ${B4_NOUNS[n1][2]}, và chúng tôi vẫn đang tìm một ${B4_NOUNS[n2][2]}.`, aud),
                    audio_text: aud,
                    multi_slot_hint_type: "b4_two_words",
                    accepted_answers: ["ein, einen", "ein / einen"]
                });
        });
        [["Zimmer", "Balkon"], ["Sofa", "Teppich"], ["Bad", "Spiegel"]].forEach(([nNeut, nMasc]) => {
            if (buckets.dien_tao_cau.length >= 10) return;
            const aud = `Freunde, ist das euer ${nNeut}? Wir finden euren ${nMasc} super!`;
            pushQ("dien_tao_cau", `Mạo từ sở hữu của ngôi \`ihr\`: "Freunde, ist das [1] ${nNeut}? Wir finden [2] ${nMasc} super!"`, null, "euer, euren",
                `\`das ${nNeut}\` giữ nguyên \`euer\`; \`der ${nMasc}\` (Akk.) có dạng chuẩn thường dùng lược chữ \`e\` thành \`euren\`.`, {
                    translation: fmtTrViDe(`Các bạn ơi, đó là ${B4_NOUNS[nNeut][2]} của các bạn à? Chúng mình thấy ${B4_NOUNS[nMasc][2]} của các bạn tuyệt lắm!`, aud),
                    audio_text: aud,
                    multi_slot_hint_type: "b4_two_words",
                    accepted_answers: ["euer, euren", "euer / euren"],
                    silent_accepted_answers: ["euer, eueren", "euer, euern", "euer / eueren", "euer / euern"]
                });
        });

        // 7. nghe_dien (10: 7 gap + 3 dictation)
        mascNouns.slice(0, 4).forEach(n => {
            const fullS = `Im Wohnzimmer gibt es einen ${n}.`;
            const dispS = `Im Wohnzimmer gibt es ___ ${n}.`;
            pushQ("nghe_dien", `Nghe và điền mạo từ còn thiếu: "${dispS}"`, null, "einen",
                `Âm thanh phát âm: \`${fullS}\` — \`es gibt\` + Akkusativ giống đực \`der ${n}\` → \`einen\`.`, {
                    audio_text: fullS, full_sentence: fullS, display_sentence: dispS,
                    translation: `Trong phòng khách có một ${B4_NOUNS[n][2]}.`, accepted_answers: ["einen"]
                });
        });
        ["Terrasse", "Lampe", "Bücherregal"].forEach(n => {
            const [art, , vi] = B4_NOUNS[n];
            const ia = indefArt(art, "Akk");
            const fullS = `Wir kaufen heute ${ia} ${n}.`;
            const dispS = `Wir kaufen heute ${ia} ___.`;
            pushQ("nghe_dien", `Nghe và điền danh từ: "${dispS}"`, null, n,
                `Âm thanh phát âm: \`${fullS}\` — Danh từ nghe được là \`${n}\` (\`${art} ${n}\` = ${vi}).`, {
                    audio_text: fullS, full_sentence: fullS, display_sentence: dispS,
                    translation: `Hôm nay chúng tôi mua một ${vi}.`, accepted_answers: [n]
                });
        });
        shuffleWith(rng, [
            ["Unser Esszimmer ist groß und gemütlich.", "Phòng ăn của chúng tôi rộng và ấm cúng."],
            ["Das Schlafzimmer hat ein Bett und einen Schrank.", "Phòng ngủ có một chiếc giường và một chiếc tủ."],
            ["Die Wohnung hat leider keine Garage.", "Căn hộ tiếc là không có ga-ra."],
            ["Unten gibt es einen Keller und eine Toilette.", "Ở phía dưới có một tầng hầm và một nhà vệ sinh."]
        ]).forEach(([fullS, tr]) => {
            if (buckets.nghe_dien.length >= 10) return;
            pushQ("nghe_dien", "Nghe và viết lại câu hoàn chỉnh bằng tiếng Đức:", null, fullS, `Âm thanh phát âm: \`${fullS}\``, {
                audio_text: fullS, full_sentence: fullS, dictation_mode: true, translation: tr, accepted_answers: [fullS]
            });
        });

        // 8. dich_cau_vd (8)
        shuffleWith(rng, [
            ["Căn hộ của chúng tôi rộng và yên tĩnh.", "Unsere Wohnung ist groß und ruhig.", ["Unsere Wohnung ist groß und ruhig.", "Unsere Wohnung ist ruhig und groß."], "`die Wohnung` (giống cái, Nom.) → `Unsere Wohnung`."],
            ["Trong phòng khách có một ghế sofa và một tấm thảm.", "Im Wohnzimmer gibt es ein Sofa und einen Teppich.", ["Im Wohnzimmer gibt es ein Sofa und einen Teppich.", "Im Wohnzimmer gibt es einen Teppich und ein Sofa."], "`es gibt` + Akkusativ: `ein Sofa` (`das`), `einen Teppich` (`der`)."],
            ["Tôi cần một chiếc giường và một chiếc tủ.", "Ich brauche ein Bett und einen Schrank.", ["Ich brauche ein Bett und einen Schrank.", "Ich brauche einen Schrank und ein Bett."], "`brauchen` + Akkusativ: `ein Bett` (`das`), `einen Schrank` (`der`)."],
            ["Ngôi nhà không có tầng hầm và không có ga-ra.", "Das Haus hat keinen Keller und keine Garage.", ["Das Haus hat keinen Keller und keine Garage.", "Das Haus hat keine Garage und keinen Keller."], "Phủ định Akkusativ: `keinen Keller` (`der`), `keine Garage` (`die`)."],
            ["Tôi thấy chiếc ghế sofa quá đắt.", "Ich finde das Sofa zu teuer.", ["Ich finde das Sofa zu teuer."], "`finden` + Akkusativ (`das Sofa`) + `zu teuer`."],
            ["Phòng tắm của tôi sáng sủa và có một chiếc gương.", "Mein Badezimmer ist hell und hat einen Spiegel.", ["Mein Badezimmer ist hell und hat einen Spiegel.", "Mein Bad ist hell und hat einen Spiegel."], "`das Badezimmer` → `Mein Badezimmer`; `der Spiegel` (Akk.) → `einen Spiegel`."],
            ["Các bạn thấy căn hộ của chúng tôi thế nào?", "Wie findet ihr unsere Wohnung?", ["Wie findet ihr unsere Wohnung?"], "`finden` ngôi `ihr` là `findet`; `die Wohnung` + `wir` → `unsere Wohnung`."],
            ["Họ mua một cái kệ và một cây đèn.", "Sie kaufen ein Regal und eine Lampe.", ["Sie kaufen ein Regal und eine Lampe.", "Sie kaufen eine Lampe und ein Regal."], "`das Regal` → `ein Regal`; `die Lampe` → `eine Lampe`."],
            ["Phòng ăn của anh ấy nhỏ nhưng rất ấm cúng.", "Sein Esszimmer ist klein, aber sehr gemütlich.", ["Sein Esszimmer ist klein, aber sehr gemütlich."], "`das Esszimmer` + ngôi `er` → `Sein Esszimmer`."]
        ]).forEach(([viS, deS, acc, exp]) => {
            if (buckets.dich_cau_vd.length >= 8) return;
            pushQ("dich_cau_vd", `Dịch sang tiếng Đức: "${viS}"`, null, deS, exp, {
                translation: viS, audio_text: deS, accepted_answers: acc
            }, 20);
        });

        // 9. dich_cau_dv (8)
        shuffleWith(rng, [
            ["Unser Badezimmer hat ein Fenster und ist sehr hell.", "Phòng tắm của chúng tôi có một cửa sổ và rất sáng sủa.", "`Unser Badezimmer` = phòng tắm của chúng tôi; `sehr hell` = rất sáng sủa."],
            ["Wir kaufen keinen Schrank, denn er ist zu teuer.", "Chúng tôi không mua tủ, vì nó quá đắt.", "`keinen Schrank` = không mua tủ; `zu teuer` = quá đắt."],
            ["Eure Terrasse ist groß, und euer Garten ist ruhig.", "Sân hiên của các bạn rộng, và khu vườn của các bạn yên tĩnh.", "`Eure Terrasse` (giống cái) vs. `euer Garten` (giống đực)."],
            ["Im Schlafzimmer gibt es ein Bett, aber keinen Fernseher.", "Trong phòng ngủ có một chiếc giường, nhưng không có tivi.", "`ein Bett` = một chiếc giường; `keinen Fernseher` = không có tivi."],
            ["Lisa sucht ihren Tisch und ihre Lampe.", "Lisa đang tìm cái bàn và cây đèn của cô ấy.", "`ihren Tisch` (Akk. giống đực) và `ihre Lampe` (Akk. giống cái)."],
            ["Der Keller unten ist alt, dunkel und ungemütlich.", "Tầng hầm ở phía dưới cũ, tối và không ấm cúng.", "`unten` = ở phía dưới; `ungemütlich` = không ấm cúng."],
            ["Mein Kinderzimmer hat ein Bücherregal und einen Teppich.", "Phòng trẻ em của tôi có một kệ sách và một tấm thảm.", "`ein Bücherregal` = kệ sách; `einen Teppich` = tấm thảm."],
            ["Sein Haus hat eine Garage, und der Garten ist sehr schön.", "Ngôi nhà của anh ấy có một ga-ra, và khu vườn rất đẹp.", "`Sein Haus` = ngôi nhà của anh ấy; `eine Garage` = một ga-ra."],
            ["Hier oben gibt es zwei Zimmer und eine Toilette.", "Ở phía trên này có hai căn phòng và một nhà vệ sinh.", "`Hier oben` = ở phía trên này; `zwei Zimmer` = hai căn phòng."]
        ]).forEach(([deS, viS, exp]) => {
            if (buckets.dich_cau_dv.length >= 8) return;
            pushQ("dich_cau_dv", `Dịch sang tiếng Việt: "${deS}"`, null, viS, exp, {
                translation: viS, audio_text: deS, accepted_answers: [viS]
            }, 20);
        });

        // 10. sap_xep_cau (8)
        shuffleWith(rng, [
            [["Unten", "es", "gibt", "einen Keller", "und", "eine Garage"], "Unten gibt es einen Keller und eine Garage.", "Ở phía dưới có một tầng hầm và một ga-ra."],
            [["finde", "Ich", "das Sofa", "modern", "und", "sehr gemütlich"], "Ich finde das Sofa modern und sehr gemütlich.", "Tôi thấy chiếc ghế sofa hiện đại và rất ấm cúng."],
            [["Ist", "euer", "das", "Wohnzimmer,", "Anna und Tom", "?"], "Ist das euer Wohnzimmer, Anna und Tom?", "Anna và Tom, đó có phải là phòng khách của hai bạn không?"],
            [["hat", "Unsere Küche", "einen Kühlschrank", "und", "eine Spüle"], "Unsere Küche hat einen Kühlschrank und eine Spüle.", "Phòng bếp của chúng tôi có một tủ lạnh và một bồn rửa bát."],
            [["Im Schlafzimmer", "es", "gibt", "ein Bett,", "aber", "keinen Fernseher"], "Im Schlafzimmer gibt es ein Bett, aber keinen Fernseher.", "Trong phòng ngủ có một chiếc giường, nhưng không có tivi."],
            [["kaufen", "Wir", "einen Tisch", "für", "unser Esszimmer"], "Wir kaufen einen Tisch für unser Esszimmer.", "Chúng tôi mua một cái bàn cho phòng ăn của chúng tôi."],
            [["Sein Arbeitszimmer", "klein,", "ist", "aber", "ruhig und hell"], "Sein Arbeitszimmer ist klein, aber ruhig und hell.", "Phòng làm việc của anh ấy nhỏ, nhưng yên tĩnh và sáng sủa."],
            [["sucht", "Lisa", "ihren Spiegel", "und", "ihre Lampe"], "Lisa sucht ihren Spiegel und ihre Lampe.", "Lisa đang tìm chiếc gương và cây đèn của cô ấy."],
            [["Die Wohnung", "keinen Balkon,", "hat", "aber", "eine Terrasse"], "Die Wohnung hat keinen Balkon, aber eine Terrasse.", "Căn hộ không có ban công, nhưng có một sân hiên."]
        ]).forEach(([toks, ans, tr]) => {
            if (buckets.sap_xep_cau.length >= 8) return;
            const shuf = shuffleWith(rng, toks);
            pushQ("sap_xep_cau", `Sắp xếp (${tr}): [${shuf.join(" | ")}]`, null, ans, `Câu chuẩn: \`${ans}\``, {
                tokens: shuf, words: shuf, translation: tr, audio_text: ans, accepted_answers: [ans]
            });
        });

        // 11. phan_loai_giong (5 câu × 6 danh từ)
        const allDer = Object.keys(ALL_B4_NOUNS).filter(w => ALL_B4_NOUNS[w][0] === "der");
        const allDie = Object.keys(ALL_B4_NOUNS).filter(w => ALL_B4_NOUNS[w][0] === "die");
        const allDas = Object.keys(ALL_B4_NOUNS).filter(w => ALL_B4_NOUNS[w][0] === "das");
        for (let tries = 0; tries < 40 && buckets.phan_loai_giong.length < 5; tries++) {
            const pick = shuffleWith(rng,
                shuffleWith(rng, allDer).slice(0, 2)
                .concat(shuffleWith(rng, allDie).slice(0, 2))
                .concat(shuffleWith(rng, allDas).slice(0, 2))
            );
            const prm = "Xếp 6 danh từ vào đúng mạo từ: " + pick.join(" | ");
            const ans = pick.map(w => `${ALL_B4_NOUNS[w][0]} ${w}`).join(", ");
            const tr = pick.map(w => ALL_B4_NOUNS[w][2]).join("; ") + ".";
            const exp = pick.map(w => `\`${ALL_B4_NOUNS[w][0]} ${w}\``).join(", ") + ".";
            pushQ("phan_loai_giong", prm, null, ans, exp, {
                items: pick.map(w => ({ word: w, article: ALL_B4_NOUNS[w][0], meaning_vi: ALL_B4_NOUNS[w][2] })),
                instruction_vi: "Bấm chọn mạo từ (der / die / das) tương ứng cho 6 danh từ dưới đây:",
                translation: tr
            });
        }

        // 12. tim_loi_sai (8)
        shuffleWith(rng, [
            ["Das ist einen Tisch.", "Das ist ein Tisch.", "Đó là một cái bàn.", "Sau `sein` (`ist`) luôn là Nominativ → `Das ist ein Tisch.`"],
            ["Hier steht einen Stuhl.", "Hier steht ein Stuhl.", "Ở đây có một cái ghế.", "Chủ ngữ của `steht` là Nominativ → `Hier steht ein Stuhl.`"],
            ["Unten gibt es ein Keller.", "Unten gibt es einen Keller.", "Ở phía dưới có một tầng hầm.", "`es gibt` đi với Akkusativ → `Unten gibt es einen Keller.`"],
            ["Im Bad gibt es ein Spiegel.", "Im Bad gibt es einen Spiegel.", "Trong phòng tắm có một chiếc gương.", "`es gibt` đi với Akkusativ → `Im Bad gibt es einen Spiegel.`"],
            ["Wir kaufen der Teppich.", "Wir kaufen den Teppich.", "Chúng tôi mua tấm thảm đó.", "`kaufen` đi với Akkusativ (`der` → `den`) → `Wir kaufen den Teppich.`"],
            ["Ist das euer Wohnung, Anna und Tom?", "Ist das eure Wohnung, Anna und Tom?", "Anna và Tom, đó có phải là căn hộ của hai bạn không?", "Danh từ giống cái `die Wohnung` đi với mạo từ sở hữu ngôi `ihr`, dạng chuẩn thường dùng lược chữ `e` → `Ist das eure Wohnung, Anna und Tom?`"],
            ["Wir finden euer Balkon sehr schön.", "Wir finden euren Balkon sehr schön.", "Chúng tôi thấy ban công của các bạn rất đẹp.", "`der Balkon` ở Akkusativ + ngôi `ihr`, dạng chuẩn thường dùng lược chữ `e` → `Wir finden euren Balkon sehr schön.`"],
            ["Das Wohnzimmer ist moderne.", "Das Wohnzimmer ist modern.", "Phòng khách thì hiện đại.", "Tính từ sau `sein` giữ nguyên không chia đuôi → `Das Wohnzimmer ist modern.`"],
            ["Das Zimmer hat keinen Fenster.", "Das Zimmer hat kein Fenster.", "Căn phòng không có cửa sổ.", "`das Fenster` giống trung nên phủ định là `kein` → `Das Zimmer hat kein Fenster.`"]
        ]).forEach(([wS, rS, tr, exp]) => {
            if (buckets.tim_loi_sai.length >= 8) return;
            pushQ("tim_loi_sai", `Câu sai: "${wS}" Hãy sửa lại.`, null, rS, exp, {
                wrong_sentence: wS, translation: tr, audio_text: rS, accepted_answers: [rS]
            });
        });

        // 13. dung_sai (6: 2 passages × 3 stmts)
        shuffleWith(rng, JS_PASSAGES_B4).slice(0, 2).forEach(pObj => {
            pObj.stmts.forEach(([stDe, ans, stVi, exp]) => {
                if (buckets.dung_sai.length >= 6) return;
                pushQ("dung_sai", `Mệnh đề: "${stDe}"`, ["Richtig", "Falsch"], ans, exp, {
                    reading_title: pObj.title,
                    reading_text: pObj.de,
                    reading_vi: pObj.vi,
                    audio_text: pObj.de,
                    translation: stVi,
                    accepted_answers: [ans]
                });
            });
        });

        // 14. hoi_thoai_sap_xep (4)
        shuffleWith(rng, JS_DIALOGUES_B4).forEach(dlg => {
            if (buckets.hoi_thoai_sap_xep.length >= 4) return;
            const linesObjs = dlg.lines.map((ln, idx) => ({
                id: idx + 1, speaker: ln[0], text: ln[1], de: ln[1], speak: ln[1], vi: ln[2]
            }));
            pushQ("hoi_thoai_sap_xep", `Sắp xếp các lượt lời thành hội thoại đúng. Tình huống: ${dlg.situation}.`, null, "1 → 2 → 3 → 4", dlg.explanation, {
                situation: dlg.situation,
                lines: linesObjs,
                correct_order: [1, 2, 3, 4],
                translation: dlg.lines.map(ln => `${ln[0]}: ${ln[2]}`).join(" | "),
                audio_text: dlg.lines.map(ln => ln[1]).join(" "),
                accepted_answers: ["1 → 2 → 3 → 4", "1, 2, 3, 4"]
            });
        });

        // 15. phan_loai_cach (6)
        const clauses = [];
        nounKeys.forEach(n => {
            const [art, , vi] = B4_NOUNS[n];
            const dNom = defArt(art, "Nom").charAt(0).toUpperCase() + defArt(art, "Nom").slice(1);
            const iAkk = indefArt(art, "Akk");
            clauses.push({
                sentence: `${dNom} ${n} ist neu.`, disp: `**${dNom} ${n}** ist neu.`, target_phrase: `${dNom} ${n}`,
                caseName: "Nominativ", vi: `${vi.charAt(0).toUpperCase() + vi.slice(1)} thì mới.`, reason: `Chủ ngữ trước \`ist\` → \`Nominativ\`.`
            });
            clauses.push({
                sentence: `Wir kaufen ${iAkk} ${n}.`, disp: `Wir kaufen **${iAkk} ${n}**.`, target_phrase: `${iAkk} ${n}`,
                caseName: "Akkusativ", vi: `Chúng tôi mua một ${vi}.`, reason: `Tân ngữ sau \`kaufen\` → \`Akkusativ\`.`
            });
        });
        const nomClauses = shuffleWith(rng, clauses.filter(q => q.caseName === "Nominativ"));
        const akkClauses = shuffleWith(rng, clauses.filter(q => q.caseName === "Akkusativ"));
        const plcPatterns = shuffleWith(rng, [
            "NAAN", "AANN", "NNAA", "ANNA",
            "NNAN", "NANN", "NNNA", "AANA",
            "ANAA", "AAAN", "NAAA", "ANNN"
        ]);
        let nomI = 0;
        let akkI = 0;
        for (let pi = 0; pi < plcPatterns.length && buckets.phan_loai_cach.length < 6; pi++) {
            const pat = plcPatterns[pi];
            const needN = (pat.match(/N/g) || []).length;
            const needA = (pat.match(/A/g) || []).length;
            if (nomI + needN > nomClauses.length || akkI + needA > akkClauses.length) continue;
            const quad = [];
            for (let j = 0; j < 4; j++) {
                if (pat[j] === "N") {
                    quad.push(nomClauses[nomI++]);
                } else {
                    quad.push(akkClauses[akkI++]);
                }
            }
            const prm = "Phân loại Nominativ / Akkusativ cho 4 cụm từ được gạch chân:";
            const ans = quad.map(q => q.caseName).join(", ");
            const ansPills = quad.map(q => `\`${q.caseName}\``).join(", ");
            pushQ("phan_loai_cach", prm, null, ans,
                `Chủ ngữ và vị ngữ sau \`sein\` là \`Nominativ\`; tân ngữ sau động từ hành động là \`Akkusativ\`. (Đáp án: ${ansPills}.)`, {
                    case_pair: "NomAkk",
                    items: quad.map(q => ({
                        sentence: q.sentence, target_phrase: q.target_phrase, case: q.caseName,
                        translation_vi: q.vi, reason_vi: q.reason
                    })),
                    translation: quad.map(q => q.vi.replace(/\.$/, "")).join("; ") + "."
                });
        }

        // 16. viet_lai_cau (6)
        const rwList = shuffleWith(rng, [
            ["Das ist ein Tisch.", "Chuyển sang Akkusativ (bắt đầu bằng `Ich kaufe ...`)", "Ich kaufe einen Tisch.", "Tôi mua một cái bàn."],
            ["Das ist ein Spiegel.", "Chuyển sang Akkusativ (bắt đầu bằng `Im Bad gibt es ...`)", "Im Bad gibt es einen Spiegel.", "Trong phòng tắm có một chiếc gương."],
            ["Die Wohnung hat einen Balkon.", "Chuyển sang dạng phủ định với `kein-`", "Die Wohnung hat keinen Balkon.", "Căn hộ không có ban công."],
            ["Das Haus hat eine Garage.", "Chuyển sang dạng phủ định với `kein-`", "Das Haus hat keine Garage.", "Ngôi nhà không có ga-ra."],
            ["Wir finden das Sofa von Clara schön.", "Thay cụm `von Clara` bằng mạo từ sở hữu thích hợp", "Wir finden ihr Sofa schön.", "Chúng tôi thấy ghế sofa của cô ấy đẹp."],
            ["Wir brauchen unseren Garten.", "Đổi chủ ngữ sang `ihr` (các bạn) và chia lại động từ + mạo từ sở hữu", "Ihr braucht euren Garten.", "Các bạn cần khu vườn của các bạn."],
            ["Das Haus hat einen Tisch und einen Stuhl.", "Đổi số lượng của cả hai đồ vật thành 2 (zwei)", "Das Haus hat zwei Tische und zwei Stühle.", "Ngôi nhà có hai cái bàn và hai cái ghế."]
        ]);
        rwList.forEach(([src, ins, ans, tr]) => {
            if (buckets.viet_lai_cau.length >= 6) return;
            pushQ("viet_lai_cau", "Viết lại câu theo yêu cầu:", null, ans, `Câu biến đổi đúng: \`${ans}\``, {
                source_sentence: src, instruction_vi: ins, translation: tr, audio_text: ans, accepted_answers: [ans]
            }, 20);
        });

        const questions = [];
        let qNum = 1;
        DIST_B4.forEach(([type, need]) => {
            const list = buckets[type].slice(0, need);
            list.forEach(item => {
                questions.push({
                    id: qNum,
                    lesson_id: 18,
                    exercise_type: type,
                    question: `Câu ${qNum}: ${item.question_body}`,
                    options: item.options,
                    correct_answer: item.correct_answer,
                    explanation: item.explanation,
                    exp_reward: item.exp_reward,
                    extra_data: item.extra_data
                });
                qNum++;
            });
        });

        return { seed: seed, questions: questions };
    }

    function b4_generateSingleQuestion(exType, index, baseExercises) {
        const res = b4_generateRandomSet(baseExercises || [], Date.now() + (Number(index) || 0) * 53);
        const match = (res.questions || []).find(q => q.exercise_type === exType);
        if (match) {
            match.id = index + 1;
            match.question = String(match.question || "").replace(/^Câu\s+\d+\s*:\s*/i, `Câu ${index + 1}: `);
            return match;
        }
        return null;
    }

    global.B4_POSSESSIV_NOM = POSSESSIV_NOM;
    global.B4_POSSESSIV_AKK_MASK = POSSESSIV_AKK_MASK;
    global.B4_NOUNS = B4_NOUNS;
    global.b4NormalizeGermanNumToken = b4NormalizeGermanNumToken;
    global.b4CheckStrictGerman = b4CheckStrictGerman;
    global.b4DetectUmlautEszettMismatch = b4DetectUmlautEszettMismatch;
    global.evaluateLesson4DVTranslation = evaluateLesson4DVTranslation;
    global.b4_generateRandomSet = b4_generateRandomSet;
    global.b4_generateSingleQuestion = b4_generateSingleQuestion;
})(typeof window !== "undefined" ? window : globalThis);
