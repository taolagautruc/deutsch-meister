/**
 * Interactive SVG Diagrams (V1-V5), Mini Street Map Cards, & Random Generator
 * Bài 16: Ôn tập A1 (§8 + §9) — Wegbeschreibung, Modalverben (wollen/müssen/können) & Perfekt (haben/sein)
 */
(function (global) {
    "use strict";

    // =========================================================================
    // 1. SINGLE SOURCE OF TRUTH (MIRROR PYTHON BÀI 16 CHO BROWSER & V1-V5)
    // =========================================================================
    const MODAL_CONJ = {
        wollen: { ich: "will", du: "willst", er: "will", wir: "wollen", ihr: "wollt", sie: "wollen" },
        "können": { ich: "kann", du: "kannst", er: "kann", wir: "können", ihr: "könnt", sie: "können" },
        "müssen": { ich: "muss", du: "musst", er: "muss", wir: "müssen", ihr: "müsst", sie: "müssen" }
    };
    const HABEN_PRES = { ich: "habe", du: "hast", er: "hat", wir: "haben", ihr: "habt", sie: "haben" };
    const SEIN_PRES = { ich: "bin", du: "bist", er: "ist", wir: "sind", ihr: "seid", sie: "sind" };

    const PERF_VERBS = {
        machen: { aux: "haben", pii: "gemacht", rule: "reg", stem: "mach", pre: "ge-", suf: "-t", vi: "làm", sample: "Julia hat eine Prüfung gemacht.", sampleVi: "Julia đã làm một bài thi." },
        arbeiten: { aux: "haben", pii: "gearbeitet", rule: "reg_t", stem: "arbeit", pre: "ge-", suf: "-et", vi: "làm việc", sample: "Ich habe bei einer Bank gearbeitet.", sampleVi: "Tôi đã làm việc ở một ngân hàng." },
        lernen: { aux: "haben", pii: "gelernt", rule: "reg", stem: "lern", pre: "ge-", suf: "-t", vi: "học", sample: "Hannes hat gestern Englisch gelernt.", sampleVi: "Hôm qua Hannes đã học tiếng Anh." },
        "hören": { aux: "haben", pii: "gehört", rule: "reg", stem: "hör", pre: "ge-", suf: "-t", vi: "nghe", sample: "Hast du heute Musik gehört?", sampleVi: "Hôm nay bạn có nghe nhạc không?" },
        fotografieren: { aux: "haben", pii: "fotografiert", rule: "ieren", stem: "fotografier", pre: "", suf: "-t", vi: "chụp ảnh", sample: "Frau Müller hat die Blumen fotografiert.", sampleVi: "Bà Müller đã chụp ảnh những bông hoa." },
        studieren: { aux: "haben", pii: "studiert", rule: "ieren", stem: "studier", pre: "", suf: "-t", vi: "học đại học", sample: "Meine Schwester hat in München studiert.", sampleVi: "Chị gái tôi đã học đại học ở München." },
        essen: { aux: "haben", pii: "gegessen", rule: "irreg", stem: "g-ess", pre: "ge-", suf: "-en", vi: "ăn", sample: "Herr Meier hat Kuchen gegessen.", sampleVi: "Ông Meier đã ăn bánh ngọt." },
        finden: { aux: "haben", pii: "gefunden", rule: "irreg", stem: "fund", pre: "ge-", suf: "-en", vi: "tìm thấy", sample: "Sie hat ihre Brille gefunden.", sampleVi: "Cô ấy đã tìm thấy cặp kính của mình." },
        sprechen: { aux: "haben", pii: "gesprochen", rule: "irreg", stem: "sproch", pre: "ge-", suf: "-en", vi: "nói chuyện", sample: "Wir haben mit Julia gesprochen.", sampleVi: "Chúng tôi đã nói chuyện với Julia." },
        lesen: { aux: "haben", pii: "gelesen", rule: "irreg", stem: "les", pre: "ge-", suf: "-en", vi: "đọc", sample: "Das Mädchen hat das Buch gelesen.", sampleVi: "Cô bé đã đọc quyển sách." },
        schlafen: { aux: "haben", pii: "geschlafen", rule: "irreg", stem: "schlaf", pre: "ge-", suf: "-en", vi: "ngủ", sample: "Haben Sie gut geschlafen?", sampleVi: "Ngài có ngủ ngon không?" },
        geben: { aux: "haben", pii: "gegeben", rule: "irreg", stem: "geb", pre: "ge-", suf: "-en", vi: "đưa", sample: "Hast du dem Lehrer den Test gegeben?", sampleVi: "Bạn đã nộp bài kiểm tra cho thầy chưa?" },
        gehen: { aux: "sein", pii: "gegangen", rule: "irreg", stem: "gang", pre: "ge-", suf: "-en", vi: "đi bộ", sample: "Ich bin gestern ins Kino gegangen.", sampleVi: "Hôm qua tôi đã đi xem phim." },
        fahren: { aux: "sein", pii: "gefahren", rule: "irreg", stem: "fahr", pre: "ge-", suf: "-en", vi: "đi xe", sample: "Wir sind nach Hamburg gefahren.", sampleVi: "Chúng tôi đã đi đến Hamburg." },
        laufen: { aux: "sein", pii: "gelaufen", rule: "irreg", stem: "lauf", pre: "ge-", suf: "-en", vi: "chạy", sample: "Jan und Jenny sind zur Schule gelaufen.", sampleVi: "Jan và Jenny đã chạy đến trường." },
        kommen: { aux: "sein", pii: "gekommen", rule: "irreg", stem: "komm", pre: "ge-", suf: "-en", vi: "đến", sample: "Wann bist du nach Deutschland gekommen?", sampleVi: "Bạn đã đến Đức khi nào?" },
        fliegen: { aux: "sein", pii: "geflogen", rule: "irreg", stem: "flog", pre: "ge-", suf: "-en", vi: "bay", sample: "Mein Bruder ist nach Wien geflogen.", sampleVi: "Anh trai tôi đã bay sang Viên." },
        bleiben: { aux: "sein", pii: "geblieben", rule: "irreg", stem: "blieb", pre: "ge-", suf: "-en", vi: "ở lại", sample: "Wir sind im Hotel geblieben.", sampleVi: "Chúng tôi đã ở lại khách sạn." }
    };

    function b16_speakGerman(text) {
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
    // 2. V1: BẢN ĐỒ CHỈ ĐƯỜNG TƯƠNG TÁC
    // =========================================================================
    const V1_ROUTES = {
        kino: {
            label: "das Kino (Rạp chiếu phim)",
            stepsDe: "Zuerst gehen Sie geradeaus, an der Kreuzung rechts. Dann über die Brücke. Am Park links, dann die zweite Straße rechts. Da sehen Sie das Kino.",
            stepsVi: "Đầu tiên đi thẳng, ở ngã tư rẽ phải. Sau đó qua cầu. Tới công viên rẽ trái, rồi rẽ con đường thứ hai bên phải. Ngài sẽ thấy rạp chiếu phim.",
            path: "M 55 190 L 145 190 L 145 125 L 250 125 L 250 65 L 360 65",
            destPt: [360, 65]
        },
        bahnhof: {
            label: "der Bahnhof (Nhà ga)",
            stepsDe: "Gehen Sie rechts und dann links. Da ist der Bahnhof.",
            stepsVi: "Ngài rẽ phải rồi rẽ trái. Kia là nhà ga.",
            path: "M 55 190 L 145 190 L 145 235 L 245 235",
            destPt: [245, 235]
        },
        hotel: {
            label: "das Hotel „Zentral“",
            stepsDe: "Gehen Sie hier geradeaus. Da ist der Park. Da gehen Sie links und dann gleich wieder rechts.",
            stepsVi: "Ngài đi thẳng ở đây. Kia là công viên. Ở đó ngài rẽ trái rồi ngay lập tức rẽ phải lại.",
            path: "M 55 190 L 250 190 L 250 125 L 335 125",
            destPt: [335, 125]
        },
        fischmarkt: {
            label: "der Fischmarkt (Chợ cá)",
            stepsDe: "Hier gleich links und dann die Straße geradeaus. Dann rechts und wieder geradeaus, dann rechts und Sie sind da.",
            stepsVi: "Ngay đây rẽ trái rồi đi thẳng con đường. Sau đó rẽ phải và đi thẳng tiếp, rồi rẽ phải nữa là ngài đến nơi.",
            path: "M 55 190 L 55 65 L 145 65 L 145 38 L 210 38",
            destPt: [210, 38]
        }
    };
    let v1Active = "kino";

    function renderV1() {
        const host = document.getElementById("on-tap-a1-b16-v1");
        if (!host) return;
        const r = V1_ROUTES[v1Active] || V1_ROUTES.kino;
        host.innerHTML = `
            <div class="space-y-3">
                <div class="flex flex-wrap items-center justify-between gap-2">
                    <div>
                        <div class="text-xs font-black uppercase tracking-wider text-amber-300">V1 • Bản đồ chỉ đường tương tác</div>
                        <div class="text-xs text-slate-300">Bấm chọn đích đến để xem đường đi sáng dần và nghe câu chỉ đường chuẩn</div>
                    </div>
                    <button type="button" onclick="b16_speakGerman('${escAttr(r.stepsDe)}')" class="px-3 py-1.5 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-bold cursor-pointer">🔊 Nghe lộ trình</button>
                </div>
                <div class="flex flex-wrap gap-2">
                    ${Object.keys(V1_ROUTES).map(k => `
                        <button type="button" onclick="b16_v1Select('${k}')" class="px-3 py-1.5 rounded-xl text-xs font-extrabold cursor-pointer transition ${v1Active === k ? "bg-amber-400 text-slate-950" : "bg-slate-800 text-slate-200 hover:bg-slate-700"}">${V1_ROUTES[k].label}</button>
                    `).join("")}
                </div>
                <div class="rounded-2xl bg-slate-900 border border-slate-700 p-2 overflow-x-auto">
                    <svg viewBox="0 0 430 265" class="w-full max-w-xl mx-auto h-auto">
                        <defs>
                            <marker id="b16-arrow" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto">
                                <path d="M0,0 L8,4 L0,8 Z" fill="#facc15" />
                            </marker>
                        </defs>
                        <!-- Đường phố nền -->
                        <rect x="0" y="0" width="430" height="265" rx="14" fill="#0f172a" />
                        <line x1="55" y1="25" x2="55" y2="245" stroke="#334155" stroke-width="14" stroke-linecap="round" />
                        <line x1="145" y1="25" x2="145" y2="245" stroke="#334155" stroke-width="14" stroke-linecap="round" />
                        <line x1="250" y1="25" x2="250" y2="245" stroke="#334155" stroke-width="14" stroke-linecap="round" />
                        <line x1="35" y1="65" x2="395" y2="65" stroke="#334155" stroke-width="14" stroke-linecap="round" />
                        <line x1="35" y1="125" x2="395" y2="125" stroke="#334155" stroke-width="14" stroke-linecap="round" />
                        <line x1="35" y1="190" x2="395" y2="190" stroke="#334155" stroke-width="14" stroke-linecap="round" />
                        <line x1="145" y1="235" x2="300" y2="235" stroke="#334155" stroke-width="12" stroke-linecap="round" />
                        <!-- Sông & Cây cầu -->
                        <rect x="188" y="20" width="22" height="230" fill="#0ea5e9" opacity="0.28" rx="6" />
                        <rect x="184" y="114" width="30" height="22" fill="#b45309" stroke="#fbbf24" stroke-width="1.5" rx="3" />
                        <text x="199" y="108" text-anchor="middle" fill="#7dd3fc" font-size="9" font-weight="bold">Brücke</text>
                        <!-- Ngã tư & Công viên -->
                        <circle cx="145" cy="190" r="8" fill="#475569" stroke="#94a3b8" stroke-width="1.5" />
                        <text x="145" y="174" text-anchor="middle" fill="#cbd5e1" font-size="9" font-weight="bold">Kreuzung</text>
                        <rect x="262" y="138" width="58" height="40" rx="8" fill="#14532d" stroke="#22c55e" stroke-width="1.5" />
                        <text x="291" y="162" text-anchor="middle" fill="#86efac" font-size="10" font-weight="bold">Park</text>
                        <!-- Điểm đích -->
                        <rect x="172" y="22" width="76" height="24" rx="6" fill="#1e293b" stroke="#64748b" />
                        <text x="210" y="38" text-anchor="middle" fill="#e2e8f0" font-size="10" font-weight="bold">Fischmarkt</text>
                        <rect x="332" y="50" width="66" height="26" rx="6" fill="#1e293b" stroke="#64748b" />
                        <text x="365" y="67" text-anchor="middle" fill="#e2e8f0" font-size="10" font-weight="bold">Kino</text>
                        <rect x="312" y="112" width="84" height="26" rx="6" fill="#1e293b" stroke="#64748b" />
                        <text x="354" y="129" text-anchor="middle" fill="#e2e8f0" font-size="10" font-weight="bold">Hotel Zentral</text>
                        <rect x="215" y="222" width="74" height="26" rx="6" fill="#1e293b" stroke="#64748b" />
                        <text x="252" y="239" text-anchor="middle" fill="#e2e8f0" font-size="10" font-weight="bold">Bahnhof</text>
                        <!-- Đường đi phát sáng -->
                        <path d="${r.path}" fill="none" stroke="#facc15" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="8 5" marker-end="url(#b16-arrow)" />
                        <!-- Điểm xuất phát (Người) -->
                        <circle cx="55" cy="190" r="10" fill="#4f46e5" stroke="#fff" stroke-width="2" />
                        <text x="55" y="194" text-anchor="middle" fill="#fff" font-size="11" font-weight="bold">S</text>
                        <text x="55" y="214" text-anchor="middle" fill="#a5b4fc" font-size="9" font-weight="bold">Start</text>
                        <!-- Vòng sáng đích -->
                        <circle cx="${r.destPt[0]}" cy="${r.destPt[1]}" r="9" fill="#facc15" opacity="0.35" stroke="#facc15" stroke-width="2" />
                    </svg>
                </div>
                <div class="p-3 rounded-xl bg-slate-900/90 border border-slate-700 text-xs space-y-1">
                    <div class="font-bold text-amber-300">🇩🇪 „${r.stepsDe}“</div>
                    <div class="text-slate-300 italic">🇻🇳 ${r.stepsVi}</div>
                </div>
            </div>
        `;
    }
    function b16_v1Select(k) { v1Active = k; renderV1(); }

    // =========================================================================
    // 3. V2: KHUNG CÂU MODALVERBEN (SATZKLAMMER)
    // =========================================================================
    const V2_SUBJECTS = [
        { k: "ich", disp: "ich", vi: "Tôi" },
        { k: "du", disp: "du", vi: "Bạn" },
        { k: "er", disp: "er / sie", vi: "Anh ấy / Cô ấy" },
        { k: "wir", disp: "wir", vi: "Chúng tôi" },
        { k: "ihr", disp: "ihr", vi: "Các bạn" },
        { k: "sie", disp: "Sie (ngài)", vi: "Ngài" }
    ];
    const V2_MODALS = ["wollen", "müssen", "können"];
    const V2_MODAL_VI = { wollen: "muốn", "müssen": "phải", "können": "có thể" };
    const V2_ACTS = [
        { de: "Deutsch lernen", mid: "Deutsch", inf: "lernen", vi: "học tiếng Đức" },
        { de: "Reis kochen", mid: "Reis", inf: "kochen", vi: "nấu cơm" },
        { de: "das Konzert sehen", mid: "das Konzert", inf: "sehen", vi: "xem buổi hòa nhạc" },
        { de: "mir helfen", mid: "mir", inf: "helfen", vi: "giúp tôi" }
    ];
    let v2State = { subjIdx: 0, modal: "müssen", actIdx: 0 };

    function renderV2() {
        const host = document.getElementById("on-tap-a1-b16-v2");
        if (!host) return;
        const sObj = V2_SUBJECTS[v2State.subjIdx];
        const mForm = MODAL_CONJ[v2State.modal][sObj.k];
        const act = V2_ACTS[v2State.actIdx];
        const subjOut = sObj.k === "er" ? "Sie" : (sObj.k === "sie" ? "Sie" : sObj.k.charAt(0).toUpperCase() + sObj.k.slice(1));
        const subjClean = sObj.k === "er" ? "Er" : subjOut;
        const fullSent = `${subjClean} ${mForm} ${act.mid} ${act.inf}.`;
        const fullVi = `${sObj.vi} ${V2_MODAL_VI[v2State.modal]} ${act.vi}.`;
        const umlautNote = v2State.modal === "müssen" && (sObj.k === "du" || sObj.k === "ihr")
            ? `<div class="text-[11px] font-bold text-amber-300">⚡ Lưu ý: <code>du musst</code> (không Umlaut) khác với <code>ihr müsst</code> (có Umlaut <code>ü</code>)!</div>`
            : "";

        host.innerHTML = `
            <div class="space-y-3">
                <div class="flex flex-wrap items-center justify-between gap-2">
                    <div>
                        <div class="text-xs font-black uppercase tracking-wider text-purple-300">V2 • Khung câu Modalverben (Satzklammer)</div>
                        <div class="text-xs text-slate-300">Chọn ngôi + động từ khuyết thiếu + hành động để thấy rõ cấu trúc khung V2 ... Ende</div>
                    </div>
                    <button type="button" onclick="b16_speakGerman('${escAttr(fullSent)}')" class="px-3 py-1.5 rounded-xl bg-purple-600 hover:bg-purple-500 text-white text-xs font-bold cursor-pointer">🔊 Nghe câu</button>
                </div>
                <div class="flex flex-wrap gap-1.5">
                    ${V2_SUBJECTS.map((s, idx) => `<button type="button" onclick="b16_v2Set('subjIdx', ${idx})" class="px-2.5 py-1 rounded-lg text-xs font-bold cursor-pointer ${v2State.subjIdx === idx ? "bg-indigo-500 text-white" : "bg-slate-800 text-slate-300"}">${s.disp}</button>`).join("")}
                </div>
                <div class="flex flex-wrap gap-1.5">
                    ${V2_MODALS.map(m => `<button type="button" onclick="b16_v2Set('modal', '${m}')" class="px-2.5 py-1 rounded-lg text-xs font-bold cursor-pointer ${v2State.modal === m ? "bg-purple-500 text-white" : "bg-slate-800 text-slate-300"}">${m}</button>`).join("")}
                    ${V2_ACTS.map((a, idx) => `<button type="button" onclick="b16_v2Set('actIdx', ${idx})" class="px-2.5 py-1 rounded-lg text-xs font-bold cursor-pointer ${v2State.actIdx === idx ? "bg-emerald-500 text-slate-950" : "bg-slate-800 text-slate-300"}">${a.de}</button>`).join("")}
                </div>
                <div class="rounded-2xl bg-slate-900 border border-slate-700 p-4">
                    <div class="flex flex-wrap items-center justify-center gap-2 text-center">
                        <div class="px-3 py-2 rounded-xl bg-slate-800 border border-slate-600">
                            <div class="text-[10px] text-slate-400 uppercase">Vị trí 1 (Chủ ngữ)</div>
                            <div class="text-sm font-black text-white">${subjClean}</div>
                        </div>
                        <div class="px-3 py-2 rounded-xl bg-purple-900/70 border-2 border-purple-400">
                            <div class="text-[10px] text-purple-200 uppercase">Vị trí 2 (Modalverb chia)</div>
                            <div class="text-base font-black text-amber-300">${mForm}</div>
                        </div>
                        <div class="px-3 py-2 rounded-xl bg-slate-800 border border-dashed border-slate-500">
                            <div class="text-[10px] text-slate-400 uppercase">Thành phần giữa</div>
                            <div class="text-sm font-bold text-slate-200">${act.mid}</div>
                        </div>
                        <div class="px-3 py-2 rounded-xl bg-emerald-900/70 border-2 border-emerald-400">
                            <div class="text-[10px] text-emerald-200 uppercase">Cuối câu (Nguyên mẫu)</div>
                            <div class="text-base font-black text-emerald-300">${act.inf}.</div>
                        </div>
                    </div>
                    <div class="mt-3 text-center text-xs text-slate-300 italic">🇻🇳 ${fullVi}</div>
                    ${umlautNote ? `<div class="mt-2 text-center">${umlautNote}</div>` : ""}
                </div>
            </div>
        `;
    }
    function b16_v2Set(k, v) { v2State[k] = v; renderV2(); }

    // =========================================================================
    // 4. V3: BỘ LỌC HABEN HAY SEIN
    // =========================================================================
    let v3Verb = "gehen";

    function renderV3() {
        const host = document.getElementById("on-tap-a1-b16-v3");
        if (!host) return;
        const seinKeys = Object.keys(PERF_VERBS).filter(v => PERF_VERBS[v].aux === "sein");
        const habenKeys = Object.keys(PERF_VERBS).filter(v => PERF_VERBS[v].aux === "haben");
        const cur = PERF_VERBS[v3Verb] || PERF_VERBS.gehen;

        host.innerHTML = `
            <div class="space-y-3">
                <div class="flex flex-wrap items-center justify-between gap-2">
                    <div>
                        <div class="text-xs font-black uppercase tracking-wider text-emerald-300">V3 • Bộ lọc Trợ động từ haben hay sein</div>
                        <div class="text-xs text-slate-300">Bấm vào từng động từ trong 2 rổ để xem câu Perfekt mẫu &amp; nghe phát âm</div>
                    </div>
                    <button type="button" onclick="b16_speakGerman('${escAttr(cur.sample)}')" class="px-3 py-1.5 rounded-xl bg-emerald-600 hover:bg-emerald-500 text-white text-xs font-bold cursor-pointer">🔊 Nghe ví dụ</button>
                </div>
                <div class="grid grid-cols-1 md:grid-cols-2 gap-3">
                    <div class="p-3 rounded-2xl bg-emerald-950/60 border border-emerald-500/40 space-y-2">
                        <div class="text-xs font-black text-emerald-300">🏃 Rổ SEIN (Chuyển động / đổi trạng thái / bleiben)</div>
                        <div class="flex flex-wrap gap-1.5">
                            ${seinKeys.map(v => `<button type="button" onclick="b16_v3Select('${v}')" class="px-2.5 py-1 rounded-lg text-xs font-bold cursor-pointer ${v3Verb === v ? "bg-emerald-400 text-slate-950" : "bg-slate-800 text-slate-200"}">${v}</button>`).join("")}
                        </div>
                    </div>
                    <div class="p-3 rounded-2xl bg-indigo-950/60 border border-indigo-500/40 space-y-2">
                        <div class="text-xs font-black text-indigo-300">📦 Rổ HABEN (Tân ngữ Akkusativ / tĩnh / còn lại)</div>
                        <div class="flex flex-wrap gap-1.5">
                            ${habenKeys.map(v => `<button type="button" onclick="b16_v3Select('${v}')" class="px-2.5 py-1 rounded-lg text-xs font-bold cursor-pointer ${v3Verb === v ? "bg-indigo-400 text-slate-950" : "bg-slate-800 text-slate-200"}">${v}</button>`).join("")}
                        </div>
                    </div>
                </div>
                <div class="p-3.5 rounded-xl bg-slate-900 border border-slate-700 text-xs space-y-1">
                    <div class="font-black text-white">${v3Verb} (${cur.vi}) → Trợ ĐT: <span class="${cur.aux === "sein" ? "text-emerald-300" : "text-indigo-300"}">${cur.aux}</span> + PII: <span class="text-amber-300">${cur.pii}</span></div>
                    <div class="font-bold text-slate-100">🇩🇪 „${cur.sample}“</div>
                    <div class="text-slate-400 italic">🇻🇳 ${cur.sampleVi}</div>
                </div>
            </div>
        `;
    }
    function b16_v3Select(v) { v3Verb = v; renderV3(); }

    // =========================================================================
    // 5. V4: NHÀ MÁY LẮP GHÉP PARTIZIP II
    // =========================================================================
    const V4_LIST = ["machen", "arbeiten", "fotografieren", "studieren", "gehen", "essen", "fahren"];
    let v4Verb = "fotografieren";

    function renderV4() {
        const host = document.getElementById("on-tap-a1-b16-v4");
        if (!host) return;
        const info = PERF_VERBS[v4Verb] || PERF_VERBS.fotografieren;
        const ruleDesc = {
            reg: "Quy tắc (yếu): ge- + gốc + -t",
            reg_t: "Gốc tận cùng -t/-d: ge- + gốc + -et (KHÔNG viết gearbeitt!)",
            ieren: "Đuôi -ieren: BỎ ge- (gạch chéo!), chỉ giữ gốc + -t",
            irreg: "Bất quy tắc (mạnh): ge- + gốc đổi + -en"
        }[info.rule];

        host.innerHTML = `
            <div class="space-y-3">
                <div class="flex flex-wrap items-center justify-between gap-2">
                    <div>
                        <div class="text-xs font-black uppercase tracking-wider text-amber-300">V4 • Nhà máy lắp ghép Partizip II</div>
                        <div class="text-xs text-slate-300">Chọn động từ để quan sát cấu trúc tiền tố ge- / gốc / hậu tố</div>
                    </div>
                    <button type="button" onclick="b16_speakGerman('${escAttr(v4Verb + ", " + info.pii)}')" class="px-3 py-1.5 rounded-xl bg-amber-500 hover:bg-amber-400 text-slate-950 text-xs font-bold cursor-pointer">🔊 Nghe ${info.pii}</button>
                </div>
                <div class="flex flex-wrap gap-1.5">
                    ${V4_LIST.map(v => `<button type="button" onclick="b16_v4Select('${v}')" class="px-2.5 py-1 rounded-lg text-xs font-bold cursor-pointer ${v4Verb === v ? "bg-amber-400 text-slate-950" : "bg-slate-800 text-slate-200"}">${v}</button>`).join("")}
                </div>
                <div class="rounded-2xl bg-slate-900 border border-slate-700 p-4 space-y-2.5">
                    <div class="flex flex-wrap items-center justify-center gap-2 text-center">
                        ${info.rule === "ieren"
                            ? `<div class="px-3 py-2 rounded-xl bg-rose-950 border border-rose-500 line-through text-rose-300 font-black text-sm">ge-</div>`
                            : `<div class="px-3 py-2 rounded-xl bg-indigo-900 border border-indigo-400 text-indigo-100 font-black text-sm">${info.pre}</div>`
                        }
                        <span class="text-slate-400 font-black">+</span>
                        <div class="px-3 py-2 rounded-xl bg-slate-800 border border-slate-500 text-white font-black text-sm">${info.stem}</div>
                        <span class="text-slate-400 font-black">+</span>
                        <div class="px-3 py-2 rounded-xl bg-emerald-900 border border-emerald-400 text-emerald-200 font-black text-sm">${info.suf}</div>
                        <span class="text-amber-300 font-black">→</span>
                        <div class="px-4 py-2 rounded-xl bg-amber-400 text-slate-950 font-black text-base">${info.pii}</div>
                    </div>
                    <div class="text-center text-xs text-amber-200 font-bold">${ruleDesc}</div>
                    <div class="text-center text-xs text-slate-300 italic">🇩🇪 ${info.sample} — 🇻🇳 ${info.sampleVi}</div>
                </div>
            </div>
        `;
    }
    function b16_v4Select(v) { v4Verb = v; renderV4(); }

    // =========================================================================
    // 6. V5: CHEAT SHEET 3 CHỦ ĐIỂM (§8 + §9)
    // =========================================================================
    function renderV5() {
        const host = document.getElementById("on-tap-a1-b16-v5");
        if (!host) return;
        const cols = [
            {
                title: "1. Wegbeschreibung (§8)",
                color: "border-sky-500/40 bg-sky-950/40",
                items: [
                    ["An der Kreuzung rechts.", "Ở ngã tư rẽ phải."],
                    ["Gehen Sie über die Brücke.", "Ngài đi qua cây cầu."],
                    ["Die zweite Straße links.", "Con đường thứ hai bên trái."]
                ]
            },
            {
                title: "2. Modalverben (§8)",
                color: "border-purple-500/40 bg-purple-950/40",
                items: [
                    ["Er will in Wien studieren.", "Anh ấy muốn học đại học ở Viên."],
                    ["Ihr müsst heute lernen.", "Hôm nay các bạn phải học."],
                    ["Können Sie das wiederholen?", "Ngài có thể nhắc lại không?"]
                ]
            },
            {
                title: "3. Perfekt (§9)",
                color: "border-emerald-500/40 bg-emerald-950/40",
                items: [
                    ["Ich bin ins Kino gegangen.", "Tôi đã đi xem phim (sein)."],
                    ["Sie hat Blumen fotografiert.", "Cô ấy đã chụp ảnh hoa (-ieren)."],
                    ["Er hat bei BMW gearbeitet.", "Anh ấy đã làm việc ở BMW (-et)."]
                ]
            }
        ];
        host.innerHTML = `
            <div class="space-y-3">
                <div class="text-xs font-black uppercase tracking-wider text-teal-300">V5 • Cheat Sheet 3 chủ điểm ôn tập Bài 16</div>
                <div class="grid grid-cols-1 md:grid-cols-3 gap-3">
                    ${cols.map(c => `
                        <div class="p-3.5 rounded-2xl border ${c.color} space-y-2.5">
                            <div class="text-xs font-black text-white">${c.title}</div>
                            ${c.items.map(([de, vi]) => `
                                <div class="p-2 rounded-xl bg-slate-900/90 border border-slate-700 text-xs flex items-start justify-between gap-2">
                                    <div>
                                        <div class="font-bold text-slate-100">${de}</div>
                                        <div class="text-[11px] text-slate-400 italic">${vi}</div>
                                    </div>
                                    <button type="button" onclick="b16_speakGerman('${escAttr(de)}')" class="px-2 py-0.5 rounded bg-slate-800 hover:bg-indigo-600 text-white text-[11px] cursor-pointer shrink-0">🔊</button>
                                </div>
                            `).join("")}
                        </div>
                    `).join("")}
                </div>
            </div>
        `;
    }

    function b16_initReviewSvgDiagrams() {
        renderV1();
        renderV2();
        renderV3();
        renderV4();
        renderV5();
    }

    // =========================================================================
    // 7. MINI MAP SVG CHO DẠNG 17 (ban_do_chi_duong)
    // =========================================================================
    const MINI_MAPS = {
        map_kino: { title: "Đích: das Kino", path: "M 35 120 L 115 120 L 185 120 L 185 65 L 250 65", end: [250, 65], tags: [[110, 120, "Brücke"], [185, 138, "Park"], [250, 48, "Kino"]] },
        map_bahnhof: { title: "Đích: der Bahnhof", path: "M 45 90 L 155 90 L 155 130 L 235 130", end: [235, 130], tags: [[95, 76, "rechts"], [195, 118, "dann links"], [235, 146, "Bahnhof"]] },
        map_hotel: { title: "Đích: das Hotel", path: "M 35 125 L 140 125 L 140 75 L 235 75", end: [235, 75], tags: [[140, 143, "Park"], [185, 62, "gleich rechts"], [235, 92, "Hotel"]] },
        map_post: { title: "Đích: die Post", path: "M 45 60 L 115 60 L 115 130 L 240 130", end: [240, 130], tags: [[115, 45, "Kreuzung"], [175, 116, "2. Straße rechts"], [240, 145, "Post"]] },
        map_fischmarkt: { title: "Đích: der Fischmarkt", path: "M 135 135 L 135 90 L 200 90 L 200 42 L 245 42", end: [245, 42], tags: [[100, 100, "links"], [168, 76, "geradeaus"], [245, 58, "Fischmarkt"]] },
        map_apotheke: { title: "Đích: die Apotheke", path: "M 40 120 L 175 120 L 175 55", end: [175, 55], tags: [[175, 138, "Ampel"], [175, 38, "Apotheke"]] }
    };

    function renderB16MapCardSvg(ex, extra) {
        const mid = (extra && extra.map_id) || "map_kino";
        const m = MINI_MAPS[mid] || MINI_MAPS.map_kino;
        const pts = m.path.replace(/[ML]/g, "").trim().split(/\s+/);
        const sx = pts[0] || "40";
        const sy = pts[1] || "120";
        return `
            <div class="my-3 p-3 rounded-2xl bg-slate-900 border border-indigo-400/40 shadow-sm">
                <div class="text-xs font-black text-amber-300 mb-2 flex items-center justify-between">
                    <span>🗺️ Sơ đồ lộ trình (${m.title})</span>
                    <span class="text-[11px] text-slate-400 font-semibold">Start → Đích</span>
                </div>
                <svg viewBox="0 0 290 165" class="w-full max-w-md mx-auto h-auto rounded-xl bg-slate-950">
                    <defs>
                        <marker id="b16-mini-arr-${mid}" markerWidth="7" markerHeight="7" refX="5" refY="3.5" orient="auto">
                            <path d="M0,0 L7,3.5 L0,7 Z" fill="#38bdf8" />
                        </marker>
                    </defs>
                    <line x1="20" y1="60" x2="270" y2="60" stroke="#1e293b" stroke-width="10" />
                    <line x1="20" y1="120" x2="270" y2="120" stroke="#1e293b" stroke-width="10" />
                    <line x1="135" y1="20" x2="135" y2="150" stroke="#1e293b" stroke-width="10" />
                    <line x1="185" y1="20" x2="185" y2="150" stroke="#1e293b" stroke-width="10" />
                    <path d="${m.path}" fill="none" stroke="#38bdf8" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="6 4" marker-end="url(#b16-mini-arr-${mid})" />
                    <circle cx="${sx}" cy="${sy}" r="8" fill="#4f46e5" stroke="#fff" stroke-width="1.5" />
                    <text x="${sx}" y="${Number(sy) + 3}" text-anchor="middle" fill="#fff" font-size="9" font-weight="bold">S</text>
                    <circle cx="${m.end[0]}" cy="${m.end[1]}" r="7" fill="#facc15" opacity="0.9" />
                    ${m.tags.map(([tx, ty, lbl]) => `
                        <rect x="${tx - 34}" y="${ty - 10}" width="68" height="16" rx="4" fill="#0f172a" stroke="#475569" stroke-width="1" />
                        <text x="${tx}" y="${ty + 1}" text-anchor="middle" fill="#e2e8f0" font-size="9" font-weight="bold">${lbl}</text>
                    `).join("")}
                </svg>
            </div>
        `;
    }

    // =========================================================================
    // 8. JS RANDOM ENGINE (b16_generateRandomSet / b16_generateSingleQuestion)
    // =========================================================================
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
            const tmp = copy[i];
            copy[i] = copy[j];
            copy[j] = tmp;
        }
        return copy;
    }

    const DIST_B16 = [
        ["trac_nghiem", 16], ["dien_khuyet", 16], ["dich_nghia_vd", 6], ["dich_nghia_dv", 6],
        ["noi_o", 8], ["dien_tao_cau", 10], ["nghe_dien", 10], ["dich_cau_vd", 8],
        ["dich_cau_dv", 8], ["sap_xep_cau", 10], ["phan_loai_giong", 4], ["tim_loi_sai", 10],
        ["dung_sai", 6], ["hoi_thoai_sap_xep", 4], ["chon_haben_sein", 8], ["chia_partizip_ii", 8],
        ["ban_do_chi_duong", 6], ["chuyen_doi_modal_perfekt", 6]
    ];

    function b16_generateRandomSet(baseExercises, customSeed) {
        const seed = customSeed || Math.floor(Date.now() % 1000000) + 7;
        const rng = makeRng(seed);
        const byType = {};
        (baseExercises || []).forEach(ex => {
            if (!ex || !ex.exercise_type) return;
            if (!byType[ex.exercise_type]) byType[ex.exercise_type] = [];
            byType[ex.exercise_type].push(ex);
        });

        const subjects = [
            ["ich", "Ich", "Tôi", "ich"],
            ["du", "Du", "Bạn", "du"],
            ["er", "Er", "Anh ấy", "er"],
            ["wir", "Wir", "Chúng tôi", "wir"],
            ["ihr", "Ihr", "Các bạn", "ihr"],
            ["sie", "Sie", "Ngài", "sie"]
        ];
        const acts = [
            ["heute Deutsch lernen", "học tiếng Đức hôm nay", "lernen"],
            ["Reis kochen", "nấu cơm", "kochen"],
            ["das Konzert besuchen", "đi xem hòa nhạc", "besuchen"],
            ["früh arbeiten", "làm việc sớm", "arbeiten"]
        ];

        const questions = [];
        let qNum = 1;
        DIST_B16.forEach(([exType, need]) => {
            const pool = shuffleWith(rng, byType[exType] || []);
            for (let slot = 0; slot < need; slot++) {
                let qObj = null;
                if (exType === "dien_khuyet" && slot < 6) {
                    const mKeys = ["wollen", "müssen", "können"];
                    const mName = mKeys[(slot + seed) % mKeys.length];
                    const [sKey, sCap, sVi] = subjects[(slot + seed) % subjects.length];
                    const [aDe, aVi] = acts[(slot + seed) % acts.length];
                    const ans = MODAL_CONJ[mName][sKey];
                    const fullS = `${sCap} ${ans} ${aDe}.`;
                    qObj = {
                        id: qNum,
                        exercise_type: "dien_khuyet",
                        question: `Câu ${qNum}: Chia \`${mName}\` (${sKey}): „${sCap} ___ ${aDe}.“`,
                        options: null,
                        correct_answer: ans,
                        explanation: `Ngôi \`${sKey}\` của **${mName}** chia là **${ans}** → \`${fullS}\`.`,
                        exp_reward: 15,
                        extra_data: { translation: `${sVi} ${mName === "wollen" ? "muốn" : (mName === "müssen" ? "phải" : "có thể")} ${aVi}.`, audio_text: fullS, accepted_answers: [ans] }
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

    function b16_generateSingleQuestion(exType, index, baseExercises) {
        const res = b16_generateRandomSet(baseExercises || [], Date.now() + index * 37);
        const match = (res.questions || []).find(q => q.exercise_type === exType);
        if (match) {
            match.id = index + 1;
            match.question = String(match.question || "").replace(/^Câu\s+\d+\s*:\s*/i, `Câu ${index + 1}: `);
            return match;
        }
        return null;
    }

    // Export globals
    global.B16_MODAL_CONJ = MODAL_CONJ;
    global.B16_HABEN_PRES = HABEN_PRES;
    global.B16_SEIN_PRES = SEIN_PRES;
    global.B16_PERF_VERBS = PERF_VERBS;
    global.b16_speakGerman = b16_speakGerman;
    global.b16_v1Select = b16_v1Select;
    global.b16_v2Set = b16_v2Set;
    global.b16_v3Select = b16_v3Select;
    global.b16_v4Select = b16_v4Select;
    global.b16_initReviewSvgDiagrams = b16_initReviewSvgDiagrams;
    global.renderB16MapCardSvg = renderB16MapCardSvg;
    global.b16_generateRandomSet = b16_generateRandomSet;
    global.b16_generateSingleQuestion = b16_generateSingleQuestion;
})(typeof window !== "undefined" ? window : globalThis);
