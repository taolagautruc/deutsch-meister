/**
 * on_tap_a1_svg.js — Bài 14: Ôn tập A1
 * - Dữ liệu nguồn chuẩn (Single Source of Truth A1–A7)
 * - 6 Sơ đồ SVG tương tác (V1–V6) + Đồng hồ kim cho bài tập Dạng 17 & 18
 * - Bộ sinh đề ngẫu nhiên vô hạn (Engine E1–E7, 150 câu / 18 dạng chuẩn xác)
 * - Bộ chấm thông minh cho Dạng 15, 16, 17, 18 và Dịch Đức → Việt
 */
(function (root) {
    'use strict';

    // =========================================================================
    // PHỤ LỤC A: DỮ LIỆU NGUỒN CHUẨN (SINGLE SOURCE OF TRUTH)
    // =========================================================================

    // A1. NOUN_POOL (50 danh từ Chủ đề A/B + 23 danh từ mở rộng A1)
    const NOUN_POOL = [
        // Chủ đề A (25)
        { word: 'Garten', gender: 'm', pl: 'die Gärten', vi: 'khu vườn', akkVi: 'một khu vườn', defVi: 'khu vườn' },
        { word: 'Wohnung', gender: 'f', pl: 'die Wohnungen', vi: 'căn hộ', akkVi: 'một căn hộ', defVi: 'căn hộ' },
        { word: 'Haus', gender: 'n', pl: 'die Häuser', vi: 'ngôi nhà', akkVi: 'một ngôi nhà', defVi: 'ngôi nhà' },
        { word: 'Zimmer', gender: 'n', pl: 'die Zimmer', vi: 'căn phòng', akkVi: 'một căn phòng', defVi: 'căn phòng' },
        { word: 'Schlafzimmer', gender: 'n', pl: 'die Schlafzimmer', vi: 'phòng ngủ', akkVi: 'một phòng ngủ', defVi: 'phòng ngủ' },
        { word: 'Küche', gender: 'f', pl: 'die Küchen', vi: 'nhà bếp', akkVi: 'một nhà bếp', defVi: 'nhà bếp' },
        { word: 'Bett', gender: 'n', pl: 'die Betten', vi: 'cái giường', akkVi: 'một cái giường', defVi: 'cái giường' },
        { word: 'Schrank', gender: 'm', pl: 'die Schränke', vi: 'cái tủ', akkVi: 'một cái tủ', defVi: 'cái tủ' },
        { word: 'Tisch', gender: 'm', pl: 'die Tische', vi: 'cái bàn', akkVi: 'một cái bàn', defVi: 'cái bàn' },
        { word: 'Stuhl', gender: 'm', pl: 'die Stühle', vi: 'cái ghế', akkVi: 'một cái ghế', defVi: 'cái ghế' },
        { word: 'Lampe', gender: 'f', pl: 'die Lampen', vi: 'cái đèn', akkVi: 'một cái đèn', defVi: 'cái đèn' },
        { word: 'Bild', gender: 'n', pl: 'die Bilder', vi: 'bức tranh', akkVi: 'một bức tranh', defVi: 'bức tranh' },
        { word: 'Computer', gender: 'm', pl: 'die Computer', vi: 'máy tính', akkVi: 'một chiếc máy tính', defVi: 'chiếc máy tính' },
        { word: 'Kuli', gender: 'm', pl: 'die Kulis', vi: 'bút bi', akkVi: 'một cây bút bi', defVi: 'cây bút bi' },
        { word: 'Heft', gender: 'n', pl: 'die Hefte', vi: 'quyển vở', akkVi: 'một quyển vở', defVi: 'quyển vở' },
        { word: 'Buch', gender: 'n', pl: 'die Bücher', vi: 'quyển sách', akkVi: 'một quyển sách', defVi: 'quyển sách' },
        { word: 'Brief', gender: 'm', pl: 'die Briefe', vi: 'bức thư', akkVi: 'một bức thư', defVi: 'bức thư' },
        { word: 'Regenschirm', gender: 'm', pl: 'die Regenschirme', vi: 'cái ô', akkVi: 'một cái ô', defVi: 'cái ô' },
        { word: 'Tasche', gender: 'f', pl: 'die Taschen', vi: 'cái túi', akkVi: 'một cái túi', defVi: 'cái túi' },
        { word: 'Rucksack', gender: 'm', pl: 'die Rucksäcke', vi: 'ba lô', akkVi: 'một chiếc ba lô', defVi: 'chiếc ba lô' },
        { word: 'Fahrrad', gender: 'n', pl: 'die Fahrräder', vi: 'xe đạp', akkVi: 'một chiếc xe đạp', defVi: 'chiếc xe đạp' },
        { word: 'Auto', gender: 'n', pl: 'die Autos', vi: 'ô tô', akkVi: 'một chiếc ô tô', defVi: 'chiếc ô tô' },
        { word: 'Foto', gender: 'n', pl: 'die Fotos', vi: 'bức ảnh', akkVi: 'một bức ảnh', defVi: 'bức ảnh' },
        { word: 'Zeitung', gender: 'f', pl: 'die Zeitungen', vi: 'tờ báo', akkVi: 'một tờ báo', defVi: 'tờ báo' },
        { word: 'Museum', gender: 'n', pl: 'die Museen', vi: 'bảo tàng', akkVi: 'một bảo tàng', defVi: 'bảo tàng' },
        // Chủ đề B (25)
        { word: 'Uhr', gender: 'f', pl: 'die Uhren', vi: 'đồng hồ', akkVi: 'một chiếc đồng hồ', defVi: 'chiếc đồng hồ' },
        { word: 'Stunde', gender: 'f', pl: 'die Stunden', vi: 'tiếng đồng hồ', akkVi: 'một tiếng', defVi: 'tiếng đồng hồ' },
        { word: 'Minute', gender: 'f', pl: 'die Minuten', vi: 'phút', akkVi: 'một phút', defVi: 'phút' },
        { word: 'Morgen', gender: 'm', pl: 'die Morgen', vi: 'buổi sáng', akkVi: 'buổi sáng', defVi: 'buổi sáng' },
        { word: 'Mittag', gender: 'm', pl: 'die Mittage', vi: 'buổi trưa', akkVi: 'buổi trưa', defVi: 'buổi trưa' },
        { word: 'Nachmittag', gender: 'm', pl: 'die Nachmittage', vi: 'buổi chiều', akkVi: 'buổi chiều', defVi: 'buổi chiều' },
        { word: 'Abend', gender: 'm', pl: 'die Abende', vi: 'buổi tối', akkVi: 'buổi tối', defVi: 'buổi tối' },
        { word: 'Nacht', gender: 'f', pl: 'die Nächte', vi: 'ban đêm', akkVi: 'ban đêm', defVi: 'ban đêm' },
        { word: 'Film', gender: 'm', pl: 'die Filme', vi: 'bộ phim', akkVi: 'một bộ phim', defVi: 'bộ phim' },
        { word: 'Konzert', gender: 'n', pl: 'die Konzerte', vi: 'buổi hòa nhạc', akkVi: 'một buổi hòa nhạc', defVi: 'buổi hòa nhạc' },
        { word: 'Party', gender: 'f', pl: 'die Partys', vi: 'bữa tiệc', akkVi: 'một bữa tiệc', defVi: 'bữa tiệc' },
        { word: 'Fest', gender: 'n', pl: 'die Feste', vi: 'lễ hội', akkVi: 'một lễ hội', defVi: 'lễ hội' },
        { word: 'Termin', gender: 'm', pl: 'die Termine', vi: 'cuộc hẹn', akkVi: 'một cuộc hẹn', defVi: 'cuộc hẹn' },
        { word: 'Urlaub', gender: 'm', pl: 'nur Sg.', vi: 'kỳ nghỉ phép', akkVi: 'kỳ nghỉ phép', defVi: 'kỳ nghỉ phép' },
        { word: 'Arbeit', gender: 'f', pl: 'nur Sg.', vi: 'công việc', akkVi: 'công việc', defVi: 'công việc' },
        { word: 'Büro', gender: 'n', pl: 'die Büros', vi: 'văn phòng', akkVi: 'một văn phòng', defVi: 'văn phòng' },
        { word: 'Chef', gender: 'm', pl: 'die Chefs', vi: 'sếp', akkVi: 'sếp', defVi: 'sếp' },
        { word: 'Stress', gender: 'm', pl: 'nur Sg.', vi: 'căng thẳng', akkVi: 'căng thẳng', defVi: 'sự căng thẳng' },
        { word: 'Käse', gender: 'm', pl: 'nur Sg.', vi: 'phô mai', akkVi: 'phô mai', defVi: 'phô mai' },
        { word: 'Kuchen', gender: 'm', pl: 'die Kuchen', vi: 'bánh ngọt', akkVi: 'một chiếc bánh ngọt', defVi: 'chiếc bánh ngọt' },
        { word: 'Apfel', gender: 'm', pl: 'die Äpfel', vi: 'quả táo', akkVi: 'một quả táo', defVi: 'quả táo' },
        { word: 'Suppe', gender: 'f', pl: 'die Suppen', vi: 'món súp', akkVi: 'một món súp', defVi: 'món súp' },
        { word: 'Mädchen', gender: 'n', pl: 'die Mädchen', vi: 'cô bé', akkVi: 'một cô bé', defVi: 'cô bé' },
        { word: 'Eltern', gender: 'pl', pl: 'nur Pl.', vi: 'bố mẹ', akkVi: 'bố mẹ', defVi: 'bố mẹ' },
        { word: 'Tochter', gender: 'f', pl: 'die Töchter', vi: 'con gái', akkVi: 'một cô con gái', defVi: 'con gái' },
        // Mở rộng A1 (23)
        { word: 'Hund', gender: 'm', pl: 'die Hunde', vi: 'con chó', akkVi: 'một con chó', defVi: 'con chó' },
        { word: 'Katze', gender: 'f', pl: 'die Katzen', vi: 'con mèo', akkVi: 'một con mèo', defVi: 'con mèo' },
        { word: 'Freundin', gender: 'f', pl: 'die Freundinnen', vi: 'bạn gái / bạn nữ', akkVi: 'một người bạn nữ', defVi: 'người bạn nữ' },
        { word: 'Freund', gender: 'm', pl: 'die Freunde', vi: 'bạn trai / bạn nam', akkVi: 'một người bạn', defVi: 'người bạn' },
        { word: 'Bruder', gender: 'm', pl: 'die Brüder', vi: 'anh / em trai', akkVi: 'một anh em trai', defVi: 'anh/em trai' },
        { word: 'Schwester', gender: 'f', pl: 'die Schwestern', vi: 'chị / em gái', akkVi: 'một chị em gái', defVi: 'chị/em gái' },
        { word: 'Oma', gender: 'f', pl: 'die Omas', vi: 'bà', akkVi: 'bà', defVi: 'bà' },
        { word: 'Opa', gender: 'm', pl: 'die Opas', vi: 'ông', akkVi: 'ông', defVi: 'ông' },
        { word: 'Mutter', gender: 'f', pl: 'die Mütter', vi: 'mẹ', akkVi: 'mẹ', defVi: 'mẹ' },
        { word: 'Vater', gender: 'm', pl: 'die Väter', vi: 'bố', akkVi: 'bố', defVi: 'bố' },
        { word: 'Gitarre', gender: 'f', pl: 'die Gitarren', vi: 'đàn ghi-ta', akkVi: 'một cây đàn ghi-ta', defVi: 'cây đàn ghi-ta' },
        { word: 'Salat', gender: 'm', pl: 'die Salate', vi: 'món sa-lát', akkVi: 'một đĩa sa-lát', defVi: 'món sa-lát' },
        { word: 'Pizza', gender: 'f', pl: 'die Pizzen', vi: 'bánh pizza', akkVi: 'một chiếc bánh pizza', defVi: 'chiếc bánh pizza' },
        { word: 'Handy', gender: 'n', pl: 'die Handys', vi: 'điện thoại', akkVi: 'một chiếc điện thoại', defVi: 'chiếc điện thoại' },
        { word: 'Licht', gender: 'n', pl: 'die Lichter', vi: 'ánh đèn', akkVi: 'đèn', defVi: 'đèn' },
        { word: 'Tür', gender: 'f', pl: 'die Türen', vi: 'cánh cửa', akkVi: 'cánh cửa', defVi: 'cánh cửa' },
        { word: 'Fenster', gender: 'n', pl: 'die Fenster', vi: 'cửa sổ', akkVi: 'cửa sổ', defVi: 'cửa sổ' },
        { word: 'Brot', gender: 'n', pl: 'die Brote', vi: 'bánh mì', akkVi: 'một ổ bánh mì', defVi: 'bánh mì' },
        { word: 'Obst', gender: 'n', pl: 'nur Sg.', vi: 'hoa quả', akkVi: 'hoa quả', defVi: 'hoa quả' },
        { word: 'Unterricht', gender: 'm', pl: 'nur Sg.', vi: 'tiết học', akkVi: 'tiết học', defVi: 'tiết học' },
        { word: 'Kurs', gender: 'm', pl: 'die Kurse', vi: 'khóa học', akkVi: 'một khóa học', defVi: 'khóa học' },
        { word: 'Zug', gender: 'm', pl: 'die Züge', vi: 'tàu hỏa', akkVi: 'một chuyến tàu', defVi: 'chuyến tàu' },
        { word: 'Bus', gender: 'm', pl: 'die Busse', vi: 'xe buýt', akkVi: 'một chuyến xe buýt', defVi: 'xe buýt' }
    ];

    const NOUN_MAP = {};
    NOUN_POOL.forEach(n => { NOUN_MAP[n.word] = n; });

    // A2. POSSESSIVE
    const POSS_BASE = {
        ich: 'mein', du: 'dein', er: 'sein', sie_f: 'ihr', es: 'sein',
        wir: 'unser', ihr: 'euer', sie_pl: 'ihr', Sie: 'Ihr'
    };

    const OWNER_LABELS = {
        ich: { label: 'ich (tôi)', possVi: 'của tôi', subLabel: 'Tôi' },
        du: { label: 'du (bạn)', possVi: 'của bạn', subLabel: 'Bạn' },
        er: { label: 'er (anh ấy)', possVi: 'của anh ấy', subLabel: 'Anh ấy' },
        sie_f: { label: 'sie (cô ấy)', possVi: 'của cô ấy', subLabel: 'Cô ấy' },
        es: { label: 'es (nó)', possVi: 'của nó', subLabel: 'Nó' },
        wir: { label: 'wir (chúng tôi)', possVi: 'của chúng tôi', subLabel: 'Chúng tôi' },
        ihr: { label: 'ihr (các bạn)', possVi: 'của các bạn', subLabel: 'Các bạn' },
        sie_pl: { label: 'sie (họ)', possVi: 'của họ', subLabel: 'Họ' },
        Sie: { label: 'Sie (ngài / quý vị)', possVi: 'của ngài', subLabel: 'Ngài' }
    };

    function possessive(owner, gender) {
        const base = POSS_BASE[owner];
        if (!base) throw new Error('Invalid owner: ' + owner);
        if (gender === 'f' || gender === 'pl') {
            return base === 'euer' ? 'eure' : base + 'e';
        }
        return base;
    }

    // A3. ARTICLES
    const NOM_DEF = { m: 'der', f: 'die', n: 'das', pl: 'die' };
    const NOM_INDEF = { m: 'ein', f: 'eine', n: 'ein' };
    const NOM_NEG = { m: 'kein', f: 'keine', n: 'kein', pl: 'keine' };

    const AKK_DEF = { m: 'den', f: 'die', n: 'das', pl: 'die' };
    const AKK_INDEF = { m: 'einen', f: 'eine', n: 'ein' };
    const AKK_NEG = { m: 'keinen', f: 'keine', n: 'kein', pl: 'keine' };

    // A4. SEPARABLE VERBS & CONJUGATION
    const SEPARABLE_VERBS = [
        { inf: 'anrufen', prefix: 'an', base: 'rufen', vi: 'gọi điện', objType: 'person', perfekt: 'hat angerufen', defaultObj: 'meine Oma', defaultObjVi: 'cho bà của tôi', defaultAdv: 'jeden Abend', defaultAdvVi: 'mỗi tối' },
        { inf: 'abholen', prefix: 'ab', base: 'holen', vi: 'đón', objType: 'person', perfekt: 'hat abgeholt', defaultObj: 'meine Tochter', defaultObjVi: 'con gái của tôi', defaultAdv: 'um vier Uhr', defaultAdvVi: 'lúc bốn giờ' },
        { inf: 'einkaufen', prefix: 'ein', base: 'kaufen', vi: 'mua sắm', objType: 'food_shop', perfekt: 'hat eingekauft', defaultObj: 'den Käse', defaultObjVi: 'phô mai', defaultAdv: 'am Samstag', defaultAdvVi: 'vào thứ Bảy' },
        { inf: 'mitbringen', prefix: 'mit', base: 'bringen', vi: 'mang theo', objType: 'thing', perfekt: 'hat mitgebracht', defaultObj: 'einen Kuchen', defaultObjVi: 'một chiếc bánh ngọt', defaultAdv: 'zur Party', defaultAdvVi: 'đến bữa tiệc' },
        { inf: 'anfangen', prefix: 'an', base: 'fangen', vi: 'bắt đầu', objType: 'none', perfekt: 'hat angefangen', defaultSubj: 'Der Film', defaultSubjVi: 'Bộ phim', defaultAdv: 'um acht Uhr', defaultAdvVi: 'lúc tám giờ' },
        { inf: 'aufhören', prefix: 'auf', base: 'hören', vi: 'kết thúc / dừng lại', objType: 'none', perfekt: 'hat aufgehört', defaultSubj: 'Das Konzert', defaultSubjVi: 'Buổi hòa nhạc', defaultAdv: 'um elf Uhr', defaultAdvVi: 'lúc mười một giờ' },
        { inf: 'aufmachen', prefix: 'auf', base: 'machen', vi: 'mở', objType: 'openable', perfekt: 'hat aufgemacht', defaultObj: 'das Fenster', defaultObjVi: 'cửa sổ', defaultAdv: 'am Morgen', defaultAdvVi: 'vào buổi sáng' },
        { inf: 'zumachen', prefix: 'zu', base: 'machen', vi: 'đóng', objType: 'openable', perfekt: 'hat zugemacht', defaultObj: 'die Tür', defaultObjVi: 'cánh cửa', defaultAdv: 'am Abend', defaultAdvVi: 'vào buổi tối' },
        { inf: 'anmachen', prefix: 'an', base: 'machen', vi: 'bật', objType: 'device', perfekt: 'hat angemacht', defaultObj: 'die Lampe', defaultObjVi: 'cái đèn', defaultAdv: 'am Abend', defaultAdvVi: 'vào buổi tối' },
        { inf: 'ausmachen', prefix: 'aus', base: 'machen', vi: 'tắt', objType: 'device', perfekt: 'hat ausgemacht', defaultObj: 'den Computer', defaultObjVi: 'máy tính', defaultAdv: 'um zehn Uhr', defaultAdvVi: 'lúc mười giờ' },
        { inf: 'ankommen', prefix: 'an', base: 'kommen', vi: 'đến nơi', objType: 'none', perfekt: 'ist angekommen', defaultSubj: 'Der Zug', defaultSubjVi: 'Chuyến tàu', defaultAdv: 'um neun Uhr', defaultAdvVi: 'lúc chín giờ' },
        { inf: 'abfahren', prefix: 'ab', base: 'fahren', vi: 'khởi hành', objType: 'none', perfekt: 'ist abgefahren', defaultSubj: 'Der Bus', defaultSubjVi: 'Xe buýt', defaultAdv: 'um halb acht', defaultAdvVi: 'lúc bảy giờ rưỡi' },
        { inf: 'fernsehen', prefix: 'fern', base: 'sehen', vi: 'xem tivi', objType: 'none', perfekt: 'hat ferngesehen', defaultObj: '', defaultObjVi: '', defaultAdv: 'am Abend', defaultAdvVi: 'vào buổi tối' },
        { inf: 'mitkommen', prefix: 'mit', base: 'kommen', vi: 'đi cùng', objType: 'none', perfekt: 'ist mitgekommen', defaultObj: '', defaultObjVi: '', defaultAdv: 'am Samstag', defaultAdvVi: 'vào thứ Bảy' },
        { inf: 'einladen', prefix: 'ein', base: 'laden', vi: 'mời', objType: 'guest', perfekt: 'hat eingeladen', defaultObj: 'meine Freundin', defaultObjVi: 'bạn gái của tôi', defaultAdv: 'zur Party', defaultAdvVi: 'đến bữa tiệc' },
        { inf: 'vorlesen', prefix: 'vor', base: 'lesen', vi: 'đọc to cho nghe', objType: 'readable', perfekt: 'hat vorgelesen', defaultObj: 'ein Buch', defaultObjVi: 'một quyển sách', defaultAdv: 'am Abend', defaultAdvVi: 'vào buổi tối' },
        { inf: 'aufräumen', prefix: 'auf', base: 'räumen', vi: 'dọn dẹp', objType: 'room', perfekt: 'hat aufgeräumt', defaultObj: 'mein Zimmer', defaultObjVi: 'phòng của tôi', defaultAdv: 'am Sonntag', defaultAdvVi: 'vào Chủ nhật' },
        { inf: 'zurückkommen', prefix: 'zurück', base: 'kommen', vi: 'quay lại', objType: 'none', perfekt: 'ist zurückgekommen', defaultSubj: 'Mein Chef', defaultSubjVi: 'Sếp của tôi', defaultAdv: 'um fünf Uhr', defaultAdvVi: 'lúc năm giờ' },
        { inf: 'umsteigen', prefix: 'um', base: 'steigen', vi: 'đổi tàu / xe', objType: 'none', perfekt: 'ist umgestiegen', defaultObj: '', defaultObjVi: '', defaultAdv: 'in Köln', defaultAdvVi: 'ở Köln' },
        { inf: 'aufstehen', prefix: 'auf', base: 'stehen', vi: 'thức dậy', objType: 'none', perfekt: 'ist aufgestanden', defaultObj: '', defaultObjVi: '', defaultAdv: 'um sechs Uhr', defaultAdvVi: 'lúc sáu giờ' }
    ];

    const IRREG = {
        fangen: ['fäng', 'fäng'],
        fahren: ['fähr', 'fähr'],
        sehen: ['sieh', 'sieh'],
        lesen: ['lies', 'lies'],
        laden: ['läd', 'läd']
    };

    function _duRegular(stem) {
        if (stem.endsWith('s') || stem.endsWith('ß') || stem.endsWith('z') || stem.endsWith('x')) {
            return stem + 't';
        }
        if (stem.endsWith('d') || stem.endsWith('t')) {
            return stem + 'est';
        }
        return stem + 'st';
    }

    function _tForm(stem) {
        return stem + (stem.endsWith('d') || stem.endsWith('t') ? 'et' : 't');
    }

    function conjSeparable(prefix, base, person) {
        const stem = base.endsWith('en') ? base.slice(0, -2) : base.slice(0, -1);
        let p = person;
        if (p === 'sie_f' || p === 'es') p = 'er';
        if (p === 'sie_pl' || p === 'Sie') p = 'sie';
        let v = '';
        if (p === 'ich') {
            v = stem + 'e';
        } else if (p === 'wir' || p === 'sie') {
            v = base;
        } else if (p === 'ihr') {
            v = _tForm(stem);
        } else if (IRREG[base]) {
            const gd = IRREG[base][0];
            const ge = IRREG[base][1];
            if (p === 'du') {
                v = (gd.endsWith('s') || gd.endsWith('ß') || gd.endsWith('z') || gd.endsWith('x')) ? gd + 't' : gd + 'st';
            } else {
                v = ge + 't';
            }
        } else {
            v = (p === 'du') ? _duRegular(stem) : _tForm(stem);
        }
        return [v, prefix];
    }

    // A5. PRAETERITUM
    const HABEN_PRAET = { ich: 'hatte', du: 'hattest', er: 'hatte', wir: 'hatten', ihr: 'hattet', sie: 'hatten' };
    const SEIN_PRAET = { ich: 'war', du: 'warst', er: 'war', wir: 'waren', ihr: 'wart', sie: 'waren' };
    const HABEN_PRAES = { ich: 'habe', du: 'hast', er: 'hat', wir: 'haben', ihr: 'habt', sie: 'haben' };
    const SEIN_PRAES = { ich: 'bin', du: 'bist', er: 'ist', wir: 'sind', ihr: 'seid', sie: 'sind' };

    // A6. TIME
    const ONES = [
        'null', 'ein', 'zwei', 'drei', 'vier', 'fünf', 'sechs', 'sieben', 'acht', 'neun',
        'zehn', 'elf', 'zwölf', 'dreizehn', 'vierzehn', 'fünfzehn', 'sechzehn', 'siebzehn', 'achtzehn', 'neunzehn'
    ];
    const TENS = { 20: 'zwanzig', 30: 'dreißig', 40: 'vierzig', 50: 'fünfzig' };

    function numWords(n) {
        if (n < 20) return ONES[n];
        const t = Math.floor(n / 10) * 10;
        const u = n % 10;
        return u === 0 ? TENS[t] : ONES[u] + 'und' + TENS[t];
    }

    function hourWord(h, standalone) {
        if (h === 1) return standalone ? 'eins' : 'ein';
        return numWords(h);
    }

    function timeFormell(h, m) {
        const hh = h === 0 ? 'null' : hourWord(h, false);
        return m === 0 ? `${hh} Uhr` : `${hh} Uhr ${numWords(m)}`;
    }

    function timeInformellVariants(h, m) {
        const h12 = (h % 12) || 12;
        const n12 = ((h + 1) % 12) || 12;
        const cur = hourWord(h12, true);
        const nxt = hourWord(n12, true);
        const full = hourWord(h12, false) + ' Uhr';
        const map = {
            0: [full],
            5: [`fünf nach ${cur}`],
            10: [`zehn nach ${cur}`],
            15: [`Viertel nach ${cur}`],
            20: [`zwanzig nach ${cur}`, `zehn vor halb ${nxt}`],
            25: [`fünf vor halb ${nxt}`, `fünfundzwanzig nach ${cur}`],
            30: [`halb ${nxt}`],
            35: [`fünf nach halb ${nxt}`, `fünfundzwanzig vor ${nxt}`],
            40: [`zwanzig vor ${nxt}`, `zehn nach halb ${nxt}`],
            45: [`Viertel vor ${nxt}`],
            50: [`zehn vor ${nxt}`],
            55: [`fünf vor ${nxt}`]
        };
        return map[m] || [];
    }

    // A7. VERB_NOUN_PAIRS + conjugation in Präsens
    const VERB_NOUN_PAIRS = {
        lesen: ['Buch', 'Zeitung', 'Brief', 'Heft'],
        sehen: ['Film', 'Foto', 'Bild'],
        kaufen: ['Haus', 'Fahrrad', 'Auto', 'Tisch', 'Stuhl', 'Lampe', 'Rucksack', 'Tasche', 'Computer', 'Käse', 'Brot', 'Kuchen', 'Apfel'],
        schreiben: ['Brief'],
        brauchen: ['Regenschirm', 'Heft', 'Kuli', 'Tasche', 'Schrank', 'Bett', 'Computer', 'Stuhl', 'Lampe'],
        besuchen: ['Museum', 'Oma', 'Opa', 'Freund', 'Freundin'],
        suchen: ['Bild', 'Lampe', 'Stuhl', 'Tasche', 'Rucksack', 'Kuli', 'Heft'],
        haben: ['Garten', 'Auto', 'Fahrrad', 'Computer', 'Hund', 'Katze', 'Bruder', 'Schwester', 'Termin'],
        essen: ['Apfel', 'Suppe', 'Kuchen', 'Käse', 'Brot'],
        nehmen: ['Suppe', 'Kuchen', 'Apfel', 'Tasche'],
        machen: ['Foto', 'Salat']
    };

    const AKK_VERB_CONJ = {
        lesen: { ich: 'lese', du: 'liest', er: 'liest', sie_f: 'liest', es: 'liest', wir: 'lesen', ihr: 'lest', sie_pl: 'lesen', Sie: 'lesen', vi: 'đọc' },
        sehen: { ich: 'sehe', du: 'siehst', er: 'sieht', sie_f: 'sieht', es: 'sieht', wir: 'sehen', ihr: 'seht', sie_pl: 'sehen', Sie: 'sehen', vi: 'xem' },
        kaufen: { ich: 'kaufe', du: 'kaufst', er: 'kauft', sie_f: 'kauft', es: 'kauft', wir: 'kaufen', ihr: 'kauft', sie_pl: 'kaufen', Sie: 'kaufen', vi: 'mua' },
        schreiben: { ich: 'schreibe', du: 'schreibst', er: 'schreibt', sie_f: 'schreibt', es: 'schreibt', wir: 'schreiben', ihr: 'schreibt', sie_pl: 'schreiben', Sie: 'schreiben', vi: 'viết' },
        brauchen: { ich: 'brauche', du: 'brauchst', er: 'braucht', sie_f: 'braucht', es: 'braucht', wir: 'brauchen', ihr: 'braucht', sie_pl: 'brauchen', Sie: 'brauchen', vi: 'cần' },
        besuchen: { ich: 'besuche', du: 'besuchst', er: 'besucht', sie_f: 'besucht', es: 'besucht', wir: 'besuchen', ihr: 'besucht', sie_pl: 'besuchen', Sie: 'besuchen', vi: 'thăm' },
        suchen: { ich: 'suche', du: 'suchst', er: 'sucht', sie_f: 'sucht', es: 'sucht', wir: 'suchen', ihr: 'sucht', sie_pl: 'suchen', Sie: 'suchen', vi: 'tìm' },
        haben: { ich: 'habe', du: 'hast', er: 'hat', sie_f: 'hat', es: 'hat', wir: 'haben', ihr: 'habt', sie_pl: 'haben', Sie: 'haben', vi: 'có' },
        essen: { ich: 'esse', du: 'isst', er: 'isst', sie_f: 'isst', es: 'isst', wir: 'essen', ihr: 'esst', sie_pl: 'essen', Sie: 'essen', vi: 'ăn' },
        nehmen: { ich: 'nehme', du: 'nimmst', er: 'nimmt', sie_f: 'nimmt', es: 'nimmt', wir: 'nehmen', ihr: 'nehmt', sie_pl: 'nehmen', Sie: 'nehmen', vi: 'lấy / gọi' },
        machen: { ich: 'mache', du: 'machst', er: 'macht', sie_f: 'macht', es: 'macht', wir: 'machen', ihr: 'macht', sie_pl: 'machen', Sie: 'machen', vi: 'làm / chụp' }
    };

    const PERSONS = [
        { id: 'ich', de: 'ich', capDe: 'Ich', baseKey: 'ich', vi: 'tôi', capVi: 'Tôi' },
        { id: 'du', de: 'du', capDe: 'Du', baseKey: 'du', vi: 'bạn', capVi: 'Bạn' },
        { id: 'er', de: 'er', capDe: 'Er', baseKey: 'er', vi: 'anh ấy', capVi: 'Anh ấy' },
        { id: 'sie_f', de: 'sie', capDe: 'Sie', baseKey: 'er', vi: 'cô ấy', capVi: 'Cô ấy' },
        { id: 'es', de: 'es', capDe: 'Es', baseKey: 'er', vi: 'nó', capVi: 'Nó' },
        { id: 'wir', de: 'wir', capDe: 'Wir', baseKey: 'wir', vi: 'chúng tôi', capVi: 'Chúng tôi' },
        { id: 'ihr', de: 'ihr', capDe: 'Ihr', baseKey: 'ihr', vi: 'các bạn', capVi: 'Các bạn' },
        { id: 'sie_pl', de: 'sie', capDe: 'Sie', baseKey: 'sie', vi: 'họ', capVi: 'Họ' },
        { id: 'Sie', de: 'Sie', capDe: 'Sie', baseKey: 'sie', vi: 'ngài', capVi: 'Ngài' }
    ];

    function pad2(n) {
        return String(n).padStart(2, '0');
    }

    function escapeHtml(s) {
        return String(s || '')
            .replace(/&/g, '&amp;')
            .replace(/</g, '&lt;')
            .replace(/>/g, '&gt;')
            .replace(/"/g, '&quot;');
    }

    function b14Speak(text) {
        const clean = String(text || '').replace(/\s+/g, ' ').trim();
        if (!clean) return;
        if (typeof root.speakGerman === 'function') {
            root.speakGerman(clean, 0.92);
        }
    }

    // =========================================================================
    // ĐỒNG HỒ KIM SVG CHUNG (dùng cho Sơ đồ V5, V6 và Bài tập Dạng 17 / 18)
    // =========================================================================

    function renderB14ClockSvg(hour, minute, showDigital = true, sizePx = 156) {
        const h12 = (hour % 12);
        const minAngle = minute * 6;
        const hourAngle = (h12 * 30) + (minute * 0.5);
        const cx = 80;
        const cy = 80;
        const r = 68;

        const minRad = (minAngle - 90) * Math.PI / 180;
        const hourRad = (hourAngle - 90) * Math.PI / 180;
        const mx = (cx + Math.cos(minRad) * 48).toFixed(1);
        const my = (cy + Math.sin(minRad) * 48).toFixed(1);
        const hx = (cx + Math.cos(hourRad) * 32).toFixed(1);
        const hy = (cy + Math.sin(hourRad) * 32).toFixed(1);

        let ticks = '';
        for (let k = 0; k < 12; k++) {
            const a = (k * 30 - 90) * Math.PI / 180;
            const x1 = (cx + Math.cos(a) * 58).toFixed(1);
            const y1 = (cy + Math.sin(a) * 58).toFixed(1);
            const x2 = (cx + Math.cos(a) * 63).toFixed(1);
            const y2 = (cy + Math.sin(a) * 63).toFixed(1);
            const nx = (cx + Math.cos(a) * 49).toFixed(1);
            const ny = (cy + Math.sin(a) * 49 + 3.5).toFixed(1);
            const num = k === 0 ? 12 : k;
            const major = (k % 3 === 0);
            ticks += `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${major ? '#4f46e5' : '#94a3b8'}" stroke-width="${major ? 2.5 : 1.5}" stroke-linecap="round"/>`;
            ticks += `<text x="${nx}" y="${ny}" text-anchor="middle" font-size="${major ? 10.5 : 8.5}" font-weight="${major ? 800 : 600}" fill="${major ? '#312e81' : '#64748b'}">${num}</text>`;
        }

        const digitalHtml = showDigital
            ? `<div class="inline-flex items-center gap-1.5 px-3 py-1 rounded-xl bg-slate-900 text-emerald-300 font-mono font-extrabold text-base tracking-wider shadow-xs border border-slate-700">${pad2(hour)}:${pad2(minute)}</div>`
            : '';

        return `
            <div class="inline-flex flex-col items-center gap-2">
                <svg viewBox="0 0 160 160" width="${sizePx}" height="${sizePx}" class="drop-shadow-xs select-none" aria-label="Đồng hồ ${pad2(hour)}:${pad2(minute)}">
                    <circle cx="${cx}" cy="${cy}" r="${r + 4}" fill="#e0e7ff"/>
                    <circle cx="${cx}" cy="${cy}" r="${r}" fill="#ffffff" stroke="#4f46e5" stroke-width="3.5"/>
                    ${ticks}
                    <line x1="${cx}" y1="${cy}" x2="${hx}" y2="${hy}" stroke="#1e293b" stroke-width="4.5" stroke-linecap="round"/>
                    <line x1="${cx}" y1="${cy}" x2="${mx}" y2="${my}" stroke="#4f46e5" stroke-width="2.8" stroke-linecap="round"/>
                    <circle cx="${cx}" cy="${cy}" r="4.5" fill="#e11d48"/>
                </svg>
                ${digitalHtml}
            </div>
        `;
    }

    // =========================================================================
    // 6 SƠ ĐỒ SVG TƯƠNG TÁC (V1 – V6) CHO PHẦN LÝ THUYẾT BÀI 14
    // =========================================================================

    function initV1Diagram() {
        const el = document.getElementById('b14-svg-v1');
        if (!el) return;

        const verbs = ['lesen', 'sehen', 'kaufen', 'schreiben', 'brauchen', 'besuchen', 'suchen', 'haben', 'essen', 'nehmen'];
        const presets = [
            { person: 'ich', verb: 'lesen', noun: 'Buch', art: 'indef' },
            { person: 'er', verb: 'kaufen', noun: 'Tisch', art: 'indef' },
            { person: 'du', verb: 'brauchen', noun: 'Regenschirm', art: 'indef' },
            { person: 'wir', verb: 'besuchen', noun: 'Museum', art: 'indef' },
            { person: 'ihr', verb: 'suchen', noun: 'Tasche', art: 'def' },
            { person: 'sie_pl', verb: 'haben', noun: 'Auto', art: 'neg' }
        ];
        const state = { person: 'ich', verb: 'lesen', noun: 'Buch', art: 'indef', presetIdx: 0 };

        function render() {
            const allowedNouns = (VERB_NOUN_PAIRS[state.verb] || ['Buch']).filter(w => NOUN_MAP[w]);
            if (!allowedNouns.includes(state.noun)) state.noun = allowedNouns[0];
            const n = NOUN_MAP[state.noun];
            const pObj = PERSONS.find(p => p.id === state.person) || PERSONS[0];
            const conj = AKK_VERB_CONJ[state.verb][state.person];
            const vVi = AKK_VERB_CONJ[state.verb].vi;

            let artForm = '';
            let artNom = '';
            let nounDe = n.word;
            let viObj = n.akkVi;
            if (state.art === 'def') {
                artNom = NOM_DEF[n.gender];
                artForm = AKK_DEF[n.gender];
                viObj = n.defVi;
            } else if (state.art === 'neg') {
                artNom = NOM_NEG[n.gender];
                artForm = AKK_NEG[n.gender];
                viObj = 'không ' + n.vi;
            } else {
                if (n.gender === 'pl') {
                    artNom = 'die';
                    artForm = 'die';
                    viObj = n.vi;
                } else {
                    artNom = NOM_INDEF[n.gender];
                    artForm = AKK_INDEF[n.gender];
                }
            }
            const sentence = `${pObj.capDe} ${conj} ${artForm} ${nounDe}.`;
            const trans = `${pObj.capVi} ${state.art === 'neg' ? 'không ' + vVi : vVi} ${state.art === 'neg' ? n.vi : viObj}.`;
            const changed = n.gender === 'm';

            const cols = [
                { g: 'm', title: 'Giống đực (der)', nom: state.art === 'def' ? 'der' : (state.art === 'neg' ? 'kein' : 'ein'), akk: state.art === 'def' ? 'den' : (state.art === 'neg' ? 'keinen' : 'einen'), ch: true },
                { g: 'f', title: 'Giống cái (die)', nom: state.art === 'def' ? 'die' : (state.art === 'neg' ? 'keine' : 'eine'), akk: state.art === 'def' ? 'die' : (state.art === 'neg' ? 'keine' : 'eine'), ch: false },
                { g: 'n', title: 'Giống trung (das)', nom: state.art === 'def' ? 'das' : (state.art === 'neg' ? 'kein' : 'ein'), akk: state.art === 'def' ? 'das' : (state.art === 'neg' ? 'kein' : 'ein'), ch: false },
                { g: 'pl', title: 'Số nhiều (die)', nom: state.art === 'neg' ? 'keine' : 'die', akk: state.art === 'neg' ? 'keine' : 'die', ch: false }
            ];

            el.innerHTML = `
                <div class="rounded-2xl border border-indigo-200 dark:border-indigo-700 bg-white dark:bg-slate-800 p-4 shadow-sm space-y-3">
                    <div class="flex flex-wrap items-center justify-between gap-2">
                        <div class="font-extrabold text-sm text-indigo-900 dark:text-indigo-200">⚙️ Sơ đồ V1: Máy lắp câu Akkusativ (Nominativ → Akkusativ)</div>
                        <div class="flex items-center gap-1.5">
                            <button type="button" data-v1-nav="-1" class="px-2 py-1 rounded-lg bg-slate-100 dark:bg-slate-700 text-xs font-bold text-slate-700 dark:text-slate-200 hover:bg-indigo-100 cursor-pointer">◀</button>
                            <span class="text-xs font-bold text-slate-600 dark:text-slate-300">${state.presetIdx + 1} / ${presets.length}</span>
                            <button type="button" data-v1-nav="1" class="px-2 py-1 rounded-lg bg-slate-100 dark:bg-slate-700 text-xs font-bold text-slate-700 dark:text-slate-200 hover:bg-indigo-100 cursor-pointer">▶</button>
                        </div>
                    </div>
                    <div class="grid grid-cols-2 sm:grid-cols-4 gap-2 text-xs">
                        <label class="flex flex-col gap-1 font-bold text-slate-700 dark:text-slate-200">Ngôi chủ ngữ:
                            <select data-v1-sel="person" class="px-2.5 py-1.5 rounded-lg border border-slate-300 dark:border-slate-600 bg-white dark:bg-slate-900 text-slate-800 dark:text-slate-100 font-semibold">
                                ${PERSONS.map(p => `<option value="${p.id}" ${p.id === state.person ? 'selected' : ''}>${p.de} (${p.vi})</option>`).join('')}
                            </select>
                        </label>
                        <label class="flex flex-col gap-1 font-bold text-slate-700 dark:text-slate-200">Động từ (+ Akk):
                            <select data-v1-sel="verb" class="px-2.5 py-1.5 rounded-lg border border-slate-300 dark:border-slate-600 bg-white dark:bg-slate-900 text-slate-800 dark:text-slate-100 font-semibold">
                                ${verbs.map(v => `<option value="${v}" ${v === state.verb ? 'selected' : ''}>${v} (${AKK_VERB_CONJ[v].vi})</option>`).join('')}
                            </select>
                        </label>
                        <label class="flex flex-col gap-1 font-bold text-slate-700 dark:text-slate-200">Danh từ hợp nghĩa:
                            <select data-v1-sel="noun" class="px-2.5 py-1.5 rounded-lg border border-slate-300 dark:border-slate-600 bg-white dark:bg-slate-900 text-slate-800 dark:text-slate-100 font-semibold">
                                ${allowedNouns.map(w => `<option value="${w}" ${w === state.noun ? 'selected' : ''}>${NOM_DEF[NOUN_MAP[w].gender]} ${w} (${NOUN_MAP[w].vi})</option>`).join('')}
                            </select>
                        </label>
                        <label class="flex flex-col gap-1 font-bold text-slate-700 dark:text-slate-200">Loại mạo từ:
                            <select data-v1-sel="art" class="px-2.5 py-1.5 rounded-lg border border-slate-300 dark:border-slate-600 bg-white dark:bg-slate-900 text-slate-800 dark:text-slate-100 font-semibold">
                                <option value="indef" ${state.art === 'indef' ? 'selected' : ''}>Không xác định (ein...)</option>
                                <option value="def" ${state.art === 'def' ? 'selected' : ''}>Xác định (der/die/das)</option>
                                <option value="neg" ${state.art === 'neg' ? 'selected' : ''}>Phủ định (kein...)</option>
                            </select>
                        </label>
                    </div>
                    <svg viewBox="0 0 640 120" class="w-full h-auto rounded-xl bg-slate-50 dark:bg-slate-900 border border-slate-200 dark:border-slate-700">
                        <rect x="10" y="10" width="136" height="100" rx="10" fill="#eef2ff" stroke="#818cf8" stroke-width="1.5"/>
                        <text x="78" y="34" text-anchor="middle" font-size="11" font-weight="700" fill="#4338ca">CHỦ NGỮ (Nom)</text>
                        <text x="78" y="65" text-anchor="middle" font-size="20" font-weight="800" fill="#1e1b4b">${pObj.capDe}</text>
                        <text x="78" y="90" text-anchor="middle" font-size="11" fill="#475569">Ai làm?</text>

                        <text x="160" y="65" text-anchor="middle" font-size="18" font-weight="800" fill="#6366f1">+</text>

                        <rect x="174" y="10" width="166" height="100" rx="10" fill="#ecfdf5" stroke="#34d399" stroke-width="1.5"/>
                        <text x="257" y="34" text-anchor="middle" font-size="11" font-weight="700" fill="#047857">ĐỘNG TỪ (V2)</text>
                        <text x="257" y="65" text-anchor="middle" font-size="20" font-weight="800" fill="#064e3b">${conj}</text>
                        <text x="257" y="90" text-anchor="middle" font-size="11" fill="#065f46">nguyên mẫu: ${state.verb}</text>

                        <text x="354" y="65" text-anchor="middle" font-size="18" font-weight="800" fill="#6366f1">+</text>

                        <rect x="368" y="10" width="262" height="100" rx="10" fill="${changed ? '#fff1f2' : '#f0f9ff'}" stroke="${changed ? '#f43f5e' : '#38bdf8'}" stroke-width="2"/>
                        <text x="499" y="34" text-anchor="middle" font-size="11" font-weight="800" fill="${changed ? '#be123c' : '#0369a1'}">TÂN NGỮ AKKUSATIV (Wen / Was?)</text>
                        <text x="499" y="65" text-anchor="middle" font-size="19" font-weight="800" fill="${changed ? '#9f1239' : '#0c4a6e'}">${artForm} ${nounDe}</text>
                        <text x="499" y="90" text-anchor="middle" font-size="11" font-weight="700" fill="${changed ? '#be123c' : '#0369a1'}">${changed ? `Giống đực ĐỔI: ${artNom} → ${artForm}` : `Giống ${n.gender === 'f' ? 'cái' : (n.gender === 'n' ? 'trung' : 'số nhiều')}: GIỮ NGUYÊN (${artNom})`}</text>
                    </svg>
                    <div class="grid grid-cols-4 gap-1.5 text-center text-xs">
                        ${cols.map(c => `
                            <div class="p-2 rounded-xl border ${c.g === n.gender ? (c.ch ? 'bg-rose-50 dark:bg-rose-950/40 border-rose-400 ring-2 ring-rose-300' : 'bg-sky-50 dark:bg-sky-950/40 border-sky-400 ring-2 ring-sky-300') : 'bg-slate-50 dark:bg-slate-900 border-slate-200 dark:border-slate-700 opacity-75'}">
                                <div class="font-bold text-[11px] text-slate-600 dark:text-slate-300">${c.title}</div>
                                <div class="mt-0.5 text-slate-500 dark:text-slate-400">Nom: <b>${c.nom}</b></div>
                                <div class="font-extrabold ${c.ch ? 'text-rose-600 dark:text-rose-300' : 'text-slate-800 dark:text-slate-100'}">Akk: ${c.akk}</div>
                            </div>
                        `).join('')}
                    </div>
                    <div class="p-3 rounded-xl bg-indigo-50 dark:bg-indigo-950/40 border border-indigo-200 dark:border-indigo-700 flex flex-wrap items-center justify-between gap-2">
                        <div>
                            <div class="text-sm font-extrabold text-indigo-950 dark:text-white">„${sentence}“</div>
                            <div class="text-xs text-slate-600 dark:text-slate-300">${trans}</div>
                        </div>
                        <button type="button" data-v1-speak="${escapeHtml(sentence)}" class="px-3 py-1.5 rounded-xl bg-blue-600 hover:bg-blue-700 text-white font-bold text-xs cursor-pointer">🔊 Nghe câu</button>
                    </div>
                </div>
            `;

            el.querySelectorAll('[data-v1-sel]').forEach(sel => {
                sel.addEventListener('change', (e) => {
                    state[sel.getAttribute('data-v1-sel')] = e.target.value;
                    render();
                });
            });
            el.querySelectorAll('[data-v1-nav]').forEach(btn => {
                btn.addEventListener('click', () => {
                    const delta = parseInt(btn.getAttribute('data-v1-nav'), 10);
                    state.presetIdx = (state.presetIdx + delta + presets.length) % presets.length;
                    Object.assign(state, presets[state.presetIdx]);
                    render();
                });
            });
            const spk = el.querySelector('[data-v1-speak]');
            if (spk) spk.addEventListener('click', () => b14Speak(sentence));
        }
        render();
    }

    function initV2Diagram() {
        const el = document.getElementById('b14-svg-v2');
        if (!el) return;

        const nouns = ['Garten', 'Wohnung', 'Zimmer', 'Eltern', 'Chef', 'Tasche', 'Auto', 'Kuli'];
        const presets = [
            { owner: 'wir', noun: 'Wohnung' },
            { owner: 'ihr', noun: 'Zimmer' },
            { owner: 'ihr', noun: 'Tasche' },
            { owner: 'sie_f', noun: 'Auto' },
            { owner: 'Sie', noun: 'Chef' },
            { owner: 'ich', noun: 'Eltern' }
        ];
        const state = { mode: 'wheel', owner: 'wir', noun: 'Wohnung', presetIdx: 0 };

        function render() {
            const n = NOUN_MAP[state.noun];
            const poss = possessive(state.owner, n.gender);
            const hasE = (n.gender === 'f' || n.gender === 'pl');
            const stemPart = state.owner === 'ihr' && hasE ? 'eur' : POSS_BASE[state.owner];
            const endPart = hasE ? 'e' : '';
            const ow = OWNER_LABELS[state.owner];
            const isPl = n.gender === 'pl';
            const verb = isPl ? 'sind' : 'ist';
            const adj = state.noun === 'Eltern' ? 'nett' : (n.gender === 'm' || n.gender === 'n' ? 'groß' : 'schön');
            const adjVi = state.noun === 'Eltern' ? 'tốt bụng' : (adj === 'groß' ? 'rộng/lớn' : 'đẹp');
            const sentDe = `${poss.charAt(0).toUpperCase() + poss.slice(1)} ${n.word} ${verb} ${adj}.`;
            const sentVi = `${n.vi.charAt(0).toUpperCase() + n.vi.slice(1)} ${ow.possVi} ${adjVi}.`;

            const ihrCards = `
                <div class="grid grid-cols-1 sm:grid-cols-3 gap-2 text-xs">
                    <div class="p-3 rounded-xl bg-amber-50 dark:bg-amber-950/40 border border-amber-300 dark:border-amber-700 space-y-1">
                        <div class="font-extrabold text-amber-900 dark:text-amber-200">1. ihr (nhỏ) = của cô ấy</div>
                        <div class="text-slate-700 dark:text-slate-300">Chủ sở hữu: <b>sie</b> (số ít)</div>
                        <div class="font-bold">„Ihr Buch / ihre Tasche“</div>
                        <button type="button" data-v2-spk="Ihr Buch ist neu. Ihre Tasche ist rot." class="mt-1 px-2.5 py-1 rounded-lg bg-blue-600 text-white font-bold cursor-pointer">🔊 Nghe</button>
                    </div>
                    <div class="p-3 rounded-xl bg-emerald-50 dark:bg-emerald-950/40 border border-emerald-300 dark:border-emerald-700 space-y-1">
                        <div class="font-extrabold text-emerald-900 dark:text-emerald-200">2. ihr (nhỏ) = của họ</div>
                        <div class="text-slate-700 dark:text-slate-300">Chủ sở hữu: <b>sie</b> (số nhiều)</div>
                        <div class="font-bold">„Ihr Haus / ihre Eltern“</div>
                        <button type="button" data-v2-spk="Ihr Haus ist groß. Ihre Eltern wohnen in Hue." class="mt-1 px-2.5 py-1 rounded-lg bg-blue-600 text-white font-bold cursor-pointer">🔊 Nghe</button>
                    </div>
                    <div class="p-3 rounded-xl bg-indigo-50 dark:bg-indigo-950/40 border border-indigo-300 dark:border-indigo-700 space-y-1">
                        <div class="font-extrabold text-indigo-900 dark:text-indigo-200">3. Ihr (VIẾT HOA) = của ngài</div>
                        <div class="text-slate-700 dark:text-slate-300">Chủ sở hữu: <b>Sie</b> (lịch sự)</div>
                        <div class="font-bold">„Ihr Kuli / Ihre Wohnung“</div>
                        <button type="button" data-v2-spk="Wie ist Ihre Telefonnummer? Ihr Kuli ist hier." class="mt-1 px-2.5 py-1 rounded-lg bg-blue-600 text-white font-bold cursor-pointer">🔊 Nghe</button>
                    </div>
                </div>
            `;

            el.innerHTML = `
                <div class="rounded-2xl border border-indigo-200 dark:border-indigo-700 bg-white dark:bg-slate-800 p-4 shadow-sm space-y-3">
                    <div class="flex flex-wrap items-center justify-between gap-2">
                        <div class="font-extrabold text-sm text-indigo-900 dark:text-indigo-200">🎡 Sơ đồ V2: Bánh xe sở hữu (Possessivartikel im Nominativ)</div>
                        <div class="flex items-center gap-1.5">
                            <button type="button" data-v2-mode="wheel" class="px-2.5 py-1 rounded-lg text-xs font-bold cursor-pointer ${state.mode === 'wheel' ? 'bg-indigo-600 text-white' : 'bg-slate-100 dark:bg-slate-700 text-slate-700 dark:text-slate-200'}">Bánh xe ghép</button>
                            <button type="button" data-v2-mode="ihr3" class="px-2.5 py-1 rounded-lg text-xs font-bold cursor-pointer ${state.mode === 'ihr3' ? 'bg-indigo-600 text-white' : 'bg-slate-100 dark:bg-slate-700 text-slate-700 dark:text-slate-200'}">3 nghĩa ihr / Ihr</button>
                            <button type="button" data-v2-nav="-1" class="px-2 py-1 rounded-lg bg-slate-100 dark:bg-slate-700 text-xs font-bold cursor-pointer">◀</button>
                            <span class="text-xs font-bold text-slate-600 dark:text-slate-300">${state.presetIdx + 1} / ${presets.length}</span>
                            <button type="button" data-v2-nav="1" class="px-2 py-1 rounded-lg bg-slate-100 dark:bg-slate-700 text-xs font-bold cursor-pointer">▶</button>
                        </div>
                    </div>
                    ${state.mode === 'ihr3' ? ihrCards : `
                        <div class="grid grid-cols-1 sm:grid-cols-2 gap-2 text-xs">
                            <label class="flex flex-col gap-1 font-bold text-slate-700 dark:text-slate-200">1. Chủ sở hữu (quyết định TỪ GỐC):
                                <select data-v2-sel="owner" class="px-2.5 py-1.5 rounded-lg border border-slate-300 dark:border-slate-600 bg-white dark:bg-slate-900 text-slate-800 dark:text-slate-100 font-semibold">
                                    ${Object.keys(POSS_BASE).map(k => `<option value="${k}" ${k === state.owner ? 'selected' : ''}>${OWNER_LABELS[k].label} → ${POSS_BASE[k]}-</option>`).join('')}
                                </select>
                            </label>
                            <label class="flex flex-col gap-1 font-bold text-slate-700 dark:text-slate-200">2. Danh từ bị sở hữu (quyết định ĐUÔI):
                                <select data-v2-sel="noun" class="px-2.5 py-1.5 rounded-lg border border-slate-300 dark:border-slate-600 bg-white dark:bg-slate-900 text-slate-800 dark:text-slate-100 font-semibold">
                                    ${nouns.map(w => `<option value="${w}" ${w === state.noun ? 'selected' : ''}>${NOM_DEF[NOUN_MAP[w].gender]} ${w} (${NOUN_MAP[w].gender.toUpperCase()} — ${NOUN_MAP[w].vi})</option>`).join('')}
                                </select>
                            </label>
                        </div>
                        <svg viewBox="0 0 640 130" class="w-full h-auto rounded-xl bg-slate-50 dark:bg-slate-900 border border-slate-200 dark:border-slate-700">
                            <circle cx="95" cy="65" r="52" fill="#eef2ff" stroke="#6366f1" stroke-width="2.5"/>
                            <text x="95" y="45" text-anchor="middle" font-size="10" font-weight="700" fill="#4338ca">CHỦ SỞ HỮU</text>
                            <text x="95" y="70" text-anchor="middle" font-size="17" font-weight="800" fill="#1e1b4b">${stemPart}-</text>
                            <text x="95" y="90" text-anchor="middle" font-size="10" fill="#475569">${ow.possVi}</text>

                            <text x="168" y="71" text-anchor="middle" font-size="22" font-weight="800" fill="#6366f1">+</text>

                            <circle cx="248" cy="65" r="52" fill="${hasE ? '#fff1f2' : '#ecfdf5'}" stroke="${hasE ? '#f43f5e' : '#10b981'}" stroke-width="2.5"/>
                            <text x="248" y="45" text-anchor="middle" font-size="10" font-weight="700" fill="${hasE ? '#be123c' : '#047857'}">VẬT BỊ SỞ HỮU</text>
                            <text x="248" y="69" text-anchor="middle" font-size="15" font-weight="800" fill="#0f172a">${n.word}</text>
                            <text x="248" y="90" text-anchor="middle" font-size="11" font-weight="800" fill="${hasE ? '#e11d48' : '#059669'}">${hasE ? 'f/PL → thêm -e' : 'm/n → đuôi Ø'}</text>

                            <text x="322" y="71" text-anchor="middle" font-size="22" font-weight="800" fill="#6366f1">⇒</text>

                            <rect x="346" y="18" width="280" height="94" rx="14" fill="#ffffff" stroke="#4f46e5" stroke-width="2.5"/>
                            <text x="486" y="42" text-anchor="middle" font-size="11" font-weight="700" fill="#4338ca">KẾT QUẢ GHÉP</text>
                            <text x="486" y="74" text-anchor="middle" font-size="22" font-weight="900" fill="#1e1b4b">${stemPart}<tspan fill="#e11d48">${endPart}</tspan> ${n.word}</text>
                            <text x="486" y="98" text-anchor="middle" font-size="11" fill="#475569">Chủ sở hữu → từ gốc · Danh từ → đuôi</text>
                        </svg>
                        <div class="p-3 rounded-xl bg-indigo-50 dark:bg-indigo-950/40 border border-indigo-200 dark:border-indigo-700 flex flex-wrap items-center justify-between gap-2">
                            <div>
                                <div class="text-sm font-extrabold text-indigo-950 dark:text-white">„${sentDe}“</div>
                                <div class="text-xs text-slate-600 dark:text-slate-300">${sentVi}</div>
                            </div>
                            <button type="button" data-v2-spk="${escapeHtml(sentDe)}" class="px-3 py-1.5 rounded-xl bg-blue-600 hover:bg-blue-700 text-white font-bold text-xs cursor-pointer">🔊 Nghe câu</button>
                        </div>
                    `}
                </div>
            `;

            el.querySelectorAll('[data-v2-mode]').forEach(btn => {
                btn.addEventListener('click', () => { state.mode = btn.getAttribute('data-v2-mode'); render(); });
            });
            el.querySelectorAll('[data-v2-sel]').forEach(sel => {
                sel.addEventListener('change', (e) => { state[sel.getAttribute('data-v2-sel')] = e.target.value; render(); });
            });
            el.querySelectorAll('[data-v2-nav]').forEach(btn => {
                btn.addEventListener('click', () => {
                    const delta = parseInt(btn.getAttribute('data-v2-nav'), 10);
                    state.presetIdx = (state.presetIdx + delta + presets.length) % presets.length;
                    state.mode = 'wheel';
                    Object.assign(state, presets[state.presetIdx]);
                    render();
                });
            });
            el.querySelectorAll('[data-v2-spk]').forEach(btn => {
                btn.addEventListener('click', () => b14Speak(btn.getAttribute('data-v2-spk')));
            });
        }
        render();
    }

    function initV3Diagram() {
        const el = document.getElementById('b14-svg-v3');
        if (!el) return;

        const presets = [
            { verbInf: 'anrufen', person: 'du', qMode: false },
            { verbInf: 'anfangen', person: 'er', qMode: false },
            { verbInf: 'einladen', person: 'du', qMode: false },
            { verbInf: 'vorlesen', person: 'ihr', qMode: false },
            { verbInf: 'einkaufen', person: 'du', qMode: true },
            { verbInf: 'mitkommen', person: 'du', qMode: true }
        ];
        const state = { verbInf: 'anrufen', person: 'ich', qMode: false, presetIdx: 0 };

        function render() {
            const vObj = SEPARABLE_VERBS.find(v => v.inf === state.verbInf) || SEPARABLE_VERBS[0];
            const pObj = PERSONS.find(p => p.id === state.person) || PERSONS[0];
            let subjDe = pObj.capDe;
            let subjLower = pObj.de;
            let subjVi = pObj.capVi;
            let conjPair = conjSeparable(vObj.prefix, vObj.base, state.person);

            if (vObj.defaultSubj) {
                subjDe = vObj.defaultSubj;
                subjLower = vObj.defaultSubj;
                subjVi = vObj.defaultSubjVi;
                conjPair = conjSeparable(vObj.prefix, vObj.base, 'er');
            }

            const vFin = conjPair[0];
            const pref = conjPair[1];
            const middleParts = [];
            if (vObj.defaultObj) middleParts.push(vObj.defaultObj);
            if (vObj.defaultAdv) middleParts.push(vObj.defaultAdv);
            const middleText = middleParts.join(' ');
            const capFin = vFin.charAt(0).toUpperCase() + vFin.slice(1);

            const sentDe = state.qMode
                ? `${capFin} ${subjLower} ${middleText} ${pref}?`.replace(/\s+/g, ' ')
                : `${subjDe} ${vFin} ${middleText} ${pref}.`.replace(/\s+/g, ' ');
            const viBody = `${subjVi} ${vObj.vi}${vObj.defaultObjVi ? ' ' + vObj.defaultObjVi : ''}${vObj.defaultAdvVi ? ' ' + vObj.defaultAdvVi : ''}`;
            const sentVi = state.qMode ? `Có phải ${viBody.toLowerCase()} không?` : `${viBody}.`;

            el.innerHTML = `
                <div class="rounded-2xl border border-indigo-200 dark:border-indigo-700 bg-white dark:bg-slate-800 p-4 shadow-sm space-y-3">
                    <div class="flex flex-wrap items-center justify-between gap-2">
                        <div class="font-extrabold text-sm text-indigo-900 dark:text-indigo-200">✂️ Sơ đồ V3: Khung câu động từ tách (Satzklammer)</div>
                        <div class="flex items-center gap-1.5">
                            <button type="button" data-v3-q="0" class="px-2.5 py-1 rounded-lg text-xs font-bold cursor-pointer ${!state.qMode ? 'bg-indigo-600 text-white' : 'bg-slate-100 dark:bg-slate-700 text-slate-700 dark:text-slate-200'}">Câu kể (.)</button>
                            <button type="button" data-v3-q="1" class="px-2.5 py-1 rounded-lg text-xs font-bold cursor-pointer ${state.qMode ? 'bg-indigo-600 text-white' : 'bg-slate-100 dark:bg-slate-700 text-slate-700 dark:text-slate-200'}">Câu hỏi (?)</button>
                            <button type="button" data-v3-nav="-1" class="px-2 py-1 rounded-lg bg-slate-100 dark:bg-slate-700 text-xs font-bold cursor-pointer">◀</button>
                            <span class="text-xs font-bold text-slate-600 dark:text-slate-300">${state.presetIdx + 1} / ${presets.length}</span>
                            <button type="button" data-v3-nav="1" class="px-2 py-1 rounded-lg bg-slate-100 dark:bg-slate-700 text-xs font-bold cursor-pointer">▶</button>
                        </div>
                    </div>
                    <div class="grid grid-cols-1 sm:grid-cols-2 gap-2 text-xs">
                        <label class="flex flex-col gap-1 font-bold text-slate-700 dark:text-slate-200">Chọn động từ tách (20 thẻ):
                            <select data-v3-sel="verbInf" class="px-2.5 py-1.5 rounded-lg border border-slate-300 dark:border-slate-600 bg-white dark:bg-slate-900 text-slate-800 dark:text-slate-100 font-semibold">
                                ${SEPARABLE_VERBS.map(v => `<option value="${v.inf}" ${v.inf === state.verbInf ? 'selected' : ''}>${v.prefix}|${v.base} (${v.vi})</option>`).join('')}
                            </select>
                        </label>
                        <label class="flex flex-col gap-1 font-bold text-slate-700 dark:text-slate-200">Chọn ngôi chia:
                            <select data-v3-sel="person" ${vObj.defaultSubj ? 'disabled' : ''} class="px-2.5 py-1.5 rounded-lg border border-slate-300 dark:border-slate-600 bg-white dark:bg-slate-900 text-slate-800 dark:text-slate-100 font-semibold disabled:opacity-60">
                                ${PERSONS.map(p => `<option value="${p.id}" ${p.id === state.person ? 'selected' : ''}>${p.de} (${p.vi})</option>`).join('')}
                            </select>
                        </label>
                    </div>
                    <svg viewBox="0 0 640 128" class="w-full h-auto rounded-xl bg-slate-50 dark:bg-slate-900 border border-slate-200 dark:border-slate-700">
                        <rect x="200" y="8" width="240" height="28" rx="8" fill="#fef3c7" stroke="#f59e0b" stroke-width="1.5"/>
                        <text x="320" y="26" text-anchor="middle" font-size="13" font-weight="800" fill="#92400e">Nguyên mẫu: ${vObj.prefix} + ${vObj.base} = ${vObj.inf}</text>
                        <path d="M 250 36 Q 210 46 210 54" fill="none" stroke="#10b981" stroke-width="2"/>
                        <path d="M 390 36 Q 555 46 565 54" fill="none" stroke="#e11d48" stroke-width="2"/>

                        <rect x="14" y="54" width="120" height="60" rx="10" fill="#eef2ff" stroke="#818cf8" stroke-width="1.5"/>
                        <text x="74" y="73" text-anchor="middle" font-size="10" font-weight="700" fill="#4338ca">${state.qMode ? 'VỊ TRÍ 1 (Hỏi)' : 'VỊ TRÍ 1 (Chủ ngữ)'}</text>
                        <text x="74" y="99" text-anchor="middle" font-size="16" font-weight="800" fill="#1e1b4b">${state.qMode ? capFin : subjDe}</text>

                        <rect x="144" y="54" width="125" height="60" rx="10" fill="#ecfdf5" stroke="#10b981" stroke-width="2"/>
                        <text x="206" y="73" text-anchor="middle" font-size="10" font-weight="700" fill="#047857">${state.qMode ? 'CHỦ NGỮ' : 'VỊ TRÍ 2 (Động từ)'}</text>
                        <text x="206" y="99" text-anchor="middle" font-size="16" font-weight="800" fill="#065f46">${state.qMode ? subjLower : vFin}</text>

                        <rect x="279" y="54" width="222" height="60" rx="10" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
                        <text x="390" y="73" text-anchor="middle" font-size="10" font-weight="700" fill="#475569">PHẦN GIỮA (Tân ngữ / Giờ)</text>
                        <text x="390" y="99" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">${middleText}</text>

                        <rect x="511" y="54" width="115" height="60" rx="10" fill="#fff1f2" stroke="#e11d48" stroke-width="2"/>
                        <text x="568" y="73" text-anchor="middle" font-size="10" font-weight="800" fill="#be123c">CUỐI CÂU (Tiền tố)</text>
                        <text x="568" y="99" text-anchor="middle" font-size="17" font-weight="900" fill="#9f1239">${pref}${state.qMode ? '?' : '.'}</text>
                    </svg>
                    <div class="p-3 rounded-xl bg-indigo-50 dark:bg-indigo-950/40 border border-indigo-200 dark:border-indigo-700 flex flex-wrap items-center justify-between gap-2">
                        <div>
                            <div class="text-sm font-extrabold text-indigo-950 dark:text-white">„${sentDe}“ <span class="text-xs font-semibold text-slate-500 ml-2">(Perfekt: ${vObj.perfekt})</span></div>
                            <div class="text-xs text-slate-600 dark:text-slate-300">${sentVi}</div>
                        </div>
                        <button type="button" data-v3-spk="${escapeHtml(sentDe)}" class="px-3 py-1.5 rounded-xl bg-blue-600 hover:bg-blue-700 text-white font-bold text-xs cursor-pointer">🔊 Nghe câu</button>
                    </div>
                </div>
            `;

            el.querySelectorAll('[data-v3-q]').forEach(b => b.addEventListener('click', () => { state.qMode = b.getAttribute('data-v3-q') === '1'; render(); }));
            el.querySelectorAll('[data-v3-sel]').forEach(s => s.addEventListener('change', e => { state[s.getAttribute('data-v3-sel')] = e.target.value; render(); }));
            el.querySelectorAll('[data-v3-nav]').forEach(b => b.addEventListener('click', () => {
                const d = parseInt(b.getAttribute('data-v3-nav'), 10);
                state.presetIdx = (state.presetIdx + d + presets.length) % presets.length;
                Object.assign(state, presets[state.presetIdx]);
                render();
            }));
            const spk = el.querySelector('[data-v3-spk]');
            if (spk) spk.addEventListener('click', () => b14Speak(sentDe));
        }
        render();
    }

    function initV4Diagram() {
        const el = document.getElementById('b14-svg-v4');
        if (!el) return;

        const presets = [
            { verb: 'sein', person: 'ich' },
            { verb: 'sein', person: 'du' },
            { verb: 'sein', person: 'ihr' },
            { verb: 'haben', person: 'er' },
            { verb: 'haben', person: 'wir' },
            { verb: 'sein', person: 'sie_pl' }
        ];
        const state = { verb: 'sein', person: 'ich', presetIdx: 0 };

        function render() {
            const pObj = PERSONS.find(p => p.id === state.person) || PERSONS[0];
            const bKey = pObj.baseKey;
            const praes = state.verb === 'haben' ? HABEN_PRAES[bKey] : SEIN_PRAES[bKey];
            const praet = state.verb === 'haben' ? HABEN_PRAET[bKey] : SEIN_PRAET[bKey];
            const objDe = state.verb === 'haben' ? 'Fieber' : 'krank';
            const objVi = state.verb === 'haben' ? 'bị sốt' : 'bị ốm';
            const pastSent = `Gestern ${praet} ${pObj.de === 'Sie' ? 'Sie' : pObj.de} ${objDe}.`;
            const presSent = `Heute ${praes} ${pObj.de === 'Sie' ? 'Sie' : pObj.de} wieder fit.`;
            const pastVi = `Hôm qua ${pObj.vi} đã ${objVi}.`;
            const presVi = `Hôm nay ${pObj.vi} đã khỏe lại.`;

            const tableKeys = ['ich', 'du', 'er', 'wir', 'ihr', 'sie'];
            const labels = { ich: 'ich', du: 'du', er: 'er/sie/es', wir: 'wir', ihr: 'ihr', sie: 'sie/Sie' };

            el.innerHTML = `
                <div class="rounded-2xl border border-indigo-200 dark:border-indigo-700 bg-white dark:bg-slate-800 p-4 shadow-sm space-y-3">
                    <div class="flex flex-wrap items-center justify-between gap-2">
                        <div class="font-extrabold text-sm text-indigo-900 dark:text-indigo-200">⏳ Sơ đồ V4: Dòng thời gian Präsens ↔ Präteritum</div>
                        <div class="flex items-center gap-1.5">
                            <button type="button" data-v4-verb="sein" class="px-2.5 py-1 rounded-lg text-xs font-bold cursor-pointer ${state.verb === 'sein' ? 'bg-indigo-600 text-white' : 'bg-slate-100 dark:bg-slate-700 text-slate-700 dark:text-slate-200'}">sein → war</button>
                            <button type="button" data-v4-verb="haben" class="px-2.5 py-1 rounded-lg text-xs font-bold cursor-pointer ${state.verb === 'haben' ? 'bg-indigo-600 text-white' : 'bg-slate-100 dark:bg-slate-700 text-slate-700 dark:text-slate-200'}">haben → hatte</button>
                            <button type="button" data-v4-nav="-1" class="px-2 py-1 rounded-lg bg-slate-100 dark:bg-slate-700 text-xs font-bold cursor-pointer">◀</button>
                            <span class="text-xs font-bold text-slate-600 dark:text-slate-300">${state.presetIdx + 1} / ${presets.length}</span>
                            <button type="button" data-v4-nav="1" class="px-2 py-1 rounded-lg bg-slate-100 dark:bg-slate-700 text-xs font-bold cursor-pointer">▶</button>
                        </div>
                    </div>
                    <div class="flex flex-wrap gap-1.5">
                        ${PERSONS.map(p => `<button type="button" data-v4-person="${p.id}" class="px-2.5 py-1 rounded-lg text-xs font-bold cursor-pointer ${p.id === state.person ? 'bg-emerald-600 text-white' : 'bg-slate-100 dark:bg-slate-700 text-slate-700 dark:text-slate-200'}">${p.de}</button>`).join('')}
                    </div>
                    <svg viewBox="0 0 640 110" class="w-full h-auto rounded-xl bg-slate-50 dark:bg-slate-900 border border-slate-200 dark:border-slate-700">
                        <line x1="70" y1="55" x2="570" y2="55" stroke="#94a3b8" stroke-width="3" stroke-dasharray="6,4"/>
                        <rect x="30" y="16" width="240" height="78" rx="12" fill="#fff1f2" stroke="#e11d48" stroke-width="2"/>
                        <text x="150" y="38" text-anchor="middle" font-size="11" font-weight="800" fill="#be123c">◀ GESTERN (Präteritum)</text>
                        <text x="150" y="64" text-anchor="middle" font-size="20" font-weight="900" fill="#881337">${pObj.de} ${praet}</text>
                        <text x="150" y="83" text-anchor="middle" font-size="10" fill="#9f1239">Quá khứ đã xảy ra</text>

                        <circle cx="320" cy="55" r="16" fill="#6366f1"/>
                        <text x="320" y="60" text-anchor="middle" font-size="14" font-weight="900" fill="#ffffff">↔</text>

                        <rect x="370" y="16" width="240" height="78" rx="12" fill="#ecfdf5" stroke="#10b981" stroke-width="2"/>
                        <text x="490" y="38" text-anchor="middle" font-size="11" font-weight="800" fill="#047857">HEUTE (Präsens) ▶</text>
                        <text x="490" y="64" text-anchor="middle" font-size="20" font-weight="900" fill="#064e3b">${pObj.de} ${praes}</text>
                        <text x="490" y="83" text-anchor="middle" font-size="10" fill="#065f46">Hiện tại đang diễn ra</text>
                    </svg>
                    <div class="grid grid-cols-3 sm:grid-cols-6 gap-1.5 text-center text-xs">
                        ${tableKeys.map(tk => {
                            const fPres = state.verb === 'haben' ? HABEN_PRAES[tk] : SEIN_PRAES[tk];
                            const fPraet = state.verb === 'haben' ? HABEN_PRAET[tk] : SEIN_PRAET[tk];
                            const active = tk === bKey;
                            return `<div class="p-2 rounded-xl border ${active ? 'bg-indigo-50 dark:bg-indigo-950/40 border-indigo-500 ring-2 ring-indigo-300' : 'bg-slate-50 dark:bg-slate-900 border-slate-200 dark:border-slate-700'}">
                                <div class="font-bold text-slate-600 dark:text-slate-300">${labels[tk]}</div>
                                <div class="text-emerald-700 dark:text-emerald-300">${fPres}</div>
                                <div class="font-extrabold text-rose-600 dark:text-rose-300">${fPraet}</div>
                            </div>`;
                        }).join('')}
                    </div>
                    <div class="p-3 rounded-xl bg-indigo-50 dark:bg-indigo-950/40 border border-indigo-200 dark:border-indigo-700 flex flex-wrap items-center justify-between gap-2">
                        <div class="text-xs space-y-0.5">
                            <div class="text-sm font-extrabold text-rose-900 dark:text-rose-200">„${pastSent}“ <span class="font-normal text-slate-600 dark:text-slate-300">→ ${pastVi}</span></div>
                            <div class="font-bold text-emerald-800 dark:text-emerald-300">„${presSent}“ <span class="font-normal text-slate-600 dark:text-slate-300">→ ${presVi}</span></div>
                        </div>
                        <button type="button" data-v4-spk="${escapeHtml(pastSent + ' ' + presSent)}" class="px-3 py-1.5 rounded-xl bg-blue-600 hover:bg-blue-700 text-white font-bold text-xs cursor-pointer">🔊 Nghe cặp câu</button>
                    </div>
                </div>
            `;

            el.querySelectorAll('[data-v4-verb]').forEach(b => b.addEventListener('click', () => { state.verb = b.getAttribute('data-v4-verb'); render(); }));
            el.querySelectorAll('[data-v4-person]').forEach(b => b.addEventListener('click', () => { state.person = b.getAttribute('data-v4-person'); render(); }));
            el.querySelectorAll('[data-v4-nav]').forEach(b => b.addEventListener('click', () => {
                const d = parseInt(b.getAttribute('data-v4-nav'), 10);
                state.presetIdx = (state.presetIdx + d + presets.length) % presets.length;
                Object.assign(state, presets[state.presetIdx]);
                render();
            }));
            const spk = el.querySelector('[data-v4-spk]');
            if (spk) spk.addEventListener('click', () => b14Speak(pastSent + ' ' + presSent));
        }
        render();
    }

    function initV5Diagram() {
        const el = document.getElementById('b14-svg-v5');
        if (!el) return;

        const presets = [
            { h: 7, m: 30 },
            { h: 3, m: 45 },
            { h: 9, m: 20 },
            { h: 1, m: 30 },
            { h: 4, m: 55 },
            { h: 13, m: 0 },
            { h: 8, m: 35 }
        ];
        const state = { h: 7, m: 30, presetIdx: 0 };

        function render() {
            const formell = timeFormell(state.h, state.m);
            const informellList = timeInformellVariants(state.h, state.m);
            const fullFormell = `Es ist ${formell}.`;
            const fullInformell = `Es ist ${informellList[0]}.`;

            el.innerHTML = `
                <div class="rounded-2xl border border-indigo-200 dark:border-indigo-700 bg-white dark:bg-slate-800 p-4 shadow-sm space-y-3">
                    <div class="flex flex-wrap items-center justify-between gap-2">
                        <div class="font-extrabold text-sm text-indigo-900 dark:text-indigo-200">🕒 Sơ đồ V5: Đồng hồ tương tác (formell &amp; informell)</div>
                        <div class="flex items-center gap-1.5">
                            <button type="button" data-v5-nav="-1" class="px-2 py-1 rounded-lg bg-slate-100 dark:bg-slate-700 text-xs font-bold cursor-pointer">◀</button>
                            <span class="text-xs font-bold text-slate-600 dark:text-slate-300">${state.presetIdx + 1} / ${presets.length}</span>
                            <button type="button" data-v5-nav="1" class="px-2 py-1 rounded-lg bg-slate-100 dark:bg-slate-700 text-xs font-bold cursor-pointer">▶</button>
                        </div>
                    </div>
                    <div class="flex flex-col sm:flex-row items-center gap-5">
                        <div class="shrink-0">${renderB14ClockSvg(state.h, state.m, true, 168)}</div>
                        <div class="flex-1 w-full space-y-3">
                            <div class="grid grid-cols-2 gap-2 text-xs">
                                <label class="flex flex-col gap-1 font-bold text-slate-700 dark:text-slate-200">Chọn giờ (0–23h):
                                    <select data-v5-sel="h" class="px-2.5 py-1.5 rounded-lg border border-slate-300 dark:border-slate-600 bg-white dark:bg-slate-900 text-slate-800 dark:text-slate-100 font-semibold">
                                        ${Array.from({ length: 24 }, (_, k) => `<option value="${k}" ${k === state.h ? 'selected' : ''}>${pad2(k)} giờ</option>`).join('')}
                                    </select>
                                </label>
                                <label class="flex flex-col gap-1 font-bold text-slate-700 dark:text-slate-200">Chọn phút (bước 5):
                                    <select data-v5-sel="m" class="px-2.5 py-1.5 rounded-lg border border-slate-300 dark:border-slate-600 bg-white dark:bg-slate-900 text-slate-800 dark:text-slate-100 font-semibold">
                                        ${Array.from({ length: 12 }, (_, k) => k * 5).map(m => `<option value="${m}" ${m === state.m ? 'selected' : ''}>:${pad2(m)} phút</option>`).join('')}
                                    </select>
                                </label>
                            </div>
                            <div class="p-3 rounded-xl bg-sky-50 dark:bg-sky-950/40 border border-sky-200 dark:border-sky-700 flex items-center justify-between gap-2">
                                <div>
                                    <div class="text-[11px] font-extrabold uppercase text-sky-700 dark:text-sky-300">Cách 1: Formell (24 giờ)</div>
                                    <div class="text-sm font-extrabold text-slate-900 dark:text-white">${fullFormell}</div>
                                </div>
                                <button type="button" data-v5-spk="${escapeHtml(fullFormell)}" class="px-3 py-1.5 rounded-xl bg-blue-600 text-white text-xs font-bold cursor-pointer">🔊 Nghe</button>
                            </div>
                            <div class="p-3 rounded-xl bg-emerald-50 dark:bg-emerald-950/40 border border-emerald-200 dark:border-emerald-700 flex items-center justify-between gap-2">
                                <div>
                                    <div class="text-[11px] font-extrabold uppercase text-emerald-700 dark:text-emerald-300">Cách 2: Informell (12 giờ)</div>
                                    <div class="text-sm font-extrabold text-slate-900 dark:text-white">${informellList.map(v => `Es ist ${v}.`).join(' / ')}</div>
                                </div>
                                <button type="button" data-v5-spk="${escapeHtml(fullInformell)}" class="px-3 py-1.5 rounded-xl bg-emerald-600 text-white text-xs font-bold cursor-pointer">🔊 Nghe</button>
                            </div>
                        </div>
                    </div>
                </div>
            `;

            el.querySelectorAll('[data-v5-sel]').forEach(s => {
                s.addEventListener('change', e => {
                    state[s.getAttribute('data-v5-sel')] = parseInt(e.target.value, 10);
                    render();
                });
            });
            el.querySelectorAll('[data-v5-nav]').forEach(b => b.addEventListener('click', () => {
                const d = parseInt(b.getAttribute('data-v5-nav'), 10);
                state.presetIdx = (state.presetIdx + d + presets.length) % presets.length;
                state.h = presets[state.presetIdx].h;
                state.m = presets[state.presetIdx].m;
                render();
            }));
            el.querySelectorAll('[data-v5-spk]').forEach(b => b.addEventListener('click', () => b14Speak(b.getAttribute('data-v5-spk'))));
        }
        render();
    }

    function initV6Diagram() {
        const el = document.getElementById('b14-svg-v6');
        if (!el) return;

        const stops = [
            { h: 6, m: 30, label: '06:30', de: 'Um halb sieben steht Familie Nguyen auf.', vi: 'Lúc 6 giờ 30 cả nhà Nguyen thức dậy.', tts: 'Um halb sieben steht Familie Nguyen auf.' },
            { h: 7, m: 15, label: '07:15', de: 'Um Viertel nach sieben kauft Herr Nguyen Brot und Käse ein.', vi: 'Lúc 7 giờ 15 ông Nguyen mua bánh mì và phô mai.', tts: 'Um Viertel nach sieben kauft Herr Nguyen Brot und Käse ein.' },
            { h: 8, m: 0, label: '08:00', de: 'Um acht Uhr fährt Frau Nguyen ins Büro und fängt ihre Arbeit an.', vi: 'Lúc 8 giờ bà Nguyen đến văn phòng và bắt đầu công việc.', tts: 'Um acht Uhr fährt Frau Nguyen ins Büro und fängt ihre Arbeit an.' },
            { h: 16, m: 45, label: '16:45', de: 'Um Viertel vor fünf holt Herr Nguyen seine Tochter ab.', vi: 'Lúc 4 giờ 45 chiều ông Nguyen đón con gái.', tts: 'Um Viertel vor fünf holt Herr Nguyen seine Tochter ab.' },
            { h: 19, m: 30, label: '19:30', de: 'Um halb acht essen alle zusammen eine Suppe und einen Salat.', vi: 'Lúc 7 giờ rưỡi tối cả nhà cùng ăn súp và sa-lát.', tts: 'Um halb acht essen alle zusammen eine Suppe und einen Salat.' },
            { h: 21, m: 0, label: '21:00', de: 'Um neun Uhr am Abend liest die Mutter ihrer Tochter ein Buch vor.', vi: 'Lúc 9 giờ tối người mẹ đọc sách cho con gái nghe.', tts: 'Um neun Uhr am Abend liest die Mutter ihrer Tochter ein Buch vor.' }
        ];
        const state = { idx: 0 };

        function render() {
            const s = stops[state.idx];
            const formell = timeFormell(s.h, s.m);
            const informell = timeInformellVariants(s.h, s.m)[0];
            const fullDayTts = stops.map(x => x.tts).join(' ');

            el.innerHTML = `
                <div class="rounded-2xl border border-indigo-200 dark:border-indigo-700 bg-white dark:bg-slate-800 p-4 shadow-sm space-y-3">
                    <div class="flex flex-wrap items-center justify-between gap-2">
                        <div class="font-extrabold text-sm text-indigo-900 dark:text-indigo-200">🗓️ Sơ đồ V6: Một ngày của gia đình Nguyen</div>
                        <div class="flex items-center gap-1.5">
                            <button type="button" data-v6-spk="${escapeHtml(fullDayTts)}" class="px-2.5 py-1 rounded-lg bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-bold cursor-pointer">🔊 Nghe cả ngày</button>
                            <button type="button" data-v6-nav="-1" class="px-2 py-1 rounded-lg bg-slate-100 dark:bg-slate-700 text-xs font-bold cursor-pointer">◀</button>
                            <span class="text-xs font-bold text-slate-600 dark:text-slate-300">${state.idx + 1} / ${stops.length}</span>
                            <button type="button" data-v6-nav="1" class="px-2 py-1 rounded-lg bg-slate-100 dark:bg-slate-700 text-xs font-bold cursor-pointer">▶</button>
                        </div>
                    </div>
                    <svg viewBox="0 0 640 84" class="w-full h-auto rounded-xl bg-slate-50 dark:bg-slate-900 border border-slate-200 dark:border-slate-700">
                        <line x1="48" y1="36" x2="592" y2="36" stroke="#cbd5e1" stroke-width="4" stroke-linecap="round"/>
                        ${stops.map((st, idx) => {
                            const x = 48 + idx * 108.8;
                            const active = idx === state.idx;
                            return `<g data-v6-stop="${idx}" class="cursor-pointer">
                                <circle cx="${x}" cy="36" r="${active ? 16 : 12}" fill="${active ? '#4f46e5' : '#ffffff'}" stroke="${active ? '#312e81' : '#6366f1'}" stroke-width="2.5"/>
                                <text x="${x}" y="40" text-anchor="middle" font-size="10" font-weight="800" fill="${active ? '#ffffff' : '#312e81'}">${idx + 1}</text>
                                <text x="${x}" y="68" text-anchor="middle" font-size="11" font-weight="${active ? 900 : 700}" fill="${active ? '#4338ca' : '#64748b'}">${st.label}</text>
                            </g>`;
                        }).join('')}
                    </svg>
                    <div class="p-3 rounded-xl bg-indigo-50 dark:bg-indigo-950/40 border border-indigo-200 dark:border-indigo-700 flex flex-col sm:flex-row items-center gap-4">
                        <div class="shrink-0">${renderB14ClockSvg(s.h, s.m, false, 110)}</div>
                        <div class="flex-1 space-y-1">
                            <div class="text-xs font-extrabold text-indigo-700 dark:text-indigo-300">Mốc ${s.label} — Formell: <b>${formell}</b> · Informell: <b>${informell}</b></div>
                            <div class="text-sm font-extrabold text-slate-900 dark:text-white">„${s.de}“</div>
                            <div class="text-xs text-slate-600 dark:text-slate-300">${s.vi}</div>
                        </div>
                        <button type="button" data-v6-spk="${escapeHtml(s.tts)}" class="px-3 py-1.5 rounded-xl bg-blue-600 text-white text-xs font-bold cursor-pointer shrink-0">🔊 Nghe</button>
                    </div>
                </div>
            `;

            el.querySelectorAll('[data-v6-stop]').forEach(g => {
                g.addEventListener('click', () => { state.idx = parseInt(g.getAttribute('data-v6-stop'), 10); render(); });
            });
            el.querySelectorAll('[data-v6-nav]').forEach(b => b.addEventListener('click', () => {
                const d = parseInt(b.getAttribute('data-v6-nav'), 10);
                state.idx = (state.idx + d + stops.length) % stops.length;
                render();
            }));
            el.querySelectorAll('[data-v6-spk]').forEach(b => b.addEventListener('click', () => b14Speak(b.getAttribute('data-v6-spk'))));
        }
        render();
    }

    function initOnTapA1SvgDiagrams() {
        initV1Diagram();
        initV2Diagram();
        initV3Diagram();
        initV4Diagram();
        initV5Diagram();
        initV6Diagram();
    }

    // =========================================================================
    // CHUẨN HÓA & BỘ CHẤM THÔNG MINH (Dạng 15, 16, 17, 18 & Dịch Đức → Việt)
    // =========================================================================

    function normalizeGermanInput(str, stripTrailingPunct = true) {
        let s = String(str || '').trim().toLowerCase()
            .replace(/ß/g, 'ss')
            .replace(/ä/g, 'ae')
            .replace(/ö/g, 'oe')
            .replace(/ü/g, 'ue')
            .replace(/[„“"']/g, '')
            .replace(/\s+/g, ' ')
            .trim();
        if (stripTrailingPunct) {
            s = s.replace(/[.!?,;:]+$/g, '').trim();
        }
        return s;
    }

    function normViText(str) {
        return String(str || '')
            .toLowerCase()
            .replace(/đ/g, 'd')
            .normalize('NFD')
            .replace(/[\u0300-\u036f]/g, '')
            .replace(/[„“"'()[\].,!?;:/-]/g, ' ')
            .replace(/\s+/g, ' ')
            .trim();
    }

    function b14CheckGermanAnswers(userAnswer, acceptedList) {
        const nu = normalizeGermanInput(userAnswer, true);
        if (!nu) return false;
        return (acceptedList || []).some(acc => normalizeGermanInput(acc, true) === nu);
    }

    function b14CheckTimeAnswer(userAnswer, hour, minute, mode, extraAccepted) {
        const expected = [];
        if (mode === 'formell') {
            const f = timeFormell(hour, minute);
            expected.push(f, `Es ist ${f}`, `Es ist ${f}.`);
        } else {
            const infs = timeInformellVariants(hour, minute);
            infs.forEach(inf => {
                expected.push(inf, `Es ist ${inf}`, `Es ist ${inf}.`);
            });
        }
        if (Array.isArray(extraAccepted)) {
            extraAccepted.forEach(a => expected.push(a));
        }
        return b14CheckGermanAnswers(userAnswer, expected);
    }

    function b14EvaluateDeToVi(userAnswer, ex) {
        const nu = normViText(userAnswer);
        if (!nu) return false;
        let extra = {};
        try {
            extra = typeof ex.extra_data === 'string' ? JSON.parse(ex.extra_data) : (ex.extra_data || {});
        } catch (e) {}
        const candidates = [ex.correct_answer, ...(extra.accepted_answers || [])].filter(Boolean);
        if (candidates.some(c => normViText(c) === nu)) return true;
        // Token overlap tolerance for Vietnamese translation sentences
        for (const c of candidates) {
            const refTokens = normViText(c).split(' ').filter(w => w.length >= 2);
            const uTokens = new Set(nu.split(' '));
            if (refTokens.length >= 2) {
                const hits = refTokens.filter(t => uTokens.has(t)).length;
                if (hits / refTokens.length >= 0.72) return true;
            }
        }
        return false;
    }

    // =========================================================================
    // BỘ SINH ĐỀ NGẪU NHIÊN VÔ HẠN (SEEDED PRNG + ENGINE E1–E7)
    // =========================================================================

    function makeRng(seed) {
        let s = (Number(seed) >>> 0) || 123456789;
        return function next() {
            s = (s + 0x6D2B79F5) | 0;
            let t = Math.imul(s ^ (s >>> 15), 1 | s);
            t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
            return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
        };
    }

    function pick(rng, arr) {
        return arr[Math.floor(rng() * arr.length)];
    }

    function shuffleWithRng(rng, arr) {
        const copy = arr.slice();
        for (let i = copy.length - 1; i > 0; i--) {
            const j = Math.floor(rng() * (i + 1));
            const tmp = copy[i];
            copy[i] = copy[j];
            copy[j] = tmp;
        }
        return copy;
    }

    const DIST_B14 = [
        ['trac_nghiem', 16],
        ['dien_khuyet', 16],
        ['dich_nghia_vd', 6],
        ['dich_nghia_dv', 6],
        ['noi_o', 8],
        ['dien_tao_cau', 10],
        ['nghe_dien', 10],
        ['dich_cau_vd', 8],
        ['dich_cau_dv', 8],
        ['sap_xep_cau', 10],
        ['phan_loai_giong', 4],
        ['tim_loi_sai', 10],
        ['dung_sai', 6],
        ['hoi_thoai_sap_xep', 4],
        ['phan_loai_cach', 6],
        ['viet_lai_dong_tu_tach', 8],
        ['dong_ho_chon_gio', 6],
        ['viet_gio_bang_chu', 8]
    ];

    const PRAET_OBJECTS_HABEN = [
        { de: 'Fieber', vi: 'bị sốt' },
        { de: 'Urlaub', vi: 'có kỳ nghỉ phép' },
        { de: 'Zeit', vi: 'có thời gian' },
        { de: 'Arbeit', vi: 'có công việc' },
        { de: 'Unterricht', vi: 'có tiết học' },
        { de: 'Spaß', vi: 'có niềm vui' },
        { de: 'Stress', vi: 'bị căng thẳng' },
        { de: 'Besuch', vi: 'có khách đến thăm' },
        { de: 'frei', vi: 'được nghỉ' }
    ];

    const PRAET_PRED_SEIN = [
        { de: 'krank', vi: 'bị ốm' },
        { de: 'müde', vi: 'mệt mỏi' },
        { de: 'zu Hause', vi: 'ở nhà' },
        { de: 'im Büro', vi: 'ở văn phòng' },
        { de: 'im Kino', vi: 'ở rạp chiếu phim' },
        { de: 'in der Schule', vi: 'ở trường học' },
        { de: 'im Park', vi: 'ở công viên' },
        { de: 'in der Stadt', vi: 'ở trong thành phố' }
    ];

    const PAST_TIME_MARKS = [
        { de: 'gestern', vi: 'hôm qua' },
        { de: 'vorgestern', vi: 'hôm kia' },
        { de: 'letzte Woche', vi: 'tuần trước' },
        { de: 'gestern Abend', vi: 'tối hôm qua' },
        { de: 'gestern Morgen', vi: 'sáng hôm qua' },
        { de: 'früher', vi: 'trước đây' }
    ];

    const POSS_ADJECTIVES = [
        { de: 'groß', vi: 'lớn / rộng' },
        { de: 'klein', vi: 'nhỏ' },
        { de: 'neu', vi: 'mới' },
        { de: 'alt', vi: 'cũ' },
        { de: 'hell', vi: 'sáng sủa' },
        { de: 'schön', vi: 'đẹp' },
        { de: 'modern', vi: 'hiện đại' },
        { de: 'gemütlich', vi: 'ấm cúng' },
        { de: 'sauber', vi: 'sạch sẽ' }
    ];

    // Helper: pick valid Akkusativ pair (E1)
    function makeAkkSample(rng) {
        const verbs = Object.keys(VERB_NOUN_PAIRS);
        const verb = pick(rng, verbs);
        const nounWord = pick(rng, VERB_NOUN_PAIRS[verb]);
        const noun = NOUN_MAP[nounWord];
        const person = pick(rng, PERSONS);
        const artMode = pick(rng, noun.gender === 'pl' ? ['def', 'neg'] : ['indef', 'def', 'neg']);
        const conj = AKK_VERB_CONJ[verb][person.id];
        const art = artMode === 'def' ? AKK_DEF[noun.gender] : (artMode === 'neg' ? AKK_NEG[noun.gender] : AKK_INDEF[noun.gender]);
        const artNom = artMode === 'def' ? NOM_DEF[noun.gender] : (artMode === 'neg' ? NOM_NEG[noun.gender] : NOM_INDEF[noun.gender]);
        const fullDe = `${person.capDe} ${conj} ${art} ${noun.word}.`;
        const viNeg = artMode === 'neg' ? 'không ' : '';
        const viObj = artMode === 'def' ? noun.defVi : (artMode === 'neg' ? noun.vi : noun.akkVi);
        const fullVi = `${person.capVi} ${viNeg}${AKK_VERB_CONJ[verb].vi} ${viObj}.`;
        return {
            person, verb, conj, noun, artMode, art, artNom, fullDe, fullVi,
            blankSentence: `${person.capDe} ${conj} ___ ${noun.word}.`
        };
    }

    // Helper: pick valid Possessiv sample (E2, NO masc Akk!)
    function makePossSample(rng) {
        const possNouns = ['Garten', 'Wohnung', 'Haus', 'Zimmer', 'Küche', 'Tisch', 'Stuhl', 'Lampe', 'Computer', 'Kuli', 'Buch', 'Tasche', 'Fahrrad', 'Auto', 'Uhr', 'Chef', 'Tochter', 'Eltern'];
        const person = pick(rng, PERSONS);
        const noun = NOUN_MAP[pick(rng, possNouns)];
        const poss = possessive(person.id, noun.gender);
        const ow = OWNER_LABELS[person.id];
        const capPoss = poss.charAt(0).toUpperCase() + poss.slice(1);
        const adj = pick(rng, noun.word === 'Eltern' || noun.word === 'Chef' ? [{ de: 'nett', vi: 'tốt bụng' }, { de: 'freundlich', vi: 'thân thiện' }] : POSS_ADJECTIVES);
        const isPl = noun.gender === 'pl';
        const seinForm = isPl ? 'sind' : 'ist';
        const fullDe = `${capPoss} ${noun.word} ${seinForm} ${adj.de}.`;
        const fullVi = `${noun.vi.charAt(0).toUpperCase() + noun.vi.slice(1)} ${ow.possVi} thì ${adj.vi}.`;
        return { person, noun, poss, capPoss, ow, adj, seinForm, fullDe, fullVi };
    }

    // Helper: pick valid Separable Verb sample (E3)
    function makeTrennSample(rng) {
        const sv = pick(rng, SEPARABLE_VERBS);
        let pObj = pick(rng, PERSONS);
        let subjDe = pObj.capDe;
        let subjLower = pObj.de;
        let subjVi = pObj.capVi;
        let personKey = pObj.id;
        if (sv.defaultSubj) {
            subjDe = sv.defaultSubj;
            subjLower = sv.defaultSubj;
            subjVi = sv.defaultSubjVi;
            personKey = 'er';
        }
        const [vFin, pref] = conjSeparable(sv.prefix, sv.base, personKey);
        const midParts = [];
        const midViParts = [];
        if (sv.defaultObj) { midParts.push(sv.defaultObj); midViParts.push(sv.defaultObjVi); }
        if (sv.defaultAdv) { midParts.push(sv.defaultAdv); midViParts.push(sv.defaultAdvVi); }
        const mid = midParts.join(' ');
        const advFirst = sv.defaultAdv
            ? `${sv.defaultAdv.charAt(0).toUpperCase() + sv.defaultAdv.slice(1)} ${vFin} ${subjLower}${sv.defaultObj ? ' ' + sv.defaultObj : ''} ${pref}.`
            : '';
        const fullDe = `${subjDe} ${vFin}${mid ? ' ' + mid : ''} ${pref}.`;
        const fullVi = `${subjVi} ${sv.vi}${midViParts.length ? ' ' + midViParts.join(' ') : ''}.`;
        const accepted = [fullDe];
        if (advFirst) accepted.push(advFirst);
        return { sv, subjDe, subjLower, subjVi, vFin, pref, mid, fullDe, fullVi, accepted };
    }

    // Helper: pick valid Präteritum sample (E4)
    function makePraetSample(rng) {
        const useHaben = rng() < 0.5;
        const person = pick(rng, PERSONS);
        const mark = pick(rng, PAST_TIME_MARKS);
        const form = useHaben ? HABEN_PRAET[person.baseKey] : SEIN_PRAET[person.baseKey];
        const pred = useHaben ? pick(rng, PRAET_OBJECTS_HABEN) : pick(rng, PRAET_PRED_SEIN);
        const subjLower = person.id === 'Sie' ? 'Sie' : person.de;
        const fullDe = `${mark.de.charAt(0).toUpperCase() + mark.de.slice(1)} ${form} ${subjLower} ${pred.de}.`;
        const altDe = `${person.capDe} ${form} ${mark.de} ${pred.de}.`;
        const fullVi = `${mark.vi.charAt(0).toUpperCase() + mark.vi.slice(1)} ${person.vi} đã ${pred.vi}.`;
        return { useHaben, person, mark, form, pred, subjLower, fullDe, altDe, fullVi };
    }

    // Helper: pick valid Time sample (E5)
    function makeTimeSample(rng, forceMode = null) {
        const h = Math.floor(rng() * 24);
        const m = Math.floor(rng() * 12) * 5;
        const mode = forceMode || (rng() < 0.5 ? 'formell' : 'informell');
        const formell = timeFormell(h, m);
        const infList = timeInformellVariants(h, m);
        const validSet = new Set(mode === 'formell' ? [formell] : infList);
        const canonical = mode === 'formell' ? formell : infList[0];

        // Generate 3 verified non-overlapping distractors
        const distractors = [];
        const h12 = (h % 12) || 12;
        const n12 = ((h + 1) % 12) || 12;
        const candidatePool = [
            timeFormell((h + 1) % 24, m),
            timeFormell((h + 23) % 24, m),
            timeFormell(h, (m + 15) % 60),
            timeFormell(h, (m + 30) % 60),
            `halb ${hourWord(h12, true)}`,
            `halb ${hourWord(n12, true)}`,
            `Viertel vor ${hourWord(h12, true)}`,
            `Viertel nach ${hourWord(n12, true)}`,
            `fünf vor ${hourWord(h12, true)}`,
            `zehn nach ${hourWord(n12, true)}`,
            `zwanzig vor ${hourWord(h12, true)}`
        ];
        if (h === 1) candidatePool.push(m === 0 ? 'eins Uhr' : `eins Uhr ${numWords(m)}`);
        for (const cand of shuffleWithRng(rng, candidatePool)) {
            if (!validSet.has(cand) && !distractors.includes(cand)) {
                // Ensure cand isn't valid under informell variants either when in informell mode
                if (mode === 'informell' && infList.includes(cand)) continue;
                distractors.push(cand);
                if (distractors.length === 3) break;
            }
        }
        while (distractors.length < 3) {
            const rh = Math.floor(rng() * 24);
            const rm = Math.floor(rng() * 12) * 5;
            const c = mode === 'formell' ? timeFormell(rh, rm) : timeInformellVariants(rh, rm)[0];
            if (!validSet.has(c) && !distractors.includes(c)) distractors.push(c);
        }

        const options = shuffleWithRng(rng, [canonical, ...distractors]);
        return { h, m, mode, canonical, validList: Array.from(validSet), options };
    }

    function wrapEx(type, qNum, data) {
        const extra = data.extra || {};
        return {
            id: 900000 + qNum,
            lesson_id: 28,
            exercise_type: type,
            question: `Câu ${qNum}: ${data.prompt}`,
            options: data.options || [],
            correct_answer: data.answer,
            translation: data.translation || '',
            explanation: data.explanation || '',
            exp_reward: 15,
            extra_data: JSON.stringify(extra),
            extra: extra
        };
    }

    function buildRandomByType(type, qNum, rng) {
        if (type === 'trac_nghiem') {
            const sub = Math.floor(rng() * 4);
            if (sub === 0) {
                const s = makeAkkSample(rng);
                const opts = s.artMode === 'def'
                    ? ['der', 'den', 'die', 'das']
                    : (s.artMode === 'neg' ? ['kein', 'keinen', 'keine', 'keiner'] : ['ein', 'einen', 'eine', 'einer']);
                return wrapEx(type, qNum, {
                    prompt: `Chọn mạo từ đúng điền vào chỗ trống:\n„${s.blankSentence}“`,
                    options: shuffleWithRng(rng, opts),
                    answer: s.art,
                    translation: s.fullVi,
                    explanation: `Động từ „${s.verb}“ đi với Akkusativ. Danh từ „${s.noun.word}“ giống ${s.noun.gender} nên dùng „${s.art}“.`,
                    extra: { audio_text: s.fullDe }
                });
            } else if (sub === 1) {
                const s = makePossSample(rng);
                const stem = POSS_BASE[s.person.id];
                const cand = Array.from(new Set([s.poss, stem, stem === 'euer' ? 'eure' : stem + 'e', stem + 'en', 'ihre'])).slice(0, 4);
                while (cand.length < 4) cand.push(['mein', 'dein', 'unsere', 'Ihre'][cand.length]);
                return wrapEx(type, qNum, {
                    prompt: `Chọn mạo từ sở hữu đúng:\n„___ ${s.noun.word} ${s.seinForm} ${s.adj.de}.“ (${s.ow.possVi})`,
                    options: shuffleWithRng(rng, cand),
                    answer: s.capPoss,
                    translation: s.fullVi,
                    explanation: `Chủ sở hữu „${s.person.de}“ → gốc „${stem}“, danh từ „${s.noun.word}“ (${s.noun.gender}) ở Nominativ → đáp án „${s.capPoss}“.`,
                    extra: { audio_text: s.fullDe }
                });
            } else if (sub === 2) {
                const s = makePraetSample(rng);
                const pool = s.useHaben ? ['hatte', 'hattest', 'hatten', 'hattet'] : ['war', 'warst', 'waren', 'wart'];
                return wrapEx(type, qNum, {
                    prompt: `Chọn dạng Präteritum đúng:\n„${s.mark.de.charAt(0).toUpperCase() + s.mark.de.slice(1)} ___ ${s.subjLower} ${s.pred.de}.“`,
                    options: shuffleWithRng(rng, pool),
                    answer: s.form,
                    translation: s.fullVi,
                    explanation: `Với chủ ngữ „${s.person.de}“ ở thì Präteritum của ${s.useHaben ? 'haben' : 'sein'}, đáp án đúng là „${s.form}“.`,
                    extra: { audio_text: s.fullDe }
                });
            } else {
                const t = makeTimeSample(rng);
                return wrapEx(type, qNum, {
                    prompt: `Cách đọc giờ ${t.mode === 'formell' ? 'chính thức (formell)' : 'thông dụng (informell)'} của ${pad2(t.h)}:${pad2(t.m)} là gì?`,
                    options: t.options,
                    answer: t.canonical,
                    translation: `Bây giờ là ${pad2(t.h)}:${pad2(t.m)}.`,
                    explanation: `Với ${pad2(t.h)}:${pad2(t.m)} (${t.mode}), cách đọc chuẩn là „${t.canonical}“.`,
                    extra: { audio_text: `Es ist ${t.canonical}.` }
                });
            }
        }

        if (type === 'dien_khuyet') {
            const sub = Math.floor(rng() * 3);
            if (sub === 0) {
                const s = makeAkkSample(rng);
                return wrapEx(type, qNum, {
                    prompt: `Điền mạo từ Akkusativ thích hợp (${s.artMode === 'def' ? 'xác định' : (s.artMode === 'neg' ? 'phủ định' : 'không xác định')}):\n„${s.blankSentence}“`,
                    answer: s.art,
                    translation: s.fullVi,
                    explanation: `„${s.verb}“ cần Akkusativ; danh từ „${s.noun.word}“ (${s.noun.gender}) đi với „${s.art}“.`,
                    extra: { audio_text: s.fullDe, accepted_answers: [s.art] }
                });
            } else if (sub === 1) {
                const s = makeTrennSample(rng);
                return wrapEx(type, qNum, {
                    prompt: `Điền tiền tố tách của động từ „${s.sv.inf}“ vào cuối câu:\n„${s.subjDe} ${s.vFin}${s.mid ? ' ' + s.mid : ''} ___.“`,
                    answer: s.pref,
                    translation: s.fullVi,
                    explanation: `Động từ tách „${s.sv.inf}“ (${s.sv.prefix} + ${s.sv.base}) đẩy tiền tố „${s.pref}“ xuống cuối câu.`,
                    extra: { audio_text: s.fullDe, accepted_answers: [s.pref] }
                });
            } else {
                const s = makePraetSample(rng);
                return wrapEx(type, qNum, {
                    prompt: `Chia động từ „${s.useHaben ? 'haben' : 'sein'}“ ở thì quá khứ Präteritum:\n„${s.mark.de.charAt(0).toUpperCase() + s.mark.de.slice(1)} ___ ${s.subjLower} ${s.pred.de}.“`,
                    answer: s.form,
                    translation: s.fullVi,
                    explanation: `Ngôi „${s.person.de}“ ở Präteritum của ${s.useHaben ? 'haben' : 'sein'} là „${s.form}“.`,
                    extra: { audio_text: s.fullDe, accepted_answers: [s.form] }
                });
            }
        }

        if (type === 'dich_nghia_vd') {
            const noun = pick(rng, NOUN_POOL.slice(0, 50));
            const art = NOM_DEF[noun.gender];
            const ans = `${art} ${noun.word}`;
            return wrapEx(type, qNum, {
                prompt: `Dịch danh từ sau sang tiếng Đức (kèm mạo từ der / die / das): „${noun.vi}“`,
                answer: ans,
                translation: `${ans} = ${noun.vi} (số nhiều: ${noun.pl}).`,
                explanation: `Danh từ „${noun.word}“ mang mạo từ „${art}“, số nhiều: ${noun.pl}.`,
                extra: { audio_text: ans, accepted_answers: [ans] }
            });
        }

        if (type === 'dich_nghia_dv') {
            const sub = Math.floor(rng() * 2);
            if (sub === 0) {
                const sv = pick(rng, SEPARABLE_VERBS);
                return wrapEx(type, qNum, {
                    prompt: `Dịch động từ tách sau sang tiếng Việt: „${sv.inf}“`,
                    answer: sv.vi,
                    translation: `${sv.inf} = ${sv.vi}`,
                    explanation: `Động từ tách „${sv.inf}“ (${sv.prefix} + ${sv.base}) có nghĩa là „${sv.vi}“.`,
                    extra: { audio_text: sv.inf, accepted_answers: [sv.vi, ...sv.vi.split('/').map(x => x.trim())] }
                });
            }
            const t = makeTimeSample(rng, 'informell');
            const hDisp = (t.h % 12) || 12;
            const viAns = `${hDisp} giờ ${t.m === 0 ? '' : t.m + ' phút'}`.trim();
            return wrapEx(type, qNum, {
                prompt: `Dịch cách nói giờ sau sang số giờ tiếng Việt: „${t.canonical}“`,
                answer: `${pad2(t.h % 12 || 12)}:${pad2(t.m)}`,
                translation: `${t.canonical} = ${pad2(hDisp)}:${pad2(t.m)} (${viAns})`,
                explanation: `„${t.canonical}“ ứng với ${pad2(hDisp)}:${pad2(t.m)}.`,
                extra: { audio_text: `Es ist ${t.canonical}.`, accepted_answers: [`${pad2(hDisp)}:${pad2(t.m)}`, `${hDisp}:${pad2(t.m)}`, viAns] }
            });
        }

        if (type === 'noi_o') {
            const sub = Math.floor(rng() * 2);
            const pairs = [];
            const usedLeft = new Set();
            if (sub === 0) {
                while (pairs.length < 4) {
                    const s = makePossSample(rng);
                    const left = `${s.poss} ${s.noun.word}`;
                    const right = `${s.noun.vi} ${s.ow.possVi}`;
                    if (!usedLeft.has(left)) {
                        usedLeft.add(left);
                        pairs.push({ left, right });
                    }
                }
            } else {
                while (pairs.length < 4) {
                    const t = makeTimeSample(rng, 'informell');
                    const left = `${pad2((t.h % 12) || 12)}:${pad2(t.m)}`;
                    const right = t.canonical;
                    if (!usedLeft.has(left) && !pairs.some(p => p.right === right)) {
                        usedLeft.add(left);
                        pairs.push({ left, right });
                    }
                }
            }
            return wrapEx(type, qNum, {
                prompt: sub === 0 ? 'Nối cụm mạo từ sở hữu bên trái với nghĩa tiếng Việt bên phải:' : 'Nối giờ số bên trái với cách đọc thông dụng (informell) bên phải:',
                answer: pairs.map(p => `${p.left}-${p.right}`).join('; '),
                translation: pairs.map(p => `${p.left} = ${p.right}`).join(' | '),
                explanation: 'Đối chiếu đúng cặp nghĩa / cách đọc tương ứng ở 2 cột.',
                extra: { noi_o_pairs: pairs }
            });
        }

        if (type === 'dien_tao_cau') {
            const sub = Math.floor(rng() * 2);
            if (sub === 0) {
                const s = makeTrennSample(rng);
                const qText = `Điền động từ chia [1] và tiền tố tách [2] cho động từ „${s.sv.inf}“ (ngăn cách bởi dấu /):\n„${s.subjDe} [1] ${s.mid ? s.mid + ' ' : ''}[2].“`;
                return wrapEx(type, qNum, {
                    prompt: qText,
                    answer: `${s.vFin} / ${s.pref}`,
                    translation: s.fullVi,
                    explanation: `Chủ ngữ „${s.subjDe}“ chia động từ „${s.sv.base}“ thành „${s.vFin}“ ở vị trí 2, tiền tố „${s.pref}“ xuống cuối câu.`,
                    extra: { audio_text: s.fullDe }
                });
            } else {
                const p = pick(rng, PERSONS);
                const noun = pick(rng, NOUN_POOL.filter(x => x.gender !== 'm' && VERB_NOUN_PAIRS.haben.includes(x.word)));
                const poss = possessive(p.id, noun.gender);
                const conj = AKK_VERB_CONJ.haben[p.id];
                const fullDe = `${p.capDe} ${conj} ${poss} ${noun.word}.`;
                return wrapEx(type, qNum, {
                    prompt: `Điền động từ „haben“ chia đúng [1] và mạo từ sở hữu (${OWNER_LABELS[p.id].possVi}) [2] (ngăn cách bởi dấu /):\n„${p.capDe} [1] [2] ${noun.word}.“`,
                    answer: `${conj} / ${poss}`,
                    translation: `${p.capVi} có ${noun.vi} ${OWNER_LABELS[p.id].possVi}.`,
                    explanation: `„haben“ chia thành „${conj}“; sở hữu với „${noun.word}“ (${noun.gender}) là „${poss}“.`,
                    extra: { audio_text: fullDe }
                });
            }
        }

        if (type === 'nghe_dien') {
            const sub = Math.floor(rng() * 3);
            if (sub === 0) {
                const s = makeAkkSample(rng);
                return wrapEx(type, qNum, {
                    prompt: 'Nghe audio tiếng Đức và chép lại trọn vẹn câu vừa nghe:',
                    answer: s.fullDe,
                    translation: s.fullVi,
                    explanation: `Câu hoàn chỉnh: „${s.fullDe}“`,
                    extra: { audio_text: s.fullDe, full_sentence: s.fullDe, dictation_mode: true, accepted_answers: [s.fullDe] }
                });
            } else if (sub === 1) {
                const s = makePraetSample(rng);
                return wrapEx(type, qNum, {
                    prompt: 'Nghe audio tiếng Đức và chép lại trọn vẹn câu vừa nghe:',
                    answer: s.fullDe,
                    translation: s.fullVi,
                    explanation: `Câu hoàn chỉnh: „${s.fullDe}“`,
                    extra: { audio_text: s.fullDe, full_sentence: s.fullDe, dictation_mode: true, accepted_answers: [s.fullDe] }
                });
            } else {
                const t = makeTimeSample(rng);
                const sDe = `Es ist ${t.canonical}.`;
                return wrapEx(type, qNum, {
                    prompt: 'Nghe audio đọc giờ bằng tiếng Đức và viết lại trọn vẹn câu vừa nghe:',
                    answer: sDe,
                    translation: `Bây giờ là ${pad2(t.h)}:${pad2(t.m)}.`,
                    explanation: `Câu hoàn chỉnh: „${sDe}“ (${pad2(t.h)}:${pad2(t.m)})`,
                    extra: { audio_text: sDe, full_sentence: sDe, dictation_mode: true, accepted_answers: [sDe] }
                });
            }
        }

        if (type === 'dich_cau_vd') {
            const sub = Math.floor(rng() * 3);
            if (sub === 0) {
                const s = makeAkkSample(rng);
                return wrapEx(type, qNum, {
                    prompt: `Dịch câu sau sang tiếng Đức:\n„${s.fullVi}“`,
                    answer: s.fullDe,
                    translation: s.fullVi,
                    explanation: `Động từ „${s.verb}“ yêu cầu Akkusativ: „${s.fullDe}“.`,
                    extra: { audio_text: s.fullDe, accepted_answers: [s.fullDe] }
                });
            } else if (sub === 1) {
                const s = makeTrennSample(rng);
                return wrapEx(type, qNum, {
                    prompt: `Dịch câu sau sang tiếng Đức:\n„${s.fullVi}“`,
                    answer: s.fullDe,
                    translation: s.fullVi,
                    explanation: `Động từ tách „${s.sv.inf}“ chia „${s.vFin}“ ở V2 và „${s.pref}“ ở cuối câu: „${s.fullDe}“.`,
                    extra: { audio_text: s.fullDe, accepted_answers: s.accepted }
                });
            } else {
                const s = makePraetSample(rng);
                return wrapEx(type, qNum, {
                    prompt: `Dịch câu sau sang tiếng Đức (dùng Präteritum):\n„${s.fullVi}“`,
                    answer: s.fullDe,
                    translation: s.fullVi,
                    explanation: `Quá khứ Präteritum: „${s.fullDe}“.`,
                    extra: { audio_text: s.fullDe, accepted_answers: [s.fullDe, s.altDe] }
                });
            }
        }

        if (type === 'dich_cau_dv') {
            const sub = Math.floor(rng() * 3);
            if (sub === 0) {
                const s = makeAkkSample(rng);
                return wrapEx(type, qNum, {
                    prompt: `Dịch câu sau sang tiếng Việt:\n„${s.fullDe}“`,
                    answer: s.fullVi,
                    translation: s.fullVi,
                    explanation: `Nghĩa tiếng Việt: ${s.fullVi}`,
                    extra: { audio_text: s.fullDe, accepted_answers: [s.fullVi] }
                });
            } else if (sub === 1) {
                const s = makePossSample(rng);
                return wrapEx(type, qNum, {
                    prompt: `Dịch câu sau sang tiếng Việt:\n„${s.fullDe}“`,
                    answer: s.fullVi,
                    translation: s.fullVi,
                    explanation: `Nghĩa tiếng Việt: ${s.fullVi}`,
                    extra: { audio_text: s.fullDe, accepted_answers: [s.fullVi] }
                });
            } else {
                const s = makePraetSample(rng);
                return wrapEx(type, qNum, {
                    prompt: `Dịch câu sau sang tiếng Việt:\n„${s.fullDe}“`,
                    answer: s.fullVi,
                    translation: s.fullVi,
                    explanation: `Nghĩa tiếng Việt: ${s.fullVi}`,
                    extra: { audio_text: s.fullDe, accepted_answers: [s.fullVi] }
                });
            }
        }

        if (type === 'sap_xep_cau') {
            const sub = Math.floor(rng() * 2);
            if (sub === 0) {
                const s = makeTrennSample(rng);
                const tokens = shuffleWithRng(rng, s.fullDe.replace(/\.$/, '').split(' '));
                return wrapEx(type, qNum, {
                    prompt: `Sắp xếp các từ sau thành câu hoàn chỉnh: ${tokens.join(' / ')}`,
                    answer: s.fullDe,
                    translation: s.fullVi,
                    explanation: `Động từ chia „${s.vFin}“ đứng vị trí 2, tiền tố „${s.pref}“ đứng cuối câu: „${s.fullDe}“.`,
                    extra: { audio_text: s.fullDe, accepted_answers: s.accepted }
                });
            } else {
                const s = makeAkkSample(rng);
                const tokens = shuffleWithRng(rng, s.fullDe.replace(/\.$/, '').split(' '));
                return wrapEx(type, qNum, {
                    prompt: `Sắp xếp các từ sau thành câu hoàn chỉnh: ${tokens.join(' / ')}`,
                    answer: s.fullDe,
                    translation: s.fullVi,
                    explanation: `Trật tự chuẩn (S + V + Akkusativ): „${s.fullDe}“.`,
                    extra: { audio_text: s.fullDe, accepted_answers: [s.fullDe] }
                });
            }
        }

        if (type === 'phan_loai_giong') {
            const subset = shuffleWithRng(rng, NOUN_POOL.filter(n => n.gender !== 'pl')).slice(0, 4);
            const items = subset.map(n => ({ word: n.word, article: NOM_DEF[n.gender], meaning_vi: n.vi }));
            return wrapEx(type, qNum, {
                prompt: `Phân loại mạo từ xác định (der / die / das) cho 4 danh từ sau:`,
                answer: items.map(it => it.article).join(', '),
                translation: items.map(it => `${it.article} ${it.word} = ${it.meaning_vi}`).join(' | '),
                explanation: items.map(it => `${it.article} ${it.word} (${it.meaning_vi})`).join(' · '),
                extra: { items }
            });
        }

        if (type === 'tim_loi_sai') {
            const sub = Math.floor(rng() * 4);
            if (sub === 0) {
                let s = makeAkkSample(rng);
                while (s.noun.gender !== 'm') s = makeAkkSample(rng);
                const wrongSentence = `${s.person.capDe} ${s.conj} ${s.artNom} ${s.noun.word}.`;
                return wrapEx(type, qNum, {
                    prompt: `Tìm lỗi sai và viết lại câu đúng:\n„${wrongSentence}“`,
                    answer: s.fullDe,
                    translation: s.fullVi,
                    explanation: `Danh từ giống đực „${s.noun.word}“ ở Akkusativ phải đổi „${s.artNom}“ → „${s.art}“: „${s.fullDe}“.`,
                    extra: { audio_text: s.fullDe, accepted_answers: [s.fullDe] }
                });
            } else if (sub === 1) {
                let s = makePossSample(rng);
                while (s.noun.gender !== 'f' && s.noun.gender !== 'pl') s = makePossSample(rng);
                const wrongPoss = POSS_BASE[s.person.id].charAt(0).toUpperCase() + POSS_BASE[s.person.id].slice(1);
                const wrongSentence = `${wrongPoss} ${s.noun.word} ${s.seinForm} ${s.adj.de}.`;
                return wrapEx(type, qNum, {
                    prompt: `Tìm lỗi sai và viết lại câu đúng:\n„${wrongSentence}“`,
                    answer: s.fullDe,
                    translation: s.fullVi,
                    explanation: `„${s.noun.word}“ là ${s.noun.gender === 'pl' ? 'số nhiều' : 'giống cái'} nên mạo từ sở hữu phải thêm -e thành „${s.capPoss}“: „${s.fullDe}“.`,
                    extra: { audio_text: s.fullDe, accepted_answers: [s.fullDe] }
                });
            } else if (sub === 2) {
                const s = makeTrennSample(rng);
                const wrongVerb = `${s.pref}${s.vFin}`;
                const wrongSentence = `${s.subjDe} ${wrongVerb}${s.mid ? ' ' + s.mid : ''}.`;
                return wrapEx(type, qNum, {
                    prompt: `Tìm lỗi sai và viết lại câu đúng:\n„${wrongSentence}“`,
                    answer: s.fullDe,
                    translation: s.fullVi,
                    explanation: `„${s.sv.inf}“ là động từ tách, phải đưa tiền tố „${s.pref}“ xuống cuối câu: „${s.fullDe}“.`,
                    extra: { audio_text: s.fullDe, accepted_answers: s.accepted }
                });
            } else {
                const s = makePraetSample(rng);
                const wrongForm = s.useHaben ? HABEN_PRAES[s.person.baseKey] : SEIN_PRAES[s.person.baseKey];
                const wrongSentence = `${s.mark.de.charAt(0).toUpperCase() + s.mark.de.slice(1)} ${wrongForm} ${s.subjLower} ${s.pred.de}.`;
                return wrapEx(type, qNum, {
                    prompt: `Tìm lỗi sai về thì và viết lại câu đúng:\n„${wrongSentence}“`,
                    answer: s.fullDe,
                    translation: s.fullVi,
                    explanation: `Có trạng từ quá khứ „${s.mark.de}“ nên phải chia ở Präteritum thành „${s.form}“: „${s.fullDe}“.`,
                    extra: { audio_text: s.fullDe, accepted_answers: [s.fullDe, s.altDe] }
                });
            }
        }

        if (type === 'dung_sai') {
            const subjNoun = pick(rng, ['Wohnung', 'Haus', 'Zimmer', 'Küche', 'Garten', 'Büro']);
            const subjObj = NOUN_MAP[subjNoun];
            const artNom = NOM_DEF[subjObj.gender];
            const adj = pick(rng, POSS_ADJECTIVES);
            const t1 = makeTimeSample(rng, 'formell');
            const name = pick(rng, ['Lan', 'Mai', 'Tom', 'Minh', 'Anna', 'Lukas', 'Lisa', 'Paul', 'Hannah', 'Ben']);
            const pred = pick(rng, PRAET_PRED_SEIN);
            let wrongPred = pick(rng, PRAET_PRED_SEIN);
            while (wrongPred.de === pred.de) wrongPred = pick(rng, PRAET_PRED_SEIN);
            const wrongAdj = adj.de === 'neu' ? 'alt' : 'neu';
            const claimKind = Math.floor(rng() * 3);
            const claimTrue = rng() < 0.5;
            const poss = 'eine';
            const artCap = artNom.charAt(0).toUpperCase() + artNom.slice(1);
            const indef = NOM_INDEF[subjObj.gender];
            const akkArt = AKK_INDEF[subjObj.gender];
            const passage = `${name} hat ${akkArt} ${adj.de}e ${subjNoun}.`.replace(`${akkArt} ${adj.de}e`, `${akkArt} ${subjNoun}`) +
                ` ${artCap} ${subjNoun} ist ${adj.de}. Gestern war ${name} ${pred.de}. Um ${t1.canonical} hat ${name} einen Termin.`;
            let statement = '';
            let evidence = '';
            if (claimKind === 0) {
                statement = claimTrue ? `${artCap} ${subjNoun} von ${name} ist ${adj.de}.` : `${artCap} ${subjNoun} von ${name} ist ${wrongAdj}.`;
                evidence = `${artCap} ${subjNoun} ist ${adj.de}`;
            } else if (claimKind === 1) {
                statement = claimTrue ? `Gestern war ${name} ${pred.de}.` : `Gestern war ${name} ${wrongPred.de}.`;
                evidence = `Gestern war ${name} ${pred.de}`;
            } else {
                const wrongT = timeFormell((t1.h + 2) % 24, t1.m);
                statement = claimTrue ? `Um ${t1.canonical} hat ${name} einen Termin.` : `Um ${wrongT} hat ${name} einen Termin.`;
                evidence = `Um ${t1.canonical} hat ${name} einen Termin`;
            }
            const ans = claimTrue ? 'Richtig' : 'Falsch';
            return wrapEx(type, qNum, {
                prompt: `Đọc đoạn văn và chọn Richtig (Đúng) hoặc Falsch (Sai) cho mệnh đề:\n„${statement}“`,
                options: ['Richtig', 'Falsch'],
                answer: ans,
                translation: `Trong đoạn văn: ${name} có ${subjObj.akkVi} ${adj.vi}; hôm qua ${name} đã ${pred.vi}; lúc ${pad2(t1.h)}:${pad2(t1.m)} có cuộc hẹn.`,
                explanation: `Đoạn văn viết: „${evidence}“ → mệnh đề trên là ${ans}.`,
                extra: { passage, audio_text: passage }
            });
        }

        if (type === 'hoi_thoai_sap_xep') {
            const t = makeTimeSample(rng, 'informell');
            const partner = pick(rng, ['Tom', 'Mai', 'Anna', 'Minh', 'Lisa', 'Paul']);
            const food = pick(rng, [
                { de: 'einen Kuchen', vi: 'một chiếc bánh ngọt' },
                { de: 'einen Salat', vi: 'một đĩa sa-lát' },
                { de: 'eine Suppe', vi: 'một món súp' },
                { de: 'Käse und Brot', vi: 'phô mai và bánh mì' }
            ]);
            const place = pick(rng, [
                { de: 'im Park', vi: 'ở công viên' },
                { de: 'im Café', vi: 'ở quán cà phê' },
                { de: 'zu Hause', vi: 'ở nhà' },
                { de: 'vor dem Museum', vi: 'trước bảo tàng' }
            ]);
            const lines = [
                { speaker: 'A', de: `Hallo ${partner}! Hast du heute Nachmittag Zeit?`, vi: `Chào ${partner}! Chiều nay bạn có thời gian không?` },
                { speaker: 'B', de: 'Ja, gern. Wann und wo treffen wir uns?', vi: 'Có, rất sẵn lòng. Khi nào và ở đâu chúng ta gặp nhau?' },
                { speaker: 'A', de: `Um ${t.canonical} ${place.de}. Ich bringe ${food.de} mit.`, vi: `Lúc ${t.canonical} ${place.vi}. Tôi sẽ mang theo ${food.vi}.` },
                { speaker: 'B', de: 'Prima! Bis nachher!', vi: 'Tuyệt vời! Hẹn gặp lại lát nữa!' }
            ];
            let perm = shuffleWithRng(rng, [0, 1, 2, 3]);
            if (perm.every((v, idx) => v === idx)) perm = [1, 0, 3, 2];
            const linesShuffled = perm.map(idx => ({ id: idx + 1, ...lines[idx] }));
            const seq = [1, 2, 3, 4].map(origId => linesShuffled.findIndex(x => x.id === origId) + 1);
            return wrapEx(type, qNum, {
                prompt: `Sắp xếp 4 lượt hội thoại sau theo đúng trình tự tự nhiên:`,
                answer: seq.join('-'),
                translation: lines.map(l => `${l.speaker}: ${l.vi}`).join(' | '),
                explanation: `Thứ tự logic: Chào hỏi ${partner} & hỏi giờ rảnh → Hỏi thời gian & địa điểm → Hẹn lúc „um ${t.canonical} ${place.de}“ → Tạm biệt.`,
                extra: {
                    dialogue_shuffled: linesShuffled,
                    dialogue_correct_seq: seq,
                    audio_text: lines.map(l => l.de).join(' ')
                }
            });
        }

        if (type === 'phan_loai_cach') {
            // Engine E6: metadata-driven, guarantee >= 1 Nom and >= 1 Akk
            const items = [];
            const flags = shuffleWithRng(rng, ['Nom', 'Akk', rng() < 0.5 ? 'Nom' : 'Akk', rng() < 0.5 ? 'Nom' : 'Akk']);
            for (const cFlag of flags) {
                const s = makeAkkSample(rng);
                if (cFlag === 'Nom') {
                    items.push({
                        sentence: `${s.artNom.charAt(0).toUpperCase() + s.artNom.slice(1)} ${s.noun.word} ist neu.`,
                        target_phrase: `${s.artNom.charAt(0).toUpperCase() + s.artNom.slice(1)} ${s.noun.word}`,
                        case: 'Nom',
                        translation_vi: `${s.noun.vi} thì mới.`,
                        reason_vi: `Là chủ ngữ đứng trước động từ „ist“ (trả lời câu hỏi Wer/Was ist neu?) → Nominativ.`
                    });
                } else {
                    items.push({
                        sentence: s.fullDe,
                        target_phrase: `${s.art} ${s.noun.word}`,
                        case: 'Akk',
                        translation_vi: s.fullVi,
                        reason_vi: `Là tân ngữ trực tiếp của động từ „${s.verb}“ (Wen/Was ${s.conj}?) → Akkusativ.`
                    });
                }
            }
            return wrapEx(type, qNum, {
                prompt: `Xác định cụm từ in đậm trong 4 câu sau là Nominativ hay Akkusativ:`,
                answer: items.map(it => it.case).join(', '),
                translation: items.map(it => it.translation_vi).join(' | '),
                explanation: items.map((it, idx) => `Câu ${idx + 1}: ${it.case} — ${it.reason_vi}`).join('\n'),
                extra: { case_pair: 'NomAkk', items }
            });
        }

        if (type === 'viet_lai_dong_tu_tach') {
            const s = makeTrennSample(rng);
            const hint = s.sv.defaultAdv ? `${s.subjDe} · ${s.mid}` : `${s.subjDe}${s.mid ? ' · ' + s.mid : ''}`;
            return wrapEx(type, qNum, {
                prompt: `Dùng động từ tách đã cho để viết thành câu tiếng Đức hoàn chỉnh:`,
                answer: s.fullDe,
                translation: s.fullVi,
                explanation: `Chia „${s.sv.base}“ → „${s.vFin}“ ở V2 và đặt tiền tố „${s.pref}“ ở cuối câu: „${s.fullDe}“.`,
                extra: {
                    infinitive: s.sv.inf,
                    hints: hint,
                    accepted_answers: s.accepted,
                    audio_text: s.fullDe
                }
            });
        }

        if (type === 'dong_ho_chon_gio') {
            const t = makeTimeSample(rng);
            const modeText = t.mode === 'formell' ? 'chính thức (formell, 24h)' : 'thông dụng (informell, 12h)';
            return wrapEx(type, qNum, {
                prompt: `Nhìn đồng hồ và chọn cách đọc giờ ${modeText} đúng:`,
                options: t.options,
                answer: t.canonical,
                translation: `Bây giờ là ${pad2(t.h)}:${pad2(t.m)} (${t.validList.join(' / ')}).`,
                explanation: `${pad2(t.h)}:${pad2(t.m)} đọc theo kiểu ${t.mode} là „${t.canonical}“.`,
                extra: {
                    hour: t.h,
                    minute: t.m,
                    mode: t.mode,
                    audio_text: `Es ist ${t.canonical}.`
                }
            });
        }

        // viet_gio_bang_chu
        const t = makeTimeSample(rng);
        const modeText = t.mode === 'formell' ? 'CHÍNH THỨC (formell — giờ + Uhr + phút)' : 'THÔNG DỤNG (informell — nach / vor / halb / Viertel)';
        const acceptedAll = [];
        t.validList.forEach(v => {
            acceptedAll.push(v, `Es ist ${v}`, `Es ist ${v}.`);
        });
        return wrapEx(type, qNum, {
            prompt: `Viết cách đọc giờ bằng chữ tiếng Đức theo kiểu ${modeText}:`,
            answer: t.canonical,
            translation: `${pad2(t.h)}:${pad2(t.m)} = ${t.validList.join(' / ')}`,
            explanation: `Với ${pad2(t.h)}:${pad2(t.m)} (${t.mode}): „${t.validList.join('“ hoặc „')}“.`,
            extra: {
                hour: t.h,
                minute: t.m,
                mode: t.mode,
                accepted_answers: acceptedAll,
                audio_text: `Es ist ${t.canonical}.`
            }
        });
    }

    function b14QuestionDedupKey(ex) {
        const qNoNum = String(ex.question || '').replace(/^Câu\s+\d+\s*:\s*/i, '');
        return normalizeGermanInput(`${ex.exercise_type}:${qNoNum}:${ex.correct_answer}`, true);
    }

    function generateLesson14Deck(seed, excludeKeys) {
        const rng = makeRng(seed || Date.now());
        const forbidden = new Set(Array.isArray(excludeKeys) ? excludeKeys : (excludeKeys instanceof Set ? Array.from(excludeKeys) : []));
        const deck = [];
        let qNum = 1;
        for (const [type, count] of DIST_B14) {
            for (let k = 0; k < count; k++) {
                let candidate = null;
                for (let attempt = 0; attempt < 25; attempt++) {
                    const ex = buildRandomByType(type, qNum, rng);
                    const key = b14QuestionDedupKey(ex);
                    if (!forbidden.has(key)) {
                        forbidden.add(key);
                        candidate = ex;
                        break;
                    }
                }
                if (!candidate) {
                    candidate = buildRandomByType(type, qNum, rng);
                }
                deck.push(candidate);
                qNum++;
            }
        }
        return deck;
    }

    function randomizeLesson14Exercises(exercisesList, seed) {
        if (!Array.isArray(exercisesList)) return;
        const excludeKeys = new Set();
        exercisesList.forEach(ex => {
            excludeKeys.add(b14QuestionDedupKey(ex));
        });
        const newDeck = generateLesson14Deck(seed || (Date.now() ^ 0x9E3779B9), excludeKeys);
        const origIds = exercisesList.map(ex => ex.id);
        exercisesList.length = 0;
        newDeck.forEach((ex, idx) => {
            if (origIds[idx] !== undefined) ex.id = origIds[idx];
            exercisesList.push(ex);
        });
    }

    const exportsObj = {
        NOUN_POOL,
        NOUN_MAP,
        POSS_BASE,
        possessive,
        AKK_DEF,
        AKK_INDEF,
        AKK_NEG,
        SEPARABLE_VERBS,
        conjSeparable,
        HABEN_PRAET,
        SEIN_PRAET,
        numWords,
        hourWord,
        timeFormell,
        timeInformellVariants,
        VERB_NOUN_PAIRS,
        DIST_B14,
        renderB14ClockSvg,
        initOnTapA1SvgDiagrams,
        normalizeGermanInput,
        b14CheckGermanAnswers,
        b14CheckTimeAnswer,
        b14EvaluateDeToVi,
        generateLesson14Deck,
        randomizeLesson14Exercises
    };

    root.B14_CORE = exportsObj;
    root.renderB14ClockSvg = renderB14ClockSvg;
    root.initOnTapA1SvgDiagrams = initOnTapA1SvgDiagrams;
    root.b14CheckGermanAnswers = b14CheckGermanAnswers;
    root.b14CheckTimeAnswer = b14CheckTimeAnswer;
    root.b14EvaluateDeToVi = b14EvaluateDeToVi;
    root.generateLesson14Deck = generateLesson14Deck;
    root.randomizeLesson14Exercises = randomizeLesson14Exercises;
})(typeof window !== 'undefined' ? window : globalThis);
