/**
 * Interactive SVG Diagrams (V1-V6), Public Sign Cards & Random Generator
 * Bài 18: Ôn tập A1 (§12) — Modalverben (dürfen, nicht dürfen & müssen) & Imperativ
 */
(function (global) {
    "use strict";

    // =========================================================================
    // 1. SINGLE SOURCE OF TRUTH (MIRROR PYTHON 4.2 CHO BROWSER & V1-V6)
    // =========================================================================
    const MODAL_TABLE = {
        "dürfen": { ich: "darf", du: "darfst", er: "darf", man: "darf", wir: "dürfen", ihr: "dürft", sie: "dürfen", Sie: "dürfen" },
        "müssen": { ich: "muss", du: "musst", er: "muss", man: "muss", wir: "müssen", ihr: "müsst", sie: "müssen", Sie: "müssen" }
    };

    const IMPERATIV_TABLE = {
        gehen: ["Geh", "Geht", "Gehen Sie"],
        nehmen: ["Nimm", "Nehmt", "Nehmen Sie"],
        kaufen: ["Kauf", "Kauft", "Kaufen Sie"],
        machen: ["Mach", "Macht", "Machen Sie"],
        fragen: ["Frag", "Fragt", "Fragen Sie"],
        waschen: ["Wasch", "Wascht", "Waschen Sie"],
        geben: ["Gib", "Gebt", "Geben Sie"],
        helfen: ["Hilf", "Helft", "Helfen Sie"],
        warten: ["Warte", "Wartet", "Warten Sie"],
        "öffnen": ["Öffne", "Öffnet", "Öffnen Sie"],
        fahren: ["Fahr", "Fahrt", "Fahren Sie"],
        schlafen: ["Schlaf", "Schlaft", "Schlafen Sie"],
        lesen: ["Lies", "Lest", "Lesen Sie"],
        vergessen: ["Vergiss", "Vergesst", "Vergessen Sie"],
        sein: ["Sei", "Seid", "Seien Sie"]
    };

    function b18_speakGerman(text) {
        const clean = String(text || "")
            .replace(/[„“"‚‘*`[\]→↔⚠️✅🚫⚡📢❌]/g, " ")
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

    function drawSignIconSvg(signType, cx, cy, r) {
        if (signType === "no_smoking") {
            return `
                <circle cx="${cx}" cy="${cy}" r="${r}" fill="#fff" stroke="#dc2626" stroke-width="7"/>
                <rect x="${cx - 22}" y="${cy + 2}" width="34" height="8" rx="2" fill="#334155"/>
                <rect x="${cx + 12}" y="${cy + 2}" width="8" height="8" rx="1" fill="#f97316"/>
                <path d="M${cx + 16} ${cy - 4} Q${cx + 22} ${cy - 14} ${cx + 14} ${cy - 22}" fill="none" stroke="#94a3b8" stroke-width="2.5" stroke-linecap="round"/>
                <line x1="${cx - r * 0.68}" y1="${cy - r * 0.68}" x2="${cx + r * 0.68}" y2="${cy + r * 0.68}" stroke="#dc2626" stroke-width="7"/>
            `;
        }
        if (signType === "no_photo") {
            return `
                <circle cx="${cx}" cy="${cy}" r="${r}" fill="#fff" stroke="#dc2626" stroke-width="7"/>
                <rect x="${cx - 20}" y="${cy - 10}" width="40" height="26" rx="5" fill="#1e293b"/>
                <rect x="${cx - 8}" y="${cy - 16}" width="16" height="7" rx="2" fill="#1e293b"/>
                <circle cx="${cx}" cy="${cy + 3}" r="8" fill="#e2e8f0"/>
                <line x1="${cx - r * 0.68}" y1="${cy - r * 0.68}" x2="${cx + r * 0.68}" y2="${cy + r * 0.68}" stroke="#dc2626" stroke-width="7"/>
            `;
        }
        if (signType === "no_phone") {
            return `
                <circle cx="${cx}" cy="${cy}" r="${r}" fill="#fff" stroke="#dc2626" stroke-width="7"/>
                <rect x="${cx - 12}" y="${cy - 21}" width="24" height="42" rx="5" fill="#1e293b"/>
                <rect x="${cx - 9}" y="${cy - 15}" width="18" height="27" rx="2" fill="#bae6fd"/>
                <circle cx="${cx}" cy="${cy + 16}" r="2" fill="#fff"/>
                <line x1="${cx - r * 0.68}" y1="${cy - r * 0.68}" x2="${cx + r * 0.68}" y2="${cy + r * 0.68}" stroke="#dc2626" stroke-width="7"/>
            `;
        }
        if (signType === "no_parking") {
            return `
                <circle cx="${cx}" cy="${cy}" r="${r}" fill="#1d4ed8" stroke="#dc2626" stroke-width="7"/>
                <text x="${cx}" y="${cy + 12}" text-anchor="middle" fill="#fff" font-size="34" font-weight="900" font-family="sans-serif">P</text>
                <line x1="${cx - r * 0.68}" y1="${cy - r * 0.68}" x2="${cx + r * 0.68}" y2="${cy + r * 0.68}" stroke="#dc2626" stroke-width="7"/>
            `;
        }
        if (signType === "red_light") {
            return `
                <rect x="${cx - 22}" y="${cy - 40}" width="44" height="80" rx="10" fill="#1e293b" stroke="#cbd5e1" stroke-width="2.5"/>
                <circle cx="${cx}" cy="${cy - 22}" r="11" fill="#ef4444" stroke="#fca5a5" stroke-width="2"/>
                <circle cx="${cx}" cy="${cy}" r="9" fill="#475569"/>
                <circle cx="${cx}" cy="${cy + 22}" r="9" fill="#334155"/>
            `;
        }
        if (signType === "exit_way") {
            return `
                <rect x="${cx - 42}" y="${cy - 26}" width="84" height="52" rx="10" fill="#16a34a" stroke="#bbf7d0" stroke-width="2.5"/>
                <text x="${cx}" y="${cy - 2}" text-anchor="middle" fill="#fff" font-size="13" font-weight="900">AUSGANG</text>
                <text x="${cx}" y="${cy + 17}" text-anchor="middle" fill="#dcfce7" font-size="16" font-weight="900">➜</text>
            `;
        }
        if (signType === "quiet_zone") {
            return `
                <circle cx="${cx}" cy="${cy}" r="${r}" fill="#eff6ff" stroke="#2563eb" stroke-width="6"/>
                <text x="${cx}" y="${cy + 6}" text-anchor="middle" fill="#1e3a8a" font-size="14" font-weight="900">RUHE</text>
                <text x="${cx}" y="${cy + 21}" text-anchor="middle" fill="#3b82f6" font-size="9" font-weight="bold">leise!</text>
            `;
        }
        // play_allowed
        return `
            <circle cx="${cx}" cy="${cy}" r="${r}" fill="#16a34a" stroke="#bbf7d0" stroke-width="5"/>
            <circle cx="${cx - 8}" cy="${cy - 14}" r="6" fill="#fff"/>
            <line x1="${cx - 8}" y1="${cy - 8}" x2="${cx - 8}" y2="${cy + 10}" stroke="#fff" stroke-width="4" stroke-linecap="round"/>
            <line x1="${cx - 18}" y1="${cy}" x2="${cx + 2}" y2="${cy - 4}" stroke="#fff" stroke-width="3.5" stroke-linecap="round"/>
            <line x1="${cx - 8}" y1="${cy + 10}" x2="${cx - 16}" y2="${cy + 22}" stroke="#fff" stroke-width="3.5" stroke-linecap="round"/>
            <line x1="${cx - 8}" y1="${cy + 10}" x2="${cx + 2}" y2="${cy + 20}" stroke="#fff" stroke-width="3.5" stroke-linecap="round"/>
            <circle cx="${cx + 15}" cy="${cy + 14}" r="7" fill="#fde047" stroke="#fff" stroke-width="1.5"/>
        `;
    }

    // =========================================================================
    // 2. V1: KHUNG CÂU SATZKLAMMER VỚI DÜRFEN / MÜSSEN
    // =========================================================================
    const V1_BASES = [
        {
            label: "spielen",
            baseDe: "Die Kinder spielen im Garten.",
            baseVi: "Bọn trẻ chơi trong vườn.",
            subj: "Die Kinder",
            mid: "im Garten",
            inf: "spielen",
            darfForm: "dürfen",
            darfDe: "Die Kinder dürfen im Garten spielen.",
            darfVi: "Bọn trẻ được phép chơi trong vườn.",
            mussForm: "müssen",
            mussDe: "Die Kinder müssen im Garten spielen.",
            mussVi: "Bọn trẻ phải chơi trong vườn."
        },
        {
            label: "einnehmen (ĐT tách!)",
            baseDe: "Ich nehme Medikamente ein.",
            baseVi: "Tôi uống thuốc.",
            subj: "Ich",
            mid: "Medikamente",
            inf: "einnehmen",
            darfForm: "darf",
            darfDe: "Ich darf Medikamente einnehmen.",
            darfVi: "Tôi được phép uống thuốc.",
            mussForm: "muss",
            mussDe: "Ich muss Medikamente einnehmen.",
            mussVi: "Tôi phải uống thuốc. (Động từ tách viết liền cuối câu!)"
        },
        {
            label: "rauchen (nicht dürfen)",
            baseDe: "Man raucht in der U-Bahn.",
            baseVi: "Người ta hút thuốc trên tàu điện ngầm.",
            subj: "Man",
            mid: "in der U-Bahn nicht",
            inf: "rauchen",
            darfForm: "darf",
            darfDe: "Man darf in der U-Bahn nicht rauchen.",
            darfVi: "Người ta không được phép hút thuốc trên tàu điện ngầm.",
            mussForm: "muss",
            mussDe: "Man muss vor der Tür rauchen.",
            mussVi: "Người ta phải hút thuốc ở ngoài cửa."
        },
        {
            label: "einkaufen (ĐT tách!)",
            baseDe: "Wir kaufen heute im Supermarkt ein.",
            baseVi: "Hôm nay chúng tôi đi mua sắm ở siêu thị.",
            subj: "Wir",
            mid: "heute im Supermarkt",
            inf: "einkaufen",
            darfForm: "dürfen",
            darfDe: "Wir dürfen heute im Supermarkt einkaufen.",
            darfVi: "Hôm nay chúng tôi được phép mua sắm ở siêu thị.",
            mussForm: "müssen",
            mussDe: "Wir müssen heute im Supermarkt einkaufen.",
            mussVi: "Hôm nay chúng tôi phải đi mua sắm ở siêu thị."
        }
    ];
    let v1Idx = 0;
    let v1Mode = "darf"; // base | darf | muss

    function renderV1() {
        const host = document.getElementById("on-tap-a1-b18-v1");
        if (!host) return;
        const it = V1_BASES[v1Idx];
        const curDe = v1Mode === "base" ? it.baseDe : (v1Mode === "darf" ? it.darfDe : it.mussDe);
        const curVi = v1Mode === "base" ? it.baseVi : (v1Mode === "darf" ? it.darfVi : it.mussVi);
        const modalWord = v1Mode === "darf" ? it.darfForm : it.mussForm;

        host.innerHTML = `
            <div class="p-4 rounded-2xl bg-slate-950 text-white border border-indigo-500/30 space-y-3">
                <div class="flex flex-wrap items-center justify-between gap-2">
                    <div>
                        <div class="text-xs font-black uppercase tracking-wider text-indigo-300">Sơ đồ V1: Khung câu Satzklammer với dürfen / müssen</div>
                        <div class="text-xs text-slate-300">Bấm thêm Modalverb để thấy động từ chính chuyển về cuối câu dạng nguyên mẫu</div>
                    </div>
                    <div class="flex items-center gap-1.5">
                        <button type="button" onclick="b18_v1Step(-1)" class="px-2.5 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs font-bold cursor-pointer">◀</button>
                        <span class="text-xs font-bold text-slate-300">${v1Idx + 1} / ${V1_BASES.length}</span>
                        <button type="button" onclick="b18_v1Step(1)" class="px-2.5 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs font-bold cursor-pointer">▶</button>
                        <button type="button" onclick="b18_speakGerman('${escAttr(curDe)}')" class="px-3 py-1 rounded-lg bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-bold cursor-pointer">🔊 Nghe</button>
                    </div>
                </div>
                <div class="flex flex-wrap gap-1.5">
                    ${V1_BASES.map((b, idx) => `<button type="button" onclick="b18_v1Select(${idx})" class="px-2.5 py-1 rounded-lg text-xs font-bold cursor-pointer ${v1Idx === idx ? "bg-amber-400 text-slate-950" : "bg-slate-800 text-slate-300"}">${b.label}</button>`).join("")}
                </div>
                <div class="flex flex-wrap gap-2">
                    <button type="button" onclick="b18_v1SetMode('base')" class="px-3 py-1.5 rounded-xl text-xs font-black cursor-pointer ${v1Mode === "base" ? "bg-slate-200 text-slate-900" : "bg-slate-800 text-slate-300"}">1. Câu gốc: „${it.baseDe}“</button>
                    <button type="button" onclick="b18_v1SetMode('darf')" class="px-3 py-1.5 rounded-xl text-xs font-black cursor-pointer ${v1Mode === "darf" ? "bg-emerald-500 text-slate-950" : "bg-slate-800 text-emerald-300"}">+ thêm dürfen</button>
                    <button type="button" onclick="b18_v1SetMode('muss')" class="px-3 py-1.5 rounded-xl text-xs font-black cursor-pointer ${v1Mode === "muss" ? "bg-amber-400 text-slate-950" : "bg-slate-800 text-amber-300"}">+ thêm müssen</button>
                </div>
                <svg viewBox="0 0 460 132" class="w-full max-w-xl mx-auto h-auto rounded-xl bg-slate-900 border border-slate-700">
                    ${v1Mode === "base" ? `
                        <rect x="24" y="42" width="110" height="44" rx="10" fill="#334155"/>
                        <text x="79" y="68" text-anchor="middle" fill="#fff" font-size="13" font-weight="bold">${it.subj}</text>
                        <rect x="148" y="42" width="120" height="44" rx="10" fill="#4f46e5"/>
                        <text x="208" y="62" text-anchor="middle" fill="#fff" font-size="12" font-weight="bold">Vị trí 2</text>
                        <text x="208" y="78" text-anchor="middle" fill="#fde047" font-size="11">${it.inf}</text>
                        <rect x="282" y="42" width="154" height="44" rx="10" fill="#1e293b"/>
                        <text x="359" y="68" text-anchor="middle" fill="#cbd5e1" font-size="12">${it.mid}</text>
                    ` : `
                        <rect x="16" y="48" width="90" height="44" rx="9" fill="#334155"/>
                        <text x="61" y="74" text-anchor="middle" fill="#fff" font-size="12" font-weight="bold">${it.subj}</text>
                        <rect x="114" y="44" width="96" height="52" rx="10" fill="${v1Mode === "darf" ? "#059669" : "#d97706"}" stroke="#fde047" stroke-width="2"/>
                        <text x="162" y="65" text-anchor="middle" fill="#fff" font-size="14" font-weight="900">${modalWord}</text>
                        <text x="162" y="83" text-anchor="middle" fill="#fef08a" font-size="10">Vị trí 2</text>
                        <rect x="218" y="48" width="118" height="44" rx="9" fill="#1e293b"/>
                        <text x="277" y="74" text-anchor="middle" fill="#cbd5e1" font-size="11">${it.mid}</text>
                        <rect x="344" y="44" width="102" height="52" rx="10" fill="#4f46e5" stroke="#a5b4fc" stroke-width="2"/>
                        <text x="395" y="65" text-anchor="middle" fill="#fff" font-size="13" font-weight="900">${it.inf}</text>
                        <text x="395" y="83" text-anchor="middle" fill="#c7d2fe" font-size="10">Infinitiv cuối</text>
                        <path d="M 162 40 Q 280 8 395 40" fill="none" stroke="#facc15" stroke-width="2.5" stroke-dasharray="5 3"/>
                        <polygon points="395,42 387,35 391,45" fill="#facc15"/>
                        <text x="278" y="20" text-anchor="middle" fill="#fde047" font-size="10" font-weight="bold">Satzklammer: đẩy Infinitiv xuống cuối câu!</text>
                    `}
                </svg>
                <div class="p-3 rounded-xl bg-slate-900 border border-slate-700 text-xs space-y-0.5">
                    <div class="font-bold text-amber-300">🇩🇪 „${curDe}“</div>
                    <div class="text-slate-300 italic">🇻🇳 ${curVi}</div>
                </div>
            </div>
        `;
    }
    function b18_v1Select(i) { v1Idx = i; renderV1(); }
    function b18_v1Step(d) { v1Idx = (v1Idx + d + V1_BASES.length) % V1_BASES.length; renderV1(); }
    function b18_v1SetMode(m) { v1Mode = m; renderV1(); }

    // =========================================================================
    // 3. V2: 4 ĐÈN TÍN HIỆU (dürfen / nicht dürfen / müssen / nicht müssen)
    // =========================================================================
    const V2_LIGHTS = [
        {
            key: "dürfen",
            badge: "ĐÈN XANH • CHO PHÉP",
            color: "#16a34a",
            bgCls: "bg-emerald-600 text-white",
            scene: "Làm xong bài tập → chơi máy tính",
            de: "Markus darf Computer spielen.",
            vi: "Markus được phép chơi máy tính.",
            note: "Có sự cho phép hoặc dùng để xin phép lịch sự (Darf ich...?)."
        },
        {
            key: "nicht dürfen",
            badge: "ĐÈN ĐỎ • CẤM ĐOÁN",
            color: "#dc2626",
            bgCls: "bg-rose-600 text-white",
            scene: "Nội quy trên tàu điện ngầm",
            de: "In der U-Bahn darf man nicht rauchen.",
            vi: "Trong tàu điện ngầm người ta không được phép hút thuốc.",
            note: "⚠️ Biển cấm / nội quy LUÔN dùng nicht dürfen (KHÔNG dùng nicht müssen!)."
        },
        {
            key: "müssen",
            badge: "ĐÈN VÀNG • BẮT BUỘC",
            color: "#d97706",
            bgCls: "bg-amber-500 text-slate-950",
            scene: "Đang bị ốm → uống thuốc",
            de: "Ich bin krank und muss Medikamente einnehmen.",
            vi: "Tôi bị ốm và phải uống thuốc.",
            note: "Nghĩa vụ hoặc sự cần thiết bắt buộc phải thực hiện."
        },
        {
            key: "nicht müssen",
            badge: "ĐÈN XÁM • KHÔNG CẦN PHẢI",
            color: "#64748b",
            bgCls: "bg-slate-600 text-white",
            scene: "Chủ nhật được nghỉ làm",
            de: "Am Sonntag muss ich nicht arbeiten.",
            vi: "Chủ nhật tôi không cần phải làm việc.",
            note: "Không bắt buộc (muốn làm hay nghỉ đều tùy ý, KHÔNG phải cấm!)."
        }
    ];
    let v2Idx = 1;

    function renderV2() {
        const host = document.getElementById("on-tap-a1-b18-v2");
        if (!host) return;
        const it = V2_LIGHTS[v2Idx];
        host.innerHTML = `
            <div class="p-4 rounded-2xl bg-slate-950 text-white border border-rose-500/30 space-y-3">
                <div class="flex flex-wrap items-center justify-between gap-2">
                    <div>
                        <div class="text-xs font-black uppercase tracking-wider text-rose-300">Sơ đồ V2: 4 đèn tín hiệu sắc thái Modalverb</div>
                        <div class="text-xs text-slate-300">${it.scene}</div>
                    </div>
                    <div class="flex items-center gap-1.5">
                        <button type="button" onclick="b18_v2Step(-1)" class="px-2.5 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs font-bold cursor-pointer">◀</button>
                        <span class="text-xs font-bold text-slate-300">${v2Idx + 1} / ${V2_LIGHTS.length}</span>
                        <button type="button" onclick="b18_v2Step(1)" class="px-2.5 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs font-bold cursor-pointer">▶</button>
                        <button type="button" onclick="b18_speakGerman('${escAttr(it.de)}')" class="px-3 py-1 rounded-lg bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-bold cursor-pointer">🔊 Nghe</button>
                    </div>
                </div>
                <div class="grid grid-cols-2 sm:grid-cols-4 gap-2">
                    ${V2_LIGHTS.map((x, idx) => `
                        <button type="button" onclick="b18_v2Select(${idx})" class="p-2.5 rounded-xl text-xs font-black cursor-pointer border transition ${v2Idx === idx ? x.bgCls + " border-white shadow-md" : "bg-slate-900 text-slate-300 border-slate-700 hover:bg-slate-800"}">
                            ${x.key}
                        </button>
                    `).join("")}
                </div>
                <svg viewBox="0 0 420 110" class="w-full max-w-lg mx-auto h-auto rounded-xl bg-slate-900 border border-slate-700">
                    <circle cx="62" cy="55" r="32" fill="${it.color}" stroke="#fff" stroke-width="3"/>
                    <text x="115" y="42" fill="#fde047" font-size="12" font-weight="900">${it.badge}</text>
                    <text x="115" y="64" fill="#fff" font-size="14" font-weight="bold">„${it.de}“</text>
                    <text x="115" y="84" fill="#cbd5e1" font-size="11">${it.vi}</text>
                </svg>
                <div class="p-2.5 rounded-xl bg-slate-900 border border-slate-700 text-xs text-amber-200 font-semibold">${it.note}</div>
            </div>
        `;
    }
    function b18_v2Select(i) { v2Idx = i; renderV2(); }
    function b18_v2Step(d) { v2Idx = (v2Idx + d + V2_LIGHTS.length) % V2_LIGHTS.length; renderV2(); }

    // =========================================================================
    // 4. V3: MÁY TẠO IMPERATIV 3 NGÔI (12 ĐỘNG TỪ THEO MỤC 8.2)
    // =========================================================================
    const V3_VERBS = [
        { v: "gehen", vi: "đi", du: "Geh!", ihr: "Geht!", sie: "Gehen Sie!", tag: "Quy tắc", spk: "Geh! Geht! Gehen Sie!" },
        { v: "nehmen", vi: "lấy, đi tàu/xe", du: "Nimm!", ihr: "Nehmt!", sie: "Nehmen Sie!", tag: "Đổi e → i ở du", spk: "Nimm! Nehmt! Nehmen Sie!" },
        { v: "kaufen", vi: "mua", du: "Kauf!", ihr: "Kauft!", sie: "Kaufen Sie!", tag: "Bỏ du & -st", spk: "Kauf! Kauft! Kaufen Sie!" },
        { v: "machen", vi: "làm", du: "Mach!", ihr: "Macht!", sie: "Machen Sie!", tag: "Bỏ du & -st", spk: "Mach! Macht! Machen Sie!" },
        { v: "aussteigen", vi: "xuống xe / tàu", du: "Steig aus!", ihr: "Steigt aus!", sie: "Steigen Sie aus!", tag: "Động từ tách", spk: "Steig aus! Steigt aus! Steigen Sie aus!" },
        { v: "waschen", vi: "rửa", du: "Wasch!", ihr: "Wascht!", sie: "Waschen Sie!", tag: "Bỏ Umlaut ä ở du", spk: "Wasch! Wascht! Waschen Sie!" },
        { v: "fragen", vi: "hỏi", du: "Frag!", ihr: "Fragt!", sie: "Fragen Sie!", tag: "Quy tắc", spk: "Frag! Fragt! Fragen Sie!" },
        { v: "anrufen", vi: "gọi điện", du: "Ruf an!", ihr: "Ruft an!", sie: "Rufen Sie an!", tag: "Động từ tách", spk: "Ruf an! Ruft an! Rufen Sie an!" },
        { v: "geben", vi: "đưa, cho", du: "Gib!", ihr: "Gebt!", sie: "Geben Sie!", tag: "Đổi e → i ở du", spk: "Gib! Gebt! Geben Sie!" },
        { v: "warten", vi: "chờ đợi", du: "Warte!", ihr: "Wartet!", sie: "Warten Sie!", tag: "Gốc -t thêm -e ở du", spk: "Warte! Wartet! Warten Sie!" },
        { v: "helfen", vi: "giúp đỡ", du: "Hilf!", ihr: "Helft!", sie: "Helfen Sie!", tag: "Đổi e → i ở du", spk: "Hilf! Helft! Helfen Sie!" },
        { v: "sein", vi: "hãy là", du: "Sei!", ihr: "Seid!", sie: "Seien Sie!", tag: "Ngoại lệ 3 ngôi", spk: "Sei! Seid! Seien Sie!" }
    ];
    let v3Idx = 1;

    function renderV3() {
        const host = document.getElementById("on-tap-a1-b18-v3");
        if (!host) return;
        const it = V3_VERBS[v3Idx];
        host.innerHTML = `
            <div class="p-4 rounded-2xl bg-slate-950 text-white border border-emerald-500/30 space-y-3">
                <div class="flex flex-wrap items-center justify-between gap-2">
                    <div>
                        <div class="text-xs font-black uppercase tracking-wider text-emerald-300">Sơ đồ V3: Máy tạo Imperativ 3 ngôi (du / ihr / Sie)</div>
                        <div class="text-xs text-slate-300">Động từ: <b>${it.v}</b> (${it.vi}) • ${it.tag}</div>
                    </div>
                    <div class="flex items-center gap-1.5">
                        <button type="button" onclick="b18_v3Step(-1)" class="px-2.5 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs font-bold cursor-pointer">◀</button>
                        <span class="text-xs font-bold text-slate-300">${v3Idx + 1} / ${V3_VERBS.length}</span>
                        <button type="button" onclick="b18_v3Step(1)" class="px-2.5 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs font-bold cursor-pointer">▶</button>
                        <button type="button" onclick="b18_speakGerman('${escAttr(it.spk)}')" class="px-3 py-1 rounded-lg bg-emerald-600 hover:bg-emerald-500 text-white text-xs font-bold cursor-pointer">🔊 Nghe 3 ngôi</button>
                    </div>
                </div>
                <div class="flex flex-wrap gap-1.5">
                    ${V3_VERBS.map((x, idx) => `<button type="button" onclick="b18_v3Select(${idx})" class="px-2.5 py-1 rounded-lg text-xs font-bold cursor-pointer ${v3Idx === idx ? "bg-emerald-400 text-slate-950" : "bg-slate-800 text-slate-300"}">${x.v}</button>`).join("")}
                </div>
                <svg viewBox="0 0 450 112" class="w-full max-w-xl mx-auto h-auto rounded-xl bg-slate-900 border border-slate-700">
                    <rect x="14" y="16" width="132" height="80" rx="12" fill="#7c2d12" stroke="#fb923c" stroke-width="2"/>
                    <text x="80" y="38" text-anchor="middle" fill="#fed7aa" font-size="11" font-weight="bold">1. Ngôi du (bạn)</text>
                    <text x="80" y="68" text-anchor="middle" fill="#fff" font-size="17" font-weight="900">${it.du}</text>
                    <rect x="159" y="16" width="132" height="80" rx="12" fill="#065f46" stroke="#34d399" stroke-width="2"/>
                    <text x="225" y="38" text-anchor="middle" fill="#a7f3d0" font-size="11" font-weight="bold">2. Ngôi ihr (các bạn)</text>
                    <text x="225" y="68" text-anchor="middle" fill="#fff" font-size="17" font-weight="900">${it.ihr}</text>
                    <rect x="304" y="16" width="132" height="80" rx="12" fill="#312e81" stroke="#818cf8" stroke-width="2"/>
                    <text x="370" y="38" text-anchor="middle" fill="#c7d2fe" font-size="11" font-weight="bold">3. Ngôi Sie (Ngài)</text>
                    <text x="370" y="68" text-anchor="middle" fill="#fff" font-size="15" font-weight="900">${it.sie}</text>
                </svg>
            </div>
        `;
    }
    function b18_v3Select(i) { v3Idx = i; renderV3(); }
    function b18_v3Step(d) { v3Idx = (v3Idx + d + V3_VERBS.length) % V3_VERBS.length; renderV3(); }

    // =========================================================================
    // 5. V4: CÂY QUYẾT ĐỊNH IMPERATIV NGÔI DU (4 NHÁNH)
    // =========================================================================
    const V4_BRANCHES = [
        { title: "Nhánh 1: Quy tắc chung", rule: "Bỏ du + bỏ -st", pair: "du machst → Mach!", ex: "Mach die Hausaufgaben!", vi: "Hãy làm bài tập về nhà đi!", col: "#f59e0b" },
        { title: "Nhánh 2: Đổi e → i / ie", rule: "GIỮ nguyên i / ie, bỏ -st", pair: "du gibst → Gib!", ex: "Gib mir bitte die Butter!", vi: "Làm ơn đưa cho tôi bơ với!", col: "#6366f1" },
        { title: "Nhánh 3: Đổi a → ä", rule: "BỎ Umlaut ä, quay về a", pair: "du fährst → Fahr!", ex: "Fahr bitte langsam!", vi: "Làm ơn lái xe chậm thôi nhé!", col: "#ef4444" },
        { title: "Nhánh 4: Gốc -d / -t / -n", rule: "THÊM đuôi -e để dễ đọc", pair: "du wartest → Warte!", ex: "Warte bitte auf mich!", vi: "Làm ơn đợi mình nhé!", col: "#10b981" }
    ];
    let v4Idx = 0;

    function renderV4() {
        const host = document.getElementById("on-tap-a1-b18-v4");
        if (!host) return;
        const it = V4_BRANCHES[v4Idx];
        host.innerHTML = `
            <div class="p-4 rounded-2xl bg-slate-950 text-white border border-amber-500/30 space-y-3">
                <div class="flex flex-wrap items-center justify-between gap-2">
                    <div>
                        <div class="text-xs font-black uppercase tracking-wider text-amber-300">Sơ đồ V4: Cây quyết định Imperativ ngôi du</div>
                        <div class="text-xs text-slate-300">${it.title} — ${it.rule}</div>
                    </div>
                    <div class="flex items-center gap-1.5">
                        <button type="button" onclick="b18_v4Step(-1)" class="px-2.5 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs font-bold cursor-pointer">◀</button>
                        <span class="text-xs font-bold text-slate-300">${v4Idx + 1} / ${V4_BRANCHES.length}</span>
                        <button type="button" onclick="b18_v4Step(1)" class="px-2.5 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs font-bold cursor-pointer">▶</button>
                        <button type="button" onclick="b18_speakGerman('${escAttr(it.ex)}')" class="px-3 py-1 rounded-lg bg-amber-500 hover:bg-amber-400 text-slate-950 text-xs font-bold cursor-pointer">🔊 Thử ví dụ</button>
                    </div>
                </div>
                <div class="grid grid-cols-2 sm:grid-cols-4 gap-1.5">
                    ${V4_BRANCHES.map((b, idx) => `<button type="button" onclick="b18_v4Select(${idx})" class="px-2.5 py-1.5 rounded-lg text-xs font-bold cursor-pointer ${v4Idx === idx ? "bg-amber-400 text-slate-950" : "bg-slate-800 text-slate-300"}">${b.pair}</button>`).join("")}
                </div>
                <svg viewBox="0 0 430 116" class="w-full max-w-xl mx-auto h-auto rounded-xl bg-slate-900 border border-slate-700">
                    <rect x="16" y="34" width="110" height="48" rx="10" fill="#334155"/>
                    <text x="71" y="55" text-anchor="middle" fill="#cbd5e1" font-size="11" font-weight="bold">Präsens ngôi du</text>
                    <text x="71" y="72" text-anchor="middle" fill="#fff" font-size="12" font-weight="900">kiểm tra gốc</text>
                    <line x1="126" y1="58" x2="176" y2="58" stroke="${it.col}" stroke-width="3"/>
                    <rect x="176" y="20" width="236" height="76" rx="12" fill="#1e293b" stroke="${it.col}" stroke-width="2.5"/>
                    <text x="294" y="42" text-anchor="middle" fill="#fde047" font-size="12" font-weight="900">${it.pair}</text>
                    <text x="294" y="64" text-anchor="middle" fill="#fff" font-size="14" font-weight="bold">„${it.ex}“</text>
                    <text x="294" y="83" text-anchor="middle" fill="#cbd5e1" font-size="11">${it.vi}</text>
                </svg>
            </div>
        `;
    }
    function b18_v4Select(i) { v4Idx = i; renderV4(); }
    function b18_v4Step(d) { v4Idx = (v4Idx + d + V4_BRANCHES.length) % V4_BRANCHES.length; renderV4(); }

    // =========================================================================
    // 6. V5: BẢNG 6 BIỂN BÁO CÔNG CỘNG TƯƠNG TÁC
    // =========================================================================
    const V5_SIGNS = [
        { type: "no_smoking", label: "Cấm hút thuốc", de: "Hier darf man nicht rauchen.", vi: "Ở đây người ta không được phép hút thuốc." },
        { type: "no_parking", label: "Cấm đỗ xe", de: "Hier darf man nicht parken.", vi: "Ở đây người ta không được phép đỗ xe." },
        { type: "no_photo", label: "Cấm chụp ảnh", de: "Hier darf man nicht fotografieren.", vi: "Ở đây người ta không được phép chụp ảnh." },
        { type: "no_phone", label: "Cấm gọi điện", de: "Hier darf man nicht telefonieren.", vi: "Ở đây người ta không được phép gọi điện thoại." },
        { type: "red_light", label: "Đèn đỏ phải dừng", de: "Bei Rot muss man an der Ampel warten.", vi: "Khi đèn đỏ người ta phải dừng chờ ở đèn giao thông." },
        { type: "play_allowed", label: "Được phép chơi", de: "Hier dürfen die Kinder spielen.", vi: "Ở đây bọn trẻ được phép vui chơi." }
    ];
    let v5Idx = 0;

    function renderV5() {
        const host = document.getElementById("on-tap-a1-b18-v5");
        if (!host) return;
        const it = V5_SIGNS[v5Idx];
        host.innerHTML = `
            <div class="p-4 rounded-2xl bg-slate-950 text-white border border-purple-500/30 space-y-3">
                <div class="flex flex-wrap items-center justify-between gap-2">
                    <div>
                        <div class="text-xs font-black uppercase tracking-wider text-purple-300">Sơ đồ V5: Bảng biển báo công cộng tương tác</div>
                        <div class="text-xs text-slate-300">Bấm vào từng biển báo để xem quy tắc Đức &amp; nghe phát âm</div>
                    </div>
                    <div class="flex items-center gap-1.5">
                        <button type="button" onclick="b18_v5Step(-1)" class="px-2.5 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs font-bold cursor-pointer">◀</button>
                        <span class="text-xs font-bold text-slate-300">${v5Idx + 1} / ${V5_SIGNS.length}</span>
                        <button type="button" onclick="b18_v5Step(1)" class="px-2.5 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs font-bold cursor-pointer">▶</button>
                        <button type="button" onclick="b18_speakGerman('${escAttr(it.de)}')" class="px-3 py-1 rounded-lg bg-purple-600 hover:bg-purple-500 text-white text-xs font-bold cursor-pointer">🔊 Nghe</button>
                    </div>
                </div>
                <div class="flex flex-wrap gap-1.5">
                    ${V5_SIGNS.map((s, idx) => `<button type="button" onclick="b18_v5Select(${idx})" class="px-2.5 py-1 rounded-lg text-xs font-bold cursor-pointer ${v5Idx === idx ? "bg-purple-400 text-slate-950" : "bg-slate-800 text-slate-300"}">${s.label}</button>`).join("")}
                </div>
                <svg viewBox="0 0 420 124" class="w-full max-w-lg mx-auto h-auto rounded-xl bg-slate-900 border border-slate-700">
                    ${drawSignIconSvg(it.type, 68, 62, 40)}
                    <text x="135" y="42" fill="#d8b4fe" font-size="12" font-weight="900">${it.label.toUpperCase()}</text>
                    <text x="135" y="66" fill="#fff" font-size="14" font-weight="bold">„${it.de}“</text>
                    <text x="135" y="88" fill="#cbd5e1" font-size="11">${it.vi}</text>
                </svg>
            </div>
        `;
    }
    function b18_v5Select(i) { v5Idx = i; renderV5(); }
    function b18_v5Step(d) { v5Idx = (v5Idx + d + V5_SIGNS.length) % V5_SIGNS.length; renderV5(); }

    // =========================================================================
    // 7. V6: PHÒNG KHÁM BÁC SĨ (TỔNG HỢP MODALVERB + IMPERATIV)
    // =========================================================================
    const V6_CASES = [
        {
            symptom: "1. Sốt cao (Fieber)",
            muss: "Sie müssen Medikamente einnehmen.",
            darfNicht: "Sie dürfen diese Woche nicht arbeiten.",
            imp: "Bleiben Sie bitte im Bett!",
            vi: "Ngài phải uống thuốc. Tuần này Ngài không được đi làm. Ngài hãy nằm nghỉ trên giường nhé!"
        },
        {
            symptom: "2. Đau đầu (Kopfschmerzen)",
            muss: "Sie müssen sich heute ausruhen.",
            darfNicht: "Sie dürfen nicht lange Computer spielen.",
            imp: "Trinken Sie viel Wasser und schlafen Sie früh!",
            vi: "Hôm nay Ngài phải nghỉ ngơi. Ngài không được chơi máy tính lâu. Hãy uống nhiều nước và ngủ sớm!"
        },
        {
            symptom: "3. Ho & Đau họng (Husten)",
            muss: "Sie müssen warmen Tee trinken.",
            darfNicht: "Sie dürfen kein kaltes Wasser trinken und nicht rauchen.",
            imp: "Nehmen Sie diesen Saft dreimal täglich ein!",
            vi: "Ngài phải uống trà ấm. Ngài không được uống nước lạnh và cấm hút thuốc. Hãy uống si-rô này ngày ba lần!"
        },
        {
            symptom: "4. Mệt mỏi (Müdigkeit)",
            muss: "Sie müssen früher ins Bett gehen.",
            darfNicht: "Sie dürfen abends keinen Kaffee trinken.",
            imp: "Gehen Sie jeden Tag im Park spazieren!",
            vi: "Ngài phải đi ngủ sớm hơn. Buổi tối Ngài không được uống cà phê. Hãy đi dạo trong công viên mỗi ngày!"
        }
    ];
    let v6Idx = 0;

    function renderV6() {
        const host = document.getElementById("on-tap-a1-b18-v6");
        if (!host) return;
        const it = V6_CASES[v6Idx];
        const fullSpk = `${it.muss} ${it.darfNicht} ${it.imp}`;
        host.innerHTML = `
            <div class="p-4 rounded-2xl bg-slate-950 text-white border border-teal-500/30 space-y-3">
                <div class="flex flex-wrap items-center justify-between gap-2">
                    <div>
                        <div class="text-xs font-black uppercase tracking-wider text-teal-300">Sơ đồ V6: Phòng khám bác sĩ (Modalverb + Imperativ)</div>
                        <div class="text-xs text-slate-300">${it.symptom}</div>
                    </div>
                    <div class="flex items-center gap-1.5">
                        <button type="button" onclick="b18_v6Step(-1)" class="px-2.5 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs font-bold cursor-pointer">◀</button>
                        <span class="text-xs font-bold text-slate-300">${v6Idx + 1} / ${V6_CASES.length}</span>
                        <button type="button" onclick="b18_v6Step(1)" class="px-2.5 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs font-bold cursor-pointer">▶</button>
                        <button type="button" onclick="b18_speakGerman('${escAttr(fullSpk)}')" class="px-3 py-1 rounded-lg bg-teal-600 hover:bg-teal-500 text-white text-xs font-bold cursor-pointer">🔊 Nghe bác sĩ dặn</button>
                    </div>
                </div>
                <div class="flex flex-wrap gap-1.5">
                    ${V6_CASES.map((c, idx) => `<button type="button" onclick="b18_v6Select(${idx})" class="px-2.5 py-1 rounded-lg text-xs font-bold cursor-pointer ${v6Idx === idx ? "bg-teal-400 text-slate-950" : "bg-slate-800 text-slate-300"}">${c.symptom}</button>`).join("")}
                </div>
                <svg viewBox="0 0 450 128" class="w-full max-w-xl mx-auto h-auto rounded-xl bg-slate-900 border border-slate-700">
                    <rect x="16" y="24" width="64" height="80" rx="12" fill="#0f766e"/>
                    <rect x="42" y="42" width="12" height="44" rx="2" fill="#fff"/>
                    <rect x="26" y="58" width="44" height="12" rx="2" fill="#fff"/>
                    <text x="96" y="40" fill="#fde047" font-size="12" font-weight="bold">⚡ müssen: ${it.muss}</text>
                    <text x="96" y="66" fill="#fda4af" font-size="12" font-weight="bold">🚫 nicht dürfen: ${it.darfNicht}</text>
                    <text x="96" y="92" fill="#6ee7b7" font-size="12" font-weight="bold">📢 Imperativ: ${it.imp}</text>
                </svg>
                <div class="p-2.5 rounded-xl bg-slate-900 border border-slate-700 text-xs text-slate-300 italic">🇻🇳 ${it.vi}</div>
            </div>
        `;
    }
    function b18_v6Select(i) { v6Idx = i; renderV6(); }
    function b18_v6Step(d) { v6Idx = (v6Idx + d + V6_CASES.length) % V6_CASES.length; renderV6(); }

    function b18_initReviewSvgDiagrams() {
        renderV1();
        renderV2();
        renderV3();
        renderV4();
        renderV5();
        renderV6();
    }

    // =========================================================================
    // 8. THẺ BIỂN BÁO SVG CHO BÀI TẬP 137–142 (nhin_bien_bao_chon_cau)
    // =========================================================================
    function renderB18SignSvg(ex, extra) {
        const signType = (extra && extra.sign_type) || "no_smoking";
        const labels = {
            no_smoking: "RAUCHVERBOT • CẤM HÚT THUỐC",
            no_photo: "FOTOVERBOT • CẤM CHỤP ẢNH",
            no_phone: "HANDYVERBOT • CẤM GỌI ĐIỆN",
            no_parking: "PARKVERBOT • CẤM ĐỖ XE",
            red_light: "ROTE AMPEL • ĐÈN ĐỎ DỪNG LẠI",
            play_allowed: "SPIELPLATZ • ĐƯỢC PHÉP VUI CHƠI",
            exit_way: "AUSGANG • LỐI RA",
            quiet_zone: "BITTE RUHE • GIỮ YÊN TĨNH"
        };
        const title = (extra && extra.sign_caption) || labels[signType] || "SCHILD • BIỂN BÁO";
        return `
            <div class="my-3 p-3 rounded-2xl bg-slate-900 border border-indigo-400/40 shadow-sm">
                <svg viewBox="0 0 340 116" class="w-full max-w-md mx-auto h-auto rounded-xl bg-slate-950">
                    ${drawSignIconSvg(signType, 70, 58, 40)}
                    <text x="215" y="52" text-anchor="middle" fill="#fde047" font-size="11" font-weight="900">${title}</text>
                    <text x="215" y="74" text-anchor="middle" fill="#cbd5e1" font-size="10">Chọn câu tiếng Đức khớp với biển báo</text>
                </svg>
            </div>
        `;
    }

    // =========================================================================
    // 9. JS RANDOM ENGINE (b18_generateRandomSet / b18_generateSingleQuestion)
    // =========================================================================
    const DIST_B18 = [
        ["trac_nghiem", 16], ["dien_khuyet", 16], ["dich_nghia_vd", 6], ["dich_nghia_dv", 6],
        ["noi_o", 8], ["dien_tao_cau", 10], ["nghe_dien", 10], ["dich_cau_vd", 8],
        ["dich_cau_dv", 8], ["sap_xep_cau", 10], ["phan_loai_giong", 4], ["tim_loi_sai", 10],
        ["dung_sai", 6], ["hoi_thoai_sap_xep", 4], ["phan_loai_modal_ngu_canh", 6], ["chuyen_doi_imperativ", 8],
        ["nhin_bien_bao_chon_cau", 6], ["viet_lai_cau_modal_imperativ", 8]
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

    const IMP_MEANINGS = {
        gehen: "đi", nehmen: "lấy, đi tàu/xe", kaufen: "mua", machen: "làm", fragen: "hỏi",
        waschen: "rửa", geben: "đưa, cho", helfen: "giúp đỡ", warten: "chờ đợi", "öffnen": "mở ra",
        fahren: "lái xe", schlafen: "ngủ", lesen: "đọc", vergessen: "quên", sein: "hãy là"
    };

    function b18_generateRandomSet(baseExercises, customSeed) {
        const seed = customSeed || Math.floor(Date.now() % 1000000) + 19;
        const rng = makeRng(seed);
        const byType = {};
        (baseExercises || []).forEach(ex => {
            if (!ex || !ex.exercise_type) return;
            if (!byType[ex.exercise_type]) byType[ex.exercise_type] = [];
            byType[ex.exercise_type].push(ex);
        });

        const impVerbs = shuffleWith(rng, Object.keys(IMPERATIV_TABLE));
        const questions = [];
        let qNum = 1;
        DIST_B18.forEach(([exType, need]) => {
            const pool = shuffleWith(rng, byType[exType] || []);
            for (let slot = 0; slot < need; slot++) {
                let qObj = null;
                if (exType === "chuyen_doi_imperativ") {
                    const v = impVerbs[slot % impVerbs.length];
                    const [duF, ihrF, sieF] = IMPERATIV_TABLE[v];
                    const mVi = IMP_MEANINGS[v] || v;
                    const ans = `${duF} / ${ihrF} / ${sieF}`;
                    const duAcc = [duF, `${duF}!`];
                    if (["kaufen", "machen", "fragen"].includes(v)) duAcc.push(`${duF}e`, `${duF}e!`);
                    qObj = {
                        id: qNum,
                        lesson_id: 32,
                        exercise_type: "chuyen_doi_imperativ",
                        question: `Câu ${qNum}: Chia Imperativ của **${v}** (${mVi}) cho \`[1] du\`, \`[2] ihr\`, \`[3] Sie\`.`,
                        options: null,
                        correct_answer: ans,
                        explanation: `Imperativ 3 ngôi của \`${v}\`: \`du\` → **${duF}**, \`ihr\` → **${ihrF}**, \`Sie\` → **${sieF}** (đáp án: **${ans}**).`,
                        exp_reward: 15,
                        extra_data: {
                            infinitive: v,
                            meaning_vi: mVi,
                            du_accepted: duAcc,
                            ihr_accepted: [ihrF, `${ihrF}!`],
                            sie_accepted: [sieF, `${sieF}!`],
                            translation: `Hãy ${mVi}! (du / ihr / Sie)`,
                            audio_text: `${duF}! ${ihrF}! ${sieF}!`,
                            accepted_answers: [ans, `[1] ${duF}; [2] ${ihrF}; [3] ${sieF}`]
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

    function b18_generateSingleQuestion(exType, index, baseExercises) {
        const res = b18_generateRandomSet(baseExercises || [], Date.now() + index * 43);
        const match = (res.questions || []).find(q => q.exercise_type === exType);
        if (match) {
            match.id = index + 1;
            match.question = String(match.question || "").replace(/^Câu\s+\d+\s*:\s*/i, `Câu ${index + 1}: `);
            return match;
        }
        return null;
    }

    global.B18_MODAL_TABLE = MODAL_TABLE;
    global.B18_IMPERATIV_TABLE = IMPERATIV_TABLE;
    global.b18_speakGerman = b18_speakGerman;
    global.b18_v1Select = b18_v1Select;
    global.b18_v1Step = b18_v1Step;
    global.b18_v1SetMode = b18_v1SetMode;
    global.b18_v2Select = b18_v2Select;
    global.b18_v2Step = b18_v2Step;
    global.b18_v3Select = b18_v3Select;
    global.b18_v3Step = b18_v3Step;
    global.b18_v4Select = b18_v4Select;
    global.b18_v4Step = b18_v4Step;
    global.b18_v5Select = b18_v5Select;
    global.b18_v5Step = b18_v5Step;
    global.b18_v6Select = b18_v6Select;
    global.b18_v6Step = b18_v6Step;
    global.b18_initReviewSvgDiagrams = b18_initReviewSvgDiagrams;
    global.renderB18SignSvg = renderB18SignSvg;
    global.b18_generateRandomSet = b18_generateRandomSet;
    global.b18_generateSingleQuestion = b18_generateSingleQuestion;
})(typeof window !== "undefined" ? window : globalThis);
