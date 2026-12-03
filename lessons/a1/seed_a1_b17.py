# -*- coding: utf-8 -*-
"""
Nạp dữ liệu hoàn chỉnh cho Bài 17 (A1): Ôn tập A1 (§10 + §11)
Komparativ & Superlativ · Demonstrativ- & Fragepronomen (dies- / welch-) · Adjektive im Akkusativ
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
from lessons.a1.b17_engine import (
    VOCABS_50,
    KOMP_TABLE,
    THEORY_DIALOGUE_B17,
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
        f'<button type="button" onclick="b17_speakGerman(\'{safe}\')" '
        f'class="inline-flex items-center gap-1 px-2 py-0.5 rounded-md bg-indigo-50 hover:bg-indigo-100 '
        f'text-indigo-700 border border-indigo-200 text-xs font-bold cursor-pointer align-middle" '
        f'title="Nghe phát âm tiếng Đức">{label}</button>'
    )


def build_grammar_html() -> str:
    # Bảng 2.2: 20 tính từ / trạng từ A1
    table_20_rows = ""
    adj_20_spec = [
        ("viel", "nhiều", "Bất quy tắc"),
        ("gut", "tốt, giỏi", "Bất quy tắc"),
        ("gern", "thích", "Bất quy tắc"),
        ("hoch", "cao", "Bất quy tắc"),
        ("nah", "gần", "Bất quy tắc"),
        ("groß", "to, lớn", "Umlaut + ngoại lệ -ten"),
        ("alt", "cũ, già", "Umlaut + -esten"),
        ("kalt", "lạnh", "Umlaut + -esten"),
        ("kurz", "ngắn", "Umlaut + -esten"),
        ("warm", "ấm", "Umlaut"),
        ("jung", "trẻ", "Umlaut"),
        ("lang", "dài", "Umlaut"),
        ("stark", "mạnh", "Umlaut"),
        ("teuer", "đắt", "Rơi e ở Komp."),
        ("dunkel", "tối", "Rơi e ở Komp."),
        ("schnell", "nhanh", "Quy tắc"),
        ("klein", "nhỏ", "Quy tắc"),
        ("billig", "rẻ", "Quy tắc"),
        ("schön", "đẹp", "Quy tắc"),
        ("interessant", "thú vị", "Thêm -esten"),
    ]
    for pos, m_vi, grp in adj_20_spec:
        komp, sup = KOMP_TABLE[pos]
        spk = f"{pos}, {komp}, {sup}"
        table_20_rows += (
            f'<tr class="border-b border-slate-100">'
            f'<td class="p-2 font-bold text-slate-900">{pos}</td>'
            f'<td class="p-2 font-bold text-indigo-800">{komp}</td>'
            f'<td class="p-2 font-bold text-emerald-800">{sup} {_btn(spk)}</td>'
            f'<td class="p-2 text-slate-700 text-xs">{m_vi}</td>'
            f'<td class="p-2 text-slate-500 text-xs">{grp}</td>'
            f"</tr>"
        )

    # Bảng 2.3: 7 câu bảng giảng §10+11
    sec23_rows = ""
    for idx, vi, de_html, spk, topic, note in [
        (1, "Tôi thích đọc sách hơn truyện tranh.", "Ich lese <b>lieber</b> Bücher <b>als</b> Comics.", "Ich lese lieber Bücher als Comics.", "Komparativ (gern)", "⚠️ Đã chuẩn hóa từ lỗi bảng giảng (dùng lieber thay cho gern khi có als)."),
        (2, "Tôi thích ăn táo, và chị gái tôi thích ăn nho.", "Ich esse <b>gern</b> Äpfel und meine Schwester isst <b>gern</b> Trauben.", "Ich esse gern Äpfel und meine Schwester isst gern Trauben.", "Positiv (gern)", "Hai sở thích ngang nhau, chưa so sánh hơn."),
        (3, "Anh ấy thích uống trà, và thích nhất trà cúc.", "Er trinkt <b>gern</b> Tee und <b>am liebsten</b> Kamillentee.", "Er trinkt gern Tee und am liebsten Kamillentee.", "Positiv + Superlativ", "⚠️ Chuẩn hóa chính tả Kamillentee (hai chữ l)."),
        (4, "Trong lớp tôi thì Tâm học giỏi nhất.", "In meiner Klasse lernt Tam <b>am besten</b>.", "In meiner Klasse lernt Tam am besten.", "Superlativ (gut)", "Đảo trạng ngữ đầu câu → lernt vị trí 2."),
        (5, "Quỳnh học giỏi tiếng Đức hơn Mạnh.", "Quynh lernt <b>besser</b> Deutsch <b>als</b> Manh.", "Quynh lernt besser Deutsch als Manh.", "Komparativ (gut)", "besser … als."),
        (6, "Cô ấy học giỏi, nhưng anh ấy học giỏi hơn.", "Sie lernt <b>gut</b>, aber er lernt <b>besser</b>.", "Sie lernt gut, aber er lernt besser.", "Positiv + Komparativ", "Đối chiếu gut vs besser."),
        (7, "Tôi ăn nhiều rau, nhiều nhất là bắp cải.", "Ich esse <b>viel</b> Gemüse, <b>am meisten</b> Weißkohl.", "Ich esse viel Gemüse, am meisten Weißkohl.", "Positiv + Superlativ", "viel → am meisten."),
    ]:
        sec23_rows += (
            f'<tr class="border-b border-slate-100">'
            f'<td class="p-2 text-center font-bold">{idx}</td>'
            f'<td class="p-2 text-xs text-slate-600">{vi}</td>'
            f'<td class="p-2 font-semibold text-slate-900">„{de_html}“ {_btn(spk)}</td>'
            f'<td class="p-2 text-xs font-bold text-indigo-700">{topic}</td>'
            f'<td class="p-2 text-xs text-slate-600">{note}</td>'
            f"</tr>"
        )

    # Bảng 3.4: 7 câu welch-
    sec34_rows = ""
    for idx, vi, de_html, spk, noun_g, cs, wf in [
        (1, "Bạn nói những ngôn ngữ nào?", "<b>Welche</b> Sprachen sprichst du?", "Welche Sprachen sprichst du?", "die Sprachen (PL)", "Akk", "welche"),
        (2, "Ở Pháp người ta nói ngôn ngữ nào?", "<b>Welche</b> Sprache spricht man in Frankreich?", "Welche Sprache spricht man in Frankreich?", "die Sprache (f)", "Akk", "welche"),
        (3, "Anh ấy thích cô gái nào ở trường?", "<b>Welches</b> Mädchen mag er in der Schule?", "Welches Mädchen mag er in der Schule?", "das Mädchen (n)", "Akk", "welches"),
        (4, "Cái bảng đen nào thì hỏng?", "<b>Welche</b> Tafel ist kaputt?", "Welche Tafel ist kaputt?", "die Tafel (f)", "Nom", "welche"),
        (5, "Anh ấy muốn đọc quyển sách nào?", "<b>Welches</b> Buch möchte er lesen?", "Welches Buch möchte er lesen?", "das Buch (n)", "Akk", "welches"),
        (6, "Bạn thích xem bộ phim nào?", "<b>Welchen</b> Film schaust du gern?", "Welchen Film schaust du gern?", "der Film (m)", "Akk", "welchen"),
        (7, "Ngài muốn thuê căn hộ nào?", "<b>Welche</b> Wohnung möchten Sie mieten?", "Welche Wohnung möchten Sie mieten?", "die Wohnung (f)", "Akk", "welche"),
    ]:
        sec34_rows += (
            f'<tr class="border-b border-slate-100">'
            f'<td class="p-2 text-center font-bold">{idx}</td>'
            f'<td class="p-2 text-xs text-slate-600">{vi}</td>'
            f'<td class="p-2 font-semibold text-slate-900">„{de_html}“ {_btn(spk)}</td>'
            f'<td class="p-2 text-xs font-mono">{noun_g}</td>'
            f'<td class="p-2 text-center text-xs font-black">{cs}</td>'
            f'<td class="p-2 text-xs font-bold text-indigo-800">{wf}</td>'
            f"</tr>"
        )

    # Bảng 4.4: 6 câu Adjektiv im Akkusativ
    sec44_rows = ""
    for idx, vi, de_html, spk, noun_g, rule in [
        (1, "Tôi muốn mua một chiếc đầm màu xanh lá.", "Ich möchte <b>ein grünes Kleid</b> kaufen.", "Ich möchte ein grünes Kleid kaufen.", "das Kleid (n)", "ein + -es"),
        (2, "Anh ấy đã mua một con chó màu nâu.", "Er hat <b>einen braunen Hund</b> gekauft.", "Er hat einen braunen Hund gekauft.", "der Hund (m)", "einen + -en"),
        (3, "Cô ấy ăn một chiếc bánh ngọt nhỏ.", "Sie isst <b>einen kleinen Kuchen</b>.", "Sie isst einen kleinen Kuchen.", "der Kuchen (m)", "einen + -en"),
        (4, "Anna mặc một chiếc áo sơ mi nữ màu xanh dương.", "Anna trägt <b>eine blaue Bluse</b>.", "Anna trägt eine blaue Bluse.", "die Bluse (f)", "eine + -e"),
        (5, "Chúng tôi tìm một ngôi nhà hiện đại ở trung tâm thành phố.", "Wir suchen <b>ein modernes Haus</b> im Stadtzentrum.", "Wir suchen ein modernes Haus im Stadtzentrum.", "das Haus (n)", "ein + -es"),
        (6, "Hôm nay tôi tham quan một viện bảo tàng cổ ở Đức.", "Heute besuche ich <b>ein altes Museum</b> in Deutschland.", "Heute besuche ich ein altes Museum in Deutschland.", "das Museum (n)", "ein + -es"),
    ]:
        sec44_rows += (
            f'<tr class="border-b border-slate-100">'
            f'<td class="p-2 text-center font-bold">{idx}</td>'
            f'<td class="p-2 text-xs text-slate-600">{vi}</td>'
            f'<td class="p-2 font-semibold text-slate-900">„{de_html}“ {_btn(spk)}</td>'
            f'<td class="p-2 text-xs font-mono">{noun_g}</td>'
            f'<td class="p-2 text-xs font-bold text-emerald-800">{rule}</td>'
            f"</tr>"
        )

    # Học phần 6: Hội thoại Im Elektroladen
    dlg_rows = ""
    full_dlg_spk = " ".join(de for _, de, _ in THEORY_DIALOGUE_B17)
    for idx, (spkr, de, vi) in enumerate(THEORY_DIALOGUE_B17, start=1):
        dlg_rows += (
            f'<div class="p-3 rounded-xl bg-white border border-slate-200 flex items-start justify-between gap-2">'
            f'<div><span class="font-black text-indigo-800">{idx}. {spkr}:</span> <span class="font-semibold text-slate-900">„{de}“</span>'
            f'<div class="text-xs text-slate-500 italic mt-0.5">{vi}</div></div>'
            f'{_btn(de)}'
            f"</div>"
        )

    kaufhaus_de = "Am Samstag gehen Minh und seine Schwester Linh ins Kaufhaus. Linh sucht ein grünes Kleid und weiße Schuhe. Im ersten Stock sieht sie zwei Kleider. Sie fragt Minh: ‚Welches Kleid findest du schöner? Dieses oder dieses?‘ Minh sagt: ‚Ich finde das grüne Kleid besser. Es ist auch moderner als das blaue Kleid.‘ Danach kauft Minh einen warmen Mantel für den Winter. Er mag dunkle Farben am liebsten. Am Ende trinken sie im Café Tee. Minh trinkt gern grünen Tee, aber am liebsten trinkt er Kamillentee."
    kaufhaus_vi = "Vào thứ Bảy, Minh và em gái Linh đi trung tâm thương mại. Linh tìm một chiếc đầm màu xanh lá và những đôi giày màu trắng. Ở tầng một cô ấy thấy hai chiếc đầm. Cô hỏi Minh: ‚Anh thấy chiếc đầm nào đẹp hơn? Chiếc này hay chiếc này?‘ Minh nói: ‚Anh thấy chiếc đầm màu xanh lá đẹp hơn. Nó cũng hiện đại hơn chiếc đầm màu xanh dương.‘ Sau đó Minh mua một chiếc áo khoác dài ấm áp cho mùa đông. Cậu ấy thích các màu tối nhất. Cuối cùng họ uống trà ở quán cà phê. Minh thích uống trà xanh, nhưng cậu ấy thích nhất là trà hoa cúc."

    sec7_de = "In unserer Klasse haben alle verschiedene Hobbys. Paul liest gern Comics, aber er liest lieber spannende Bücher. Lisa lernt sehr gut Deutsch, doch ihr Bruder Jonas lernt noch besser. In der Mensa essen die Schüler viel Obst und Gemüse. Die meisten Schüler essen gern Äpfel, und am liebsten essen sie süße Trauben. Nur Tim isst am meisten Weißkohl, weil seine Mutter eine leckere Suppe kocht."
    sec7_vi = "Trong lớp của chúng tôi mọi người đều có sở thích khác nhau. Paul thích đọc truyện tranh, nhưng cậu ấy thích đọc những quyển sách hấp dẫn hơn. Lisa học tiếng Đức rất giỏi, nhưng anh trai Jonas của cô ấy học còn giỏi hơn nữa. Ở căng-tin học sinh ăn nhiều trái cây và rau củ. Phần lớn học sinh thích ăn táo, và họ thích ăn nhất là những quả nho ngọt. Chỉ có Tim ăn nhiều bắp cải trắng nhất, vì mẹ cậu ấy nấu một món súp ngon."

    return f"""
    <div class="space-y-8 text-slate-700 leading-relaxed font-sans">
        <!-- BANNER TỔNG QUAN BÀI 17 DEUTSCHMEISTER -->
        <div class="p-6 rounded-3xl bg-gradient-to-br from-slate-900 via-indigo-950 to-slate-900 text-white shadow-xl border border-indigo-500/30">
            <div class="inline-block px-3 py-1 rounded-full bg-amber-400/20 text-amber-300 border border-amber-400/30 text-xs font-black tracking-wider mb-3">
                ÔN TẬP A1 · KOMPARATION · DIES-/WELCH- · ADJEKTIVE IM AKKUSATIV (BÀI 17)
            </div>
            <h2 class="text-2xl sm:text-3xl font-black tracking-tight mb-2">
                Bài 17: Ôn tập A1 — Komparativ &amp; Superlativ, Demonstrativ- &amp; Fragepronomen (dies- / welch-) &amp; Adjektive im Akkusativ
            </h2>
            <p class="text-slate-300 text-sm sm:text-base max-w-3xl mb-4">
                Tổng ôn chuyên sâu §10 + §11 trình độ A1: so sánh bằng – hơn – nhất (<code>Komparativ &amp; Superlativ</code>), đại từ nghi vấn &amp; chỉ định <code>welch- / dies-</code> ở Nominativ &amp; Akkusativ, cùng quy tắc chia đuôi tính từ ở Akkusativ.
            </p>
            <div class="flex flex-wrap gap-2 text-xs font-bold">
                <span class="px-3 py-1.5 rounded-xl bg-white/10 border border-white/15">📈 Komparativ</span>
                <span class="px-3 py-1.5 rounded-xl bg-white/10 border border-white/15">🏆 Superlativ</span>
                <span class="px-3 py-1.5 rounded-xl bg-white/10 border border-white/15">👉 dies- / welch- (Nom &amp; Akk)</span>
                <span class="px-3 py-1.5 rounded-xl bg-white/10 border border-white/15">🎨 Adjektive im Akkusativ</span>
            </div>
        </div>

        <!-- HỘP CHUẨN HÓA BẢNG GIẢNG MỤC 0.4 -->
        <div class="p-5 rounded-3xl bg-amber-50 border border-amber-200 space-y-2 text-xs sm:text-sm">
            <div class="font-black text-amber-900">📌 6 Điểm Chuẩn Hóa Từ Bảng Giảng §10 + §11 (Cần Nhớ Kỹ)</div>
            <ul class="list-disc pl-5 space-y-1 text-amber-950">
                <li>Khi so sánh hơn có <code>als</code>, bắt buộc dùng bậc Komparativ <b>lieber</b>: <i>„Ich lese <b>lieber</b> Bücher als Comics.“</i> {_btn("Ich lese lieber Bücher als Comics.")} (không dùng bậc gốc <code>gern</code> với <code>als</code>).</li>
                <li>Chính tả chuẩn trà hoa cúc viết hai chữ <code>l</code>: <b>der Kamillentee</b> {_btn("der Kamillentee")}.</li>
                <li>Sau dấu chấm hỏi <code>?</code> bắt đầu câu mới phải viết hoa chữ cái đầu: <b>Diesen oder diesen?</b> / <b>Diese oder diese?</b></li>
                <li>Sau liên từ <code>Aber</code> trong cùng câu, <code>welcher</code> viết thường: <i>„Aber <b>welcher</b> ist günstiger?“</i> {_btn("Aber welcher ist günstiger?")}</li>
                <li>Phân biệt rõ 3 nhóm mạo từ Akkusativ: không mạo từ PL (<code>rote Schuhe</code>, <code>-e</code>) vs có <code>die/keine/meine</code> PL (<code>die roten Schuhe</code>, <code>-en</code>); <code>ein rotes Kleid</code> (<code>-es</code>) vs <code>das rote Kleid</code> (<code>-e</code>).</li>
                <li><code>welch-</code> và <code>dies-</code> dùng được ở cả 2 vai trò với cùng bộ đuôi: đi trước danh từ (<i>Welchen Film…?</i>) và đứng độc lập (<i>Ich nehme diesen.</i>).</li>
            </ul>
        </div>

        <!-- HỌC PHẦN 1: KOMPARATIV -->
        <section class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-5">
            <div class="flex items-center gap-3">
                <span class="w-9 h-9 rounded-2xl bg-indigo-600 text-white font-black flex items-center justify-center shrink-0">1</span>
                <h3 class="text-xl font-black text-slate-900">Học phần 1: So sánh hơn (Komparativ) &amp; So sánh bằng</h3>
            </div>

            <div class="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs sm:text-sm">
                <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 space-y-1">
                    <div class="font-black text-slate-900">So sánh bằng: <code>so + Positiv + wie</code> (… như …)</div>
                    <div>„Mein Zimmer ist <b>so groß wie</b> dein Zimmer.“ {_btn("Mein Zimmer ist so groß wie dein Zimmer.")}</div>
                    <div class="text-slate-500 italic text-xs">Phòng của tôi rộng bằng phòng của bạn.</div>
                </div>
                <div class="p-4 rounded-2xl bg-indigo-50 border border-indigo-200 space-y-1">
                    <div class="font-black text-indigo-900">So sánh hơn: <code>Komparativ (-er) + als</code> (… hơn …)</div>
                    <div>„Der Zug ist <b>schneller als</b> der Bus.“ {_btn("Der Zug ist schneller als der Bus.")}</div>
                    <div class="text-slate-500 italic text-xs">Tàu hỏa nhanh hơn xe buýt. (Không dùng <i>wie</i> cho so sánh hơn!)</div>
                </div>
            </div>

            <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 text-xs sm:text-sm">
                <div class="p-3.5 rounded-2xl bg-white border border-slate-200 space-y-1">
                    <div class="font-black text-indigo-800">1.2. Cách thành lập Komparativ</div>
                    <div>• Quy tắc: <code>schnell → schneller</code>, <code>modern → moderner</code>.</div>
                    <div>• 1 âm tiết thêm Umlaut: <code>alt → älter</code>, <code>groß → größer</code>, <code>kalt → kälter</code>, <code>warm → wärmer</code>, <code>kurz → kürzer</code>.</div>
                    <div>• Tận cùng <code>-el / -er</code> rơi <code>e</code>: <code>dunkel → dunkler</code>, <code>teuer → teurer</code>.</div>
                </div>
                <div class="p-3.5 rounded-2xl bg-amber-50/70 border border-amber-200 space-y-1">
                    <div class="font-black text-amber-900">Nhóm bất quy tắc &amp; gut vs gern</div>
                    <div>• <b>viel → mehr</b> · <b>gut → besser</b> · <b>gern → lieber</b> · <b>hoch → höher</b> · <b>nah → näher</b>.</div>
                    <div>• <b>gut / besser:</b> đánh giá năng lực, chất lượng (<i>Sie lernt besser</i>).</div>
                    <div>• <b>gern / lieber:</b> sở thích đi kèm động từ (<i>Ich esse lieber Äpfel als Trauben</i> {_btn("Ich esse lieber Äpfel als Trauben.")}).</div>
                </div>
            </div>

            <div class="p-4 rounded-2xl bg-rose-50 border border-rose-200 space-y-2 text-xs">
                <div class="font-black text-rose-900 text-sm">⚠️ 1.4. 8 lỗi hay gặp ở Komparativ</div>
                <div class="grid grid-cols-1 sm:grid-cols-2 gap-2">
                    <div class="p-2 rounded-xl bg-white border border-rose-200">1. ❌ <i>gern … als</i> → ✅ <b>lieber … als</b></div>
                    <div class="p-2 rounded-xl bg-white border border-rose-200">2. ❌ <i>mehr gut</i> → ✅ <b>besser</b></div>
                    <div class="p-2 rounded-xl bg-white border border-rose-200">3. ❌ <i>größer wie Köln</i> → ✅ <b>größer als Köln</b></div>
                    <div class="p-2 rounded-xl bg-white border border-rose-200">4. ❌ <i>großer als</i> → ✅ <b>größer als</b></div>
                    <div class="p-2 rounded-xl bg-white border border-rose-200">5. ❌ <i>teuerer als</i> → ✅ <b>teurer als</b></div>
                    <div class="p-2 rounded-xl bg-white border border-rose-200">6. ❌ <i>dunkeler</i> → ✅ <b>dunkler</b></div>
                    <div class="p-2 rounded-xl bg-white border border-rose-200">7. ❌ <i>vieler Bücher</i> → ✅ <b>mehr Bücher</b></div>
                    <div class="p-2 rounded-xl bg-white border border-rose-200">8. ❌ <i>hocher als</i> → ✅ <b>höher als</b></div>
                </div>
            </div>

            <div id="on-tap-a1-b17-v1" data-b17-svg="v1" class="rounded-2xl border border-indigo-200 bg-slate-950 p-4 text-white"></div>
        </section>

        <!-- HỌC PHẦN 2: SUPERLATIV -->
        <section class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-5">
            <div class="flex items-center gap-3">
                <span class="w-9 h-9 rounded-2xl bg-amber-600 text-white font-black flex items-center justify-center shrink-0">2</span>
                <h3 class="text-xl font-black text-slate-900">Học phần 2: So sánh nhất (Superlativ)</h3>
            </div>

            <div class="p-4 rounded-2xl bg-amber-50 border border-amber-200 text-xs sm:text-sm space-y-1.5">
                <div><b>Công thức:</b> <code>am + Tính từ + -sten</code> (<code>am schnellsten, am teuersten, am dunkelsten</code>).</div>
                <div><b>Thêm <code>-esten</code></b> sau <code>-t, -d, -s, -ß, -z, -x, -sch</code>: <code>am ältesten, am kältesten, am kürzesten, am interessantesten</code>.</div>
                <div class="text-rose-800 font-bold">⚠️ Ngoại lệ vàng: <b>groß → am größten</b> (KHÔNG thêm <code>e</code>!). Bất quy tắc: <b>am meisten, am besten, am liebsten, am höchsten, am nächsten</b>.</div>
            </div>

            <div class="overflow-x-auto rounded-2xl border border-slate-200">
                <table class="w-full text-sm text-left">
                    <thead class="bg-slate-50 text-xs uppercase font-black text-slate-600">
                        <tr><th class="p-2">Positiv</th><th class="p-2">Komparativ</th><th class="p-2">Superlativ (🔊)</th><th class="p-2">Nghĩa</th><th class="p-2">Nhóm</th></tr>
                    </thead>
                    <tbody>{table_20_rows}</tbody>
                </table>
            </div>

            <div class="overflow-x-auto rounded-2xl border border-slate-200">
                <table class="w-full text-sm text-left">
                    <thead class="bg-slate-50 text-xs uppercase font-black text-slate-600">
                        <tr><th class="p-2 text-center">#</th><th class="p-2">Tiếng Việt</th><th class="p-2">Câu Đức chuẩn (🔊)</th><th class="p-2">Chủ điểm</th><th class="p-2">Ghi chú</th></tr>
                    </thead>
                    <tbody>{sec23_rows}</tbody>
                </table>
            </div>

            <div class="p-4 rounded-2xl bg-rose-50 border border-rose-200 space-y-2 text-xs">
                <div class="font-black text-rose-900 text-sm">⚠️ 2.4. 8 lỗi hay gặp ở Superlativ</div>
                <div class="grid grid-cols-1 sm:grid-cols-2 gap-2">
                    <div class="p-2 rounded-xl bg-white border border-rose-200">1. ❌ <i>Sie lernt besten</i> → ✅ <b>am besten</b></div>
                    <div class="p-2 rounded-xl bg-white border border-rose-200">2. ❌ <i>am mehrsten</i> → ✅ <b>am meisten</b></div>
                    <div class="p-2 rounded-xl bg-white border border-rose-200">3. ❌ <i>am gutsten</i> → ✅ <b>am besten</b></div>
                    <div class="p-2 rounded-xl bg-white border border-rose-200">4. ❌ <i>am gernsten</i> → ✅ <b>am liebsten</b></div>
                    <div class="p-2 rounded-xl bg-white border border-rose-200">5. ❌ <i>am größesten</i> → ✅ <b>am größten</b></div>
                    <div class="p-2 rounded-xl bg-white border border-rose-200">6. ❌ <i>am kaltsten</i> → ✅ <b>am kältesten</b></div>
                    <div class="p-2 rounded-xl bg-white border border-rose-200">7. ❌ <i>am höhsten</i> → ✅ <b>am höchsten</b></div>
                    <div class="p-2 rounded-xl bg-white border border-rose-200">8. ❌ <i>am teursten</i> → ✅ <b>am teuersten</b></div>
                </div>
            </div>

            <div id="on-tap-a1-b17-v2" data-b17-svg="v2" class="rounded-2xl border border-amber-200 bg-slate-950 p-4 text-white"></div>
        </section>

        <!-- HỌC PHẦN 3: WELCH- / DIES- -->
        <section class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-5">
            <div class="flex items-center gap-3">
                <span class="w-9 h-9 rounded-2xl bg-purple-600 text-white font-black flex items-center justify-center shrink-0">3</span>
                <h3 class="text-xl font-black text-slate-900">Học phần 3: Đại từ nghi vấn welch- &amp; chỉ định dies- (Nominativ &amp; Akkusativ)</h3>
            </div>

            <div class="overflow-x-auto rounded-2xl border border-slate-200">
                <table class="w-full text-sm text-left">
                    <thead class="bg-slate-50 text-xs uppercase font-black text-slate-600">
                        <tr><th class="p-2">Giống / Số</th><th class="p-2">Nom</th><th class="p-2">welch- (Nom)</th><th class="p-2">dies- (Nom)</th><th class="p-2">Akk</th><th class="p-2">welch- (Akk)</th><th class="p-2">dies- (Akk)</th></tr>
                    </thead>
                    <tbody>
                        <tr class="border-b border-slate-100 bg-amber-50/70"><td class="p-2 font-bold">m (đực)</td><td class="p-2">der</td><td class="p-2 font-bold">welcher</td><td class="p-2 font-bold">dieser</td><td class="p-2 font-black text-rose-700">den</td><td class="p-2 font-black text-rose-700">welchen {_btn("welchen")}</td><td class="p-2 font-black text-rose-700">diesen {_btn("diesen")}</td></tr>
                        <tr class="border-b border-slate-100"><td class="p-2 font-bold">f (cái)</td><td class="p-2">die</td><td class="p-2 font-bold">welche</td><td class="p-2 font-bold">diese</td><td class="p-2">die</td><td class="p-2 font-bold">welche</td><td class="p-2 font-bold">diese</td></tr>
                        <tr class="border-b border-slate-100"><td class="p-2 font-bold">n (trung)</td><td class="p-2">das</td><td class="p-2 font-bold">welches</td><td class="p-2 font-bold">dieses</td><td class="p-2">das</td><td class="p-2 font-bold">welches</td><td class="p-2 font-bold">dieses</td></tr>
                        <tr><td class="p-2 font-bold">PL (nhiều)</td><td class="p-2">die</td><td class="p-2 font-bold">welche</td><td class="p-2 font-bold">diese</td><td class="p-2">die</td><td class="p-2 font-bold">welche</td><td class="p-2 font-bold">diese</td></tr>
                    </tbody>
                </table>
            </div>

            <div class="p-4 rounded-2xl bg-purple-50 border border-purple-200 text-xs sm:text-sm space-y-1.5">
                <div class="font-black text-purple-900">Hội thoại mẫu trên bảng giảng (đã chuẩn hóa):</div>
                <div>• A: „<b>Welchen</b> Kühlschrank findest du besser? <b>Diesen</b> oder <b>diesen</b>?“ {_btn("Welchen Kühlschrank findest du besser? Diesen oder diesen?")} — <i>Bạn thấy chiếc tủ lạnh nào tốt hơn? Chiếc này hay chiếc này?</i></div>
                <div>• B: „Ich finde <b>diesen</b> besser. Aber <b>welcher</b> ist günstiger?“ {_btn("Ich finde diesen besser. Aber welcher ist günstiger?")} — <i>Mình thấy chiếc này tốt hơn. Nhưng chiếc nào rẻ hơn?</i></div>
                <div>• A: „Das ist egal. Ich nehme <b>diesen</b>.“ {_btn("Das ist egal. Ich nehme diesen.")} — <i>Sao cũng được. Mình lấy chiếc này.</i></div>
            </div>

            <div class="overflow-x-auto rounded-2xl border border-slate-200">
                <table class="w-full text-sm text-left">
                    <thead class="bg-slate-50 text-xs uppercase font-black text-slate-600">
                        <tr><th class="p-2 text-center">#</th><th class="p-2">Tiếng Việt</th><th class="p-2">Câu Đức chuẩn (🔊)</th><th class="p-2">Danh từ</th><th class="p-2 text-center">Cách</th><th class="p-2">welch-</th></tr>
                    </thead>
                    <tbody>{sec34_rows}</tbody>
                </table>
            </div>

            <div id="on-tap-a1-b17-v3" data-b17-svg="v3" class="rounded-2xl border border-purple-200 bg-slate-950 p-4 text-white"></div>
        </section>

        <!-- HỌC PHẦN 4: ADJEKTIVE IM AKKUSATIV -->
        <section class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-5">
            <div class="flex items-center gap-3">
                <span class="w-9 h-9 rounded-2xl bg-emerald-600 text-white font-black flex items-center justify-center shrink-0">4</span>
                <h3 class="text-xl font-black text-slate-900">Học phần 4: Chia tính từ ở Akkusativ (Adjektive im Akkusativ)</h3>
            </div>

            <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs sm:text-sm">
                <div class="p-4 rounded-2xl bg-emerald-50 border border-emerald-200 space-y-1.5">
                    <div class="font-black text-emerald-900">4.2. Sau ein / kein / mein &amp; PL không mạo từ</div>
                    <div>• <b>m:</b> <code>einen roten Rock</code> (<b>-en</b>) {_btn("einen roten Rock")}</div>
                    <div>• <b>f:</b> <code>eine rote Bluse</code> (<b>-e</b>) {_btn("eine rote Bluse")}</div>
                    <div>• <b>n:</b> <code>ein rotes Kleid</code> (<b>-es</b>) {_btn("ein rotes Kleid")}</div>
                    <div>• <b>PL (∅):</b> <code>rote Schuhe</code> (<b>-e</b>) {_btn("rote Schuhe")}</div>
                </div>
                <div class="p-4 rounded-2xl bg-indigo-50 border border-indigo-200 space-y-1.5">
                    <div class="font-black text-indigo-900">4.3. Sau den/die/das, dies-, welch-, keine/meine PL</div>
                    <div>• <b>m:</b> <code>diesen blauen Pullover</code> (<b>-en</b>) {_btn("diesen blauen Pullover")}</div>
                    <div>• <b>f:</b> <code>die weiße Bluse</code> (<b>-e</b>) {_btn("die weiße Bluse")}</div>
                    <div>• <b>n:</b> <code>das weiße Hemd</code> (<b>-e</b>) {_btn("das weiße Hemd")}</div>
                    <div>• <b>PL (có mạo từ):</b> <code>keine teuren Stiefel</code> (<b>-en</b>) {_btn("keine teuren Stiefel")}</div>
                </div>
            </div>

            <div class="overflow-x-auto rounded-2xl border border-slate-200">
                <table class="w-full text-sm text-left">
                    <thead class="bg-slate-50 text-xs uppercase font-black text-slate-600">
                        <tr><th class="p-2 text-center">#</th><th class="p-2">Tiếng Việt</th><th class="p-2">Câu Đức chuẩn (🔊)</th><th class="p-2">Danh từ</th><th class="p-2">Quy tắc</th></tr>
                    </thead>
                    <tbody>{sec44_rows}</tbody>
                </table>
            </div>

            <div id="on-tap-a1-b17-v4" data-b17-svg="v4" class="rounded-2xl border border-emerald-200 bg-slate-950 p-4 text-white"></div>
            <div id="on-tap-a1-b17-v5" data-b17-svg="v5" class="rounded-2xl border border-indigo-200 bg-slate-950 p-4 text-white"></div>
        </section>

        <!-- HỌC PHẦN 5: BÀI ĐỌC MUA SẮM + V6 -->
        <section class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-5">
            <div class="flex items-center gap-3">
                <span class="w-9 h-9 rounded-2xl bg-sky-600 text-white font-black flex items-center justify-center shrink-0">5</span>
                <h3 class="text-xl font-black text-slate-900">Học phần 5: Đọc hiểu tổng hợp „Einkaufen im Kaufhaus“</h3>
            </div>
            <div class="p-5 rounded-2xl bg-sky-50/80 border border-sky-200 space-y-2.5">
                <div class="flex items-center justify-between flex-wrap gap-2">
                    <h4 class="font-black text-sky-900">5.1. Đoạn văn mẫu</h4>
                    {_btn(kaufhaus_de, "🔊 Nghe đoạn văn")}
                </div>
                <p class="text-sm font-medium italic text-slate-900 leading-relaxed">„{kaufhaus_de}“</p>
                <p class="text-xs sm:text-sm text-slate-600 leading-relaxed"><b>Dịch:</b> „{kaufhaus_vi}“</p>
            </div>
            <div id="on-tap-a1-b17-v6" data-b17-svg="v6" class="rounded-2xl border border-sky-200 bg-slate-950 p-4 text-white"></div>
        </section>

        <!-- HỌC PHẦN 6: HỘI THOẠI TỔNG HỢP -->
        <section class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-4">
            <div class="flex items-center gap-3">
                <span class="w-9 h-9 rounded-2xl bg-violet-600 text-white font-black flex items-center justify-center shrink-0">6</span>
                <h3 class="text-xl font-black text-slate-900">Học phần 6: Hội thoại tổng hợp „Im Elektroladen“</h3>
            </div>
            <div class="flex justify-end">{_btn(full_dlg_spk, "🔊 Nghe cả hội thoại")}</div>
            <div class="space-y-2">{dlg_rows}</div>
        </section>

        <!-- HỌC PHẦN 7: ĐỌC HIỂU BỔ SUNG -->
        <section class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-4">
            <div class="flex items-center gap-3">
                <span class="w-9 h-9 rounded-2xl bg-rose-600 text-white font-black flex items-center justify-center shrink-0">7</span>
                <h3 class="text-xl font-black text-slate-900">Học phần 7: Đọc hiểu bổ sung „Was essen und lesen wir gern?“</h3>
            </div>
            <div class="p-5 rounded-2xl bg-rose-50/60 border border-rose-200 space-y-2">
                <div class="flex justify-end">{_btn(sec7_de, "🔊 Nghe đoạn văn")}</div>
                <p class="text-sm font-medium italic text-slate-900 leading-relaxed">„{sec7_de}“</p>
                <p class="text-xs sm:text-sm text-slate-600 leading-relaxed"><b>Dịch:</b> „{sec7_vi}“</p>
            </div>
        </section>

        <!-- HỌC PHẦN 8: CHEAT SHEET -->
        <section class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-4">
            <div class="flex items-center gap-3">
                <span class="w-9 h-9 rounded-2xl bg-teal-600 text-white font-black flex items-center justify-center shrink-0">8</span>
                <h3 class="text-xl font-black text-slate-900">Học phần 8: Bảng tổng hợp Cheat Sheet 4 chủ điểm</h3>
            </div>
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 text-xs sm:text-sm">
                <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200"><b>Komparativ:</b> <code>Tính từ + -er + als</code> (bằng: <code>so … wie</code>). 1 âm tiết thêm Umlaut; <code>-el/-er</code> rơi <code>e</code>; bất quy tắc: <b>mehr, besser, lieber</b>.</div>
                <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200"><b>Superlativ:</b> <code>am + Tính từ + -sten</code> (sau <code>t/d/s/ß/z</code> thêm <code>-esten</code>, trừ <b>am größten</b>). Bất quy tắc: <b>am meisten, am besten, am liebsten</b>.</div>
                <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200"><b>welch- / dies-:</b> Nom <code>-er/-e/-es/-e</code>, Akk <code>-en/-e/-es/-e</code>. Chỉ giống đực đổi <code>-er → -en</code>. Đứng trước danh từ hoặc độc lập.</div>
                <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200"><b>Adjektiv im Akk:</b> Sau <code>einen/eine/ein/∅</code> → <b>-en / -e / -es / -e</b>. Sau <code>den/die/das/dies-/keine</code> → <b>-en / -e / -e / -en</b>.</div>
            </div>
        </section>
    </div>
    """


def build_exercises_150() -> list[tuple]:
    exs: list[tuple] = []

    # 1. TRẮC NGHIỆM (16 câu: 1-16)
    mcq_defs = [
        (1, "Chọn dạng đúng: „Mein Bruder liest ___ Bücher als Comics.“", ["gern", "lieber", "am liebsten", "gut"], "lieber",
         "Có từ so sánh hơn `als` nên phải dùng Komparativ của `gern` là **lieber**.", "Anh trai tôi thích đọc sách hơn truyện tranh.", "Mein Bruder liest lieber Bücher als Comics."),
        (2, "Chọn dạng đúng: „Im Winter ist es in Deutschland ___ als in Vietnam.“", ["kalter", "kälter", "am kältesten", "kalt"], "kälter",
         "`kalt` là tính từ 1 âm tiết thêm Umlaut ở Komparativ → **kälter** (+ `als`).", "Vào mùa đông ở Đức lạnh hơn ở Việt Nam.", "Im Winter ist es in Deutschland kälter als in Vietnam."),
        (3, "Chọn dạng đúng: „Dieses Handy ist ___ als mein altes Handy.“", ["teuerer", "teurer", "am teuersten", "teuer"], "teurer",
         "Tính từ tận cùng `-er` (`teuer`) rơi chữ `e` trước `r` ở Komparativ → **teurer**.", "Chiếc điện thoại này đắt hơn chiếc điện thoại cũ của tôi.", "Dieses Handy ist teurer als mein altes Handy."),
        (4, "Chọn dạng đúng: „Lina lernt ___ Deutsch als ihr Cousin.“", ["guter", "mehr gut", "besser", "am besten"], "besser",
         "`gut` bất quy tắc ở Komparativ thành **besser** (+ `als`).", "Lina học tiếng Đức giỏi hơn anh họ của cô ấy.", "Lina lernt besser Deutsch als ihr Cousin."),
        (5, "Chọn dạng đúng: „In unserer Klasse spricht Minh ___ Deutsch.“", ["besser", "am besten", "am gutsten", "gut"], "am besten",
         "So sánh nhất trong một nhóm (`In unserer Klasse`) của `gut` là **am besten**.", "Trong lớp chúng tôi Minh nói tiếng Đức giỏi nhất.", "In unserer Klasse spricht Minh am besten Deutsch."),
        (6, "Chọn dạng đúng: „Ich trinke gern Tee, aber ___ trinke ich Kamillentee.“", ["lieber", "am gernsten", "am liebsten", "am meisten"], "am liebsten",
         "So sánh nhất của `gern` (thích nhất) là **am liebsten**.", "Tôi thích uống trà, nhưng tôi thích uống trà hoa cúc nhất.", "Ich trinke gern Tee, aber am liebsten trinke ich Kamillentee."),
        (7, "Chọn dạng đúng: „Welcher Raum in der Wohnung ist ___?“", ["am größesten", "am größten", "am großten", "größer"], "am größten",
         "Ngoại lệ quan trọng của `groß`: Superlativ là **am größten** (không thêm `e`).", "Căn phòng nào trong căn hộ là rộng nhất?", "Welcher Raum in der Wohnung ist am größten?"),
        (8, "Chọn dạng đúng: „Im Sommer esse ich viel Obst, ___ esse ich Trauben.“", ["am mehrsten", "am meisten", "mehr", "am besten"], "am meisten",
         "So sánh nhất của `viel` (nhiều nhất) là **am meisten**.", "Vào mùa hè tôi ăn nhiều trái cây, nhiều nhất là tôi ăn nho.", "Im Sommer esse ich viel Obst, am meisten esse ich Trauben."),
        (9, "Chọn từ đúng: „___ Rock möchtest du kaufen?“", ["Welcher", "Welche", "Welchen", "Welches"], "Welchen",
         "`der Rock` (m) làm tân ngữ Akkusativ của `kaufen` → **Welchen**.", "Bạn muốn mua chiếc chân váy nào?", "Welchen Rock möchtest du kaufen?"),
        (10, "Chọn từ đúng: „___ Tafel im Klassenzimmer ist kaputt?“", ["Welcher", "Welche", "Welches", "Welchen"], "Welche",
         "`die Tafel` (f) làm chủ ngữ Nominativ của `ist` → **Welche**.", "Cái bảng nào trong lớp học bị hỏng?", "Welche Tafel im Klassenzimmer ist kaputt?"),
        (11, "Chọn từ đúng: „Wie findest du den Pullover? — Ich finde ___ super!“", ["dieser", "diese", "dieses", "diesen"], "diesen",
         "`der Pullover` (m), sau `finden` là Akkusativ → đại từ đứng độc lập là **diesen**.", "Bạn thấy chiếc áo len thế nào? — Tôi thấy chiếc này tuyệt lắm!", "Ich finde diesen super!"),
        (12, "Chọn từ đúng: „___ Buch liegt dort auf dem Tisch?“", ["Welcher", "Welche", "Welches", "Welchen"], "Welches",
         "`das Buch` (n) làm chủ ngữ Nominativ → **Welches**.", "Quyển sách nào đang nằm trên bàn kia?", "Welches Buch liegt dort auf dem Tisch?"),
        (13, "Chọn cụm đúng: „Meine Mutter kauft ___ Mantel.“", ["einen warmen", "einen warme", "ein warmes", "eine warme"], "einen warmen",
         "`der Mantel` (m) ở Akkusativ → `einen` + tính từ đuôi `-en` → **einen warmen**.", "Mẹ tôi mua một chiếc áo khoác dài ấm áp.", "Meine Mutter kauft einen warmen Mantel."),
        (14, "Chọn cụm đúng: „Herr Weber trägt heute ___ Hemd.“", ["ein weiß", "ein weiße", "ein weißes", "einen weißen"], "ein weißes",
         "`das Hemd` (n) sau `ein` ở Akkusativ → tính từ thêm `-es` → **ein weißes**.", "Hôm nay ông Weber mặc một chiếc áo sơ mi màu trắng.", "Herr Weber trägt heute ein weißes Hemd."),
        (15, "Chọn cụm đúng: „Im Schuhgeschäft sieht Lea ___ Schuhe.“", ["rotes", "roten", "rote", "roter"], "rote",
         "`die Schuhe` (số nhiều) không có mạo từ ở Akkusativ → tính từ thêm `-e` → **rote**.", "Trong cửa hàng giày Lea nhìn thấy những đôi giày màu đỏ.", "Im Schuhgeschäft sieht Lea rote Schuhe."),
        (16, "Chọn cụm đúng: „Wir kaufen ___ moderne Wohnung.“", ["einen", "ein", "eine", "eines"], "eine",
         "`die Wohnung` (f) ở Akkusativ → **eine** moderne Wohnung.", "Chúng tôi mua một căn hộ hiện đại.", "Wir kaufen eine moderne Wohnung."),
    ]
    for qn, prm, opts, ans, exp, tr, aud in mcq_defs:
        exs.append(_ex(qn, "trac_nghiem", prm, opts, ans, exp, {"translation": tr, "audio_text": aud, "accepted_answers": [ans]}))

    # 2. ĐIỀN KHUYẾT (16 câu: 17-32)
    fill_defs = [
        (17, "Điền Komparativ của `schnell`: „Der ICE-Zug fährt ___ als der Regionalzug.“", "schneller", ["schneller"],
         "`schnell` theo quy tắc thêm `-er` → **schneller**.", "Tàu cao tốc ICE chạy nhanh hơn tàu địa phương.", "Der ICE-Zug fährt schneller als der Regionalzug."),
        (18, "Điền Komparativ của `viel`: „Heute habe ich ___ Arbeit als gestern.“", "mehr", ["mehr"],
         "`viel` bất quy tắc ở Komparativ thành **mehr**.", "Hôm nay tôi có nhiều việc hơn hôm qua.", "Heute habe ich mehr Arbeit als gestern."),
        (19, "Điền Komparativ của `alt`: „Mein Vater ist drei Jahre ___ als meine Mutter.“", "älter", ["älter", "aelter"],
         "`alt` thêm Umlaut `a → ä` + `-er` → **älter**.", "Bố tôi lớn hơn mẹ tôi ba tuổi.", "Mein Vater ist drei Jahre älter als meine Mutter."),
        (20, "Điền Komparativ của `dunkel`: „Dein Zimmer ist ___ als mein Zimmer.“", "dunkler", ["dunkler"],
         "`dunkel` tận cùng `-el` rơi chữ `e` trước `l` → **dunkler**.", "Phòng của bạn tối hơn phòng của tôi.", "Dein Zimmer ist dunkler als mein Zimmer."),
        (21, "Điền Superlativ của `gut`: „Welcher Kuchen schmeckt dir ___?“ (có `am`)", "am besten", ["am besten"],
         "Superlativ bất quy tắc của `gut` là **am besten**.", "Bạn thấy chiếc bánh ngọt nào ngon nhất?", "Welcher Kuchen schmeckt dir am besten?"),
        (22, "Điền Superlativ của `gern`: „Unsere Kinder essen ___ Schokolade.“ (có `am`)", "am liebsten", ["am liebsten"],
         "Superlativ bất quy tắc của `gern` là **am liebsten**.", "Con cái chúng tôi thích ăn sô-cô-la nhất.", "Unsere Kinder essen am liebsten Schokolade."),
        (23, "Điền Superlativ của `alt`: „Opa Karl ist in unserer Familie ___.“ (có `am`)", "am ältesten", ["am ältesten", "am aeltesten"],
         "`alt` thêm Umlaut `ä` và tận cùng `-t` nên thêm `-esten` → **am ältesten**.", "Trong gia đình chúng tôi ông Karl là người lớn tuổi nhất.", "Opa Karl ist in unserer Familie am ältesten."),
        (24, "Điền Superlativ của `hoch`: „Die Zugspitze ist in Deutschland ___.“ (có `am`)", "am höchsten", ["am höchsten", "am hoechsten"],
         "Superlativ của `hoch` giữ nguyên `ch` và thêm Umlaut `ö` → **am höchsten**.", "Đỉnh Zugspitze là cao nhất ở Đức.", "Die Zugspitze ist in Deutschland am höchsten."),
        (25, "Điền dạng đúng của `welch-`: „___ Film schaut ihr am Samstag?“", "Welchen", ["Welchen", "welchen"],
         "`der Film` (m), tân ngữ Akkusativ của `schauen` → **Welchen**.", "Thứ Bảy các bạn xem bộ phim nào?", "Welchen Film schaut ihr am Samstag?"),
        (26, "Điền dạng đúng của `dies-`: „___ Tasche kostet vierzig Euro.“", "Diese", ["Diese", "diese"],
         "`die Tasche` (f), chủ ngữ Nominativ → **Diese**.", "Chiếc túi xách này giá bốn mươi euro.", "Diese Tasche kostet vierzig Euro."),
        (27, "Điền dạng đúng của `welch-`: „___ Sprachen sprecht ihr zu Hause?“", "Welche", ["Welche", "welche"],
         "`die Sprachen` (PL), Akkusativ → **Welche**.", "Ở nhà các bạn nói những ngôn ngữ nào?", "Welche Sprachen sprecht ihr zu Hause?"),
        (28, "Điền dạng đúng của `dies-`: „Welches Kleid nimmst du? — Ich nehme ___.“", "dieses", ["dieses"],
         "Thay cho `das Kleid` (n) ở Akkusativ → **dieses**.", "Bạn lấy chiếc đầm nào? — Tôi lấy chiếc này.", "Ich nehme dieses."),
        (29, "Chia tính từ `blau`: „Tim trägt heute einen ___ Pullover.“", "blauen", ["blauen"],
         "`der Pullover` (m) sau `einen` ở Akkusativ → thêm `-en` → **blauen**.", "Hôm nay Tim mặc một chiếc áo len màu xanh dương.", "Tim trägt heute einen blauen Pullover."),
        (30, "Chia tính từ `grün`: „Sie kauft eine ___ Jacke.“", "grüne", ["grüne", "gruene"],
         "`die Jacke` (f) sau `eine` ở Akkusativ → thêm `-e` → **grüne**.", "Cô ấy mua một chiếc áo khoác màu xanh lá.", "Sie kauft eine grüne Jacke."),
        (31, "Chia tính từ `modern`: „Wir besuchen ein ___ Museum in München.“", "modernes", ["modernes"],
         "`das Museum` (n) sau `ein` ở Akkusativ → thêm `-es` → **modernes**.", "Chúng tôi tham quan một viện bảo tàng hiện đại ở München.", "Wir besuchen ein modernes Museum in München."),
        (32, "Chia tính từ `teuer`: „Ich brauche keine ___ Stiefel.“", "teuren", ["teuren"],
         "`die Stiefel` (PL) sau `keine` (có mạo từ) → thêm `-en`, đồng thời `teuer` rơi `e` → **teuren**.", "Tôi không cần những đôi bốt đắt tiền.", "Ich brauche keine teuren Stiefel."),
    ]
    for qn, prm, ans, acc, exp, tr, aud in fill_defs:
        exs.append(_ex(qn, "dien_khuyet", prm, None, ans, exp, {"translation": tr, "audio_text": aud, "accepted_answers": acc}))

    # 3. DỊCH TỪ VIỆT -> ĐỨC (6 câu: 33-38)
    vd_defs = [
        (33, "Dịch sang tiếng Đức (kèm mạo từ): „chân váy“", "der Rock", ["der Rock", "Rock"], "chân váy = der Rock", "Chân váy là **der Rock** (số nhiều: `die Röcke`)."),
        (34, "Dịch sang tiếng Đức (kèm mạo từ): „tủ lạnh“", "der Kühlschrank", ["der Kühlschrank", "Kühlschrank", "der Kuehlschrank"], "tủ lạnh = der Kühlschrank", "Tủ lạnh là **der Kühlschrank** (số nhiều: `die Kühlschränke`)."),
        (35, "Dịch sang tiếng Đức (kèm mạo từ): „trà hoa cúc“", "der Kamillentee", ["der Kamillentee", "Kamillentee"], "trà hoa cúc = der Kamillentee", "Trà hoa cúc là **der Kamillentee** (chú ý viết hai chữ `l`)."),
        (36, "Dịch sang tiếng Đức (kèm mạo từ): „bắp cải trắng“", "der Weißkohl", ["der Weißkohl", "Weißkohl", "der Weisskohl"], "bắp cải trắng = der Weißkohl", "Bắp cải trắng là **der Weißkohl** (chỉ dùng số ít)."),
        (37, "Dịch sang tiếng Đức (kèm mạo từ): „áo khoác dài“", "der Mantel", ["der Mantel", "Mantel"], "áo khoác dài = der Mantel", "Áo khoác dài là **der Mantel** (số nhiều: `die Mäntel`)."),
        (38, "Dịch sang tiếng Đức (kèm mạo từ): „cái bảng (lớp học)“", "die Tafel", ["die Tafel", "Tafel"], "cái bảng = die Tafel", "Cái bảng là **die Tafel** (số nhiều: `die Tafeln`)."),
    ]
    for qn, prm, ans, acc, tr, exp in vd_defs:
        exs.append(_ex(qn, "dich_nghia_vd", prm, None, ans, exp, {"translation": tr, "audio_text": ans, "accepted_answers": acc}))

    # 4. DỊCH TỪ / CỤM NGẮN ĐỨC -> VIỆT (6 câu: 39-44)
    dv_defs = [
        (39, "Dịch sang tiếng Việt: „am liebsten“", "thích nhất", ["thích nhất", "thích làm gì nhất"], "am liebsten = thích nhất",
         "`am liebsten` là bậc Superlativ của `gern` → **thích nhất**.", "am liebsten"),
        (40, "Dịch sang tiếng Việt: „am meisten“", "nhiều nhất", ["nhiều nhất"], "am meisten = nhiều nhất",
         "`am meisten` là bậc Superlativ của `viel` → **nhiều nhất**.", "am meisten"),
        (41, "Dịch sang tiếng Việt: „Welchen Käse?“", "Loại phô mai nào?", ["Loại phô mai nào?", "Loại phô mai nào", "Phô mai nào?", "Phô mai nào"], "Welchen Käse? = Loại phô mai nào?",
         "`Welchen Käse?` dùng `welchen` ở Akkusativ cho `der Käse` (m) → **Loại phô mai nào?**", "Welchen Käse?"),
        (42, "Dịch sang tiếng Việt: „ein grünes Kleid“", "một chiếc đầm màu xanh lá", ["một chiếc đầm màu xanh lá", "một chiếc váy màu xanh lá", "một cái đầm màu xanh lá"], "ein grünes Kleid = một chiếc đầm màu xanh lá",
         "`ein grünes Kleid` là cụm tính từ Akkusativ giống trung (`das Kleid`) → **một chiếc đầm màu xanh lá**.", "ein grünes Kleid"),
        (43, "Dịch sang tiếng Việt: „besser als“", "tốt hơn", ["tốt hơn", "giỏi hơn", "ngon hơn", "tốt hơn / giỏi hơn"], "besser als = tốt hơn / giỏi hơn",
         "`besser als` là dạng Komparativ của `gut` đi với `als` → **tốt hơn** (hoặc giỏi hơn / ngon hơn).", "besser als"),
        (44, "Dịch sang tiếng Việt: „Diese Tasche“", "Chiếc túi này", ["Chiếc túi này", "Cái túi xách này", "Chiếc túi xách này"], "Diese Tasche = Chiếc túi xách này",
         "`Diese Tasche` dùng đại từ chỉ định `diese` cho `die Tasche` (f) → **Chiếc túi này**.", "Diese Tasche"),
    ]
    for qn, prm, ans, acc, tr, exp, aud in dv_defs:
        exs.append(_ex(qn, "dich_nghia_dv", prm, None, ans, exp, {"translation": tr, "audio_text": aud, "accepted_answers": acc}))

    # 5. NỐI Ô (8 câu: 45-52)
    noi_o_defs = [
        (45, "Nối Positiv với Komparativ đúng:",
         [("viel", "mehr"), ("gut", "besser"), ("gern", "lieber"), ("hoch", "höher")],
         "nhiều – nhiều hơn; tốt – tốt hơn; thích – thích hơn; cao – cao hơn.",
         "Bất quy tắc Komparativ: **viel ↔ mehr; gut ↔ besser; gern ↔ lieber; hoch ↔ höher**."),
        (46, "Nối Positiv với Superlativ đúng:",
         [("viel", "am meisten"), ("gut", "am besten"), ("gern", "am liebsten"), ("groß", "am größten")],
         "nhiều nhất; tốt nhất; thích nhất; to nhất.",
         "Các cặp Superlativ đúng: **viel ↔ am meisten; gut ↔ am besten; gern ↔ am liebsten; groß ↔ am größten**."),
        (47, "Nối tính từ với Komparativ có Umlaut / rơi `e`:",
         [("alt", "älter"), ("warm", "wärmer"), ("teuer", "teurer"), ("dunkel", "dunkler")],
         "cũ hơn; ấm hơn; đắt hơn; tối hơn.",
         "Các cặp đúng: **alt ↔ älter; warm ↔ wärmer; teuer ↔ teurer; dunkel ↔ dunkler**."),
        (48, "Nối danh từ với dạng `welch-` ở Akkusativ:",
         [("der Film", "welchen Film"), ("die Wohnung", "welche Wohnung"), ("das Buch", "welches Buch"), ("die Schuhe (PL)", "welche Schuhe")],
         "bộ phim nào; căn hộ nào; quyển sách nào; những đôi giày nào.",
         "Chỉ giống đực đổi sang `-en`: **der Film ↔ welchen Film; die Wohnung ↔ welche Wohnung; das Buch ↔ welches Buch; die Schuhe (PL) ↔ welche Schuhe**."),
        (49, "Nối đại từ chỉ định `dies-` (Nominativ) với danh từ phù hợp:",
         [("dieser", "Kühlschrank"), ("diese (Sg.)", "Bluse"), ("dieses", "Kleid"), ("diese (PL)", "Comics")],
         "chiếc tủ lạnh này; chiếc áo sơ mi nữ này; chiếc đầm này; những quyển truyện tranh này.",
         "Khớp giống Nominativ: **dieser ↔ Kühlschrank; diese (Sg.) ↔ Bluse; dieses ↔ Kleid; diese (PL) ↔ Comics**."),
        (50, "Nối cụm tính từ Akkusativ đúng (sau `ein / ∅`):",
         [("der Rock (rot)", "einen roten Rock"), ("die Bluse (blau)", "eine blaue Bluse"), ("das Kleid (grün)", "ein grünes Kleid"), ("die Schuhe (weiß)", "weiße Schuhe")],
         "một chiếc chân váy đỏ; một chiếc áo sơ mi nữ xanh dương; một chiếc đầm xanh lá; những đôi giày trắng.",
         "Các cặp đúng: **der Rock (rot) ↔ einen roten Rock; die Bluse (blau) ↔ eine blaue Bluse; das Kleid (grün) ↔ ein grünes Kleid; die Schuhe (weiß) ↔ weiße Schuhe**."),
        (51, "Nối cụm sau mạo từ xác định ở Akkusativ:",
         [("der Mantel (warm)", "den warmen Mantel"), ("die Hose (schwarz)", "die schwarze Hose"), ("das Hemd (weiß)", "das weiße Hemd"), ("die Stiefel (teuer)", "die teuren Stiefel")],
         "chiếc áo khoác dài ấm; chiếc quần đen; chiếc áo sơ mi trắng; những đôi bốt đắt tiền.",
         "Sau `den/die/das`: **der Mantel (warm) ↔ den warmen Mantel; die Hose (schwarz) ↔ die schwarze Hose; das Hemd (weiß) ↔ das weiße Hemd; die Stiefel (teuer) ↔ die teuren Stiefel**."),
        (52, "Nối câu hỏi với câu trả lời có đại từ chỉ định đứng độc lập:",
         [("Welchen Schal nimmst du?", "Ich nehme diesen."), ("Welche Brille findest du besser?", "Ich finde diese besser."), ("Welches Handy kaufst du?", "Ich kaufe dieses."), ("Welche Socken möchtest du?", "Ich möchte diese.")],
         "Bạn lấy khăn nào? — Tôi lấy cái này; Kính nào? — Cái này; Điện thoại nào? — Cái này; Tất nào? — Đôi này.",
         "Đại từ độc lập khớp giống/cách: **Welchen Schal nimmst du? ↔ Ich nehme diesen.; Welche Brille findest du besser? ↔ Ich finde diese besser.; Welches Handy kaufst du? ↔ Ich kaufe dieses.; Welche Socken möchtest du? ↔ Ich möchte diese.**"),
    ]
    for qn, prm, pair_tuples, tr, exp in noi_o_defs:
        pairs = [{"left": l, "right": r} for l, r in pair_tuples]
        ans = "; ".join(f"{l} ↔ {r}" for l, r in pair_tuples)
        exs.append(_ex(qn, "noi_o", prm, None, ans, exp, {"noi_o_pairs": pairs, "translation": tr, "accepted_answers": [ans]}))

    # 6. ĐIỀN 2 CHỖ TRỐNG TẠO CÂU (10 câu: 53-62)
    slot2_defs = [
        (53, "Điền 2 từ (thích … hơn): `Ich trinke [1] Saft [2] Cola.`", "Ich trinke [1] Saft [2] Cola.", ["lieber", "als", "gern", "wie"],
         "lieber / als", ["lieber / als", "lieber/als", "lieber als"], "So sánh hơn của `gern` là **lieber**, đi với **als**.",
         "Tôi thích uống nước ép hơn nước ngọt có ga.", "Ich trinke lieber Saft als Cola."),
        (54, "Điền 2 từ (sáng bằng): `Mein Zimmer ist [1] hell [2] dein Zimmer.`", "Mein Zimmer ist [1] hell [2] dein Zimmer.", ["so", "wie", "mehr", "als"],
         "so / wie", ["so / wie", "so/wie", "so wie"], "So sánh bằng dùng công thức **so** + Positiv + **wie**.",
         "Phòng của tôi sáng bằng phòng của bạn.", "Mein Zimmer ist so hell wie dein Zimmer."),
        (55, "Điền 2 từ (`gut` → bậc gốc & bậc hơn): `Sie kocht [1], aber ihre Mutter kocht [2].`", "Sie kocht [1], aber ihre Mutter kocht [2].", ["gut", "besser", "gern", "am besten"],
         "gut / besser", ["gut / besser", "gut/besser", "gut besser"], "Vế 1 bậc gốc **gut**, vế 2 bậc hơn **besser**.",
         "Cô ấy nấu ăn ngon, nhưng mẹ cô ấy nấu còn ngon hơn.", "Sie kocht gut, aber ihre Mutter kocht besser."),
        (56, "Điền 2 từ (`viel` → bậc gốc & bậc nhất): `Er isst [1] Obst, und [2] isst er Äpfel.`", "Er isst [1] Obst, und [2] isst er Äpfel.", ["viel", "am meisten", "mehr", "am besten"],
         "viel / am meisten", ["viel / am meisten", "viel/am meisten"], "**viel** (bậc gốc) → **am meisten** (nhiều nhất).",
         "Anh ấy ăn nhiều trái cây, và nhiều nhất là anh ấy ăn táo.", "Er isst viel Obst, und am meisten isst er Äpfel."),
        (57, "Điền 2 từ (`welch-` / `dies-`): `[1] Rucksack findest du besser? — Ich finde [2] besser.`", "[1] Rucksack findest du besser? — Ich finde [2] besser.", ["Welchen", "diesen", "Welcher", "dieser"],
         "Welchen / diesen", ["Welchen / diesen", "Welchen/diesen", "Welchen diesen"], "`der Rucksack` (m), tân ngữ Akkusativ của `finden` → **Welchen** và **diesen**.",
         "Bạn thấy chiếc ba lô nào tốt hơn? — Tôi thấy chiếc này tốt hơn.", "Welchen Rucksack findest du besser? Ich finde diesen besser."),
        (58, "Điền 2 từ (`welch-` / `dies-`): `[1] Pullover ist am billigsten? — [2] hier kostet nur zwanzig Euro.`", "[1] Pullover ist am billigsten? — [2] hier kostet nur zwanzig Euro.", ["Welcher", "Dieser", "Welchen", "Diesen"],
         "Welcher / Dieser", ["Welcher / Dieser", "Welcher/Dieser", "Welcher Dieser"], "`der Pullover` (m) làm chủ ngữ Nominativ của `ist / kostet` → **Welcher** và **Dieser**.",
         "Chiếc áo len nào rẻ nhất? — Chiếc này ở đây chỉ giá hai mươi euro.", "Welcher Pullover ist am billigsten? Dieser hier kostet nur zwanzig Euro."),
        (59, "Điền 2 từ (`welch-` / `dies-`): `[1] Jacke möchtest du anprobieren? — Ich möchte [2] anprobieren.`", "[1] Jacke möchtest du anprobieren? — Ich möchte [2] anprobieren.", ["Welche", "diese", "Welcher", "diesen"],
         "Welche / diese", ["Welche / diese", "Welche/diese", "Welche diese"], "`die Jacke` (f), Akkusativ → **Welche** và **diese**.",
         "Bạn muốn thử chiếc áo khoác nào? — Tôi muốn thử chiếc này.", "Welche Jacke möchtest du anprobieren? Ich möchte diese anprobieren."),
        (60, "Điền 2 từ (`ein` + `braun`): `Lukas hat [1] [2] Hund gekauft.`", "Lukas hat [1] [2] Hund gekauft.", ["einen", "braunen", "ein", "braunes"],
         "einen / braunen", ["einen / braunen", "einen/braunen", "einen braunen"], "`der Hund` (m) ở Akkusativ → **einen braunen** Hund.",
         "Lukas đã mua một con chó màu nâu.", "Lukas hat einen braunen Hund gekauft."),
        (61, "Điền 2 từ (`ein` + `modern`): `Wir suchen [1] [2] Haus im Stadtzentrum.`", "Wir suchen [1] [2] Haus im Stadtzentrum.", ["ein", "modernes", "einen", "modernen"],
         "ein / modernes", ["ein / modernes", "ein/modernes", "ein modernes"], "`das Haus` (n) sau `ein` ở Akkusativ → **ein modernes** Haus.",
         "Chúng tôi tìm một ngôi nhà hiện đại ở trung tâm thành phố.", "Wir suchen ein modernes Haus im Stadtzentrum."),
        (62, "Điền 2 từ (`ein` + `weiß`): `Anna trägt [1] [2] Bluse.`", "Anna trägt [1] [2] Bluse.", ["eine", "weiße", "ein", "weißes"],
         "eine / weiße", ["eine / weiße", "eine/weiße", "eine weiße", "eine / weisse"], "`die Bluse` (f) sau `eine` ở Akkusativ → **eine weiße** Bluse.",
         "Anna mặc một chiếc áo sơ mi nữ màu trắng.", "Anna trägt eine weiße Bluse."),
    ]
    for qn, prm, df, hints, ans, acc, exp, tr, aud in slot2_defs:
        exs.append(_ex(qn, "dien_tao_cau", prm, None, ans, exp, {
            "display_frame": df, "word_bank_hints": hints, "translation": tr, "audio_text": aud, "accepted_answers": acc,
        }))

    # 7. NGHE de-DE VÀ ĐIỀN TỪ (10 câu: 63-72)
    listen_defs = [
        (63, "Ich lese ___ Bücher als Comics.", "Ich lese lieber Bücher als Comics.", "lieber", ["lieber"],
         "Komparativ của `gern` đi với `als` là **lieber**.", "Tôi thích đọc sách hơn truyện tranh."),
        (64, "In meiner Klasse lernt Tam ___.", "In meiner Klasse lernt Tam am besten.", "am besten", ["am besten"],
         "Superlativ của `gut` là **am besten**.", "Trong lớp tôi thì Tâm học giỏi nhất."),
        (65, "Dieser Mantel ist ___ als die Jacke.", "Dieser Mantel ist wärmer als die Jacke.", "wärmer", ["wärmer", "waermer"],
         "Komparativ của `warm` thêm Umlaut → **wärmer**.", "Chiếc áo khoác dài này ấm hơn chiếc áo khoác ngắn."),
        (66, "Das rote Auto ist ___.", "Das rote Auto ist am teuersten.", "am teuersten", ["am teuersten"],
         "Superlativ của `teuer` giữ nguyên `e` → **am teuersten**.", "Chiếc ô tô màu đỏ là đắt nhất."),
        (67, "___ Film schaust du gern?", "Welchen Film schaust du gern?", "Welchen", ["Welchen", "welchen"],
         "`der Film` (m), Akkusativ → **Welchen**.", "Bạn thích xem bộ phim nào?"),
        (68, "___ Mädchen mag er in der Schule?", "Welches Mädchen mag er in der Schule?", "Welches", ["Welches", "welches"],
         "`das Mädchen` (n), Akkusativ → **Welches**.", "Anh ấy thích cô gái nào ở trường?"),
        (69, "Das ist egal, ich nehme ___.", "Das ist egal, ich nehme diesen.", "diesen", ["diesen"],
         "Đại từ chỉ định đứng độc lập ở Akkusativ giống đực → **diesen**.", "Sao cũng được, tôi lấy chiếc này."),
        (70, "Ich möchte ein ___ Kleid kaufen.", "Ich möchte ein grünes Kleid kaufen.", "grünes", ["grünes", "gruenes"],
         "`das Kleid` (n) sau `ein` ở Akkusativ → **grünes**.", "Tôi muốn mua một chiếc đầm màu xanh lá."),
        (71, "Sie isst einen ___ Kuchen.", "Sie isst einen kleinen Kuchen.", "kleinen", ["kleinen"],
         "`der Kuchen` (m) sau `einen` ở Akkusativ → **kleinen**.", "Cô ấy ăn một chiếc bánh ngọt nhỏ."),
        (72, "Heute besuche ich ein ___ Museum.", "Heute besuche ich ein altes Museum.", "altes", ["altes"],
         "`das Museum` (n) sau `ein` ở Akkusativ → **altes**.", "Hôm nay tôi tham quan một viện bảo tàng cổ."),
    ]
    for qn, ds, fs, ans, acc, exp, tr in listen_defs:
        exs.append(_ex(qn, "nghe_dien", f"Nghe và điền từ còn thiếu vào chỗ trống: „{ds}“", None, ans, exp, {
            "display_sentence": ds, "full_sentence": fs, "audio_text": fs, "translation": tr, "accepted_answers": acc,
        }))

    # 8. DỊCH CÂU VIỆT -> ĐỨC (8 câu: 73-80)
    tr_vd_defs = [
        (73, "Dịch sang tiếng Đức: „Tôi thích ăn táo hơn chuối.“", "Ich esse lieber Äpfel als Bananen.",
         ["Ich esse lieber Äpfel als Bananen.", "Ich esse lieber Aepfel als Bananen."],
         "`thích … hơn` = `lieber … als` → **Ich esse lieber Äpfel als Bananen.**", "Tôi thích ăn táo hơn chuối."),
        (74, "Dịch sang tiếng Đức: „Cà phê nóng hơn trà.“", "Der Kaffee ist heißer als der Tee.",
         ["Der Kaffee ist heißer als der Tee.", "Kaffee ist heißer als Tee."],
         "Komparativ của `heiß` là `heißer` + `als` → **Der Kaffee ist heißer als der Tee.**", "Cà phê nóng hơn trà."),
        (75, "Dịch sang tiếng Đức: „Anh ấy thích uống trà hoa cúc nhất.“", "Er trinkt am liebsten Kamillentee.",
         ["Er trinkt am liebsten Kamillentee.", "Am liebsten trinkt er Kamillentee."],
         "`thích nhất` = `am liebsten`; `Kamillentee` viết hai chữ `l` → **Er trinkt am liebsten Kamillentee.**", "Anh ấy thích uống trà hoa cúc nhất."),
        (76, "Dịch sang tiếng Đức: „Ngôi nhà này là lớn nhất.“", "Dieses Haus ist am größten.",
         ["Dieses Haus ist am größten.", "Dieses Haus ist am groessten."],
         "`das Haus` (n) Nom → `Dieses Haus`; Superlativ của `groß` → **Dieses Haus ist am größten.**", "Ngôi nhà này là lớn nhất."),
        (77, "Dịch sang tiếng Đức: „Ngài muốn thuê căn hộ nào?“", "Welche Wohnung möchten Sie mieten?",
         ["Welche Wohnung möchten Sie mieten?", "Welche Wohnung moechten Sie mieten?"],
         "`die Wohnung` (f), Akkusativ → **Welche Wohnung möchten Sie mieten?**", "Ngài muốn thuê căn hộ nào?"),
        (78, "Dịch sang tiếng Đức: „Bạn thích chiếc áo len nào? Chiếc này hay chiếc này?“ (bạn = du)", "Welchen Pullover magst du? Diesen oder diesen?",
         ["Welchen Pullover magst du? Diesen oder diesen?", "Welchen Pullover findest du besser? Diesen oder diesen?"],
         "`der Pullover` (m), Akkusativ → **Welchen Pullover magst du? Diesen oder diesen?**", "Bạn thích chiếc áo len nào? Chiếc này hay chiếc này?"),
        (79, "Dịch sang tiếng Đức: „Cô ấy mua một chiếc chân váy màu đỏ.“", "Sie kauft einen roten Rock.",
         ["Sie kauft einen roten Rock."],
         "`der Rock` (m) Akk → `einen roten Rock` → **Sie kauft einen roten Rock.**", "Cô ấy mua một chiếc chân váy màu đỏ."),
        (80, "Dịch sang tiếng Đức: „Tôi cần một chiếc áo sơ mi trắng.“ (áo sơ mi nam = `das Hemd`)", "Ich brauche ein weißes Hemd.",
         ["Ich brauche ein weißes Hemd.", "Ich brauche ein weisses Hemd."],
         "`das Hemd` (n) sau `ein` ở Akkusativ → `ein weißes Hemd` → **Ich brauche ein weißes Hemd.**", "Tôi cần một chiếc áo sơ mi trắng."),
    ]
    for qn, prm, ans, acc, exp, tr in tr_vd_defs:
        exs.append(_ex(qn, "dich_cau_vd", prm, None, ans, exp, {"translation": tr, "audio_text": ans, "accepted_answers": acc}))

    # 9. DỊCH CÂU ĐỨC -> VIỆT (8 câu: 81-88)
    tr_dv_defs = [
        (81, "Dịch sang tiếng Việt: „Quynh lernt besser Deutsch als Manh.“",
         "Quỳnh học tiếng Đức giỏi hơn Mạnh.",
         ["Quỳnh học tiếng Đức giỏi hơn Mạnh.", "Quỳnh học giỏi tiếng Đức hơn Mạnh."],
         "`besser … als` = giỏi hơn / tốt hơn → **Quỳnh học tiếng Đức giỏi hơn Mạnh.**",
         "Quỳnh học tiếng Đức giỏi hơn Mạnh.", "Quynh lernt besser Deutsch als Manh."),
        (82, "Dịch sang tiếng Việt: „Meine Schwester isst mehr Gemüse als ich.“",
         "Chị gái tôi ăn nhiều rau hơn tôi.",
         ["Chị gái tôi ăn nhiều rau hơn tôi.", "Em gái tôi ăn nhiều rau củ hơn tôi.", "Chị gái tôi ăn nhiều rau củ hơn tôi."],
         "`mehr … als` = nhiều hơn (`viel → mehr`) → **Chị gái tôi ăn nhiều rau hơn tôi.**",
         "Chị gái tôi ăn nhiều rau hơn tôi.", "Meine Schwester isst mehr Gemüse als ich."),
        (83, "Dịch sang tiếng Việt: „Welches Restaurant in dieser Stadt ist am besten?“",
         "Nhà hàng nào trong thành phố này là ngon nhất?",
         ["Nhà hàng nào trong thành phố này là ngon nhất?", "Nhà hàng nào ở thành phố này tốt nhất?"],
         "`Welches Restaurant` (n, Nom) + `am besten` → **Nhà hàng nào trong thành phố này là ngon nhất?**",
         "Nhà hàng nào trong thành phố này là ngon nhất?", "Welches Restaurant in dieser Stadt ist am besten?"),
        (84, "Dịch sang tiếng Việt: „Im Januar ist es am kältesten.“",
         "Vào tháng Một trời lạnh nhất.",
         ["Vào tháng Một trời lạnh nhất.", "Tháng Một là lạnh nhất."],
         "`am kältesten` = lạnh nhất (`kalt` thêm Umlaut và `-esten`) → **Vào tháng Một trời lạnh nhất.**",
         "Vào tháng Một trời lạnh nhất.", "Im Januar ist es am kältesten."),
        (85, "Dịch sang tiếng Việt: „Welche Sprache spricht man in Frankreich?“",
         "Ở Pháp người ta nói ngôn ngữ nào?",
         ["Ở Pháp người ta nói ngôn ngữ nào?", "Người ta nói ngôn ngữ nào ở Pháp?"],
         "`Welche Sprache` (f, Akk) + `man` (người ta) → **Ở Pháp người ta nói ngôn ngữ nào?**",
         "Ở Pháp người ta nói ngôn ngữ nào?", "Welche Sprache spricht man in Frankreich?"),
        (86, "Dịch sang tiếng Việt: „Welchen Laptop findest du besser? Diesen oder diesen?“",
         "Bạn thấy chiếc laptop nào tốt hơn? Chiếc này hay chiếc này?",
         ["Bạn thấy chiếc laptop nào tốt hơn? Chiếc này hay chiếc này?", "Bạn thấy máy tính xách tay nào tốt hơn? Chiếc này hay chiếc này?"],
         "`Welchen Laptop` (m, Akk) và đại từ độc lập `Diesen` → **Bạn thấy chiếc laptop nào tốt hơn? Chiếc này hay chiếc này?**",
         "Bạn thấy chiếc laptop nào tốt hơn? Chiếc này hay chiếc này?", "Welchen Laptop findest du besser? Diesen oder diesen?"),
        (87, "Dịch sang tiếng Việt: „Anna trägt eine blaue Bluse und schwarze Schuhe.“",
         "Anna mặc một chiếc áo sơ mi nữ màu xanh dương và đi những đôi giày màu đen.",
         ["Anna mặc một chiếc áo sơ mi nữ màu xanh dương và đi những đôi giày màu đen.", "Anna mặc một chiếc áo sơ mi màu xanh dương và giày màu đen."],
         "`eine blaue Bluse` (f, Akk) và `schwarze Schuhe` (PL không mạo từ) → **Anna mặc một chiếc áo sơ mi nữ màu xanh dương và đi những đôi giày màu đen.**",
         "Anna mặc một chiếc áo sơ mi nữ màu xanh dương và đi những đôi giày màu đen.", "Anna trägt eine blaue Bluse und schwarze Schuhe."),
        (88, "Dịch sang tiếng Việt: „Wir möchten einen großen Fernseher kaufen.“",
         "Chúng tôi muốn mua một chiếc tivi lớn.",
         ["Chúng tôi muốn mua một chiếc tivi lớn.", "Chúng tôi muốn mua một cái tivi lớn."],
         "`der Fernseher` (m) Akk → `einen großen Fernseher` → **Chúng tôi muốn mua một chiếc tivi lớn.**",
         "Chúng tôi muốn mua một chiếc tivi lớn.", "Wir möchten einen großen Fernseher kaufen."),
    ]
    for qn, prm, ans, acc, exp, tr, aud in tr_dv_defs:
        exs.append(_ex(qn, "dich_cau_dv", prm, None, ans, exp, {"translation": tr, "audio_text": aud, "accepted_answers": acc}))

    # 10. SẮP XẾP TỪ THÀNH CÂU (10 câu: 89-98)
    order_defs = [
        (89, ["liest", "lieber", "Mein Bruder", "als Comics", "Bücher"], "Mein Bruder liest lieber Bücher als Comics.",
         ["Mein Bruder liest lieber Bücher als Comics."], "Cấu trúc so sánh hơn: **Mein Bruder liest lieber Bücher als Comics.**", "Anh trai tôi thích đọc sách hơn truyện tranh."),
        (90, ["ist", "als", "Dieser Mantel", "teurer", "die Jacke"], "Dieser Mantel ist teurer als die Jacke.",
         ["Dieser Mantel ist teurer als die Jacke."], "So sánh hơn với `teurer als`: **Dieser Mantel ist teurer als die Jacke.**", "Chiếc áo khoác dài này đắt hơn chiếc áo khoác ngắn."),
        (91, ["trinkt", "am liebsten", "Mein Opa", "Kamillentee"], "Mein Opa trinkt am liebsten Kamillentee.",
         ["Mein Opa trinkt am liebsten Kamillentee.", "Am liebsten trinkt mein Opa Kamillentee."], "Superlativ `am liebsten`: **Mein Opa trinkt am liebsten Kamillentee.**", "Ông tôi thích uống trà hoa cúc nhất."),
        (92, ["lernt", "In unserer Klasse", "am besten", "Laura"], "In unserer Klasse lernt Laura am besten.",
         ["In unserer Klasse lernt Laura am besten.", "Laura lernt in unserer Klasse am besten."], "Động từ `lernt` đứng vị trí 2: **In unserer Klasse lernt Laura am besten.**", "Trong lớp của chúng tôi Laura học giỏi nhất."),
        (93, ["möchten", "Welchen Käse", "kaufen", "Sie"], "Welchen Käse möchten Sie kaufen?",
         ["Welchen Käse möchten Sie kaufen?"], "Câu hỏi với `welch-`: **Welchen Käse möchten Sie kaufen?**", "Ngài muốn mua loại phô mai nào?"),
        (94, ["ist", "Welche Tasche", "besser"], "Welche Tasche ist besser?",
         ["Welche Tasche ist besser?"], "`Welche Tasche` (Nom) + `ist` + `besser`: **Welche Tasche ist besser?**", "Chiếc túi xách nào tốt hơn?"),
        (95, ["möchte", "Welches Buch", "er", "lesen"], "Welches Buch möchte er lesen?",
         ["Welches Buch möchte er lesen?"], "Câu hỏi với `Welches Buch` (Akk): **Welches Buch möchte er lesen?**", "Anh ấy muốn đọc quyển sách nào?"),
        (96, ["hat", "einen braunen Hund", "Er", "gekauft"], "Er hat einen braunen Hund gekauft.",
         ["Er hat einen braunen Hund gekauft."], "Perfekt + cụm tính từ Akk: **Er hat einen braunen Hund gekauft.**", "Anh ấy đã mua một con chó màu nâu."),
        (97, ["kauft", "ein grünes Kleid", "Meine Schwester"], "Meine Schwester kauft ein grünes Kleid.",
         ["Meine Schwester kauft ein grünes Kleid."], "Cụm Akk giống trung `ein grünes Kleid`: **Meine Schwester kauft ein grünes Kleid.**", "Chị gái tôi mua một chiếc đầm màu xanh lá."),
        (98, ["suchen", "ein modernes Haus", "Wir", "im Stadtzentrum"], "Wir suchen ein modernes Haus im Stadtzentrum.",
         ["Wir suchen ein modernes Haus im Stadtzentrum."], "Cụm Akk `ein modernes Haus`: **Wir suchen ein modernes Haus im Stadtzentrum.**", "Chúng tôi tìm một ngôi nhà hiện đại ở trung tâm thành phố."),
    ]
    for qn, toks, ans, acc, exp, tr in order_defs:
        exs.append(_ex(qn, "sap_xep_cau", "Sắp xếp các từ/cụm từ sau thành câu hoàn chỉnh:", None, ans, exp, {
            "tokens": toks, "translation": tr, "audio_text": ans, "accepted_answers": acc,
        }))

    # 11. PHÂN LOẠI der / die / das (4 câu: 99-102)
    giong_defs = [
        (99, [("Rock", "der", "chân váy"), ("Bluse", "die", "áo sơ mi nữ"), ("Kleid", "das", "chiếc đầm"), ("Mantel", "der", "áo khoác dài")],
         "**der Rock**, **die Bluse**, **das Kleid**, **der Mantel**."),
        (100, [("Kühlschrank", "der", "tủ lạnh"), ("Tafel", "die", "cái bảng"), ("Mädchen", "das", "cô gái"), ("Käse", "der", "phô mai")],
         "**der Kühlschrank**, **die Tafel**, **das Mädchen** (đuôi `-chen` luôn `das`), **der Käse**."),
        (101, [("Hemd", "das", "áo sơ mi nam"), ("Jacke", "die", "áo khoác ngắn"), ("Pullover", "der", "áo len"), ("Tasche", "die", "túi xách")],
         "**das Hemd**, **die Jacke**, **der Pullover**, **die Tasche**."),
        (102, [("Gemüse", "das", "rau củ"), ("Weißkohl", "der", "bắp cải trắng"), ("Sprache", "die", "ngôn ngữ"), ("Museum", "das", "bảo tàng")],
         "**das Gemüse**, **der Weißkohl**, **die Sprache**, **das Museum**."),
    ]
    for qn, items_t, exp in giong_defs:
        items = [{"word": w, "article": art, "meaning_vi": m} for w, art, m in items_t]
        ans = "; ".join(f"{w} = {art}" for w, art, _ in items_t)
        words_lbl = " | ".join(w for w, _, _ in items_t)
        tr = "; ".join(f"{art} {w} = {m}" for w, art, m in items_t)
        exs.append(_ex(qn, "phan_loai_giong", f"Xếp 4 danh từ vào đúng mạo từ: {words_lbl}", None, ans, exp, {
            "items": items, "translation": tr, "accepted_answers": [ans],
        }))

    # 12. TÌM LỖI VÀ SỬA CÂU (10 câu: 103-112)
    err_defs = [
        (103, "Ich lese gern Bücher als Comics.", "Ich lese lieber Bücher als Comics.",
         "Có `als` phải dùng Komparativ **lieber** (không dùng `gern`). Câu đúng: **Ich lese lieber Bücher als Comics.**", "Tôi thích đọc sách hơn truyện tranh."),
        (104, "Mein Bruder ist größer wie ich.", "Mein Bruder ist größer als ich.",
         "So sánh hơn dùng **als**, không dùng `wie`. Câu đúng: **Mein Bruder ist größer als ich.**", "Anh trai tôi cao lớn hơn tôi."),
        (105, "Dieses Haus ist am größesten.", "Dieses Haus ist am größten.",
         "Ngoại lệ của `groß`: Superlativ là **am größten** (không thêm `e`). Câu đúng: **Dieses Haus ist am größten.**", "Ngôi nhà này là lớn nhất."),
        (106, "Er trinkt am gernsten Kamillentee.", "Er trinkt am liebsten Kamillentee.",
         "Superlativ bất quy tắc của `gern` là **am liebsten**. Câu đúng: **Er trinkt am liebsten Kamillentee.**", "Anh ấy thích uống trà hoa cúc nhất."),
        (107, "Welcher Film schaust du gern?", "Welchen Film schaust du gern?",
         "`der Film` (m) là tân ngữ Akkusativ của `schauen` → **Welchen**. Câu đúng: **Welchen Film schaust du gern?**", "Bạn thích xem bộ phim nào?"),
        (108, "Welchen Kühlschrank ist günstiger?", "Welcher Kühlschrank ist günstiger?",
         "`der Kühlschrank` là chủ ngữ Nominativ của `ist` → **Welcher**. Câu đúng: **Welcher Kühlschrank ist günstiger?**", "Chiếc tủ lạnh nào rẻ hơn?"),
        (109, "Welche Mädchen mag er in der Schule?", "Welches Mädchen mag er in der Schule?",
         "`das Mädchen` là giống trung (đuôi `-chen`) → **Welches**. Câu đúng: **Welches Mädchen mag er in der Schule?**", "Anh ấy thích cô gái nào ở trường?"),
        (110, "Ich möchte ein grün Kleid kaufen.", "Ich möchte ein grünes Kleid kaufen.",
         "Tính từ trước `das Kleid` (n) sau `ein` phải thêm `-es` → `ein grünes Kleid`. Câu đúng: **Ich möchte ein grünes Kleid kaufen.**", "Tôi muốn mua một chiếc đầm màu xanh lá."),
        (111, "Sie isst einen kleine Kuchen.", "Sie isst einen kleinen Kuchen.",
         "Giống đực Akkusativ sau `einen` phải thêm `-en` → `einen kleinen Kuchen`. Câu đúng: **Sie isst einen kleinen Kuchen.**", "Cô ấy ăn một chiếc bánh ngọt nhỏ."),
        (112, "Ich brauche keine neue Schuhe.", "Ich brauche keine neuen Schuhe.",
         "Số nhiều có mạo từ `keine` → tính từ thêm `-en` → `keine neuen Schuhe`. Câu đúng: **Ich brauche keine neuen Schuhe.**", "Tôi không cần những đôi giày mới."),
    ]
    for qn, wrong_s, right_s, exp, tr in err_defs:
        exs.append(_ex(qn, "tim_loi_sai", f"Câu sai: „{wrong_s}“ Hãy sửa lại.", None, right_s, exp, {
            "wrong_sentence": wrong_s, "translation": tr, "audio_text": right_s, "accepted_answers": [right_s, right_s.rstrip(".?")],
        }))

    # 13. ĐỌC HIỂU ĐÚNG / SAI (6 câu: 113-118)
    pass_a = "Sofia und ihr Bruder Ben kaufen heute Kleidung ein. Sofia kauft ein rotes Kleid und eine weiße Bluse. Ben sucht einen warmen Mantel. Im Geschäft gibt es einen grauen Mantel für achtzig Euro und einen blauen Mantel für hundert Euro. Ben findet den blauen Mantel schöner, aber der graue Mantel ist günstiger. Am Ende nimmt Ben den grauen Mantel."
    pass_a_vi = "Hôm nay Sofia và anh trai Ben đi mua quần áo. Sofia mua một chiếc đầm đỏ và một chiếc áo sơ mi nữ màu trắng. Ben tìm một chiếc áo khoác dài ấm áp. Trong cửa hàng có một chiếc áo khoác màu xám giá tám mươi euro và một chiếc màu xanh dương giá một trăm euro. Ben thấy chiếc màu xanh dương đẹp hơn, nhưng chiếc màu xám rẻ hơn. Cuối cùng Ben lấy chiếc áo khoác màu xám."

    pass_b = "In unserer Sprachschule lernen wir Deutsch, Englisch und Französisch. Nam spricht sehr gut Englisch, aber er spricht noch besser Deutsch. In der Pause trinkt er gern Tee, am liebsten Kamillentee. Seine Freundin Hoa isst viel Obst, am meisten Äpfel. Sie liest lieber Bücher als Comics."
    pass_b_vi = "Ở trường ngoại ngữ của chúng tôi, chúng tôi học tiếng Đức, tiếng Anh và tiếng Pháp. Nam nói tiếng Anh rất giỏi, nhưng cậu ấy nói tiếng Đức còn giỏi hơn nữa. Giờ giải lao cậu ấy thích uống trà, thích nhất là trà hoa cúc. Bạn gái Hoa của cậu ấy ăn nhiều trái cây, nhiều nhất là táo. Cô ấy thích đọc sách hơn truyện tranh."

    ds_defs = [
        (113, pass_a, pass_a_vi, "Sofia kauft ein grünes Kleid.", "Falsch",
         "**Falsch** — đoạn văn nói Sofia mua `ein rotes Kleid` (một chiếc đầm màu đỏ).", "Sofia mua một chiếc đầm màu xanh lá."),
        (114, pass_a, pass_a_vi, "Der graue Mantel ist günstiger als der blaue Mantel.", "Richtig",
         "**Richtig** — áo màu xám giá 80 Euro, áo màu xanh dương giá 100 Euro (`der graue Mantel ist günstiger`).", "Chiếc áo khoác màu xám rẻ hơn chiếc màu xanh dương."),
        (115, pass_a, pass_a_vi, "Ben kauft am Ende den blauen Mantel.", "Falsch",
         "**Falsch** — câu cuối viết `Am Ende nimmt Ben den grauen Mantel` (Ben lấy chiếc màu xám).", "Cuối cùng Ben mua chiếc áo khoác màu xanh dương."),
        (116, pass_b, pass_b_vi, "Nam spricht besser Englisch als Deutsch.", "Falsch",
         "**Falsch** — đoạn văn viết `er spricht noch besser Deutsch` (Nam nói tiếng Đức giỏi hơn).", "Nam nói tiếng Anh giỏi hơn tiếng Đức."),
        (117, pass_b, pass_b_vi, "Nam trinkt am liebsten Kamillentee.", "Richtig",
         "**Richtig** — trùng khớp với câu `trinkt er gern Tee, am liebsten Kamillentee`.", "Nam thích uống trà hoa cúc nhất."),
        (118, pass_b, pass_b_vi, "Hoa liest lieber Comics als Bücher.", "Falsch",
         "**Falsch** — đoạn văn viết `Sie liest lieber Bücher als Comics` (cô ấy thích đọc sách hơn truyện tranh).", "Hoa thích đọc truyện tranh hơn sách."),
    ]
    for qn, rt, r_vi, stmt, ans, exp, tr in ds_defs:
        exs.append(_ex(qn, "dung_sai", f"Đọc đoạn văn và chọn Richtig hoặc Falsch cho mệnh đề: „{stmt}“", ["Richtig", "Falsch"], ans, exp, {
            "reading_text": rt, "reading_translation": r_vi, "translation": tr, "audio_text": rt, "accepted_answers": [ans],
        }))

    # 14. SẮP XẾP HỘI THOẠI (4 câu: 119-122)
    ht_defs = [
        (119, "Sắp xếp các lượt lời thành hội thoại đúng (Tình huống: mua tủ lạnh):",
         [
             {"speaker": "A", "de": "Welchen Kühlschrank findest du besser? Diesen oder diesen?", "vi": "Bạn thấy chiếc tủ lạnh nào tốt hơn? Chiếc này hay chiếc này?", "speak": "Welchen Kühlschrank findest du besser? Diesen oder diesen?"},
             {"speaker": "B", "de": "Ich finde diesen moderner. Aber welcher ist günstiger?", "vi": "Mình thấy chiếc này hiện đại hơn. Nhưng chiếc nào rẻ hơn?", "speak": "Ich finde diesen moderner. Aber welcher ist günstiger?"},
             {"speaker": "A", "de": "Dieser weiße hier ist am günstigsten.", "vi": "Chiếc màu trắng này ở đây là rẻ nhất.", "speak": "Dieser weiße hier ist am günstigsten."},
             {"speaker": "B", "de": "Super! Dann kaufen wir diesen.", "vi": "Tuyệt! Vậy chúng ta mua chiếc này.", "speak": "Super! Dann kaufen wir diesen."},
         ],
         "Hỏi ý kiến (`Welchen…`) → so sánh (`moderner`, `welcher ist günstiger`) → trả lời (`am günstigsten`) → chốt mua (`diesen`). Thứ tự: **1 → 2 → 3 → 4**."),
        (120, "Sắp xếp các lượt lời thành hội thoại đúng (Tình huống: chọn đầm ở cửa hàng):",
         [
             {"speaker": "Verkäuferin", "de": "Guten Tag! Was suchen Sie?", "vi": "Chào chị! Chị đang tìm gì ạ?", "speak": "Guten Tag! Was suchen Sie?"},
             {"speaker": "Kundin", "de": "Ich möchte ein grünes Kleid kaufen.", "vi": "Tôi muốn mua một chiếc đầm màu xanh lá.", "speak": "Ich möchte ein grünes Kleid kaufen."},
             {"speaker": "Verkäuferin", "de": "Welches Kleid gefällt Ihnen besser? Dieses oder dieses?", "vi": "Chị thích chiếc đầm nào hơn? Chiếc này hay chiếc này?", "speak": "Welches Kleid gefällt Ihnen besser? Dieses oder dieses?"},
             {"speaker": "Kundin", "de": "Ich nehme dieses. Es ist am schönsten.", "vi": "Tôi lấy chiếc này. Nó đẹp nhất.", "speak": "Ich nehme dieses. Es ist am schönsten."},
         ],
         "Hỏi nhu cầu → nêu sản phẩm (`ein grünes Kleid`) → đưa lựa chọn (`Welches…`) → chốt lấy (`dieses`, `am schönsten`). Thứ tự: **1 → 2 → 3 → 4**."),
        (121, "Sắp xếp các lượt lời thành hội thoại đúng (Tình huống: hỏi về sở thích ăn uống):",
         [
             {"speaker": "A", "de": "Isst du gern Obst?", "vi": "Bạn có thích ăn trái cây không?", "speak": "Isst du gern Obst?"},
             {"speaker": "B", "de": "Ja, ich esse viel Obst, am meisten Äpfel.", "vi": "Có, mình ăn nhiều trái cây, nhiều nhất là táo.", "speak": "Ja, ich esse viel Obst, am meisten Äpfel."},
             {"speaker": "A", "de": "Und was trinkst du am liebsten?", "vi": "Và bạn thích uống gì nhất?", "speak": "Und was trinkst du am liebsten?"},
             {"speaker": "B", "de": "Ich trinke gern Tee, aber lieber trinke ich Saft.", "vi": "Mình thích uống trà, nhưng mình thích uống nước ép hơn.", "speak": "Ich trinke gern Tee, aber lieber trinke ich Saft."},
         ],
         "Hỏi ăn → trả lời (`viel`, `am meisten`) → hỏi uống (`am liebsten`) → trả lời (`gern`, `lieber`). Thứ tự: **1 → 2 → 3 → 4**."),
        (122, "Sắp xếp các lượt lời thành hội thoại đúng (Tình huống: hỏi về phim và sách):",
         [
             {"speaker": "A", "de": "Welchen Film schaust du heute Abend?", "vi": "Tối nay bạn xem bộ phim nào?", "speak": "Welchen Film schaust du heute Abend?"},
             {"speaker": "B", "de": "Ich schaue keinen Film. Ich lese lieber ein spannendes Buch.", "vi": "Mình không xem phim. Mình thích đọc một quyển sách hấp dẫn hơn.", "speak": "Ich schaue keinen Film. Ich lese lieber ein spannendes Buch."},
             {"speaker": "A", "de": "Welches Buch liest du gerade?", "vi": "Bạn đang đọc quyển sách nào vậy?", "speak": "Welches Buch liest du gerade?"},
             {"speaker": "B", "de": "Ich lese diesen neuen Krimi. Er ist sehr gut!", "vi": "Mình đọc quyển truyện trinh thám mới này. Nó rất hay!", "speak": "Ich lese diesen neuen Krimi. Er ist sehr gut!"},
         ],
         "Hỏi phim → từ chối và nêu sở thích đọc sách (`lieber`) → hỏi sách nào (`Welches Buch`) → trả lời (`diesen neuen Krimi`). Thứ tự: **1 → 2 → 3 → 4**."),
    ]
    for qn, prm, lines, exp in ht_defs:
        tr = " / ".join(l["vi"] for l in lines)
        aud = " ".join(l["speak"] for l in lines)
        exs.append(_ex(qn, "hoi_thoai_sap_xep", prm, None, "1 → 2 → 3 → 4", exp, {
            "lines": lines, "translation": tr, "audio_text": aud, "accepted_answers": ["1 → 2 → 3 → 4"],
        }))

    # 15. PHÂN LOẠI NOMINATIV / AKKUSATIV VỚI welch- / dies- (6 câu: 123-128)
    case_defs = [
        (123, "Xác định cụm `welch- / dies-` in đậm là Nominativ hay Akkusativ (`Rock / diesen / Dieser`):",
         [
             ("Welcher Rock ist am schönsten?", "Welcher Rock", "Nominativ", "Chủ ngữ của `ist` → **Nominativ**.", "Chân váy nào đẹp nhất?"),
             ("Welchen Rock kaufst du?", "Welchen Rock", "Akkusativ", "Tân ngữ của `kaufst` → **Akkusativ**.", "Bạn mua chân váy nào?"),
             ("Ich nehme diesen.", "diesen", "Akkusativ", "Tân ngữ của `nehme` → **Akkusativ**.", "Tôi lấy chiếc này."),
             ("Dieser kostet dreißig Euro.", "Dieser", "Nominativ", "Chủ ngữ của `kostet` → **Nominativ**.", "Chiếc này giá 30 euro."),
         ],
         "a) Chủ ngữ của `ist` → **Nominativ**; b) Tân ngữ của `kaufst` → **Akkusativ**; c) Tân ngữ của `nehme` → **Akkusativ**; d) Chủ ngữ của `kostet` → **Nominativ**. Đáp án: **a) Nominativ; b) Akkusativ; c) Akkusativ; d) Nominativ**."),
        (124, "Xác định cụm `welch- / dies-` in đậm là Nominativ hay Akkusativ (`Tafel / Wohnung / Tasche`):",
         [
             ("Welche Tafel ist kaputt?", "Welche Tafel", "Nominativ", "Chủ ngữ của `ist` → **Nominativ**.", "Cái bảng nào hỏng?"),
             ("Welche Wohnung möchten Sie mieten?", "Welche Wohnung", "Akkusativ", "Tân ngữ của `mieten` → **Akkusativ**.", "Ngài muốn thuê căn hộ nào?"),
             ("Diese Tasche ist sehr teuer.", "Diese Tasche", "Nominativ", "Chủ ngữ của `ist` → **Nominativ**.", "Chiếc túi này rất đắt."),
             ("Anna kauft diese Tasche.", "diese Tasche", "Akkusativ", "Tân ngữ của `kauft` → **Akkusativ**.", "Anna mua chiếc túi này."),
         ],
         "a) Chủ ngữ của `ist` → **Nominativ**; b) Tân ngữ của `mieten` → **Akkusativ**; c) Chủ ngữ của `ist` → **Nominativ**; d) Tân ngữ của `kauft` → **Akkusativ**. Đáp án: **a) Nominativ; b) Akkusativ; c) Nominativ; d) Akkusativ**."),
        (125, "Xác định cụm `welch- / dies-` in đậm là Nominativ hay Akkusativ (`Buch / Mädchen`):",
         [
             ("Welches Buch möchte er lesen?", "Welches Buch", "Akkusativ", "Tân ngữ của `lesen` → **Akkusativ**.", "Anh ấy muốn đọc quyển sách nào?"),
             ("Dieses Buch ist interessant.", "Dieses Buch", "Nominativ", "Chủ ngữ của `ist` → **Nominativ**.", "Quyển sách này thú vị."),
             ("Welches Mädchen lernt am besten?", "Welches Mädchen", "Nominativ", "Chủ ngữ của `lernt` → **Nominativ**.", "Cô gái nào học giỏi nhất?"),
             ("Er mag dieses Mädchen.", "dieses Mädchen", "Akkusativ", "Tân ngữ của `mag` → **Akkusativ**.", "Anh ấy thích cô gái này."),
         ],
         "a) Tân ngữ của `lesen` → **Akkusativ**; b) Chủ ngữ của `ist` → **Nominativ**; c) Chủ ngữ của `lernt` → **Nominativ**; d) Tân ngữ của `mag` → **Akkusativ**. Đáp án: **a) Akkusativ; b) Nominativ; c) Nominativ; d) Akkusativ**."),
        (126, "Xác định cụm `welch- / dies-` in đậm là Nominativ hay Akkusativ (`Käse / Sprachen / Schuhe`):",
         [
             ("Welchen Käse möchten Sie kaufen?", "Welchen Käse", "Akkusativ", "Tân ngữ của `kaufen` → **Akkusativ**.", "Ngài muốn mua phô mai nào?"),
             ("Dieser Käse schmeckt am besten.", "Dieser Käse", "Nominativ", "Chủ ngữ của `schmeckt` → **Nominativ**.", "Loại phô mai này ngon nhất."),
             ("Welche Sprachen sprichst du?", "Welche Sprachen", "Akkusativ", "Tân ngữ của `sprichst` → **Akkusativ**.", "Bạn nói những ngôn ngữ nào?"),
             ("Diese Schuhe sind zu klein.", "Diese Schuhe", "Nominativ", "Chủ ngữ của `sind` → **Nominativ**.", "Những đôi giày này quá nhỏ."),
         ],
         "a) Tân ngữ của `kaufen` → **Akkusativ**; b) Chủ ngữ của `schmeckt` → **Nominativ**; c) Tân ngữ của `sprichst` → **Akkusativ**; d) Chủ ngữ của `sind` → **Nominativ**. Đáp án: **a) Akkusativ; b) Nominativ; c) Akkusativ; d) Nominativ**."),
        (127, "Xác định cụm `welch- / dies-` in đậm là Nominativ hay Akkusativ (`Pullover / Film`):",
         [
             ("Welcher Pullover gefällt dir?", "Welcher Pullover", "Nominativ", "Chủ ngữ của `gefällt` → **Nominativ**.", "Chiếc áo len nào làm bạn hài lòng?"),
             ("Ich finde diesen Pullover toll.", "diesen Pullover", "Akkusativ", "Tân ngữ của `finde` → **Akkusativ**.", "Tôi thấy chiếc áo len này tuyệt."),
             ("Welchen Film schaust du gern?", "Welchen Film", "Akkusativ", "Tân ngữ của `schaust` → **Akkusativ**.", "Bạn thích xem bộ phim nào?"),
             ("Dieser Film ist am spannendsten.", "Dieser Film", "Nominativ", "Chủ ngữ của `ist` → **Nominativ**.", "Bộ phim này hấp dẫn nhất."),
         ],
         "a) Chủ ngữ của `gefällt` → **Nominativ**; b) Tân ngữ của `finde` → **Akkusativ**; c) Tân ngữ của `schaust` → **Akkusativ**; d) Chủ ngữ của `ist` → **Nominativ**. Đáp án: **a) Nominativ; b) Akkusativ; c) Akkusativ; d) Nominativ**."),
        (128, "Xác định cụm `welch- / dies-` in đậm là Nominativ hay Akkusativ (`Museum / Mantel`):",
         [
             ("Wir besuchen dieses Museum.", "dieses Museum", "Akkusativ", "Tân ngữ của `besuchen` → **Akkusativ**.", "Chúng tôi tham quan bảo tàng này."),
             ("Dieses Museum ist sehr alt.", "Dieses Museum", "Nominativ", "Chủ ngữ của `ist` → **Nominativ**.", "Bảo tàng này rất cổ."),
             ("Welchen Mantel trägt dein Vater?", "Welchen Mantel", "Akkusativ", "Tân ngữ của `trägt` → **Akkusativ**.", "Bố bạn mặc chiếc áo khoác dài nào?"),
             ("Welcher Mantel ist wärmer?", "Welcher Mantel", "Nominativ", "Chủ ngữ của `ist` → **Nominativ**.", "Chiếc áo khoác dài nào ấm hơn?"),
         ],
         "a) Tân ngữ của `besuchen` → **Akkusativ**; b) Chủ ngữ của `ist` → **Nominativ**; c) Tân ngữ của `trägt` → **Akkusativ**; d) Chủ ngữ của `ist` → **Nominativ**. Đáp án: **a) Akkusativ; b) Nominativ; c) Akkusativ; d) Nominativ**."),
    ]
    for qn, prm, rows_t, exp in case_defs:
        items = [{"sentence": s, "target_phrase": tp, "case": c, "reason_vi": rv, "translation_vi": tv} for s, tp, c, rv, tv in rows_t]
        ans = "; ".join(f"{'abcd'[i]}) {rows_t[i][2]}" for i in range(4))
        plain = ", ".join(rows_t[i][2] for i in range(4))
        tr = "; ".join(rows_t[i][4] for i in range(4))
        exs.append(_ex(qn, "phan_loai_cach_chi_dinh", prm, None, ans, exp, {
            "items": items, "translation": tr, "accepted_answers": [ans, plain],
        }))

    # 16. ĐIỀN 2 BẬC KOMPARATIV & SUPERLATIV (8 câu: 129-136)
    deg_defs = [
        (129, "viel", "nhiều", "mehr", "am meisten", "nhiều → nhiều hơn → nhiều nhất.", "Bất quy tắc: `viel` → **mehr** → **am meisten**."),
        (130, "gut", "tốt, giỏi", "besser", "am besten", "tốt/giỏi → tốt/giỏi hơn → tốt/giỏi nhất.", "Bất quy tắc: `gut` → **besser** → **am besten**."),
        (131, "gern", "thích", "lieber", "am liebsten", "thích → thích hơn → thích nhất.", "Bất quy tắc: `gern` → **lieber** → **am liebsten**."),
        (132, "groß", "to, lớn", "größer", "am größten", "to/lớn → to/lớn hơn → to/lớn nhất.", "Umlaut `o → ö`, ngoại lệ Superlativ không thêm `e`: **größer** → **am größten**."),
        (133, "kalt", "lạnh", "kälter", "am kältesten", "lạnh → lạnh hơn → lạnh nhất.", "Umlaut `a → ä`, tận cùng `-t` nên Superlativ thêm `-esten`: **kälter** → **am kältesten**."),
        (134, "teuer", "đắt", "teurer", "am teuersten", "đắt → đắt hơn → đắt nhất.", "Komparativ rơi `e` (**teurer**), Superlativ giữ nguyên `teuer` (**am teuersten**)."),
        (135, "hoch", "cao", "höher", "am höchsten", "cao → cao hơn → cao nhất.", "Komparativ bỏ `c` (**höher**), Superlativ giữ `ch` (**am höchsten**)."),
        (136, "dunkel", "tối", "dunkler", "am dunkelsten", "tối → tối hơn → tối nhất.", "Komparativ rơi `e` trước `l` (**dunkler**), Superlativ là **am dunkelsten**."),
    ]
    for qn, pos, m_vi, komp, sup, tr, exp in deg_defs:
        ans = f"{komp} / {sup}"
        exs.append(_ex(qn, "chia_bac_so_sanh", f"Cho Positiv: **{pos}** ({m_vi}). Điền `[1] Komparativ` và `[2] Superlativ (có am)`.", None, ans, exp, {
            "positiv": pos, "meaning_vi": m_vi, "komparativ_accepted": [komp], "superlativ_accepted": [sup],
            "translation": tr, "audio_text": f"{pos}, {komp}, {sup}", "accepted_answers": [ans, f"{komp}/{sup}"],
        }))

    # 17. NHÌN THẺ TRỰC QUAN SVG CHỌN CỤM ĐÚNG (6 câu: 137-142)
    svg_defs = [
        (137, "svg_137_kleid", "Hình SVG: 1 chiếc đầm màu xanh lá (`das Kleid`, `grün`). Chọn câu đúng:",
         ["Ich kaufe einen grünen Kleid.", "Ich kaufe ein grünes Kleid.", "Ich kaufe eine grüne Kleid.", "Ich kaufe ein grün Kleid."],
         "Ich kaufe ein grünes Kleid.", "Tôi mua một chiếc đầm màu xanh lá.",
         "`das Kleid` (n) sau `ein` ở Akkusativ → **Ich kaufe ein grünes Kleid.**"),
        (138, "svg_138_rock", "Hình SVG: 1 chiếc chân váy màu đỏ (`der Rock`, `rot`). Chọn câu đúng:",
         ["Sie trägt einen roten Rock.", "Sie trägt ein rotes Rock.", "Sie trägt eine rote Rock.", "Sie trägt einen rote Rock."],
         "Sie trägt einen roten Rock.", "Cô ấy mặc một chiếc chân váy màu đỏ.",
         "`der Rock` (m) sau `einen` ở Akkusativ → **Sie trägt einen roten Rock.**"),
        (139, "svg_139_schuhe", "Hình SVG: 2 đôi giày màu nâu (`die Schuhe`, `braun`, không mạo từ). Chọn câu đúng:",
         ["Er kauft braunen Schuhe.", "Er kauft braunes Schuhe.", "Er kauft braune Schuhe.", "Er kauft brauner Schuhe."],
         "Er kauft braune Schuhe.", "Anh ấy mua những đôi giày màu nâu.",
         "Số nhiều không mạo từ ở Akkusativ thêm `-e` → **Er kauft braune Schuhe.**"),
        (140, "svg_140_taschen", "Hình SVG: 3 chiếc túi xách có nhãn giá — Túi A: `30 €`, Túi B: `50 €`, Túi C: `80 €`. Chọn câu đúng:",
         ["Tasche C ist am billigsten.", "Tasche A ist am teuersten.", "Tasche C ist am teuersten.", "Tasche B ist teurer als Tasche C."],
         "Tasche C ist am teuersten.", "Chiếc túi C là đắt nhất.",
         "80 € là giá cao nhất trong 3 túi → **Tasche C ist am teuersten.**"),
        (141, "svg_141_kuehlschrank", "Hình SVG: Bàn tay chỉ vào 1 chiếc tủ lạnh (`der Kühlschrank`) trong cửa hàng. Chọn câu đúng:",
         ["Ich nehme dieser.", "Ich nehme diese.", "Ich nehme dieses.", "Ich nehme diesen."],
         "Ich nehme diesen.", "Tôi lấy chiếc này.",
         "`der Kühlschrank` (m) là tân ngữ Akkusativ của `nehmen` → **Ich nehme diesen.**"),
        (142, "svg_142_zimmer", "Hình SVG: 3 căn phòng có diện tích — Phòng A: `12 m²`, Phòng B: `18 m²`, Phòng C: `25 m²`. Chọn câu đúng:",
         ["Zimmer C ist am größten.", "Zimmer A ist größer als Zimmer B.", "Zimmer C ist am größesten.", "Zimmer B ist am kleinsten."],
         "Zimmer C ist am größten.", "Phòng C là rộng nhất.",
         "25 m² là lớn nhất; Superlativ của `groß` là `am größten` → **Zimmer C ist am größten.**"),
    ]
    for qn, spec_id, prm, opts, ans, tr, exp in svg_defs:
        exs.append(_ex(qn, "nhin_hinh_chon_cum_akk", prm, opts, ans, exp, {
            "svg_spec": spec_id, "translation": tr, "audio_text": ans, "accepted_answers": [ans],
        }))

    # 18. VIẾT LẠI / CHUYỂN ĐỔI CÂU TỔNG HỢP (8 câu: 143-150)
    rewrite_defs = [
        (143, "Ich trinke gern Kaffee, aber Tee mag ich noch mehr.", "Dùng lieber … als: Ich trinke …",
         "Viết lại câu so sánh hơn: „Ich trinke gern Kaffee, aber Tee mag ich noch mehr.“ → Dùng `lieber … als`: „Ich trinke …“",
         "Ich trinke lieber Tee als Kaffee.", ["Ich trinke lieber Tee als Kaffee.", "Ich trinke lieber Tee als Kaffee"],
         "Tôi thích uống trà hơn cà phê.", "Thích trà hơn cà phê dùng `lieber … als` → **Ich trinke lieber Tee als Kaffee.**"),
        (144, "Max lernt gut. Leo lernt besser. Anna lernt …", "Dùng Superlativ (Anna giỏi nhất)",
         "Viết lại câu dùng Superlativ: „Max lernt gut. Leo lernt besser. Anna lernt …“ (Anna giỏi nhất)",
         "Anna lernt am besten.", ["Anna lernt am besten.", "Anna lernt am besten"],
         "Anna học giỏi nhất.", "Superlativ của `gut` là `am besten` → **Anna lernt am besten.**"),
        (145, "Ich kaufe diesen blauen Pullover.", "Hỏi Bạn mua chiếc áo len nào? (du)",
         "Chuyển sang câu hỏi dùng `welch-`: „Ich kaufe diesen blauen Pullover.“ → Hỏi „Bạn mua chiếc áo len nào?“ (bạn = du)",
         "Welchen Pullover kaufst du?", ["Welchen Pullover kaufst du?", "Welchen Pullover kaufst du"],
         "Bạn mua chiếc áo len nào?", "`der Pullover` (m) ở Akkusativ → **Welchen Pullover kaufst du?**"),
        (146, "Diese Wohnung ist sehr modern.", "Hỏi Căn hộ nào rất hiện đại?",
         "Chuyển sang câu hỏi dùng `welch-`: „Diese Wohnung ist sehr modern.“ → Hỏi „Căn hộ nào rất hiện đại?“",
         "Welche Wohnung ist sehr modern?", ["Welche Wohnung ist sehr modern?", "Welche Wohnung ist sehr modern"],
         "Căn hộ nào rất hiện đại?", "`die Wohnung` (f) ở Nominativ → **Welche Wohnung ist sehr modern?**"),
        (147, "Das Museum ist alt. Ich besuche ein Museum.", "Ghép tính từ alt vào trước Museum",
         "Ghép tính từ `alt` vào trước danh từ: „Das Museum ist alt. Ich besuche ein Museum.“ → „Ich besuche …“",
         "Ich besuche ein altes Museum.", ["Ich besuche ein altes Museum.", "Ich besuche ein altes Museum"],
         "Tôi tham quan một bảo tàng cổ.", "`das Museum` (n) sau `ein` ở Akkusativ → **Ich besuche ein altes Museum.**"),
        (148, "Der Kuchen ist klein. Sie isst einen Kuchen.", "Ghép tính từ klein vào trước Kuchen",
         "Ghép tính từ `klein` vào trước danh từ: „Der Kuchen ist klein. Sie isst einen Kuchen.“ → „Sie isst …“",
         "Sie isst einen kleinen Kuchen.", ["Sie isst einen kleinen Kuchen.", "Sie isst einen kleinen Kuchen"],
         "Cô ấy ăn một chiếc bánh ngọt nhỏ.", "`der Kuchen` (m) sau `einen` ở Akkusativ → **Sie isst einen kleinen Kuchen.**"),
        (149, "Die Bluse ist blau. Anna trägt eine Bluse.", "Ghép tính từ blau vào trước Bluse",
         "Ghép tính từ `blau` vào trước danh từ: „Die Bluse ist blau. Anna trägt eine Bluse.“ → „Anna trägt …“",
         "Anna trägt eine blaue Bluse.", ["Anna trägt eine blaue Bluse.", "Anna trägt eine blaue Bluse"],
         "Anna mặc một chiếc áo sơ mi nữ màu xanh dương.", "`die Bluse` (f) sau `eine` ở Akkusativ → **Anna trägt eine blaue Bluse.**"),
        (150, "Welchen Schal möchten Sie kaufen?", "Trả lời ngắn dùng dies- đứng độc lập (nehmen)",
         "Trả lời ngắn dùng đại từ chỉ định `dies-` đứng độc lập: „Welchen Schal möchten Sie kaufen?“ → „Tôi lấy chiếc này.“ (`nehmen`)",
         "Ich nehme diesen.", ["Ich nehme diesen.", "Ich nehme diesen"],
         "Tôi lấy chiếc này.", "Thay cho `der Schal` (m) ở Akkusativ → **Ich nehme diesen.**"),
    ]
    for qn, src, instr, prm, ans, acc, tr, exp in rewrite_defs:
        exs.append(_ex(qn, "viet_lai_cau_tong_hop", prm, None, ans, exp, {
            "source_sentence": src, "instruction_vi": instr, "translation": tr, "audio_text": ans, "accepted_answers": acc,
        }))

    return exs


def seed_lesson_17():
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
    lesson_title = "Bài 17: Ôn tập A1 — Komparativ & Superlativ, Demonstrativ- & Fragepronomen (dies- / welch-) & Adjektive im Akkusativ"
    grammar_html = build_grammar_html()

    # Kiểm tra Bài 17 đã tồn tại chưa theo tiêu đề (tránh đụng Bài 1-16)
    cursor.execute(
        "SELECT id, title FROM lessons WHERE level_id = ? AND title LIKE '%Bài 17%' ORDER BY id LIMIT 1;",
        (a1_id,),
    )
    existing_b17 = cursor.fetchone()
    if existing_b17:
        lesson_id = existing_b17["id"]
        cursor.execute(
            "UPDATE lessons SET level_id = ?, title = ?, grammar_content = ? WHERE id = ?;",
            (a1_id, lesson_title, grammar_html, lesson_id),
        )
    else:
        cursor.execute("SELECT COALESCE(MAX(id), 30) + 1 AS next_id FROM lessons;")
        next_id_row = cursor.fetchone()
        lesson_id = max(31, int(next_id_row["next_id"]))
        cursor.execute(
            "INSERT INTO lessons (id, level_id, title, grammar_content) VALUES (?, ?, ?, ?);",
            (lesson_id, a1_id, lesson_title, grammar_html),
        )

    # Chỉ xóa dữ liệu của Bài 17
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
    seed_lesson_17()
