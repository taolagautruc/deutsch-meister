/**
 * Interactive SVG Diagrams (V1-V6), Mini Building Card, Evaluators & Random Generator
 * Bài 15: Ôn tập A1 (§6+7) — Akkusativ, Modalverben, Zahlen/Datum & Dativ (Wo?)
 */
(function (global) {
    "use strict";

    // =========================================================================
    // 1. SINGLE SOURCE OF TRUTH (MIRROR A1-A10 CHO BROWSER & V1-V6)
    // =========================================================================
    const ONES = [
        "null", "ein", "zwei", "drei", "vier", "fünf", "sechs", "sieben", "acht", "neun", "zehn",
        "elf", "zwölf", "dreizehn", "vierzehn", "fünfzehn", "sechzehn", "siebzehn", "achtzehn", "neunzehn"
    ];
    const TENS = {
        20: "zwanzig", 30: "dreißig", 40: "vierzig", 50: "fünfzig",
        60: "sechzig", 70: "siebzig", 80: "achtzig", 90: "neunzig"
    };
    const IRR_ORD = { 1: "erste", 3: "dritte", 7: "siebte", 8: "achte" };
    const MONTHS = [
        "Januar", "Februar", "März", "April", "Mai", "Juni",
        "Juli", "August", "September", "Oktober", "November", "Dezember"
    ];

    function b15_below100(n, isFinal) {
        if (n < 20) return (n === 1 && isFinal) ? "eins" : ONES[n];
        const t = Math.floor(n / 10) * 10;
        const u = n % 10;
        if (u === 0) return TENS[t];
        return (u === 1 ? "ein" : ONES[u]) + "und" + TENS[t];
    }

    function b15_below1000(n, isFinal) {
        const h = Math.floor(n / 100);
        const r = n % 100;
        let s = "";
        if (h) s += (h === 1 ? "ein" : ONES[h]) + "hundert";
        if (r) s += b15_below100(r, Boolean(isFinal));
        return s;
    }

    function b15_cardinal(n, beforeNoun) {
        const num = Math.max(0, Math.min(999999, Math.floor(Number(n) || 0)));
        if (num === 0) return "null";
        const th = Math.floor(num / 1000);
        const r = num % 1000;
        let s = "";
        if (th) s += (th === 1 ? "ein" : b15_below1000(th, false)) + "tausend";
        if (r) s += b15_below1000(r, true);
        if (beforeNoun && s.endsWith("eins")) s = s.slice(0, -1);
        return s;
    }

    function b15_priceWords(euro, cent) {
        const e = Math.max(0, Math.floor(Number(euro) || 0));
        const c = Math.max(0, Math.floor(Number(cent) || 0));
        let s = b15_cardinal(e, true) + " Euro";
        if (c) s += " " + b15_cardinal(c, false);
        return s;
    }

    function b15_ordinal(n, ending) {
        const num = Math.max(1, Math.min(31, Math.floor(Number(n) || 1)));
        const end = ending || "e";
        const stem = IRR_ORD[num] || (num < 20 ? b15_cardinal(num, false) + "te" : b15_cardinal(num, false) + "ste");
        return stem.slice(0, -1) + end;
    }

    function b15_yearWords(y) {
        const yr = Math.floor(Number(y) || 2000);
        if (yr >= 1100 && yr <= 1999) {
            const h = Math.floor(yr / 100);
            const r = yr % 100;
            return b15_below100(h, false) + "hundert" + (r ? b15_below100(r, true) : "");
        }
        return b15_cardinal(yr, false);
    }

    function b15_capFirst(s) {
        return s ? s.charAt(0).toUpperCase() + s.slice(1) : "";
    }

    function b15_dateWords(d, m, y, monthAsOrdinal) {
        const mon = monthAsOrdinal ? b15_capFirst(b15_ordinal(m, "en")) : MONTHS[m - 1];
        let s = b15_ordinal(d, "en") + " " + mon;
        if (y) s += " " + b15_yearWords(y);
        return s;
    }

    function b15_dateNomWords(d, m) {
        return b15_ordinal(d, "e") + " " + MONTHS[m - 1];
    }

    function b15_formatDeNumber(n) {
        return String(Math.floor(Number(n) || 0)).replace(/\B(?=(\d{3})+(?!\d))/g, ".");
    }

    function b15_cardinalVariants(n, withEuro) {
        const base = b15_cardinal(n, Boolean(withEuro));
        const cands = [base];
        if (base.startsWith("einhundert")) cands.push(base.slice(3));
        if (base.startsWith("eintausend")) cands.push(base.slice(3));
        if (withEuro && n >= 1100 && n <= 1999) {
            const h = Math.floor(n / 100);
            const r = n % 100;
            const altH = b15_below100(h, false) + "hundert" + (r ? b15_below100(r, true) : "");
            if (!cands.includes(altH)) cands.push(altH);
        }
        const out = [];
        if (withEuro) {
            cands.forEach(c => { out.push(c + " Euro"); out.push(c); });
        } else {
            cands.forEach(c => out.push(c));
        }
        return Array.from(new Set(out));
    }

    const ART = {
        def: { m: ["der", "den", "dem"], f: ["die", "die", "der"], n: ["das", "das", "dem"], pl: ["die", "die", "den"] },
        indef: { m: ["ein", "einen", "einem"], f: ["eine", "eine", "einer"], n: ["ein", "ein", "einem"], pl: ["", "", ""] },
        kein: { m: ["kein", "keinen", "keinem"], f: ["keine", "keine", "keiner"], n: ["kein", "kein", "keinem"], pl: ["keine", "keine", "keinen"] }
    };

    const POSS_STEM = {
        ich: "mein", du: "dein", er: "sein", sie_f: "ihr", es: "sein",
        wir: "unser", ihr: "euer", sie_pl: "ihr", Sie: "Ihr"
    };
    const POSS_VI = {
        ich: "của tôi", du: "của bạn", er: "của anh ấy", sie_f: "của cô ấy", es: "của nó",
        wir: "của chúng tôi", ihr: "của các bạn", sie_pl: "của họ", Sie: "của ngài"
    };
    const AKK_END = { m: "en", f: "e", n: "", pl: "e" };
    const NOM_END = { m: "", f: "e", n: "", pl: "e" };

    function b15_possessive(owner, gender, caseName) {
        let stem = POSS_STEM[owner] || "mein";
        const end = (caseName === "nom" ? NOM_END : AKK_END)[gender] || "";
        if (end && stem === "euer") stem = "eur";
        return stem + end;
    }

    const MODAL = {
        können: ["kann", "kannst", "kann", "können", "könnt", "können"],
        müssen: ["muss", "musst", "muss", "müssen", "müsst", "müssen"]
    };
    const SUBJECTS_9 = [
        { key: "ich", raw: "ich", vi: "Tôi", idx: 0 },
        { key: "du", raw: "du", vi: "Bạn", idx: 1 },
        { key: "er", raw: "er", vi: "Anh ấy", idx: 2 },
        { key: "sie_f", raw: "sie", vi: "Cô ấy", idx: 2 },
        { key: "es", raw: "es", vi: "Nó", idx: 2 },
        { key: "wir", raw: "wir", vi: "Chúng tôi", idx: 3 },
        { key: "ihr", raw: "ihr", vi: "Các bạn", idx: 4 },
        { key: "sie_pl", raw: "sie (họ)", vi: "Họ", idx: 5 },
        { key: "Sie", raw: "Sie", vi: "Ngài", idx: 5 }
    ];

    const VERB_CONJ = {
        haben: { vi: "có", forms: ["habe", "hast", "hat", "haben", "habt", "haben"], nouns: ["Computer", "Auto", "Garten", "Katze", "Hund", "Handy", "Bruder", "Schwester"] },
        brauchen: { vi: "cần", forms: ["brauche", "brauchst", "braucht", "brauchen", "braucht", "brauchen"], nouns: ["Schrank", "Tasche", "Heft", "Kuli", "Regenschirm", "Lampe", "Rucksack", "Computer"] },
        kaufen: { vi: "mua", forms: ["kaufe", "kaufst", "kauft", "kaufen", "kauft", "kaufen"], nouns: ["Tisch", "Stuhl", "Lampe", "Fahrrad", "Auto", "Rucksack", "Tasche", "Kuchen"] },
        suchen: { vi: "tìm", forms: ["suche", "suchst", "sucht", "suchen", "sucht", "suchen"], nouns: ["Kuli", "Tasche", "Handy", "Bild", "Heft", "Rucksack"] },
        besuchen: { vi: "thăm", forms: ["besuche", "besuchst", "besucht", "besuchen", "besucht", "besuchen"], nouns: ["Opa", "Oma", "Onkel", "Bruder", "Schwester", "Museum"] },
        essen: { vi: "ăn", forms: ["esse", "isst", "isst", "essen", "esst", "essen"], nouns: ["Kuchen", "Apfel", "Suppe", "Brot", "Reis", "Käse"] },
        lesen: { vi: "đọc", forms: ["lese", "liest", "liest", "lesen", "lest", "lesen"], nouns: ["Buch", "Zeitung", "Brief", "Heft"] }
    };

    const NOUNS = {
        Computer: { art: "der", g: "m", vi: "cái máy tính", pl: "die Computer" },
        Auto: { art: "das", g: "n", vi: "chiếc ô tô", pl: "die Autos" },
        Garten: { art: "der", g: "m", vi: "khu vườn", pl: "die Gärten" },
        Katze: { art: "die", g: "f", vi: "con mèo", pl: "die Katzen" },
        Hund: { art: "der", g: "m", vi: "con chó", pl: "die Hunde" },
        Handy: { art: "das", g: "n", vi: "điện thoại", pl: "die Handys" },
        Bruder: { art: "der", g: "m", vi: "anh / em trai", pl: "die Brüder" },
        Schwester: { art: "die", g: "f", vi: "chị / em gái", pl: "die Schwestern" },
        Schrank: { art: "der", g: "m", vi: "cái tủ", pl: "die Schränke" },
        Tasche: { art: "die", g: "f", vi: "cái túi", pl: "die Taschen" },
        Heft: { art: "das", g: "n", vi: "quyển vở", pl: "die Hefte" },
        Kuli: { art: "der", g: "m", vi: "cây bút bi", pl: "die Kulis" },
        Regenschirm: { art: "der", g: "m", vi: "cái ô", pl: "die Regenschirme" },
        Lampe: { art: "die", g: "f", vi: "cái đèn", pl: "die Lampen" },
        Rucksack: { art: "der", g: "m", vi: "cái ba lô", pl: "die Rucksäcke" },
        Tisch: { art: "der", g: "m", vi: "cái bàn", pl: "die Tische" },
        Stuhl: { art: "der", g: "m", vi: "cái ghế", pl: "die Stühle" },
        Fahrrad: { art: "das", g: "n", vi: "chiếc xe đạp", pl: "die Fahrräder" },
        Kuchen: { art: "der", g: "m", vi: "cái bánh ngọt", pl: "die Kuchen" },
        Bild: { art: "das", g: "n", vi: "bức tranh", pl: "die Bilder" },
        Foto: { art: "das", g: "n", vi: "bức ảnh", pl: "die Fotos" },
        Opa: { art: "der", g: "m", vi: "ông", pl: "die Opas" },
        Oma: { art: "die", g: "f", vi: "bà", pl: "die Omas" },
        Onkel: { art: "der", g: "m", vi: "chú / bác", pl: "die Onkel" },
        Museum: { art: "das", g: "n", vi: "viện bảo tàng", pl: "die Museen" },
        Apfel: { art: "der", g: "m", vi: "quả táo", pl: "die Äpfel" },
        Suppe: { art: "die", g: "f", vi: "món súp", pl: "die Suppen" },
        Brot: { art: "das", g: "n", vi: "bánh mì", pl: "die Brote" },
        Reis: { art: "der", g: "m", vi: "cơm", pl: "nur Sg." },
        Käse: { art: "der", g: "m", vi: "phô mai", pl: "nur Sg." },
        Buch: { art: "das", g: "n", vi: "quyển sách", pl: "die Bücher" },
        Zeitung: { art: "die", g: "f", vi: "tờ báo", pl: "die Zeitungen" },
        Brief: { art: "der", g: "m", vi: "bức thư", pl: "die Briefe" },
        Sofa: { art: "das", g: "n", vi: "ghế sofa", pl: "die Sofas" },
        Wand: { art: "die", g: "f", vi: "bức tường", pl: "die Wände" },
        Fenster: { art: "das", g: "n", vi: "cửa sổ", pl: "die Fenster" },
        Tür: { art: "die", g: "f", vi: "cánh cửa", pl: "die Türen" },
        Boden: { art: "der", g: "m", vi: "sàn nhà", pl: "die Böden" },
        Flasche: { art: "die", g: "f", vi: "cái chai", pl: "die Flaschen" },
        Becher: { art: "der", g: "m", vi: "cái cốc", pl: "die Becher" },
        Glas: { art: "das", g: "n", vi: "cái ly", pl: "die Gläser" },
        Fernseher: { art: "der", g: "m", vi: "ti vi", pl: "die Fernseher" },
        Jacke: { art: "die", g: "f", vi: "áo khoác", pl: "die Jacken" },
        Garderobe: { art: "die", g: "f", vi: "chỗ treo áo", pl: "die Garderoben" },
        Haus: { art: "das", g: "n", vi: "ngôi nhà", pl: "die Häuser" },
        Fensterbrett: { art: "das", g: "n", vi: "bệ cửa sổ", pl: "die Fensterbretter" },
        Kinder: { art: "die", g: "pl", vi: "những đứa trẻ", pl: "die Kinder" },
        Eltern: { art: "die", g: "pl", vi: "bố mẹ", pl: "die Eltern" },
        Geschwister: { art: "die", g: "pl", vi: "anh chị em", pl: "die Geschwister" }
    };

    const GEBAEUDE_PLAN = [
        { floor: 4, floorLabel: "4. Etage", vnFloor: "Tầng 5 VN", links: { de: "die Post", vi: "Bưu điện" }, rechts: { de: "das Café", vi: "Quán cà phê" } },
        { floor: 3, floorLabel: "3. Etage", vnFloor: "Tầng 4 VN", links: { de: "die Garderobe", vi: "Chỗ treo áo" }, rechts: { de: "die Zeitung", vi: "Quầy báo" } },
        { floor: 2, floorLabel: "2. Etage", vnFloor: "Tầng 3 VN", links: { de: "die Bibliothek", vi: "Thư viện" }, rechts: { de: "der Lesesaal", vi: "Phòng đọc" } },
        { floor: 1, floorLabel: "1. Etage", vnFloor: "Tầng 2 VN", links: { de: "das Büro", vi: "Văn phòng" }, rechts: { de: "die Toilette", vi: "Nhà vệ sinh" } },
        { floor: 0, floorLabel: "EG (Erdgeschoss)", vnFloor: "Tầng 1 VN (Trệt)", links: { de: "der Eingang", vi: "Lối vào" }, rechts: { de: "der Ausgang", vi: "Lối ra" } }
    ];

    const PREP_9 = [
        { p: "in", vi: "bên trong", angle: 180, defaultObj: "Zeitung", verb: "liegt", ground: "Tasche", exVi: "Tờ báo nằm trong cái túi." },
        { p: "auf", vi: "trên (mặt phẳng)", angle: -90, defaultObj: "Becher", verb: "steht", ground: "Tisch", exVi: "Cái cốc đứng trên cái bàn." },
        { p: "an", vi: "sát cạnh / bám mặt đứng", angle: 0, defaultObj: "Fernseher", verb: "hängt", ground: "Wand", exVi: "Ti vi treo trên tường." },
        { p: "über", vi: "phía trên (không chạm)", angle: -50, defaultObj: "Lampe", verb: "hängt", ground: "Tisch", exVi: "Cái đèn treo phía trên bàn." },
        { p: "unter", vi: "phía dưới", angle: 90, defaultObj: "Buch", verb: "liegt", ground: "Heft", exVi: "Quyển sách nằm dưới quyển vở." },
        { p: "vor", vi: "phía trước", angle: 135, defaultObj: "Tisch", verb: "steht", ground: "Fenster", exVi: "Cái bàn đứng trước cửa sổ." },
        { p: "hinter", vi: "phía sau", angle: 45, defaultObj: "Hund", verb: "liegt", ground: "Tür", exVi: "Con chó nằm sau cánh cửa." },
        { p: "neben", vi: "bên cạnh", angle: -135, defaultObj: "Glas", verb: "steht", ground: "Flasche", exVi: "Cái ly đứng cạnh cái chai." },
        { p: "zwischen", vi: "ở giữa (2 vật)", angle: 25, defaultObj: "Tisch", verb: "steht", ground: "Stuhl und Schrank", exVi: "Cái bàn đứng giữa cái ghế và cái tủ." }
    ];

    // =========================================================================
    // 2. THEME & AUDIO HELPERS
    // =========================================================================
    function getTheme() {
        const isLight = global.b15SvgTheme === "light";
        return isLight ? {
            isLight: true,
            card: "bg-white border-slate-300 text-slate-900",
            subCard: "bg-slate-50 border-slate-200 text-slate-800",
            pillIdle: "bg-slate-100 hover:bg-slate-200 text-slate-800 border-slate-300",
            pillActive: "bg-indigo-600 text-white border-indigo-600 shadow-sm",
            muted: "text-slate-600",
            svgBg: "#f8fafc",
            svgStroke: "#94a3b8",
            svgText: "#0f172a"
        } : {
            isLight: false,
            card: "bg-slate-900 border-slate-700 text-slate-100",
            subCard: "bg-slate-800/80 border-slate-700 text-slate-200",
            pillIdle: "bg-slate-800 hover:bg-slate-700 text-slate-200 border-slate-600",
            pillActive: "bg-indigo-500 text-white border-indigo-400 shadow-sm",
            muted: "text-slate-300",
            svgBg: "#0f172a",
            svgStroke: "#475569",
            svgText: "#f8fafc"
        };
    }

    function escAttr(str) {
        return String(str || "").replace(/&/g, "&amp;").replace(/"/g, "&quot;").replace(/'/g, "\\'");
    }

    function cleanAudioText(text) {
        return String(text || "")
            .replace(/[„“"→↔€\[\]]/g, " ")
            .replace(/___/g, " ")
            .replace(/\s+/g, " ")
            .trim();
    }

    function b15_speakGerman(text, rate) {
        const clean = cleanAudioText(text);
        if (!clean) return;
        if (typeof global.speakGerman === "function") {
            global.speakGerman(clean, rate || 0.95);
        }
    }

    function b15_toggleTheme() {
        global.b15SvgTheme = (global.b15SvgTheme === "light") ? "dark" : "light";
        renderV1();
        renderV2();
        renderV3();
        renderV4();
        renderV5();
        renderV6();
    }

    function headerHtml(vNum, title, stepIdx, totalSteps, stepFnName) {
        const t = getTheme();
        const themeLabel = t.isLight ? "🌙 Nền tối" : "☀️ Nền sáng";
        return `
            <div class="flex flex-wrap items-center justify-between gap-2 pb-3 border-b ${t.isLight ? 'border-slate-200' : 'border-slate-700'}">
                <div class="flex items-center gap-2">
                    <span class="px-2.5 py-1 rounded-lg bg-indigo-600 text-white text-xs font-black">V${vNum}</span>
                    <h4 class="font-black text-sm sm:text-base">${title}</h4>
                </div>
                <div class="flex items-center gap-1.5">
                    <button type="button" onclick="${stepFnName}(-1)" class="px-2 py-1 rounded-lg border text-xs font-bold cursor-pointer ${t.pillIdle}">◀</button>
                    <span class="text-xs font-bold px-2 ${t.muted}">${stepIdx + 1} / ${totalSteps}</span>
                    <button type="button" onclick="${stepFnName}(1)" class="px-2 py-1 rounded-lg border text-xs font-bold cursor-pointer ${t.pillIdle}">▶</button>
                    <button type="button" onclick="b15_toggleTheme()" class="ml-1 px-2.5 py-1 rounded-lg border text-xs font-bold cursor-pointer ${t.pillIdle}">${themeLabel}</button>
                </div>
            </div>
        `;
    }

    // =========================================================================
    // 3. V1: MÁY MẠO TỪ AKKUSATIV (VERB_NOUN_PAIRS + NOM/AKK + EIN->DER)
    // =========================================================================
    const v1State = { subjIdx: 0, verb: "haben", noun: "Computer", artMode: "indef", repeatMode: false, step: 0 };
    const V1_PRESETS = [
        { subjIdx: 0, verb: "haben", noun: "Computer", artMode: "indef", repeatMode: false },
        { subjIdx: 2, verb: "brauchen", noun: "Schrank", artMode: "kein", repeatMode: false },
        { subjIdx: 5, verb: "besuchen", noun: "Opa", artMode: "poss", repeatMode: false },
        { subjIdx: 6, verb: "kaufen", noun: "Tasche", artMode: "poss", repeatMode: false },
        { subjIdx: 2, verb: "essen", noun: "Kuchen", artMode: "indef", repeatMode: true },
        { subjIdx: 3, verb: "kaufen", noun: "Auto", artMode: "indef", repeatMode: true }
    ];

    function renderV1() {
        const box = document.getElementById("on-tap-a1-b15-v1");
        if (!box) return;
        const t = getTheme();
        const subj = SUBJECTS_9[v1State.subjIdx] || SUBJECTS_9[0];
        const verbMeta = VERB_CONJ[v1State.verb] || VERB_CONJ.haben;
        const validNouns = verbMeta.nouns;
        if (!validNouns.includes(v1State.noun)) v1State.noun = validNouns[0];
        const nounMeta = NOUNS[v1State.noun] || NOUNS.Computer;
        const g = nounMeta.g;
        const vForm = verbMeta.forms[subj.idx];
        const subjWord = b15_capFirst(subj.raw.split(" ")[0]);

        let akkArt = "";
        let artDesc = "";
        if (v1State.artMode === "def") {
            akkArt = ART.def[g][1];
            artDesc = "Mạo từ xác định";
        } else if (v1State.artMode === "indef") {
            akkArt = ART.indef[g][1] || "";
            artDesc = "Mạo từ bất định";
        } else if (v1State.artMode === "kein") {
            akkArt = ART.kein[g][1];
            artDesc = "Phủ định kein-";
        } else {
            akkArt = b15_possessive(subj.key, g, "akk");
            artDesc = `Sở hữu (${POSS_STEM[subj.key]})`;
        }

        const defNom = ART.def[g][0];
        const defAkk = ART.def[g][1];
        let sentence = `${subjWord} ${vForm} ${akkArt ? akkArt + " " : ""}${v1State.noun}.`;
        let transVi = `${subj.vi} ${v1State.artMode === "kein" ? "không " : ""}${verbMeta.vi} ${nounMeta.vi}${v1State.artMode === "poss" ? " " + POSS_VI[subj.key] : ""}.`;
        if (v1State.repeatMode) {
            const firstArt = ART.indef[g][1] || "";
            const secondArt = ART.def[g][0];
            sentence = `${subjWord} ${vForm} ${firstArt} ${v1State.noun}. ${b15_capFirst(secondArt)} ${v1State.noun} ist neu.`;
            transVi = `${subj.vi} ${verbMeta.vi} một ${nounMeta.vi}. ${b15_capFirst(nounMeta.vi)} đó còn mới.`;
        }

        const changed = (g === "m");
        const rowsNomAkk = [
            { g: "m (đực)", key: "m", def: "der → den", indef: "ein → einen", kein: "kein → keinen", poss: "mein → meinen" },
            { g: "f (cái)", key: "f", def: "die → die", indef: "eine → eine", kein: "keine → keine", poss: "meine → meine" },
            { g: "n (trung)", key: "n", def: "das → das", indef: "ein → ein", kein: "kein → kein", poss: "mein → mein" },
            { g: "PL (số nhiều)", key: "pl", def: "die → die", indef: "(không) → –", kein: "keine → keine", poss: "meine → meine" }
        ];

        box.innerHTML = `
            <div class="p-4 sm:p-5 rounded-2xl border ${t.card} space-y-4">
                ${headerHtml(1, "Sơ đồ V1: Máy mạo từ Akkusativ (chỉ giống đực đổi đuôi -en)", v1State.step, V1_PRESETS.length, "b15_v1Step")}
                <div class="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs">
                    <div class="space-y-2">
                        <div>
                            <div class="font-bold mb-1 ${t.muted}">1. Chủ ngữ (9 ngôi):</div>
                            <div class="flex flex-wrap gap-1">
                                ${SUBJECTS_9.map((s, idx) => `<button type="button" onclick="b15_v1Set('subj', ${idx})" class="px-2 py-1 rounded-lg border font-bold cursor-pointer ${v1State.subjIdx === idx ? t.pillActive : t.pillIdle}">${s.raw}</button>`).join("")}
                            </div>
                        </div>
                        <div>
                            <div class="font-bold mb-1 ${t.muted}">2. Động từ Akkusativ:</div>
                            <div class="flex flex-wrap gap-1">
                                ${Object.keys(VERB_CONJ).map(v => `<button type="button" onclick="b15_v1Set('verb', '${v}')" class="px-2 py-1 rounded-lg border font-bold cursor-pointer ${v1State.verb === v ? t.pillActive : t.pillIdle}">${v}</button>`).join("")}
                            </div>
                        </div>
                        <div>
                            <div class="font-bold mb-1 ${t.muted}">3. Danh từ hợp nghĩa (A9):</div>
                            <div class="flex flex-wrap gap-1">
                                ${validNouns.map(n => `<button type="button" onclick="b15_v1Set('noun', '${n}')" class="px-2 py-1 rounded-lg border font-bold cursor-pointer ${v1State.noun === n ? t.pillActive : t.pillIdle}">${NOUNS[n].art} ${n}</button>`).join("")}
                            </div>
                        </div>
                        <div class="flex flex-wrap items-center gap-1.5 pt-1">
                            ${[["def", "Xác định"], ["indef", "Bất định"], ["kein", "kein-"], ["poss", "Sở hữu"]].map(([k, lb]) => `<button type="button" onclick="b15_v1Set('artMode', '${k}')" class="px-2.5 py-1 rounded-lg border font-bold cursor-pointer ${v1State.artMode === k ? t.pillActive : t.pillIdle}">${lb}</button>`).join("")}
                            <button type="button" onclick="b15_v1ToggleRepeat()" class="px-2.5 py-1 rounded-lg border font-bold cursor-pointer ${v1State.repeatMode ? 'bg-amber-600 text-white border-amber-500' : t.pillIdle}">ein → der (Nhắc lại)</button>
                        </div>
                    </div>
                    <div class="overflow-x-auto">
                        <table class="w-full text-xs border-collapse rounded-xl overflow-hidden">
                            <thead>
                                <tr class="${t.isLight ? 'bg-slate-100' : 'bg-slate-800'}">
                                    <th class="p-2 text-left">Giống</th>
                                    <th class="p-2 text-left">Xác định</th>
                                    <th class="p-2 text-left">Bất định</th>
                                    <th class="p-2 text-left">kein</th>
                                    <th class="p-2 text-left">Sở hữu</th>
                                </tr>
                            </thead>
                            <tbody>
                                ${rowsNomAkk.map(r => {
                                    const active = r.key === g;
                                    const rowCls = active
                                        ? (changed ? "bg-amber-500/20 font-black ring-1 ring-amber-400" : "bg-indigo-500/20 font-black ring-1 ring-indigo-400")
                                        : "";
                                    return `<tr class="border-t ${t.isLight ? 'border-slate-200' : 'border-slate-700'} ${rowCls}">
                                        <td class="p-1.5">${r.g}</td><td class="p-1.5">${r.def}</td><td class="p-1.5">${r.indef}</td><td class="p-1.5">${r.kein}</td><td class="p-1.5">${r.poss}</td>
                                    </tr>`;
                                }).join("")}
                            </tbody>
                        </table>
                        <div class="mt-2 p-2.5 rounded-xl border ${t.subCard} text-xs">
                            <div><span class="font-bold">${artDesc}:</span> <b>${nounMeta.art} ${v1State.noun}</b> (${g}) → <span class="px-1.5 py-0.5 rounded ${changed ? 'bg-amber-500 text-white' : 'bg-emerald-600 text-white'} font-black">${changed ? 'ĐỔI (-en): ' + akkArt : 'GIỮ NGUYÊN: ' + akkArt}</span></div>
                            <div class="mt-1 ${t.muted}">Nom: <code>${defNom}</code> → Akk: <code>${defAkk}</code></div>
                        </div>
                    </div>
                </div>
                <div class="p-3 rounded-xl border ${t.subCard} flex flex-wrap items-center justify-between gap-2">
                    <div>
                        <div class="text-base sm:text-lg font-black text-indigo-400">${sentence}</div>
                        <div class="text-xs ${t.muted}">${transVi}</div>
                    </div>
                    <button type="button" onclick="b15_speakGerman('${escAttr(sentence)}')" class="px-3 py-1.5 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-bold cursor-pointer">🔊 Nghe câu</button>
                </div>
            </div>
        `;
    }

    function b15_v1Set(field, val) {
        if (field === "subj") v1State.subjIdx = Number(val);
        else if (field === "verb") v1State.verb = val;
        else if (field === "noun") v1State.noun = val;
        else if (field === "artMode") v1State.artMode = val;
        renderV1();
    }
    function b15_v1ToggleRepeat() {
        v1State.repeatMode = !v1State.repeatMode;
        renderV1();
    }
    function b15_v1Step(delta) {
        v1State.step = (v1State.step + delta + V1_PRESETS.length) % V1_PRESETS.length;
        Object.assign(v1State, V1_PRESETS[v1State.step]);
        renderV1();
    }

    // =========================================================================
    // 4. V2: KHUNG CÂU MODALVERB (SATZKLAMMER)
    // =========================================================================
    const V2_INF = [
        { inf: "aufstehen", tail: "um sieben Uhr", vi: "dậy lúc bảy giờ", sep: true },
        { inf: "sprechen", tail: "drei Sprachen", vi: "nói ba ngôn ngữ", sep: false },
        { inf: "kochen", tail: "heute Reis", vi: "nấu cơm hôm nay", sep: false },
        { inf: "arbeiten", tail: "am Samstag", vi: "làm việc vào thứ Bảy", sep: false },
        { inf: "mitbringen", tail: "einen Kuchen", vi: "mang theo một cái bánh", sep: true }
    ];
    const v2State = { subjIdx: 0, modal: "können", infIdx: 1, mode: "normal", step: 0 };
    const V2_PRESETS = [
        { subjIdx: 0, modal: "können", infIdx: 1, mode: "normal" },
        { subjIdx: 1, modal: "müssen", infIdx: 0, mode: "question" },
        { subjIdx: 6, modal: "müssen", infIdx: 3, mode: "neg" },
        { subjIdx: 2, modal: "können", infIdx: 2, mode: "normal" },
        { subjIdx: 5, modal: "müssen", infIdx: 4, mode: "normal" }
    ];

    function renderV2() {
        const box = document.getElementById("on-tap-a1-b15-v2");
        if (!box) return;
        const t = getTheme();
        const subj = SUBJECTS_9[v2State.subjIdx] || SUBJECTS_9[0];
        const mForm = MODAL[v2State.modal][subj.idx];
        const item = V2_INF[v2State.infIdx] || V2_INF[0];
        const subjRaw = subj.raw.split(" ")[0];
        const modalVi = v2State.modal === "können" ? "có thể" : "phải";

        let slot1 = b15_capFirst(subjRaw);
        let slot2 = mForm;
        let mid = item.tail;
        let end = item.inf;
        let sentence = "";
        let trans = "";

        if (v2State.mode === "question") {
            slot1 = b15_capFirst(mForm);
            slot2 = subj.key === "Sie" ? "Sie" : subjRaw;
            sentence = `${slot1} ${slot2} ${mid} ${end}?`;
            trans = `${subj.vi} ${modalVi} ${item.vi} không?`;
        } else if (v2State.mode === "neg") {
            mid = `${item.tail} nicht`;
            sentence = `${slot1} ${slot2} ${mid} ${end}.`;
            trans = `${subj.vi} ${v2State.modal === "müssen" ? "không phải" : "không thể"} ${item.vi}.`;
        } else {
            sentence = `${slot1} ${slot2} ${mid} ${end}.`;
            trans = `${subj.vi} ${modalVi} ${item.vi}.`;
        }

        box.innerHTML = `
            <div class="p-4 sm:p-5 rounded-2xl border ${t.card} space-y-4">
                ${headerHtml(2, "Sơ đồ V2: Khung câu Modalverb (Satzklammer) — Nguyên mẫu luôn ở CUỐI CÂU", v2State.step, V2_PRESETS.length, "b15_v2Step")}
                <div class="space-y-2 text-xs">
                    <div class="flex flex-wrap gap-1 items-center">
                        <span class="font-bold mr-1 ${t.muted}">Ngôi:</span>
                        ${SUBJECTS_9.map((s, idx) => `<button type="button" onclick="b15_v2Set('subj', ${idx})" class="px-2 py-1 rounded-lg border font-bold cursor-pointer ${v2State.subjIdx === idx ? t.pillActive : t.pillIdle}">${s.raw}</button>`).join("")}
                    </div>
                    <div class="flex flex-wrap gap-1 items-center">
                        <span class="font-bold mr-1 ${t.muted}">Modal:</span>
                        ${["können", "müssen"].map(m => `<button type="button" onclick="b15_v2Set('modal', '${m}')" class="px-2.5 py-1 rounded-lg border font-bold cursor-pointer ${v2State.modal === m ? t.pillActive : t.pillIdle}">${m}</button>`).join("")}
                        <span class="font-bold ml-2 mr-1 ${t.muted}">Chế độ:</span>
                        ${[["normal", "Khẳng định"], ["question", "Câu hỏi Ja/Nein"], ["neg", "Phủ định nicht"]].map(([k, lb]) => `<button type="button" onclick="b15_v2Set('mode', '${k}')" class="px-2.5 py-1 rounded-lg border font-bold cursor-pointer ${v2State.mode === k ? t.pillActive : t.pillIdle}">${lb}</button>`).join("")}
                    </div>
                    <div class="flex flex-wrap gap-1 items-center">
                        <span class="font-bold mr-1 ${t.muted}">Hành động:</span>
                        ${V2_INF.map((it, idx) => `<button type="button" onclick="b15_v2Set('inf', ${idx})" class="px-2 py-1 rounded-lg border font-bold cursor-pointer ${v2State.infIdx === idx ? t.pillActive : t.pillIdle}">${it.tail} + ${it.inf}${it.sep ? ' (tách)' : ''}</button>`).join("")}
                    </div>
                </div>
                <div class="grid grid-cols-1 sm:grid-cols-4 gap-2 text-center text-xs">
                    <div class="p-3 rounded-xl border ${t.subCard}">
                        <div class="text-[10px] font-bold uppercase ${t.muted}">${v2State.mode === 'question' ? 'Vị trí 1 (Hỏi)' : 'Vị trí 1 (Chủ ngữ)'}</div>
                        <div class="text-base font-black mt-1">${slot1}</div>
                    </div>
                    <div class="p-3 rounded-xl border-2 border-indigo-500 bg-indigo-500/15">
                        <div class="text-[10px] font-black uppercase text-indigo-400">${v2State.mode === 'question' ? 'Chủ ngữ' : 'Vị trí 2 (Modal chia)'}</div>
                        <div class="text-base font-black mt-1">${slot2}</div>
                    </div>
                    <div class="p-3 rounded-xl border ${t.subCard}">
                        <div class="text-[10px] font-bold uppercase ${t.muted}">Phần giữa câu</div>
                        <div class="text-base font-bold mt-1">${mid}</div>
                    </div>
                    <div class="p-3 rounded-xl border-2 border-amber-500 bg-amber-500/15">
                        <div class="text-[10px] font-black uppercase text-amber-400">CUỐI CÂU (Infinitiv)</div>
                        <div class="text-base font-black mt-1">${end}</div>
                    </div>
                </div>
                ${item.sep ? `<div class="text-xs px-3 py-2 rounded-lg bg-amber-500/15 border border-amber-500/40 text-amber-300 font-semibold">⚠️ Động từ tách <b>${item.inf}</b> đứng sau Modal thì giữ nguyên mẫu không tách!</div>` : ""}
                <div class="p-3 rounded-xl border ${t.subCard} flex flex-wrap items-center justify-between gap-2">
                    <div>
                        <div class="text-base sm:text-lg font-black text-indigo-400">${sentence}</div>
                        <div class="text-xs ${t.muted}">${trans}</div>
                    </div>
                    <button type="button" onclick="b15_speakGerman('${escAttr(sentence)}')" class="px-3 py-1.5 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-bold cursor-pointer">🔊 Nghe câu</button>
                </div>
            </div>
        `;
    }

    function b15_v2Set(field, val) {
        if (field === "subj") v2State.subjIdx = Number(val);
        else if (field === "modal") v2State.modal = val;
        else if (field === "inf") v2State.infIdx = Number(val);
        else if (field === "mode") v2State.mode = val;
        renderV2();
    }
    function b15_v2Step(delta) {
        v2State.step = (v2State.step + delta + V2_PRESETS.length) % V2_PRESETS.length;
        Object.assign(v2State, V2_PRESETS[v2State.step]);
        renderV2();
    }

    // =========================================================================
    // 5. V3: MÁY ĐỌC SỐ (KARDINALZAHLEN 0-999.999 + EURO)
    // =========================================================================
    const V3_PRESETS = [0, 1, 16, 17, 21, 100, 101, 250, 1250, 10000, 45000, 999999];
    const v3State = { num: 10000, euroMode: true, step: 9 };

    function renderV3() {
        const box = document.getElementById("on-tap-a1-b15-v3");
        if (!box) return;
        const t = getTheme();
        const n = Math.max(0, Math.min(999999, Math.floor(Number(v3State.num) || 0)));
        const words = v3State.euroMode ? b15_priceWords(n, 0) : b15_cardinal(n, false);
        const formatted = v3State.euroMode ? `${b15_formatDeNumber(n)} Euro` : b15_formatDeNumber(n);

        // Tô màu tausend / hundert / und
        const colored = words
            .replace(/(tausend)/g, '<span class="text-rose-400 font-black">$1</span>')
            .replace(/(hundert)/g, '<span class="text-amber-400 font-black">$1</span>')
            .replace(/(und)/g, '<span class="text-emerald-400 font-black">$1</span>');

        box.innerHTML = `
            <div class="p-4 sm:p-5 rounded-2xl border ${t.card} space-y-4">
                ${headerHtml(3, "Sơ đồ V3: Máy đọc số tiếng Đức (0 – 999.999) & Giá tiền (€)", v3State.step, V3_PRESETS.length, "b15_v3Step")}
                <div class="flex flex-wrap items-center gap-2 text-xs">
                    <label class="font-bold ${t.muted}">Nhập số (0–999.999):</label>
                    <input id="b15-v3-input" type="number" min="0" max="999999" value="${n}" oninput="b15_v3SetNum(this.value)" class="w-32 px-3 py-1.5 rounded-lg border font-black text-sm ${t.isLight ? 'bg-white border-slate-300 text-slate-900' : 'bg-slate-800 border-slate-600 text-white'}" />
                    <button type="button" onclick="b15_v3ToggleEuro()" class="px-3 py-1.5 rounded-lg border font-bold cursor-pointer ${v3State.euroMode ? 'bg-amber-600 text-white border-amber-500' : t.pillIdle}">💶 Chế độ giá tiền (Euro)</button>
                </div>
                <div class="flex flex-wrap gap-1.5 text-xs">
                    ${V3_PRESETS.map((pv, idx) => `<button type="button" onclick="b15_v3SelectPreset(${idx})" class="px-2 py-1 rounded-lg border font-bold cursor-pointer ${n === pv ? t.pillActive : t.pillIdle}">${b15_formatDeNumber(pv)}</button>`).join("")}
                </div>
                <div class="p-4 rounded-xl border ${t.subCard} flex flex-wrap items-center justify-between gap-3">
                    <div class="space-y-1">
                        <div class="text-xs font-bold ${t.muted}">Hiển thị chuẩn Đức: <span class="text-indigo-400 font-black">${formatted}</span></div>
                        <div class="text-lg sm:text-xl font-black break-all">${colored}</div>
                        <div class="text-[11px] ${t.muted}">Quy ước màu: <span class="text-rose-400 font-bold">tausend</span> (nghìn) · <span class="text-amber-400 font-bold">hundert</span> (trăm) · <span class="text-emerald-400 font-bold">und</span> (nối đơn vị + chục)</div>
                    </div>
                    <button type="button" onclick="b15_speakGerman('${escAttr(words)}')" class="px-3 py-1.5 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-bold cursor-pointer">🔊 Nghe đọc bằng chữ</button>
                </div>
            </div>
        `;
    }

    function b15_v3SetNum(val) {
        const n = Math.max(0, Math.min(999999, Math.floor(Number(val) || 0)));
        v3State.num = n;
        renderV3();
    }
    function b15_v3ToggleEuro() {
        v3State.euroMode = !v3State.euroMode;
        renderV3();
    }
    function b15_v3SelectPreset(idx) {
        v3State.step = idx;
        v3State.num = V3_PRESETS[idx];
        renderV3();
    }
    function b15_v3Step(delta) {
        v3State.step = (v3State.step + delta + V3_PRESETS.length) % V3_PRESETS.length;
        v3State.num = V3_PRESETS[v3State.step];
        renderV3();
    }

    // =========================================================================
    // 6. V4: MÁY SỐ THỨ TỰ & NGÀY SINH
    // =========================================================================
    const V4_PRESETS = [
        { d: 12, m: 4, y: 1990 },
        { d: 5, m: 12, y: 2009 },
        { d: 17, m: 8, y: 1993 },
        { d: 9, m: 11, y: 2012 },
        { d: 16, m: 1, y: 1978 },
        { d: 24, m: 3, y: 2022 }
    ];
    const v4State = { d: 12, m: 4, y: 1990, step: 0 };

    function renderV4() {
        const box = document.getElementById("on-tap-a1-b15-v4");
        if (!box) return;
        const t = getTheme();
        const d = Math.max(1, Math.min(31, Number(v4State.d) || 12));
        const m = Math.max(1, Math.min(12, Number(v4State.m) || 4));
        const y = Math.max(1950, Math.min(2025, Number(v4State.y) || 1990));
        const ordDat = b15_ordinal(d, "en");
        const ordBase = ordDat.slice(0, -1); // ends with t
        const way1 = `Ich bin am ${b15_dateWords(d, m, y, false)} geboren.`;
        const way2 = `Ich bin am ${b15_dateWords(d, m, y, true)} geboren.`;
        const highlightOrd = `${ordBase.slice(0, -1)}<span class="px-1 rounded bg-amber-500 text-white font-black">en</span>`;

        box.innerHTML = `
            <div class="p-4 sm:p-5 rounded-2xl border ${t.card} space-y-4">
                ${headerHtml(4, "Sơ đồ V4: Máy số thứ tự & Ngày sinh (am + số thứ tự -en)", v4State.step, V4_PRESETS.length, "b15_v4Step")}
                <div class="flex flex-wrap gap-2 items-center text-xs">
                    <label class="font-bold">Ngày:</label>
                    <select onchange="b15_v4Set('d', this.value)" class="px-2 py-1 rounded-lg border font-bold ${t.isLight ? 'bg-white border-slate-300 text-slate-900' : 'bg-slate-800 border-slate-600 text-white'}">
                        ${Array.from({ length: 31 }, (_, k) => k + 1).map(n => `<option value="${n}" ${n === d ? "selected" : ""}>${n}.</option>`).join("")}
                    </select>
                    <label class="font-bold">Tháng:</label>
                    <select onchange="b15_v4Set('m', this.value)" class="px-2 py-1 rounded-lg border font-bold ${t.isLight ? 'bg-white border-slate-300 text-slate-900' : 'bg-slate-800 border-slate-600 text-white'}">
                        ${MONTHS.map((mon, idx) => `<option value="${idx + 1}" ${idx + 1 === m ? "selected" : ""}>${idx + 1}. ${mon}</option>`).join("")}
                    </select>
                    <label class="font-bold">Năm:</label>
                    <input type="number" min="1950" max="2025" value="${y}" onchange="b15_v4Set('y', this.value)" class="w-24 px-2 py-1 rounded-lg border font-bold ${t.isLight ? 'bg-white border-slate-300 text-slate-900' : 'bg-slate-800 border-slate-600 text-white'}" />
                </div>
                <div class="flex flex-wrap gap-1.5 text-xs">
                    ${V4_PRESETS.map((p, idx) => `<button type="button" onclick="b15_v4SelectPreset(${idx})" class="px-2.5 py-1 rounded-lg border font-bold cursor-pointer ${v4State.step === idx ? t.pillActive : t.pillIdle}">${p.d}.${p.m}.${p.y}</button>`).join("")}
                </div>
                <div class="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs">
                    <div class="p-3 rounded-xl border ${t.subCard} space-y-2">
                        <div class="font-bold text-indigo-400">Cách 1 (Tên tháng):</div>
                        <div class="text-sm font-black">Ich bin am ${highlightOrd} ${MONTHS[m - 1]} ${b15_yearWords(y)} geboren.</div>
                        <button type="button" onclick="b15_speakGerman('${escAttr(way1)}')" class="px-2.5 py-1 rounded-lg bg-indigo-600 text-white font-bold cursor-pointer">🔊 Nghe cách 1</button>
                    </div>
                    <div class="p-3 rounded-xl border ${t.subCard} space-y-2">
                        <div class="font-bold text-amber-400">Cách 2 (Tháng dạng số thứ tự):</div>
                        <div class="text-sm font-black">Ich bin am ${highlightOrd} ${b15_capFirst(b15_ordinal(m, "en"))} ${b15_yearWords(y)} geboren.</div>
                        <button type="button" onclick="b15_speakGerman('${escAttr(way2)}')" class="px-2.5 py-1 rounded-lg bg-amber-600 text-white font-bold cursor-pointer">🔊 Nghe cách 2</button>
                    </div>
                </div>
                <div class="text-xs ${t.muted}">Dịch: <b>Tôi sinh ngày ${d} tháng ${m} năm ${y}.</b> · Lưu ý: sau <code>am</code> (Dativ) số thứ tự luôn thêm <b>-en</b>.</div>
            </div>
        `;
    }

    function b15_v4Set(f, val) {
        if (f === "d") v4State.d = Number(val);
        else if (f === "m") v4State.m = Number(val);
        else if (f === "y") v4State.y = Math.max(1950, Math.min(2025, Number(val) || 1990));
        renderV4();
    }
    function b15_v4SelectPreset(idx) {
        v4State.step = idx;
        Object.assign(v4State, V4_PRESETS[idx]);
        renderV4();
    }
    function b15_v4Step(delta) {
        v4State.step = (v4State.step + delta + V4_PRESETS.length) % V4_PRESETS.length;
        Object.assign(v4State, V4_PRESETS[v4State.step]);
        renderV4();
    }

    // =========================================================================
    // 7. V5: TÒA NHÀ TƯƠNG TÁC (GEBÄUDEPLAN)
    // =========================================================================
    const V5_ALL_ROOMS = [];
    GEBAEUDE_PLAN.forEach(row => {
        V5_ALL_ROOMS.push({ floor: row.floor, side: "links", room: row.links.de, vi: row.links.vi, vnFloor: row.vnFloor });
        V5_ALL_ROOMS.push({ floor: row.floor, side: "rechts", room: row.rechts.de, vi: row.rechts.vi, vnFloor: row.vnFloor });
    });
    const v5State = { selectedIdx: 4, quizTargetIdx: null, quizFeedback: "" };

    function b15_buildingSentence(item) {
        const roomCap = b15_capFirst(item.room);
        if (item.floor === 0) {
            return `${roomCap} liegt im Erdgeschoss ${item.side}.`;
        }
        return `${roomCap} liegt in der ${b15_ordinal(item.floor, "en")} Etage ${item.side}.`;
    }

    function renderV5() {
        const box = document.getElementById("on-tap-a1-b15-v5");
        if (!box) return;
        const t = getTheme();
        const cur = V5_ALL_ROOMS[v5State.selectedIdx] || V5_ALL_ROOMS[0];
        const sentence = b15_buildingSentence(cur);
        const sideVi = cur.side === "links" ? "bên trái" : "bên phải";
        const floorVi = cur.floor === 0 ? "tầng trệt" : `tầng ${cur.floor} (${cur.floor}. Etage = ${cur.vnFloor})`;
        const trans = `${cur.vi} nằm ở ${floorVi} ${sideVi}.`;

        box.innerHTML = `
            <div class="p-4 sm:p-5 rounded-2xl border ${t.card} space-y-4">
                ${headerHtml(5, "Sơ đồ V5: Tòa nhà tương tác (Gebäudeplan — bấm từng phòng để nghe vị trí)", v5State.selectedIdx, V5_ALL_ROOMS.length, "b15_v5Step")}
                <div class="flex flex-wrap items-center justify-between gap-2 text-xs">
                    <span class="px-2.5 py-1 rounded-lg bg-amber-500/20 border border-amber-500/40 text-amber-300 font-bold">⚠️ Ở Đức: das Erdgeschoss = tầng trệt (tầng 1 VN); die erste Etage = tầng 2 VN.</span>
                    <button type="button" onclick="b15_v5RandomQuiz()" class="px-3 py-1.5 rounded-lg bg-emerald-600 hover:bg-emerald-500 text-white font-bold cursor-pointer">🎲 Hỏi ngẫu nhiên: Wo liegt …?</button>
                </div>
                ${v5State.quizTargetIdx !== null ? `<div class="p-2.5 rounded-xl bg-indigo-500/20 border border-indigo-400 text-xs font-bold">${v5State.quizFeedback || `Hãy bấm đúng ô của <b>${V5_ALL_ROOMS[v5State.quizTargetIdx].room}</b> (${V5_ALL_ROOMS[v5State.quizTargetIdx].vi}) trên sơ đồ bên dưới!`}</div>` : ""}
                <div class="overflow-x-auto">
                    <div class="min-w-[440px] space-y-1.5">
                        <div class="grid grid-cols-12 gap-2 text-center text-[11px] font-black uppercase ${t.muted}">
                            <div class="col-span-4">Tầng (Đức / VN)</div>
                            <div class="col-span-4">links (Bên trái)</div>
                            <div class="col-span-4">rechts (Bên phải)</div>
                        </div>
                        ${GEBAEUDE_PLAN.map(row => {
                            const lIdx = V5_ALL_ROOMS.findIndex(x => x.floor === row.floor && x.side === "links");
                            const rIdx = V5_ALL_ROOMS.findIndex(x => x.floor === row.floor && x.side === "rechts");
                            const lActive = v5State.selectedIdx === lIdx;
                            const rActive = v5State.selectedIdx === rIdx;
                            return `
                                <div class="grid grid-cols-12 gap-2 items-stretch text-xs">
                                    <div class="col-span-4 p-2.5 rounded-xl border ${t.subCard} flex flex-col justify-center">
                                        <div class="font-black">${row.floorLabel}</div>
                                        <div class="text-[10px] ${t.muted}">${row.vnFloor}</div>
                                    </div>
                                    <button type="button" onclick="b15_v5SelectRoom(${lIdx})" class="col-span-4 p-2.5 rounded-xl border text-left cursor-pointer transition ${lActive ? 'bg-indigo-600 text-white border-indigo-400 shadow-md' : t.pillIdle}">
                                        <div class="font-black">${row.links.de}</div>
                                        <div class="text-[11px] opacity-85">${row.links.vi}</div>
                                    </button>
                                    <button type="button" onclick="b15_v5SelectRoom(${rIdx})" class="col-span-4 p-2.5 rounded-xl border text-left cursor-pointer transition ${rActive ? 'bg-indigo-600 text-white border-indigo-400 shadow-md' : t.pillIdle}">
                                        <div class="font-black">${row.rechts.de}</div>
                                        <div class="text-[11px] opacity-85">${row.rechts.vi}</div>
                                    </button>
                                </div>
                            `;
                        }).join("")}
                    </div>
                </div>
                <div class="p-3 rounded-xl border ${t.subCard} flex flex-wrap items-center justify-between gap-2">
                    <div>
                        <div class="text-base font-black text-indigo-400">${sentence}</div>
                        <div class="text-xs ${t.muted}">${trans}</div>
                    </div>
                    <button type="button" onclick="b15_speakGerman('${escAttr(sentence)}')" class="px-3 py-1.5 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-bold cursor-pointer">🔊 Nghe câu</button>
                </div>
            </div>
        `;
    }

    function b15_v5SelectRoom(idx) {
        v5State.selectedIdx = idx;
        if (v5State.quizTargetIdx !== null) {
            if (idx === v5State.quizTargetIdx) {
                v5State.quizFeedback = `✅ Chính xác! ${b15_buildingSentence(V5_ALL_ROOMS[idx])}`;
            } else {
                const tgt = V5_ALL_ROOMS[v5State.quizTargetIdx];
                v5State.quizFeedback = `❌ Chưa đúng. Hãy tìm <b>${tgt.room}</b> (${tgt.vi})!`;
            }
        }
        renderV5();
    }
    function b15_v5Step(delta) {
        v5State.quizTargetIdx = null;
        v5State.selectedIdx = (v5State.selectedIdx + delta + V5_ALL_ROOMS.length) % V5_ALL_ROOMS.length;
        renderV5();
    }
    function b15_v5RandomQuiz() {
        const idx = Math.floor(Math.random() * V5_ALL_ROOMS.length);
        v5State.quizTargetIdx = idx;
        v5State.quizFeedback = "";
        renderV5();
    }

    // =========================================================================
    // 8. V6: HÌNH HỘP 9 GIỚI TỪ + DATIV (WO?)
    // =========================================================================
    const v6State = { prepIdx: 1 };

    function renderV6() {
        const box = document.getElementById("on-tap-a1-b15-v6");
        if (!box) return;
        const t = getTheme();
        const cur = PREP_9[v6State.prepIdx] || PREP_9[0];

        let groundPhrase = "";
        let contractNote = "";
        if (cur.p === "zwischen") {
            groundPhrase = "zwischen dem Stuhl und dem Schrank";
        } else {
            const gInfo = NOUNS[cur.ground];
            const datArt = ART.def[gInfo.g][2];
            groundPhrase = `${cur.p} ${datArt} ${cur.ground}`;
            if ((cur.p === "in" || cur.p === "an") && datArt === "dem") {
                const c = (cur.p === "in" ? "im" : "am") + " " + cur.ground;
                contractNote = `Rút gọn thường dùng: <b>${c}</b> (${cur.p} + dem)`;
            }
        }
        const objArt = NOUNS[cur.defaultObj].art;
        const sentence = `${b15_capFirst(objArt)} ${cur.defaultObj} ${cur.verb} ${groundPhrase}.`;

        // SVG positions for 9 prepositions around a center box
        const posMap = {
            über: [180, 26],
            auf: [180, 62],
            neben: [60, 112],
            in: [180, 112],
            an: [300, 112],
            vor: [92, 166],
            unter: [180, 198],
            hinter: [268, 166],
            zwischen: [305, 42]
        };

        box.innerHTML = `
            <div class="p-4 sm:p-5 rounded-2xl border ${t.card} space-y-4">
                ${headerHtml(6, "Sơ đồ V6: Hình hộp 9 giới từ chỉ vị trí + Dativ (Wo?)", v6State.prepIdx, PREP_9.length, "b15_v6Step")}
                <div class="grid grid-cols-1 md:grid-cols-2 gap-3 items-center">
                    <div class="rounded-xl border ${t.subCard} p-2 flex justify-center">
                        <svg viewBox="0 0 360 225" class="w-full max-w-[360px] h-auto" xmlns="http://www.w3.org/2000/svg">
                            <rect x="0" y="0" width="360" height="225" rx="12" fill="${t.svgBg}" />
                            <rect x="130" y="78" width="100" height="68" rx="10" fill="#1e293b" stroke="#6366f1" stroke-width="2.5" />
                            <text x="180" y="140" text-anchor="middle" font-size="9" fill="#94a3b8" font-weight="bold">HÌNH HỘP (WO?)</text>
                            ${PREP_9.map((pr, idx) => {
                                const [cx, cy] = posMap[pr.p];
                                const active = idx === v6State.prepIdx;
                                return `
                                    <g style="cursor:pointer" onclick="b15_v6Select(${idx})">
                                        <rect x="${cx - 34}" y="${cy - 14}" width="68" height="26" rx="13" fill="${active ? '#4f46e5' : (t.isLight ? '#e2e8f0' : '#334155')}" stroke="${active ? '#a5b4fc' : '#64748b'}" stroke-width="1.5" />
                                        <text x="${cx}" y="${cy + 3}" text-anchor="middle" font-size="11" font-weight="bold" fill="${active ? '#ffffff' : t.svgText}">${pr.p}</text>
                                    </g>
                                `;
                            }).join("")}
                        </svg>
                    </div>
                    <div class="space-y-2.5 text-xs">
                        <div class="flex flex-wrap gap-1">
                            ${PREP_9.map((pr, idx) => `<button type="button" onclick="b15_v6Select(${idx})" class="px-2.5 py-1 rounded-lg border font-bold cursor-pointer ${idx === v6State.prepIdx ? t.pillActive : t.pillIdle}">${pr.p} (${pr.vi})</button>`).join("")}
                        </div>
                        <div class="p-3 rounded-xl border ${t.subCard} space-y-1">
                            <div><span class="font-bold">Động từ vị trí:</span> <span class="px-1.5 py-0.5 rounded bg-indigo-600 text-white font-bold">${cur.verb}</span></div>
                            <div><span class="font-bold">Bảng Dativ:</span> m/n → <b>dem</b> · f → <b>der</b> · PL → <b>den + n</b></div>
                            ${contractNote ? `<div class="text-amber-400">${contractNote}</div>` : ""}
                        </div>
                        <div class="p-3 rounded-xl border ${t.subCard} flex flex-wrap items-center justify-between gap-2">
                            <div>
                                <div class="text-sm font-black text-indigo-400">${sentence}</div>
                                <div class="text-xs ${t.muted}">${cur.exVi}</div>
                            </div>
                            <button type="button" onclick="b15_speakGerman('${escAttr(sentence)}')" class="px-3 py-1.5 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-bold cursor-pointer">🔊 Nghe</button>
                        </div>
                    </div>
                </div>
            </div>
        `;
    }

    function b15_v6Select(idx) {
        v6State.prepIdx = idx;
        renderV6();
    }
    function b15_v6Step(delta) {
        v6State.prepIdx = (v6State.prepIdx + delta + PREP_9.length) % PREP_9.length;
        renderV6();
    }

    function b15_initReviewSvgDiagrams() {
        renderV1();
        renderV2();
        renderV3();
        renderV4();
        renderV5();
        renderV6();
    }

    // =========================================================================
    // 9. MINI BUILDING SVG CHO DẠNG 18 (toa_nha_vi_tri) & ĐÁP ÁN EVALUATOR
    // =========================================================================
    function renderB15BuildingCardSvg(ex, extra) {
        const floor = Number(extra && extra.floor !== undefined ? extra.floor : 1);
        const side = (extra && extra.side) || "links";
        const room = (extra && extra.room) || "";
        return `
            <div class="my-3 p-3 rounded-2xl bg-slate-900 border border-slate-700 text-slate-100">
                <div class="text-[11px] font-bold text-indigo-300 mb-2">🏢 Sơ đồ tòa nhà (Gebäudeplan — 1. Etage = tầng 2 VN):</div>
                <div class="space-y-1 text-[11px]">
                    ${GEBAEUDE_PLAN.map(row => {
                        const hitL = row.floor === floor && side === "links";
                        const hitR = row.floor === floor && side === "rechts";
                        return `
                            <div class="grid grid-cols-12 gap-1.5 items-center">
                                <div class="col-span-4 px-2 py-1 rounded bg-slate-800 font-bold text-slate-300">${row.floorLabel}</div>
                                <div class="col-span-4 px-2 py-1 rounded border ${hitL ? 'bg-amber-500 text-slate-950 border-amber-300 font-black' : 'bg-slate-800/60 border-slate-700 text-slate-300'}">${hitL ? '📍 ' : ''}${row.links.de}</div>
                                <div class="col-span-4 px-2 py-1 rounded border ${hitR ? 'bg-amber-500 text-slate-950 border-amber-300 font-black' : 'bg-slate-800/60 border-slate-700 text-slate-300'}">${hitR ? '📍 ' : ''}${row.rechts.de}</div>
                            </div>
                        `;
                    }).join("")}
                </div>
            </div>
        `;
    }

    function normalizeB15NumberOrDate(s) {
        return String(s || "")
            .toLowerCase()
            .replace(/ä/g, "ae")
            .replace(/ö/g, "oe")
            .replace(/ü/g, "ue")
            .replace(/ß/g, "ss")
            .replace(/[.?!,;:\-\s]+/g, "");
    }

    function evaluateLesson15NumberOrDateAnswer(userInput, ex, extra) {
        const uNorm = normalizeB15NumberOrDate(userInput);
        if (!uNorm) return false;
        const cands = [ex && ex.correct_answer];
        if (extra && Array.isArray(extra.accepted_answers)) {
            extra.accepted_answers.forEach(a => cands.push(a));
        }
        return cands.some(c => c && normalizeB15NumberOrDate(c) === uNorm);
    }

    // =========================================================================
    // 10. BROWSER RANDOM GENERATOR CHO BÀI 15 (150 CÂU / 18 DẠNG)
    // =========================================================================
    const B15_COUNTS = [
        ["trac_nghiem", 16], ["dien_khuyet", 16], ["dich_nghia_vd", 6], ["dich_nghia_dv", 6],
        ["noi_o", 8], ["dien_tao_cau", 10], ["nghe_dien", 10], ["dich_cau_vd", 8],
        ["dich_cau_dv", 8], ["sap_xep_cau", 10], ["phan_loai_giong", 4], ["tim_loi_sai", 10],
        ["dung_sai", 6], ["hoi_thoai_sap_xep", 4], ["phan_loai_cach", 6], ["viet_so_bang_chu", 8],
        ["viet_ngay_thang", 8], ["toa_nha_vi_tri", 6]
    ];

    function makeRng(seed) {
        let s = Number(seed) || Math.floor(Math.random() * 1e8) + 1;
        return function () {
            s = (s * 1664525 + 1013904223) >>> 0;
            return s / 4294967296;
        };
    }

    function pick(rng, arr) {
        return arr[Math.floor(rng() * arr.length)];
    }

    function shuffleWith(rng, arr) {
        const copy = arr.slice();
        for (let i = copy.length - 1; i > 0; i--) {
            const j = Math.floor(rng() * (i + 1));
            const tmp = copy[i];
            copy[i] = copy[j];
            copy[j] = tmp;
        }
        return copy;
    }

    function normQKey(str) {
        return String(str || "")
            .toLowerCase()
            .replace(/^câu\s+\d+\s*:\s*/i, "")
            .replace(/[„“"'.,!?;:\s]+/g, " ")
            .trim();
    }

    function buildSingleB15Question(rng, exType, qNum, slotIdx, baseDialogs, baseReadings) {
        const subj = SUBJECTS_9[Math.floor(rng() * 8)]; // avoid 'es' for human actions
        if (exType === "viet_so_bang_chu") {
            const mode = slotIdx % 4;
            if (mode === 0) {
                const n = 21 + Math.floor(rng() * 78);
                const ans = b15_cardinal(n, false);
                return {
                    id: qNum, exercise_type: exType, exp_reward: 15,
                    question: `Câu ${qNum}: Viết bằng chữ: **${n}**`,
                    options: null, correct_answer: ans,
                    explanation: `${n} đọc là **${ans}**.`,
                    extra_data: { number: n, accepted_answers: b15_cardinalVariants(n, false), translation: `Số ${n}`, audio_text: ans }
                };
            }
            if (mode === 1) {
                const n = 102 + Math.floor(rng() * 890);
                const ans = b15_cardinal(n, false);
                return {
                    id: qNum, exercise_type: exType, exp_reward: 15,
                    question: `Câu ${qNum}: Viết bằng chữ: **${n}**`,
                    options: null, correct_answer: ans,
                    explanation: `${n} đọc là **${ans}**.`,
                    extra_data: { number: n, accepted_answers: b15_cardinalVariants(n, false), translation: `Số ${n}`, audio_text: ans }
                };
            }
            if (mode === 2) {
                const euro = (2 + Math.floor(rng() * 45)) * 1000 + pick(rng, [0, 150, 250, 500]);
                const fmt = `${b15_formatDeNumber(euro)} Euro`;
                const ans = b15_priceWords(euro, 0);
                return {
                    id: qNum, exercise_type: exType, exp_reward: 15,
                    question: `Câu ${qNum}: Viết bằng chữ (giá tiền): **${fmt}**`,
                    options: null, correct_answer: ans,
                    explanation: `${fmt} đọc là **${ans}**.`,
                    extra_data: { euro: euro, accepted_answers: b15_cardinalVariants(euro, true), translation: `${b15_formatDeNumber(euro)} euro`, audio_text: ans }
                };
            }
            const euro = 1 + Math.floor(rng() * 25);
            const cent = pick(rng, [10, 20, 30, 40, 50, 60, 75, 80, 90, 99]);
            const fmt = `${euro},${String(cent).padStart(2, "0")} €`;
            const ans = b15_priceWords(euro, cent);
            return {
                id: qNum, exercise_type: exType, exp_reward: 15,
                question: `Câu ${qNum}: Viết bằng chữ (giá tiền): **${fmt}**`,
                options: null, correct_answer: ans,
                explanation: `${fmt} đọc là **${ans}**.`,
                extra_data: { euro: euro, cent: cent, accepted_answers: [ans], translation: `${euro} euro ${cent} xu`, audio_text: ans }
            };
        }

        if (exType === "viet_ngay_thang") {
            const y = 1955 + Math.floor(rng() * 68);
            const m = 1 + Math.floor(rng() * 12);
            const maxD = m === 2 ? 28 : ([4, 6, 9, 11].includes(m) ? 30 : 31);
            const d = 1 + Math.floor(rng() * maxD);
            if (slotIdx === 6) {
                const ans = b15_dateNomWords(d, m);
                const alt = `${b15_ordinal(d, "e")} ${b15_capFirst(b15_ordinal(m, "e"))}`;
                return {
                    id: qNum, exercise_type: exType, exp_reward: 15,
                    question: `Câu ${qNum}: Viết phần sau \`Heute ist der\` (Nominativ, không có năm): „Heute ist der **${d}.${m}.**“`,
                    options: null, correct_answer: ans,
                    explanation: `\`Heute ist der\` là Nominativ (đuôi \`-e\`) → **${ans}**.`,
                    extra_data: { day: d, month: m, case: "nom", accepted_answers: [ans, alt], translation: `Hôm nay là ngày ${d} tháng ${m}.`, audio_text: `Heute ist der ${ans}.` }
                };
            }
            const ans = b15_dateWords(d, m, y, false);
            const ansOrd = b15_dateWords(d, m, y, true);
            return {
                id: qNum, exercise_type: exType, exp_reward: 15,
                question: `Câu ${qNum}: Viết phần sau \`am\`: „Ich bin am **${d}.${m}.${y}** geboren.“`,
                options: null, correct_answer: ans,
                explanation: `\`am\` + số thứ tự \`-en\` → **${ans}**.`,
                extra_data: { day: d, month: m, year: y, case: "dat", accepted_answers: [ans, ansOrd], translation: `Tôi sinh ngày ${d} tháng ${m} năm ${y}.`, audio_text: `Ich bin am ${ans} geboren.` }
            };
        }

        if (exType === "toa_nha_vi_tri") {
            const idx = Math.floor(rng() * V5_ALL_ROOMS.length);
            const item = V5_ALL_ROOMS[idx];
            const otherSide = item.side === "links" ? "rechts" : "links";
            let ans = "";
            let opts = [];
            let prompt = "";
            if (item.floor === 0) {
                ans = `Im Erdgeschoss ${item.side}.`;
                opts = [ans, `Im Erdgeschoss ${otherSide}.`, `In der ersten Etage ${item.side}.`, `In der zweiten Etage ${item.side}.`];
                prompt = `Câu ${qNum}: Theo sơ đồ: \`${item.room}\` ở **tầng trệt (Erdgeschoss), ${item.side === 'links' ? 'bên trái' : 'bên phải'}**. Wo ist ${item.room}?`;
            } else {
                const altFloor = item.floor < 4 ? item.floor + 1 : item.floor - 1;
                ans = `In der ${b15_ordinal(item.floor, "en")} Etage ${item.side}.`;
                opts = [ans, `In der ${b15_ordinal(item.floor, "en")} Etage ${otherSide}.`, `In der ${b15_ordinal(altFloor, "en")} Etage ${item.side}.`, `In dem ${b15_ordinal(item.floor, "e")} Etage ${item.side}.`];
                prompt = `Câu ${qNum}: Theo sơ đồ: \`${item.room}\` ở **tầng ${item.floor} (${b15_ordinal(item.floor, "e")} Etage), ${item.side === 'links' ? 'bên trái' : 'bên phải'}**. Wo liegt ${item.room}?`;
            }
            return {
                id: qNum, exercise_type: exType, exp_reward: 15,
                question: prompt, options: shuffleWith(rng, opts), correct_answer: ans,
                explanation: `Theo sơ đồ tòa nhà → **${ans}**`,
                extra_data: { room: item.room, floor: item.floor, side: item.side, translation: `${item.vi} ở ${item.floor === 0 ? 'tầng trệt' : 'tầng ' + item.floor} ${item.side === 'links' ? 'bên trái' : 'bên phải'}.`, audio_text: ans }
            };
        }

        if (exType === "trac_nghiem") {
            const vName = pick(rng, ["haben", "brauchen", "kaufen", "suchen"]);
            const vMeta = VERB_CONJ[vName];
            const nKey = pick(rng, vMeta.nouns);
            const nMeta = NOUNS[nKey];
            const ans = b15_possessive(subj.key, nMeta.g, "akk");
            const stem = subj.key === "ihr" ? "eur" : POSS_STEM[subj.key];
            const poolDistr = Array.from(new Set([b15_possessive(subj.key, "m", "akk"), b15_possessive(subj.key, "f", "akk"), b15_possessive(subj.key, "n", "akk"), `${stem}em`]));
            const opts = [ans];
            poolDistr.forEach(d => { if (!opts.includes(d) && opts.length < 4) opts.push(d); });
            while (opts.length < 4) opts.push(opts.length === 1 ? `${stem}es` : (opts.length === 2 ? `${stem}er` : "einem"));
            const subjWord = b15_capFirst(subj.raw.split(" ")[0]);
            const vForm = vMeta.forms[subj.idx];
            return {
                id: qNum, exercise_type: exType, exp_reward: 15,
                question: `Câu ${qNum}: Chọn mạo từ sở hữu đúng (${POSS_STEM[subj.key]}): „${subjWord} ${vForm} ___ ${nKey}.“`,
                options: shuffleWith(rng, opts), correct_answer: ans,
                explanation: `\`${nMeta.art} ${nKey}\` (${nMeta.g}) ở Akkusativ → **${ans}** ${nKey}.`,
                extra_data: { translation: `${subj.vi} ${vMeta.vi} ${nMeta.vi} ${POSS_VI[subj.key]}.`, audio_text: `${subjWord} ${vForm} ${ans} ${nKey}.` }
            };
        }

        if (exType === "dien_khuyet") {
            const mv = pick(rng, ["können", "müssen"]);
            const ans = MODAL[mv][subj.idx];
            const subjWord = b15_capFirst(subj.raw.split(" ")[0]);
            const inf = mv === "können" ? "drei Sprachen sprechen" : "am Wochenende arbeiten";
            const viInf = mv === "können" ? "nói ba ngôn ngữ" : "làm việc vào cuối tuần";
            const mvVi = mv === "können" ? "có thể" : "phải";
            return {
                id: qNum, exercise_type: exType, exp_reward: 15,
                question: `Câu ${qNum}: Điền dạng chia của \`${mv}\`: „${subjWord} ___ ${inf}.“`,
                options: null, correct_answer: ans,
                explanation: `Ngôi \`${subj.raw}\` của \`${mv}\` là **${ans}**.`,
                extra_data: { translation: `${subj.vi} ${mvVi} ${viInf}.`, audio_text: `${subjWord} ${ans} ${inf}.`, accepted_answers: [ans] }
            };
        }

        // Fallback: use seeded clone from existingQuestions or clean variations
        return null;
    }

    function b15_generateRandomSet(existingQuestions, seed) {
        const usedSeed = seed || (100000 + Math.floor(Math.random() * 89999999));
        const rng = makeRng(usedSeed);
        const byType = {};
        (existingQuestions || []).forEach(ex => {
            if (!byType[ex.exercise_type]) byType[ex.exercise_type] = [];
            byType[ex.exercise_type].push(ex);
        });
        const baseDialogs = byType.hoi_thoai_sap_xep || [];
        const baseReadings = byType.dung_sai || [];
        const seen = new Set();
        const questions = [];
        let qNum = 1;

        B15_COUNTS.forEach(([exType, cnt]) => {
            const pool = byType[exType] || [];
            for (let slot = 0; slot < cnt; slot++) {
                let q = null;
                for (let att = 0; att < 25; att++) {
                    const cand = buildSingleB15Question(rng, exType, qNum, slot + att * 3, baseDialogs, baseReadings);
                    if (cand) {
                        const k = `${exType}::${normQKey(cand.question)}::${normQKey(cand.correct_answer)}`;
                        if (!seen.has(k)) {
                            seen.add(k);
                            q = cand;
                            break;
                        }
                    }
                }
                if (!q) {
                    const src = pool[slot % Math.max(1, pool.length)] || {};
                    const cloned = JSON.parse(JSON.stringify(src));
                    cloned.id = qNum;
                    cloned.question = String(cloned.question || "").replace(/^Câu\s+\d+\s*:\s*/i, `Câu ${qNum}: `);
                    if (Array.isArray(cloned.options) && cloned.options.length > 1 && cloned.exercise_type !== "dung_sai") {
                        cloned.options = shuffleWith(rng, cloned.options);
                    }
                    if (cloned.exercise_type === "hoi_thoai_sap_xep" && cloned.extra_data && Array.isArray(cloned.extra_data.lines)) {
                        cloned.extra_data.lines = shuffleWith(rng, cloned.extra_data.lines);
                    }
                    q = cloned;
                }
                questions.push(q);
                qNum++;
            }
        });
        return { seed: usedSeed, questions: questions };
    }

    function b15_generateSingleQuestion(exType, index, existingQuestions) {
        const res = b15_generateRandomSet(existingQuestions || [], Date.now() + index * 31);
        const match = (res.questions || []).find(q => q.exercise_type === exType);
        if (match) {
            match.id = index + 1;
            match.question = String(match.question || "").replace(/^Câu\s+\d+\s*:\s*/i, `Câu ${index + 1}: `);
            return match;
        }
        return null;
    }

    // Export globals
    global.b15_cardinal = b15_cardinal;
    global.b15_priceWords = b15_priceWords;
    global.b15_ordinal = b15_ordinal;
    global.b15_yearWords = b15_yearWords;
    global.b15_dateWords = b15_dateWords;
    global.b15_dateNomWords = b15_dateNomWords;
    global.b15_v1Set = b15_v1Set;
    global.b15_v1ToggleRepeat = b15_v1ToggleRepeat;
    global.b15_v1Step = b15_v1Step;
    global.b15_v2Set = b15_v2Set;
    global.b15_v2Step = b15_v2Step;
    global.b15_v3SetNum = b15_v3SetNum;
    global.b15_v3ToggleEuro = b15_v3ToggleEuro;
    global.b15_v3SelectPreset = b15_v3SelectPreset;
    global.b15_v3Step = b15_v3Step;
    global.b15_v4Set = b15_v4Set;
    global.b15_v4SelectPreset = b15_v4SelectPreset;
    global.b15_v4Step = b15_v4Step;
    global.b15_v5SelectRoom = b15_v5SelectRoom;
    global.b15_v5Step = b15_v5Step;
    global.b15_v5RandomQuiz = b15_v5RandomQuiz;
    global.b15_v6Select = b15_v6Select;
    global.b15_v6Step = b15_v6Step;
    global.b15_toggleTheme = b15_toggleTheme;
    global.b15_speakGerman = b15_speakGerman;
    global.b15_initReviewSvgDiagrams = b15_initReviewSvgDiagrams;
    global.renderB15BuildingCardSvg = renderB15BuildingCardSvg;
    global.evaluateLesson15NumberOrDateAnswer = evaluateLesson15NumberOrDateAnswer;
    global.b15_generateRandomSet = b15_generateRandomSet;
    global.b15_generateSingleQuestion = b15_generateSingleQuestion;
})(typeof window !== "undefined" ? window : globalThis);
