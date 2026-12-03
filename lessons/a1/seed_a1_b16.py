# -*- coding: utf-8 -*-
"""
Nạp dữ liệu hoàn chỉnh cho Bài 16 (A1): Ôn tập A1 (§8 + §9)
Wegbeschreibung · Modalverben (wollen, müssen, können) · Perfekt (haben / sein & Partizip II)
- 6 học phần lý thuyết chuẩn hóa theo mục 0.4 + 5 container SVG (V1-V5) + 0 link YouTube
- 40 thẻ danh từ (2 chủ đề × 20 thẻ) theo mục 1.2
- ĐÚNG 150 bài tập cố định độc nhất theo 18 dạng (16,16,6,6,8,10,10,8,8,10,4,10,6,4,8,8,6,6)
"""
from __future__ import annotations

import json
import os
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from database import get_connection
from lessons.a1.b16_engine import (
    VOCABS_40,
    MODAL_CONJ,
    HABEN_PRES,
    SEIN_PRES,
    THEORY_DIALOGUE_B16,
)


def _ex(
    q_num: int,
    ex_type: str,
    prompt: str,
    options: list[str] | None,
    ans: str,
    exp: str,
    extra: dict,
    xp: int = 15,
) -> tuple:
    opts_json = json.dumps(options, ensure_ascii=False) if options else None
    extra_json = json.dumps(extra, ensure_ascii=False)
    return (ex_type, f"Câu {q_num}: {prompt}", opts_json, ans, exp, xp, extra_json)


def _btn(text_to_speak: str, label: str = "🔊") -> str:
    safe = str(text_to_speak).replace("'", "\\'")
    return (
        f'<button type="button" onclick="b16_speakGerman(\'{safe}\')" '
        f'class="inline-flex items-center gap-1 px-2 py-0.5 rounded-md bg-indigo-50 hover:bg-indigo-100 '
        f'text-indigo-700 border border-indigo-200 text-xs font-bold cursor-pointer align-middle" '
        f'title="Nghe phát âm tiếng Đức">{label}</button>'
    )


def build_grammar_html() -> str:
    # Bảng 1.1: Hỏi đường lịch sự
    rows_ask = ""
    for de, vi, note in [
        ("Entschuldigung, wo ist der Bahnhof?", "Xin lỗi, nhà ga ở đâu ạ?", "Dùng <code>wo ist</code> + Nominativ (<code>der/die/das</code>)."),
        ("Hallo, ich suche das Hotel Zentral.", "Chào bạn, tôi đang tìm khách sạn Zentral.", "Dùng <code>suchen</code> + Akkusativ."),
        ("Wie komme ich zum Kino?", "Tôi đi đến rạp chiếu phim bằng cách nào?", "<code>zu + dem = zum</code> (m/n); <code>zu + der = zur</code> (f)."),
    ]:
        rows_ask += (
            f'<tr class="border-b border-slate-100">'
            f'<td class="p-2 font-semibold text-slate-900">„{de}“ {_btn(de)}</td>'
            f'<td class="p-2 text-slate-700">{vi}</td>'
            f'<td class="p-2 text-xs text-slate-600">{note}</td>'
            f"</tr>"
        )

    # Bảng 1.3: 4 đoạn chỉ đường
    rows_dirs = ""
    dirs_data = [
        (1, "das Kino",
         "Zuerst gehen Sie geradeaus, an der Kreuzung rechts. Dann gehen Sie über die Brücke. Gehen Sie geradeaus. Da ist der Park. Da gehen Sie links. Danach gehen Sie die zweite Straße rechts. Da sehen Sie das Kino.",
         "Đầu tiên ngài đi thẳng, đến ngã tư rẽ phải. Sau đó ngài đi qua cầu. Ngài đi thẳng tiếp. Kia là công viên. Ở đó ngài rẽ trái. Tiếp theo ngài rẽ vào con đường thứ hai bên phải. Ngài sẽ thấy rạp chiếu phim."),
        (2, "der Bahnhof",
         "Gehen Sie rechts und dann links. Da ist der Bahnhof.",
         "Ngài rẽ phải rồi rẽ trái. Kia là nhà ga."),
        (3, "das Hotel „Zentral“",
         "Das ist ganz einfach. Gehen Sie hier geradeaus. Da ist der Park. Da gehen Sie links und dann gleich wieder rechts.",
         "Rất đơn giản. Ngài đi thẳng ở đây. Kia là công viên. Ở đó ngài rẽ trái rồi ngay lập tức rẽ phải lại."),
        (4, "der Fischmarkt",
         "Der Fischmarkt? Hier gleich links und dann die Straße geradeaus. Dann rechts und wieder geradeaus, dann rechts und Sie sind da.",
         "Chợ cá à? Ngay đây rẽ trái rồi đi thẳng con đường. Sau đó rẽ phải và đi thẳng tiếp, rồi rẽ phải nữa là ngài đến nơi."),
    ]
    for idx, dest, de, vi in dirs_data:
        spk = de.replace("„", "").replace("“", "")
        rows_dirs += (
            f'<tr class="border-b border-slate-100">'
            f'<td class="p-2 text-center font-bold">{idx}</td>'
            f'<td class="p-2 font-bold text-indigo-800">{dest}</td>'
            f'<td class="p-2 text-slate-800">„{de}“ {_btn(spk)}</td>'
            f'<td class="p-2 text-slate-600 text-xs">{vi}</td>'
            f"</tr>"
        )

    # Bảng 2.2: Modalverben 6 ngôi
    modal_rows = ""
    for pron_disp, key in [("ich", "ich"), ("du", "du"), ("er / sie / es", "er"), ("wir", "wir"), ("ihr", "ihr"), ("sie / Sie", "sie")]:
        w_f = MODAL_CONJ["wollen"][key]
        k_f = MODAL_CONJ["können"][key]
        m_f = MODAL_CONJ["müssen"][key]
        hi = "bg-amber-50/70" if key in ("ich", "du", "er") else ("bg-emerald-50/60" if key == "ihr" else "")
        m_disp = f'<span class="text-rose-700 font-black underline">{m_f}</span>' if key == "ihr" else f"<b>{m_f}</b>"
        modal_rows += (
            f'<tr class="border-b border-slate-100 {hi}">'
            f'<td class="p-2 font-bold text-slate-900">{pron_disp}</td>'
            f'<td class="p-2 font-bold text-indigo-900">{w_f} {_btn(w_f)}</td>'
            f'<td class="p-2 font-bold text-indigo-900">{k_f} {_btn(k_f)}</td>'
            f'<td class="p-2 text-indigo-900">{m_disp} {_btn(m_f)}</td>'
            f"</tr>"
        )

    # Bảng 2.4: 7 câu Modalverben
    modal_7_rows = ""
    for idx, de, spk, vi, note in [
        (1, "Morgen habe ich einen Test. Ich <b>muss</b> jetzt lernen.", "Morgen habe ich einen Test. Ich muss jetzt lernen.", "Ngày mai tôi có bài kiểm tra. Giờ tôi phải học.", "Có bài kiểm tra → nghĩa vụ → <b>muss</b>."),
        (2, "<b>Kannst</b> du mich bitte heute Abend abholen? Mein Auto ist kaputt.", "Kannst du mich bitte heute Abend abholen? Mein Auto ist kaputt.", "Tối nay bạn đón tôi được không? Xe tôi hỏng rồi.", "Nhờ vả lịch sự (<code>du</code>) → <b>Kannst</b>."),
        (3, "Tam <b>will</b> das Konzert von My Tam sehen, aber ein Ticket kostet 90 Euro. Das ist leider zu teuer für sie.", "Tam will das Konzert von My Tam sehen, aber ein Ticket kostet neunzig Euro. Das ist leider zu teuer für sie.", "Tâm muốn xem hòa nhạc của Mỹ Tâm, nhưng vé tận 90 euro. Tiếc là quá đắt với cô ấy.", "Mong muốn của Tâm (<code>sie</code>) → <b>will</b>."),
        (4, "Ich verstehe das nicht. <b>Können</b> Sie das bitte wiederholen?", "Ich verstehe das nicht. Können Sie das bitte wiederholen?", "Tôi không hiểu. Ngài có thể nhắc lại không?", "Nhờ vả lịch sự (<code>Sie</code>) → <b>Können</b>."),
        (5, "Meine Schwester <b>will / muss</b> Deutsch lernen. Sie <b>will</b> in Deutschland studieren.", "Meine Schwester will Deutsch lernen. Sie will in Deutschland studieren.", "Em gái tôi muốn/phải học tiếng Đức. Nó muốn du học Đức.", "Học tiếng Đức vừa là ý muốn vừa là điều kiện bắt buộc để du học."),
        (6, "Ich schaffe das nicht allein. <b>Kannst</b> du mir helfen?", "Ich schaffe das nicht allein. Kannst du mir helfen?", "Tôi không làm nổi một mình. Bạn giúp tôi được không?", "Hỏi khả năng / nhờ giúp (<code>du</code>) → <b>Kannst</b>."),
        (7, "Ich <b>muss</b> heute Reis kochen. Meine Mutter ist krank.", "Ich muss heute Reis kochen. Meine Mutter ist krank.", "Hôm nay tôi phải nấu cơm. Mẹ tôi bị ốm.", "Mẹ ốm nên bắt buộc phải nấu → <b>muss</b>."),
    ]:
        modal_7_rows += (
            f'<tr class="border-b border-slate-100">'
            f'<td class="p-2 text-center font-bold">{idx}</td>'
            f'<td class="p-2 font-semibold text-slate-900">„{de}“ {_btn(spk)}</td>'
            f'<td class="p-2 text-slate-700 text-xs">{vi}</td>'
            f'<td class="p-2 text-slate-600 text-xs">{note}</td>'
            f"</tr>"
        )

    # Bảng 3.2: haben / sein
    hs_rows = ""
    for pron_disp, key in [("ich", "ich"), ("du", "du"), ("er / sie / es", "er"), ("wir", "wir"), ("ihr", "ihr"), ("sie / Sie", "sie")]:
        h_f = HABEN_PRES[key]
        s_f = SEIN_PRES[key]
        hs_rows += (
            f'<tr class="border-b border-slate-100">'
            f'<td class="p-2 font-bold text-slate-900">{pron_disp}</td>'
            f'<td class="p-2 font-bold text-indigo-900">{h_f} {_btn(h_f)}</td>'
            f'<td class="p-2 font-bold text-emerald-900">{s_f} {_btn(s_f)}</td>'
            f"</tr>"
        )

    # Bảng 3.4: 10 câu Haben oder Sein (có chuẩn hóa Jan und Jenny mục 0.4)
    hs_10_rows = ""
    for idx, de, spk, inf, aux, vi, reason in [
        (1, "Ich <b>bin</b> ins Kino gegangen.", "Ich bin ins Kino gegangen.", "gehen", "sein", "Tôi đã đi xem phim.", "Chuyển động (đi tới rạp)."),
        (2, "Herr Meier <b>hat</b> Kuchen gegessen.", "Herr Meier hat Kuchen gegessen.", "essen", "haben", "Ông Meier đã ăn bánh ngọt.", "Có tân ngữ (Kuchen), không chuyển động."),
        (3, "<b>Hast</b> du Musik gehört?", "Hast du Musik gehört?", "hören", "haben", "Bạn đã nghe nhạc chưa?", "Không chuyển động."),
        (4, "Sie <b>hat</b> die Brille gefunden.", "Sie hat die Brille gefunden.", "finden", "haben", "Cô ấy đã tìm thấy cặp kính.", "Có tân ngữ (die Brille)."),
        (5, "Wir <b>haben</b> mit Julia gesprochen.", "Wir haben mit Julia gesprochen.", "sprechen", "haben", "Chúng tôi đã nói chuyện với Julia.", "Không chuyển động."),
        (6, "<b>Seid</b> ihr nach Italien gefahren?", "Seid ihr nach Italien gefahren?", "fahren", "sein", "Các bạn đã đi Ý phải không?", "Chuyển động (đi sang Ý)."),
        (7, "Das Mädchen <b>hat</b> das Buch gelesen.", "Das Mädchen hat das Buch gelesen.", "lesen", "haben", "Cô bé đã đọc quyển sách.", "Có tân ngữ (das Buch)."),
        (8, "<b>Haben</b> Sie gut geschlafen?", "Haben Sie gut geschlafen?", "schlafen", "haben", "Ngài có ngủ ngon không?", "Trạng thái tĩnh (đang ngủ, không đổi trạng thái)."),
        (9, "Jan und Jenny <b>sind</b> zur Schule gelaufen.", "Jan und Jenny sind zur Schule gelaufen.", "laufen", "sein", "Jan và Jenny đã chạy đến trường.", "Chuyển động (chạy tới trường)."),
        (10, "<b>Hast</b> du dem Lehrer den Test gegeben?", "Hast du dem Lehrer den Test gegeben?", "geben", "haben", "Bạn đã nộp bài kiểm tra cho thầy giáo chưa?", "Không chuyển động."),
    ]:
        badge = '<span class="px-2 py-0.5 rounded bg-emerald-100 text-emerald-800 font-black text-xs">sein</span>' if aux == "sein" else '<span class="px-2 py-0.5 rounded bg-indigo-100 text-indigo-800 font-black text-xs">haben</span>'
        hs_10_rows += (
            f'<tr class="border-b border-slate-100">'
            f'<td class="p-2 text-center font-bold">{idx}</td>'
            f'<td class="p-2 font-semibold text-slate-900">„{de}“ {_btn(spk)}<div class="text-[11px] text-slate-500 italic">{vi}</div></td>'
            f'<td class="p-2 font-mono text-xs">{inf}</td>'
            f'<td class="p-2 text-center">{badge}</td>'
            f'<td class="p-2 text-xs text-slate-600">{reason}</td>'
            f"</tr>"
        )

    # Bảng 4.2: 6 câu chia Partizip II
    pii_6_rows = ""
    for idx, de, spk, inf, pii, vi, rule in [
        (1, "Julia hat eine Prüfung <b>gemacht</b>.", "Julia hat eine Prüfung gemacht.", "machen", "gemacht", "Julia đã làm một bài kiểm tra.", "Quy tắc: <code>ge + mach + t</code>."),
        (2, "Ich habe bei einer Bank <b>gearbeitet</b>.", "Ich habe bei einer Bank gearbeitet.", "arbeiten", "gearbeitet", "Tôi đã làm việc tại một ngân hàng.", "Gốc <code>arbeit-</code> tận cùng <code>-t</code> → thêm <code>-et</code> (tránh viết sai <i>gearbeitt</i>)."),
        (3, "Frau Müller, haben Sie schon die Blumen <b>fotografiert</b>?", "Frau Müller, haben Sie schon die Blumen fotografiert?", "fotografieren", "fotografiert", "Bà Müller, bà đã chụp ảnh những bông hoa chưa?", "Đuôi <code>-ieren</code> → <b>không</b> thêm <code>ge-</code> (tránh viết sai <i>gefotografiert</i>)."),
        (4, "Wir sind nach Hamburg <b>gefahren</b>.", "Wir sind nach Hamburg gefahren.", "fahren", "gefahren", "Chúng tôi đã đi đến Hamburg.", "Bất quy tắc (đuôi <code>-en</code>), đi với <code>sein</code>."),
        (5, "Hannes hat Englisch <b>gelernt</b>.", "Hannes hat Englisch gelernt.", "lernen", "gelernt", "Hannes đã học tiếng Anh.", "Quy tắc: <code>ge + lern + t</code>."),
        (6, "Wann bist du nach Deutschland <b>gekommen</b>?", "Wann bist du nach Deutschland gekommen?", "kommen", "gekommen", "Bạn đã đến Đức khi nào?", "Bất quy tắc (đuôi <code>-en</code>), đi với <code>sein</code>."),
    ]:
        pii_6_rows += (
            f'<tr class="border-b border-slate-100">'
            f'<td class="p-2 text-center font-bold">{idx}</td>'
            f'<td class="p-2 font-semibold text-slate-900">„{de}“ {_btn(spk)}<div class="text-[11px] text-slate-500 italic">{vi}</div></td>'
            f'<td class="p-2 font-mono text-xs">{inf}</td>'
            f'<td class="p-2 font-black text-indigo-800">{pii} {_btn(pii)}</td>'
            f'<td class="p-2 text-xs text-slate-600">{rule}</td>'
            f"</tr>"
        )

    # Bảng 5.2: Hội thoại
    dlg_rows = ""
    full_dlg_spk = " ".join(spk for _, _, _, spk in THEORY_DIALOGUE_B16)
    for idx, (spkr, de, vi, spk) in enumerate(THEORY_DIALOGUE_B16, start=1):
        dlg_rows += (
            f'<div class="p-3 rounded-xl bg-white border border-slate-200 flex items-start justify-between gap-2">'
            f'<div><span class="font-black text-indigo-800">{idx}. {spkr}:</span> <span class="font-semibold text-slate-900">„{de}“</span>'
            f'<div class="text-xs text-slate-500 italic mt-0.5">{vi}</div></div>'
            f'{_btn(spk)}'
            f'</div>'
        )

    hamburg_de = "Am Samstag sind meine Schwester und ich nach Hamburg gefahren. Zuerst haben wir das Hotel gesucht. Ein Mann hat uns geholfen: ‚Gehen Sie hier geradeaus und über die Brücke. An der Kreuzung gehen Sie links. Da ist das Hotel.‘ Am Nachmittag haben wir den Fischmarkt besucht und viele Fotos gemacht. Meine Schwester hat die Blumen im Park fotografiert. Am Abend wollten wir ins Kino gehen, aber wir waren sehr müde. Wir mussten früh schlafen."
    hamburg_vi = "Thứ Bảy chị gái tôi và tôi đã đi đến Hamburg. Đầu tiên chúng tôi tìm khách sạn. Một người đàn ông đã giúp chúng tôi: ‚Ngài đi thẳng ở đây và qua cây cầu. Ở ngã tư ngài rẽ trái. Kia là khách sạn.‘ Buổi chiều chúng tôi đã thăm chợ cá và chụp nhiều ảnh. Chị gái tôi đã chụp ảnh những bông hoa trong công viên. Buổi tối chúng tôi muốn đi xem phim, nhưng chúng tôi rất mệt. Chúng tôi đã phải đi ngủ sớm."

    return f"""
    <div class="space-y-8 text-slate-700 leading-relaxed font-sans">
        <!-- BANNER TỔNG QUAN BÀI 16 DEUTSCHMEISTER -->
        <div class="p-6 rounded-3xl bg-gradient-to-br from-slate-900 via-indigo-950 to-slate-900 text-white shadow-xl border border-indigo-500/30">
            <div class="inline-block px-3 py-1 rounded-full bg-amber-400/20 text-amber-300 border border-amber-400/30 text-xs font-black tracking-wider mb-3">
                ÔN TẬP A1 · WEGBESCHREIBUNG · MODALVERBEN · PERFEKT (BÀI 16)
            </div>
            <h2 class="text-2xl sm:text-3xl font-black tracking-tight mb-2">
                Bài 16: Ôn tập A1 — Wegbeschreibung, Modalverben (wollen, müssen, können) &amp; Perfekt (haben / sein)
            </h2>
            <p class="text-slate-300 text-sm sm:text-base max-w-3xl mb-4">
                Tổng ôn toàn bộ §8 + §9 giáo trình A1: hỏi và chỉ đường trong thành phố, cấu trúc khung câu với động từ khuyết thiếu (<code>wollen, müssen, können</code>), phân biệt trợ động từ <code>haben / sein</code> và thành lập <code>Partizip II</code> chuẩn xác.
            </p>
            <div class="flex flex-wrap gap-2 text-xs font-bold">
                <span class="px-3 py-1.5 rounded-xl bg-white/10 border border-white/15">🗺️ Wegbeschreibung</span>
                <span class="px-3 py-1.5 rounded-xl bg-white/10 border border-white/15">⚡ Modalverben</span>
                <span class="px-3 py-1.5 rounded-xl bg-white/10 border border-white/15">⏳ Perfekt</span>
            </div>
        </div>

        <!-- HỌC PHẦN 1: WEGBESCHREIBUNG -->
        <section class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-5">
            <div class="flex items-center gap-3">
                <span class="w-9 h-9 rounded-2xl bg-indigo-600 text-white font-black flex items-center justify-center shrink-0">1</span>
                <h3 class="text-xl font-black text-slate-900">Học phần 1: Chỉ đường (Wegbeschreibung)</h3>
            </div>

            <div class="space-y-3">
                <h4 class="font-black text-indigo-900 text-sm uppercase tracking-wide">1.1. Hỏi đường lịch sự</h4>
                <div class="overflow-x-auto rounded-2xl border border-slate-200">
                    <table class="w-full text-sm text-left">
                        <thead class="bg-slate-50 text-xs uppercase font-black text-slate-600">
                            <tr><th class="p-2">Câu hỏi (🔊)</th><th class="p-2">Dịch</th><th class="p-2">Ghi chú</th></tr>
                        </thead>
                        <tbody>{rows_ask}</tbody>
                    </table>
                </div>
            </div>

            <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-sm">
                <div class="p-4 rounded-2xl bg-indigo-50/70 border border-indigo-200 space-y-2">
                    <div class="font-black text-indigo-900">1.2. Hướng &amp; Từ nối trình tự</div>
                    <ul class="space-y-1.5 text-xs sm:text-sm">
                        <li><b>3 hướng cơ bản:</b> <code>links</code> (trái), <code>rechts</code> (phải), <code>geradeaus</code> (đi thẳng) {_btn("links, rechts, geradeaus")}</li>
                        <li><b>Zuerst</b> (Đầu tiên): <i>„Zuerst gehen Sie geradeaus.“</i> {_btn("Zuerst gehen Sie geradeaus.")}</li>
                        <li><b>Dann</b> (Sau đó): <i>„Dann gehen Sie über die Brücke.“</i> {_btn("Dann gehen Sie über die Brücke.")}</li>
                        <li><b>Danach</b> (Tiếp theo): <i>„Danach gehen Sie die zweite Straße rechts.“</i> {_btn("Danach gehen Sie die zweite Straße rechts.")}</li>
                        <li><b>gleich wieder</b> (ngay lập tức lại): <i>„... und dann gleich wieder rechts.“</i></li>
                    </ul>
                </div>
                <div class="p-4 rounded-2xl bg-amber-50/70 border border-amber-200 space-y-2 text-xs sm:text-sm">
                    <div class="font-black text-amber-900">📌 Cụm mốc địa lý &amp; Chuẩn hóa bảng giảng (Mục 0.4)</div>
                    <ul class="space-y-1.5">
                        <li><b>an der Kreuzung rechts / links</b> (ở ngã tư rẽ phải/trái) {_btn("an der Kreuzung rechts")} — <i>Bảng giảng ghi ngắn „zur Kreuzung rechts“; chuẩn giao tiếp dùng <b>an der Kreuzung rechts</b> hoặc <b>bis zur Kreuzung, dann rechts</b>.</i></li>
                        <li><b>über die Brücke</b> (đi qua cây cầu — <code>über</code> + Akkusativ) {_btn("über die Brücke")}</li>
                        <li><b>die erste / zweite / dritte Straße rechts / links</b> (con đường thứ 1/2/3 bên phải/trái) {_btn("die zweite Straße rechts")}</li>
                        <li><b>Da ist der Park. / Da sehen Sie das Kino. / Sie sind da.</b> {_btn("Sie sind da.")}</li>
                    </ul>
                </div>
            </div>

            <div class="space-y-2">
                <h4 class="font-black text-indigo-900 text-sm uppercase tracking-wide">1.3. Phân tích 4 đoạn chỉ đường chuẩn</h4>
                <div class="overflow-x-auto rounded-2xl border border-slate-200">
                    <table class="w-full text-sm text-left">
                        <thead class="bg-slate-50 text-xs uppercase font-black text-slate-600">
                            <tr><th class="p-2 text-center">#</th><th class="p-2">Đích đến</th><th class="p-2">Nội dung chỉ đường (🔊)</th><th class="p-2">Dịch tiếng Việt</th></tr>
                        </thead>
                        <tbody>{rows_dirs}</tbody>
                    </table>
                </div>
            </div>

            <div class="p-4 rounded-2xl bg-rose-50 border border-rose-200 space-y-2">
                <div class="font-black text-rose-900 text-sm">⚠️ 1.4. 6 lỗi hay gặp khi chỉ đường</div>
                <div class="grid grid-cols-1 sm:grid-cols-2 gap-2 text-xs">
                    <div class="p-2 rounded-xl bg-white border border-rose-200">❌ <i>Gehen Sie in die Brücke.</i> → ✅ <b>Gehen Sie über die Brücke.</b> (qua cầu dùng <code>über</code> + Akk)</div>
                    <div class="p-2 rounded-xl bg-white border border-rose-200">❌ <i>Wo ist den Bahnhof?</i> → ✅ <b>Wo ist der Bahnhof?</b> (sau <code>sein</code> dùng Nominativ)</div>
                    <div class="p-2 rounded-xl bg-white border border-rose-200">❌ <i>Ich suche der Park.</i> → ✅ <b>Ich suche den Park.</b> (sau <code>suchen</code> dùng Akkusativ)</div>
                    <div class="p-2 rounded-xl bg-white border border-rose-200">❌ <i>Gehen Sie die zwei Straße rechts.</i> → ✅ <b>Gehen Sie die zweite Straße rechts.</b> (số thứ tự)</div>
                    <div class="p-2 rounded-xl bg-white border border-rose-200">❌ <i>Zuerst Sie gehen geradeaus.</i> → ✅ <b>Zuerst gehen Sie geradeaus.</b> (động từ ở vị trí 2)</div>
                    <div class="p-2 rounded-xl bg-white border border-rose-200">❌ <i>Gehen Sie rechts zu die Kreuzung.</i> → ✅ <b>Gehen Sie an der Kreuzung rechts.</b></div>
                </div>
            </div>

            <!-- SƠ ĐỒ V1 -->
            <div id="on-tap-a1-b16-v1" data-b16-svg="v1" class="rounded-2xl border border-indigo-200 bg-slate-950 p-4 text-white"></div>
        </section>

        <!-- HỌC PHẦN 2: MODALVERBEN -->
        <section class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-5">
            <div class="flex items-center gap-3">
                <span class="w-9 h-9 rounded-2xl bg-purple-600 text-white font-black flex items-center justify-center shrink-0">2</span>
                <h3 class="text-xl font-black text-slate-900">Học phần 2: Động từ khuyết thiếu (Modalverben: wollen, müssen, können)</h3>
            </div>

            <div class="grid grid-cols-1 md:grid-cols-3 gap-3 text-xs sm:text-sm">
                <div class="p-3.5 rounded-2xl bg-indigo-50 border border-indigo-200">
                    <div class="font-black text-indigo-900">wollen (muốn)</div>
                    <p class="text-slate-600 mt-1">Ý định, kế hoạch, mong muốn rõ ràng của bản thân.</p>
                    <p class="mt-1.5 font-semibold">„Sie <b>will</b> in Deutschland studieren.“ {_btn("Sie will in Deutschland studieren.")}</p>
                    <p class="text-xs italic text-slate-500">Cô ấy muốn học đại học ở Đức.</p>
                </div>
                <div class="p-3.5 rounded-2xl bg-amber-50 border border-amber-200">
                    <div class="font-black text-amber-900">müssen (phải)</div>
                    <p class="text-slate-600 mt-1">Nghĩa vụ, bắt buộc do hoàn cảnh, kỳ thi, công việc.</p>
                    <p class="mt-1.5 font-semibold">„Ich <b>muss</b> jetzt lernen.“ {_btn("Ich muss jetzt lernen.")}</p>
                    <p class="text-xs italic text-slate-500">Bây giờ tôi phải học.</p>
                </div>
                <div class="p-3.5 rounded-2xl bg-emerald-50 border border-emerald-200">
                    <div class="font-black text-emerald-900">können (có thể)</div>
                    <p class="text-slate-600 mt-1">Khả năng, kỹ năng, hoặc nhờ vả lịch sự.</p>
                    <p class="mt-1.5 font-semibold">„<b>Kannst</b> du mir helfen?“ {_btn("Kannst du mir helfen?")}</p>
                    <p class="text-xs italic text-slate-500">Bạn có thể giúp tôi không?</p>
                </div>
            </div>

            <div class="space-y-2">
                <h4 class="font-black text-purple-900 text-sm uppercase tracking-wide">2.2. Bảng chia 6 ngôi (Präsens) — Chú ý ihr müsst vs du musst</h4>
                <div class="overflow-x-auto rounded-2xl border border-slate-200">
                    <table class="w-full text-sm text-left">
                        <thead class="bg-slate-50 text-xs uppercase font-black text-slate-600">
                            <tr><th class="p-2">Ngôi</th><th class="p-2">wollen (muốn)</th><th class="p-2">können (có thể)</th><th class="p-2">müssen (phải)</th></tr>
                        </thead>
                        <tbody>{modal_rows}</tbody>
                    </table>
                </div>
                <div class="p-3 rounded-xl bg-amber-50 border border-amber-200 text-xs text-amber-950 space-y-1">
                    <div>🔑 <b>Quy tắc vàng:</b> Ngôi <code>ich</code> và <code>er/sie/es</code> chia <b>giống hệt nhau</b>, không thêm <code>-e/-t</code> (<code>will, kann, muss</code>). Số ít đổi nguyên âm; số nhiều giữ nguyên âm gốc (<code>du musst</code> không Umlaut, nhưng <b><code>ihr müsst</code> có Umlaut ü</b>).</div>
                    <div>📐 <b>Satzklammer (Cấu trúc khung):</b> Khẳng định: <code>S + Modalverb (V2) + ... + Infinitiv (cuối câu)</code> · Câu hỏi Ja/Nein: <code>Modalverb (V1) + S + ... + Infinitiv?</code> {_btn("Können Sie das bitte wiederholen?")}</div>
                </div>
            </div>

            <div class="space-y-2">
                <h4 class="font-black text-purple-900 text-sm uppercase tracking-wide">2.4. Phân tích 7 câu mẫu trọng tâm</h4>
                <div class="overflow-x-auto rounded-2xl border border-slate-200">
                    <table class="w-full text-sm text-left">
                        <thead class="bg-slate-50 text-xs uppercase font-black text-slate-600">
                            <tr><th class="p-2 text-center">#</th><th class="p-2">Câu Đức (🔊)</th><th class="p-2">Dịch</th><th class="p-2">Giải thích</th></tr>
                        </thead>
                        <tbody>{modal_7_rows}</tbody>
                    </table>
                </div>
            </div>

            <div class="p-4 rounded-2xl bg-rose-50 border border-rose-200 space-y-2">
                <div class="font-black text-rose-900 text-sm">⚠️ 2.5. 6 lỗi hay gặp với Modalverben</div>
                <div class="grid grid-cols-1 sm:grid-cols-2 gap-2 text-xs">
                    <div class="p-2 rounded-xl bg-white border border-rose-200">❌ <i>Er willt Deutsch lernen.</i> → ✅ <b>Er will Deutsch lernen.</b> (<code>er/sie/es</code> không thêm <code>-t</code>)</div>
                    <div class="p-2 rounded-xl bg-white border border-rose-200">❌ <i>Ich muss lerne jetzt.</i> → ✅ <b>Ich muss jetzt lernen.</b> (nguyên mẫu đứng cuối)</div>
                    <div class="p-2 rounded-xl bg-white border border-rose-200">❌ <i>Ihr musst heute arbeiten.</i> → ✅ <b>Ihr müsst heute arbeiten.</b> (ngôi <code>ihr</code> có Umlaut <code>ü</code>)</div>
                    <div class="p-2 rounded-xl bg-white border border-rose-200">❌ <i>Kannst du mich abholst?</i> → ✅ <b>Kannst du mich abholen?</b> (động từ tách viết liền nguyên mẫu)</div>
                    <div class="p-2 rounded-xl bg-white border border-rose-200">❌ <i>Wir können gut kocht.</i> → ✅ <b>Wir können gut kochen.</b></div>
                    <div class="p-2 rounded-xl bg-white border border-rose-200">❌ <i>Ich kanne schwimmen.</i> → ✅ <b>Ich kann schwimmen.</b> (ngôi <code>ich</code> không thêm <code>-e</code>)</div>
                </div>
            </div>

            <!-- SƠ ĐỒ V2 -->
            <div id="on-tap-a1-b16-v2" data-b16-svg="v2" class="rounded-2xl border border-purple-200 bg-slate-950 p-4 text-white"></div>
        </section>

        <!-- HỌC PHẦN 3: PERFEKT HABEN / SEIN -->
        <section class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-5">
            <div class="flex items-center gap-3">
                <span class="w-9 h-9 rounded-2xl bg-emerald-600 text-white font-black flex items-center justify-center shrink-0">3</span>
                <h3 class="text-xl font-black text-slate-900">Học phần 3: Thì Quá Khứ Hoàn Thành (Perfekt) — Chọn haben hay sein</h3>
            </div>

            <div class="p-4 rounded-2xl bg-emerald-50 border border-emerald-200 text-xs sm:text-sm space-y-1.5">
                <div><b>Công thức văn nói:</b> <code>S + haben / sein (Präsens, V2) + ... + Partizip II (cuối câu)</code></div>
                <div><b>Câu hỏi Ja/Nein:</b> <i>„Hast du Musik gehört?“</i> {_btn("Hast du Musik gehört?")} · <i>„Seid ihr nach Italien gefahren?“</i> {_btn("Seid ihr nach Italien gefahren?")}</div>
            </div>

            <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
                <div class="overflow-x-auto rounded-2xl border border-slate-200">
                    <table class="w-full text-sm text-left">
                        <thead class="bg-slate-50 text-xs uppercase font-black text-slate-600">
                            <tr><th class="p-2">Ngôi</th><th class="p-2">haben</th><th class="p-2">sein</th></tr>
                        </thead>
                        <tbody>{hs_rows}</tbody>
                    </table>
                </div>
                <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 text-xs sm:text-sm space-y-2">
                    <div class="font-black text-slate-900">Quy tắc phân biệt <code>sein</code> vs <code>haben</code>:</div>
                    <p><b class="text-emerald-700">Dùng sein:</b> (1) Chuyển động đổi vị trí từ A → B (<code>gehen, fahren, laufen, kommen, fliegen, reisen</code>); (2) Đổi trạng thái (<code>aufstehen, einschlafen, wachsen</code>); (3) Ngoại lệ: <code>sein, bleiben, passieren</code>.</p>
                    <p><b class="text-indigo-700">Dùng haben (~85% động từ):</b> Mọi động từ còn lại &amp; động từ có tân ngữ Akkusativ (<code>machen, essen, hören, finden, sprechen, lesen, schlafen, geben, arbeiten, lernen, fotografieren...</code>).</p>
                </div>
            </div>

            <div class="space-y-2">
                <h4 class="font-black text-emerald-900 text-sm uppercase tracking-wide">3.4. Phân tích 10 câu „Haben oder Sein?“ (Chuẩn hóa Jan und Jenny)</h4>
                <div class="overflow-x-auto rounded-2xl border border-slate-200">
                    <table class="w-full text-sm text-left">
                        <thead class="bg-slate-50 text-xs uppercase font-black text-slate-600">
                            <tr><th class="p-2 text-center">#</th><th class="p-2">Câu Đức &amp; Dịch (🔊)</th><th class="p-2">Nguyên mẫu</th><th class="p-2 text-center">Trợ ĐT</th><th class="p-2">Lý do</th></tr>
                        </thead>
                        <tbody>{hs_10_rows}</tbody>
                    </table>
                </div>
            </div>

            <!-- SƠ ĐỒ V3 -->
            <div id="on-tap-a1-b16-v3" data-b16-svg="v3" class="rounded-2xl border border-emerald-200 bg-slate-950 p-4 text-white"></div>
        </section>

        <!-- HỌC PHẦN 4: PARTIZIP II -->
        <section class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-5">
            <div class="flex items-center gap-3">
                <span class="w-9 h-9 rounded-2xl bg-amber-600 text-white font-black flex items-center justify-center shrink-0">4</span>
                <h3 class="text-xl font-black text-slate-900">Học phần 4: Cách thành lập Partizip II (PII)</h3>
            </div>

            <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 text-xs sm:text-sm">
                <div class="p-4 rounded-2xl bg-indigo-50 border border-indigo-200 space-y-1">
                    <div class="font-black text-indigo-900">1. Quy tắc (yếu): ge + gốc + t</div>
                    <div><code>machen → gemacht</code>, <code>lernen → gelernt</code>, <code>hören → gehört</code>.</div>
                    <div class="text-rose-800 font-semibold">⚠️ Gốc tận cùng <b>-t / -d</b> phải thêm <b>-et</b>: <code>arbeiten → gearbeitet</code> (KHÔNG viết <i>gearbeitt</i>).</div>
                </div>
                <div class="p-4 rounded-2xl bg-amber-50 border border-amber-200 space-y-1">
                    <div class="font-black text-amber-900">2. Bất quy tắc (mạnh): ge + gốc đổi + en</div>
                    <div><code>fahren → gefahren</code>, <code>kommen → gekommen</code>, <code>gehen → gegangen</code>, <code>essen → gegessen</code>, <code>lesen → gelesen</code>, <code>sprechen → gesprochen</code>, <code>finden → gefunden</code>, <code>laufen → gelaufen</code>, <code>schlafen → geschlafen</code>, <code>geben → gegeben</code>.</div>
                </div>
                <div class="p-4 rounded-2xl bg-rose-50 border border-rose-200 space-y-1">
                    <div class="font-black text-rose-900">3. Đuôi -ieren: KHÔNG có ge-</div>
                    <div><code>fotografieren → fotografiert</code> {_btn("fotografiert")}, <code>studieren → studiert</code> {_btn("studiert")}, <code>telefonieren → telefoniert</code>.</div>
                    <div class="text-rose-800 font-semibold">⚠️ Tuyệt đối KHÔNG thêm <code>ge-</code> thành <i>gefotografiert</i>!</div>
                </div>
                <div class="p-4 rounded-2xl bg-emerald-50 border border-emerald-200 space-y-1">
                    <div class="font-black text-emerald-900">4. ⭐ Động từ tách &amp; Không tách</div>
                    <div><b>Động từ tách:</b> <code>tiền tố + ge + gốc + t/en</code> (<code>einkaufen → eingekauft</code>, <code>abholen → abgeholt</code>).</div>
                    <div><b>Không tách (be-, ver-, er-):</b> không <code>ge-</code> (<code>besuchen → besucht</code>, <code>verstehen → verstanden</code>).</div>
                </div>
            </div>

            <div class="overflow-x-auto rounded-2xl border border-slate-200">
                <table class="w-full text-sm text-left">
                    <thead class="bg-slate-50 text-xs uppercase font-black text-slate-600">
                        <tr><th class="p-2 text-center">#</th><th class="p-2">Câu Đức &amp; Dịch (🔊)</th><th class="p-2">Gốc</th><th class="p-2">Partizip II</th><th class="p-2">Quy tắc</th></tr>
                    </thead>
                    <tbody>{pii_6_rows}</tbody>
                </table>
            </div>

            <!-- SƠ ĐỒ V4 -->
            <div id="on-tap-a1-b16-v4" data-b16-svg="v4" class="rounded-2xl border border-amber-200 bg-slate-950 p-4 text-white"></div>
        </section>

        <!-- HỌC PHẦN 5: ĐỌC HIỂU & HỘI THOẠI -->
        <section class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-5">
            <div class="flex items-center gap-3">
                <span class="w-9 h-9 rounded-2xl bg-sky-600 text-white font-black flex items-center justify-center shrink-0">5</span>
                <h3 class="text-xl font-black text-slate-900">Học phần 5: Đọc hiểu &amp; Hội thoại tổng hợp</h3>
            </div>

            <div class="p-5 rounded-2xl bg-sky-50/80 border border-sky-200 space-y-2.5">
                <div class="flex items-center justify-between flex-wrap gap-2">
                    <h4 class="font-black text-sky-900">5.1. Đoạn văn: „Ein Wochenende in Hamburg“</h4>
                    {_btn(hamburg_de, "🔊 Nghe cả đoạn văn")}
                </div>
                <p class="text-sm font-medium italic text-slate-900 leading-relaxed">„{hamburg_de}“</p>
                <p class="text-xs sm:text-sm text-slate-600 leading-relaxed"><b>Dịch:</b> „{hamburg_vi}“</p>
            </div>

            <div class="p-5 rounded-2xl bg-indigo-50/70 border border-indigo-200 space-y-3">
                <div class="flex items-center justify-between flex-wrap gap-2">
                    <h4 class="font-black text-indigo-900">5.2. Hội thoại: „Nach der Prüfung“</h4>
                    {_btn(full_dlg_spk, "🔊 Nghe cả hội thoại")}
                </div>
                <div class="space-y-2">{dlg_rows}</div>
            </div>
        </section>

        <!-- HỌC PHẦN 6: BẢNG TỔNG KẾT & SƠ ĐỒ V5 -->
        <section class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-4">
            <div class="flex items-center gap-3">
                <span class="w-9 h-9 rounded-2xl bg-teal-600 text-white font-black flex items-center justify-center shrink-0">6</span>
                <h3 class="text-xl font-black text-slate-900">Học phần 6: Bảng tổng kết 3 chủ điểm (§8 + §9)</h3>
            </div>
            <p class="text-xs sm:text-sm text-slate-600">Tra cứu nhanh công thức, ngoại lệ chuẩn hóa và câu mẫu phát âm chuẩn cho cả 3 chuyên đề ôn tập Bài 16:</p>
            <!-- SƠ ĐỒ V5 -->
            <div id="on-tap-a1-b16-v5" data-b16-svg="v5" class="rounded-2xl border border-teal-200 bg-slate-950 p-4 text-white"></div>
        </section>
    </div>
    """


def build_exercises_150() -> list[tuple]:
    exs: list[tuple] = []

    # =========================================================================
    # NHÓM 1: TRẮC NGHIỆM (16 câu: 1-16)
    # =========================================================================
    mcq_items = [
        (1, "Chọn từ đúng: „Gehen Sie geradeaus ___ die Brücke.“",
         ["in", "über", "auf", "unter"], "über",
         "Đi băng qua cây cầu dùng giới từ **über** + Akkusativ (`über die Brücke`).",
         "Ngài hãy đi thẳng qua cây cầu.", "Gehen Sie geradeaus über die Brücke."),
        (2, "Chọn câu hỏi đường đúng:",
         ["Entschuldigung, wo ist den Bahnhof?", "Entschuldigung, wo ist der Bahnhof?", "Entschuldigung, wo sind der Bahnhof?", "Entschuldigung, wo liegt dem Bahnhof?"],
         "Entschuldigung, wo ist der Bahnhof?",
         "Sau `sein` dùng Nominativ (`der Bahnhof`, số ít) → **Entschuldigung, wo ist der Bahnhof?**",
         "Xin lỗi, nhà ga ở đâu ạ?", "Entschuldigung, wo ist der Bahnhof?"),
        (3, "Chọn từ đúng: „Nehmen Sie die ___ Straße links.“ (con đường thứ hai)",
         ["zwei", "zweite", "zweiten", "zweiter"], "zweite",
         "Số thứ tự đi với `die Straße` (Akkusativ giống cái) là **zweite** (`die zweite Straße`).",
         "Ngài hãy rẽ vào con đường thứ hai bên trái.", "Nehmen Sie die zweite Straße links."),
        (4, "Chọn dạng chia đúng của `wollen`: „Mein Sohn ___ Pilot werden.“",
         ["wollen", "willt", "will", "willst"], "will",
         "Ngôi `er` (`Mein Sohn`) của `wollen` là **will** (không thêm `-t`).",
         "Con trai tôi muốn trở thành phi công.", "Mein Sohn will Pilot werden."),
        (5, "Chọn dạng chia đúng của `müssen`: „Kinder, ihr ___ jetzt eure Hausaufgaben machen.“",
         ["musst", "müsst", "müssen", "muss"], "müsst",
         "Ngôi `ihr` của `müssen` giữ Umlaut `ü` → **müsst**.",
         "Các con ơi, bây giờ các con phải làm bài tập về nhà.", "Kinder, ihr müsst jetzt eure Hausaufgaben machen."),
        (6, "Chọn Modalverb phù hợp ngữ cảnh: „Ich verstehe das Wort nicht. ___ Sie es bitte buchstabieren?“",
         ["Müssen", "Wollen", "Können", "Kannst"], "Können",
         "Nhờ vả lịch sự với ngôi `Sie` dùng **Können**.",
         "Tôi không hiểu từ này. Ngài có thể đánh vần nó giúp tôi không?", "Ich verstehe das Wort nicht. Können Sie es bitte buchstabieren?"),
        (7, "Chọn Modalverb phù hợp ngữ cảnh: „Mein Fahrrad ist kaputt. Ich ___ heute mit dem Bus fahren.“",
         ["muss", "will", "kann", "musst"], "muss",
         "Hoàn cảnh bắt buộc (xe hỏng) với ngôi `ich` → **muss**.",
         "Xe đạp của tôi bị hỏng. Hôm nay tôi phải đi bằng xe buýt.", "Mein Fahrrad ist kaputt. Ich muss heute mit dem Bus fahren."),
        (8, "Chọn câu có trật tự từ đúng:",
         ["Wir wollen im Sommer nach Spanien fahren.", "Wir wollen fahren im Sommer nach Spanien.", "Wir fahren wollen im Sommer nach Spanien.", "Wir wollen im Sommer fahren nach Spanien."],
         "Wir wollen im Sommer nach Spanien fahren.",
         "Modalverb `wollen` ở vị trí 2, động từ nguyên mẫu `fahren` ở cuối câu → **Wir wollen im Sommer nach Spanien fahren.**",
         "Mùa hè này chúng tôi muốn đi Tây Ban Nha.", "Wir wollen im Sommer nach Spanien fahren."),
        (9, "Chọn trợ động từ đúng: „Am Sonntag ___ wir nach München gefahren.“",
         ["haben", "sind", "seid", "waren"], "sind",
         "`fahren` là động từ chuyển động → dùng `sein`; ngôi `wir` là **sind**.",
         "Chủ nhật chúng tôi đã đi đến München.", "Am Sonntag sind wir nach München gefahren."),
        (10, "Chọn trợ động từ đúng: „___ du gestern das neue Buch gelesen?“",
         ["Bist", "Hast", "Hat", "Warst"], "Hast",
         "`lesen` có tân ngữ Akkusativ → dùng `haben`; ngôi `du` là **Hast**.",
         "Hôm qua bạn đã đọc quyển sách mới chưa?", "Hast du gestern das neue Buch gelesen?"),
        (11, "Chọn Partizip II đúng của `fotografieren`: „Die Touristen haben das Schloss ___.“",
         ["gefotografiert", "fotografieren", "fotografiert", "fotografierte"], "fotografiert",
         "Động từ đuôi `-ieren` **không** thêm `ge-` → **fotografiert**.",
         "Các du khách đã chụp ảnh tòa lâu đài.", "Die Touristen haben das Schloss fotografiert."),
        (12, "Chọn Partizip II đúng của `arbeiten`: „Mein Onkel hat zehn Jahre bei Siemens ___.“",
         ["gearbeitt", "gearbeitet", "arbeitetet", "arbeiten"], "gearbeitet",
         "Gốc `arbeit-` kết thúc bằng `-t` nên thêm `-et` → **gearbeitet**.",
         "Chú tôi đã làm việc mười năm ở Siemens.", "Mein Onkel hat zehn Jahre bei Siemens gearbeitet."),
        (13, "Chọn Partizip II đúng của `gehen`: „Wann seid ihr nach Hause ___?“",
         ["gegeht", "gegangen", "gehen", "ging"], "gegangen",
         "`gehen` là động từ bất quy tắc → Partizip II là **gegangen**.",
         "Các bạn đã về nhà lúc nào?", "Wann seid ihr nach Hause gegangen?"),
        (14, "Chọn Partizip II đúng của `essen`: „Zum Mittag habe ich eine Suppe ___.“",
         ["geessen", "geesst", "gegessen", "gessen"], "gegessen",
         "`essen` bất quy tắc có thêm `g` ở giữa → **gegessen**.",
         "Bữa trưa tôi đã ăn một món súp.", "Zum Mittag habe ich eine Suppe gegessen."),
        (15, "Chọn trợ động từ đúng: „Frau Klein, ___ Sie gut geschlafen?“",
         ["sind", "haben", "habt", "seid"], "haben",
         "`schlafen` là trạng thái tĩnh, đi với `haben`; ngôi `Sie` là **haben**.",
         "Bà Klein, bà có ngủ ngon không?", "Frau Klein, haben Sie gut geschlafen?"),
        (16, "Chọn Partizip II đúng của `sprechen`: „Der Chef hat lange mit den Kunden ___.“",
         ["gesprecht", "gesprochen", "gesprachen", "sprechen"], "gesprochen",
         "`sprechen` bất quy tắc đổi nguyên âm `e → o` → **gesprochen**.",
         "Sếp đã nói chuyện rất lâu với khách hàng.", "Der Chef hat lange mit den Kunden gesprochen."),
    ]
    for qn, prm, opts, ans, exp, tr, aud in mcq_items:
        exs.append(_ex(qn, "trac_nghiem", prm, opts, ans, exp, {
            "translation": tr, "audio_text": aud, "accepted_answers": [ans],
        }))

    # =========================================================================
    # NHÓM 2: ĐIỀN KHUYẾT (16 câu: 17-32)
    # =========================================================================
    fill_items = [
        (17, "Điền hướng đi (đi thẳng): „Gehen Sie hier ___ bis zum Park.“", "geradeaus",
         "**geradeaus** nghĩa là đi thẳng.", "Ngài hãy đi thẳng ở đây cho đến công viên.", "Gehen Sie hier geradeaus bis zum Park.", ["geradeaus"]),
        (18, "Điền từ nối (Đầu tiên): „___ gehen Sie links, dann rechts.“", "Zuerst",
         "Đầu tiên là **Zuerst** (viết hoa đầu câu).", "Đầu tiên ngài rẽ trái, sau đó rẽ phải.", "Zuerst gehen Sie links, dann rechts.", ["Zuerst", "zuerst"]),
        (19, "Chia `wollen`: „___ du heute Abend mit uns ins Restaurant gehen?“", "Willst",
         "`wollen` ngôi `du` chia là **Willst**.", "Tối nay bạn có muốn đi nhà hàng với chúng tôi không?", "Willst du heute Abend mit uns ins Restaurant gehen?", ["Willst", "willst"]),
        (20, "Chia `können`: „Meine kleine Schwester ___ schon gut schwimmen.“", "kann",
         "`können` ngôi `sie` (`Meine kleine Schwester`) chia là **kann**.", "Em gái nhỏ của tôi đã có thể bơi rất giỏi.", "Meine kleine Schwester kann schon gut schwimmen.", ["kann"]),
        (21, "Chia `müssen`: „Wir ___ morgen um sechs Uhr zum Flughafen fahren.“", "müssen",
         "`müssen` ngôi `wir` chia là **müssen**.", "Ngày mai lúc sáu giờ chúng tôi phải đi ra sân bay.", "Wir müssen morgen um sechs Uhr zum Flughafen fahren.", ["müssen", "muessen"]),
        (22, "Chia `wollen`: „Ihr ___ doch im August Urlaub in Italien machen, oder?“", "wollt",
         "`wollen` ngôi `ihr` chia là **wollt**.", "Các bạn muốn đi nghỉ ở Ý vào tháng Tám đúng không?", "Ihr wollt doch im August Urlaub in Italien machen, oder?", ["wollt"]),
        (23, "Chia `können`: „___ ihr mir bitte beim Umzug helfen?“", "Könnt",
         "`können` ngôi `ihr` chia là **Könnt**.", "Các bạn có thể giúp tôi chuyển nhà được không?", "Könnt ihr mir bitte beim Umzug helfen?", ["Könnt", "koennt"]),
        (24, "Điền trợ động từ (`haben` hoặc `sein`): „Mein Vater ___ gestern spät nach Hause gekommen.“", "ist",
         "`kommen` là động từ chuyển động → dùng `sein`; ngôi `er` là **ist**.", "Hôm qua bố tôi đã về nhà muộn.", "Mein Vater ist gestern spät nach Hause gekommen.", ["ist"]),
        (25, "Điền trợ động từ (`haben` hoặc `sein`): „Die Kinder ___ schnell zur Bushaltestelle gelaufen.“", "sind",
         "`laufen` là động từ chuyển động → dùng `sein`; `Die Kinder` (số nhiều) là **sind**.", "Bọn trẻ đã chạy nhanh ra trạm xe buýt.", "Die Kinder sind schnell zur Bushaltestelle gelaufen.", ["sind"]),
        (26, "Điền trợ động từ (`haben` hoặc `sein`): „___ ihr gestern den neuen Film gesehen?“", "Habt",
         "`sehen` có tân ngữ Akkusativ → dùng `haben`; ngôi `ihr` là **Habt**.", "Hôm qua các bạn đã xem bộ phim mới chưa?", "Habt ihr gestern den neuen Film gesehen?", ["Habt", "habt"]),
        (27, "Điền trợ động từ (`haben` hoặc `sein`): „Wann ___ du nach Wien gefahren?“", "bist",
         "`fahren` chỉ chuyển động → dùng `sein`; ngôi `du` là **bist**.", "Bạn đã đi đến Viên khi nào?", "Wann bist du nach Wien gefahren?", ["bist"]),
        (28, "Điền Partizip II của `finden`: „Ich habe endlich meinen Schlüssel ___.“", "gefunden",
         "`finden` bất quy tắc → **gefunden**.", "Cuối cùng tôi đã tìm thấy chìa khóa của mình.", "Ich habe endlich meinen Schlüssel gefunden.", ["gefunden"]),
        (29, "Điền Partizip II của `geben`: „Hast du deiner Mutter das Geschenk ___?“", "gegeben",
         "`geben` bất quy tắc → **gegeben**.", "Bạn đã tặng món quà cho mẹ chưa?", "Hast du deiner Mutter das Geschenk gegeben?", ["gegeben"]),
        (30, "Điền Partizip II của `studieren`: „Frau Weber hat fünf Jahre Medizin ___.“", "studiert",
         "`studieren` có đuôi `-ieren` nên không thêm `ge-` → **studiert**.", "Bà Weber đã học ngành Y năm năm.", "Frau Weber hat fünf Jahre Medizin studiert.", ["studiert"]),
        (31, "Điền Partizip II của `lernen`: „Wir haben heute zwanzig neue Wörter ___.“", "gelernt",
         "`lernen` có quy tắc: `ge + lern + t` → **gelernt**.", "Hôm nay chúng tôi đã học hai mươi từ mới.", "Wir haben heute zwanzig neue Wörter gelernt.", ["gelernt"]),
        (32, "Điền Partizip II của `hören`: „Mein Opa hat am Morgen Radio ___.“", "gehört",
         "`hören` có quy tắc: `ge + hör + t` → **gehört**.", "Buổi sáng ông tôi đã nghe đài phát thanh.", "Mein Opa hat am Morgen Radio gehört.", ["gehört", "gehoert"]),
    ]
    for qn, prm, ans, exp, tr, aud, acc in fill_items:
        exs.append(_ex(qn, "dien_khuyet", prm, None, ans, exp, {
            "translation": tr, "audio_text": aud, "accepted_answers": acc,
        }))

    # =========================================================================
    # NHÓM 3: DỊCH TỪ VIỆT -> ĐỨC (6 câu: 33-38)
    # =========================================================================
    vd_words = [
        (33, "Dịch sang tiếng Đức (kèm mạo từ): „ngã tư“", "die Kreuzung", ["die Kreuzung", "Kreuzung"], "ngã tư = die Kreuzung",
         "Ngã tư là **die Kreuzung** (đuôi `-ung` luôn là giống cái `die`).", "die Kreuzung"),
        (34, "Dịch sang tiếng Đức (kèm mạo từ): „cây cầu“", "die Brücke", ["die Brücke", "Brücke", "die Bruecke"], "cây cầu = die Brücke",
         "Cây cầu là **die Brücke** (số nhiều: `die Brücken`).", "die Brücke"),
        (35, "Dịch sang tiếng Đức (kèm mạo từ): „nhà ga“", "der Bahnhof", ["der Bahnhof", "Bahnhof"], "nhà ga = der Bahnhof",
         "Nhà ga là **der Bahnhof** (số nhiều: `die Bahnhöfe`).", "der Bahnhof"),
        (36, "Dịch sang tiếng Đức (kèm mạo từ): „kỳ thi / bài thi“", "die Prüfung", ["die Prüfung", "Prüfung", "die Pruefung"], "kỳ thi = die Prüfung",
         "Kỳ thi là **die Prüfung** (số nhiều: `die Prüfungen`).", "die Prüfung"),
        (37, "Dịch sang tiếng Đức (kèm mạo từ): „cặp kính“", "die Brille", ["die Brille", "Brille"], "cặp kính = die Brille",
         "Cặp kính là **die Brille** (số nhiều: `die Brillen`).", "die Brille"),
        (38, "Dịch sang tiếng Đức (kèm mạo từ): „chợ cá“", "der Fischmarkt", ["der Fischmarkt", "Fischmarkt"], "chợ cá = der Fischmarkt",
         "Chợ cá là **der Fischmarkt** (ghép từ `Fisch` + `der Markt`).", "der Fischmarkt"),
    ]
    for qn, prm, ans, acc, tr, exp, aud in vd_words:
        exs.append(_ex(qn, "dich_nghia_vd", prm, None, ans, exp, {
            "translation": tr, "audio_text": aud, "accepted_answers": acc,
        }))

    # =========================================================================
    # NHÓM 4: DỊCH TỪ / CÂU NGẮN ĐỨC -> VIỆT (6 câu: 39-44)
    # =========================================================================
    dv_words = [
        (39, "Dịch sang tiếng Việt: „die Ampel“", "đèn giao thông",
         ["đèn giao thông", "cột đèn giao thông", "đèn đỏ"], "die Ampel = đèn giao thông",
         "**die Ampel** nghĩa là **đèn giao thông** (ví dụ: `An der Ampel gehen Sie links.`).", "die Ampel"),
        (40, "Dịch sang tiếng Việt: „wiederholen“", "nhắc lại",
         ["nhắc lại", "lặp lại", "ôn lại", "nhắc lại / lặp lại / ôn lại"], "wiederholen = nhắc lại, lặp lại",
         "**wiederholen** nghĩa là **nhắc lại** hoặc ôn tập lại (`Können Sie das bitte wiederholen?`).", "wiederholen"),
        (41, "Dịch sang tiếng Việt: „Das ist ganz einfach.“", "Điều đó rất đơn giản.",
         ["Điều đó rất đơn giản.", "Điều đó rất đơn giản", "Rất đơn giản.", "Rất đơn giản", "Việc đó hoàn toàn dễ dàng.", "Việc đó hoàn toàn dễ dàng"],
         "Điều đó rất đơn giản.",
         "`ganz einfach` = rất đơn giản, dễ dàng → **Điều đó rất đơn giản.**", "Das ist ganz einfach."),
        (42, "Dịch sang tiếng Việt: „Ich schaffe das nicht allein.“", "Tôi không làm nổi việc đó một mình.",
         ["Tôi không làm nổi việc đó một mình.", "Tôi không làm nổi việc đó một mình", "Tôi không tự xoay xở được một mình.", "Tôi không làm được một mình"],
         "Tôi không làm nổi việc đó một mình.",
         "`schaffen` = hoàn thành/làm nổi; `allein` = một mình → **Tôi không làm nổi việc đó một mình.**", "Ich schaffe das nicht allein."),
        (43, "Dịch sang tiếng Việt: „über die Brücke gehen“", "đi qua cây cầu",
         ["đi qua cây cầu", "đi qua cầu", "đi bộ qua cây cầu", "qua cầu"], "đi qua cây cầu",
         "**über die Brücke gehen** nghĩa là **đi qua cây cầu**.", "über die Brücke gehen"),
        (44, "Dịch sang tiếng Việt: „gefunden“", "đã tìm thấy",
         ["đã tìm thấy", "tìm thấy"], "gefunden = đã tìm thấy (Partizip II của finden)",
         "**gefunden** là phân từ II của động từ `finden`: **đã tìm thấy**.", "gefunden"),
    ]
    for qn, prm, ans, acc, tr, exp, aud in dv_words:
        exs.append(_ex(qn, "dich_nghia_dv", prm, None, ans, exp, {
            "translation": tr, "audio_text": aud, "accepted_answers": acc,
        }))

    # =========================================================================
    # NHÓM 5: NỐI Ô (8 câu: 45-52)
    # =========================================================================
    noi_o_defs = [
        (45, "Nối động từ nguyên mẫu với Partizip II đúng:",
         [("gehen", "gegangen"), ("essen", "gegessen"), ("sprechen", "gesprochen"), ("finden", "gefunden")],
         "đi – đã đi; ăn – đã ăn; nói – đã nói; tìm thấy – đã tìm thấy.",
         "4 động từ bất quy tắc: **gehen ↔ gegangen; essen ↔ gegessen; sprechen ↔ gesprochen; finden ↔ gefunden**."),
        (46, "Nối động từ nguyên mẫu với Partizip II đúng (quy tắc, -ieren, bất quy tắc):",
         [("arbeiten", "gearbeitet"), ("fotografieren", "fotografiert"), ("kommen", "gekommen"), ("lesen", "gelesen")],
         "làm việc; chụp ảnh; đến; đọc.",
         "Các cặp đúng: **arbeiten ↔ gearbeitet; fotografieren ↔ fotografiert; kommen ↔ gekommen; lesen ↔ gelesen**."),
        (47, "Nối ngôi với dạng chia đúng của `wollen`:",
         [("ich", "will"), ("du", "willst"), ("wir", "wollen"), ("ihr", "wollt")],
         "tôi muốn; bạn muốn; chúng tôi muốn; các bạn muốn.",
         "Bảng chia `wollen`: **ich ↔ will; du ↔ willst; wir ↔ wollen; ihr ↔ wollt**."),
        (48, "Nối ngôi với dạng chia đúng của `müssen`:",
         [("er", "muss"), ("du", "musst"), ("ihr", "müsst"), ("Sie", "müssen")],
         "anh ấy phải; bạn phải; các bạn phải; ngài phải.",
         "Các cặp đúng: **er ↔ muss; du ↔ musst; ihr ↔ müsst; Sie ↔ müssen** (nhớ `ihr müsst` có Umlaut)."),
        (49, "Nối cụm chỉ đường với nghĩa tiếng Việt:",
         [("geradeaus", "đi thẳng"), ("an der Kreuzung", "ở ngã tư"), ("über die Brücke", "qua cây cầu"), ("gleich links", "ngay bên trái")],
         "đi thẳng; ở ngã tư; qua cây cầu; ngay bên trái.",
         "Các cặp đúng: **geradeaus ↔ đi thẳng; an der Kreuzung ↔ ở ngã tư; über die Brücke ↔ qua cây cầu; gleich links ↔ ngay bên trái**."),
        (50, "Nối động từ với dạng Perfekt (`haben / sein + PII`) đúng:",
         [("laufen", "ist gelaufen"), ("schlafen", "hat geschlafen"), ("fahren", "ist gefahren"), ("geben", "hat gegeben")],
         "đã chạy; đã ngủ; đã đi xe; đã đưa.",
         "Chuyển động dùng `sein`, tĩnh/ngoại động dùng `haben`: **laufen ↔ ist gelaufen; schlafen ↔ hat geschlafen; fahren ↔ ist gefahren; geben ↔ hat gegeben**."),
        (51, "Nối tình huống với câu phản hồi phù hợp:",
         [("Mein Auto ist kaputt.", "Kannst du mich abholen?"), ("Ich verstehe das nicht.", "Können Sie das wiederholen?"), ("Morgen habe ich einen Test.", "Ich muss jetzt lernen."), ("Ich schaffe das nicht allein.", "Kannst du mir helfen?")],
         "Xe hỏng – Đón tôi nhé?; Không hiểu – Nhắc lại nhé?; Mai thi – Phải học; Không làm nổi – Giúp tôi nhé?",
         "Ghép đúng tình huống & phản hồi: **Mein Auto ist kaputt. ↔ Kannst du mich abholen?; Ich verstehe das nicht. ↔ Können Sie das wiederholen?; Morgen habe ich einen Test. ↔ Ich muss jetzt lernen.; Ich schaffe das nicht allein. ↔ Kannst du mir helfen?**"),
        (52, "Nối câu hỏi Perfekt với câu trả lời khớp nghĩa:",
         [("Wo warst du?", "Ich bin ins Kino gegangen."), ("Was hast du gegessen?", "Eine Pizza."), ("Mit wem hast du gesprochen?", "Mit Julia."), ("Wann bist du gekommen?", "Um 18 Uhr.")],
         "Bạn ở đâu? – Đi xem phim; Ăn gì? – Pizza; Nói với ai? – Với Julia; Đến khi nào? – Lúc 18 giờ.",
         "Khớp từ hỏi tương ứng: **Wo warst du? ↔ Ich bin ins Kino gegangen.; Was hast du gegessen? ↔ Eine Pizza.; Mit wem hast du gesprochen? ↔ Mit Julia.; Wann bist du gekommen? ↔ Um 18 Uhr.**"),
    ]
    for qn, prm, pair_tuples, tr, exp in noi_o_defs:
        pairs = [{"left": l, "right": r} for l, r in pair_tuples]
        ans = "; ".join(f"{l} ↔ {r}" for l, r in pair_tuples)
        exs.append(_ex(qn, "noi_o", prm, None, ans, exp, {
            "noi_o_pairs": pairs, "translation": tr, "accepted_answers": [ans],
        }))

    # =========================================================================
    # NHÓM 6: ĐIỀN 2 CHỖ TRỐNG TẠO CÂU (10 câu: 53-62)
    # =========================================================================
    slot2_defs = [
        (53, "Điền 2 từ (Perfekt của `machen`): `Gestern [1] wir einen Ausflug [2].`",
         "Gestern [1] wir einen Ausflug [2].", ["haben", "gemacht", "sind", "gemachen"],
         "haben / gemacht", ["haben / gemacht", "haben/gemacht", "haben gemacht"],
         "`machen` dùng `haben` (ngôi `wir` → **haben**) + PII **gemacht**.",
         "Hôm qua chúng tôi đã đi dã ngoại.", "Gestern haben wir einen Ausflug gemacht."),
        (54, "Điền 2 từ (Perfekt của `fahren`): `Am Wochenende [1] meine Eltern nach Dresden [2].`",
         "Am Wochenende [1] meine Eltern nach Dresden [2].", ["sind", "gefahren", "haben", "gefahrt"],
         "sind / gefahren", ["sind / gefahren", "sind/gefahren", "sind gefahren"],
         "`fahren` dùng `sein` (`meine Eltern` → **sind**) + PII **gefahren**.",
         "Cuối tuần bố mẹ tôi đã đi Dresden.", "Am Wochenende sind meine Eltern nach Dresden gefahren."),
        (55, "Điền 2 từ (Perfekt của `fotografieren`): `[1] du schon die Kirche [2]?`",
         "[1] du schon die Kirche [2]?", ["Hast", "fotografiert", "Bist", "gefotografiert"],
         "Hast / fotografiert", ["Hast / fotografiert", "hast / fotografiert", "Hast/fotografiert", "Hast fotografiert"],
         "Ngôi `du` + `haben` → **Hast**; `fotografieren` không thêm `ge-` → **fotografiert**.",
         "Bạn đã chụp ảnh nhà thờ chưa?", "Hast du schon die Kirche fotografiert?"),
        (56, "Điền 2 từ (Perfekt của `kommen`): `Wann [1] ihr gestern nach Hause [2]?`",
         "Wann [1] ihr gestern nach Hause [2]?", ["seid", "gekommen", "habt", "gekommt"],
         "seid / gekommen", ["seid / gekommen", "seid/gekommen", "seid gekommen"],
         "`kommen` dùng `sein` (ngôi `ihr` → **seid**) + PII **gekommen**.",
         "Hôm qua các bạn đã về nhà lúc mấy giờ?", "Wann seid ihr gestern nach Hause gekommen?"),
        (57, "Điền 2 từ (Perfekt của `lesen`): `Mein Bruder [1] am Abend die Zeitung [2].`",
         "Mein Bruder [1] am Abend die Zeitung [2].", ["hat", "gelesen", "ist", "gelest"],
         "hat / gelesen", ["hat / gelesen", "hat/gelesen", "hat gelesen"],
         "`lesen` dùng `haben` (ngôi `er` → **hat**) + PII **gelesen**.",
         "Buổi tối anh trai tôi đã đọc báo.", "Mein Bruder hat am Abend die Zeitung gelesen."),
        (58, "Điền 2 từ (`wollen` + `studieren`): `Lukas [1] nächstes Jahr in Wien [2].`",
         "Lukas [1] nächstes Jahr in Wien [2].", ["will", "studieren", "willt", "studiert"],
         "will / studieren", ["will / studieren", "will/studieren", "will studieren"],
         "`wollen` ngôi `er` → **will**; động từ cuối câu giữ nguyên mẫu **studieren**.",
         "Năm tới Lukas muốn học đại học ở Viên.", "Lukas will nächstes Jahr in Wien studieren."),
        (59, "Điền 2 từ (`müssen` + `kochen`): `Ich [1] heute Abend für meine Familie [2].`",
         "Ich [1] heute Abend für meine Familie [2].", ["muss", "kochen", "musst", "kocht"],
         "muss / kochen", ["muss / kochen", "muss/kochen", "muss kochen"],
         "`müssen` ngôi `ich` → **muss**; động từ cuối câu giữ nguyên mẫu **kochen**.",
         "Tối nay tôi phải nấu ăn cho gia đình mình.", "Ich muss heute Abend für meine Familie kochen."),
        (60, "Điền 2 từ (`können` + `abholen`): `[1] du mich bitte vom Bahnhof [2]?`",
         "[1] du mich bitte vom Bahnhof [2]?", ["Kannst", "abholen", "Könnt", "abgeholt"],
         "Kannst / abholen", ["Kannst / abholen", "kannst / abholen", "Kannst/abholen", "Kannst abholen"],
         "Câu hỏi Ja/Nein: `können` ngôi `du` → **Kannst**; động từ tách viết liền nguyên mẫu cuối câu → **abholen**.",
         "Bạn có thể đón tôi ở nhà ga được không?", "Kannst du mich bitte vom Bahnhof abholen?"),
        (61, "Điền 2 từ (chỉ đường — đi thẳng / rẽ phải): `Gehen Sie [1] und an der Kreuzung [2].`",
         "Gehen Sie [1] und an der Kreuzung [2].", ["geradeaus", "rechts", "links", "zurück"],
         "geradeaus / rechts", ["geradeaus / rechts", "geradeaus/rechts", "geradeaus rechts"],
         "Đi thẳng = **geradeaus**, rẽ phải = **rechts**.",
         "Ngài đi thẳng và đến ngã tư thì rẽ phải.", "Gehen Sie geradeaus und an der Kreuzung rechts."),
        (62, "Điền 2 từ (Perfekt của `arbeiten`): `Früher [1] Frau Nguyen in einer Apotheke [2].`",
         "Früher [1] Frau Nguyen in einer Apotheke [2].", ["hat", "gearbeitet", "ist", "gearbeitt"],
         "hat / gearbeitet", ["hat / gearbeitet", "hat/gearbeitet", "hat gearbeitet"],
         "`arbeiten` dùng `haben` (ngôi `sie` → **hat**) + PII **gearbeitet**.",
         "Trước đây bà Nguyễn đã làm việc ở một hiệu thuốc.", "Früher hat Frau Nguyen in einer Apotheke gearbeitet."),
    ]
    for qn, prm, df, hints, ans, acc, exp, tr, aud in slot2_defs:
        exs.append(_ex(qn, "dien_tao_cau", prm, None, ans, exp, {
            "display_frame": df, "word_bank_hints": hints, "translation": tr, "audio_text": aud, "accepted_answers": acc,
        }))

    # =========================================================================
    # NHÓM 7: NGHE de-DE VÀ ĐIỀN TỪ (10 câu: 63-72)
    # =========================================================================
    listen_defs = [
        (63, "Gehen Sie geradeaus über die ___.", "Gehen Sie geradeaus über die Brücke.", "Gehen Sie geradeaus über die Brücke.", "Brücke", ["Brücke", "Bruecke"],
         "Từ cần điền là **Brücke** (`die Brücke` = cây cầu).", "Ngài hãy đi thẳng qua cây cầu."),
        (64, "An der ___ gehen Sie bitte links.", "An der Ampel gehen Sie bitte links.", "An der Ampel gehen Sie bitte links.", "Ampel", ["Ampel"],
         "Từ cần điền là **Ampel** (`die Ampel` = đèn giao thông).", "Ở đèn giao thông xin ngài rẽ trái."),
        (65, "Ich ___ heute leider bis zwanzig Uhr arbeiten.", "Ich muss heute leider bis zwanzig Uhr arbeiten.", "Ich muss heute leider bis zwanzig Uhr arbeiten.", "muss", ["muss"],
         "Ngôi `ich` của `müssen` là **muss**.", "Tiếc là hôm nay tôi phải làm việc đến 20 giờ."),
        (66, "___ ihr am Samstag ein Konzert besuchen?", "Wollt ihr am Samstag ein Konzert besuchen?", "Wollt ihr am Samstag ein Konzert besuchen?", "Wollt", ["Wollt", "wollt"],
         "Ngôi `ihr` của `wollen` là **Wollt**.", "Thứ Bảy các bạn có muốn đi xem một buổi hòa nhạc không?"),
        (67, "___ du mir bitte kurz helfen?", "Kannst du mir bitte kurz helfen?", "Kannst du mir bitte kurz helfen?", "Kannst", ["Kannst", "kannst"],
         "Ngôi `du` của `können` là **Kannst**.", "Bạn có thể giúp tôi một chút được không?"),
        (68, "Gestern sind wir zu Fuß zur Schule ___.", "Gestern sind wir zu Fuß zur Schule gelaufen.", "Gestern sind wir zu Fuß zur Schule gelaufen.", "gelaufen", ["gelaufen"],
         "Partizip II của `laufen` là **gelaufen**.", "Hôm qua chúng tôi đã chạy/đi bộ đến trường."),
        (69, "Hast du schon mit dem Lehrer ___?", "Hast du schon mit dem Lehrer gesprochen?", "Hast du schon mit dem Lehrer gesprochen?", "gesprochen", ["gesprochen"],
         "Partizip II của `sprechen` là **gesprochen**.", "Bạn đã nói chuyện với thầy giáo chưa?"),
        (70, "Meine Tante hat einen leckeren Kuchen ___.", "Meine Tante hat einen leckeren Kuchen gegessen.", "Meine Tante hat einen leckeren Kuchen gegessen.", "gegessen", ["gegessen"],
         "Partizip II của `essen` là **gegessen**.", "Cô của tôi đã ăn một chiếc bánh ngọt rất ngon."),
        (71, "Wir ___ letztes Jahr nach Österreich gefahren.", "Wir sind letztes Jahr nach Österreich gefahren.", "Wir sind letztes Jahr nach Österreich gefahren.", "sind", ["sind"],
         "`fahren` đi với `sein`, ngôi `wir` là **sind**.", "Năm ngoái chúng tôi đã đi sang Áo."),
        (72, "Die Studenten haben im Park viele Blumen ___.", "Die Studenten haben im Park viele Blumen fotografiert.", "Die Studenten haben im Park viele Blumen fotografiert.", "fotografiert", ["fotografiert"],
         "Partizip II của `fotografieren` (không có `ge-`) là **fotografiert**.", "Các sinh viên đã chụp ảnh rất nhiều hoa trong công viên."),
    ]
    for qn, ds, fs, aud, ans, acc, exp, tr in listen_defs:
        exs.append(_ex(qn, "nghe_dien", f"Nghe và điền từ còn thiếu vào chỗ trống: „{ds}“", None, ans, exp, {
            "display_sentence": ds, "full_sentence": fs, "audio_text": aud, "translation": tr, "accepted_answers": acc,
        }))

    # =========================================================================
    # NHÓM 8: DỊCH CÂU VIỆT -> ĐỨC (8 câu: 73-80)
    # =========================================================================
    tr_vd_defs = [
        (73, "Dịch sang tiếng Đức: „Xin lỗi, khách sạn ở đâu ạ?“", "Entschuldigung, wo ist das Hotel?",
         ["Entschuldigung, wo ist das Hotel?", "Entschuldigung wo ist das Hotel"],
         "`das Hotel` (giống trung, Nominativ) → **Entschuldigung, wo ist das Hotel?**", "Xin lỗi, khách sạn ở đâu ạ?"),
        (74, "Dịch sang tiếng Đức: „Ngài hãy đi thẳng rồi rẽ trái.“ (dùng `Sie`)", "Gehen Sie geradeaus und dann links.",
         ["Gehen Sie geradeaus und dann links.", "Gehen Sie geradeaus, dann links.", "Gehen Sie geradeaus und links."],
         "Mệnh lệnh lịch sự `Gehen Sie` + `geradeaus` + `dann links` → **Gehen Sie geradeaus und dann links.**", "Ngài hãy đi thẳng rồi rẽ trái."),
        (75, "Dịch sang tiếng Đức: „Tôi muốn học tiếng Đức.“ (dùng `wollen`)", "Ich will Deutsch lernen.",
         ["Ich will Deutsch lernen.", "Ich will Deutsch lernen"],
         "`ich will` ở vị trí 2, nguyên mẫu `lernen` ở cuối câu → **Ich will Deutsch lernen.**", "Tôi muốn học tiếng Đức."),
        (76, "Dịch sang tiếng Đức: „Anh ấy phải làm việc hôm nay.“", "Er muss heute arbeiten.",
         ["Er muss heute arbeiten.", "Heute muss er arbeiten.", "Er muss heute arbeiten"],
         "`er muss` + `heute` + `arbeiten` → **Er muss heute arbeiten.**", "Anh ấy phải làm việc hôm nay."),
        (77, "Dịch sang tiếng Đức: „Bạn có thể giúp tôi không?“ (dùng `du`)", "Kannst du mir helfen?",
         ["Kannst du mir helfen?", "Kannst du mir bitte helfen?"],
         "`helfen` đi với Dativ (`mir`); câu hỏi đảo `Kannst` lên đầu → **Kannst du mir helfen?**", "Bạn có thể giúp tôi không?"),
        (78, "Dịch sang tiếng Đức: „Hôm qua tôi đã đi xem phim.“ (ins Kino)", "Gestern bin ich ins Kino gegangen.",
         ["Gestern bin ich ins Kino gegangen.", "Ich bin gestern ins Kino gegangen."],
         "`gehen` dùng `sein` (`ich bin`) + `gegangen` cuối câu → **Gestern bin ich ins Kino gegangen.**", "Hôm qua tôi đã đi xem phim."),
        (79, "Dịch sang tiếng Đức: „Chúng tôi đã ăn bánh ngọt.“ (Kuchen)", "Wir haben Kuchen gegessen.",
         ["Wir haben Kuchen gegessen.", "Wir haben einen Kuchen gegessen."],
         "`essen` dùng `haben` (`wir haben`) + `gegessen` → **Wir haben Kuchen gegessen.**", "Chúng tôi đã ăn bánh ngọt."),
        (80, "Dịch sang tiếng Đức: „Cô ấy đã chụp ảnh những bông hoa.“ (die Blumen)", "Sie hat die Blumen fotografiert.",
         ["Sie hat die Blumen fotografiert.", "Sie hat die Blumen fotografiert"],
         "`fotografieren` → **fotografiert** (không `ge-`) → **Sie hat die Blumen fotografiert.**", "Cô ấy đã chụp ảnh những bông hoa."),
    ]
    for qn, prm, ans, acc, exp, tr in tr_vd_defs:
        exs.append(_ex(qn, "dich_cau_vd", prm, None, ans, exp, {
            "translation": tr, "audio_text": ans, "accepted_answers": acc,
        }))

    # =========================================================================
    # NHÓM 9: DỊCH CÂU ĐỨC -> VIỆT (8 câu: 81-88)
    # =========================================================================
    tr_dv_defs = [
        (81, "Dịch sang tiếng Việt: „Nehmen Sie die erste Straße rechts, da ist die Post.“",
         "Ngài hãy rẽ vào con đường thứ nhất bên phải, kia là bưu điện.",
         ["Ngài hãy rẽ vào con đường thứ nhất bên phải, kia là bưu điện.", "Đi vào con đường đầu tiên bên phải, bưu điện ở đó.", "Ngài rẽ vào con đường đầu tiên bên phải, kia là bưu điện."],
         "`die erste Straße rechts` = con đường thứ nhất bên phải; `die Post` = bưu điện → **Ngài hãy rẽ vào con đường thứ nhất bên phải, kia là bưu điện.**",
         "Ngài hãy rẽ vào con đường thứ nhất bên phải, kia là bưu điện.",
         "Nehmen Sie die erste Straße rechts, da ist die Post."),
        (82, "Dịch sang tiếng Việt: „Mein Auto ist kaputt. Kannst du mich bitte abholen?“",
         "Xe ô tô của tôi bị hỏng. Bạn có thể đón tôi được không?",
         ["Xe ô tô của tôi bị hỏng. Bạn có thể đón tôi được không?", "Xe tôi hỏng rồi. Bạn đón tôi nhé?", "Ô tô của tôi bị hỏng. Bạn có thể đón tôi không?"],
         "`kaputt` = hỏng; `abholen` = đón → **Xe ô tô của tôi bị hỏng. Bạn có thể đón tôi được không?**",
         "Xe ô tô của tôi bị hỏng. Bạn có thể đón tôi được không?",
         "Mein Auto ist kaputt. Kannst du mich bitte abholen?"),
        (83, "Dịch sang tiếng Việt: „Das Ticket kostet 80 Euro. Das ist leider zu teuer für mich.“",
         "Chiếc vé giá 80 euro. Tiếc là quá đắt đối với tôi.",
         ["Chiếc vé giá 80 euro. Tiếc là quá đắt đối với tôi.", "Vé giá 80 euro. Thật tiếc là nó quá đắt với tôi.", "Vé giá tám mươi euro. Tiếc là quá đắt đối với tôi."],
         "`leider` = tiếc là; `zu teuer für mich` = quá đắt với tôi → **Chiếc vé giá 80 euro. Tiếc là quá đắt đối với tôi.**",
         "Chiếc vé giá 80 euro. Tiếc là quá đắt đối với tôi.",
         "Das Ticket kostet achtzig Euro. Das ist leider zu teuer für mich."),
        (84, "Dịch sang tiếng Việt: „Wir müssen heute früh schlafen, weil wir morgen eine Prüfung haben.“",
         "Hôm nay chúng tôi phải ngủ sớm vì ngày mai chúng tôi có một kỳ thi.",
         ["Hôm nay chúng tôi phải ngủ sớm vì ngày mai chúng tôi có một kỳ thi.", "Hôm nay chúng tôi phải đi ngủ sớm vì ngày mai có bài thi."],
         "`müssen ... schlafen` = phải ngủ; `eine Prüfung` = một kỳ thi → **Hôm nay chúng tôi phải ngủ sớm vì ngày mai chúng tôi có một kỳ thi.**",
         "Hôm nay chúng tôi phải ngủ sớm vì ngày mai chúng tôi có một kỳ thi.",
         "Wir müssen heute früh schlafen, weil wir morgen eine Prüfung haben."),
        (85, "Dịch sang tiếng Việt: „Seid ihr am Wochenende nach Berlin gefahren?“",
         "Cuối tuần các bạn đã đi Berlin phải không?",
         ["Cuối tuần các bạn đã đi Berlin phải không?", "Cuối tuần các bạn có đi đến Berlin không?", "Cuối tuần các bạn đã đi Berlin chưa?"],
         "Perfekt của `fahren` với ngôi `ihr` (`Seid ihr ... gefahren?`) → **Cuối tuần các bạn đã đi Berlin phải không?**",
         "Cuối tuần các bạn đã đi Berlin phải không?",
         "Seid ihr am Wochenende nach Berlin gefahren?"),
        (86, "Dịch sang tiếng Việt: „Meine Oma hat ihre Brille im Wohnzimmer gefunden.“",
         "Bà tôi đã tìm thấy cặp kính của bà trong phòng khách.",
         ["Bà tôi đã tìm thấy cặp kính của bà trong phòng khách.", "Bà của tôi đã tìm thấy kính trong phòng khách."],
         "`hat ... gefunden` = đã tìm thấy; `die Brille` = cặp kính → **Bà tôi đã tìm thấy cặp kính của bà trong phòng khách.**",
         "Bà tôi đã tìm thấy cặp kính của bà trong phòng khách.",
         "Meine Oma hat ihre Brille im Wohnzimmer gefunden."),
        (87, "Dịch sang tiếng Việt: „Haben Sie letzte Nacht gut geschlafen?“",
         "Đêm qua ngài có ngủ ngon không?",
         ["Đêm qua ngài có ngủ ngon không?", "Tối qua ông/bà ngủ có ngon không?", "Đêm qua ông bà có ngủ ngon không?"],
         "`letzte Nacht` = đêm qua; `haben ... geschlafen` = đã ngủ → **Đêm qua ngài có ngủ ngon không?**",
         "Đêm qua ngài có ngủ ngon không?",
         "Haben Sie letzte Nacht gut geschlafen?"),
        (88, "Dịch sang tiếng Việt: „Wann bist du nach Deutschland gekommen?“",
         "Bạn đã đến Đức khi nào?",
         ["Bạn đã đến Đức khi nào?", "Khi nào bạn sang Đức?", "Bạn đến Đức khi nào?"],
         "`Wann` = khi nào; `bist ... gekommen` = đã đến (Perfekt của `kommen`) → **Bạn đã đến Đức khi nào?**",
         "Bạn đã đến Đức khi nào?",
         "Wann bist du nach Deutschland gekommen?"),
    ]
    for qn, prm, ans, acc, exp, tr, aud in tr_dv_defs:
        exs.append(_ex(qn, "dich_cau_dv", prm, None, ans, exp, {
            "translation": tr, "audio_text": aud, "accepted_answers": acc,
        }))

    # =========================================================================
    # NHÓM 10: SẮP XẾP TỪ THÀNH CÂU (10 câu: 89-98)
    # =========================================================================
    order_defs = [
        (89, ["Sie", "über", "Gehen", "die Brücke", "geradeaus"], "Gehen Sie geradeaus über die Brücke.",
         ["Gehen Sie geradeaus über die Brücke."],
         "Mệnh lệnh lịch sự đưa `Gehen Sie` lên đầu: **Gehen Sie geradeaus über die Brücke.**", "Ngài hãy đi thẳng qua cây cầu."),
        (90, ["will", "in München", "Mein Bruder", "studieren"], "Mein Bruder will in München studieren.",
         ["Mein Bruder will in München studieren."],
         "`will` ở vị trí 2, `studieren` ở cuối câu: **Mein Bruder will in München studieren.**", "Anh trai tôi muốn học đại học ở München."),
        (91, ["muss", "Reis", "heute", "Ich", "kochen"], "Ich muss heute Reis kochen.",
         ["Ich muss heute Reis kochen.", "Heute muss ich Reis kochen."],
         "**Ich muss heute Reis kochen.** (`muss` vị trí 2, `kochen` cuối câu).", "Hôm nay tôi phải nấu cơm."),
        (92, ["Sie", "bitte", "Können", "wiederholen", "das"], "Können Sie das bitte wiederholen?",
         ["Können Sie das bitte wiederholen?"],
         "Câu hỏi Ja/Nein: **Können Sie das bitte wiederholen?**", "Ngài có thể vui lòng nhắc lại điều đó không?"),
        (93, ["hat", "eine Prüfung", "Julia", "gemacht", "heute"], "Julia hat heute eine Prüfung gemacht.",
         ["Julia hat heute eine Prüfung gemacht.", "Heute hat Julia eine Prüfung gemacht."],
         "`hat` ở vị trí 2, `gemacht` ở cuối câu: **Julia hat heute eine Prüfung gemacht.**", "Hôm nay Julia đã làm một bài thi."),
        (94, ["sind", "nach Italien", "Wir", "gefahren", "im Sommer"], "Wir sind im Sommer nach Italien gefahren.",
         ["Wir sind im Sommer nach Italien gefahren.", "Im Sommer sind wir nach Italien gefahren."],
         "`sind` ở vị trí 2, `gefahren` ở cuối câu: **Wir sind im Sommer nach Italien gefahren.**", "Mùa hè chúng tôi đã đi Ý."),
        (95, ["hat", "bei einer Bank", "Mein Vater", "gearbeitet"], "Mein Vater hat bei einer Bank gearbeitet.",
         ["Mein Vater hat bei einer Bank gearbeitet."],
         "**Mein Vater hat bei einer Bank gearbeitet.** (`gearbeitet` cuối câu).", "Bố tôi đã làm việc tại một ngân hàng."),
        (96, ["du", "den Test", "Hast", "dem Lehrer", "gegeben"], "Hast du dem Lehrer den Test gegeben?",
         ["Hast du dem Lehrer den Test gegeben?"],
         "Câu hỏi Ja/Nein: **Hast du dem Lehrer den Test gegeben?**", "Bạn đã nộp bài kiểm tra cho thầy giáo chưa?"),
        (97, ["haben", "Wir", "gesprochen", "mit Anna", "lange"], "Wir haben lange mit Anna gesprochen.",
         ["Wir haben lange mit Anna gesprochen."],
         "**Wir haben lange mit Anna gesprochen.** (`gesprochen` cuối câu).", "Chúng tôi đã nói chuyện rất lâu với Anna."),
        (98, ["ist", "ins Kino", "gestern", "gegangen", "Tom"], "Tom ist gestern ins Kino gegangen.",
         ["Tom ist gestern ins Kino gegangen.", "Gestern ist Tom ins Kino gegangen."],
         "**Tom ist gestern ins Kino gegangen.** (`ist` vị trí 2, `gegangen` cuối câu).", "Hôm qua Tom đã đi xem phim."),
    ]
    for qn, toks, ans, acc, exp, tr in order_defs:
        exs.append(_ex(qn, "sap_xep_cau", f"Sắp xếp các từ sau thành câu hoàn chỉnh:", None, ans, exp, {
            "tokens": toks, "translation": tr, "audio_text": ans, "accepted_answers": acc,
        }))

    # =========================================================================
    # NHÓM 11: PHÂN LOẠI der / die / das (4 câu: 99-102)
    # =========================================================================
    giong_defs = [
        (99, [("Bahnhof", "der", "nhà ga"), ("Kreuzung", "die", "ngã tư"), ("Kino", "das", "rạp chiếu phim"), ("Park", "der", "công viên")],
         "**der Bahnhof**, **die Kreuzung** (`-ung` → giống cái), **das Kino**, **der Park**."),
        (100, [("Brücke", "die", "cây cầu"), ("Hotel", "das", "khách sạn"), ("Fischmarkt", "der", "chợ cá"), ("Ampel", "die", "đèn giao thông")],
         "**die Brücke**, **das Hotel**, **der Fischmarkt**, **die Ampel**."),
        (101, [("Prüfung", "die", "kỳ thi"), ("Test", "der", "bài kiểm tra"), ("Ticket", "das", "vé"), ("Brille", "die", "cặp kính")],
         "**die Prüfung**, **der Test**, **das Ticket**, **die Brille**."),
        (102, [("Krankenhaus", "das", "bệnh viện"), ("Apotheke", "die", "hiệu thuốc"), ("Flughafen", "der", "sân bay"), ("Straße", "die", "con đường")],
         "**das Krankenhaus** (`das Haus`), **die Apotheke**, **der Flughafen**, **die Straße**."),
    ]
    for qn, items_t, exp in giong_defs:
        items = [{"word": w, "article": art, "meaning_vi": m} for w, art, m in items_t]
        ans = "; ".join(f"{w} = {art}" for w, art, _ in items_t)
        words_lbl = " | ".join(w for w, _, _ in items_t)
        tr = "; ".join(f"{art} {w} = {m}" for w, art, m in items_t)
        exs.append(_ex(qn, "phan_loai_giong", f"Xếp 4 danh từ vào đúng mạo từ: {words_lbl}", None, ans, exp, {
            "items": items, "translation": tr, "accepted_answers": [ans],
        }))

    # =========================================================================
    # NHÓM 12: TÌM LỖI VÀ SỬA CÂU (10 câu: 103-112)
    # =========================================================================
    err_defs = [
        (103, "Ich habe gestern ins Kino gegangen.", "Ich bin gestern ins Kino gegangen.",
         "`gehen` là động từ chuyển động → phải dùng `sein` (**bin**), không dùng `habe`. Câu đúng: **Ich bin gestern ins Kino gegangen.**",
         "Hôm qua tôi đã đi xem phim."),
        (104, "Sie hat die Blumen gefotografiert.", "Sie hat die Blumen fotografiert.",
         "Động từ đuôi `-ieren` không thêm `ge-` → **fotografiert**. Câu đúng: **Sie hat die Blumen fotografiert.**",
         "Cô ấy đã chụp ảnh những bông hoa."),
        (105, "Er willt nach Deutschland fliegen.", "Er will nach Deutschland fliegen.",
         "Ngôi `er` của `wollen` là **will** (không có `-t`). Câu đúng: **Er will nach Deutschland fliegen.**",
         "Anh ấy muốn bay sang Đức."),
        (106, "Wir haben nach Hamburg gefahren.", "Wir sind nach Hamburg gefahren.",
         "`fahren` chỉ chuyển động → dùng `sein` (**sind**). Câu đúng: **Wir sind nach Hamburg gefahren.**",
         "Chúng tôi đã đi đến Hamburg."),
        (107, "Ich muss heute lerne Deutsch.", "Ich muss heute Deutsch lernen.",
         "Có Modalverb `muss` thì động từ chính đứng cuối câu ở dạng nguyên mẫu (**lernen**). Câu đúng: **Ich muss heute Deutsch lernen.**",
         "Hôm nay tôi phải học tiếng Đức."),
        (108, "Ihr musst jetzt nach Hause gehen.", "Ihr müsst jetzt nach Hause gehen.",
         "Ngôi `ihr` của `müssen` có Umlaut → **müsst**. Câu đúng: **Ihr müsst jetzt nach Hause gehen.**",
         "Bây giờ các bạn phải về nhà."),
        (109, "Herr Meier hat Kuchen geessen.", "Herr Meier hat Kuchen gegessen.",
         "Partizip II của `essen` là **gegessen** (có chữ `g` ở giữa). Câu đúng: **Herr Meier hat Kuchen gegessen.**",
         "Ông Meier đã ăn bánh ngọt."),
        (110, "Ich habe bei einer Bank gearbeitt.", "Ich habe bei einer Bank gearbeitet.",
         "Gốc `arbeit-` tận cùng `-t` phải thêm `-et` → **gearbeitet**. Câu đúng: **Ich habe bei einer Bank gearbeitet.**",
         "Tôi đã làm việc tại một ngân hàng."),
        (111, "Sind Sie gut geschlafen?", "Haben Sie gut geschlafen?",
         "`schlafen` dùng trợ động từ `haben` (**Haben**). Câu đúng: **Haben Sie gut geschlafen?**",
         "Ngài có ngủ ngon không?"),
        (112, "Gehen Sie geradeaus, dann die zwei Straße links.", "Gehen Sie geradeaus, dann die zweite Straße links.",
         "Phải dùng số thứ tự **zweite** (`die zweite Straße`). Câu đúng: **Gehen Sie geradeaus, dann die zweite Straße links.**",
         "Ngài đi thẳng, sau đó rẽ vào con đường thứ hai bên trái."),
    ]
    for qn, wrong_s, right_s, exp, tr in err_defs:
        exs.append(_ex(qn, "tim_loi_sai", f"Câu sai: „{wrong_s}“ Hãy sửa lại cho đúng.", None, right_s, exp, {
            "wrong_sentence": wrong_s, "translation": tr, "audio_text": right_s, "accepted_answers": [right_s, right_s.rstrip(".?")],
        }))

    # =========================================================================
    # NHÓM 13: ĐỌC HIỂU ĐÚNG / SAI — RICHTIG / FALSCH (6 câu: 113-118)
    # =========================================================================
    pass_a = "Am Samstag will Lukas das Konzert in der Stadt sehen. Ein Ticket kostet 75 Euro, aber er hat genug Geld. Leider ist sein Auto kaputt. Deshalb muss er mit dem Bus zum Bahnhof fahren. Vom Bahnhof geht er geradeaus über die Brücke und an der Kreuzung links. Da ist die Konzerthalle."
    pass_a_spk = "Am Samstag will Lukas das Konzert in der Stadt sehen. Ein Ticket kostet fünfundsiebzig Euro, aber er hat genug Geld. Leider ist sein Auto kaputt. Deshalb muss er mit dem Bus zum Bahnhof fahren. Vom Bahnhof geht er geradeaus über die Brücke und an der Kreuzung links. Da ist die Konzerthalle."
    pass_a_vi = "Thứ Bảy Lukas muốn xem buổi hòa nhạc trong thành phố. Một chiếc vé giá 75 euro, nhưng cậu ấy có đủ tiền. Tiếc là xe ô tô của cậu ấy bị hỏng. Vì vậy cậu ấy phải đi xe buýt ra nhà ga. Từ nhà ga cậu ấy đi thẳng qua cầu và ở ngã tư rẽ trái. Kia là nhà hát hòa nhạc."

    pass_b = "Letzte Woche ist Anna nach Wien gefahren. Sie hat dort ihre Freundin Maria besucht. Zusammen haben sie ein Museum besucht und viele alte Häuser fotografiert. Am Abend sind sie in ein Restaurant gegangen und haben Suppe und Kuchen gegessen. Anna hat sehr gut geschlafen."
    pass_b_vi = "Tuần trước Anna đã đi Viên. Cô ấy đã thăm bạn gái Maria ở đó. Họ đã cùng nhau thăm một bảo tàng và chụp ảnh nhiều ngôi nhà cổ. Buổi tối họ đã đi vào một nhà hàng và ăn súp cùng bánh ngọt. Anna đã ngủ rất ngon."

    ds_items = [
        (113, pass_a, pass_a_spk, pass_a_vi, "Das Ticket ist zu teuer für Lukas.", "Falsch",
         "**Falsch** — đoạn văn nói `er hat genug Geld` (cậu ấy có đủ tiền).", "Chiếc vé quá đắt đối với Lukas."),
        (114, pass_a, pass_a_spk, pass_a_vi, "Lukas fährt mit dem Auto zum Bahnhof.", "Falsch",
         "**Falsch** — xe ô tô của cậu ấy bị hỏng (`sein Auto ist kaputt`), nên cậu ấy phải đi bằng xe buýt (`mit dem Bus`).", "Lukas lái ô tô ra nhà ga."),
        (115, pass_a, pass_a_spk, pass_a_vi, "Vom Bahnhof muss Lukas über die Brücke gehen.", "Richtig",
         "**Richtig** — đoạn văn ghi rõ `Vom Bahnhof geht er geradeaus über die Brücke`.", "Từ nhà ga Lukas phải đi qua cây cầu."),
        (116, pass_b, pass_b, pass_b_vi, "Anna ist letzte Woche nach Berlin gefahren.", "Falsch",
         "**Falsch** — đoạn văn nói Anna đã đi **Wien** (`nach Wien gefahren`), không phải Berlin.", "Tuần trước Anna đã đi Berlin."),
        (117, pass_b, pass_b, pass_b_vi, "Anna und Maria haben alte Häuser fotografiert.", "Richtig",
         "**Richtig** — đoạn văn ghi rõ `viele alte Häuser fotografiert`.", "Anna và Maria đã chụp ảnh những ngôi nhà cổ."),
        (118, pass_b, pass_b, pass_b_vi, "Am Abend haben sie im Restaurant gegessen.", "Richtig",
         "**Richtig** — `Am Abend sind sie in ein Restaurant gegangen und haben Suppe und Kuchen gegessen.`", "Buổi tối họ đã ăn ở nhà hàng."),
    ]
    for qn, rt, rt_spk, r_vi, stmt, ans, exp, tr in ds_items:
        exs.append(_ex(qn, "dung_sai", f"Đọc đoạn văn và chọn Richtig hoặc Falsch cho mệnh đề: „{stmt}“", ["Richtig", "Falsch"], ans, exp, {
            "reading_text": rt, "reading_translation": r_vi, "translation": tr, "audio_text": rt_spk, "accepted_answers": [ans],
        }))

    # =========================================================================
    # NHÓM 14: SẮP XẾP HỘI THOẠI (4 câu: 119-122)
    # =========================================================================
    ht_items = [
        (119, "Sắp xếp các lượt lời thành hội thoại đúng (Tình huống: hỏi đường đến hiệu thuốc):",
         [
             {"speaker": "A", "de": "Entschuldigung, ich suche eine Apotheke.", "vi": "Xin lỗi, tôi đang tìm một hiệu thuốc.", "speak": "Entschuldigung, ich suche eine Apotheke."},
             {"speaker": "B", "de": "Das ist ganz einfach. Gehen Sie hier geradeaus.", "vi": "Rất đơn giản. Ngài đi thẳng ở đây.", "speak": "Das ist ganz einfach. Gehen Sie hier geradeaus."},
             {"speaker": "A", "de": "Und dann?", "vi": "Và sau đó?", "speak": "Und dann?"},
             {"speaker": "B", "de": "An der Ampel gehen Sie rechts. Da sehen Sie die Apotheke.", "vi": "Ở đèn giao thông ngài rẽ phải. Ngài sẽ thấy hiệu thuốc.", "speak": "An der Ampel gehen Sie rechts. Da sehen Sie die Apotheke."},
             {"speaker": "A", "de": "Vielen Dank!", "vi": "Cảm ơn rất nhiều!", "speak": "Vielen Dank!"},
         ],
         "Hỏi đường → chỉ bước 1 → hỏi tiếp → chỉ bước 2 → cảm ơn. Thứ tự: **1 → 2 → 3 → 4 → 5**."),
        (120, "Sắp xếp các lượt lời thành hội thoại đúng (Tình huống: nhờ bạn đón):",
         [
             {"speaker": "Lan", "de": "Hallo Tom, kannst du mich heute Abend abholen?", "vi": "Chào Tom, tối nay bạn đón mình được không?", "speak": "Hallo Tom, kannst du mich heute Abend abholen?"},
             {"speaker": "Tom", "de": "Warum? Wo ist dein Auto?", "vi": "Sao vậy? Xe của bạn đâu?", "speak": "Warum? Wo ist dein Auto?"},
             {"speaker": "Lan", "de": "Mein Auto ist leider kaputt.", "vi": "Xe mình tiếc là bị hỏng rồi.", "speak": "Mein Auto ist leider kaputt."},
             {"speaker": "Tom", "de": "Kein Problem! Um wie viel Uhr soll ich kommen?", "vi": "Không vấn đề gì! Mấy giờ mình nên đến?", "speak": "Kein Problem! Um wie viel Uhr soll ich kommen?"},
             {"speaker": "Lan", "de": "Um 19 Uhr am Bahnhof. Danke dir!", "vi": "Lúc 19 giờ ở nhà ga. Cảm ơn bạn!", "speak": "Um neunzehn Uhr am Bahnhof. Danke dir!"},
         ],
         "Nhờ đón → hỏi lý do → giải thích xe hỏng → đồng ý và hỏi giờ → báo giờ và cảm ơn. Thứ tự: **1 → 2 → 3 → 4 → 5**."),
        (121, "Sắp xếp các lượt lời thành hội thoại đúng (Tình huống: hỏi thăm cuối tuần):",
         [
             {"speaker": "A", "de": "Hallo Paul! Was hast du am Wochenende gemacht?", "vi": "Chào Paul! Cuối tuần bạn đã làm gì?", "speak": "Hallo Paul! Was hast du am Wochenende gemacht?"},
             {"speaker": "B", "de": "Ich bin mit meiner Familie nach Hamburg gefahren.", "vi": "Mình đã đi Hamburg cùng gia đình.", "speak": "Ich bin mit meiner Familie nach Hamburg gefahren."},
             {"speaker": "A", "de": "Cool! Habt ihr den Fischmarkt besucht?", "vi": "Tuyệt quá! Các bạn có thăm chợ cá không?", "speak": "Cool! Habt ihr den Fischmarkt besucht?"},
             {"speaker": "B", "de": "Ja, wir haben dort Fisch gegessen und viele Fotos gemacht.", "vi": "Có, bọn mình đã ăn cá ở đó và chụp nhiều ảnh.", "speak": "Ja, wir haben dort Fisch gegessen und viele Fotos gemacht."},
             {"speaker": "A", "de": "Das klingt super!", "vi": "Nghe tuyệt thật đấy!", "speak": "Das klingt super!"},
         ],
         "Hỏi cuối tuần → trả lời đi Hamburg → hỏi chi tiết → kể hoạt động → khen ngợi. Thứ tự: **1 → 2 → 3 → 4 → 5**."),
        (122, "Sắp xếp các lượt lời thành hội thoại đúng (Tình huống: rủ đi học bài / xem phim):",
         [
             {"speaker": "A", "de": "Willst du heute Nachmittag ins Kino gehen?", "vi": "Chiều nay bạn có muốn đi xem phim không?", "speak": "Willst du heute Nachmittag ins Kino gehen?"},
             {"speaker": "B", "de": "Ich will gern, aber ich kann leider nicht.", "vi": "Mình rất muốn, nhưng tiếc là mình không thể.", "speak": "Ich will gern, aber ich kann leider nicht."},
             {"speaker": "A", "de": "Warum kannst du nicht?", "vi": "Tại sao bạn không thể?", "speak": "Warum kannst du nicht?"},
             {"speaker": "B", "de": "Morgen habe ich eine Deutschprüfung. Ich muss lernen.", "vi": "Ngày mai mình có kỳ thi tiếng Đức. Mình phải học bài.", "speak": "Morgen habe ich eine Deutschprüfung. Ich muss lernen."},
             {"speaker": "A", "de": "Ach so! Dann viel Erfolg morgen!", "vi": "À ra vậy! Vậy chúc bạn ngày mai thi tốt nhé!", "speak": "Ach so! Dann viel Erfolg morgen!"},
         ],
         "Rủ đi chơi → từ chối lịch sự → hỏi lý do → giải thích phải ôn thi → chúc thi tốt. Thứ tự: **1 → 2 → 3 → 4 → 5**."),
    ]
    for qn, prm, lines, exp in ht_items:
        tr = " / ".join(l["vi"] for l in lines)
        aud = " ".join(l["speak"] for l in lines)
        exs.append(_ex(qn, "hoi_thoai_sap_xep", prm, None, "1 → 2 → 3 → 4 → 5", exp, {
            "lines": lines, "translation": tr, "audio_text": aud, "accepted_answers": ["1 → 2 → 3 → 4 → 5"],
        }))

    # =========================================================================
    # NHÓM 15: PHÂN LOẠI haben / sein (8 câu: 123-130)
    # =========================================================================
    hs_ex_defs = [
        (123, "Chọn trợ động từ Perfekt đúng (`haben` hay `sein`) cho 4 động từ (`gehen, essen, fahren, hören`):",
         [
             ("gehen (đi bộ)", "gehen", "sein", "sein", "`gehen` chỉ chuyển động (từ A → B) → **sein**.", "đi bộ"),
             ("essen (ăn)", "essen", "haben", "haben", "`essen` có tân ngữ, không chuyển động → **haben**.", "ăn"),
             ("fahren (đi xe)", "fahren", "sein", "sein", "`fahren` chỉ chuyển động bằng xe → **sein**.", "đi xe"),
             ("hören (nghe)", "hören", "haben", "haben", "`hören` không chuyển động → **haben**.", "nghe"),
         ],
         "`gehen, fahren` chỉ chuyển động → **sein**; `essen, hören` → **haben**. Đáp án: **a) sein; b) haben; c) sein; d) haben**."),
        (124, "Chọn trợ động từ Perfekt đúng (`haben` hay `sein`) cho 4 động từ (`laufen, finden, kommen, sprechen`):",
         [
             ("laufen (chạy)", "laufen", "sein", "sein", "`laufen` chỉ chuyển động → **sein**.", "chạy"),
             ("finden (tìm thấy)", "finden", "haben", "haben", "`finden` có tân ngữ Akkusativ → **haben**.", "tìm thấy"),
             ("kommen (đến)", "kommen", "sein", "sein", "`kommen` chỉ chuyển động tới điểm đến → **sein**.", "đến"),
             ("sprechen (nói chuyện)", "sprechen", "haben", "haben", "`sprechen` không chuyển vị trí → **haben**.", "nói chuyện"),
         ],
         "`laufen, kommen` chỉ chuyển động → **sein**; `finden, sprechen` → **haben**. Đáp án: **a) sein; b) haben; c) sein; d) haben**."),
        (125, "Chọn trợ động từ Perfekt đúng (`haben` hay `sein`) cho 4 động từ (`schlafen, lesen, fliegen, geben`):",
         [
             ("schlafen (ngủ)", "schlafen", "haben", "haben", "`schlafen` là trạng thái tĩnh → **haben**.", "ngủ"),
             ("lesen (đọc)", "lesen", "haben", "haben", "`lesen` có tân ngữ → **haben**.", "đọc"),
             ("fliegen (bay)", "fliegen", "sein", "sein", "`fliegen` chỉ chuyển động trên không → **sein**.", "bay"),
             ("geben (đưa)", "geben", "haben", "haben", "`geben` có tân ngữ → **haben**.", "đưa"),
         ],
         "Chỉ `fliegen` chỉ chuyển động → **sein**; `schlafen, lesen, geben` → **haben**. Đáp án: **a) haben; b) haben; c) sein; d) haben**."),
        (126, "Chọn trợ động từ Perfekt đúng (`haben` hay `sein`) cho 4 động từ (`arbeiten, fotografieren, bleiben, lernen`):",
         [
             ("arbeiten (làm việc)", "arbeiten", "haben", "haben", "`arbeiten` không chuyển đổi vị trí → **haben**.", "làm việc"),
             ("fotografieren (chụp ảnh)", "fotografieren", "haben", "haben", "`fotografieren` có tân ngữ → **haben**.", "chụp ảnh"),
             ("bleiben (ở lại)", "bleiben", "sein", "sein", "`bleiben` là ngoại lệ bắt buộc dùng **sein**.", "ở lại"),
             ("lernen (học)", "lernen", "haben", "haben", "`lernen` không chuyển động → **haben**.", "học"),
         ],
         "`bleiben` là ngoại lệ bắt buộc dùng **sein**; 3 động từ còn lại dùng **haben**. Đáp án: **a) haben; b) haben; c) sein; d) haben**."),
        (127, "Chọn trợ động từ Perfekt đúng (`haben` hay `sein`) cho 4 câu (`gegangen, gelesen, gehört, gefahren`):",
         [
             ("Ich ___ ins Kino gegangen.", "gehen", "sein", "bin", "`gegangen` (`gehen`) chỉ chuyển động → **sein** (`bin`).", "Tôi đã đi xem phim."),
             ("Er ___ ein Buch gelesen.", "lesen", "haben", "hat", "`gelesen` (`lesen`) có tân ngữ `ein Buch` → **haben** (`hat`).", "Anh ấy đã đọc sách."),
             ("Wir ___ Musik gehört.", "hören", "haben", "haben", "`gehört` (`hören`) không chuyển động → **haben** (`haben`).", "Chúng tôi đã nghe nhạc."),
             ("Sie ___ nach Bonn gefahren.", "fahren", "sein", "sind", "`gefahren` (`fahren`) chỉ chuyển động → **sein** (`sind`).", "Họ đã đi Bonn."),
         ],
         "`gegangen, gefahren` → **sein**; `gelesen, gehört` → **haben**. Đáp án: **a) sein; b) haben; c) haben; d) sein**."),
        (128, "Chọn trợ động từ Perfekt đúng (`haben` hay `sein`) cho 4 câu (`gelaufen, geschlafen, gefunden, gekommen`):",
         [
             ("Ihr ___ zur Schule gelaufen.", "laufen", "sein", "seid", "`gelaufen` (`laufen`) chỉ chuyển động → **sein** (`seid`).", "Các bạn đã chạy đến trường."),
             ("Du ___ gut geschlafen.", "schlafen", "haben", "hast", "`geschlafen` (`schlafen`) là trạng thái tĩnh → **haben** (`hast`).", "Bạn đã ngủ ngon."),
             ("Anna ___ die Brille gefunden.", "finden", "haben", "hat", "`gefunden` (`finden`) có tân ngữ `die Brille` → **haben** (`hat`).", "Anna đã tìm thấy kính."),
             ("Wann ___ du gekommen?", "kommen", "sein", "bist", "`gekommen` (`kommen`) chỉ chuyển động → **sein** (`bist`).", "Bạn đến khi nào?"),
         ],
         "`gelaufen, gekommen` → **sein**; `geschlafen, gefunden` → **haben**. Đáp án: **a) sein; b) haben; c) haben; d) sein**."),
        (129, "Chọn trợ động từ Perfekt đúng (`haben` hay `sein`) cho 4 câu (`gesprochen, gearbeitet, abgefahren, gegessen`):",
         [
             ("Wir ___ mit dem Lehrer gesprochen.", "sprechen", "haben", "haben", "`gesprochen` (`sprechen`) không đổi vị trí → **haben** (`haben`).", "Chúng tôi đã nói chuyện với thầy."),
             ("Ich ___ bei einer Bank gearbeitet.", "arbeiten", "haben", "habe", "`gearbeitet` (`arbeiten`) không đổi vị trí → **haben** (`habe`).", "Tôi đã làm việc ở ngân hàng."),
             ("Der Bus ___ um 8 Uhr abgefahren.", "abfahren", "sein", "ist", "`abgefahren` (`abfahren`) chỉ chuyển động → **sein** (`ist`).", "Xe buýt đã khởi hành lúc 8 giờ."),
             ("Er ___ Kuchen gegessen.", "essen", "haben", "hat", "`gegessen` (`essen`) có tân ngữ `Kuchen` → **haben** (`hat`).", "Anh ấy đã ăn bánh."),
         ],
         "`abgefahren` (`abfahren`) chỉ chuyển động → **sein**; còn lại dùng **haben**. Đáp án: **a) haben; b) haben; c) sein; d) haben**."),
        (130, "Chọn trợ động từ Perfekt đúng (`haben` hay `sein`) cho 4 câu (`studiert, gegangen, gemacht, aufgestanden`):",
         [
             ("Meine Schwester ___ in Berlin studiert.", "studieren", "haben", "hat", "`studiert` (`studieren`) không đổi vị trí → **haben** (`hat`).", "Chị tôi đã học đại học ở Berlin."),
             ("Wir ___ im Park spazieren gegangen.", "gehen", "sein", "sind", "`gegangen` (`gehen`) chỉ chuyển động → **sein** (`sind`).", "Chúng tôi đã đi dạo ở công viên."),
             ("___ du die Prüfung gemacht?", "machen", "haben", "Hast", "`gemacht` (`machen`) có tân ngữ `die Prüfung` → **haben** (`Hast`).", "Bạn đã thi chưa?"),
             ("Die Kinder ___ früh aufgestanden.", "aufstehen", "sein", "sind", "`aufgestanden` (`aufstehen`) là thay đổi trạng thái → **sein** (`sind`).", "Bọn trẻ đã dậy sớm."),
         ],
         "`gegangen` (chuyển động), `aufgestanden` (đổi trạng thái) → **sein**; `studiert, gemacht` → **haben**. Đáp án: **a) haben; b) sein; c) haben; d) sein**."),
    ]
    for qn, prm, row_tuples, exp in hs_ex_defs:
        items = [{
            "sentence": s, "verb": v, "aux": aux, "aux_form": af, "reason_vi": r_vi, "translation_vi": tr_vi,
        } for s, v, aux, af, r_vi, tr_vi in row_tuples]
        ans = "; ".join(f"{'abcd'[i]}) {row_tuples[i][2]}" for i in range(4))
        plain = ", ".join(row_tuples[i][2] for i in range(4))
        tr = "; ".join(row_tuples[i][5] for i in range(4))
        exs.append(_ex(qn, "chon_haben_sein", prm, None, ans, exp, {
            "items": items, "translation": tr, "accepted_answers": [ans, plain],
        }))

    # =========================================================================
    # NHÓM 16: THÀNH LẬP PARTIZIP II (8 câu: 131-138)
    # =========================================================================
    pii_ex_defs = [
        (131, "machen", "Was hast du gestern ___?", "Was hast du gestern gemacht?", "gemacht",
         "Quy tắc: `ge + mach + t` → **gemacht**.", "Hôm qua bạn đã làm gì?"),
        (132, "arbeiten", "Mein Vater hat am Samstag ___.", "Mein Vater hat am Samstag gearbeitet.", "gearbeitet",
         "Gốc tận cùng `-t` → `ge + arbeit + et` → **gearbeitet**.", "Thứ Bảy bố tôi đã làm việc."),
        (133, "fotografieren", "Wir haben den Bahnhof ___.", "Wir haben den Bahnhof fotografiert.", "fotografiert",
         "Đuôi `-ieren` không có `ge-` → **fotografiert**.", "Chúng tôi đã chụp ảnh nhà ga."),
        (134, "fahren", "Seid ihr mit dem Zug ___?", "Seid ihr mit dem Zug gefahren?", "gefahren",
         "Bất quy tắc → **gefahren**.", "Các bạn đã đi bằng tàu hỏa phải không?"),
        (135, "kommen", "Der Bus ist pünktlich ___.", "Der Bus ist pünktlich gekommen.", "gekommen",
         "Bất quy tắc → **gekommen**.", "Xe buýt đã đến đúng giờ."),
        (136, "essen", "Habt ihr schon zu Abend ___?", "Habt ihr schon zu Abend gegessen?", "gegessen",
         "Bất quy tắc (có `g` ở giữa) → **gegessen**.", "Các bạn đã ăn tối chưa?"),
        (137, "sprechen", "Ich habe gestern mit meiner Oma ___.", "Ich habe gestern mit meiner Oma gesprochen.", "gesprochen",
         "Bất quy tắc (`e → o`) → **gesprochen**.", "Hôm qua tôi đã nói chuyện với bà của tôi."),
        (138, "gehen", "Meine Freunde sind ins Restaurant ___.", "Meine Freunde sind ins Restaurant gegangen.", "gegangen",
         "Bất quy tắc → **gegangen**.", "Bạn bè của tôi đã đi vào nhà hàng."),
    ]
    for qn, inf, sent, full_s, ans, exp, tr in pii_ex_defs:
        exs.append(_ex(qn, "chia_partizip_ii", f"Viết Partizip II của **`{inf}`**: „{sent}“", None, ans, exp, {
            "sentence": sent, "infinitive": inf, "translation": tr, "audio_text": full_s, "accepted_answers": [ans],
        }))

    # =========================================================================
    # NHÓM 17: NHÌN BẢN ĐỒ CHỈ ĐƯỜNG (6 câu: 139-144)
    # =========================================================================
    map_ex_defs = [
        (139, "map_kino", "das Kino",
         "Bản đồ: Đi thẳng, qua cây cầu, thấy công viên rồi rẽ trái. Đích đến là **das Kino**. Chọn câu mô tả đúng:",
         ["Gehen Sie geradeaus über die Brücke und am Park links.", "Gehen Sie links über die Brücke und am Park rechts.", "Gehen Sie rechts über die Brücke und geradeaus.", "Gehen Sie zurück zum Park."],
         "Gehen Sie geradeaus über die Brücke und am Park links.",
         "Ngài đi thẳng qua cây cầu và ở công viên thì rẽ trái.",
         "Mũi tên đi thẳng (`geradeaus`), qua cầu (`über die Brücke`), rồi rẽ trái ở công viên (`am Park links`) → **Gehen Sie geradeaus über die Brücke und am Park links.**"),
        (140, "map_bahnhof", "der Bahnhof",
         "Bản đồ: Rẽ phải ngay đầu đường, sau đó rẽ trái là tới **der Bahnhof**. Chọn câu đúng:",
         ["Gehen Sie links und dann rechts.", "Gehen Sie rechts und dann links.", "Gehen Sie immer geradeaus.", "Gehen Sie rechts und wieder rechts."],
         "Gehen Sie rechts und dann links.",
         "Ngài rẽ phải rồi sau đó rẽ trái.",
         "Mũi tên rẽ phải trước (`rechts`), sau đó rẽ trái (`dann links`) → **Gehen Sie rechts und dann links.**"),
        (141, "map_hotel", "das Hotel",
         "Bản đồ: Đi thẳng gặp công viên, rẽ trái rồi ngay lập tức rẽ phải lại là tới **das Hotel**. Chọn câu đúng:",
         ["Gehen Sie geradeaus, dann links und gleich wieder rechts.", "Gehen Sie geradeaus, dann rechts und gleich wieder links.", "Gehen Sie links, dann geradeaus.", "Gehen Sie rechts, dann geradeaus."],
         "Gehen Sie geradeaus, dann links und gleich wieder rechts.",
         "Ngài đi thẳng, sau đó rẽ trái rồi ngay lập tức rẽ phải lại.",
         "Khớp chính xác 3 bước trên bản đồ: `geradeaus → links → gleich wieder rechts` → **Gehen Sie geradeaus, dann links und gleich wieder rechts.**"),
        (142, "map_post", "die Post",
         "Bản đồ: Ở ngã tư rẽ phải, đi qua ngã tư thứ nhất, rẽ vào con đường thứ hai bên phải để tới **die Post**. Chọn câu đúng:",
         ["An der Kreuzung rechts, dann die erste Straße rechts.", "An der Kreuzung links, dann die zweite Straße links.", "An der Kreuzung rechts, dann die zweite Straße rechts.", "Immer geradeaus bis zur Post."],
         "An der Kreuzung rechts, dann die zweite Straße rechts.",
         "Ở ngã tư rẽ phải, sau đó rẽ vào con đường thứ hai bên phải.",
         "Ở ngã tư rẽ phải, con đường thứ hai bên phải là `die zweite Straße rechts` → **An der Kreuzung rechts, dann die zweite Straße rechts.**"),
        (143, "map_fischmarkt", "der Fischmarkt",
         "Bản đồ: Ngay đây rẽ trái, đi thẳng dọc con đường, rồi rẽ phải là tới **der Fischmarkt**. Chọn câu đúng:",
         ["Hier gleich rechts, dann geradeaus, dann links.", "Hier gleich links, dann geradeaus, dann rechts.", "Hier geradeaus, dann links.", "Hier gleich links, dann wieder links."],
         "Hier gleich links, dann geradeaus, dann rechts.",
         "Ngay đây rẽ trái, sau đó đi thẳng, rồi rẽ phải.",
         "Khớp lộ trình: `gleich links → geradeaus → rechts` → **Hier gleich links, dann geradeaus, dann rechts.**"),
        (144, "map_apotheke", "die Apotheke",
         "Bản đồ: Đi thẳng đến đèn giao thông (`Ampel`), sau đó rẽ trái là thấy **die Apotheke**. Chọn câu đúng:",
         ["Gehen Sie geradeaus bis zur Ampel, dann links.", "Gehen Sie links bis zur Ampel, dann rechts.", "Gehen Sie über die Brücke, dann rechts.", "Gehen Sie geradeaus bis zur Ampel, dann rechts."],
         "Gehen Sie geradeaus bis zur Ampel, dann links.",
         "Ngài đi thẳng đến đèn giao thông, sau đó rẽ trái.",
         "Đi thẳng đến đèn giao thông (`bis zur Ampel`) rồi rẽ trái (`dann links`) → **Gehen Sie geradeaus bis zur Ampel, dann links.**"),
    ]
    for qn, mid, tgt, prm, opts, ans, tr, exp in map_ex_defs:
        exs.append(_ex(qn, "ban_do_chi_duong", prm, opts, ans, exp, {
            "map_id": mid, "target": tgt, "translation": tr, "audio_text": ans, "accepted_answers": [ans],
        }))

    # =========================================================================
    # NHÓM 18: CHUYỂN ĐỔI CÂU SANG MODALVERB HOẶC PERFEKT (6 câu: 145-150)
    # =========================================================================
    conv_defs = [
        (145, "Ich lerne Deutsch.", "Thêm động từ khuyết wollen",
         "Thêm động từ khuyết **`wollen`**: „Ich lerne Deutsch.“",
         "Ich will Deutsch lernen.", ["Ich will Deutsch lernen.", "Ich will Deutsch lernen"],
         "Chia `wollen` ngôi `ich` (**will**) ở vị trí 2, đưa `lernen` về nguyên mẫu cuối câu → **Ich will Deutsch lernen.**",
         "Tôi muốn học tiếng Đức."),
        (146, "Er kocht heute Reis.", "Thêm động từ khuyết müssen",
         "Thêm động từ khuyết **`müssen`**: „Er kocht heute Reis.“",
         "Er muss heute Reis kochen.", ["Er muss heute Reis kochen.", "Heute muss er Reis kochen.", "Er muss heute Reis kochen"],
         "Chia `müssen` ngôi `er` (**muss**) ở vị trí 2, đưa `kochen` về cuối câu → **Er muss heute Reis kochen.**",
         "Hôm nay anh ấy phải nấu cơm."),
        (147, "Du holst mich heute Abend ab.", "Thêm động từ khuyết können",
         "Thêm động từ khuyết **`können`**: „Du holst mich heute Abend ab.“",
         "Du kannst mich heute Abend abholen.", ["Du kannst mich heute Abend abholen.", "Heute Abend kannst du mich abholen.", "Du kannst mich heute Abend abholen"],
         "`können` ngôi `du` (**kannst**); động từ tách `abholen` viết liền nguyên mẫu ở cuối câu → **Du kannst mich heute Abend abholen.**",
         "Tối nay bạn có thể đón tôi."),
        (148, "Wir fahren nach Hamburg.", "Chuyển sang thì Perfekt",
         "Chuyển sang thì **Perfekt**: „Wir fahren nach Hamburg.“",
         "Wir sind nach Hamburg gefahren.", ["Wir sind nach Hamburg gefahren.", "Wir sind nach Hamburg gefahren"],
         "`fahren` dùng `sein` (**sind**) + Partizip II **gefahren** → **Wir sind nach Hamburg gefahren.**",
         "Chúng tôi đã đi đến Hamburg."),
        (149, "Julia macht eine Prüfung.", "Chuyển sang thì Perfekt",
         "Chuyển sang thì **Perfekt**: „Julia macht eine Prüfung.“",
         "Julia hat eine Prüfung gemacht.", ["Julia hat eine Prüfung gemacht.", "Julia hat eine Prüfung gemacht"],
         "`machen` dùng `haben` (**hat**) + Partizip II **gemacht** → **Julia hat eine Prüfung gemacht.**",
         "Julia đã làm một bài thi."),
        (150, "Sie fotografiert die Blumen.", "Chuyển sang thì Perfekt",
         "Chuyển sang thì **Perfekt**: „Sie fotografiert die Blumen.“",
         "Sie hat die Blumen fotografiert.", ["Sie hat die Blumen fotografiert.", "Sie hat die Blumen fotografiert"],
         "`fotografieren` dùng `haben` (**hat**) + Partizip II **fotografiert** (không `ge-`) → **Sie hat die Blumen fotografiert.**",
         "Cô ấy đã chụp ảnh những bông hoa."),
    ]
    for qn, src, instr, prm, ans, acc, exp, tr in conv_defs:
        exs.append(_ex(qn, "chuyen_doi_modal_perfekt", prm, None, ans, exp, {
            "source_sentence": src, "instruction": instr, "translation": tr, "audio_text": ans, "accepted_answers": acc,
        }))

    return exs


def seed_lesson_16():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("PRAGMA table_info(exercises);")
    columns = [col["name"] for col in cursor.fetchall()]
    if "extra_data" not in columns:
        cursor.execute("ALTER TABLE exercises ADD COLUMN extra_data TEXT;")

    cursor.execute("SELECT id FROM levels WHERE code = 'A1';")
    level_a1 = cursor.fetchone()
    if not level_a1:
        print("Không tìm thấy cấp độ A1 trong database!")
        conn.close()
        return

    a1_id = level_a1["id"]
    lesson_title = "Bài 16: Ôn tập A1 — Wegbeschreibung, Modalverben (wollen, müssen, können) & Perfekt (haben / sein)"
    grammar_html = build_grammar_html()

    # Kiểm tra Bài 16 đã tồn tại chưa theo tiêu đề (tránh đụng Bài 1-15)
    cursor.execute(
        "SELECT id, title FROM lessons WHERE level_id = ? AND title LIKE '%Bài 16%' ORDER BY id LIMIT 1;",
        (a1_id,),
    )
    existing_b16 = cursor.fetchone()
    if existing_b16:
        lesson_id = existing_b16["id"]
        cursor.execute(
            "UPDATE lessons SET level_id = ?, title = ?, grammar_content = ? WHERE id = ?;",
            (a1_id, lesson_title, grammar_html, lesson_id),
        )
    else:
        cursor.execute("SELECT COALESCE(MAX(id), 29) + 1 AS next_id FROM lessons;")
        next_id_row = cursor.fetchone()
        lesson_id = max(30, int(next_id_row["next_id"]))
        cursor.execute(
            "INSERT INTO lessons (id, level_id, title, grammar_content) VALUES (?, ?, ?, ?);",
            (lesson_id, a1_id, lesson_title, grammar_html),
        )

    # Chỉ xóa dữ liệu của Bài 16
    cursor.execute("DELETE FROM vocabularies WHERE lesson_id = ?;", (lesson_id,))
    cursor.execute("DELETE FROM exercises WHERE lesson_id = ?;", (lesson_id,))

    for word, article, plural, meaning_vi, example_de, example_vi in VOCABS_40:
        meaning_full = f"{meaning_vi} (Pl: {plural})"
        example_full = f"{example_de} — {example_vi}"
        cursor.execute(
            "INSERT INTO vocabularies (lesson_id, german_word, article, vietnamese_meaning, example_sentence) VALUES (?, ?, ?, ?, ?);",
            (lesson_id, word, article, meaning_full, example_full),
        )

    exercises_150 = build_exercises_150()
    assert len(exercises_150) == 150, f"Expected 150 exercises, got {len(exercises_150)}"
    for ex_type, q, opts_json, ans, exp, xp, extra_json in exercises_150:
        cursor.execute(
            "INSERT INTO exercises (lesson_id, exercise_type, question, options_json, correct_answer, explanation, exp_reward, extra_data) VALUES (?, ?, ?, ?, ?, ?, ?, ?);",
            (lesson_id, ex_type, q, opts_json, ans, exp, xp, extra_json),
        )

    conn.commit()
    conn.close()
    print(f"✅ Đã hoàn thiện {lesson_title} (id={lesson_id}): {len(VOCABS_40)} từ vựng, {len(exercises_150)} bài tập.")


if __name__ == "__main__":
    seed_lesson_16()
