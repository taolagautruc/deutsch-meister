# -*- coding: utf-8 -*-
"""
Nạp dữ liệu hoàn chỉnh cho Bài 18 (A1): Ôn tập A1 (§12)
Modalverben (dürfen, nicht dürfen & müssen) · Imperativ (du, ihr, Sie)
- 8 học phần lý thuyết chuẩn hóa theo mục 0.4 + 6 container SVG (V1-V6) + 0 link YouTube
- 50 thẻ danh từ (2 chủ đề × 25 thẻ) theo mục 1.2
- ĐÚNG 150 bài tập cố định độc nhất theo 18 dạng (16,16,6,6,8,10,10,8,8,10,4,10,6,4,6,8,6,8)
"""
from __future__ import annotations

import json
import os
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from database import get_connection
from lessons.a1.b18_engine import (
    VOCABS_50,
    VERBS_20,
    THEORY_DIALOGUE_B18,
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
        f'<button type="button" onclick="b18_speakGerman(\'{safe}\')" '
        f'class="inline-flex items-center gap-1 px-2 py-0.5 rounded-md bg-indigo-50 hover:bg-indigo-100 '
        f'text-indigo-700 border border-indigo-200 text-xs font-bold cursor-pointer align-middle" '
        f'title="Nghe phát âm tiếng Đức">{label}</button>'
    )


def build_grammar_html() -> str:
    # Bảng 2.2: Phân tích 8 câu bài tập trên bảng giảng §12
    sec22_rows = ""
    for idx, de_html, spk, vi, reason in [
        (1, "Ich bin krank. Ich <b>muss</b> Medikamente einnehmen.", "Ich bin krank. Ich muss Medikamente einnehmen.", "Tôi bị ốm. Tôi phải uống thuốc.", "Bị ốm → bắt buộc uống thuốc (<code>müssen</code>)."),
        (2, "Markus freut sich, er <b>darf</b> Computer spielen.", "Markus freut sich, er darf Computer spielen.", "Markus rất vui, cậu ấy được phép chơi máy tính.", "Vui mừng vì được cho phép (<code>dürfen</code>)."),
        (3, "In der U-Bahn <b>darf</b> man <b>nicht</b> rauchen.", "In der U-Bahn darf man nicht rauchen.", "Trong tàu điện ngầm người ta không được phép hút thuốc.", "Lệnh cấm nơi công cộng (<code>nicht dürfen</code>)."),
        (4, "<b>Musst</b> du heute Hausaufgaben machen?", "Musst du heute Hausaufgaben machen?", "Hôm nay bạn có phải làm bài tập về nhà không?", "Hỏi về nghĩa vụ học tập (<code>müssen</code>)."),
        (5, "Wir <b>müssen</b> einkaufen. Der Kühlschrank ist leer.", "Wir müssen einkaufen. Der Kühlschrank ist leer.", "Chúng ta phải đi mua sắm. Tủ lạnh trống rỗng rồi.", "Tủ lạnh hết đồ → bắt buộc đi mua (<code>müssen</code>)."),
        (6, "Frau Meier, Sie <b>dürfen</b> hier <b>nicht</b> telefonieren.", "Frau Meier, Sie dürfen hier nicht telefonieren.", "Bà Meier, bà không được phép gọi điện ở đây.", "Nội quy cấm gọi điện (<code>nicht dürfen</code>)."),
        (7, "<b>Dürft</b> ihr ins Kino gehen?", "Dürft ihr ins Kino gehen?", "Các bạn có được phép đi rạp chiếu phim không?", "Hỏi về sự cho phép (<code>dürfen</code>)."),
        (8, "<b>Müssen</b> wir am Abend kochen?", "Müssen wir am Abend kochen?", "Buổi tối chúng ta có phải nấu ăn không?", "Hỏi về việc cần làm (<code>müssen</code>)."),
    ]:
        sec22_rows += (
            f'<tr class="border-b border-slate-100">'
            f'<td class="p-2 text-center font-bold">{idx}</td>'
            f'<td class="p-2 font-semibold text-slate-900">„{de_html}“ {_btn(spk)}</td>'
            f'<td class="p-2 text-xs text-slate-600">{vi}</td>'
            f'<td class="p-2 text-xs text-indigo-800">{reason}</td>'
            f"</tr>"
        )

    # Bảng 4.3: Tổng hợp 10 câu Imperativ trên bảng giảng §12
    sec43_rows = ""
    for idx, pron_v, de_html, spk, vi in [
        (1, "Sie, gehen", "<b>Gehen</b> Sie links!", "Gehen Sie links!", "Ngài hãy đi về bên trái!"),
        (2, "ihr, nehmen", "<b>Nehmt</b> die U-Bahn Linie drei!", "Nehmt die U-Bahn Linie drei!", "Các bạn hãy đi tàu điện ngầm tuyến số 3!"),
        (3, "du, kaufen", "<b>Kauf</b> bitte Brot!", "Kauf bitte Brot!", "Làm ơn mua bánh mì nhé!"),
        (4, "du, machen", "<b>Mach</b> die Hausaufgaben!", "Mach die Hausaufgaben!", "Hãy làm bài tập về nhà đi!"),
        (5, "ihr, gehen", "<b>Geht</b> mit dem Hund spazieren!", "Geht mit dem Hund spazieren!", "Các bạn hãy dắt chó đi dạo đi!"),
        (6, "Sie, aussteigen", "<b>Steigen</b> Sie am Hauptbahnhof <b>aus</b>!", "Steigen Sie am Hauptbahnhof aus!", "Ngài hãy xuống ở nhà ga trung tâm!"),
        (7, "ihr, waschen", "<b>Wascht</b> euch die Hände!", "Wascht euch die Hände!", "Các em hãy rửa tay đi!"),
        (8, "Sie, fragen", "<b>Fragen</b> Sie den Lehrer!", "Fragen Sie den Lehrer!", "Ngài hãy hỏi thầy giáo!"),
        (9, "du, anrufen", "<b>Ruf</b> deine Mutter <b>an</b>!", "Ruf deine Mutter an!", "Hãy gọi điện cho mẹ của bạn đi!"),
        (10, "du, geben", "<b>Gib</b> mir bitte die Butter!", "Gib mir bitte die Butter!", "Làm ơn đưa cho tôi bơ với!"),
    ]:
        sec43_rows += (
            f'<tr class="border-b border-slate-100">'
            f'<td class="p-2 text-center font-bold">{idx}</td>'
            f'<td class="p-2 text-xs font-mono font-bold text-indigo-700">{pron_v}</td>'
            f'<td class="p-2 font-semibold text-slate-900">„{de_html}“ {_btn(spk)}</td>'
            f'<td class="p-2 text-xs text-slate-600">{vi}</td>'
            f"</tr>"
        )

    # Bảng 20 động từ trọng tâm §12 trong Học phần 8
    verbs20_rows = ""
    for stt, (inf, m_vi, forms, imp_str, ex_de, ex_vi) in enumerate(VERBS_20, start=1):
        verbs20_rows += (
            f'<tr class="border-b border-slate-100">'
            f'<td class="p-2 text-center text-xs font-bold">{stt}</td>'
            f'<td class="p-2 font-black text-slate-900">{inf} {_btn(inf)}</td>'
            f'<td class="p-2 text-xs text-slate-600">{m_vi}</td>'
            f'<td class="p-2 text-xs font-mono text-indigo-800">{imp_str}</td>'
            f'<td class="p-2 text-xs"><div class="font-semibold text-slate-900">„{ex_de}“ {_btn(ex_de)}</div>'
            f'<div class="text-slate-500 italic">{ex_vi}</div></td>'
            f"</tr>"
        )

    # Học phần 6: Hội thoại Beim Arzt
    dlg_rows = ""
    full_dlg_spk = " ".join(de for _, de, _ in THEORY_DIALOGUE_B18)
    for idx, (spkr, de, vi) in enumerate(THEORY_DIALOGUE_B18, start=1):
        dlg_rows += (
            f'<div class="p-3 rounded-xl bg-white border border-slate-200 flex items-start justify-between gap-2">'
            f'<div><span class="font-black text-indigo-800">{idx}. {spkr}:</span> <span class="font-semibold text-slate-900">„{de}“</span>'
            f'<div class="text-xs text-slate-500 italic mt-0.5">{vi}</div></div>'
            f'{_btn(de)}'
            f"</div>"
        )

    ferienhaus_de_disp = (
        "Familie Tran macht Urlaub in einem Ferienhaus. An der Tür hängen die Hausregeln: "
        "‚Liebe Gäste, im Haus darf man nicht rauchen. Ab zweiundzwanzig Uhr darf man keine laute Musik hören. "
        "Bitte schließen Sie abends alle Fenster und Türen!‘ Die Kinder fragen: ‚Mama, dürfen wir im Garten spielen?‘ "
        "Die Mutter antwortet: ‚Ja, ihr dürft draußen spielen, aber räumt zuerst euer Zimmer auf und wascht euch danach die Hände! "
        "Papa und ich müssen noch im Supermarkt einkaufen.‘"
    )
    ferienhaus_spk = (
        "Familie Tran macht Urlaub in einem Ferienhaus. An der Tür hängen die Hausregeln. "
        "Liebe Gäste, im Haus darf man nicht rauchen. Ab zweiundzwanzig Uhr darf man keine laute Musik hören. "
        "Bitte schließen Sie abends alle Fenster und Türen! Die Kinder fragen, Mama, dürfen wir im Garten spielen? "
        "Die Mutter antwortet, Ja, ihr dürft draußen spielen, aber räumt zuerst euer Zimmer auf und wascht euch danach die Hände! "
        "Papa und ich müssen noch im Supermarkt einkaufen."
    )
    ferienhaus_vi = (
        "Gia đình Trần đi nghỉ ở một ngôi nhà nghỉ dưỡng. Trên cửa treo nội quy nhà: "
        "‚Kính thưa quý khách, trong nhà không được phép hút thuốc. Từ hai mươi hai giờ trở đi không được phép nghe nhạc to. "
        "Quý khách vui lòng đóng tất cả cửa sổ và cửa ra vào vào buổi tối!‘ Bọn trẻ hỏi: ‚Mẹ ơi, chúng con có được phép chơi trong vườn không?‘ "
        "Người mẹ trả lời: ‚Có, các con được phép chơi ngoài trời, nhưng trước tiên hãy dọn phòng của các con và sau đó rửa tay nhé! "
        "Bố và mẹ còn phải đi mua sắm ở siêu thị.‘"
    )

    sec7_de_disp = (
        "Heute machen wir einen Ausflug mit unserer Klasse. Der Lehrer sagt: ‚Kinder, nehmt die U-Bahn Linie drei und steigt am Hauptbahnhof aus! "
        "In der U-Bahn darf man nicht rauchen und nicht laut telefonieren.‘ Im Museum gibt es auch Regeln: "
        "‚Hier darf man leider nicht fotografieren. Aber ihr dürft im Museumsshop Postkarten kaufen. Wenn ihr Fragen habt, fragt mich einfach!‘"
    )
    sec7_spk = (
        "Heute machen wir einen Ausflug mit unserer Klasse. Der Lehrer sagt, Kinder, nehmt die U-Bahn Linie drei und steigt am Hauptbahnhof aus! "
        "In der U-Bahn darf man nicht rauchen und nicht laut telefonieren. Im Museum gibt es auch Regeln. "
        "Hier darf man leider nicht fotografieren. Aber ihr dürft im Museumsshop Postkarten kaufen. Wenn ihr Fragen habt, fragt mich einfach!"
    )
    sec7_vi = (
        "Hôm nay chúng tôi đi dã ngoại cùng lớp. Thầy giáo nói: ‚Các em ơi, hãy đi tàu điện ngầm tuyến số 3 và xuống ở nhà ga trung tâm nhé! "
        "Trong tàu điện ngầm không được phép hút thuốc và không được gọi điện nói to.‘ Trong bảo tàng cũng có nội quy: "
        "‚Ở đây rất tiếc là không được phép chụp ảnh. Nhưng các em được phép mua bưu thiếp ở cửa hàng bảo tàng. Nếu các em có câu hỏi, cứ hỏi thầy nhé!‘"
    )

    return f"""
    <div class="space-y-8 text-slate-700 leading-relaxed font-sans">
        <!-- BANNER TỔNG QUAN BÀI 18 DEUTSCHMEISTER -->
        <div class="p-6 rounded-3xl bg-gradient-to-br from-slate-900 via-indigo-950 to-slate-900 text-white shadow-xl border border-indigo-500/30">
            <div class="inline-block px-3 py-1 rounded-full bg-amber-400/20 text-amber-300 border border-amber-400/30 text-xs font-black tracking-wider mb-3">
                ÔN TẬP A1 · DÜRFEN · NICHT DÜRFEN · MÜSSEN · IMPERATIV (BÀI 18)
            </div>
            <h2 class="text-2xl sm:text-3xl font-black tracking-tight mb-2">
                Bài 18: Ôn tập A1 — Modalverben (dürfen, nicht dürfen &amp; müssen) &amp; Imperativ
            </h2>
            <p class="text-slate-300 text-sm sm:text-base max-w-3xl mb-4">
                Tổng ôn chuyên sâu §12 trình độ A1: động từ khuyết thiếu chỉ sự cho phép, lệnh cấm &amp; bắt buộc (<code>dürfen, nicht dürfen, müssen</code>), phân biệt <code>nicht dürfen</code> với <code>nicht müssen</code>, và thức mệnh lệnh <code>Imperativ</code> ở cả 3 ngôi đối thoại (<code>du, ihr, Sie</code>).
            </p>
            <div class="flex flex-wrap gap-2 text-xs font-bold">
                <span class="px-3 py-1.5 rounded-xl bg-white/10 border border-white/15">✅ dürfen (Cho phép)</span>
                <span class="px-3 py-1.5 rounded-xl bg-white/10 border border-white/15">🚫 nicht dürfen (Cấm)</span>
                <span class="px-3 py-1.5 rounded-xl bg-white/10 border border-white/15">⚡ müssen (Bắt buộc)</span>
                <span class="px-3 py-1.5 rounded-xl bg-white/10 border border-white/15">📢 Imperativ (Mệnh lệnh)</span>
            </div>
        </div>

        <!-- HỘP CHUẨN HÓA BẢNG GIẢNG MỤC 0.4 -->
        <div class="p-5 rounded-3xl bg-amber-50 border border-amber-200 space-y-2 text-xs sm:text-sm">
            <div class="font-black text-amber-900">📌 4 Điểm Chuẩn Hóa Từ Bảng Giảng §12 (Cần Nhớ Kỹ)</div>
            <ul class="list-disc pl-5 space-y-1 text-amber-950">
                <li><i>„Markus freut sich. Er darf Computer spielen.“</i> {_btn("Markus freut sich. Er darf Computer spielen.")} — <code>er darf</code> diễn tả <b>sự cho phép</b> (được phép chơi máy tính).</li>
                <li>Câu mệnh lệnh chuẩn dùng dấu chấm than <code>!</code> ở cuối câu: <i>„<b>Geht mit dem Hund spazieren!</b>“</i> {_btn("Geht mit dem Hund spazieren!")} (hoặc dấu <code>.</code> nếu là lời khuyên nhẹ nhàng).</li>
                <li>Phân biệt tuyệt đối: <b><code>nicht dürfen</code> = cấm / không được phép</b> ↔ <b><code>nicht müssen</code> = không cần phải</b> (lỗi kinh điển là dịch <i>„không được phép“</i> thành <code>nicht müssen</code>).</li>
                <li>Quy tắc vàng Imperativ ngôi <code>du</code>: <b>KHÔNG giữ Umlaut <code>ä</code></b> (<code>du wäschst → Wasch!</code>, <code>du fährst → Fahr!</code>), nhưng <b>GIỮ đổi nguyên âm <code>e → i / ie</code></b> (<code>Gib!</code>, <code>Nimm!</code>, <code>Lies!</code>).</li>
            </ul>
        </div>

        <!-- HỌC PHẦN 1: ĐỘNG TỪ KHUYẾT THIẾU dürfen & nicht dürfen -->
        <section class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-5">
            <div class="flex items-center gap-3">
                <span class="w-9 h-9 rounded-2xl bg-indigo-600 text-white font-black flex items-center justify-center shrink-0">1</span>
                <h3 class="text-xl font-black text-slate-900">Học phần 1: Động từ khuyết thiếu <code>dürfen</code> &amp; <code>nicht dürfen</code></h3>
            </div>

            <div class="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs sm:text-sm">
                <div class="p-4 rounded-2xl bg-emerald-50/70 border border-emerald-200 space-y-1.5">
                    <div class="font-black text-emerald-900">✅ <code>dürfen</code> (được phép / xin phép lịch sự)</div>
                    <div>• „Die Kinder <b>dürfen</b> im Garten <b>spielen</b>.“ {_btn("Die Kinder dürfen im Garten spielen.")}</div>
                    <div class="text-slate-500 italic text-xs">Bọn trẻ được phép chơi trong vườn.</div>
                    <div>• „<b>Darf</b> ich hier <b>sitzen</b>?“ {_btn("Darf ich hier sitzen?")}</div>
                    <div class="text-slate-500 italic text-xs">Tôi có được phép ngồi ở đây không?</div>
                </div>
                <div class="p-4 rounded-2xl bg-rose-50/70 border border-rose-200 space-y-1.5">
                    <div class="font-black text-rose-900">🚫 <code>nicht dürfen</code> (không được phép / bị cấm)</div>
                    <div>• „In der U-Bahn <b>darf</b> man <b>nicht rauchen</b>.“ {_btn("In der U-Bahn darf man nicht rauchen.")}</div>
                    <div class="text-slate-500 italic text-xs">Trong tàu điện ngầm người ta không được phép hút thuốc.</div>
                    <div>• „Frau Meier, Sie <b>dürfen</b> hier <b>nicht telefonieren</b>.“ {_btn("Frau Meier, Sie dürfen hier nicht telefonieren.")}</div>
                    <div class="text-slate-500 italic text-xs">Bà Meier, bà không được phép gọi điện ở đây.</div>
                </div>
            </div>

            <div class="space-y-2">
                <div class="font-black text-slate-900 text-sm">1.2. Bảng chia <code>dürfen</code> và <code>müssen</code> (6 ngôi)</div>
                <div class="overflow-x-auto rounded-2xl border border-slate-200">
                    <table class="w-full text-xs sm:text-sm border-collapse">
                        <thead class="bg-slate-100 text-slate-700 font-black">
                            <tr><th class="p-2 text-left">Ngôi</th><th class="p-2 text-left">dürfen (được phép)</th><th class="p-2 text-left">müssen (phải)</th><th class="p-2 text-left">Quy tắc ghi nhớ</th></tr>
                        </thead>
                        <tbody>
                            <tr class="border-b border-slate-100"><td class="p-2 font-bold">ich</td><td class="p-2 font-black text-emerald-700">darf {_btn("ich darf")}</td><td class="p-2 font-black text-indigo-700">muss {_btn("ich muss")}</td><td class="p-2 text-xs">Ngôi <code>ich</code> và <code>er/sie/es</code> <b>giống hệt nhau</b>, KHÔNG có đuôi <code>-e / -t</code>!</td></tr>
                            <tr class="border-b border-slate-100"><td class="p-2 font-bold">du</td><td class="p-2 font-black text-emerald-700">darfst {_btn("du darfst")}</td><td class="p-2 font-black text-indigo-700">musst {_btn("du musst")}</td><td class="p-2 text-xs">Đổi nguyên âm (<code>ü → a</code> ở <code>dürfen</code>, <code>ü → u</code> ở <code>müssen</code>) + <code>-st</code></td></tr>
                            <tr class="border-b border-slate-100"><td class="p-2 font-bold">er / sie / es / man</td><td class="p-2 font-black text-emerald-700">darf {_btn("man darf")}</td><td class="p-2 font-black text-indigo-700">muss {_btn("man muss")}</td><td class="p-2 text-xs">Giống ngôi <code>ich</code></td></tr>
                            <tr class="border-b border-slate-100"><td class="p-2 font-bold">wir</td><td class="p-2 font-black text-emerald-700">dürfen {_btn("wir dürfen")}</td><td class="p-2 font-black text-indigo-700">müssen {_btn("wir müssen")}</td><td class="p-2 text-xs">Giữ nguyên mẫu (có Umlaut <code>ü</code>)</td></tr>
                            <tr class="border-b border-slate-100"><td class="p-2 font-bold">ihr</td><td class="p-2 font-black text-emerald-700">dürft {_btn("ihr dürft")}</td><td class="p-2 font-black text-indigo-700">müsst {_btn("ihr müsst")}</td><td class="p-2 text-xs">Giữ Umlaut <code>ü</code> + <code>-t</code></td></tr>
                            <tr><td class="p-2 font-bold">sie / Sie</td><td class="p-2 font-black text-emerald-700">dürfen {_btn("Sie dürfen")}</td><td class="p-2 font-black text-indigo-700">müssen {_btn("Sie müssen")}</td><td class="p-2 text-xs">Giữ nguyên mẫu (có Umlaut <code>ü</code>)</td></tr>
                        </tbody>
                    </table>
                </div>
            </div>

            <div class="p-4 rounded-2xl bg-indigo-50 border border-indigo-200 text-xs sm:text-sm space-y-1.5">
                <div class="font-black text-indigo-900">1.3. Cấu trúc khung câu (<code>Satzklammer</code>) với động từ khuyết thiếu</div>
                <div>• Câu trần thuật: <b>Modalverb chia đứng vị trí 2</b>, động từ chính dạng <b>nguyên mẫu (<code>Infinitiv</code>) ở cuối câu</b>: <i>„Die Kinder <b>dürfen</b> im Garten <b>spielen</b>.“</i> {_btn("Die Kinder dürfen im Garten spielen.")}</div>
                <div>• Câu hỏi Ja/Nein: <b>Modalverb đứng vị trí 1</b>, nguyên mẫu cuối câu: <i>„<b>Dürft</b> ihr ins Kino <b>gehen</b>?“</i> {_btn("Dürft ihr ins Kino gehen?")} · <i>„<b>Musst</b> du heute Hausaufgaben <b>machen</b>?“</i> {_btn("Musst du heute Hausaufgaben machen?")}</div>
                <div>• <b>Với động từ tách (<code>einkaufen, einnehmen</code>):</b> Khi đi với Modalverb, động từ tách <b>KHÔNG tách</b> mà viết liền ở cuối câu: <i>„Ich <b>muss</b> Medikamente <b>einnehmen</b>.“</i> {_btn("Ich muss Medikamente einnehmen.")} · <i>„Wir <b>müssen einkaufen</b>.“</i> {_btn("Wir müssen einkaufen.")}</div>
            </div>

            <div id="on-tap-a1-b18-v1"></div>
        </section>

        <!-- HỌC PHẦN 2: PHÂN BIỆT 4 SẮC THÁI -->
        <section class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-5">
            <div class="flex items-center gap-3">
                <span class="w-9 h-9 rounded-2xl bg-rose-600 text-white font-black flex items-center justify-center shrink-0">2</span>
                <h3 class="text-xl font-black text-slate-900">Học phần 2: Phân biệt <code>dürfen</code> / <code>nicht dürfen</code> / <code>müssen</code> / <code>nicht müssen</code></h3>
            </div>

            <div class="overflow-x-auto rounded-2xl border border-slate-200">
                <table class="w-full text-xs sm:text-sm border-collapse">
                    <thead class="bg-slate-100 text-slate-700 font-black">
                        <tr><th class="p-2 text-left">Cấu trúc</th><th class="p-2 text-left">Nghĩa tiếng Việt</th><th class="p-2 text-left">Khi nào dùng?</th><th class="p-2 text-left">Ví dụ</th></tr>
                    </thead>
                    <tbody>
                        <tr class="border-b border-slate-100"><td class="p-2 font-black text-emerald-700">dürfen</td><td class="p-2">được phép</td><td class="p-2 text-xs">Có sự cho phép, xin phép</td><td class="p-2 text-xs">„Markus <b>darf</b> Computer <b>spielen</b>.“ {_btn("Markus darf Computer spielen.")}<div class="text-slate-500 italic">Markus được phép chơi máy tính.</div></td></tr>
                        <tr class="border-b border-slate-100 bg-rose-50/40"><td class="p-2 font-black text-rose-700">nicht dürfen</td><td class="p-2 font-bold text-rose-800">không được phép (CẤM)</td><td class="p-2 text-xs">Nội quy, biển báo cấm</td><td class="p-2 text-xs">„Hier <b>darf</b> man <b>nicht parken</b>.“ {_btn("Hier darf man nicht parken.")}<div class="text-slate-500 italic">Ở đây không được phép đỗ xe.</div></td></tr>
                        <tr class="border-b border-slate-100"><td class="p-2 font-black text-amber-700">müssen</td><td class="p-2 font-bold">phải (BẮT BUỘC)</td><td class="p-2 text-xs">Nghĩa vụ, sự cần thiết</td><td class="p-2 text-xs">„Wir <b>müssen einkaufen</b>. Der Kühlschrank ist leer.“ {_btn("Wir müssen einkaufen. Der Kühlschrank ist leer.")}<div class="text-slate-500 italic">Chúng ta phải đi mua sắm. Tủ lạnh trống rồi.</div></td></tr>
                        <tr><td class="p-2 font-black text-slate-700">nicht müssen ⭐</td><td class="p-2 font-bold text-indigo-800">không cần phải</td><td class="p-2 text-xs">Không bắt buộc (tùy ý)</td><td class="p-2 text-xs">„Am Sonntag <b>muss</b> ich <b>nicht arbeiten</b>.“ {_btn("Am Sonntag muss ich nicht arbeiten.")}<div class="text-slate-500 italic">Chủ nhật tôi không cần phải làm việc.</div></td></tr>
                    </tbody>
                </table>
            </div>

            <div class="p-4 rounded-2xl bg-rose-50 border-2 border-rose-300 text-xs sm:text-sm font-bold text-rose-900">
                ⚠️ CẢNH BÁO ĐỎ: Khi thấy biển báo cấm (cấm hút thuốc, cấm đỗ xe, cấm chụp ảnh, cấm gọi điện), <b>LUÔN dùng <code>nicht dürfen</code></b>, tuyệt đối KHÔNG dùng <code>nicht müssen</code>!
            </div>

            <div class="space-y-2">
                <div class="font-black text-slate-900 text-sm">2.2. Phân tích 8 câu bài tập trên bảng giảng §12</div>
                <div class="overflow-x-auto rounded-2xl border border-slate-200">
                    <table class="w-full text-xs sm:text-sm border-collapse">
                        <thead class="bg-slate-100 text-slate-700 font-black">
                            <tr><th class="p-2">#</th><th class="p-2 text-left">Câu Đức chuẩn</th><th class="p-2 text-left">Dịch</th><th class="p-2 text-left">Lý do chọn Modalverb</th></tr>
                        </thead>
                        <tbody>{sec22_rows}</tbody>
                    </table>
                </div>
            </div>

            <div id="on-tap-a1-b18-v2"></div>
        </section>

        <!-- HỌC PHẦN 3: IMPERATIV Sie & ihr -->
        <section class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-5">
            <div class="flex items-center gap-3">
                <span class="w-9 h-9 rounded-2xl bg-emerald-600 text-white font-black flex items-center justify-center shrink-0">3</span>
                <h3 class="text-xl font-black text-slate-900">Học phần 3: Câu mệnh lệnh (<code>Imperativ</code>) — Ngôi <code>Sie</code> và <code>ihr</code></h3>
            </div>

            <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 text-xs sm:text-sm space-y-1">
                <div class="font-black text-slate-900">3.1. Imperativ là gì?</div>
                <div>• Dùng để <b>ra lệnh, yêu cầu, hướng dẫn, khuyên nhủ hoặc nhờ vả</b>. Thêm <b><code>bitte</code></b> (<i>làm ơn</i>) để câu lịch sự, mềm mại hơn.</div>
                <div>• Chỉ có cho <b>3 ngôi đối thoại</b>: <b><code>Sie</code></b> (ngài/quý vị — lịch sự), <b><code>ihr</code></b> (các bạn — số nhiều thân mật), và <b><code>du</code></b> (bạn — số ít thân mật).</div>
            </div>

            <div class="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs sm:text-sm">
                <div class="p-4 rounded-2xl bg-indigo-50/70 border border-indigo-200 space-y-1.5">
                    <div class="font-black text-indigo-900">3.2. Ngôi <code>Sie</code>: <code>Infinitiv + Sie + ... !</code></div>
                    <div>• <code>gehen</code> → „<b>Gehen Sie</b> links!“ {_btn("Gehen Sie links!")} <span class="text-slate-500 italic">(Ngài hãy rẽ trái!)</span></div>
                    <div>• <code>fragen</code> → „<b>Fragen Sie</b> den Lehrer!“ {_btn("Fragen Sie den Lehrer!")} <span class="text-slate-500 italic">(Ngài hãy hỏi thầy giáo!)</span></div>
                    <div>• <code>aussteigen</code> → „<b>Steigen Sie</b> am Hauptbahnhof <b>aus</b>!“ {_btn("Steigen Sie am Hauptbahnhof aus!")} <span class="text-slate-500 italic">(Ngài hãy xuống ở ga trung tâm!)</span></div>
                    <div class="pt-1 text-rose-800 font-bold">⭐ Ngoại lệ <code>sein</code> → „<b>Seien Sie</b> bitte pünktlich!“ {_btn("Seien Sie bitte pünktlich!")} (Ngài vui lòng đúng giờ!)</div>
                </div>
                <div class="p-4 rounded-2xl bg-emerald-50/70 border border-emerald-200 space-y-1.5">
                    <div class="font-black text-emerald-900">3.3. Ngôi <code>ihr</code>: Dạng chia <code>ihr</code>, BỎ đại từ <code>ihr</code></div>
                    <div>• <code>ihr nehmt</code> → „<b>Nehmt</b> die U-Bahn Linie drei!“ {_btn("Nehmt die U-Bahn Linie drei!")} <span class="text-slate-500 italic">(Các bạn hãy đi tàu điện ngầm tuyến số 3!)</span></div>
                    <div>• <code>ihr geht</code> → „<b>Geht</b> mit dem Hund spazieren!“ {_btn("Geht mit dem Hund spazieren!")} <span class="text-slate-500 italic">(Các bạn hãy dắt chó đi dạo!)</span></div>
                    <div>• <code>ihr wascht</code> → „<b>Wascht</b> euch die Hände!“ {_btn("Wascht euch die Hände!")} <span class="text-slate-500 italic">(Các em hãy rửa tay đi!)</span></div>
                    <div class="pt-1 text-rose-800 font-bold">⭐ Ngoại lệ <code>sein</code> → „<b>Seid</b> bitte leise!“ {_btn("Seid bitte leise!")} (Các em hãy giữ trật tự!)</div>
                </div>
            </div>

            <div id="on-tap-a1-b18-v3"></div>
        </section>

        <!-- HỌC PHẦN 4: IMPERATIV du -->
        <section class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-5">
            <div class="flex items-center gap-3">
                <span class="w-9 h-9 rounded-2xl bg-amber-600 text-white font-black flex items-center justify-center shrink-0">4</span>
                <h3 class="text-xl font-black text-slate-900">Học phần 4: Câu mệnh lệnh (<code>Imperativ</code>) — Ngôi <code>du</code> (Trọng tâm dễ sai)</h3>
            </div>

            <div class="p-4 rounded-2xl bg-amber-50 border border-amber-200 text-xs sm:text-sm space-y-1">
                <div class="font-black text-amber-900">4.1. Quy tắc chung: Lấy dạng chia ngôi <code>du</code> → BỎ <code>du</code> và BỎ đuôi <code>-st</code></div>
                <div>• <code>du kaufst</code> → „<b>Kauf</b> bitte Brot!“ {_btn("Kauf bitte Brot!")} (Làm ơn mua bánh mì nhé!)</div>
                <div>• <code>du machst</code> → „<b>Mach</b> die Hausaufgaben!“ {_btn("Mach die Hausaufgaben!")} (Hãy làm bài tập về nhà đi!)</div>
                <div>• <code>du rufst … an</code> → „<b>Ruf</b> deine Mutter <b>an</b>!“ {_btn("Ruf deine Mutter an!")} (Hãy gọi điện cho mẹ của bạn đi! — tiền tố tách xuống cuối câu)</div>
            </div>

            <div class="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs sm:text-sm">
                <div class="p-4 rounded-2xl bg-indigo-50/70 border border-indigo-200 space-y-1">
                    <div class="font-black text-indigo-900">1. Đổi nguyên âm <code>e → i / ie</code>: GIỮ NGUYÊN (không thêm <code>-e</code>)</div>
                    <div>• <code>geben</code> → „<b>Gib</b> mir bitte die Butter!“ {_btn("Gib mir bitte die Butter!")}</div>
                    <div>• <code>nehmen</code> → „<b>Nimm</b> die Tablette!“ {_btn("Nimm die Tablette!")}</div>
                    <div>• <code>helfen</code> → „<b>Hilf</b> mir bitte!“ {_btn("Hilf mir bitte!")}</div>
                    <div>• <code>lesen</code> → „<b>Lies</b> den Text laut!“ {_btn("Lies den Text laut!")}</div>
                    <div>• <code>essen</code> → „<b>Iss</b> mehr Gemüse!“ {_btn("Iss mehr Gemüse!")}</div>
                    <div>• <code>vergessen</code> → „<b>Vergiss</b> den Schlüssel nicht!“ {_btn("Vergiss den Schlüssel nicht!")}</div>
                </div>
                <div class="p-4 rounded-2xl bg-rose-50/70 border border-rose-200 space-y-1">
                    <div class="font-black text-rose-900">2. Đổi nguyên âm <code>a → ä</code>: BỎ Umlaut <code>ä</code>, quay về <code>a</code>!</div>
                    <div>• <code>fahren</code> (<code>du fährst</code>) → „<b>Fahr</b> langsam!“ {_btn("Fahr langsam!")} (KHÔNG viết <i>Fähr!</i>)</div>
                    <div>• <code>schlafen</code> (<code>du schläfst</code>) → „<b>Schlaf</b> gut!“ {_btn("Schlaf gut!")}</div>
                    <div>• <code>waschen</code> (<code>du wäschst</code>) → „<b>Wasch</b> dir die Hände!“ {_btn("Wasch dir die Hände!")}</div>
                </div>
                <div class="p-4 rounded-2xl bg-emerald-50/70 border border-emerald-200 space-y-1">
                    <div class="font-black text-emerald-900">3. Gốc tận cùng <code>-d, -t, -ig, -m/-n</code>: THÊM đuôi <code>-e</code></div>
                    <div>• <code>warten</code> → „<b>Warte</b> bitte auf mich!“ {_btn("Warte bitte auf mich!")}</div>
                    <div>• <code>arbeiten</code> → „<b>Arbeite</b> nicht zu viel!“ {_btn("Arbeite nicht zu viel!")}</div>
                    <div>• <code>öffnen</code> → „<b>Öffne</b> bitte das Fenster!“ {_btn("Öffne bitte das Fenster!")}</div>
                    <div>• <code>antworten</code> → „<b>Antworte</b> mir bitte!“ {_btn("Antworte mir bitte!")}</div>
                </div>
                <div class="p-4 rounded-2xl bg-purple-50/70 border border-purple-200 space-y-1">
                    <div class="font-black text-purple-900">4. Ngoại lệ đặc biệt của <code>sein</code></div>
                    <div>• <code>du bist</code> → „<b>Sei</b> bitte pünktlich!“ {_btn("Sei bitte pünktlich!")}</div>
                    <div class="text-slate-500 italic text-xs">Hãy đúng giờ nhé! (Tổng hợp 3 ngôi của <code>sein</code>: <code>Sei! / Seid! / Seien Sie!</code>)</div>
                </div>
            </div>

            <div class="space-y-2">
                <div class="font-black text-slate-900 text-sm">4.3. Tổng hợp 10 câu Imperativ trên bảng giảng §12</div>
                <div class="overflow-x-auto rounded-2xl border border-slate-200">
                    <table class="w-full text-xs sm:text-sm border-collapse">
                        <thead class="bg-slate-100 text-slate-700 font-black">
                            <tr><th class="p-2">#</th><th class="p-2 text-left">Ngôi + Động từ</th><th class="p-2 text-left">Câu Đức hoàn chỉnh</th><th class="p-2 text-left">Dịch tiếng Việt</th></tr>
                        </thead>
                        <tbody>{sec43_rows}</tbody>
                    </table>
                </div>
            </div>

            <div id="on-tap-a1-b18-v4"></div>
        </section>

        <!-- HỌC PHẦN 5: BÀI ĐỌC TỔNG HỢP -->
        <section class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-4">
            <div class="flex items-center justify-between flex-wrap gap-2">
                <div class="flex items-center gap-3">
                    <span class="w-9 h-9 rounded-2xl bg-purple-600 text-white font-black flex items-center justify-center shrink-0">5</span>
                    <h3 class="text-xl font-black text-slate-900">Học phần 5: Bài đọc tổng hợp — „Regeln im Ferienhaus“</h3>
                </div>
                {_btn(ferienhaus_spk, "🔊 Nghe cả bài đọc")}
            </div>
            <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 space-y-2 text-sm">
                <p class="font-semibold text-slate-900">„{ferienhaus_de_disp}“</p>
                <p class="text-xs text-slate-600 italic"><b>Dịch:</b> „{ferienhaus_vi}“</p>
            </div>

            <div id="on-tap-a1-b18-v5"></div>
        </section>

        <!-- HỌC PHẦN 6: HỘI THOẠI KỊCH BẢN -->
        <section class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-4">
            <div class="flex items-center justify-between flex-wrap gap-2">
                <div class="flex items-center gap-3">
                    <span class="w-9 h-9 rounded-2xl bg-teal-600 text-white font-black flex items-center justify-center shrink-0">6</span>
                    <h3 class="text-xl font-black text-slate-900">Học phần 6: Hội thoại tổng hợp — „Beim Arzt“</h3>
                </div>
                {_btn(full_dlg_spk, "🔊 Nghe toàn bộ hội thoại")}
            </div>
            <div class="space-y-2">{dlg_rows}</div>

            <div id="on-tap-a1-b18-v6"></div>
        </section>

        <!-- HỌC PHẦN 7: ĐỌC HIỂU BỔ SUNG -->
        <section class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-4">
            <div class="flex items-center justify-between flex-wrap gap-2">
                <div class="flex items-center gap-3">
                    <span class="w-9 h-9 rounded-2xl bg-sky-600 text-white font-black flex items-center justify-center shrink-0">7</span>
                    <h3 class="text-xl font-black text-slate-900">Học phần 7: Đọc hiểu bổ sung — „Im Museum und in der U-Bahn“</h3>
                </div>
                {_btn(sec7_spk, "🔊 Nghe đoạn văn")}
            </div>
            <div class="p-4 rounded-2xl bg-sky-50/60 border border-sky-200 space-y-2 text-sm">
                <p class="font-semibold text-slate-900">„{sec7_de_disp}“</p>
                <p class="text-xs text-slate-600 italic"><b>Dịch:</b> „{sec7_vi}“</p>
            </div>
        </section>

        <!-- HỌC PHẦN 8: CHEAT SHEET & 20 ĐỘNG TỪ TRỌNG TÂM -->
        <section class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-5">
            <div class="flex items-center gap-3">
                <span class="w-9 h-9 rounded-2xl bg-slate-900 text-white font-black flex items-center justify-center shrink-0">8</span>
                <h3 class="text-xl font-black text-slate-900">Học phần 8: Bảng tổng hợp (Cheat Sheet) &amp; 20 Động từ §12</h3>
            </div>
            <div class="overflow-x-auto rounded-2xl border border-slate-200">
                <table class="w-full text-xs sm:text-sm border-collapse">
                    <thead class="bg-slate-900 text-white font-black">
                        <tr><th class="p-2.5 text-left">Chủ điểm</th><th class="p-2.5 text-left">Quy tắc cốt lõi</th></tr>
                    </thead>
                    <tbody>
                        <tr class="border-b border-slate-100"><td class="p-2.5 font-bold text-emerald-700">dürfen</td><td class="p-2.5"><code>ich/er/sie/es darf</code>, <code>du darfst</code>, <code>wir/sie/Sie dürfen</code>, <code>ihr dürft</code>. Nghĩa: <b>được phép / xin phép</b>.</td></tr>
                        <tr class="border-b border-slate-100"><td class="p-2.5 font-bold text-rose-700">nicht dürfen</td><td class="p-2.5"><b>Không được phép / bị cấm</b> (nội quy, biển báo). Khác hẳn <code>nicht müssen</code> (<i>không cần phải</i>).</td></tr>
                        <tr class="border-b border-slate-100"><td class="p-2.5 font-bold text-amber-700">müssen</td><td class="p-2.5"><code>ich/er/sie/es muss</code>, <code>du musst</code>, <code>wir/sie/Sie müssen</code>, <code>ihr müsst</code>. Nghĩa: <b>phải, bắt buộc</b>.</td></tr>
                        <tr class="border-b border-slate-100"><td class="p-2.5 font-bold text-indigo-800">Khung câu Modalverb</td><td class="p-2.5"><code>S + Modalverb (Vị trí 2) + ... + Infinitiv (Cuối câu)</code>. Động từ tách <b>không tách</b> khi đi với Modalverb.</td></tr>
                        <tr class="border-b border-slate-100"><td class="p-2.5 font-bold text-purple-800">Imperativ Sie</td><td class="p-2.5"><code>Infinitiv + Sie + ... !</code> (<code>Gehen Sie!</code>, <code>Steigen Sie aus!</code>). Ngoại lệ: <code>Seien Sie!</code>.</td></tr>
                        <tr class="border-b border-slate-100"><td class="p-2.5 font-bold text-teal-800">Imperativ ihr</td><td class="p-2.5">Dạng chia <code>ihr</code>, <b>bỏ <code>ihr</code></b> (<code>Geht!</code>, <code>Nehmt!</code>, <code>Wascht!</code>). Ngoại lệ: <code>Seid!</code>.</td></tr>
                        <tr><td class="p-2.5 font-bold text-slate-900">Imperativ du</td><td class="p-2.5">Bỏ <code>du</code> và <code>-st</code> (<code>Kauf!</code>, <code>Mach!</code>). Giữ <code>e→i/ie</code> (<code>Gib!</code>, <code>Nimm!</code>, <code>Hilf!</code>), <b>bỏ <code>ä</code></b> (<code>Fahr!</code>, <code>Wasch!</code>), gốc <code>-d/-t/-n</code> thêm <code>-e</code> (<code>Warte!</code>, <code>Öffne!</code>). Ngoại lệ: <code>Sei!</code>.</td></tr>
                    </tbody>
                </table>
            </div>

            <div class="space-y-2">
                <div class="font-black text-slate-900 text-sm">Bảng 20 động từ trọng tâm §12 (Präsens &amp; Imperativ)</div>
                <div class="overflow-x-auto rounded-2xl border border-slate-200 max-h-96">
                    <table class="w-full text-xs sm:text-sm border-collapse">
                        <thead class="bg-slate-100 text-slate-700 font-black sticky top-0">
                            <tr><th class="p-2">#</th><th class="p-2 text-left">Động từ</th><th class="p-2 text-left">Nghĩa</th><th class="p-2 text-left">Imperativ (du / ihr / Sie)</th><th class="p-2 text-left">Ví dụ chuẩn</th></tr>
                        </thead>
                        <tbody>{verbs20_rows}</tbody>
                    </table>
                </div>
            </div>
        </section>
    </div>
    """


def build_exercises_150() -> list[tuple]:
    exs: list[tuple] = []

    # 1. TRẮC NGHIỆM (16 câu: 1-16)
    mc_data = [
        (1, "Chọn dạng đúng: „Im Krankenhaus ___ man nicht rauchen.“", ["muss", "darf", "dürfen", "darfst"], "darf", "Trong bệnh viện người ta không được phép hút thuốc.", "Lệnh cấm dùng `nicht dürfen`; chủ ngữ `man` chia như `er/sie/es` → **darf**.", "Im Krankenhaus darf man nicht rauchen."),
        (2, "Chọn dạng đúng: „Der Kühlschrank ist leer. Wir ___ heute einkaufen.“", ["dürfen", "müssen", "musst", "darf"], "müssen", "Tủ lạnh trống rỗng rồi. Hôm nay chúng ta phải đi mua sắm.", "Sự cần thiết/bắt buộc với ngôi `wir` → **müssen**.", "Der Kühlschrank ist leer. Wir müssen heute einkaufen."),
        (3, "Chọn dạng đúng: „Mama, ___ ich heute Abend ins Kino gehen?“", ["darf", "darfst", "muss", "dürfen"], "darf", "Mẹ ơi, tối nay con có được phép đi rạp chiếu phim không?", "Xin phép ngôi `ich` → **darf**.", "Mama, darf ich heute Abend ins Kino gehen?"),
        (4, "Chọn dạng đúng: „Kinder, ___ ihr hier Fußball spielen?“", ["darf", "dürfen", "dürft", "müsst"], "dürft", "Các em ơi, các em có được phép chơi bóng đá ở đây không?", "Ngôi `ihr` của `dürfen` là **dürft**.", "Kinder, dürft ihr hier Fußball spielen?"),
        (5, "Chọn dạng đúng: „Du hast Fieber. Du ___ im Bett bleiben.“", ["musst", "muss", "darfst", "müsst"], "musst", "Bạn bị sốt rồi. Bạn phải ở trên giường nghỉ ngơi.", "Ngôi `du` của `müssen` là **musst**.", "Du hast Fieber. Du musst im Bett bleiben."),
        (6, "Chọn dạng đúng: „Ohne Führerschein ___ man kein Auto fahren.“", ["muss", "darf", "darfst", "dürfen"], "darf", "Không có bằng lái xe người ta không được phép lái ô tô.", "Cấm lái xe khi không có bằng (`darf ... kein`) với `man` → **darf**.", "Ohne Führerschein darf man kein Auto fahren."),
        (7, "Chọn dạng đúng: „Morgen schreiben wir eine Prüfung. Wir ___ viel lernen.“", ["dürfen", "müssen", "müsst", "muss"], "müssen", "Ngày mai chúng tôi có bài kiểm tra. Chúng tôi phải học nhiều.", "Ngôi `wir` + nghĩa vụ → **müssen**.", "Morgen schreiben wir eine Prüfung. Wir müssen viel lernen."),
        (8, "Chọn câu đúng với `dürfen`:", ["Die Kinder dürfen spielen im Garten.", "Die Kinder dürfen im Garten spielen.", "Die Kinder im Garten dürfen spielen.", "Die Kinder spielen dürfen im Garten."], "Die Kinder dürfen im Garten spielen.", "Bọn trẻ được phép chơi trong vườn.", "Khung câu Modalverb: `dürfen` ở vị trí 2, nguyên mẫu `spielen` ở cuối câu → **Die Kinder dürfen im Garten spielen.**", "Die Kinder dürfen im Garten spielen."),
        (9, "Chọn Imperativ đúng (ngôi `Sie`, `gehen`): „___ Sie geradeaus!“", ["Geh", "Geht", "Gehen", "Gehst"], "Gehen", "Ngài hãy đi thẳng!", "Imperativ ngôi `Sie` dùng nguyên mẫu + `Sie` → **Gehen** Sie.", "Gehen Sie geradeaus!"),
        (10, "Chọn Imperativ đúng (ngôi `du`, `geben`): „___ mir bitte das Salz!“", ["Geb", "Gebe", "Gib", "Gibst"], "Gib", "Làm ơn đưa cho tôi muối với!", "`geben` đổi nguyên âm `e → i` ở ngôi `du`, bỏ `-st` → **Gib**.", "Gib mir bitte das Salz!"),
        (11, "Chọn Imperativ đúng (ngôi `ihr`, `nehmen`): „___ die U-Bahn Linie drei!“", ["Nimmt", "Nehmt", "Nimm", "Nehmen"], "Nehmt", "Các bạn hãy đi tàu điện ngầm tuyến số 3!", "Imperativ ngôi `ihr` lấy dạng chia ngôi `ihr` (`ihr nehmt`) bỏ `ihr` → **Nehmt**.", "Nehmt die U-Bahn Linie drei!"),
        (12, "Chọn Imperativ đúng (ngôi `du`, `fahren`): „___ bitte langsam!“", ["Fähr", "Fahr", "Fährst", "Fahrt"], "Fahr", "Làm ơn lái xe chậm thôi nhé!", "Imperativ ngôi `du` của động từ đổi `a → ä` bỏ Umlaut → **Fahr**.", "Fahr bitte langsam!"),
        (13, "Chọn Imperativ đúng (ngôi `du`, `warten`): „___ bitte fünf Minuten auf mich!“", ["Wart", "Warte", "Wartest", "Wartet"], "Warte", "Làm ơn đợi mình năm phút nhé!", "Gốc `wart-` tận cùng `-t` nên Imperativ ngôi `du` thêm `-e` → **Warte**.", "Warte bitte fünf Minuten auf mich!"),
        (14, "Chọn Imperativ đúng (ngôi `du`, `sein`): „___ bitte pünktlich!“", ["Bist", "Seid", "Sei", "Seien"], "Sei", "Làm ơn hãy đúng giờ nhé!", "Ngoại lệ của `sein` ở Imperativ ngôi `du` là **Sei**.", "Sei bitte pünktlich!"),
        (15, "Chọn Imperativ đúng (ngôi `ihr`, `waschen`): „___ euch die Hände!“", ["Wäscht", "Wascht", "Wasch", "Waschen"], "Wascht", "Các em hãy rửa tay đi!", "Ngôi `ihr` không đổi Umlaut → **Wascht**.", "Wascht euch die Hände!"),
        (16, "Chọn Imperativ đúng (ngôi `du`, `helfen`): „___ mir bitte bei der Arbeit!“", ["Helf", "Helfe", "Hilf", "Hilfst"], "Hilf", "Làm ơn giúp tôi làm việc với!", "`helfen` đổi `e → i` ở ngôi `du`, bỏ `-st` → **Hilf**.", "Hilf mir bitte bei der Arbeit!"),
    ]
    for qn, prm, opts, ans, tr, exp, spk in mc_data:
        exs.append(_ex(qn, "trac_nghiem", prm, opts, ans, exp, {"translation": tr, "audio_text": spk}))

    # 2. ĐIỀN KHUYẾT (16 câu: 17-32)
    dk_data = [
        (17, "Điền dạng đúng của `dürfen`: „Frau Kim, ___ ich das Fenster öffnen?“", "darf", ["darf"], "Bà Kim, tôi có được phép mở cửa sổ không?", "Ngôi `ich` của `dürfen` là **darf**.", "Frau Kim, darf ich das Fenster öffnen?"),
        (18, "Điền dạng đúng của `müssen`: „Ihr ___ morgen früh aufstehen.“", "müsst", ["müsst"], "Ngày mai các bạn phải dậy sớm.", "Ngôi `ihr` của `müssen` là **müsst**.", "Ihr müsst morgen früh aufstehen."),
        (19, "Điền dạng đúng của `dürfen`: „Mein kleiner Bruder ___ abends nur eine Stunde fernsehen.“", "darf", ["darf"], "Em trai nhỏ của tôi buổi tối chỉ được phép xem tivi một tiếng.", "Ngôi `er` của `dürfen` là **darf**.", "Mein kleiner Bruder darf abends nur eine Stunde fernsehen."),
        (20, "Điền dạng đúng của `müssen`: „___ du am Samstag auch arbeiten?“", "Musst", ["Musst", "musst"], "Thứ Bảy bạn cũng phải đi làm à?", "Câu hỏi ngôi `du` của `müssen` là **Musst**.", "Musst du am Samstag auch arbeiten?"),
        (21, "Điền dạng đúng của `dürfen`: „In der Bibliothek ___ wir nicht laut sprechen.“", "dürfen", ["dürfen"], "Trong thư viện chúng tôi không được phép nói to.", "Ngôi `wir` của `dürfen` là **dürfen**.", "In der Bibliothek dürfen wir nicht laut sprechen."),
        (22, "Điền dạng đúng của `müssen`: „Sie sind krank. Sie ___ Medikamente einnehmen.“", "müssen", ["müssen"], "Ngài bị ốm rồi. Ngài phải uống thuốc.", "Ngôi `Sie` của `müssen` là **müssen**.", "Sie sind krank. Sie müssen Medikamente einnehmen."),
        (23, "Điền dạng đúng của `dürfen`: „___ du heute mit deinen Freunden ausgehen?“", "Darfst", ["Darfst", "darfst"], "Hôm nay bạn có được phép đi chơi với bạn bè không?", "Ngôi `du` của `dürfen` là **Darfst**.", "Darfst du heute mit deinen Freunden ausgehen?"),
        (24, "Điền động từ nguyên mẫu (`kochen`): „Müssen wir am Abend ___?“", "kochen", ["kochen"], "Buổi tối chúng ta có phải nấu ăn không?", "Sau Modalverb `müssen`, động từ chính ở cuối câu luôn là nguyên mẫu **kochen**.", "Müssen wir am Abend kochen?"),
        (25, "Điền Imperativ ngôi `du` (`kaufen`): „___ bitte frisches Brot!“", "Kauf", ["Kauf", "Kaufe"], "Làm ơn mua bánh mì tươi nhé!", "`du kaufst` bỏ `du` và `-st` → **Kauf** (hoặc **Kaufe**).", "Kauf bitte frisches Brot!"),
        (26, "Điền Imperativ ngôi `du` (`machen`): „___ bitte deine Hausaufgaben!“", "Mach", ["Mach", "Mache"], "Làm ơn làm bài tập về nhà của con đi!", "`du machst` bỏ `du` và `-st` → **Mach** (hoặc **Mache**).", "Mach bitte deine Hausaufgaben!"),
        (27, "Điền Imperativ ngôi `ihr` (`gehen`): „___ mit dem Hund spazieren!“", "Geht", ["Geht"], "Các bạn hãy dắt chó đi dạo đi!", "Ngôi `ihr` của `gehen` là **Geht**.", "Geht mit dem Hund spazieren!"),
        (28, "Điền Imperativ ngôi `Sie` (`fragen`): „___ Sie bitte den Lehrer!“", "Fragen", ["Fragen"], "Ngài vui lòng hỏi thầy giáo!", "Imperativ ngôi `Sie` dùng nguyên mẫu **Fragen**.", "Fragen Sie bitte den Lehrer!"),
        (29, "Điền Imperativ ngôi `du` (`lesen`): „___ bitte diesen Text laut!“", "Lies", ["Lies"], "Làm ơn đọc to đoạn văn này lên!", "`lesen` đổi `e → ie` ở ngôi `du` (`du liest`), bỏ `-t` → **Lies**.", "Lies bitte diesen Text laut!"),
        (30, "Điền Imperativ ngôi `du` (`öffnen`): „___ bitte die Tür!“", "Öffne", ["Öffne"], "Làm ơn mở cửa ra nhé!", "Gốc `öffn-` thêm `-e` ở Imperativ ngôi `du` → **Öffne**.", "Öffne bitte die Tür!"),
        (31, "Điền Imperativ ngôi `ihr` (`sein`): „Kinder, ___ bitte leise!“", "seid", ["seid", "Seid"], "Các em ơi, hãy giữ trật tự nhé!", "Ngoại lệ của `sein` ở Imperativ ngôi `ihr` là **seid**.", "Kinder, seid bitte leise!"),
        (32, "Điền Imperativ ngôi `du` (`vergessen`): „___ deinen Ausweis nicht!“", "Vergiss", ["Vergiss"], "Đừng quên giấy tờ tùy thân của bạn nhé!", "`vergessen` đổi `e → i` (`du vergisst`) → **Vergiss**.", "Vergiss deinen Ausweis nicht!"),
    ]
    for qn, prm, ans, acc, tr, exp, spk in dk_data:
        exs.append(_ex(qn, "dien_khuyet", prm, None, ans, exp, {"translation": tr, "audio_text": spk, "accepted_answers": acc}))

    # 3. DỊCH TỪ VIỆT -> ĐỨC (6 câu: 33-38)
    vd_w = [
        (33, "Dịch sang tiếng Đức (kèm mạo từ): „tàu điện ngầm“", "die U-Bahn", ["die U-Bahn", "U-Bahn"], "tàu điện ngầm = die U-Bahn", "Tàu điện ngầm là **die U-Bahn** (số nhiều: `die U-Bahnen`)."),
        (34, "Dịch sang tiếng Đức (kèm mạo từ): „thuốc (y tế, số ít)“", "das Medikament", ["das Medikament", "Medikament"], "thuốc = das Medikament", "Thuốc là **das Medikament** (số nhiều: `die Medikamente`)."),
        (35, "Dịch sang tiếng Đức (kèm mạo từ): „bài tập về nhà (số nhiều)“", "die Hausaufgaben", ["die Hausaufgaben", "Hausaufgaben"], "bài tập về nhà = die Hausaufgaben", "Bài tập về nhà (số nhiều) là **die Hausaufgaben**."),
        (36, "Dịch sang tiếng Đức (kèm mạo từ): „nhà ga trung tâm“", "der Hauptbahnhof", ["der Hauptbahnhof", "Hauptbahnhof"], "nhà ga trung tâm = der Hauptbahnhof", "Nhà ga trung tâm là **der Hauptbahnhof**."),
        (37, "Dịch sang tiếng Đức (kèm mạo từ): „bơ“", "die Butter", ["die Butter", "Butter"], "bơ = die Butter", "Bơ là **die Butter** (chỉ dùng số ít)."),
        (38, "Dịch sang tiếng Đức (kèm mạo từ): „bằng lái xe“", "der Führerschein", ["der Führerschein", "Führerschein"], "bằng lái xe = der Führerschein", "Bằng lái xe là **der Führerschein**."),
    ]
    for qn, prm, ans, acc, tr, exp in vd_w:
        exs.append(_ex(qn, "dich_nghia_vd", prm, None, ans, exp, {"translation": tr, "audio_text": ans, "accepted_answers": acc}))

    # 4. DỊCH CỤM NGẮN ĐỨC -> VIỆT (6 câu: 39-44)
    dv_w = [
        (39, "Dịch sang tiếng Việt: „nicht rauchen dürfen“", "không được phép hút thuốc", ["không được phép hút thuốc", "cấm hút thuốc"], "nicht rauchen dürfen = không được phép hút thuốc", "`nicht dürfen` mang nghĩa cấm đoán: **không được phép hút thuốc** (hoặc cấm hút thuốc).", "nicht rauchen dürfen"),
        (40, "Dịch sang tiếng Việt: „Medikamente einnehmen“", "uống thuốc", ["uống thuốc", "dùng thuốc"], "Medikamente einnehmen = uống thuốc", "`einnehmen` dùng riêng cho việc **uống thuốc** (`Medikamente einnehmen`).", "Medikamente einnehmen"),
        (41, "Dịch sang tiếng Việt: „Steigen Sie aus!“", "Ngài hãy xuống xe!", ["Ngài hãy xuống xe!", "Ngài hãy xuống tàu!", "Ngài hãy xuống xe", "Ngài hãy xuống tàu"], "Steigen Sie aus! = Ngài hãy xuống xe / tàu!", "Imperativ ngôi `Sie` của động từ tách `aussteigen` (`Steigen Sie aus!`) nghĩa là **Ngài hãy xuống xe!** (hoặc xuống tàu).", "Steigen Sie aus!"),
        (42, "Dịch sang tiếng Việt: „Wascht euch die Hände!“", "Các em hãy rửa tay đi!", ["Các em hãy rửa tay đi!", "Các bạn hãy rửa tay đi!", "Các em hãy rửa tay đi", "Các bạn hãy rửa tay đi"], "Wascht euch die Hände! = Các bạn hãy rửa tay đi!", "Imperativ ngôi `ihr` của `sich die Hände waschen` (`Wascht euch die Hände!`): **Các em hãy rửa tay đi!**.", "Wascht euch die Hände!"),
        (43, "Dịch sang tiếng Việt: „Gib mir bitte die Butter!“", "Làm ơn đưa cho tôi bơ với!", ["Làm ơn đưa cho tôi bơ với!", "Cho mình xin bơ với!", "Làm ơn đưa cho tôi bơ với"], "Gib mir bitte die Butter! = Làm ơn đưa cho tôi bơ với!", "Imperativ ngôi `du` của `geben` là `Gib`: **Làm ơn đưa cho tôi bơ với!**.", "Gib mir bitte die Butter!"),
        (44, "Dịch sang tiếng Việt: „Sei pünktlich!“", "Hãy đúng giờ nhé!", ["Hãy đúng giờ nhé!", "Đúng giờ nhé!", "Hãy đúng giờ nhé"], "Sei pünktlich! = Hãy đúng giờ nhé!", "`Sei` là dạng Imperativ ngôi `du` của `sein`: **Hãy đúng giờ nhé!**.", "Sei pünktlich!"),
    ]
    for qn, prm, ans, acc, tr, exp, spk in dv_w:
        exs.append(_ex(qn, "dich_nghia_dv", prm, None, ans, exp, {"translation": tr, "audio_text": spk, "accepted_answers": acc}))

    # 5. NỐI Ô (8 câu: 45-52)
    noi_data = [
        (45, "Nối ngôi với dạng chia đúng của `dürfen`:", [
            {"left": "ich", "right": "darf"},
            {"left": "du", "right": "darfst"},
            {"left": "wir", "right": "dürfen"},
            {"left": "ihr", "right": "dürft"},
        ], "tôi được phép; bạn được phép; chúng tôi được phép; các bạn được phép.", "Chia `dürfen`: ich **darf**, du **darfst**, wir **dürfen**, ihr **dürft**."),
        (46, "Nối ngôi với dạng chia đúng của `müssen`:", [
            {"left": "ich", "right": "muss (ich)"},
            {"left": "du", "right": "musst"},
            {"left": "er", "right": "muss (er)"},
            {"left": "ihr", "right": "müsst"},
        ], "tôi phải; bạn phải; anh ấy phải; các bạn phải.", "Chia `müssen`: ich **muss (ich)**, du **musst**, er **muss (er)**, ihr **müsst**."),
        (47, "Nối tình huống với câu phù hợp:", [
            {"left": "Tôi bị ốm", "right": "Ich muss Medikamente einnehmen."},
            {"left": "Tủ lạnh trống rỗng", "right": "Wir müssen einkaufen."},
            {"left": "Trong tàu điện ngầm", "right": "In der U-Bahn darf man nicht rauchen."},
            {"left": "Trẻ em rất vui", "right": "Sie dürfen im Garten spielen."},
        ], "Tôi bị ốm – phải uống thuốc; Tủ lạnh trống – phải đi mua; Tàu điện ngầm – cấm hút thuốc; Trẻ vui – được phép chơi.", "Khớp ngữ cảnh: **Ich muss Medikamente einnehmen.**, **Wir müssen einkaufen.**, **In der U-Bahn darf man nicht rauchen.**, **Sie dürfen im Garten spielen.**"),
        (48, "Nối động từ nguyên mẫu với Imperativ ngôi `du`:", [
            {"left": "geben", "right": "Gib!"},
            {"left": "nehmen", "right": "Nimm!"},
            {"left": "helfen", "right": "Hilf!"},
            {"left": "sein", "right": "Sei!"},
        ], "Hãy đưa!; Hãy lấy!; Hãy giúp!; Hãy là!", "Imperativ `du`: geben → **Gib!**, nehmen → **Nimm!**, helfen → **Hilf!**, sein → **Sei!**."),
        (49, "Nối động từ nguyên mẫu với Imperativ ngôi `du` (nhóm bỏ Umlaut / thêm `-e`):", [
            {"left": "fahren", "right": "Fahr!"},
            {"left": "schlafen", "right": "Schlaf!"},
            {"left": "warten", "right": "Warte!"},
            {"left": "öffnen", "right": "Öffne!"},
        ], "Hãy lái xe!; Hãy ngủ!; Hãy đợi!; Hãy mở!", "`fahren/schlafen` bỏ Umlaut (**Fahr!**, **Schlaf!**); `warten/öffnen` thêm `-e` (**Warte!**, **Öffne!**)."),
        (50, "Nối câu Imperativ với ngôi tương ứng:", [
            {"left": "Gehen Sie links!", "right": "Sie"},
            {"left": "Geht spazieren!", "right": "ihr (gehen)"},
            {"left": "Ruf deine Mutter an!", "right": "du"},
            {"left": "Seid leise!", "right": "ihr (sein)"},
        ], "Ngài đi trái; Các bạn đi dạo; Bạn gọi cho mẹ; Các em giữ trật tự.", "`Gehen Sie` → **Sie**, `Geht spazieren!` → **ihr (gehen)**, `Ruf ... an!` → **du**, `Seid leise!` → **ihr (sein)**."),
        (51, "Nối động từ tách với Imperativ ngôi `du`:", [
            {"left": "anrufen", "right": "Ruf … an!"},
            {"left": "aussteigen", "right": "Steig … aus!"},
            {"left": "aufräumen", "right": "Räum … auf!"},
            {"left": "einnehmen", "right": "Nimm … ein!"},
        ], "Hãy gọi điện!; Hãy xuống xe!; Hãy dọn dẹp!; Hãy uống thuốc!", "Tiền tố đứng cuối câu: **Ruf … an!**, **Steig … aus!**, **Räum … auf!**, **Nimm … ein!**."),
        (52, "Nối nơi chốn với nội quy đúng:", [
            {"left": "Im Museum", "right": "Man darf nicht fotografieren."},
            {"left": "In der Bibliothek", "right": "Man darf nicht laut sprechen."},
            {"left": "Bei Rot an der Ampel", "right": "Man muss warten."},
            {"left": "Im Flugzeug", "right": "Man darf nicht rauchen."},
        ], "Bảo tàng – cấm chụp ảnh; Thư viện – cấm nói to; Đèn đỏ – phải chờ; Máy bay – cấm hút thuốc.", "Nội quy chuẩn: **Man darf nicht fotografieren.**, **Man darf nicht laut sprechen.**, **Man muss warten.**, **Man darf nicht rauchen.**"),
    ]
    for qn, prm, pairs, tr, exp in noi_data:
        ans = "; ".join(f"{p['left']} -> {p['right']}" for p in pairs)
        exs.append(_ex(qn, "noi_o", prm, None, ans, exp, {"translation": tr, "noi_o_pairs": pairs}))

    # 6. ĐIỀN 2 CHỖ TRỐNG TẠO CÂU (10 câu: 53-62)
    dtc_data = [
        (53, "Điền 2 từ: `In der U-Bahn [1] man [2] rauchen.` (`nicht dürfen`)", "darf / nicht", "Trong tàu điện ngầm người ta không được phép hút thuốc.", "`man` + **darf** + **nicht** + `rauchen`.", "In der U-Bahn darf man nicht rauchen."),
        (54, "Điền 2 từ: `Frau Meier, Sie [1] hier [2] telefonieren.` (`nicht dürfen`)", "dürfen / nicht", "Bà Meier, bà không được phép gọi điện ở đây.", "Ngôi `Sie` → **dürfen** ... **nicht**.", "Frau Meier, Sie dürfen hier nicht telefonieren."),
        (55, "Điền 2 từ: `Ich bin krank. Ich [1] Medikamente [2].` (`müssen`, `einnehmen`)", "muss / einnehmen", "Tôi bị ốm. Tôi phải uống thuốc.", "`ich` → **muss**; động từ tách không tách khi đi với Modalverb → **einnehmen** ở cuối câu.", "Ich bin krank. Ich muss Medikamente einnehmen."),
        (56, "Điền 2 từ: `[1] ihr am Wochenende ins Kino [2]?` (`dürfen`, `gehen`)", "Dürft / gehen", "Cuối tuần các bạn có được phép đi rạp chiếu phim không?", "Ngôi `ihr` → **Dürft**, nguyên mẫu **gehen** ở cuối câu.", "Dürft ihr am Wochenende ins Kino gehen?"),
        (57, "Điền 2 từ: `[1] Sie am Hauptbahnhof [2]!` (Imperativ `Sie`, `aussteigen`)", "Steigen / aus", "Ngài hãy xuống ở nhà ga trung tâm!", "Imperativ `Sie` của động từ tách `aussteigen`: **Steigen** Sie ... **aus**!", "Steigen Sie am Hauptbahnhof aus!"),
        (58, "Điền 2 từ: `[1] deine Mutter [2]!` (Imperativ `du`, `anrufen`)", "Ruf / an", "Hãy gọi điện cho mẹ của bạn đi!", "Imperativ `du` của `anrufen`: **Ruf** ... **an**!", "Ruf deine Mutter an!"),
        (59, "Điền 2 từ: `[1] bitte dein Zimmer [2]!` (Imperativ `du`, `aufräumen`)", "Räum / auf", "Làm ơn dọn dẹp phòng của con đi!", "Imperativ `du` của `aufräumen`: **Räum** ... **auf**!", "Räum bitte dein Zimmer auf!"),
        (60, "Điền 2 từ: `[1] bitte schnell in den Bus [2]!` (Imperativ `ihr`, `einsteigen`)", "Steigt / ein", "Các bạn hãy nhanh chóng lên xe buýt đi!", "Imperativ `ihr` của `einsteigen`: **Steigt** ... **ein**!", "Steigt bitte schnell in den Bus ein!"),
        (61, "Điền 2 từ: `Am Sonntag [1] wir [2] arbeiten.` (`nicht müssen` — không cần phải)", "müssen / nicht", "Chủ nhật chúng tôi không cần phải làm việc.", "Không bắt buộc dùng **müssen** ... **nicht**.", "Am Sonntag müssen wir nicht arbeiten."),
        (62, "Điền 2 từ: `[1] bitte das Fenster [2]!` (Imperativ `du`, `aufmachen`)", "Mach / auf", "Làm ơn mở cửa sổ ra nhé!", "Imperativ `du` của `aufmachen`: **Mach** ... **auf**!", "Mach bitte das Fenster auf!"),
    ]
    for qn, prm, ans, tr, exp, spk in dtc_data:
        p1, p2 = [x.strip() for x in ans.split("/")]
        exs.append(_ex(qn, "dien_tao_cau", prm, None, ans, exp, {
            "translation": tr, "audio_text": spk,
            "accepted_answers": [ans, f"{p1}/{p2}", f"[1] {p1}; [2] {p2}"],
        }))

    # 7. NGHE de-DE VÀ ĐIỀN TỪ (10 câu: 63-72)
    nghe_data = [
        (63, "Markus freut sich, er darf Computer spielen.", "Markus freut sich, er ___ Computer spielen.", "darf", "Markus rất vui, cậu ấy được phép chơi máy tính.", "Ngôi `er` của `dürfen` là **darf**."),
        (64, "Musst du heute Hausaufgaben machen?", "___ du heute Hausaufgaben machen?", "Musst", "Hôm nay bạn có phải làm bài tập về nhà không?", "Ngôi `du` của `müssen` là **Musst**."),
        (65, "Hier darf man nicht parken.", "Hier ___ man nicht parken.", "darf", "Ở đây người ta không được phép đỗ xe.", "Lệnh cấm với `man` → **darf** nicht."),
        (66, "Wir müssen einkaufen, der Kühlschrank ist leer.", "Wir ___ einkaufen, der Kühlschrank ist leer.", "müssen", "Chúng ta phải đi mua sắm, tủ lạnh trống rỗng rồi.", "Ngôi `wir` của `müssen` là **müssen**."),
        (67, "Gehen Sie links!", "___ Sie links!", "Gehen", "Ngài hãy đi về bên trái!", "Imperativ ngôi `Sie` là **Gehen** Sie."),
        (68, "Nehmt die U-Bahn Linie drei!", "___ die U-Bahn Linie drei!", "Nehmt", "Các bạn hãy đi tàu điện ngầm tuyến số 3!", "Imperativ ngôi `ihr` của `nehmen` là **Nehmt**."),
        (69, "Gib mir bitte die Butter!", "___ mir bitte die Butter!", "Gib", "Làm ơn đưa cho tôi bơ với!", "Imperativ ngôi `du` của `geben` là **Gib**."),
        (70, "Wascht euch die Hände!", "___ euch die Hände!", "Wascht", "Các em hãy rửa tay đi!", "Imperativ ngôi `ihr` của `waschen` là **Wascht**."),
        (71, "Ruf deine Mutter an!", "___ deine Mutter an!", "Ruf", "Hãy gọi điện cho mẹ của bạn đi!", "Imperativ ngôi `du` của `anrufen` là **Ruf** … an."),
        (72, "Warte bitte auf mich!", "___ bitte auf mich!", "Warte", "Làm ơn đợi mình nhé!", "Imperativ ngôi `du` của `warten` thêm `-e` → **Warte**."),
    ]
    for qn, aud, disp, ans, tr, exp in nghe_data:
        exs.append(_ex(qn, "nghe_dien", f"Nghe và điền từ còn thiếu: „{disp}“", None, ans, exp, {
            "display_sentence": disp, "translation": tr, "audio_text": aud, "full_sentence": aud, "accepted_answers": [ans],
        }))

    # 8. DỊCH CÂU VIỆT -> ĐỨC (8 câu: 73-80)
    vd_s = [
        (73, "Dịch sang tiếng Đức: „Ở đây người ta không được phép hút thuốc.“", "Hier darf man nicht rauchen.", ["Hier darf man nicht rauchen.", "Man darf hier nicht rauchen."], "Ở đây người ta không được phép hút thuốc.", "Lệnh cấm dùng `nicht dürfen` → **Hier darf man nicht rauchen.**"),
        (74, "Dịch sang tiếng Đức: „Tôi có được phép ngồi ở đây không?“", "Darf ich hier sitzen?", ["Darf ich hier sitzen?"], "Tôi có được phép ngồi ở đây không?", "Câu hỏi xin phép ngôi `ich` → **Darf ich hier sitzen?**"),
        (75, "Dịch sang tiếng Đức: „Chúng tôi phải làm bài tập về nhà hôm nay.“", "Wir müssen heute Hausaufgaben machen.", ["Wir müssen heute Hausaufgaben machen.", "Heute müssen wir Hausaufgaben machen."], "Chúng tôi phải làm bài tập về nhà hôm nay.", "`wir müssen` + nguyên mẫu `machen` ở cuối câu → **Wir müssen heute Hausaufgaben machen.**"),
        (76, "Dịch sang tiếng Đức: „Bọn trẻ được phép chơi trong vườn.“", "Die Kinder dürfen im Garten spielen.", ["Die Kinder dürfen im Garten spielen."], "Bọn trẻ được phép chơi trong vườn.", "`Die Kinder` (số nhiều) + `dürfen` + `spielen` cuối câu → **Die Kinder dürfen im Garten spielen.**"),
        (77, "Dịch sang tiếng Đức (ngôi `du`): „Làm ơn mua bánh mì nhé!“", "Kauf bitte Brot!", ["Kauf bitte Brot!", "Kaufe bitte Brot!"], "Làm ơn mua bánh mì nhé!", "Imperativ ngôi `du` của `kaufen` → **Kauf bitte Brot!** (hoặc **Kaufe bitte Brot!**)."),
        (78, "Dịch sang tiếng Đức (ngôi `du`): „Làm ơn giúp mình với!“", "Hilf mir bitte!", ["Hilf mir bitte!", "Bitte hilf mir!"], "Làm ơn giúp mình với!", "Imperativ ngôi `du` của `helfen` (`e → i`) → **Hilf mir bitte!**"),
        (79, "Dịch sang tiếng Đức (ngôi `Sie`): „Ngài hãy hỏi thầy giáo!“", "Fragen Sie den Lehrer!", ["Fragen Sie den Lehrer!"], "Ngài hãy hỏi thầy giáo!", "Imperativ ngôi `Sie` → **Fragen Sie den Lehrer!**"),
        (80, "Dịch sang tiếng Đức (ngôi `ihr`): „Các bạn hãy dắt chó đi dạo đi!“", "Geht mit dem Hund spazieren!", ["Geht mit dem Hund spazieren!"], "Các bạn hãy dắt chó đi dạo đi!", "Imperativ ngôi `ihr` của `spazieren gehen` → **Geht mit dem Hund spazieren!**"),
    ]
    for qn, prm, ans, acc, tr, exp in vd_s:
        exs.append(_ex(qn, "dich_cau_vd", prm, None, ans, exp, {"translation": tr, "audio_text": ans, "accepted_answers": acc}))

    # 9. DỊCH CÂU ĐỨC -> VIỆT (8 câu: 81-88)
    dv_s = [
        (81, "Dịch sang tiếng Việt: „Im Museum darf man nicht fotografieren.“", "Trong bảo tàng người ta không được phép chụp ảnh.", ["Trong bảo tàng người ta không được phép chụp ảnh.", "Ở bảo tàng không được phép chụp ảnh."], "Trong bảo tàng người ta không được phép chụp ảnh.", "`darf ... nicht fotografieren` = không được phép chụp ảnh → **Trong bảo tàng người ta không được phép chụp ảnh.**", "Im Museum darf man nicht fotografieren."),
        (82, "Dịch sang tiếng Việt: „Ich bin krank und muss Medikamente einnehmen.“", "Tôi bị ốm và phải uống thuốc.", ["Tôi bị ốm và phải uống thuốc.", "Mình bị ốm và phải uống thuốc."], "Tôi bị ốm và phải uống thuốc.", "`muss Medikamente einnehmen` = phải uống thuốc → **Tôi bị ốm và phải uống thuốc.**", "Ich bin krank und muss Medikamente einnehmen."),
        (83, "Dịch sang tiếng Việt: „Dürft ihr heute Abend fernsehen?“", "Tối nay các bạn có được phép xem tivi không?", ["Tối nay các bạn có được phép xem tivi không?", "Tối nay các em có được phép xem tivi không?"], "Tối nay các bạn có được phép xem tivi không?", "`Dürft ihr` = các bạn có được phép không; `fernsehen` = xem tivi → **Tối nay các bạn có được phép xem tivi không?**", "Dürft ihr heute Abend fernsehen?"),
        (84, "Dịch sang tiếng Việt: „Am Sonntag muss ich nicht früh aufstehen.“", "Chủ nhật tôi không cần phải dậy sớm.", ["Chủ nhật tôi không cần phải dậy sớm.", "Vào Chủ nhật tôi không phải dậy sớm."], "Chủ nhật tôi không cần phải dậy sớm.", "`nicht müssen` = không cần phải (không bắt buộc) → **Chủ nhật tôi không cần phải dậy sớm.**", "Am Sonntag muss ich nicht früh aufstehen."),
        (85, "Dịch sang tiếng Việt: „Steigen Sie am Hauptbahnhof aus!“", "Ngài hãy xuống ở nhà ga trung tâm!", ["Ngài hãy xuống ở nhà ga trung tâm!", "Quý khách hãy xuống ở ga trung tâm!"], "Ngài hãy xuống ở nhà ga trung tâm!", "Imperativ `Sie` của `aussteigen` (`Steigen Sie ... aus!`) → **Ngài hãy xuống ở nhà ga trung tâm!**", "Steigen Sie am Hauptbahnhof aus!"),
        (86, "Dịch sang tiếng Việt: „Mach bitte das Licht aus!“", "Làm ơn tắt đèn đi nhé!", ["Làm ơn tắt đèn đi nhé!", "Hãy tắt đèn đi nhé!"], "Làm ơn tắt đèn đi nhé!", "Imperativ `du` của `ausmachen` (`Mach ... aus!`) → **Làm ơn tắt đèn đi nhé!**", "Mach bitte das Licht aus!"),
        (87, "Dịch sang tiếng Việt: „Vergiss deinen Schlüssel nicht!“", "Đừng quên chìa khóa của bạn nhé!", ["Đừng quên chìa khóa của bạn nhé!", "Bạn đừng quên chìa khóa nhé!"], "Đừng quên chìa khóa của bạn nhé!", "Imperativ `du` của `vergessen` (`Vergiss`) → **Đừng quên chìa khóa của bạn nhé!**", "Vergiss deinen Schlüssel nicht!"),
        (88, "Dịch sang tiếng Việt: „Seien Sie bitte pünktlich!“", "Ngài vui lòng đúng giờ!", ["Ngài vui lòng đúng giờ!", "Ngài làm ơn hãy đúng giờ!"], "Ngài vui lòng đúng giờ!", "Imperativ `Sie` của `sein` là `Seien Sie` → **Ngài vui lòng đúng giờ!**", "Seien Sie bitte pünktlich!"),
    ]
    for qn, prm, ans, acc, tr, exp, spk in dv_s:
        exs.append(_ex(qn, "dich_cau_dv", prm, None, ans, exp, {"translation": tr, "audio_text": spk, "accepted_answers": acc}))

    # 10. SẮP XẾP TỪ THÀNH CÂU (10 câu: 89-98)
    sx_data = [
        (89, ["darf", "In der U-Bahn", "nicht", "man", "rauchen"], "In der U-Bahn darf man nicht rauchen.", ["In der U-Bahn darf man nicht rauchen.", "Man darf in der U-Bahn nicht rauchen."], "Trong tàu điện ngầm người ta không được phép hút thuốc.", "Modalverb `darf` ở vị trí 2, `rauchen` cuối câu: **In der U-Bahn darf man nicht rauchen.**"),
        (90, ["muss", "Medikamente", "Ich", "einnehmen"], "Ich muss Medikamente einnehmen.", ["Ich muss Medikamente einnehmen."], "Tôi phải uống thuốc.", "`muss` ở vị trí 2, `einnehmen` cuối câu: **Ich muss Medikamente einnehmen.**"),
        (91, ["dürfen", "hier", "Sie", "telefonieren", "nicht"], "Sie dürfen hier nicht telefonieren.", ["Sie dürfen hier nicht telefonieren."], "Ngài không được phép gọi điện ở đây.", "Khung câu phủ định lệnh cấm: **Sie dürfen hier nicht telefonieren.**"),
        (92, ["du", "Musst", "heute", "machen", "Hausaufgaben"], "Musst du heute Hausaufgaben machen?", ["Musst du heute Hausaufgaben machen?"], "Hôm nay bạn có phải làm bài tập về nhà không?", "Câu hỏi Ja/Nein: **Musst du heute Hausaufgaben machen?**"),
        (93, ["Dürft", "ins Kino", "ihr", "gehen"], "Dürft ihr ins Kino gehen?", ["Dürft ihr ins Kino gehen?"], "Các bạn có được phép đi rạp chiếu phim không?", "Câu hỏi xin phép ngôi `ihr`: **Dürft ihr ins Kino gehen?**"),
        (94, ["die U-Bahn", "Nehmt", "Linie drei"], "Nehmt die U-Bahn Linie drei!", ["Nehmt die U-Bahn Linie drei!"], "Các bạn hãy đi tàu điện ngầm tuyến số 3!", "Imperativ `ihr` đứng đầu câu: **Nehmt die U-Bahn Linie drei!**"),
        (95, ["Sie", "am Hauptbahnhof", "Steigen", "aus"], "Steigen Sie am Hauptbahnhof aus!", ["Steigen Sie am Hauptbahnhof aus!"], "Ngài hãy xuống ở nhà ga trung tâm!", "Imperativ `Sie` động từ tách: **Steigen Sie am Hauptbahnhof aus!**"),
        (96, ["deine Mutter", "Ruf", "an"], "Ruf deine Mutter an!", ["Ruf deine Mutter an!"], "Hãy gọi điện cho mẹ của bạn đi!", "Imperativ `du` động từ tách: **Ruf deine Mutter an!**"),
        (97, ["mir", "Gib", "die Butter", "bitte"], "Gib mir bitte die Butter!", ["Gib mir bitte die Butter!", "Bitte gib mir die Butter!"], "Làm ơn đưa cho tôi bơ với!", "Imperativ `du` của `geben`: **Gib mir bitte die Butter!**"),
        (98, ["euch", "Wascht", "die Hände"], "Wascht euch die Hände!", ["Wascht euch die Hände!"], "Các em hãy rửa tay đi!", "Imperativ `ihr` của `waschen`: **Wascht euch die Hände!**"),
    ]
    for qn, words, ans, acc, tr, exp in sx_data:
        exs.append(_ex(qn, "sap_xep_cau", f"Sắp xếp: [{' | '.join(words)}]", None, ans, exp, {
            "tokens": words, "words": words, "translation": tr, "audio_text": ans, "accepted_answers": acc,
        }))

    # 11. PHÂN LOẠI der / die / das (4 câu: 99-102)
    plg_data = [
        (99, [("Hauptbahnhof", "der", "nhà ga trung tâm"), ("U-Bahn", "die", "tàu điện ngầm"), ("Medikament", "das", "thuốc"), ("Führerschein", "der", "bằng lái xe")]),
        (100, [("Butter", "die", "bơ"), ("Schild", "das", "biển báo"), ("Parkplatz", "der", "bãi đỗ xe"), ("Bibliothek", "die", "thư viện")]),
        (101, [("Ausweis", "der", "giấy tờ tùy thân"), ("Tablette", "die", "viên thuốc"), ("Krankenhaus", "das", "bệnh viện"), ("Ampel", "die", "đèn giao thông")]),
        (102, [("Schlüssel", "der", "chìa khóa"), ("Regel", "die", "quy tắc"), ("Verbot", "das", "lệnh cấm"), ("Eingang", "der", "lối vào")]),
    ]
    for qn, quad in plg_data:
        items = [{"word": w, "article": a, "meaning": m} for w, a, m in quad]
        prm = "Xếp 4 danh từ vào đúng mạo từ: " + " | ".join(w for w, _, _ in quad)
        ans = ", ".join(f"{a} {w}" for w, a, _ in quad)
        tr = "; ".join(m for _, _, m in quad) + "."
        exp = ", ".join(f"**{a} {w}**" for w, a, _ in quad) + "."
        exs.append(_ex(qn, "phan_loai_giong", prm, None, ans, exp, {"translation": tr, "items": items}))

    # 12. TÌM LỖI VÀ SỬA CÂU (10 câu: 103-112)
    tls_data = [
        (103, "Câu sai: „Ich darfe heute ins Kino gehen.“ Hãy sửa lại.", "Ich darfe heute ins Kino gehen.", "Ich darf heute ins Kino gehen.", "Hôm nay tôi được phép đi rạp chiếu phim.", "Ngôi `ich` của `dürfen` là **darf** (không thêm `-e`). Câu đúng: **Ich darf heute ins Kino gehen.**"),
        (104, "Câu sai: „In der U-Bahn muss man nicht rauchen.“ (ý muốn nói: Cấm hút thuốc). Hãy sửa lại.", "In der U-Bahn muss man nicht rauchen.", "In der U-Bahn darf man nicht rauchen.", "Trong tàu điện ngầm người ta không được phép hút thuốc.", "Cấm đoán dùng **darf ... nicht**, không dùng `muss ... nicht`. Câu đúng: **In der U-Bahn darf man nicht rauchen.**"),
        (105, "Câu sai: „Er musst heute viel arbeiten.“ Hãy sửa lại.", "Er musst heute viel arbeiten.", "Er muss heute viel arbeiten.", "Hôm nay anh ấy phải làm việc nhiều.", "Ngôi `er` của `müssen` là **muss** (không có `-t`). Câu đúng: **Er muss heute viel arbeiten.**"),
        (106, "Câu sai: „Ich muss nehme Medikamente ein.“ Hãy sửa lại.", "Ich muss nehme Medikamente ein.", "Ich muss Medikamente einnehmen.", "Tôi phải uống thuốc.", "Đi với Modalverb, động từ tách không tách và đứng cuối câu dạng nguyên mẫu → **Ich muss Medikamente einnehmen.**"),
        (107, "Câu sai: „Geb mir bitte die Butter!“ Hãy sửa lại.", "Geb mir bitte die Butter!", "Gib mir bitte die Butter!", "Làm ơn đưa cho tôi bơ với!", "`geben` đổi nguyên âm `e → i` ở Imperativ ngôi `du` → **Gib mir bitte die Butter!**"),
        (108, "Câu sai: „Fähr bitte langsam!“ Hãy sửa lại.", "Fähr bitte langsam!", "Fahr bitte langsam!", "Làm ơn lái xe chậm thôi!", "Imperativ ngôi `du` bỏ Umlaut `ä` → **Fahr bitte langsam!**"),
        (109, "Câu sai: „Machst deine Hausaufgaben!“ Hãy sửa lại.", "Machst deine Hausaufgaben!", "Mach deine Hausaufgaben!", "Hãy làm bài tập về nhà đi!", "Imperativ ngôi `du` phải bỏ đuôi `-st` → **Mach deine Hausaufgaben!**"),
        (110, "Câu sai: „Wart bitte auf mich!“ Hãy sửa lại.", "Wart bitte auf mich!", "Warte bitte auf mich!", "Làm ơn đợi mình nhé!", "Gốc `wart-` tận cùng `-t` phải thêm `-e` → **Warte bitte auf mich!**"),
        (111, "Câu sai: „Bist bitte pünktlich!“ Hãy sửa lại.", "Bist bitte pünktlich!", "Sei bitte pünktlich!", "Làm ơn hãy đúng giờ nhé!", "Ngoại lệ `sein` ở Imperativ ngôi `du` là **Sei** → **Sei bitte pünktlich!**"),
        (112, "Câu sai: „Aussteigen Sie am Hauptbahnhof!“ Hãy sửa lại.", "Aussteigen Sie am Hauptbahnhof!", "Steigen Sie am Hauptbahnhof aus!", "Ngài hãy xuống ở nhà ga trung tâm!", "Động từ tách ở Imperativ phải tách tiền tố `aus` xuống cuối câu → **Steigen Sie am Hauptbahnhof aus!**"),
    ]
    for qn, prm, wrong_s, ans, tr, exp in tls_data:
        exs.append(_ex(qn, "tim_loi_sai", prm, None, ans, exp, {
            "translation": tr, "audio_text": ans, "wrong_sentence": wrong_s, "accepted_answers": [ans],
        }))

    # 13. ĐỌC HIỂU ĐÚNG / SAI (6 câu: 113-118)
    p_a_de = "Am Samstag hat Jonas frei. Er muss nicht zur Schule gehen. Aber seine Mutter sagt: ‚Jonas, räum zuerst dein Zimmer auf und kauf bitte Brot beim Bäcker! Danach darfst du zwei Stunden Computer spielen.‘ Jonas macht alles schnell. Am Abend darf er auch mit seinen Freunden ins Kino gehen."
    p_a_spk = "Am Samstag hat Jonas frei. Er muss nicht zur Schule gehen. Aber seine Mutter sagt, Jonas, räum zuerst dein Zimmer auf und kauf bitte Brot beim Bäcker! Danach darfst du zwei Stunden Computer spielen. Jonas macht alles schnell. Am Abend darf er auch mit seinen Freunden ins Kino gehen."
    p_a_vi = "Thứ Bảy Jonas được nghỉ. Cậu ấy không cần phải đi học. Nhưng mẹ cậu nói: ‚Jonas, trước tiên con hãy dọn phòng và làm ơn mua bánh mì ở tiệm bánh nhé! Sau đó con được phép chơi máy tính hai tiếng.‘ Jonas làm mọi thứ thật nhanh. Buổi tối cậu ấy cũng được phép đi xem phim với bạn bè."

    p_b_de = "Im Stadtkrankenhaus gibt es klare Regeln. Im ganzen Haus darf man nicht rauchen. In den Patientenzimmern darf man nicht laut telefonieren. Besucher müssen vor 20 Uhr das Krankenhaus verlassen. Die Ärzte sagen den Patienten: ‚Nehmen Sie Ihre Medikamente regelmäßig ein und bleiben Sie im Bett!‘"
    p_b_spk = "Im Stadtkrankenhaus gibt es klare Regeln. Im ganzen Haus darf man nicht rauchen. In den Patientenzimmern darf man nicht laut telefonieren. Besucher müssen vor zwanzig Uhr das Krankenhaus verlassen. Die Ärzte sagen den Patienten, Nehmen Sie Ihre Medikamente regelmäßig ein und bleiben Sie im Bett!"
    p_b_vi = "Trong bệnh viện thành phố có những nội quy rõ ràng. Trong toàn bộ tòa nhà không được phép hút thuốc. Trong phòng bệnh nhân không được phép gọi điện nói to. Khách thăm phải rời bệnh viện trước 20 giờ. Các bác sĩ dặn bệnh nhân: ‚Quý vị hãy uống thuốc đều đặn và ở trên giường nghỉ ngơi!‘"

    ds_data = [
        (113, p_a_de, p_a_vi, p_a_spk, "Mệnh đề: „Jonas muss am Samstag zur Schule gehen.“", "Falsch", "Thứ Bảy Jonas phải đi học.", "**Falsch** — đoạn văn viết *Er muss nicht zur Schule gehen*."),
        (114, p_a_de, p_a_vi, p_a_spk, "Mệnh đề: „Jonas muss zuerst sein Zimmer aufräumen und Brot kaufen.“", "Richtig", "Trước tiên Jonas phải dọn phòng và mua bánh mì.", "**Richtig** — mẹ cậu yêu cầu *räum zuerst dein Zimmer auf und kauf bitte Brot*."),
        (115, p_a_de, p_a_vi, p_a_spk, "Mệnh đề: „Am Abend darf Jonas nicht ins Kino gehen.“", "Falsch", "Buổi tối Jonas không được phép đi rạp chiếu phim.", "**Falsch** — câu cuối viết *Am Abend darf er auch mit seinen Freunden ins Kino gehen*."),
        (116, p_b_de, p_b_vi, p_b_spk, "Mệnh đề: „Im Krankenhaus darf man rauchen.“", "Falsch", "Trong bệnh viện người ta được phép hút thuốc.", "**Falsch** — đoạn văn viết *Im ganzen Haus darf man nicht rauchen*."),
        (117, p_b_de, p_b_vi, p_b_spk, "Mệnh đề: „Besucher müssen vor 20 Uhr gehen.“", "Richtig", "Khách thăm phải rời đi trước 20 giờ.", "**Richtig** — trùng khớp với *Besucher müssen vor 20 Uhr das Krankenhaus verlassen*."),
        (118, p_b_de, p_b_vi, p_b_spk, "Mệnh đề: „Die Patienten sollen ihre Medikamente regelmäßig einnehmen.“", "Richtig", "Các bệnh nhân nên uống thuốc đều đặn.", "**Richtig** — bác sĩ yêu cầu *Nehmen Sie Ihre Medikamente regelmäßig ein!*."),
    ]
    for qn, pde, pvi, pspk, prm, ans, tr, exp in ds_data:
        exs.append(_ex(qn, "dung_sai", prm, ["Richtig", "Falsch"], ans, exp, {
            "reading_text": pde, "reading_translation": pvi, "translation": tr, "audio_text": pspk, "accepted_answers": [ans],
        }))

    # 14. SẮP XẾP HỘI THOẠI (4 câu: 119-122)
    ht_data = [
        (119, "Xin phép chơi máy tính.", [
            ("Markus", "Mama, darf ich jetzt Computer spielen?", "Mẹ ơi, bây giờ con có được chơi máy tính không?"),
            ("Mutter", "Hast du schon deine Hausaufgaben gemacht?", "Con đã làm bài tập về nhà chưa?"),
            ("Markus", "Noch nicht, ich muss noch Mathe machen.", "Vẫn chưa ạ, con còn phải làm môn Toán."),
            ("Mutter", "Dann mach zuerst deine Hausaufgaben! Danach darfst du spielen.", "Vậy trước tiên hãy làm bài tập đi! Sau đó con được phép chơi."),
        ], "Xin phép → mẹ hỏi bài tập → thừa nhận phải làm Toán → mẹ ra lệnh (`mach!`) rồi mới cho phép (`darfst`). Thứ tự **1 -> 2 -> 3 -> 4**."),
        (120, "Hỏi đường đi tàu điện ngầm.", [
            ("Tourist", "Entschuldigung, wie komme ich zum Hauptbahnhof?", "Xin lỗi, tôi đi đến nhà ga trung tâm bằng cách nào ạ?"),
            ("Passant", "Nehmen Sie die U-Bahn Linie drei!", "Ngài hãy đi tàu điện ngầm tuyến số 3!"),
            ("Tourist", "Und wo muss ich aussteigen?", "Và tôi phải xuống ở đâu ạ?"),
            ("Passant", "Steigen Sie nach vier Stationen am Hauptbahnhof aus!", "Ngài hãy xuống sau bốn trạm ở nhà ga trung tâm!"),
        ], "Hỏi đường → chỉ tuyến tàu (`Nehmen Sie`) → hỏi trạm xuống (`muss ich`) → hướng dẫn xuống (`Steigen Sie ... aus`). Thứ tự **1 -> 2 -> 3 -> 4**."),
        (121, "Nội quy trong thư viện.", [
            ("Mitarbeiterin", "Entschuldigung, Frau Meier! Sie dürfen hier nicht telefonieren.", "Xin lỗi bà Meier! Bà không được phép gọi điện ở đây."),
            ("Frau Meier", "Oh, tut mir leid! Darf ich draußen telefonieren?", "Ồ, tôi xin lỗi! Tôi có được phép gọi điện ở bên ngoài không?"),
            ("Mitarbeiterin", "Ja, vor der Tür dürfen Sie telefonieren.", "Vâng, ở trước cửa bà được phép gọi điện."),
            ("Frau Meier", "Danke, ich gehe sofort nach draußen.", "Cảm ơn, tôi đi ra ngoài ngay đây."),
        ], "Nhắc nội quy (`dürfen nicht`) → xin lỗi và xin phép (`Darf ich`) → đồng ý → cảm ơn. Thứ tự **1 -> 2 -> 3 -> 4**."),
        (122, "Chuẩn bị bữa tối.", [
            ("Vater", "Kinder, wascht euch bitte die Hände! Das Essen ist fertig.", "Các con ơi, làm ơn rửa tay đi! Bữa ăn xong rồi."),
            ("Kinder", "Wir kommen sofort! Müssen wir noch den Tisch decken?", "Chúng con ra ngay! Chúng con có phải dọn bàn nữa không?"),
            ("Vater", "Nein, der Tisch ist schon fertig. Aber gib mir bitte die Butter, Tim!", "Không, bàn đã xong rồi. Nhưng làm ơn đưa cho bố bơ với, Tim!"),
            ("Tim", "Hier, bitte, Papa!", "Của bố đây ạ!"),
        ], "Gọi rửa tay (`wascht euch`) → hỏi có phải dọn bàn không → trả lời và nhờ lấy bơ (`gib mir`) → đưa bơ. Thứ tự **1 -> 2 -> 3 -> 4**."),
    ]
    for qn, sit, raw_lines, exp in ht_data:
        lines_objs = [{"speaker": sp, "de": de, "vi": vi, "speak": de} for sp, de, vi in raw_lines]
        ans = "1 → 2 → 3 → 4"
        tr = " / ".join(vi for _, _, vi in raw_lines)
        full_spk = " ".join(de for _, de, _ in raw_lines)
        exs.append(_ex(qn, "hoi_thoai_sap_xep", f"Sắp xếp hội thoại. Tình huống: {sit}", None, ans, exp.replace("1 -> 2 -> 3 -> 4", "1 → 2 → 3 → 4"), {
            "translation": tr, "situation": sit, "lines": lines_objs, "audio_text": full_spk, "accepted_answers": [ans, "1 -> 2 -> 3 -> 4"],
        }))

    # 15. PHÂN LOẠI dürfen / nicht dürfen / müssen (6 câu: 123-128)
    modal_cls_defs = [
        (123, "Chọn đúng sắc thái cho 4 tình huống: a) Bị ốm → uống thuốc · b) Trong tàu điện ngầm → hút thuốc · c) Trẻ làm xong bài → chơi game · d) Tủ lạnh trống → đi mua sắm.", [
            ("Bị ốm → uống thuốc", "müssen", "Bị ốm bắt buộc phải uống thuốc (**müssen**).", "phải uống thuốc"),
            ("Trong tàu điện ngầm → hút thuốc", "nicht dürfen", "Lệnh cấm nơi công cộng (**nicht dürfen**).", "cấm hút thuốc"),
            ("Trẻ làm xong bài → chơi game", "dürfen", "Sự cho phép sau khi hoàn thành bài (**dürfen**).", "được phép chơi game"),
            ("Tủ lạnh trống → đi mua sắm", "müssen", "Sự cần thiết/bắt buộc (**müssen**).", "phải đi mua sắm"),
        ], "a, d là bắt buộc (**müssen**); b là lệnh cấm (**nicht dürfen**); c là cho phép (**dürfen**). Đáp án: **a) müssen; b) nicht dürfen; c) dürfen; d) müssen**."),
        (124, "Chọn đúng sắc thái: a) Ở bệnh viện → nói chuyện điện thoại to · b) Đèn giao thông màu đỏ → dừng lại · c) Có bằng lái xe → lái ô tô · d) Ngày mai thi → ôn bài.", [
            ("Ở bệnh viện → nói chuyện điện thoại to", "nicht dürfen", "Nội quy bệnh viện cấm nói to (**nicht dürfen**).", "không được gọi điện to"),
            ("Đèn giao thông màu đỏ → dừng lại", "müssen", "Hiệu lệnh giao thông bắt buộc dừng (**müssen**).", "phải dừng"),
            ("Có bằng lái xe → lái ô tô", "dürfen", "Đủ điều kiện được phép lái xe (**dürfen**).", "được phép lái ô tô"),
            ("Ngày mai thi → ôn bài", "müssen", "Nghĩa vụ cần thiết trước kỳ thi (**müssen**).", "phải ôn bài"),
        ], "a là cấm (**nicht dürfen**); b, d là bắt buộc (**müssen**); c là được phép (**dürfen**). Đáp án: **a) nicht dürfen; b) müssen; c) dürfen; d) müssen**."),
        (125, "Chọn đúng sắc thái: a) Trong bảo tàng (có biển cấm máy ảnh) → chụp ảnh · b) Đi tàu điện → mua vé · c) Xin phép mở cửa sổ · d) Trên đường có biển cấm đỗ xe → đỗ xe.", [
            ("Trong bảo tàng (có biển cấm máy ảnh) → chụp ảnh", "nicht dürfen", "Biển cấm chụp ảnh (**nicht dürfen**).", "cấm chụp ảnh"),
            ("Đi tàu điện → mua vé", "müssen", "Nghĩa vụ bắt buộc mua vé (**müssen**).", "phải mua vé"),
            ("Xin phép mở cửa sổ", "dürfen", "Câu hỏi xin phép lịch sự (**dürfen**).", "xin phép mở cửa"),
            ("Trên đường có biển cấm đỗ xe → đỗ xe", "nicht dürfen", "Biển cấm đỗ xe (**nicht dürfen**).", "cấm đỗ xe"),
        ], "a, d là cấm (**nicht dürfen**); b là nghĩa vụ (**müssen**); c là xin phép (**dürfen**). Đáp án: **a) nicht dürfen; b) müssen; c) dürfen; d) nicht dürfen**."),
        (126, "Chọn đúng sắc thái: a) Học sinh trong giờ kiểm tra → dùng điện thoại · b) Bị sốt cao → ở nhà nghỉ · c) Đủ 18 tuổi → tự quyết định · d) 22 giờ đêm ở chung cư → mở nhạc to.", [
            ("Học sinh trong giờ kiểm tra → dùng điện thoại", "nicht dürfen", "Quy chế thi cấm dùng điện thoại (**nicht dürfen**).", "cấm dùng điện thoại"),
            ("Bị sốt cao → ở nhà nghỉ", "müssen", "Cần thiết cho sức khỏe (**müssen**).", "phải ở nhà"),
            ("Đủ 18 tuổi → tự quyết định", "dürfen", "Được pháp luật cho phép (**dürfen**).", "được phép"),
            ("22 giờ đêm ở chung cư → mở nhạc to", "nicht dürfen", "Nội quy giờ nghỉ đêm cấm mở nhạc to (**nicht dürfen**).", "cấm mở nhạc to"),
        ], "a, d là cấm (**nicht dürfen**); b là cần thiết (**müssen**); c là được phép (**dürfen**). Đáp án: **a) nicht dürfen; b) müssen; c) dürfen; d) nicht dürfen**."),
        (127, "Chọn đúng sắc thái: a) Muốn qua biên giới → mang hộ chiếu · b) Xin phép ngồi vào ghế trống · c) Chưa có bằng lái → lái xe · d) Trong thư viện → ăn uống.", [
            ("Muốn qua biên giới → mang hộ chiếu", "müssen", "Bắt buộc phải có hộ chiếu (**müssen**).", "phải mang hộ chiếu"),
            ("Xin phép ngồi vào ghế trống", "dürfen", "Xin phép lịch sự (**dürfen**).", "xin phép ngồi"),
            ("Chưa có bằng lái → lái xe", "nicht dürfen", "Luật cấm lái xe khi chưa có bằng (**nicht dürfen**).", "cấm lái xe"),
            ("Trong thư viện → ăn uống", "nicht dürfen", "Nội quy thư viện cấm ăn uống (**nicht dürfen**).", "cấm ăn uống"),
        ], "a là bắt buộc (**müssen**); b là xin phép (**dürfen**); c, d là cấm (**nicht dürfen**). Đáp án: **a) müssen; b) dürfen; c) nicht dürfen; d) nicht dürfen**."),
        (128, "Chọn đúng sắc thái: a) Phòng bừa bộn → dọn phòng · b) Cuối tuần được bố mẹ cho đi xem phim · c) Ở trạm xăng → hút thuốc · d) Hết tiền mặt → đi rút tiền.", [
            ("Phòng bừa bộn → dọn phòng", "müssen", "Việc cần thiết phải làm (**müssen**).", "phải dọn phòng"),
            ("Cuối tuần được bố mẹ cho đi xem phim", "dürfen", "Sự cho phép của bố mẹ (**dürfen**).", "được phép đi xem phim"),
            ("Ở trạm xăng → hút thuốc", "nicht dürfen", "Trạm xăng nghiêm cấm lửa/thuốc lá (**nicht dürfen**).", "cấm hút thuốc"),
            ("Hết tiền mặt → đi rút tiền", "müssen", "Cần thiết phải đi rút tiền (**müssen**).", "phải đi rút tiền"),
        ], "a, d là bắt buộc (**müssen**); b là cho phép (**dürfen**); c là cấm (**nicht dürfen**). Đáp án: **a) müssen; b) dürfen; c) nicht dürfen; d) müssen**."),
    ]
    for qn, prm, rows_t, exp in modal_cls_defs:
        items = [{"sentence": s, "correct_modal": cm, "reason_vi": rv, "translation_vi": tv} for s, cm, rv, tv in rows_t]
        ans = "; ".join(f"{'abcd'[i]}) {rows_t[i][1]}" for i in range(4))
        plain = ", ".join(rows_t[i][1] for i in range(4))
        tr = "; ".join(f"{'abcd'[i]}) {rows_t[i][3]}" for i in range(4)) + "."
        exs.append(_ex(qn, "phan_loai_modal_ngu_canh", prm, None, ans, exp, {
            "items": items, "translation": tr, "accepted_answers": [ans, plain],
        }))

    # 16. CHIA IMPERATIV 3 NGÔI (8 câu: 129-136)
    imp3_defs = [
        (129, "gehen", "đi", "Geh", ["Geh", "Gehe"], "Geht", "Gehen Sie", "Hãy đi! (du / ihr / Sie).", "`gehen`: `du` → **Geh**, `ihr` → **Geht**, `Sie` → **Gehen Sie** (đáp án: **Geh / Geht / Gehen Sie**)."),
        (130, "nehmen", "lấy, đi phương tiện", "Nimm", ["Nimm"], "Nehmt", "Nehmen Sie", "Hãy lấy / đi! (du / ihr / Sie).", "`nehmen` đổi `e → i` ở `du` → **Nimm**; `ihr` → **Nehmt**; `Sie` → **Nehmen Sie** (đáp án: **Nimm / Nehmt / Nehmen Sie**)."),
        (131, "geben", "đưa, cho", "Gib", ["Gib"], "Gebt", "Geben Sie", "Hãy đưa! (du / ihr / Sie).", "`geben` đổi `e → i` ở `du` → **Gib**; `ihr` → **Gebt**; `Sie` → **Geben Sie** (đáp án: **Gib / Gebt / Geben Sie**)."),
        (132, "waschen", "rửa", "Wasch", ["Wasch", "Wasche"], "Wascht", "Waschen Sie", "Hãy rửa! (du / ihr / Sie).", "`waschen` bỏ Umlaut ở `du` → **Wasch**; `ihr` → **Wascht**; `Sie` → **Waschen Sie** (đáp án: **Wasch / Wascht / Waschen Sie**)."),
        (133, "warten", "đợi", "Warte", ["Warte"], "Wartet", "Warten Sie", "Hãy đợi! (du / ihr / Sie).", "Gốc `wart-` thêm `-e` ở `du` → **Warte**; `ihr` → **Wartet**; `Sie` → **Warten Sie** (đáp án: **Warte / Wartet / Warten Sie**)."),
        (134, "helfen", "giúp đỡ", "Hilf", ["Hilf"], "Helft", "Helfen Sie", "Hãy giúp! (du / ihr / Sie).", "`helfen` đổi `e → i` ở `du` → **Hilf**; `ihr` → **Helft**; `Sie` → **Helfen Sie** (đáp án: **Hilf / Helft / Helfen Sie**)."),
        (135, "sein", "hãy là", "Sei", ["Sei"], "Seid", "Seien Sie", "Hãy là! (du / ihr / Sie).", "Ngoại lệ `sein`: `du` → **Sei**, `ihr` → **Seid**, `Sie` → **Seien Sie** (đáp án: **Sei / Seid / Seien Sie**)."),
        (136, "fahren", "lái xe, đi xe", "Fahr", ["Fahr", "Fahre"], "Fahrt", "Fahren Sie", "Hãy lái xe / đi xe! (du / ihr / Sie).", "`fahren` bỏ Umlaut ở `du` → **Fahr**; `ihr` → **Fahrt**; `Sie` → **Fahren Sie** (đáp án: **Fahr / Fahrt / Fahren Sie**)."),
    ]
    for qn, inf, m_vi, du_f, du_acc, ihr_f, sie_f, tr, exp in imp3_defs:
        ans = f"{du_f} / {ihr_f} / {sie_f}"
        exs.append(_ex(qn, "chuyen_doi_imperativ", f"Chia Imperativ của **{inf}** ({m_vi}) cho `[1] du`, `[2] ihr`, `[3] Sie`.", None, ans, exp, {
            "infinitive": inf,
            "meaning_vi": m_vi,
            "du_accepted": du_acc + [f"{x}!" for x in du_acc],
            "ihr_accepted": [ihr_f, f"{ihr_f}!"],
            "sie_accepted": [sie_f, f"{sie_f}!"],
            "translation": tr,
            "audio_text": f"{du_f}! {ihr_f}! {sie_f}!",
            "accepted_answers": [ans, f"[1] {du_f}; [2] {ihr_f}; [3] {sie_f}"],
        }))

    # 17. NHÌN BIỂN BÁO SVG CHỌN CÂU ĐÚNG (6 câu: 137-142)
    sign_defs = [
        (137, "no_smoking", "Biển báo SVG: Điếu thuốc bị gạch chéo đỏ. Chọn câu đúng:", ["Hier muss man rauchen.", "Hier darf man nicht rauchen.", "Hier muss man nicht rauchen.", "Hier darf man rauchen."], "Hier darf man nicht rauchen.", "Ở đây người ta không được phép hút thuốc.", "Biển cấm hút thuốc → **Hier darf man nicht rauchen.**"),
        (138, "no_photo", "Biển báo SVG: Chiếc máy ảnh bị gạch chéo đỏ. Chọn câu đúng:", ["Hier darf man nicht fotografieren.", "Hier muss man fotografieren.", "Hier darf man fotografieren.", "Hier muss man nicht fotografieren."], "Hier darf man nicht fotografieren.", "Ở đây người ta không được phép chụp ảnh.", "Biển cấm chụp ảnh → **Hier darf man nicht fotografieren.**"),
        (139, "no_phone", "Biển báo SVG: Chiếc điện thoại bị gạch chéo đỏ. Chọn câu đúng:", ["Hier darf man telefonieren.", "Hier muss man telefonieren.", "Hier darf man nicht telefonieren.", "Hier muss man nicht telefonieren."], "Hier darf man nicht telefonieren.", "Ở đây người ta không được phép gọi điện thoại.", "Biển cấm gọi điện → **Hier darf man nicht telefonieren.**"),
        (140, "no_parking", "Biển báo SVG: Chữ `P` bị gạch chéo đỏ (cấm đỗ xe). Chọn câu đúng:", ["Hier darf man parken.", "Hier muss man parken.", "Hier muss man nicht parken.", "Hier darf man nicht parken."], "Hier darf man nicht parken.", "Ở đây người ta không được phép đỗ xe.", "Biển cấm đỗ xe → **Hier darf man nicht parken.**"),
        (141, "red_light", "Biển báo SVG: Đèn giao thông đang bật màu đỏ. Chọn câu đúng:", ["Bei Rot darf man gehen.", "Bei Rot muss man warten.", "Bei Rot muss man nicht warten.", "Bei Rot darf man nicht warten."], "Bei Rot muss man warten.", "Khi đèn đỏ người ta phải dừng chờ.", "Đèn đỏ bắt buộc dừng chờ → **Bei Rot muss man warten.**"),
        (142, "play_allowed", "Biển báo SVG: Biển màu xanh lá hình trẻ em chơi bóng (khu vực được phép chơi). Chọn câu đúng:", ["Hier dürfen die Kinder nicht spielen.", "Hier müssen die Kinder nicht spielen.", "Hier dürfen die Kinder spielen.", "Hier darf man nicht spielen."], "Hier dürfen die Kinder spielen.", "Ở đây bọn trẻ được phép chơi.", "Biển cho phép → **Hier dürfen die Kinder spielen.**"),
    ]
    for qn, sign_type, prm, opts, ans, tr, exp in sign_defs:
        exs.append(_ex(qn, "nhin_bien_bao_chon_cau", prm, opts, ans, exp, {
            "sign_type": sign_type, "translation": tr, "audio_text": ans, "accepted_answers": [ans],
        }))

    # 18. VIẾT LẠI CÂU TỔNG HỢP (8 câu: 143-150)
    rw_defs = [
        (143, "Die Kinder spielen im Garten.", "Thêm Modalverb `dürfen` vào câu", "Thêm Modalverb `dürfen` vào câu: „Die Kinder spielen im Garten.“", "Die Kinder dürfen im Garten spielen.", ["Die Kinder dürfen im Garten spielen."], "Bọn trẻ được phép chơi trong vườn.", "`dürfen` ở vị trí 2, `spielen` nguyên mẫu cuối câu → **Die Kinder dürfen im Garten spielen.**"),
        (144, "Ich nehme Medikamente ein.", "Thêm Modalverb `müssen` vào câu", "Thêm Modalverb `müssen` vào câu: „Ich nehme Medikamente ein.“", "Ich muss Medikamente einnehmen.", ["Ich muss Medikamente einnehmen."], "Tôi phải uống thuốc.", "`muss` ở vị trí 2, `einnehmen` viết liền cuối câu → **Ich muss Medikamente einnehmen.**"),
        (145, "Du kaufst bitte Brot.", "Chuyển sang câu Imperativ ngôi `du`", "Chuyển sang câu Imperativ ngôi `du`: „Du kaufst bitte Brot.“", "Kauf bitte Brot!", ["Kauf bitte Brot!", "Kaufe bitte Brot!"], "Làm ơn mua bánh mì nhé!", "Bỏ `du` và `-st` → **Kauf bitte Brot!** (hoặc **Kaufe bitte Brot!**)."),
        (146, "Du rufst deine Mutter an.", "Chuyển sang câu Imperativ ngôi `du`", "Chuyển sang câu Imperativ ngôi `du`: „Du rufst deine Mutter an.“", "Ruf deine Mutter an!", ["Ruf deine Mutter an!"], "Hãy gọi điện cho mẹ của bạn đi!", "Bỏ `du` và `-st`, giữ tiền tố `an` cuối câu → **Ruf deine Mutter an!**"),
        (147, "Du gibst mir bitte die Butter.", "Chuyển sang câu Imperativ ngôi `du`", "Chuyển sang câu Imperativ ngôi `du`: „Du gibst mir bitte die Butter.“", "Gib mir bitte die Butter!", ["Gib mir bitte die Butter!"], "Làm ơn đưa cho tôi bơ với!", "`gibst` bỏ `du` và `-st` (giữ `i`) → **Gib mir bitte die Butter!**"),
        (148, "Ihr nehmt die U-Bahn Linie drei.", "Chuyển sang câu Imperativ ngôi `ihr`", "Chuyển sang câu Imperativ ngôi `ihr`: „Ihr nehmt die U-Bahn Linie drei.“", "Nehmt die U-Bahn Linie drei!", ["Nehmt die U-Bahn Linie drei!"], "Các bạn hãy đi tàu điện ngầm tuyến số 3!", "Bỏ `ihr` → **Nehmt die U-Bahn Linie drei!**"),
        (149, "Sie steigen am Hauptbahnhof aus.", "Chuyển sang câu Imperativ ngôi `Sie`", "Chuyển sang câu Imperativ ngôi `Sie`: „Sie steigen am Hauptbahnhof aus.“", "Steigen Sie am Hauptbahnhof aus!", ["Steigen Sie am Hauptbahnhof aus!"], "Ngài hãy xuống ở nhà ga trung tâm!", "Đảo `Steigen Sie` lên đầu, giữ `aus` cuối câu → **Steigen Sie am Hauptbahnhof aus!**"),
        (150, "Man raucht hier.", "Chuyển sang câu cấm dùng `nicht dürfen`", "Chuyển sang câu cấm dùng `nicht dürfen`: „Man raucht hier.“", "Man darf hier nicht rauchen.", ["Man darf hier nicht rauchen.", "Hier darf man nicht rauchen."], "Ở đây người ta không được phép hút thuốc.", "Cấm đoán dùng `darf ... nicht` → **Man darf hier nicht rauchen.** (hoặc **Hier darf man nicht rauchen.**)."),
    ]
    for qn, src, instr, prm, ans, acc, tr, exp in rw_defs:
        exs.append(_ex(qn, "viet_lai_cau_modal_imperativ", prm, None, ans, exp, {
            "source_sentence": src, "instruction_vi": instr, "translation": tr, "audio_text": ans, "accepted_answers": acc,
        }))

    return exs


def seed_lesson_18():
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
    lesson_title = "Bài 18: Ôn tập A1 — Modalverben (dürfen, nicht dürfen & müssen) & Imperativ"
    grammar_html = build_grammar_html()

    # Kiểm tra Bài 18 đã tồn tại chưa theo tiêu đề (tránh đụng Bài 1-17; lưu ý id=18 là Bài 4!)
    cursor.execute(
        "SELECT id, title FROM lessons WHERE level_id = ? AND title LIKE 'Bài 18:%' ORDER BY id LIMIT 1;",
        (a1_id,),
    )
    existing_b18 = cursor.fetchone()
    if existing_b18:
        lesson_id = existing_b18["id"]
        cursor.execute(
            "UPDATE lessons SET level_id = ?, title = ?, grammar_content = ? WHERE id = ?;",
            (a1_id, lesson_title, grammar_html, lesson_id),
        )
    else:
        cursor.execute("SELECT COALESCE(MAX(id), 31) + 1 AS next_id FROM lessons;")
        next_id_row = cursor.fetchone()
        lesson_id = max(32, int(next_id_row["next_id"]))
        cursor.execute(
            "INSERT INTO lessons (id, level_id, title, grammar_content) VALUES (?, ?, ?, ?);",
            (lesson_id, a1_id, lesson_title, grammar_html),
        )

    # Chỉ xóa dữ liệu của Bài 18
    cursor.execute("DELETE FROM vocabularies WHERE lesson_id = ?;", (lesson_id,))
    cursor.execute("DELETE FROM exercises WHERE lesson_id = ?;", (lesson_id,))

    for word, article, plural, meaning_vi, example_de, example_vi in VOCABS_50:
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
    print(f"✅ Đã hoàn thiện {lesson_title} (id={lesson_id}): {len(VOCABS_50)} từ vựng, {len(exercises_150)} bài tập.")


if __name__ == "__main__":
    seed_lesson_18()
