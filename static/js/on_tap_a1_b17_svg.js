/**
 * Interactive SVG Diagrams (V1-V6), Visual Akkusativ/Comparison Cards & Random Generator
 * Bài 17: Ôn tập A1 (§10 + §11) — Komparativ & Superlativ, dies-/welch- & Adjektive im Akkusativ
 */
(function (global) {
    "use strict";

    // =========================================================================
    // 1. SINGLE SOURCE OF TRUTH (MIRROR PYTHON 4.2 CHO BROWSER & V1-V6)
    // =========================================================================
    const KOMP_TABLE = {
        viel: ["mehr", "am meisten"],
        gut: ["besser", "am besten"],
        gern: ["lieber", "am liebsten"],
        hoch: ["höher", "am höchsten"],
        nah: ["näher", "am nächsten"],
        "groß": ["größer", "am größten"],
        alt: ["älter", "am ältesten"],
        kalt: ["kälter", "am kältesten"],
        kurz: ["kürzer", "am kürzesten"],
        warm: ["wärmer", "am wärmsten"],
        jung: ["jünger", "am jüngsten"],
        lang: ["länger", "am längsten"],
        stark: ["stärker", "am stärksten"],
        teuer: ["teurer", "am teuersten"],
        dunkel: ["dunkler", "am dunkelsten"],
        schnell: ["schneller", "am schnellsten"],
        klein: ["kleiner", "am kleinsten"],
        billig: ["billiger", "am billigsten"],
        "günstig": ["günstiger", "am günstigsten"],
        "schön": ["schöner", "am schönsten"],
        modern: ["moderner", "am modernsten"],
        interessant: ["interessanter", "am interessantesten"]
    };

    function b17_detForm(stem, gender, c) {
        if (gender === "m") return stem + (c === "Akk" ? "en" : "er");
        if (gender === "n") return stem + "es";
        return stem + "e";
    }

    function b17_adjAkk(adj, gender, artType) {
        const stemMap = { teuer: "teur", dunkel: "dunkl", hoch: "hoh" };
        const stem = stemMap[adj] || adj;
        if (gender === "m") return stem + "en";
        if (gender === "f") return stem + "e";
        if (gender === "n") return stem + (artType === "indef" ? "es" : "e");
        return stem + (artType === "def" ? "en" : "e");
    }

    function b17_speakGerman(text) {
        const clean = String(text || "")
            .replace(/[„“"*`[\]→↔⚠️✅❌]/g, " ")
            .replace(/\s+/g, " ")
            .trim();
        if (!clean) return;
        if (typeof global.speakGerman === "function") {
            global.speakGerman(clean, 0.95);
        } else if (typeof speechSynthesis !== "undefined") {
            try {
                speechSynthesis.cancel();
                const u = new SpeechSynthesisUtterance(clean);
                u.lang = "de-DE";
                u.rate = 0.92;
                speechSynthesis.speak(u);
            } catch (e) {}
        }
    }

    function escAttr(s) {
        return String(s || "").replace(/\\/g, "\\\\").replace(/'/g, "\\'");
    }

    // =========================================================================
    // 2. V1: THANG ĐO KOMPARATIV (12 TÍNH TỪ)
    // =========================================================================
    const V1_ITEMS = [
        { pos: "viel", vi: "nhiều", rule: "Bất quy tắc: viel → mehr", a: "Bruder (2)", b: "Lukas (6)", ex: "Lukas liest mehr Bücher als sein Bruder.", exVi: "Lukas đọc nhiều sách hơn anh trai." },
        { pos: "gut", vi: "tốt, giỏi", rule: "Bất quy tắc: gut → besser", a: "Manh", b: "Quynh", ex: "Quynh lernt besser Deutsch als Manh.", exVi: "Quỳnh học tiếng Đức giỏi hơn Mạnh." },
        { pos: "gern", vi: "thích", rule: "Bất quy tắc: gern → lieber (với als!)", a: "Comics", b: "Bücher", ex: "Ich lese lieber Bücher als Comics.", exVi: "Tôi thích đọc sách hơn truyện tranh." },
        { pos: "groß", vi: "to, lớn", rule: "1 âm tiết thêm Umlaut o → ö", a: "Köln", b: "Berlin", ex: "Berlin ist größer als Köln.", exVi: "Berlin lớn hơn Köln." },
        { pos: "alt", vi: "cũ, lớn tuổi", rule: "1 âm tiết thêm Umlaut a → ä", a: "Mutter", b: "Vater", ex: "Mein Vater ist älter als meine Mutter.", exVi: "Bố tôi lớn tuổi hơn mẹ tôi." },
        { pos: "teuer", vi: "đắt", rule: "Rơi chữ e trước r: teuer → teurer", a: "Jacke", b: "Mantel", ex: "Dieser Mantel ist teurer als die Jacke.", exVi: "Chiếc áo khoác dài này đắt hơn chiếc áo khoác ngắn." },
        { pos: "dunkel", vi: "tối", rule: "Rơi chữ e trước l: dunkel → dunkler", a: "Küche", b: "Keller", ex: "Der Keller ist dunkler als die Küche.", exVi: "Tầng hầm tối hơn nhà bếp." },
        { pos: "schnell", vi: "nhanh", rule: "Quy tắc: gốc + -er", a: "Bus", b: "Zug", ex: "Der Zug ist schneller als der Bus.", exVi: "Tàu hỏa nhanh hơn xe buýt." },
        { pos: "warm", vi: "ấm", rule: "1 âm tiết thêm Umlaut a → ä", a: "Bluse", b: "Pullover", ex: "Der Pullover ist wärmer als die Bluse.", exVi: "Chiếc áo len ấm hơn áo sơ mi nữ." },
        { pos: "hoch", vi: "cao", rule: "Bất quy tắc bỏ c: hoch → höher", a: "Haus", b: "Turm", ex: "Der Turm ist höher als das Haus.", exVi: "Ngọn tháp cao hơn ngôi nhà." },
        { pos: "klein", vi: "nhỏ", rule: "Quy tắc: gốc + -er", a: "Rucksack", b: "Tasche", ex: "Diese Tasche ist kleiner als der Rucksack.", exVi: "Chiếc túi này nhỏ hơn ba lô." },
        { pos: "modern", vi: "hiện đại", rule: "Quy tắc: gốc + -er", a: "Altbau", b: "Neubau", ex: "Dieses Haus ist moderner als das alte Haus.", exVi: "Ngôi nhà này hiện đại hơn ngôi nhà cũ." }
    ];
    let v1Idx = 2;

    function renderV1() {
        const host = document.getElementById("on-tap-a1-b17-v1");
        if (!host) return;
        const it = V1_ITEMS[v1Idx];
        const komp = KOMP_TABLE[it.pos][0];
        host.innerHTML = `
            <div class="space-y-3">
                <div class="flex flex-wrap items-center justify-between gap-2">
                    <div>
                        <div class="text-xs font-black uppercase tracking-wider text-indigo-300">Sơ đồ V1: Thang đo Komparativ (Positiv → Komparativ + als)</div>
                        <div class="text-xs text-slate-300">${it.rule}</div>
                    </div>
                    <div class="flex items-center gap-1.5">
                        <button type="button" onclick="b17_v1Step(-1)" class="px-2.5 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs font-bold cursor-pointer">◀</button>
                        <span class="text-xs font-bold text-slate-300">${v1Idx + 1} / ${V1_ITEMS.length}</span>
                        <button type="button" onclick="b17_v1Step(1)" class="px-2.5 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs font-bold cursor-pointer">▶</button>
                        <button type="button" onclick="b17_speakGerman('${escAttr(it.ex)}')" class="px-3 py-1 rounded-lg bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-bold cursor-pointer">🔊 Nghe</button>
                    </div>
                </div>
                <div class="flex flex-wrap gap-1.5">
                    ${V1_ITEMS.map((x, idx) => `<button type="button" onclick="b17_v1Select(${idx})" class="px-2.5 py-1 rounded-lg text-xs font-bold cursor-pointer ${v1Idx === idx ? "bg-amber-400 text-slate-950" : "bg-slate-800 text-slate-300"}">${x.pos}</button>`).join("")}
                </div>
                <svg viewBox="0 0 380 120" class="w-full max-w-lg mx-auto h-auto rounded-xl bg-slate-900 border border-slate-700">
                    <rect x="50" y="55" width="90" height="45" rx="8" fill="#334155" />
                    <text x="95" y="47" text-anchor="middle" fill="#cbd5e1" font-size="11" font-weight="bold">${it.a}: ${it.pos}</text>
                    <text x="190" y="68" text-anchor="middle" fill="#facc15" font-size="16" font-weight="bold">→ + als →</text>
                    <rect x="240" y="22" width="100" height="78" rx="8" fill="#4f46e5" stroke="#818cf8" stroke-width="2" />
                    <text x="290" y="55" text-anchor="middle" fill="#fff" font-size="14" font-weight="bold">${komp}</text>
                    <text x="290" y="76" text-anchor="middle" fill="#c7d2fe" font-size="10">${it.b}</text>
                </svg>
                <div class="p-3 rounded-xl bg-slate-900 border border-slate-700 text-xs space-y-0.5">
                    <div class="font-bold text-amber-300">🇩🇪 „${it.ex}“</div>
                    <div class="text-slate-300 italic">🇻🇳 ${it.exVi}</div>
                </div>
            </div>
        `;
    }
    function b17_v1Select(i) { v1Idx = i; renderV1(); }
    function b17_v1Step(d) { v1Idx = (v1Idx + d + V1_ITEMS.length) % V1_ITEMS.length; renderV1(); }

    // =========================================================================
    // 3. V2: BỤC HUY CHƯƠNG SUPERLATIV
    // =========================================================================
    const V2_ITEMS = [
        { pos: "viel", grp: "Nhóm bất quy tắc", warn: "viel → mehr → am meisten (KHÔNG có am mehrsten!)", ex: "Ich esse viel Gemüse, am meisten Weißkohl.", exVi: "Tôi ăn nhiều rau củ, nhiều nhất là bắp cải trắng." },
        { pos: "gut", grp: "Nhóm bất quy tắc", warn: "gut → besser → am besten (KHÔNG có am gutsten!)", ex: "In meiner Klasse lernt Tam am besten.", exVi: "Trong lớp tôi thì Tâm học giỏi nhất." },
        { pos: "gern", grp: "Nhóm bất quy tắc", warn: "gern → lieber → am liebsten (KHÔNG có am gernsten!)", ex: "Er trinkt am liebsten Kamillentee.", exVi: "Anh ấy thích uống trà hoa cúc nhất." },
        { pos: "groß", grp: "Nhóm Umlaut & ngoại lệ", warn: "⚠️ NGOẠI LỆ VÀNG: groß → am größten (KHÔNG thêm e!)", ex: "Dieses Haus ist am größten.", exVi: "Ngôi nhà này là lớn nhất." },
        { pos: "alt", grp: "Nhóm Umlaut & -esten", warn: "Tận cùng -t thêm -esten: alt → älter → am ältesten", ex: "Opa Karl ist am ältesten.", exVi: "Ông Karl là người lớn tuổi nhất." },
        { pos: "kalt", grp: "Nhóm Umlaut & -esten", warn: "Tận cùng -t thêm -esten: kalt → kälter → am kältesten", ex: "Im Januar ist es am kältesten.", exVi: "Vào tháng Một trời lạnh nhất." },
        { pos: "schnell", grp: "Nhóm quy tắc", warn: "schnell → schneller → am schnellsten", ex: "Das Flugzeug ist am schnellsten.", exVi: "Máy bay là nhanh nhất." },
        { pos: "schön", grp: "Nhóm quy tắc", warn: "schön → schöner → am schönsten", ex: "Dieses Kleid ist am schönsten.", exVi: "Chiếc đầm này là đẹp nhất." },
        { pos: "teuer", grp: "Nhóm rơi e ở Komparativ", warn: "Komparativ rơi e (teurer), nhưng Superlativ giữ e: am teuersten!", ex: "Tasche C ist am teuersten.", exVi: "Chiếc túi C là đắt nhất." }
    ];
    let v2Idx = 3;

    function renderV2() {
        const host = document.getElementById("on-tap-a1-b17-v2");
        if (!host) return;
        const it = V2_ITEMS[v2Idx];
        const [komp, sup] = KOMP_TABLE[it.pos];
        host.innerHTML = `
            <div class="space-y-3">
                <div class="flex flex-wrap items-center justify-between gap-2">
                    <div>
                        <div class="text-xs font-black uppercase tracking-wider text-amber-300">Sơ đồ V2: Bục huy chương Superlativ (Positiv → Komparativ → am …sten)</div>
                        <div class="text-xs text-slate-300">${it.grp}</div>
                    </div>
                    <div class="flex items-center gap-1.5">
                        <button type="button" onclick="b17_v2Step(-1)" class="px-2.5 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs font-bold cursor-pointer">◀</button>
                        <span class="text-xs font-bold text-slate-300">${v2Idx + 1} / ${V2_ITEMS.length}</span>
                        <button type="button" onclick="b17_v2Step(1)" class="px-2.5 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs font-bold cursor-pointer">▶</button>
                        <button type="button" onclick="b17_speakGerman('${escAttr(it.ex)}')" class="px-3 py-1 rounded-lg bg-amber-500 text-slate-950 text-xs font-bold cursor-pointer">🔊 Nghe</button>
                    </div>
                </div>
                <div class="flex flex-wrap gap-1.5">
                    ${V2_ITEMS.map((x, idx) => `<button type="button" onclick="b17_v2Select(${idx})" class="px-2.5 py-1 rounded-lg text-xs font-bold cursor-pointer ${v2Idx === idx ? "bg-amber-400 text-slate-950" : "bg-slate-800 text-slate-300"}">${x.pos}</button>`).join("")}
                </div>
                <svg viewBox="0 0 400 135" class="w-full max-w-lg mx-auto h-auto rounded-xl bg-slate-900 border border-slate-700">
                    <!-- Đồng -->
                    <rect x="28" y="82" width="105" height="40" rx="6" fill="#78350f" stroke="#d97706" />
                    <text x="80" y="74" text-anchor="middle" fill="#fcd34d" font-size="10" font-weight="bold">🥉 Positiv</text>
                    <text x="80" y="107" text-anchor="middle" fill="#fff" font-size="13" font-weight="bold">${it.pos}</text>
                    <!-- Bạc -->
                    <rect x="148" y="56" width="105" height="66" rx="6" fill="#334155" stroke="#94a3b8" />
                    <text x="200" y="48" text-anchor="middle" fill="#e2e8f0" font-size="10" font-weight="bold">🥈 Komparativ</text>
                    <text x="200" y="94" text-anchor="middle" fill="#fff" font-size="13" font-weight="bold">${komp}</text>
                    <!-- Vàng -->
                    <rect x="268" y="28" width="110" height="94" rx="6" fill="#854d0e" stroke="#facc15" stroke-width="2" />
                    <text x="323" y="20" text-anchor="middle" fill="#fde047" font-size="10" font-weight="bold">🥇 Superlativ</text>
                    <text x="323" y="80" text-anchor="middle" fill="#fef08a" font-size="13" font-weight="bold">${sup}</text>
                </svg>
                <div class="p-3 rounded-xl bg-slate-900 border border-slate-700 text-xs space-y-1">
                    <div class="font-bold text-rose-300">${it.warn}</div>
                    <div class="font-bold text-amber-300">🇩🇪 „${it.ex}“</div>
                    <div class="text-slate-300 italic">🇻🇳 ${it.exVi}</div>
                </div>
            </div>
        `;
    }
    function b17_v2Select(i) { v2Idx = i; renderV2(); }
    function b17_v2Step(d) { v2Idx = (v2Idx + d + V2_ITEMS.length) % V2_ITEMS.length; renderV2(); }

    // =========================================================================
    // 4. V3: BẢNG CHUYỂN ĐỔI WELCH- / DIES- (NOM ↔ AKK)
    // =========================================================================
    const V3_GENDERS = [
        { g: "m", lbl: "der (Đực)", noun: "Käse", nomEx: "Welcher Käse ist gut? Dieser ist frisch.", nomVi: "Loại phô mai nào ngon? Loại này tươi.", akkEx: "Welchen Käse möchten Sie? Ich nehme diesen.", akkVi: "Ngài muốn loại phô mai nào? Tôi lấy loại này." },
        { g: "f", lbl: "die (Cái)", noun: "Tasche", nomEx: "Welche Tasche ist besser? Diese ist billig.", nomVi: "Chiếc túi nào tốt hơn? Chiếc này rẻ.", akkEx: "Welche Tasche kaufst du? Ich kaufe diese.", akkVi: "Bạn mua chiếc túi nào? Tôi mua chiếc này." },
        { g: "n", lbl: "das (Trung)", noun: "Kleid", nomEx: "Welches Kleid ist am schönsten? Dieses!", nomVi: "Chiếc đầm nào đẹp nhất? Chiếc này!", akkEx: "Welches Kleid nimmst du? Ich nehme dieses.", akkVi: "Bạn lấy chiếc đầm nào? Tôi lấy chiếc này." },
        { g: "pl", lbl: "die (Số nhiều)", noun: "Schuhe", nomEx: "Welche Schuhe sind warm? Diese sind warm.", nomVi: "Đôi giày nào ấm? Những đôi này ấm.", akkEx: "Welche Schuhe möchtest du? Ich nehme diese.", akkVi: "Bạn muốn đôi giày nào? Tôi lấy những đôi này." }
    ];
    let v3State = { c: "Akk", gIdx: 0 };

    function renderV3() {
        const host = document.getElementById("on-tap-a1-b17-v3");
        if (!host) return;
        const cur = V3_GENDERS[v3State.gIdx];
        const wForm = b17_detForm("welch", cur.g, v3State.c);
        const dForm = b17_detForm("dies", cur.g, v3State.c);
        const exDe = v3State.c === "Akk" ? cur.akkEx : cur.nomEx;
        const exVi = v3State.c === "Akk" ? cur.akkVi : cur.nomVi;

        host.innerHTML = `
            <div class="space-y-3">
                <div class="flex flex-wrap items-center justify-between gap-2">
                    <div>
                        <div class="text-xs font-black uppercase tracking-wider text-purple-300">Sơ đồ V3: Bảng chuyển đổi welch- / dies- (Nom ↔ Akk)</div>
                        <div class="text-xs text-slate-300">Chỉ giống đực (der) đổi -er → -en ở Akkusativ!</div>
                    </div>
                    <div class="flex items-center gap-1.5">
                        <button type="button" onclick="b17_v3Step(-1)" class="px-2.5 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs font-bold cursor-pointer">◀</button>
                        <span class="text-xs font-bold text-slate-300">${v3State.gIdx + 1} / ${V3_GENDERS.length}</span>
                        <button type="button" onclick="b17_v3Step(1)" class="px-2.5 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs font-bold cursor-pointer">▶</button>
                        <button type="button" onclick="b17_speakGerman('${escAttr(exDe)}')" class="px-3 py-1 rounded-lg bg-purple-600 text-white text-xs font-bold cursor-pointer">🔊 Nghe</button>
                    </div>
                </div>
                <div class="flex flex-wrap gap-2">
                    <button type="button" onclick="b17_v3Case('Nom')" class="px-3 py-1 rounded-xl text-xs font-black cursor-pointer ${v3State.c === "Nom" ? "bg-teal-400 text-slate-950" : "bg-slate-800 text-slate-300"}">Nominativ (Chủ ngữ)</button>
                    <button type="button" onclick="b17_v3Case('Akk')" class="px-3 py-1 rounded-xl text-xs font-black cursor-pointer ${v3State.c === "Akk" ? "bg-rose-500 text-white" : "bg-slate-800 text-slate-300"}">Akkusativ (Tân ngữ)</button>
                    ${V3_GENDERS.map((x, idx) => `<button type="button" onclick="b17_v3Gender(${idx})" class="px-2.5 py-1 rounded-lg text-xs font-bold cursor-pointer ${v3State.gIdx === idx ? "bg-amber-400 text-slate-950" : "bg-slate-800 text-slate-300"}">${x.lbl}</button>`).join("")}
                </div>
                <div class="grid grid-cols-1 sm:grid-cols-2 gap-2.5 p-3 rounded-2xl bg-slate-900 border ${cur.g === "m" && v3State.c === "Akk" ? "border-rose-400" : "border-slate-700"} text-center">
                    <div class="p-2.5 rounded-xl bg-slate-800">
                        <div class="text-[11px] text-slate-400">1. Đi trước danh từ (Artikelwort)</div>
                        <div class="text-base font-black text-amber-300">${wForm.charAt(0).toUpperCase() + wForm.slice(1)} ${cur.noun}? / ${dForm} ${cur.noun}</div>
                    </div>
                    <div class="p-2.5 rounded-xl bg-slate-800">
                        <div class="text-[11px] text-slate-400">2. Đứng độc lập (Pronomen)</div>
                        <div class="text-base font-black text-emerald-300">${dForm.charAt(0).toUpperCase() + dForm.slice(1)}!</div>
                    </div>
                </div>
                <div class="p-3 rounded-xl bg-slate-900 border border-slate-700 text-xs space-y-0.5">
                    <div class="font-bold text-amber-300">🇩🇪 „${exDe}“</div>
                    <div class="text-slate-300 italic">🇻🇳 ${exVi}</div>
                </div>
            </div>
        `;
    }
    function b17_v3Case(c) { v3State.c = c; renderV3(); }
    function b17_v3Gender(i) { v3State.gIdx = i; renderV3(); }
    function b17_v3Step(d) { v3State.gIdx = (v3State.gIdx + d + V3_GENDERS.length) % V3_GENDERS.length; renderV3(); }

    // =========================================================================
    // 5. V4: MÁY LẮP ĐUÔI TÍNH TỪ AKKUSATIV
    // =========================================================================
    const V4_NOUNS = [
        { w: "Rock", g: "m", vi: "chân váy", indef: "einen", def: "diesen" },
        { w: "Bluse", g: "f", vi: "áo sơ mi nữ", indef: "eine", def: "diese" },
        { w: "Kleid", g: "n", vi: "chiếc đầm", indef: "ein", def: "dieses" },
        { w: "Schuhe", g: "pl", vi: "những đôi giày", indef: "", def: "keine" },
        { w: "Hund", g: "m", vi: "con chó", indef: "einen", def: "den" },
        { w: "Haus", g: "n", vi: "ngôi nhà", indef: "ein", def: "das" },
        { w: "Museum", g: "n", vi: "bảo tàng", indef: "ein", def: "dieses" },
        { w: "Mantel", g: "m", vi: "áo khoác dài", indef: "einen", def: "diesen" }
    ];
    const V4_ADJS = ["rot", "blau", "grün", "braun", "klein", "modern", "alt", "teuer", "warm"];
    let v4State = { artMode: "indef", adjIdx: 0, nounIdx: 2 };

    function renderV4() {
        const host = document.getElementById("on-tap-a1-b17-v4");
        if (!host) return;
        const nObj = V4_NOUNS[v4State.nounIdx];
        const adj = V4_ADJS[v4State.adjIdx];
        const effMode = (nObj.g === "pl" && v4State.artMode === "indef") ? "zero" : v4State.artMode;
        const artWord = effMode === "zero" ? "" : (effMode === "indef" ? nObj.indef : nObj.def);
        const adjFull = b17_adjAkk(adj, nObj.g, effMode);
        const ending = adjFull.endsWith("es") ? "-es" : (adjFull.endsWith("en") ? "-en" : "-e");
        const phrase = (artWord ? artWord + " " : "") + adjFull + " " + nObj.w;
        const sent = `Ich sehe ${phrase}.`;

        host.innerHTML = `
            <div class="space-y-3">
                <div class="flex flex-wrap items-center justify-between gap-2">
                    <div>
                        <div class="text-xs font-black uppercase tracking-wider text-emerald-300">Sơ đồ V4: Máy lắp đuôi tính từ Akkusativ</div>
                        <div class="text-xs text-slate-300">Chọn nhóm mạo từ × tính từ × danh từ để xem đuôi ${ending}</div>
                    </div>
                    <div class="flex items-center gap-1.5">
                        <button type="button" onclick="b17_v4Step(-1)" class="px-2.5 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs font-bold cursor-pointer">◀</button>
                        <span class="text-xs font-bold text-slate-300">${v4State.nounIdx + 1} / ${V4_NOUNS.length}</span>
                        <button type="button" onclick="b17_v4Step(1)" class="px-2.5 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs font-bold cursor-pointer">▶</button>
                        <button type="button" onclick="b17_speakGerman('${escAttr(sent)}')" class="px-3 py-1 rounded-lg bg-emerald-600 text-white text-xs font-bold cursor-pointer">🔊 Nghe</button>
                    </div>
                </div>
                <div class="flex flex-wrap gap-1.5">
                    <button type="button" onclick="b17_v4Set('artMode', 'indef')" class="px-2.5 py-1 rounded-lg text-xs font-bold cursor-pointer ${v4State.artMode === "indef" ? "bg-emerald-400 text-slate-950" : "bg-slate-800 text-slate-300"}">ein / eine / ∅ PL</button>
                    <button type="button" onclick="b17_v4Set('artMode', 'def')" class="px-2.5 py-1 rounded-lg text-xs font-bold cursor-pointer ${v4State.artMode === "def" ? "bg-indigo-400 text-slate-950" : "bg-slate-800 text-slate-300"}">den/die/das / dies- / keine PL</button>
                </div>
                <div class="flex flex-wrap gap-1.5">
                    ${V4_ADJS.map((a, idx) => `<button type="button" onclick="b17_v4Set('adjIdx', ${idx})" class="px-2 py-1 rounded-lg text-xs font-bold cursor-pointer ${v4State.adjIdx === idx ? "bg-amber-400 text-slate-950" : "bg-slate-800 text-slate-300"}">${a}</button>`).join("")}
                </div>
                <div class="flex flex-wrap gap-1.5">
                    ${V4_NOUNS.map((n, idx) => `<button type="button" onclick="b17_v4Set('nounIdx', ${idx})" class="px-2 py-1 rounded-lg text-xs font-bold cursor-pointer ${v4State.nounIdx === idx ? "bg-purple-400 text-slate-950" : "bg-slate-800 text-slate-300"}">${n.w} (${n.g})</button>`).join("")}
                </div>
                <div class="p-3.5 rounded-2xl bg-slate-900 border border-slate-700 text-center space-y-1">
                    <div class="text-lg font-black text-white">${artWord || "∅"} <span class="text-amber-300 underline">${adjFull}</span> ${nObj.w}</div>
                    <div class="text-xs text-emerald-300 font-bold">Đuôi tính từ: ${ending} • Câu mẫu: „${sent}“</div>
                </div>
            </div>
        `;
    }
    function b17_v4Set(k, v) { v4State[k] = v; renderV4(); }
    function b17_v4Step(d) { v4State.nounIdx = (v4State.nounIdx + d + V4_NOUNS.length) % V4_NOUNS.length; renderV4(); }

    // =========================================================================
    // 6. V5: ĐỐI CHIẾU 2 CỘT (ein rotes Kleid ↔ das rote Kleid)
    // =========================================================================
    const V5_PAIRS = [
        { title: "Giống trung (das Kleid)", left: "ein rotes Kleid", leftNote: "ein chưa lộ giống trung (-s) → tính từ gánh -es", right: "das rote Kleid", rightNote: "das đã lộ -s → tính từ chỉ thêm -e", vi: "một chiếc đầm đỏ ↔ chiếc đầm đỏ đó" },
        { title: "Số nhiều (die Schuhe)", left: "rote Schuhe", leftNote: "Không mạo từ (∅) → tính từ thêm -e", right: "die roten Schuhe", rightNote: "Có die / keine / meine → tính từ thêm -en", vi: "những đôi giày đỏ ↔ những đôi giày đỏ đó" },
        { title: "Giống trung + rơi e (das Handy)", left: "ein teures Handy", leftNote: "ein + rơi e trước r + -es", right: "dieses teure Handy", rightNote: "dieses + rơi e + -e", vi: "một điện thoại đắt ↔ chiếc điện thoại đắt này" },
        { title: "Số nhiều phủ định (die Stiefel)", left: "warme Stiefel", leftNote: "Không mạo từ → warme (-e)", right: "keine warmen Stiefel", rightNote: "Sau keine → warmen (-en)", vi: "những đôi bốt ấm ↔ không đôi bốt ấm nào" }
    ];
    let v5Idx = 0;

    function renderV5() {
        const host = document.getElementById("on-tap-a1-b17-v5");
        if (!host) return;
        const p = V5_PAIRS[v5Idx];
        host.innerHTML = `
            <div class="space-y-3">
                <div class="flex flex-wrap items-center justify-between gap-2">
                    <div>
                        <div class="text-xs font-black uppercase tracking-wider text-indigo-300">Sơ đồ V5: Đối chiếu 2 nhóm mạo từ ở Akkusativ</div>
                        <div class="text-xs text-slate-300">${p.title} — ${p.vi}</div>
                    </div>
                    <div class="flex items-center gap-1.5">
                        <button type="button" onclick="b17_v5Step(-1)" class="px-2.5 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs font-bold cursor-pointer">◀</button>
                        <span class="text-xs font-bold text-slate-300">${v5Idx + 1} / ${V5_PAIRS.length}</span>
                        <button type="button" onclick="b17_v5Step(1)" class="px-2.5 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs font-bold cursor-pointer">▶</button>
                    </div>
                </div>
                <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
                    <div class="p-3.5 rounded-2xl bg-emerald-950/60 border border-emerald-400/50 space-y-1.5">
                        <div class="flex items-center justify-between">
                            <span class="font-black text-emerald-300 text-base">${p.left}</span>
                            <button type="button" onclick="b17_speakGerman('${escAttr(p.left)}')" class="px-2 py-0.5 rounded bg-slate-800 text-xs cursor-pointer">🔊</button>
                        </div>
                        <div class="text-xs text-slate-300">${p.leftNote}</div>
                    </div>
                    <div class="p-3.5 rounded-2xl bg-indigo-950/60 border border-indigo-400/50 space-y-1.5">
                        <div class="flex items-center justify-between">
                            <span class="font-black text-amber-300 text-base">${p.right}</span>
                            <button type="button" onclick="b17_speakGerman('${escAttr(p.right)}')" class="px-2 py-0.5 rounded bg-slate-800 text-xs cursor-pointer">🔊</button>
                        </div>
                        <div class="text-xs text-slate-300">${p.rightNote}</div>
                    </div>
                </div>
            </div>
        `;
    }
    function b17_v5Step(d) { v5Idx = (v5Idx + d + V5_PAIRS.length) % V5_PAIRS.length; renderV5(); }

    // =========================================================================
    // 7. V6: BẢN ĐỒ 4 GIAN HÀNG MUA SẮM
    // =========================================================================
    const V6_SHOPS = [
        { name: "1. Kleidung", de: "Welches Kleid findest du schöner? Ich kaufe ein grünes Kleid. Es ist am schönsten!", vi: "Bạn thấy chiếc đầm nào đẹp hơn? Mình mua một chiếc đầm xanh lá. Nó đẹp nhất!" },
        { name: "2. Elektro", de: "Welchen Kühlschrank nehmen Sie? Dieser weiße Kühlschrank ist moderner und am günstigsten.", vi: "Ngài lấy chiếc tủ lạnh nào? Chiếc màu trắng này hiện đại hơn và rẻ nhất." },
        { name: "3. Obst & Tee", de: "Ich esse lieber Äpfel als Bananen, und ich trinke am liebsten Kamillentee.", vi: "Tôi thích ăn táo hơn chuối, và tôi thích uống trà hoa cúc nhất." },
        { name: "4. Bücher & Filme", de: "Welchen Film schaust du? Ich lese lieber ein spannendes Buch als Comics.", vi: "Bạn xem bộ phim nào? Mình thích đọc một quyển sách hấp dẫn hơn truyện tranh." }
    ];
    let v6Idx = 0;

    function renderV6() {
        const host = document.getElementById("on-tap-a1-b17-v6");
        if (!host) return;
        const sh = V6_SHOPS[v6Idx];
        host.innerHTML = `
            <div class="space-y-3">
                <div class="flex flex-wrap items-center justify-between gap-2">
                    <div>
                        <div class="text-xs font-black uppercase tracking-wider text-sky-300">Sơ đồ V6: Bản đồ 4 gian hàng mua sắm (Tổng hợp 4 chủ điểm)</div>
                        <div class="text-xs text-slate-300">Bấm từng gian hàng để nghe mẫu câu kết hợp đủ 4 chủ điểm</div>
                    </div>
                    <div class="flex items-center gap-1.5">
                        <button type="button" onclick="b17_v6Step(-1)" class="px-2.5 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs font-bold cursor-pointer">◀</button>
                        <span class="text-xs font-bold text-slate-300">${v6Idx + 1} / ${V6_SHOPS.length}</span>
                        <button type="button" onclick="b17_v6Step(1)" class="px-2.5 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs font-bold cursor-pointer">▶</button>
                        <button type="button" onclick="b17_speakGerman('${escAttr(sh.de)}')" class="px-3 py-1 rounded-lg bg-sky-600 text-white text-xs font-bold cursor-pointer">🔊 Nghe</button>
                    </div>
                </div>
                <div class="grid grid-cols-2 sm:grid-cols-4 gap-2">
                    ${V6_SHOPS.map((s, idx) => `<button type="button" onclick="b17_v6Select(${idx})" class="p-2.5 rounded-xl text-xs font-black cursor-pointer ${v6Idx === idx ? "bg-sky-400 text-slate-950" : "bg-slate-800 text-slate-200"}">${s.name}</button>`).join("")}
                </div>
                <div class="p-3.5 rounded-2xl bg-slate-900 border border-slate-700 text-xs space-y-1">
                    <div class="font-bold text-amber-300">🇩🇪 „${sh.de}“</div>
                    <div class="text-slate-300 italic">🇻🇳 ${sh.vi}</div>
                </div>
            </div>
        `;
    }
    function b17_v6Select(i) { v6Idx = i; renderV6(); }
    function b17_v6Step(d) { v6Idx = (v6Idx + d + V6_SHOPS.length) % V6_SHOPS.length; renderV6(); }

    function b17_initReviewSvgDiagrams() {
        renderV1();
        renderV2();
        renderV3();
        renderV4();
        renderV5();
        renderV6();
    }

    // =========================================================================
    // 8. VISUAL SVG CARDS CHO DẠNG 17 (nhin_hinh_chon_cum_akk)
    // =========================================================================
    function renderB17VisualCardSvg(ex, extra) {
        const spec = (extra && extra.svg_spec) || "svg_137_kleid";
        let innerSvg = "";
        if (spec === "svg_140_taschen") {
            innerSvg = `
                <rect x="20" y="30" width="75" height="65" rx="8" fill="#1e293b" stroke="#64748b" />
                <text x="57" y="58" text-anchor="middle" fill="#e2e8f0" font-size="11" font-weight="bold">Tasche A</text>
                <text x="57" y="80" text-anchor="middle" fill="#86efac" font-size="12" font-weight="bold">30 €</text>
                <rect x="112" y="25" width="75" height="70" rx="8" fill="#1e293b" stroke="#94a3b8" />
                <text x="150" y="55" text-anchor="middle" fill="#e2e8f0" font-size="11" font-weight="bold">Tasche B</text>
                <text x="150" y="78" text-anchor="middle" fill="#fcd34d" font-size="12" font-weight="bold">50 €</text>
                <rect x="205" y="18" width="80" height="77" rx="8" fill="#312e81" stroke="#facc15" stroke-width="2" />
                <text x="245" y="50" text-anchor="middle" fill="#fff" font-size="11" font-weight="bold">Tasche C</text>
                <text x="245" y="76" text-anchor="middle" fill="#facc15" font-size="13" font-weight="bold">80 €</text>
            `;
        } else if (spec === "svg_142_zimmer") {
            innerSvg = `
                <rect x="20" y="42" width="68" height="52" rx="6" fill="#1e293b" stroke="#64748b" />
                <text x="54" y="65" text-anchor="middle" fill="#cbd5e1" font-size="10" font-weight="bold">Zimmer A</text>
                <text x="54" y="82" text-anchor="middle" fill="#94a3b8" font-size="11" font-weight="bold">12 m²</text>
                <rect x="105" y="32" width="78" height="62" rx="6" fill="#1e293b" stroke="#94a3b8" />
                <text x="144" y="60" text-anchor="middle" fill="#e2e8f0" font-size="10" font-weight="bold">Zimmer B</text>
                <text x="144" y="80" text-anchor="middle" fill="#7dd3fc" font-size="11" font-weight="bold">18 m²</text>
                <rect x="200" y="16" width="90" height="78" rx="6" fill="#064e3b" stroke="#34d399" stroke-width="2" />
                <text x="245" y="50" text-anchor="middle" fill="#fff" font-size="11" font-weight="bold">Zimmer C</text>
                <text x="245" y="74" text-anchor="middle" fill="#6ee7b7" font-size="13" font-weight="bold">25 m²</text>
            `;
        } else if (spec === "svg_141_kuehlschrank") {
            innerSvg = `
                <text x="75" y="64" text-anchor="middle" fill="#facc15" font-size="22" font-weight="bold">👉</text>
                <rect x="125" y="14" width="75" height="86" rx="8" fill="#e2e8f0" stroke="#38bdf8" stroke-width="2.5" />
                <line x1="125" y1="45" x2="200" y2="45" stroke="#475569" stroke-width="2" />
                <text x="248" y="54" text-anchor="middle" fill="#7dd3fc" font-size="11" font-weight="bold">der Kühlschrank</text>
                <text x="248" y="72" text-anchor="middle" fill="#cbd5e1" font-size="10">(dies- + Akk)</text>
            `;
        } else {
            const colorMap = {
                svg_137_kleid: ["#16a34a", "das Kleid • grün"],
                card_kleid_gruen: ["#16a34a", "das Kleid • grün"],
                svg_138_rock: ["#dc2626", "der Rock • rot"],
                card_rock_rot: ["#dc2626", "der Rock • rot"],
                svg_139_schuhe: ["#92400e", "die Schuhe (PL, ∅) • braun"],
                card_schuhe_braun: ["#92400e", "die Schuhe (PL, ∅) • braun"],
                card_mantel_warm: ["#d97706", "der Mantel • warm"],
                card_bluse_blau: ["#2563eb", "die Bluse • blau"],
                card_hemd_weiss: ["#f8fafc", "das Hemd • weiß"],
                card_pullover_blau: ["#1d4ed8", "der Pullover • blau"],
                card_haus_modern: ["#0d9488", "das Haus • modern"]
            };
            const [fillCol, labelTxt] = colorMap[spec] || ["#16a34a", "das Kleid • grün"];
            innerSvg = `
                <circle cx="85" cy="56" r="34" fill="${fillCol}" stroke="#fff" stroke-width="2.5" />
                <text x="195" y="54" text-anchor="middle" fill="#fff" font-size="13" font-weight="bold">${labelTxt}</text>
                <text x="195" y="74" text-anchor="middle" fill="#94a3b8" font-size="10">Akkusativ</text>
            `;
        }
        return `
            <div class="my-3 p-3 rounded-2xl bg-slate-900 border border-indigo-400/40 shadow-sm">
                <svg viewBox="0 0 310 112" class="w-full max-w-md mx-auto h-auto rounded-xl bg-slate-950">${innerSvg}</svg>
            </div>
        `;
    }

    // =========================================================================
    // 9. JS RANDOM ENGINE (b17_generateRandomSet / b17_generateSingleQuestion)
    // =========================================================================
    const DIST_B17 = [
        ["trac_nghiem", 16], ["dien_khuyet", 16], ["dich_nghia_vd", 6], ["dich_nghia_dv", 6],
        ["noi_o", 8], ["dien_tao_cau", 10], ["nghe_dien", 10], ["dich_cau_vd", 8],
        ["dich_cau_dv", 8], ["sap_xep_cau", 10], ["phan_loai_giong", 4], ["tim_loi_sai", 10],
        ["dung_sai", 6], ["hoi_thoai_sap_xep", 4], ["phan_loai_cach_chi_dinh", 6], ["chia_bac_so_sanh", 8],
        ["nhin_hinh_chon_cum_akk", 6], ["viet_lai_cau_tong_hop", 8]
    ];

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
            const t = copy[i]; copy[i] = copy[j]; copy[j] = t;
        }
        return copy;
    }

    function b17_generateRandomSet(baseExercises, customSeed) {
        const seed = customSeed || Math.floor(Date.now() % 1000000) + 11;
        const rng = makeRng(seed);
        const byType = {};
        (baseExercises || []).forEach(ex => {
            if (!ex || !ex.exercise_type) return;
            if (!byType[ex.exercise_type]) byType[ex.exercise_type] = [];
            byType[ex.exercise_type].push(ex);
        });

        const kompKeys = Object.keys(KOMP_TABLE);
        const questions = [];
        let qNum = 1;
        DIST_B17.forEach(([exType, need]) => {
            const pool = shuffleWith(rng, byType[exType] || []);
            for (let slot = 0; slot < need; slot++) {
                let qObj = null;
                if (exType === "chia_bac_so_sanh") {
                    const pos = kompKeys[(slot * 3 + seed) % kompKeys.length];
                    const [komp, sup] = KOMP_TABLE[pos];
                    qObj = {
                        id: qNum,
                        exercise_type: "chia_bac_so_sanh",
                        question: `Câu ${qNum}: Cho Positiv: **${pos}**. Điền \`[1] Komparativ\` và \`[2] Superlativ (có am)\`.`,
                        options: null,
                        correct_answer: `${komp} / ${sup}`,
                        explanation: `3 bậc chuẩn của \`${pos}\`: **${komp}** → **${sup}**.`,
                        exp_reward: 15,
                        extra_data: {
                            positiv: pos,
                            meaning_vi: pos,
                            komparativ_accepted: [komp],
                            superlativ_accepted: [sup],
                            translation: `${pos} → ${komp} → ${sup}`,
                            audio_text: `${pos}, ${komp}, ${sup}`,
                            accepted_answers: [`${komp} / ${sup}`, `${komp}/${sup}`]
                        }
                    };
                }
                if (!qObj && pool.length > 0) {
                    const src = pool[slot % pool.length];
                    const cloned = JSON.parse(JSON.stringify(src));
                    cloned.id = qNum;
                    cloned.question = String(cloned.question || "").replace(/^Câu\s+\d+\s*:\s*/i, `Câu ${qNum}: `);
                    if (Array.isArray(cloned.options) && cloned.options.length > 1 && exType !== "dung_sai") {
                        cloned.options = shuffleWith(rng, cloned.options);
                    }
                    if (exType === "hoi_thoai_sap_xep" && cloned.extra_data && Array.isArray(cloned.extra_data.lines)) {
                        cloned.extra_data.lines = shuffleWith(rng, cloned.extra_data.lines);
                    }
                    qObj = cloned;
                }
                if (qObj) {
                    delete qObj._retrying;
                    delete qObj._selectedOptIndex;
                    delete qObj._isUserCorrect;
                    delete qObj._userAnswer;
                    questions.push(qObj);
                }
                qNum++;
            }
        });
        return { seed: seed, questions: questions };
    }

    function b17_generateSingleQuestion(exType, index, baseExercises) {
        const res = b17_generateRandomSet(baseExercises || [], Date.now() + index * 41);
        const match = (res.questions || []).find(q => q.exercise_type === exType);
        if (match) {
            match.id = index + 1;
            match.question = String(match.question || "").replace(/^Câu\s+\d+\s*:\s*/i, `Câu ${index + 1}: `);
            return match;
        }
        return null;
    }

    global.B17_KOMP_TABLE = KOMP_TABLE;
    global.b17_detForm = b17_detForm;
    global.b17_adjAkk = b17_adjAkk;
    global.b17_speakGerman = b17_speakGerman;
    global.b17_v1Select = b17_v1Select;
    global.b17_v1Step = b17_v1Step;
    global.b17_v2Select = b17_v2Select;
    global.b17_v2Step = b17_v2Step;
    global.b17_v3Case = b17_v3Case;
    global.b17_v3Gender = b17_v3Gender;
    global.b17_v3Step = b17_v3Step;
    global.b17_v4Set = b17_v4Set;
    global.b17_v4Step = b17_v4Step;
    global.b17_v5Step = b17_v5Step;
    global.b17_v6Select = b17_v6Select;
    global.b17_v6Step = b17_v6Step;
    global.b17_initReviewSvgDiagrams = b17_initReviewSvgDiagrams;
    global.renderB17VisualCardSvg = renderB17VisualCardSvg;
    global.b17_generateRandomSet = b17_generateRandomSet;
    global.b17_generateSingleQuestion = b17_generateSingleQuestion;
})(typeof window !== "undefined" ? window : globalThis);
