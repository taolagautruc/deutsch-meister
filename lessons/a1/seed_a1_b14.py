# -*- coding: utf-8 -*-
"""
Seed file Bài 14 (A1): "Ôn tập A1 — Akkusativ, Possessivartikel, Trennbare Verben, Präteritum (haben/sein) & Uhrzeit"
Vị trí A1: lesson_id = 28 (sau Bài 13)
- 8 Học phần Lý thuyết đầy đủ + 6 Sơ đồ SVG tương tác (V1–V6 trong static/js/on_tap_a1_svg.js)
- 50 Thẻ danh từ (25 Chủ đề A + 25 Chủ đề B)
- 150 Bài tập độc nhất thuộc đúng 18 dạng (gồm 4 dạng mới: phan_loai_cach, viet_lai_dong_tu_tach, dong_ho_chon_gio, viet_gio_bang_chu)
"""

import html
import json
import os
import sys

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from database import get_connection


def _spk(tts_text, label=None):
    """Tạo nút loa phát âm chuẩn de-DE (không chứa chữ số, không chứa ký hiệu thừa)."""
    safe_tts = html.escape(tts_text, quote=True).replace("'", "&#39;")
    disp = f" {html.escape(label)}" if label else ""
    return (
        f'<button type="button" onclick="speakGerman(\'{safe_tts}\')" '
        f'title="Nghe phát âm tiếng Đức" '
        f'class="inline-flex items-center gap-1 px-2 py-0.5 rounded-lg bg-blue-50 hover:bg-blue-100 '
        f'text-blue-700 border border-blue-200 text-xs font-bold cursor-pointer align-middle transition">'
        f'🔊{disp}</button>'
    )


def _de_ex(de_text, tts_text=None):
    """Hiển thị ví dụ tiếng Đức kèm ngoặc kép chuẩn & nút loa, không bọc monospace hẹp."""
    t = tts_text if tts_text is not None else de_text
    return f'<span class="font-bold text-slate-900">„{de_text}“</span> {_spk(t)}'


def _star_badge():
    return '<span class="ml-2 inline-flex items-center px-2 py-0.5 rounded-full bg-amber-100 text-amber-800 border border-amber-300 text-[11px] font-extrabold">⭐ Mở rộng</span>'


def _tbl(headers, rows):
    ths = "".join(
        f'<th class="px-3 py-2 text-left text-xs font-extrabold uppercase tracking-wide text-indigo-900 bg-indigo-50 border-b border-indigo-200">{h}</th>'
        for h in headers
    )
    trs = []
    for idx, r in enumerate(rows):
        bg = "bg-white" if idx % 2 == 0 else "bg-slate-50/70"
        tds = "".join(f'<td class="px-3 py-2 border-b border-slate-100 text-xs sm:text-sm align-top">{c}</td>' for c in r)
        trs.append(f'<tr class="{bg}">{tds}</tr>')
    return (
        '<div class="overflow-x-auto rounded-2xl border border-slate-200 shadow-xs my-3">'
        f'<table class="w-full border-collapse text-slate-700"><thead><tr>{ths}</tr></thead>'
        f'<tbody>{"".join(trs)}</tbody></table></div>'
    )


def _err_tbl(rows):
    formatted = [
        [
            f'<span class="font-bold text-slate-500">{n}</span>',
            f'<span class="text-rose-700 line-through">{sai}</span>',
            f'<span class="text-emerald-700 font-bold">{dung}</span> {_spk(tts)}',
            lydo,
        ]
        for (n, sai, dung, tts, lydo) in rows
    ]
    return _tbl(["#", "Sai ❌", "Đúng ✅", "Lý do"], formatted)


def build_grammar_html():
    # Học phần 1
    hp1 = f"""
    <section class="p-5 sm:p-7 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-5">
        <div class="flex items-center gap-3 border-b border-slate-100 pb-3">
            <span class="w-9 h-9 rounded-2xl bg-indigo-600 text-white font-black flex items-center justify-center shrink-0">1</span>
            <h2 class="text-xl font-black text-indigo-950">HỌC PHẦN 1: AKKUSATIV (CÁCH 4) — TÂN NGỮ TRỰC TIẾP</h2>
        </div>

        <div class="space-y-2">
            <h3 class="text-base font-extrabold text-indigo-900">1.1. Akkusativ là gì?</h3>
            <ul class="list-disc pl-5 space-y-1 text-sm">
                <li><b>Akkusativ (C4)</b> là cách của <b>tân ngữ trực tiếp</b> — người hoặc vật chịu tác động trực tiếp của động từ. Câu hỏi: <b>Wen?</b> (ai?) / <b>Was?</b> (cái gì?).</li>
                <li><b>Nominativ (C1)</b> là cách của <b>chủ ngữ</b> — người/vật thực hiện hành động. Câu hỏi: <b>Wer?</b> / <b>Was?</b>.</li>
                <li><b>Cách tìm nhanh:</b> Tìm động từ → hỏi <i>„Wer/Was + động từ?“</i> → ra chủ ngữ (Nominativ); hỏi <i>„Wen/Was + chủ ngữ + động từ?“</i> → ra tân ngữ (Akkusativ).</li>
            </ul>
            {_tbl(
                ["Câu (🔊)", "Chủ ngữ (Nom)", "Tân ngữ (Akk)", "Dịch"],
                [
                    [_de_ex("Ich lese <b>ein Buch</b>.", "Ich lese ein Buch."), "<b>Ich</b>", "ein Buch (das Buch, n)", "Tôi đọc một quyển sách."],
                    [_de_ex("Wir sehen <b>einen Film</b>.", "Wir sehen einen Film."), "<b>Wir</b>", "einen Film (der Film, m)", "Chúng tôi xem một bộ phim."],
                    [_de_ex("Er kauft <b>ein Haus</b>.", "Er kauft ein Haus."), "<b>Er</b>", "ein Haus (das Haus, n)", "Anh ấy mua một ngôi nhà."],
                    [_de_ex("Sie schreibt <b>einen Brief</b>.", "Sie schreibt einen Brief."), "<b>Sie</b>", "einen Brief (der Brief, m)", "Cô ấy viết một bức thư."],
                    [_de_ex("Du brauchst <b>einen Regenschirm</b>.", "Du brauchst einen Regenschirm."), "<b>Du</b>", "einen Regenschirm (der Regenschirm, m)", "Bạn cần một cái ô."],
                ],
            )}
        </div>

        <div class="space-y-2">
            <h3 class="text-base font-extrabold text-indigo-900">1.2. Bảng mạo từ Nominativ ↔ Akkusativ</h3>
            {_tbl(
                ["Giống / số", "Xác định Nom", "Xác định <b>Akk</b>", "Bất định Nom", "Bất định <b>Akk</b>", "Phủ định Nom", "Phủ định <b>Akk</b>"],
                [
                    ["<b>m (đực)</b>", "der", '<span class="px-2 py-0.5 rounded bg-rose-100 text-rose-800 font-black">den</span>', "ein", '<span class="px-2 py-0.5 rounded bg-rose-100 text-rose-800 font-black">einen</span>', "kein", '<span class="px-2 py-0.5 rounded bg-rose-100 text-rose-800 font-black">keinen</span>'],
                    ["<b>f (cái)</b>", "die", "die", "eine", "eine", "keine", "keine"],
                    ["<b>n (trung)</b>", "das", "das", "ein", "ein", "kein", "kein"],
                    ["<b>PL (số nhiều)</b>", "die", "die", "—", "—", "keine", "keine"],
                ],
            )}
            <div class="p-3.5 rounded-2xl bg-amber-50 border border-amber-200 text-xs sm:text-sm space-y-1">
                <div>🔑 <b>Chỉ giống ĐỰC đổi</b> khi sang Akkusativ: <code>der → den</code>, <code>ein → einen</code>, <code>kein → keinen</code>. Giống cái, giống trung, số nhiều <b>giữ nguyên</b>.</div>
                <div>💡 <b>Mẹo nhớ:</b> <i>„Đực đổi -en, còn lại giữ nguyên.“</i></div>
                <div>Đối chiếu: {_de_ex("<b>Der</b> Apfel ist rot.", "Der Apfel ist rot.")} (Nom) ↔ {_de_ex("Sie isst <b>einen</b> Apfel.", "Sie isst einen Apfel.")} (Akk) · {_de_ex("Sie nehmen eine Suppe.", "Sie nehmen eine Suppe.")} · {_de_ex("Ich suche ein Bild.", "Ich suche ein Bild.")}</div>
            </div>
        </div>

        <div class="space-y-2">
            <h3 class="text-base font-extrabold text-indigo-900">1.3. Các động từ thường đi với Akkusativ</h3>
            {_tbl(
                ["Động từ", "Nghĩa", "Ví dụ (🔊)", "Dịch"],
                [
                    ["lesen", "đọc", _de_ex("Ich lese ein Buch."), "Tôi đọc một quyển sách."],
                    ["sehen", "nhìn, xem", _de_ex("Wir sehen einen Film."), "Chúng tôi xem một bộ phim."],
                    ["kaufen", "mua", _de_ex("Er kauft ein Haus."), "Anh ấy mua một ngôi nhà."],
                    ["schreiben", "viết", _de_ex("Sie schreibt einen Brief."), "Cô ấy viết một bức thư."],
                    ["brauchen", "cần", _de_ex("Du brauchst einen Regenschirm."), "Bạn cần một cái ô."],
                    ["besuchen", "thăm, tham quan", _de_ex("Ihr besucht ein Museum."), "Các bạn tham quan một bảo tàng."],
                    ["suchen", "tìm", _de_ex("Ich suche ein Bild."), "Tôi tìm một bức tranh."],
                    ["haben", "có", _de_ex("Er hat einen Computer."), "Anh ấy có một chiếc máy tính."],
                    ["essen", "ăn", _de_ex("Sie isst einen Apfel."), "Cô ấy ăn một quả táo."],
                    ["nehmen", "lấy, gọi (món)", _de_ex("Sie nehmen eine Suppe."), "Họ gọi một món súp."],
                    [f"trinken {_star_badge()}", "uống", _de_ex("Wir trinken einen Kaffee."), "Chúng tôi uống một ly cà phê."],
                    [f"machen {_star_badge()}", "làm, chụp", _de_ex("Ich mache ein Foto."), "Tôi chụp một bức ảnh."],
                    [f"hören {_star_badge()}", "nghe", _de_ex("Karin hört Musik."), "Karin nghe nhạc."],
                    [f"anrufen / abholen / einladen {_star_badge()}", "gọi điện / đón / mời", _de_ex("Wir rufen unsere Oma an."), "Chúng tôi gọi điện cho bà."],
                ],
            )}
        </div>

        <div class="space-y-2">
            <h3 class="text-base font-extrabold text-indigo-900">1.4. Giới từ đi với Akkusativ (nhóm FUDGO) {_star_badge()}</h3>
            {_tbl(
                ["Giới từ", "Nghĩa", "Ví dụ (🔊)", "Dịch"],
                [
                    ["<b>für</b>", "cho, vì", _de_ex("Das ist ein Geschenk für einen Freund."), "Đây là món quà cho một người bạn."],
                    ["<b>ohne</b>", "không có", _de_ex("Ich gehe ohne Regenschirm."), "Tôi đi mà không mang ô."],
                    ["<b>durch</b>", "xuyên qua", _de_ex("Der Bus fährt durch den Park."), "Xe buýt chạy xuyên qua công viên."],
                    ["<b>gegen</b>", "chống lại, ngược lại", _de_ex("Wir sind gegen den Plan."), "Chúng tôi phản đối kế hoạch."],
                    ["<b>um</b>", "quanh; vào lúc (giờ)", _de_ex("Die Kinder sitzen um den Tisch."), "Bọn trẻ ngồi quanh bàn."],
                ],
            )}
            <p class="text-xs text-slate-600">💡 <b>Mẹo nhớ:</b> <b>FUDGO</b> = <b>F</b>ür, <b>U</b>m, <b>D</b>urch, <b>G</b>egen, <b>O</b>hne (+ bis). Danh từ giống đực sau các giới từ này đổi thành <code>den / einen</code>. Giới từ <code>in, an, auf…</code> đi với Akk (Wohin?) hoặc Dativ (Wo?).</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div class="p-4 rounded-2xl bg-indigo-50/70 border border-indigo-200 space-y-1.5 text-sm">
                <h3 class="font-extrabold text-indigo-900">1.5. Quy trình 4 bước xác định Nom / Akk</h3>
                <ol class="list-decimal pl-5 space-y-1 text-xs sm:text-sm">
                    <li>Tìm <b>động từ chia</b> (vị trí 2).</li>
                    <li>Hỏi <i>„Wer/Was + động từ?“</i> → <b>chủ ngữ = Nominativ</b>.</li>
                    <li>Hỏi <i>„Wen/Was + chủ ngữ + động từ?“</i> → <b>tân ngữ = Akkusativ</b>.</li>
                    <li>Kiểm tra giống tân ngữ: <b>m (der) → den / einen / keinen</b>; f, n, PL giữ nguyên.</li>
                </ol>
            </div>
            <div class="p-4 rounded-2xl bg-sky-50/70 border border-sky-200 space-y-2 text-xs sm:text-sm">
                <h3 class="font-extrabold text-sky-900">1.6. Đại từ nhân xưng ở Akkusativ &amp; kein {_star_badge()}</h3>
                <div class="overflow-x-auto">
                    <table class="w-full text-center border-collapse text-xs">
                        <tr class="bg-sky-100 font-bold"><td>Nom</td><td>ich</td><td>du</td><td>er</td><td>sie</td><td>es</td><td>wir</td><td>ihr</td><td>sie</td><td>Sie</td></tr>
                        <tr class="bg-white font-extrabold text-sky-900"><td>Akk</td><td>mich</td><td>dich</td><td>ihn</td><td>sie</td><td>es</td><td>uns</td><td>euch</td><td>sie</td><td>Sie</td></tr>
                    </table>
                </div>
                <div>{_de_ex("Holst du mich ab?")} · {_de_ex("Er hat keinen Hund.")} · {_de_ex("Sie haben kein Auto.")}</div>
            </div>
        </div>

        <div>
            <h3 class="text-base font-extrabold text-indigo-900">1.7. Phân tích 10 câu đối chiếu Việt – Đức</h3>
            {_tbl(
                ["#", "Tiếng Việt", "Câu Đức (🔊)", "Chủ ngữ (Nom)", "Tân ngữ (Akk)"],
                [
                    ["1", "Tôi đọc một cuốn sách.", _de_ex("Ich lese ein Buch."), "Ich", "ein Buch (n)"],
                    ["2", "Chúng tôi xem một bộ phim.", _de_ex("Wir sehen einen Film."), "Wir", "einen Film (m)"],
                    ["3", "Anh ấy mua một ngôi nhà.", _de_ex("Er kauft ein Haus."), "Er", "ein Haus (n)"],
                    ["4", "Cô ấy viết một bức thư.", _de_ex("Sie schreibt einen Brief."), "Sie", "einen Brief (m)"],
                    ["5", "Bạn cần một chiếc ô.", _de_ex("Du brauchst einen Regenschirm."), "Du", "einen Regenschirm (m)"],
                    ["6", "Các bạn tham quan một bảo tàng.", _de_ex("Ihr besucht ein Museum."), "Ihr", "ein Museum (n)"],
                    ["7", "Tôi tìm một bức tranh.", _de_ex("Ich suche ein Bild."), "Ich", "ein Bild (n)"],
                    ["8", "Anh ấy có một chiếc máy tính.", _de_ex("Er hat einen Computer."), "Er", "einen Computer (m)"],
                    ["9", "Cô ấy ăn một quả táo.", _de_ex("Sie isst einen Apfel."), "Sie", "einen Apfel (m)"],
                    ["10", "Họ gọi một món súp.", _de_ex("Sie nehmen eine Suppe."), "Sie (họ)", "eine Suppe (f)"],
                ],
            )}
        </div>

        <div>
            <h3 class="text-base font-extrabold text-rose-800">1.8. 10 lỗi hay gặp (Sai ❌ → Đúng ✅)</h3>
            {_err_tbl([
                ("1", "Ich lese einen Buch.", "Ich lese ein Buch.", "Ich lese ein Buch.", "<code>das Buch</code> là giống trung, không đổi."),
                ("2", "Wir sehen ein Film.", "Wir sehen <b>einen</b> Film.", "Wir sehen einen Film.", "<code>der Film</code> giống đực → <b>einen</b>."),
                ("3", "Sie isst ein Apfel.", "Sie isst <b>einen</b> Apfel.", "Sie isst einen Apfel.", "<code>der Apfel</code> giống đực."),
                ("4", "Er hat kein Hund.", "Er hat <b>keinen</b> Hund.", "Er hat keinen Hund.", "<code>der Hund</code> giống đực → <b>keinen</b>."),
                ("5", "Du brauchst eine Regenschirm.", "Du brauchst <b>einen</b> Regenschirm.", "Du brauchst einen Regenschirm.", "<code>der Regenschirm</code> giống đực."),
                ("6", "Sie nehmen einen Suppe.", "Sie nehmen <b>eine</b> Suppe.", "Sie nehmen eine Suppe.", "<code>die Suppe</code> giống cái."),
                ("7", "Ich suche den Bild.", "Ich suche <b>das</b> Bild.", "Ich suche das Bild.", "<code>das Bild</code> giống trung."),
                ("8", "Wir kaufen ein Tisch.", "Wir kaufen <b>einen</b> Tisch.", "Wir kaufen einen Tisch.", "<code>der Tisch</code> giống đực."),
                ("9", "Das ist ein Geschenk für ein Freund.", "Das ist ein Geschenk für <b>einen</b> Freund.", "Das ist ein Geschenk für einen Freund.", "Sau <code>für</code> là Akkusativ."),
                ("10", "Ihr besucht ein Museen.", "Ihr besucht <b>ein Museum</b>.", "Ihr besucht ein Museum.", "Số ít <code>ein Museum</code> (số nhiều: <code>die Museen</code>)."),
            ])}
        </div>

        <div id="b14-svg-v1"></div>
    </section>
    """

    # Học phần 2
    hp2 = f"""
    <section class="p-5 sm:p-7 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-5">
        <div class="flex items-center gap-3 border-b border-slate-100 pb-3">
            <span class="w-9 h-9 rounded-2xl bg-indigo-600 text-white font-black flex items-center justify-center shrink-0">2</span>
            <h2 class="text-xl font-black text-indigo-950">HỌC PHẦN 2: MẠO TỪ SỞ HỮU Ở NOMINATIV (POSSESSIVARTIKEL)</h2>
        </div>

        <div>
            <h3 class="text-base font-extrabold text-indigo-900">2.1. Bảng chủ sở hữu → mạo từ gốc</h3>
            {_tbl(
                ["Chủ sở hữu", "Mạo từ gốc", "Nghĩa", "Ví dụ (🔊)", "Dịch"],
                [
                    ["<b>ich</b>", "<b>mein</b>", "của tôi", _de_ex("Mein Haus hat einen Garten."), "Nhà của tôi có một khu vườn."],
                    ["<b>du</b>", "<b>dein</b>", "của bạn", _de_ex("Dein Kuli ist sehr schön und neu."), "Cây bút bi của bạn rất đẹp và mới."],
                    ["<b>er</b>", "<b>sein</b>", "của anh ấy", _de_ex("Seine Wohnung ist groß."), "Căn hộ của anh ấy rộng."],
                    ["<b>sie</b> (cô ấy)", "<b>ihr</b>", "của cô ấy", _de_ex("Ihr Zimmer ist gemütlich und hell."), "Căn phòng của cô ấy ấm cúng và sáng."],
                    ["<b>es</b>", "<b>sein</b>", "của nó", _de_ex("Das Kind hat einen Hund. Sein Hund ist klein.", "Das Kind hat einen Hund. Sein Hund ist klein.") + f" {_star_badge()}", "Đứa trẻ có một con chó. Con chó của nó nhỏ."],
                    ["<b>wir</b>", "<b>unser</b>", "của chúng tôi", _de_ex("Unser Schlafzimmer hat ein Bett und einen Schrank."), "Phòng ngủ của chúng tôi có 1 giường và 1 tủ."],
                    ["<b>ihr</b>", "<b>euer</b>", "của các bạn", _de_ex("Euer Haus ist neu."), "Nhà của các bạn mới."],
                    ["<b>sie</b> (họ)", "<b>ihr</b>", "của họ", _de_ex("Ihre Tochter heißt Maria."), "Con gái của họ tên là Maria."],
                    ["<b>Sie</b> (ngài)", "<b>Ihr</b>", "của ngài", _de_ex("Ist das Ihr Auto?"), "Đây có phải xe của ngài không?"],
                ],
            )}
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
                <h3 class="text-base font-extrabold text-indigo-900">2.2. Quy tắc thêm „e“ (Femininum / Plural ⇒ + e)</h3>
                {_tbl(
                    ["Danh từ bị sở hữu", "Thêm đuôi", "Ví dụ (🔊)"],
                    [
                        ["<b>giống đực (der)</b>", "không thêm", _de_ex("mein Garten, dein Tisch", "mein Garten")],
                        ["<b>giống trung (das)</b>", "không thêm", _de_ex("mein Haus, dein Zimmer", "mein Haus")],
                        ["<b>giống cái (die)</b>", '<span class="text-rose-600 font-black">+ e</span>', _de_ex("meine Wohnung, deine Küche", "meine Wohnung")],
                        ["<b>số nhiều (die)</b>", '<span class="text-rose-600 font-black">+ e</span>', _de_ex("meine Kinder, deine Schuhe", "meine Kinder")],
                    ],
                )}
            </div>
            <div class="p-4 rounded-2xl bg-amber-50 border border-amber-200 text-xs sm:text-sm space-y-2">
                <h3 class="font-extrabold text-amber-900">2.5. Cấu trúc câu &amp; quy tắc vàng</h3>
                <p>🔑 <b>Chủ sở hữu quyết định từ gốc; danh từ bị sở hữu quyết định đuôi.</b></p>
                <p>• <b>Sở hữu + haben + Akk:</b> {_de_ex("Mein Haus hat einen Garten.")}</p>
                <p>• <b>Sở hữu + sein + tính từ:</b> {_de_ex("Deine Küche ist zu dunkel und klein.")} · {_de_ex("Ihr Kleid ist sehr schön, aber zu teuer.")} (Tính từ vị ngữ sau <code>sein</code> không chia đuôi).</p>
                <p>• <b>Sở hữu + heißen + tên:</b> {_de_ex("Ihre Tochter heißt Maria.")}</p>
            </div>
        </div>

        <div>
            <h3 class="text-base font-extrabold text-indigo-900">2.3. Bảng đầy đủ 9 chủ sở hữu × 4 loại danh từ</h3>
            {_tbl(
                ["Chủ sở hữu", "m (der Garten)", "f (die Wohnung)", "n (das Zimmer)", "PL (die Kinder)"],
                [
                    ["ich", "mein Garten", "mein<b>e</b> Wohnung", "mein Zimmer", "mein<b>e</b> Kinder"],
                    ["du", "dein Garten", "dein<b>e</b> Wohnung", "dein Zimmer", "dein<b>e</b> Kinder"],
                    ["er / es", "sein Garten", "sein<b>e</b> Wohnung", "sein Zimmer", "sein<b>e</b> Kinder"],
                    ["sie (cô ấy)", "ihr Garten", "ihr<b>e</b> Wohnung", "ihr Zimmer", "ihr<b>e</b> Kinder"],
                    ["wir", "unser Garten", "unser<b>e</b> Wohnung", "unser Zimmer", "unser<b>e</b> Kinder"],
                    ["ihr", "euer Garten", '<span class="text-rose-700 font-black">eure</span> Wohnung', "euer Zimmer", '<span class="text-rose-700 font-black">eure</span> Kinder'],
                    ["sie (họ)", "ihr Garten", "ihr<b>e</b> Wohnung", "ihr Zimmer", "ihr<b>e</b> Kinder"],
                    ["Sie (ngài)", "Ihr Garten", "Ihr<b>e</b> Wohnung", "Ihr Zimmer", "Ihr<b>e</b> Kinder"],
                ],
            )}
            <p class="text-xs text-slate-600">⚠️ Lưu ý: <code>euer</code> khi thêm <code>-e</code> phải bỏ chữ <code>e</code> ở giữa → <b>eure</b>. Mạo từ sở hữu đứng <b>thay thế</b> cho <code>der/die/das</code> (nói <i>meine Wohnung</i>, không nói <i>die meine Wohnung</i>).</p>
        </div>

        <div>
            <h3 class="text-base font-extrabold text-indigo-900">2.4. Ba nghĩa của ihr / Ihr</h3>
            {_tbl(
                ["Dạng", "Chủ sở hữu", "Ví dụ (🔊)", "Dịch"],
                [
                    ["<b>ihr / ihre</b> (viết thường)", "<b>sie</b> (cô ấy — số ít)", _de_ex("Anna hat eine Katze. Ihre Katze ist klein."), "Anna có một con mèo. Con mèo của cô ấy nhỏ."],
                    ["<b>ihr / ihre</b> (viết thường)", "<b>sie</b> (họ — số nhiều)", _de_ex("Tom und Lan haben ein Haus. Ihr Haus ist neu."), "Tom và Lan có một ngôi nhà. Nhà của họ mới."],
                    ["<b>Ihr / Ihre</b> (viết hoa)", "<b>Sie</b> (ngài — lịch sự)", _de_ex("Herr Weber, ist das Ihre Tasche?"), "Ông Weber, đây có phải túi của ông không?"],
                ],
            )}
        </div>

        <div>
            <h3 class="text-base font-extrabold text-indigo-900">2.6. Phân tích 8 câu mẫu</h3>
            {_tbl(
                ["#", "Tiếng Việt", "Câu Đức (🔊)", "Chủ sở hữu", "Danh từ", "Dạng"],
                [
                    ["1", "Ngôi nhà của tôi có một khu vườn.", _de_ex("Mein Haus hat einen Garten."), "ich", "das Haus (n)", "mein"],
                    ["2", "Căn hộ của anh ấy thì rộng.", _de_ex("Seine Wohnung ist groß."), "er", "die Wohnung (f)", "seine"],
                    ["3", "Căn phòng của cô ấy thì ấm cúng và sáng.", _de_ex("Ihr Zimmer ist gemütlich und hell."), "sie", "das Zimmer (n)", "ihr"],
                    ["4", "Chiếc bút bi của bạn thì rất đẹp và mới.", _de_ex("Dein Kuli ist sehr schön und neu."), "du", "der Kuli (m)", "dein"],
                    ["5", "Con gái của họ tên là Maria.", _de_ex("Ihre Tochter heißt Maria."), "sie (họ)", "die Tochter (f)", "ihre"],
                    ["6", "Phòng ngủ của chúng tôi có 1 giường và 1 tủ.", _de_ex("Unser Schlafzimmer hat ein Bett und einen Schrank."), "wir", "das Schlafzimmer (n)", "unser"],
                    ["7", "Nhà bếp của bạn thì quá tối và nhỏ.", _de_ex("Deine Küche ist zu dunkel und klein."), "du", "die Küche (f)", "deine"],
                    ["8", "Chiếc đầm của cô ấy thì rất đẹp nhưng quá đắt.", _de_ex("Ihr Kleid ist sehr schön, aber zu teuer."), "sie", "das Kleid (n)", "ihr"],
                ],
            )}
        </div>

        <div>
            <h3 class="text-base font-extrabold text-indigo-900">2.7. Họ hàng và gia đình {_star_badge()}</h3>
            {_tbl(
                ["Từ", "Số nhiều", "Nghĩa", "Ví dụ (🔊)"],
                [
                    ["der Vater", "die Väter", "bố", _de_ex("Mein Vater arbeitet im Büro.")],
                    ["die Mutter", "die Mütter", "mẹ", _de_ex("Meine Mutter kocht gern.")],
                    ["der Bruder", "die Brüder", "anh / em trai", _de_ex("Dein Bruder ist sehr nett.")],
                    ["die Schwester", "die Schwestern", "chị / em gái", _de_ex("Seine Schwester wohnt in Köln.")],
                    ["der Sohn", "die Söhne", "con trai", _de_ex("Ihr Sohn ist zehn Jahre alt.")],
                    ["die Tochter", "die Töchter", "con gái", _de_ex("Ihre Tochter heißt Maria.")],
                    ["die Eltern", "nur Pl.", "bố mẹ", _de_ex("Unsere Eltern kommen heute.")],
                    ["die Kinder", "(pl. của das Kind)", "những đứa trẻ", _de_ex("Eure Kinder sind im Garten.")],
                ],
            )}
        </div>

        <div class="p-4 rounded-2xl bg-indigo-50/70 border border-indigo-200 text-xs sm:text-sm space-y-1">
            <div class="font-extrabold text-indigo-900">2.8. Xem trước: mạo từ sở hữu ở Akkusativ (chỉ để đọc hiểu, KHÔNG thi ở bài tập) {_star_badge()}</div>
            <p>Với <b>giống cái, giống trung, số nhiều</b>: Akkusativ giống hệt Nominativ ({_de_ex("Ich rufe meine Eltern an.")}). Chỉ <b>giống đực</b> thêm <code>-en</code>: <code>mein → meinen</code>, <code>dein → deinen</code>, <code>sein → seinen</code>, <code>ihr → ihren</code>, <code>unser → unseren</code>, <code>euer → euren</code>, <code>Ihr → Ihren</code> ({_de_ex("Ich besuche meinen Bruder.")}).</p>
        </div>

        <div>
            <h3 class="text-base font-extrabold text-rose-800">2.9. 10 lỗi hay gặp (Sai ❌ → Đúng ✅)</h3>
            {_err_tbl([
                ("1", "Mein Wohnung ist klein.", "Mein<b>e</b> Wohnung ist klein.", "Meine Wohnung ist klein.", "<code>die Wohnung</code> giống cái → thêm <code>e</code>."),
                ("2", "Meine Haus ist groß.", "<b>Mein</b> Haus ist groß.", "Mein Haus ist groß.", "<code>das Haus</code> giống trung → không thêm <code>e</code>."),
                ("3", "Seine Tochter (nói về Anna)", "<b>Ihre</b> Tochter", "Ihre Tochter heißt Maria.", "Chủ sở hữu là nữ → <code>ihr</code>."),
                ("4", "Ihr Katze (Anna)", "<b>Ihre</b> Katze", "Ihre Katze ist klein.", "<code>die Katze</code> giống cái."),
                ("5", "Euer Wohnung ist hell.", "<b>Eure</b> Wohnung ist hell.", "Eure Wohnung ist hell.", "<code>euer</code> + <code>e</code> → <b>eure</b>."),
                ("6", "Unser Kinder", "<b>Unsere</b> Kinder", "Unsere Kinder sind im Garten.", "Số nhiều → thêm <code>e</code>."),
                ("7", "Das ist ihr Tasche.", "Das ist <b>ihre</b> Tasche.", "Das ist ihre Tasche.", "<code>die Tasche</code> giống cái."),
                ("8", "Die mein Küche ist alt.", "<b>Meine</b> Küche ist alt.", "Meine Küche ist alt.", "Mạo từ sở hữu thay mạo từ xác định."),
                ("9", "Ihre Zimmer ist hell.", "<b>Ihr</b> Zimmer ist hell.", "Ihr Zimmer ist hell.", "<code>das Zimmer</code> giống trung."),
                ("10", "Deine Kuli ist neu.", "<b>Dein</b> Kuli ist neu.", "Dein Kuli ist neu.", "<code>der Kuli</code> giống đực."),
            ])}
        </div>

        <div id="b14-svg-v2"></div>
    </section>
    """

    # Học phần 3
    hp3 = f"""
    <section class="p-5 sm:p-7 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-5">
        <div class="flex items-center gap-3 border-b border-slate-100 pb-3">
            <span class="w-9 h-9 rounded-2xl bg-indigo-600 text-white font-black flex items-center justify-center shrink-0">3</span>
            <h2 class="text-xl font-black text-indigo-950">HỌC PHẦN 3: ĐỘNG TỪ TÁCH (TRENNBARE VERBEN)</h2>
        </div>

        <div class="p-4 rounded-2xl bg-indigo-50/70 border border-indigo-200 text-sm space-y-1.5">
            <h3 class="font-extrabold text-indigo-900">3.1. Cấu trúc</h3>
            <p>• Động từ tách = <b>tiền tố (tách được)</b> + <b>động từ gốc</b>. Khi chia ở câu chính, <b>động từ gốc</b> đứng <b>vị trí 2</b> (chia theo chủ ngữ) còn <b>tiền tố</b> bị đẩy xuống <b>cuối câu</b>.</p>
            <p>• <b>Công thức:</b> <span class="px-2 py-0.5 rounded bg-white border border-indigo-300 font-extrabold text-indigo-950">S + V (gốc, chia) + …… + Tiền tố</span></p>
            <p>• {_de_ex("Ich <b>rufe</b> meine Eltern <b>an</b>.", "Ich rufe meine Eltern an.")} · {_de_ex("Die Freunde <b>holen</b> das Mädchen <b>ab</b>.", "Die Freunde holen das Mädchen ab.")}</p>
        </div>

        <div>
            <h3 class="text-base font-extrabold text-indigo-900">3.2. Các tiền tố tách được thường gặp</h3>
            {_tbl(
                ["Tiền tố", "Ý nghĩa gần đúng", "Ví dụ"],
                [
                    ["<b>an-</b>", "hướng tới, bật", "anrufen, anfangen, ankommen, anmachen"],
                    ["<b>ab-</b>", "rời đi, tách ra", "abholen, abfahren"],
                    ["<b>auf-</b>", "lên, mở", "aufstehen, aufmachen, aufhören, aufräumen"],
                    ["<b>aus-</b>", "ra ngoài, tắt", "ausmachen"],
                    ["<b>ein-</b>", "vào trong", "einkaufen, einladen"],
                    ["<b>mit-</b>", "cùng, theo", "mitbringen, mitkommen"],
                    ["<b>zu-</b>", "đóng", "zumachen"],
                    ["<b>vor-</b>", "trước, đọc to", "vorlesen"],
                    ["<b>fern-</b>", "xa", "fernsehen"],
                    ["<b>zurück-</b>", "quay lại", "zurückkommen"],
                    ["<b>um-</b>", "đổi", "umsteigen"],
                ],
            )}
            <p class="text-xs text-slate-600">💡 <code>machen</code> + <code>auf/zu/an/aus</code> → <i>aufmachen</i> (mở), <i>zumachen</i> (đóng), <i>anmachen</i> (bật), <i>ausmachen</i> (tắt). Cùng một gốc nhưng đổi tiền tố là đổi nghĩa!</p>
        </div>

        <div>
            <h3 class="text-base font-extrabold text-indigo-900">3.3. Phân tích 6 câu mẫu</h3>
            {_tbl(
                ["#", "Câu Đức (🔊)", "Dịch", "Động từ chia (V2)", "Tiền tố cuối câu"],
                [
                    ["1", _de_ex("Ich rufe meine Eltern an."), "Tôi gọi điện cho bố mẹ.", "rufe", "an"],
                    ["2", _de_ex("Die Freunde holen das Mädchen ab."), "Những người bạn đón cô bé.", "holen", "ab"],
                    ["3", _de_ex("Kaufst du den Käse ein?"), "Bạn có mua phô mai không?", "Kaufst", "ein"],
                    ["4", _de_ex("Julia bringt einen Kuchen mit."), "Julia mang theo một chiếc bánh.", "bringt", "mit"],
                    ["5", _de_ex("Die Party fängt um 8 Uhr an.", "Die Party fängt um acht Uhr an."), "Bữa tiệc bắt đầu lúc 8 giờ.", "fängt", "an"],
                    ["6", _de_ex("Das Konzert hört um 23 Uhr auf.", "Das Konzert hört um dreiundzwanzig Uhr auf."), "Buổi hòa nhạc kết thúc lúc 23 giờ.", "hört", "auf"],
                ],
            )}
        </div>

        <div>
            <h3 class="text-base font-extrabold text-indigo-900">3.4. Các kiểu câu với động từ tách</h3>
            {_tbl(
                ["Kiểu câu", "Công thức", "Ví dụ (🔊)", "Dịch"],
                [
                    ["Câu khẳng định", "S + V + … + Tiền tố", _de_ex("Wir holen die Kinder um drei Uhr ab."), "Chúng tôi đón bọn trẻ lúc ba giờ."],
                    ["Trạng ngữ đứng đầu", "Trạng ngữ + V + S + … + Tiền tố", _de_ex("Um acht Uhr fängt der Film an."), "Lúc tám giờ bộ phim bắt đầu."],
                    ["Câu hỏi Ja/Nein", "V + S + … + Tiền tố?", _de_ex("Kaufst du den Käse ein?"), "Bạn có mua phô mai không?"],
                    ["Câu hỏi W-Frage", "W-từ + V + S + … + Tiền tố?", _de_ex("Wann fängt die Party an?"), "Khi nào bữa tiệc bắt đầu?"],
                    ["Phủ định", "… nicht … + Tiền tố", _de_ex("Er ruft heute nicht an."), "Hôm nay anh ấy không gọi."],
                    [f"Động từ khuyết {_star_badge()}", "S + modal + … + nguyên mẫu liền", _de_ex("Ich muss meine Oma anrufen."), "Tôi phải gọi điện cho bà."],
                    [f"Mệnh lệnh {_star_badge()}", "V! + Tiền tố", _de_ex("Ruf mich an!"), "Gọi điện cho tôi nhé!"],
                    [f"Perfekt {_star_badge()}", "haben/sein + … + tiền tố+ge+gốc", _de_ex("Ich habe meine Oma angerufen."), "Tôi đã gọi điện cho bà."],
                ],
            )}
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
                <h3 class="text-base font-extrabold text-indigo-900">3.5. Động từ tách đổi nguyên âm (du, er/sie/es)</h3>
                {_tbl(
                    ["Động từ", "du", "er/sie/es", "Ví dụ (🔊)"],
                    [
                        ["anfangen", "fängst … an", "fängt … an", _de_ex("Der Film fängt um acht Uhr an.")],
                        ["abfahren", "fährst … ab", "fährt … ab", _de_ex("Der Bus fährt um halb acht ab.")],
                        ["fernsehen", "siehst … fern", "sieht … fern", _de_ex("Er sieht am Abend fern.")],
                        ["vorlesen", "liest … vor", "liest … vor", _de_ex("Die Mutter liest ein Buch vor.")],
                        ["einladen", "lädst … ein", "lädt … ein", _de_ex("Sie lädt ihre Freunde ein.")],
                    ],
                )}
                <p class="text-xs text-slate-600">💡 Ngôi <code>ihr</code> <b>không</b> đổi nguyên âm: <i>ihr fangt an, ihr fahrt ab, ihr seht fern, ihr lest vor, ihr ladet ein</i>.</p>
            </div>
            <div>
                <h3 class="text-base font-extrabold text-indigo-900">3.6. Tách hay không tách? {_star_badge()}</h3>
                {_tbl(
                    ["Không tách (be-, ver-, ent-, er-, ge-, zer-, miss-)", "Tách được (an-, ab-, mit-, …)"],
                    [
                        [_de_ex("Ich besuche meine Oma."), _de_ex("Ich rufe meine Oma an.")],
                        [_de_ex("Sie verkauft ein Auto."), _de_ex("Wir holen Lan ab.")],
                        [_de_ex("Das Kind entdeckt einen Hund."), _de_ex("Du bringst Brot mit.")],
                    ],
                )}
            </div>
        </div>

        <div>
            <h3 class="text-base font-extrabold text-rose-800">3.7. 10 lỗi hay gặp (Sai ❌ → Đúng ✅)</h3>
            {_err_tbl([
                ("1", "Ich anrufe meine Mutter.", "Ich <b>rufe</b> meine Mutter <b>an</b>.", "Ich rufe meine Mutter an.", "Tiền tố xuống cuối câu."),
                ("2", "Ich rufe an meine Mutter.", "Ich rufe meine Mutter <b>an</b>.", "Ich rufe meine Mutter an.", "Tiền tố đứng sau tân ngữ, ở cuối câu."),
                ("3", "Der Film anfängt um acht Uhr.", "Der Film <b>fängt</b> um acht Uhr <b>an</b>.", "Der Film fängt um acht Uhr an.", "Phải tách tiền tố."),
                ("4", "Der Film fangt um acht Uhr an.", "Der Film <b>fängt</b> um acht Uhr an.", "Der Film fängt um acht Uhr an.", "Ngôi er/sie/es: <code>a → ä</code>."),
                ("5", "Ihr fängt um acht Uhr an.", "Ihr <b>fangt</b> um acht Uhr an.", "Ihr fangt um acht Uhr an.", "Ngôi <code>ihr</code> không đổi nguyên âm."),
                ("6", "Kaufst du ein den Käse?", "Kaufst du den Käse <b>ein</b>?", "Kaufst du den Käse ein?", "Tiền tố <code>ein</code> ở cuối câu."),
                ("7", "Wann an fängt die Party?", "Wann <b>fängt</b> die Party <b>an</b>?", "Wann fängt die Party an?", "Động từ gốc ở vị trí 2."),
                ("8", "Er holt das Mädchen. (thiếu ab)", "Er holt das Mädchen <b>ab</b>.", "Er holt das Mädchen ab.", "Thiếu tiền tố làm đổi nghĩa câu."),
                ("9", "Ich muss anrufen meine Oma.", "Ich muss meine Oma <b>anrufen</b>.", "Ich muss meine Oma anrufen.", "Với modal, nguyên mẫu liền đứng cuối."),
                ("10", "Sie bringt mit einen Kuchen.", "Sie bringt einen Kuchen <b>mit</b>.", "Sie bringt einen Kuchen mit.", "<code>mit</code> ở cuối câu."),
            ])}
        </div>

        <div id="b14-svg-v3"></div>
    </section>
    """

    # Học phần 4
    hp4 = f"""
    <section class="p-5 sm:p-7 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-5">
        <div class="flex items-center gap-3 border-b border-slate-100 pb-3">
            <span class="w-9 h-9 rounded-2xl bg-indigo-600 text-white font-black flex items-center justify-center shrink-0">4</span>
            <h2 class="text-xl font-black text-indigo-950">HỌC PHẦN 4: QUÁ KHỨ PRÄTERITUM CỦA haben VÀ sein</h2>
        </div>

        <div class="p-4 rounded-2xl bg-indigo-50/70 border border-indigo-200 text-sm space-y-1.5">
            <h3 class="font-extrabold text-indigo-900">4.1. Khi nào dùng?</h3>
            <p>• Ở trình độ A1, với <b>haben (có)</b> và <b>sein (thì, là, ở)</b>, trong cả văn nói lẫn văn viết người Đức dùng thì quá khứ <b>Präteritum (hatte / war)</b>.</p>
            <p>• <b>Dấu hiệu thời gian:</b> <code>gestern</code> (hôm qua), <code>vorgestern</code> (hôm kia), <code>letzte Woche</code> (tuần trước), <code>letzten Monat</code> (tháng trước), <code>letztes Jahr</code> (năm ngoái), <code>früher</code> (trước đây), <code>am Montag</code>, <code>vor zwei Tagen</code>.</p>
            <p>• So sánh: {_de_ex("Heute bin ich müde.")} ↔ {_de_ex("Gestern war ich müde.")}</p>
        </div>

        <div>
            <h3 class="text-base font-extrabold text-indigo-900">4.2. Bảng chia haben và sein (Präsens ↔ Präteritum)</h3>
            {_tbl(
                ["Ngôi", "haben (Präsens)", "<b>haben (Präteritum)</b>", "sein (Präsens)", "<b>sein (Präteritum)</b>"],
                [
                    ["ich", "habe", '<span class="font-black text-rose-700">hatte</span>', "bin", '<span class="font-black text-rose-700">war</span>'],
                    ["du", "hast", '<span class="font-black text-rose-700">hattest</span>', "bist", '<span class="font-black text-rose-700">warst</span>'],
                    ["er / sie / es", "hat", '<span class="font-black text-rose-700">hatte</span>', "ist", '<span class="font-black text-rose-700">war</span>'],
                    ["wir", "haben", '<span class="font-black text-rose-700">hatten</span>', "sind", '<span class="font-black text-rose-700">waren</span>'],
                    ["ihr", "habt", '<span class="font-black text-rose-700">hattet</span>', "seid", '<span class="font-black text-rose-700">wart</span>'],
                    ["sie / Sie", "haben", '<span class="font-black text-rose-700">hatten</span>', "sind", '<span class="font-black text-rose-700">waren</span>'],
                ],
            )}
            <p class="text-xs text-slate-600">🔑 <b>ich</b> và <b>er/sie/es</b> giống nhau (<code>hatte, war</code>); <b>wir</b> và <b>sie/Sie</b> giống nhau (<code>hatten, waren</code>). Chỉ <b>du</b> (<code>-st</code>) và <b>ihr</b> (<code>-t</code>) thêm đuôi.</p>
        </div>

        <div>
            <h3 class="text-base font-extrabold text-indigo-900">4.3. Phân tích hội thoại (Anna – Marion) &amp; chuẩn hóa lỗi chữ</h3>
            {_tbl(
                ["Lượt", "Câu (🔊)", "Dịch", "Ghi chú"],
                [
                    ["1", _de_ex("Anna: Hallo, Marion. Wo warst du denn am Freitag? Hattest du Urlaub?", "Hallo, Marion. Wo warst du denn am Freitag? Hattest du Urlaub?"), "Chào Marion. Thứ Sáu bạn ở đâu vậy? Bạn có đi nghỉ phép không?", "<code>du warst, du hattest</code>"],
                    ["2", _de_ex("Marion: Nein, ich war zu Hause. Meine beiden Kinder waren krank. Sie hatten Fieber.", "Nein, ich war zu Hause. Meine beiden Kinder waren krank. Sie hatten Fieber."), "Không, tôi ở nhà. Hai đứa con tôi bị ốm. Chúng bị sốt.", "⚠️ Chuẩn hóa: bảng giảng viết „Meine beide Kinder“ — chuẩn là <b>Meine beiden Kinder</b>."],
                    ["3", _de_ex("Anna: Wart ihr beim Arzt?", "Wart ihr beim Arzt?"), "Các bạn có đi khám bác sĩ không?", "<code>ihr wart</code>"],
                    ["4", _de_ex("Marion: Ja, wir waren beim Arzt. Und du? Hattest du viel Arbeit im Büro?", "Ja, wir waren beim Arzt. Und du? Hattest du viel Arbeit im Büro?"), "Có, chúng tôi đã đi khám. Còn bạn? Bạn có nhiều việc ở văn phòng không?", "<code>wir waren</code>"],
                    ["5", _de_ex("Anna: Nein, ich hatte nicht so viel Arbeit. Mein Chef war nicht da. Wir hatten keinen Stress.", "Nein, ich hatte nicht so viel Arbeit. Mein Chef war nicht da. Wir hatten keinen Stress."), "Không, tôi không có nhiều việc. Sếp tôi không có mặt. Chúng tôi không bị căng thẳng.", "<code>ich hatte, er war, wir hatten</code>"],
                ],
            )}
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
                <h3 class="text-base font-extrabold text-indigo-900">4.4. Câu mẫu theo từng ngôi</h3>
                {_tbl(
                    ["Ngôi", "Câu (🔊)", "Dịch"],
                    [
                        ["ich", _de_ex("Gestern war ich im Kino."), "Hôm qua tôi ở rạp phim."],
                        ["du", _de_ex("Hattest du letzte Woche Urlaub?"), "Tuần trước bạn có nghỉ phép không?"],
                        ["er", _de_ex("Er war am Montag krank."), "Thứ Hai anh ấy bị ốm."],
                        ["sie", _de_ex("Sie hatte früher einen Hund."), "Trước đây cô ấy có một con chó."],
                        ["es", _de_ex("Das Wetter war schlecht."), "Thời tiết đã xấu."],
                        ["wir", _de_ex("Wir hatten viel Spaß."), "Chúng tôi đã rất vui."],
                        ["ihr", _de_ex("Wo wart ihr gestern?"), "Hôm qua các bạn ở đâu?"],
                        ["sie (họ)", _de_ex("Die Kinder waren zu Hause."), "Bọn trẻ ở nhà."],
                        ["Sie", _de_ex("Hatten Sie schon einmal einen Termin hier?"), "Ngài đã từng có cuộc hẹn ở đây chưa?"],
                    ],
                )}
            </div>
            <div class="space-y-3">
                <div>
                    <h3 class="text-base font-extrabold text-indigo-900">4.5. Ngày trong tuần &amp; các buổi trong ngày {_star_badge()}</h3>
                    {_tbl(
                        ["Thứ (am ...)", "Nghĩa", "Buổi", "Nghĩa"],
                        [
                            ["Montag", "Thứ Hai", "am Morgen / morgens", "buổi sáng"],
                            ["Dienstag", "Thứ Ba", "am Vormittag", "trước trưa"],
                            ["Mittwoch", "Thứ Tư", "am Mittag", "buổi trưa"],
                            ["Donnerstag", "Thứ Năm", "am Nachmittag", "buổi chiều"],
                            ["Freitag", "Thứ Sáu", "am Abend / abends", "buổi tối"],
                            ["Samstag / Sonntag", "Thứ Bảy / Chủ nhật", "in der Nacht / nachts", "ban đêm"],
                        ],
                    )}
                </div>
                <div class="p-3.5 rounded-2xl bg-amber-50 border border-amber-200 text-xs sm:text-sm space-y-1">
                    <div class="font-extrabold text-amber-900">4.6. Präteritum hay Perfekt? {_star_badge()}</div>
                    <p>• Với <b>haben &amp; sein</b> → dùng <b>Präteritum</b> (<i>Ich war müde. / Wir hatten Zeit.</i>).</p>
                    <p>• Với động từ khác ở A1 → dùng <b>Perfekt</b> (<i>Ich habe gestern Brot gekauft.</i>).</p>
                </div>
            </div>
        </div>

        <div>
            <h3 class="text-base font-extrabold text-rose-800">4.7. 10 lỗi hay gặp (Sai ❌ → Đúng ✅)</h3>
            {_err_tbl([
                ("1", "Gestern bin ich müde.", "Gestern <b>war</b> ich müde.", "Gestern war ich müde.", "<code>gestern</code> → dùng Präteritum."),
                ("2", "Wir waren keinen Stress.", "Wir <b>hatten</b> keinen Stress.", "Wir hatten keinen Stress.", "„Có stress“ dùng <code>haben</code>."),
                ("3", "Ich war Fieber.", "Ich <b>hatte</b> Fieber.", "Ich hatte Fieber.", "Bị sốt = <code>Fieber haben</code>."),
                ("4", "Du hatte Urlaub?", "Du <b>hattest</b> Urlaub?", "Du hattest Urlaub?", "Ngôi <code>du</code> thêm đuôi <code>-st</code>."),
                ("5", "Ihr waren zu Hause.", "Ihr <b>wart</b> zu Hause.", "Ihr wart zu Hause.", "<code>ihr wart</code>."),
                ("6", "Wir war im Kino.", "Wir <b>waren</b> im Kino.", "Wir waren im Kino.", "<code>wir waren</code>."),
                ("7", "Er warst krank.", "Er <b>war</b> krank.", "Er war krank.", "<code>er war</code> (không có <code>-st</code>)."),
                ("8", "Sie hattet Fieber. (họ)", "Sie <b>hatten</b> Fieber.", "Sie hatten Fieber.", "<code>sie</code> (họ) → <code>hatten</code>."),
                ("9", "Hattest ihr Zeit?", "<b>Hattet</b> ihr Zeit?", "Hattet ihr Zeit?", "<code>ihr hattet</code>."),
                ("10", "Ich habe gewesen zu Hause.", "Ich <b>war</b> zu Hause.", "Ich war zu Hause.", "Luôn dùng <code>war</code> thay vì Perfekt."),
            ])}
        </div>

        <div id="b14-svg-v4"></div>
    </section>
    """

    # Học phần 5
    hp5 = f"""
    <section class="p-5 sm:p-7 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-5">
        <div class="flex items-center gap-3 border-b border-slate-100 pb-3">
            <span class="w-9 h-9 rounded-2xl bg-indigo-600 text-white font-black flex items-center justify-center shrink-0">5</span>
            <h2 class="text-xl font-black text-indigo-950">HỌC PHẦN 5: THỜI GIAN (UHRZEIT)</h2>
        </div>

        <div>
            <h3 class="text-base font-extrabold text-indigo-900">5.1. Hỏi giờ và nói giờ</h3>
            {_tbl(
                ["Câu hỏi (🔊)", "Nghĩa", "Trả lời mẫu (🔊)"],
                [
                    [_de_ex("Wie spät ist es?"), "Mấy giờ rồi?", _de_ex("Es ist halb acht.")],
                    [_de_ex("Wie viel Uhr ist es?"), "Mấy giờ rồi?", _de_ex("Es ist sieben Uhr dreißig.")],
                    [_de_ex("Um wie viel Uhr fängt der Film an?"), "Bộ phim bắt đầu lúc mấy giờ?", _de_ex("Um acht Uhr.")],
                    [_de_ex("Wann …?", "Wann kommst du?"), "Khi nào?", _de_ex("Um Viertel nach drei.")],
                ],
            )}
            <p class="text-xs text-slate-600">💡 Giới từ giờ: <b>um</b> + giờ (<i>vào lúc</i>) · <i>von … bis …</i> (<i>từ … đến …</i>) · <i>gegen …</i> (<i>khoảng …</i>).</p>
        </div>

        <div class="grid grid-cols-1 lg:grid-cols-2 gap-4">
            <div>
                <h3 class="text-base font-extrabold text-indigo-900">5.2. Cách 1: Chính thức (formell, 24 giờ)</h3>
                {_tbl(
                    ["Giờ", "Cách đọc = số giờ + Uhr + số phút (🔊)"],
                    [
                        ["01:30", f"<b>ein</b> Uhr dreißig {_spk('ein Uhr dreißig')}"],
                        ["04:55", f"vier Uhr fünfundfünfzig {_spk('vier Uhr fünfundfünfzig')}"],
                        ["06:10", f"sechs Uhr zehn {_spk('sechs Uhr zehn')}"],
                        ["09:20", f"neun Uhr zwanzig {_spk('neun Uhr zwanzig')}"],
                        ["12:00", f"zwölf Uhr {_spk('zwölf Uhr')}"],
                        ["13:15", f"dreizehn Uhr fünfzehn {_spk('dreizehn Uhr fünfzehn')}"],
                        ["15:45", f"fünfzehn Uhr fünfundvierzig {_spk('fünfzehn Uhr fünfundvierzig')}"],
                        ["18:50", f"achtzehn Uhr fünfzig {_spk('achtzehn Uhr fünfzig')}"],
                        ["20:05", f"zwanzig Uhr fünf {_spk('zwanzig Uhr fünf')}"],
                        ["23:35", f"dreiundzwanzig Uhr fünfunddreißig {_spk('dreiundzwanzig Uhr fünfunddreißig')}"],
                        ["00:15", f"null Uhr fünfzehn {_spk('null Uhr fünfzehn')}"],
                    ],
                )}
                <div class="p-3 rounded-xl bg-rose-50 border border-rose-200 text-xs text-rose-900">
                    ⚠️ <b>Chuẩn hóa bắt buộc:</b> Dùng <b>ein Uhr</b>, KHÔNG nói <i>eins Uhr</i> (bảng giảng viết nhầm „eins Uhr dreißig“). <code>eins</code> chỉ dùng khi đứng một mình (<i>Es ist eins / halb eins</i>).
                </div>
            </div>

            <div>
                <h3 class="text-base font-extrabold text-indigo-900">5.3. Cách 2: Thông dụng (informell, 12 giờ)</h3>
                {_tbl(
                    ["Phút", "Công thức (h = giờ hiện tại, h+1 = giờ kế)", "Ví dụ 4:xx (🔊)"],
                    [
                        [":00", "h Uhr", f"vier Uhr {_spk('vier Uhr')}"],
                        [":05", "fünf <b>nach</b> h", f"fünf nach vier {_spk('fünf nach vier')}"],
                        [":10", "zehn <b>nach</b> h", f"zehn nach vier {_spk('zehn nach vier')}"],
                        [":15", "<b>Viertel nach</b> h", f"Viertel nach vier {_spk('Viertel nach vier')}"],
                        [":20", "zwanzig <b>nach</b> h / zehn <b>vor halb</b> h+1", f"zwanzig nach vier {_spk('zwanzig nach vier')}"],
                        [":25", "fünf <b>vor halb</b> h+1 / fünfundzwanzig nach h", f"fünf vor halb fünf {_spk('fünf vor halb fünf')}"],
                        [":30", "<b>halb</b> h+1", f"halb fünf {_spk('halb fünf')}"],
                        [":35", "fünf <b>nach halb</b> h+1 / fünfundzwanzig vor h+1", f"fünf nach halb fünf {_spk('fünf nach halb fünf')}"],
                        [":40", "zwanzig <b>vor</b> h+1 / zehn nach halb h+1", f"zwanzig vor fünf {_spk('zwanzig vor fünf')}"],
                        [":45", "<b>Viertel vor</b> h+1", f"Viertel vor fünf {_spk('Viertel vor fünf')}"],
                        [":50", "zehn <b>vor</b> h+1", f"zehn vor fünf {_spk('zehn vor fünf')}"],
                        [":55", "fünf <b>vor</b> h+1", f"fünf vor fünf {_spk('fünf vor fünf')}"],
                    ],
                )}
            </div>
        </div>

        <div>
            <h3 class="text-base font-extrabold text-indigo-900">5.4. 7 ví dụ trên bảng giảng (đã chuẩn hóa số giờ &amp; lời dịch)</h3>
            {_tbl(
                ["Giờ", "Chính thức (formell) (🔊)", "Thông dụng (informell) (🔊)"],
                [
                    ["<b>1:30</b>", f"<b>ein Uhr dreißig</b> {_spk('ein Uhr dreißig')}", f"halb zwei {_spk('halb zwei')}"],
                    ["<b>4:55</b> (5h kém 5)", f"vier Uhr fünfundfünfzig {_spk('vier Uhr fünfundfünfzig')}", f"fünf vor fünf {_spk('fünf vor fünf')}"],
                    ["<b>6:10</b>", f"sechs Uhr zehn {_spk('sechs Uhr zehn')}", f"zehn nach sechs {_spk('zehn nach sechs')}"],
                    ["<b>9:20</b>", f"neun Uhr zwanzig {_spk('neun Uhr zwanzig')}", f"zwanzig nach neun / zehn vor halb zehn {_spk('zwanzig nach neun')}"],
                    ["<b>3:45</b> (4h kém 15)", f"drei Uhr fünfundvierzig {_spk('drei Uhr fünfundvierzig')}", f"Viertel vor vier {_spk('Viertel vor vier')}"],
                    ["<b>7:25</b>", f"sieben Uhr fünfundzwanzig {_spk('sieben Uhr fünfundzwanzig')}", f"fünf vor halb acht / fünfundzwanzig nach sieben {_spk('fünf vor halb acht')}"],
                    ["<b>8:35</b>", f"acht Uhr fünfunddreißig {_spk('acht Uhr fünfunddreißig')}", f"fünf nach halb neun / fünfundzwanzig vor neun {_spk('fünf nach halb neun')}"],
                ],
            )}
            <div class="p-3.5 rounded-2xl bg-indigo-50/70 border border-indigo-200 text-xs sm:text-sm space-y-1">
                <div class="font-extrabold text-indigo-900">5.5. Mẹo nhớ và lưu ý {_star_badge()}</div>
                <p>• <b>Chính thức</b> (nhà ga, lịch chiếu phim, công sở) → 24 giờ. <b>Thông dụng</b> (giao tiếp hằng ngày) → 12 giờ.</p>
                <p>• <b>halb + giờ kế tiếp:</b> <i>halb acht</i> = <b>7:30</b> (nửa tiếng trước 8 giờ), tuyệt đối không nhầm thành 8:30.</p>
                <p>• <b>Mitternacht</b> = 0:00, <b>Mittag</b> = 12:00: {_de_ex("Um Mitternacht fängt das Feuerwerk an.")}</p>
            </div>
        </div>

        <div>
            <h3 class="text-base font-extrabold text-rose-800">5.6. 10 lỗi hay gặp (Sai ❌ → Đúng ✅)</h3>
            {_err_tbl([
                ("1", "eins Uhr dreißig", "<b>ein</b> Uhr dreißig", "ein Uhr dreißig", "Trước <code>Uhr</code> dùng <b>ein</b>."),
                ("2", "7:30 = halb sieben", "7:30 = <b>halb acht</b>", "Es ist halb acht.", "<code>halb</code> + giờ kế tiếp."),
                ("3", "3:45 = Viertel nach vier", "3:45 = <b>Viertel vor vier</b>", "Es ist Viertel vor vier.", "45 phút → <code>vor</code> giờ kế tiếp."),
                ("4", "9:20 = zwanzig vor neun", "9:20 = <b>zwanzig nach neun</b>", "Es ist zwanzig nach neun.", "20 phút <b>sau</b> 9 giờ."),
                ("5", "4:55 = fünf nach vier", "4:55 = <b>fünf vor fünf</b>", "Es ist fünf vor fünf.", "Còn 5 phút tới 5 giờ."),
                ("6", "Es ist fünfzehn Viertel.", "Es ist <b>Viertel nach</b> drei.", "Es ist Viertel nach drei.", "<code>Viertel</code> thay cho 15 phút."),
                ("7", "Um wie viel Uhr ist es?", "<b>Wie viel Uhr ist es?</b>", "Wie viel Uhr ist es?", "<code>um</code> dùng cho thời điểm xảy ra sự kiện."),
                ("8", "Der Film fängt in acht Uhr an.", "Der Film fängt <b>um</b> acht Uhr an.", "Der Film fängt um acht Uhr an.", "Giờ dùng giới từ <code>um</code>."),
                ("9", "halb vier = 4:30", "halb vier = <b>3:30</b>", "Es ist halb vier.", "<code>halb vier</code> là nửa tiếng trước 4 giờ."),
                ("10", "13:00 = dreizehn Uhr null", "13:00 = <b>dreizehn Uhr</b>", "Es ist dreizehn Uhr.", "Giờ chẵn không đọc <code>null</code>."),
            ])}
        </div>

        <div id="b14-svg-v5"></div>
    </section>
    """

    # Học phần 6
    text_61 = "Familie Nguyen wohnt in Köln. Ihre Wohnung hat drei Zimmer und eine Küche. Herr Nguyen steht um halb sieben auf. Er macht das Licht an und kocht Kaffee. Seine Frau ruft ihre Mutter an. Um Viertel vor acht holt er seine Tochter ab. Das Mädchen hat um acht Uhr Unterricht. Gestern war Herr Nguyen im Büro. Er hatte viel Arbeit, aber keinen Stress. Am Abend sieht die Familie fern."
    hp6 = f"""
    <section class="p-5 sm:p-7 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-5">
        <div class="flex items-center gap-3 border-b border-slate-100 pb-3">
            <span class="w-9 h-9 rounded-2xl bg-indigo-600 text-white font-black flex items-center justify-center shrink-0">6</span>
            <h2 class="text-xl font-black text-indigo-950">HỌC PHẦN 6: TỔNG HỢP 5 CHỦ ĐIỂM TRONG MỘT NGÀY</h2>
        </div>

        <div class="p-4 rounded-2xl bg-emerald-50/70 border border-emerald-200 space-y-2">
            <div class="flex flex-wrap items-center justify-between gap-2">
                <h3 class="text-base font-extrabold text-emerald-900">6.1. Đoạn văn: „Ein Tag bei Familie Nguyen“</h3>
                {_spk(text_61, "Nghe cả đoạn")}
            </div>
            <p class="text-sm font-bold text-slate-900 leading-relaxed">„{text_61}“</p>
            <p class="text-xs sm:text-sm text-slate-600 italic">Dịch: „Gia đình Nguyễn sống ở Köln. Căn hộ của họ có ba phòng và một nhà bếp. Ông Nguyễn dậy lúc sáu giờ rưỡi. Ông bật đèn và pha cà phê. Vợ ông gọi điện cho mẹ của bà. Lúc tám giờ kém mười lăm ông đón con gái. Cô bé có giờ học lúc tám giờ. Hôm qua ông Nguyễn ở văn phòng. Ông có nhiều việc nhưng không bị căng thẳng. Buổi tối cả gia đình xem tivi.“</p>
        </div>

        {_tbl(
            ["Cụm trong đoạn", "Chủ điểm", "Giải thích"],
            [
                ["Ihre Wohnung hat drei Zimmer", "Possessiv + Akk", "<code>die Wohnung</code> (f) → <b>ihre</b> (của họ); <code>drei Zimmer</code> là tân ngữ số nhiều."],
                ["steht um halb sieben auf", "Trennbar + Uhrzeit", "<code>aufstehen</code> tách; <code>halb sieben</code> = 6:30."],
                ["macht das Licht an", "Trennbar + Akk", "<code>anmachen</code> tách; <code>das Licht</code> (n) Akk."],
                ["Seine Frau ruft ihre Mutter an", "Possessiv + Trennbar", "<code>seine Frau</code> (f); <code>ihre Mutter</code> (f, của bà); <code>anrufen</code>."],
                ["Um Viertel vor acht holt er seine Tochter ab", "Uhrzeit + Trennbar", "7:45; <code>abholen</code> tách; <code>seine Tochter</code> (f)."],
                ["Gestern war Herr Nguyen im Büro", "Präteritum", "<code>er war</code>."],
                ["Er hatte viel Arbeit, aber keinen Stress", "Präteritum + Akk", "<code>er hatte</code>; <code>keinen Stress</code> (m, Akk)."],
                ["Die Familie sieht fern", "Trennbar", "<code>fernsehen</code> → <code>sieht … fern</code>."],
            ],
        )}

        <div>
            <h3 class="text-base font-extrabold text-indigo-900">6.2. Hội thoại tổng hợp: „Am Telefon“</h3>
            {_tbl(
                ["Lượt", "Câu (🔊)", "Dịch"],
                [
                    ["1", "<b>Tom:</b> " + _de_ex("Hallo Mai, wo warst du gestern? Ich habe dich angerufen."), "Chào Mai, hôm qua bạn ở đâu? Mình đã gọi cho bạn."],
                    ["2", "<b>Mai:</b> " + _de_ex("Ich war im Büro. Meine Chefin hatte einen Termin und ich hatte viel Arbeit."), "Mình ở văn phòng. Sếp của mình có cuộc hẹn và mình có nhiều việc."],
                    ["3", "<b>Tom:</b> " + _de_ex("Kommst du heute zur Party mit?"), "Hôm nay bạn có đi dự tiệc cùng không?"],
                    ["4", "<b>Mai:</b> " + _de_ex("Ja. Wann fängt sie an?"), "Có. Khi nào nó bắt đầu?"],
                    ["5", "<b>Tom:</b> " + _de_ex("Um halb neun. Ich hole dich um Viertel nach acht ab."), "Lúc tám giờ rưỡi. Mình đón bạn lúc tám giờ mười lăm."],
                    ["6", "<b>Mai:</b> " + _de_ex("Super! Ich bringe einen Salat mit."), "Tuyệt! Mình mang theo một món salad."],
                ],
            )}
        </div>

        <div id="b14-svg-v6"></div>
    </section>
    """

    # Học phần 7
    text_71 = "Gestern war Samstag. Meine Eltern waren zu Hause. Mein Vater hatte Urlaub, und meine Mutter hatte frei. Unsere Wohnung ist nicht groß, aber unser Garten ist schön. Am Nachmittag besuchen uns unsere Freunde. Sie bringen einen Kuchen mit. Eure Kinder sind auch da."
    text_72_disp = "Der Zug nach Berlin fährt um 7:45 Uhr in Köln ab. Er kommt um 12:15 Uhr in Berlin an. Mein Bruder holt mich vom Bahnhof ab. Wir steigen in Hannover nicht um. Um 11:30 Uhr sehen wir schon die Stadt."
    text_72_tts = "Der Zug nach Berlin fährt um sieben Uhr fünfundvierzig in Köln ab. Er kommt um zwölf Uhr fünfzehn in Berlin an. Mein Bruder holt mich vom Bahnhof ab. Wir steigen in Hannover nicht um. Um elf Uhr dreißig sehen wir schon die Stadt."
    hp7 = f"""
    <section class="p-5 sm:p-7 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-5">
        <div class="flex items-center gap-3 border-b border-slate-100 pb-3">
            <span class="w-9 h-9 rounded-2xl bg-indigo-600 text-white font-black flex items-center justify-center shrink-0">7</span>
            <h2 class="text-xl font-black text-indigo-950">HỌC PHẦN 7: ĐỌC HIỂU BỔ SUNG (DỊCH &amp; AUDIO)</h2>
        </div>

        <div class="p-4 rounded-2xl bg-sky-50/70 border border-sky-200 space-y-2">
            <div class="flex flex-wrap items-center justify-between gap-2">
                <h3 class="text-base font-extrabold text-sky-900">7.1. Văn bản: „Unser Samstag“ (Possessiv + Präteritum)</h3>
                {_spk(text_71, "Nghe đoạn 7.1")}
            </div>
            <p class="text-sm font-bold text-slate-900 leading-relaxed">„{text_71}“</p>
            <p class="text-xs sm:text-sm text-slate-600 italic">Dịch: „Hôm qua là thứ Bảy. Bố mẹ tôi ở nhà. Bố tôi được nghỉ phép, mẹ tôi được nghỉ làm. Căn hộ của chúng tôi không rộng nhưng khu vườn của chúng tôi đẹp. Buổi chiều bạn bè đến thăm chúng tôi. Họ mang theo một chiếc bánh. Con cái của các bạn cũng ở đó.“</p>
            <p class="text-xs text-slate-600">💡 Ghi chú: „besuchen uns“ dùng đại từ Akkusativ <code>uns</code> và động từ <code>besuchen</code> <b>không</b> tách (tiền tố <code>be-</code>).</p>
        </div>

        <div class="p-4 rounded-2xl bg-amber-50/70 border border-amber-200 space-y-2">
            <div class="flex flex-wrap items-center justify-between gap-2">
                <h3 class="text-base font-extrabold text-amber-900">7.2. Văn bản: „Der Zug nach Berlin“ (Trennbar + Uhrzeit)</h3>
                {_spk(text_72_tts, "Nghe đoạn 7.2")}
            </div>
            <p class="text-sm font-bold text-slate-900 leading-relaxed">„{text_72_disp}“</p>
            <p class="text-xs sm:text-sm text-slate-600 italic">Dịch: „Chuyến tàu đi Berlin khởi hành lúc 7:45 ở Köln. Nó đến Berlin lúc 12:15. Anh trai tôi đón tôi ở nhà ga. Chúng tôi không đổi tàu ở Hannover. Lúc 11:30 chúng tôi đã nhìn thấy thành phố.“</p>
            <p class="text-xs text-slate-600">🔊 Đọc giờ bằng chữ: <i>sieben Uhr fünfundvierzig · zwölf Uhr fünfzehn · elf Uhr dreißig</i>.</p>
        </div>
    </section>
    """

    # Học phần 8
    hp8 = f"""
    <section class="p-5 sm:p-7 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-4">
        <div class="flex items-center gap-3 border-b border-slate-100 pb-3">
            <span class="w-9 h-9 rounded-2xl bg-indigo-600 text-white font-black flex items-center justify-center shrink-0">8</span>
            <h2 class="text-xl font-black text-indigo-950">HỌC PHẦN 8: BẢNG TỔNG HỢP GHI NHỚ NHANH (CHEAT SHEET)</h2>
        </div>

        {_tbl(
            ["Chủ điểm", "Ghi nhớ cốt lõi"],
            [
                ["<b>Akkusativ</b>", "Tân ngữ trực tiếp (<code>Wen/Was?</code>). Chỉ <b>giống đực</b> đổi: <code>der→den</code>, <code>ein→einen</code>, <code>kein→keinen</code>."],
                ["<b>FUDGO</b>", "<code>für, um, durch, gegen, ohne</code> luôn đi với Akkusativ."],
                ["<b>Possessiv (Nom)</b>", "<code>mein, dein, sein, ihr, unser, euer, ihr, Ihr</code>. Danh từ <b>f / PL</b> → thêm <b>e</b>; <code>euer → eure</code>."],
                ["<b>Chủ sở hữu ↔ Vật</b>", "<b>Chủ sở hữu</b> quyết định từ gốc; <b>vật bị sở hữu</b> quyết định đuôi."],
                ["<b>Trennbare Verben</b>", "<code>S + V (chia) + … + Tiền tố</code>. Câu hỏi: <code>V + S + … + Tiền tố?</code>"],
                ["<b>Tiền tố thường gặp</b>", "Tách: <code>an, ab, auf, aus, ein, mit, zu, vor, fern, zurück, um</code>. Không tách: <code>be-, ver-, ent-, er-, ge-</code>."],
                ["<b>Präteritum</b>", "<code>hatte, hattest, hatte, hatten, hattet, hatten</code> · <code>war, warst, war, waren, wart, waren</code>."],
                ["<b>Uhrzeit formell</b>", "Hệ 24 giờ: <code>ein Uhr dreißig</code> (không dùng eins Uhr), <code>dreizehn Uhr fünfzehn</code>."],
                ["<b>Uhrzeit informell</b>", "<code>nach / vor / halb / Viertel</code>; <b>halb</b> = nửa tiếng <b>trước</b> giờ kế tiếp."],
            ],
        )}
    </section>
    """

    banner = """
    <div class="p-6 sm:p-8 rounded-3xl bg-gradient-to-br from-indigo-700 via-blue-700 to-emerald-800 text-white shadow-xl relative overflow-hidden">
        <div class="relative z-10 space-y-3">
            <span class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-white/20 backdrop-blur-md text-amber-200 text-xs font-black uppercase tracking-wider">
                ÔN TẬP A1 · AKKUSATIV · POSSESSIV · TRENNBARE VERBEN · PRÄTERITUM · UHRZEIT (BÀI 14)
            </span>
            <h1 class="text-2xl sm:text-4xl font-black text-white tracking-tight">
                Ôn tập A1: Akkusativ, Mạo từ sở hữu, Động từ tách, Präteritum &amp; Giờ giấc
            </h1>
            <p class="text-blue-100 text-sm sm:text-base font-normal max-w-3xl leading-relaxed">
                Tổng hệ thống ngữ pháp trọng tâm A1 gồm 5 chủ điểm cốt lõi, 8 học phần lý thuyết chuẩn hóa kèm âm thanh de-DE, 6 sơ đồ SVG tương tác, 50 thẻ danh từ và 150 bài tập 18 dạng + Bộ sinh đề ngẫu nhiên vô hạn.
            </p>
            <div class="pt-2 flex flex-wrap gap-2 text-xs font-bold">
                <span class="px-3 py-1.5 rounded-xl bg-blue-500/30 border border-blue-200/40 whitespace-nowrap">🟦 Akkusativ (C4)</span>
                <span class="px-3 py-1.5 rounded-xl bg-rose-500/30 border border-rose-200/40 whitespace-nowrap">🎡 Possessivartikel</span>
                <span class="px-3 py-1.5 rounded-xl bg-emerald-500/30 border border-emerald-200/40 whitespace-nowrap">✂️ Trennbare Verben</span>
                <span class="px-3 py-1.5 rounded-xl bg-amber-500/30 border border-amber-200/40 whitespace-nowrap">⏳ Präteritum (haben/sein)</span>
                <span class="px-3 py-1.5 rounded-xl bg-purple-500/30 border border-purple-200/40 whitespace-nowrap">🕒 Uhrzeit (24h &amp; 12h)</span>
            </div>
        </div>
    </div>
    """

    return f'<div class="space-y-8 text-slate-700 leading-relaxed font-sans">{banner}{hp1}{hp2}{hp3}{hp4}{hp5}{hp6}{hp7}{hp8}</div>'


def _mc(q_num, prompt, options, correct_answer, translation, explanation, audio_text, extra=None):
    ex = {"audio_text": audio_text, "translation": translation}
    if extra:
        ex.update(extra)
    return {
        "exercise_type": "trac_nghiem",
        "question": f"Câu {q_num}: {prompt}",
        "options": options,
        "correct_answer": correct_answer,
        "explanation": explanation,
        "exp_reward": 15,
        "extra_data": ex,
    }


def _blank(q_num, prompt, correct_answer, translation, explanation, audio_text, accepted=None):
    acc = accepted if accepted is not None else [correct_answer]
    return {
        "exercise_type": "dien_khuyet",
        "question": f"Câu {q_num}: {prompt}",
        "options": [],
        "correct_answer": correct_answer,
        "explanation": explanation,
        "exp_reward": 15,
        "extra_data": {
            "audio_text": audio_text,
            "accepted_answers": acc,
            "translation": translation,
        },
    }


def _build_exercises():
    exs = []

    # NHÓM 1: TRẮC NGHIỆM (Q1 -> Q16)
    exs.append(_mc(1, "Chọn mạo từ đúng:\n„Mein Bruder kauft ___ Fahrrad.“", ["einen", "eine", "ein", "einer"], "ein", "Anh trai tôi mua một chiếc xe đạp.", "das Fahrrad là giống trung; ở Akkusativ giống trung không đổi → **ein** Fahrrad.", "Mein Bruder kauft ein Fahrrad."))
    exs.append(_mc(2, "Chọn mạo từ đúng:\n„Mai und Lan sehen heute ___ Film im Kino.“", ["ein", "einen", "eine", "einem"], "einen", "Hôm nay Mai và Lan xem một bộ phim ở rạp.", "der Film là giống đực, làm tân ngữ của sehen → Akkusativ → **einen** Film.", "Mai und Lan sehen heute einen Film im Kino."))
    exs.append(_mc(3, "Chọn mạo từ đúng:\n„Brauchst du ___ Tasche für die Schule?“", ["einen", "eine", "ein", "keinen"], "eine", "Bạn có cần một chiếc túi để đi học không?", "die Tasche là giống cái, Akkusativ không đổi → **eine** Tasche.", "Brauchst du eine Tasche für die Schule?"))
    exs.append(_mc(4, "Chọn từ đúng:\n„Das ist Anna. ___ Tochter heißt Lisa.“", ["Ihr", "Ihre", "Sein", "Seine"], "Ihre", "Đây là Anna. Con gái của cô ấy tên là Lisa.", "Chủ sở hữu là Anna (sie → ihr); die Tochter giống cái → thêm e → **Ihre** Tochter.", "Das ist Anna. Ihre Tochter heißt Lisa."))
    exs.append(_mc(5, "Chọn từ đúng:\n„Tom hat einen Hund. ___ Hund ist sehr groß.“", ["Ihr", "Sein", "Seine", "Mein"], "Sein", "Tom có một con chó. Con chó của anh ấy rất to.", "Chủ sở hữu là Tom (er → sein); der Hund giống đực → không thêm e → **Sein** Hund.", "Tom hat einen Hund. Sein Hund ist sehr groß."))
    exs.append(_mc(6, "Chọn từ đúng:\n„Wir wohnen in Hanoi. ___ Wohnung ist klein.“", ["Unser", "Unsere", "Euer", "Eure"], "Unsere", "Chúng tôi sống ở Hà Nội. Căn hộ của chúng tôi nhỏ.", "Chủ sở hữu là wir → unser; die Wohnung giống cái → **Unsere** Wohnung.", "Wir wohnen in Hanoi. Unsere Wohnung ist klein."))
    exs.append(_mc(7, "Chọn từ đúng:\n„Kinder, wo ist ___ Lehrerin?“", ["euer", "eure", "euren", "eures"], "eure", "Các em ơi, cô giáo của các em đâu rồi?", "Chủ sở hữu là ihr → euer; die Lehrerin giống cái → thêm e và bỏ e giữa → **eure** Lehrerin.", "Kinder, wo ist eure Lehrerin?"))
    exs.append(_mc(8, "Chọn câu đúng (động từ anrufen):", ["Ich anrufe meine Mutter.", "Ich rufe meine Mutter an.", "Ich rufe an meine Mutter.", "Ich an rufe meine Mutter."], "Ich rufe meine Mutter an.", "Tôi gọi điện cho mẹ tôi.", "Động từ gốc rufe ở vị trí 2, tiền tố an xuống cuối câu → **Ich rufe meine Mutter an.**", "Ich rufe meine Mutter an."))
    exs.append(_mc(9, "Chọn câu đúng (động từ einkaufen):", ["Wir kaufen heute im Supermarkt ein.", "Wir einkaufen heute im Supermarkt.", "Wir kaufen ein heute im Supermarkt.", "Wir ein kaufen heute im Supermarkt."], "Wir kaufen heute im Supermarkt ein.", "Hôm nay chúng tôi đi mua sắm ở siêu thị.", "Tiền tố ein phải đứng cuối câu → **Wir kaufen heute im Supermarkt ein.**", "Wir kaufen heute im Supermarkt ein."))
    exs.append(_mc(10, "Chọn dạng đúng:\n„Gestern ___ ich sehr müde.“", ["bin", "war", "hatte", "warst"], "war", "Hôm qua tôi rất mệt.", "gestern → quá khứ; sein ngôi ich ở Präteritum là **war**.", "Gestern war ich sehr müde."))
    exs.append(_mc(11, "Chọn dạng đúng:\n„Letzte Woche ___ wir keinen Unterricht.“", ["haben", "hatte", "hatten", "hattet"], "hatten", "Tuần trước chúng tôi không có giờ học.", "letzte Woche → quá khứ; haben ngôi wir ở Präteritum là **hatten**.", "Letzte Woche hatten wir keinen Unterricht."))
    exs.append(_mc(12, "Chọn dạng đúng:\n„Wo ___ ihr gestern Abend?“", ["waren", "wart", "warst", "seid"], "wart", "Tối qua các bạn đã ở đâu?", "sein ngôi ihr ở Präteritum là **wart**.", "Wo wart ihr gestern Abend?"))
    exs.append(_mc(13, "Đọc giờ 07:30 theo cách thông dụng (informell):", ["halb sieben", "halb acht", "Viertel nach sieben", "halb sechs"], "halb acht", "Bảy giờ ba mươi (bảy giờ rưỡi).", "halb + giờ kế tiếp: 7:30 là nửa tiếng trước 8 giờ → **halb acht**.", "Es ist halb acht."))
    exs.append(_mc(14, "Đọc giờ 15:45 theo cách thông dụng (informell):", ["Viertel nach drei", "Viertel vor drei", "Viertel vor vier", "halb vier"], "Viertel vor vier", "Ba giờ bốn mươi lăm (bốn giờ kém mười lăm).", "15:45 = 3:45 chiều → còn 15 phút nữa đến 4 giờ → **Viertel vor vier**.", "Es ist Viertel vor vier."))
    exs.append(_mc(15, "Đọc giờ 17:20 theo cách chính thức (formell):", ["siebzehn Uhr zwanzig", "zwanzig vor sechs", "halb sechs", "siebzehn Uhr zwölf"], "siebzehn Uhr zwanzig", "Mười bảy giờ hai mươi.", "Cách chính thức đọc số giờ + Uhr + số phút → **siebzehn Uhr zwanzig**.", "Es ist siebzehn Uhr zwanzig."))
    exs.append(_mc(16, "Chọn từ đúng:\n„Lan hat zwei Brüder. ___ Brüder sind Studenten.“", ["Ihr", "Ihre", "Sein", "Seine"], "Ihre", "Lan có hai người anh trai. Các anh trai của cô ấy là sinh viên.", "Lan là nữ → ihr; die Brüder là số nhiều → thêm e → **Ihre** Brüder.", "Lan hat zwei Brüder. Ihre Brüder sind Studenten."))

    # NHÓM 2: ĐIỀN KHUYẾT (Q17 -> Q32)
    exs.append(_blank(17, "Điền mạo từ bất định:\n„Ich lese ___ Zeitung.“", "eine", "Tôi đọc một tờ báo.", "die Zeitung giống cái, Akkusativ không đổi → **eine** Zeitung.", "Ich lese eine Zeitung."))
    exs.append(_blank(18, "Điền mạo từ bất định:\n„Mein Opa isst jeden Morgen ___ Apfel.“", "einen", "Ông tôi ăn một quả táo mỗi sáng.", "der Apfel giống đực, tân ngữ của essen → Akkusativ → **einen** Apfel.", "Mein Opa isst jeden Morgen einen Apfel."))
    exs.append(_blank(19, "Điền mạo từ phủ định:\n„Wir haben ___ Auto.“ (không có xe)", "kein", "Chúng tôi không có ô tô.", "das Auto giống trung → Akkusativ của kein không đổi → **kein** Auto.", "Wir haben kein Auto."))
    exs.append(_blank(20, "Điền mạo từ phủ định:\n„Sie brauchen ___ Tisch.“ (họ không cần cái bàn)", "keinen", "Họ không cần cái bàn nào.", "der Tisch giống đực, Akkusativ → kein → **keinen** Tisch.", "Sie brauchen keinen Tisch."))
    exs.append(_blank(21, "Điền mạo từ bất định:\n„Ich suche ___ Lampe für mein Zimmer.“", "eine", "Tôi tìm một chiếc đèn cho phòng của tôi.", "die Lampe giống cái → **eine** Lampe.", "Ich suche eine Lampe für mein Zimmer."))
    exs.append(_blank(22, "Điền mạo từ sở hữu:\n„Du hast ein Fahrrad. ___ Fahrrad ist neu.“", "Dein", "Bạn có một chiếc xe đạp. Chiếc xe đạp của bạn còn mới.", "Chủ sở hữu là du → dein; das Fahrrad giống trung → không thêm e → **Dein** Fahrrad.", "Du hast ein Fahrrad. Dein Fahrrad ist neu."))
    exs.append(_blank(23, "Điền mạo từ sở hữu:\n„Maria und Tom haben ein Haus. ___ Haus ist groß.“", "Ihr", "Maria và Tom có một ngôi nhà. Ngôi nhà của họ rộng.", "Chủ sở hữu là sie (họ) → ihr; das Haus giống trung → **Ihr** Haus.", "Maria und Tom haben ein Haus. Ihr Haus ist groß."))
    exs.append(_blank(24, "Điền mạo từ sở hữu:\n„Ich habe zwei Schwestern. ___ Schwestern wohnen in Berlin.“", "Meine", "Tôi có hai chị em gái. Các chị em gái của tôi sống ở Berlin.", "Chủ sở hữu là ich → mein; die Schwestern số nhiều → thêm e → **Meine** Schwestern.", "Ich habe zwei Schwestern. Meine Schwestern wohnen in Berlin."))
    exs.append(_blank(25, "Điền mạo từ sở hữu:\n„Herr Weber, ist das ___ Tasche?“", "Ihre", "Ông Weber, đây có phải túi của ông không?", "Gọi lịch sự Sie → Ihr (viết hoa); die Tasche giống cái → **Ihre** Tasche.", "Herr Weber, ist das Ihre Tasche?"))
    exs.append(_blank(26, "Điền mạo từ sở hữu:\n„Wir haben einen Garten. ___ Garten ist schön.“", "Unser", "Chúng tôi có một khu vườn. Khu vườn của chúng tôi đẹp.", "Chủ sở hữu là wir → unser; der Garten giống đực → **Unser** Garten.", "Wir haben einen Garten. Unser Garten ist schön."))
    exs.append(_blank(27, "Điền tiền tố tách:\n„Wir rufen unsere Oma jeden Sonntag ___.“ (anrufen)", "an", "Chủ nhật nào chúng tôi cũng gọi điện cho bà.", "anrufen tách thành rufen … an; tiền tố **an** đứng cuối câu.", "Wir rufen unsere Oma jeden Sonntag an."))
    exs.append(_blank(28, "Chia động từ abfahren:\n„Der Bus ___ um 7:40 Uhr ab.“", "fährt", "Xe buýt khởi hành lúc 7:40.", "Ngôi er/sie/es của fahren đổi a → ä → **fährt** … ab.", "Der Bus fährt um sieben Uhr vierzig ab."))
    exs.append(_blank(29, "Chia động từ mitbringen:\n„Du ___ heute Abend den Kuchen mit.“", "bringst", "Tối nay bạn mang chiếc bánh theo nhé.", "Ngôi du → gốc bring + -st → **bringst** … mit.", "Du bringst heute Abend den Kuchen mit."))
    exs.append(_blank(30, "Chia haben ở Präteritum:\n„Mein Opa ___ früher einen Hund.“", "hatte", "Trước đây ông tôi có một con chó.", "früher → quá khứ; haben ngôi er ở Präteritum là **hatte**.", "Mein Opa hatte früher einen Hund."))
    exs.append(_blank(31, "Chia sein ở Präteritum:\n„Ihr ___ gestern nicht in der Schule.“", "wart", "Hôm qua các bạn không ở trường.", "sein ngôi ihr ở Präteritum là **wart**.", "Ihr wart gestern nicht in der Schule."))
    exs.append(_blank(32, "Chia haben ở Präteritum:\n„Die Kinder ___ am Montag Fieber.“", "hatten", "Thứ Hai bọn trẻ bị sốt.", "die Kinder = sie (họ) → Präteritum của haben là **hatten**.", "Die Kinder hatten am Montag Fieber."))

    # NHÓM 3: DỊCH TỪ VIỆT -> ĐỨC (Q33 -> Q38)
    for q_n, vi, ans, acc, pl_note in [
        (33, "bảo tàng", "das Museum", ["das Museum", "Museum"], "Bảo tàng là **das Museum** (số nhiều: die Museen)."),
        (34, "bức thư", "der Brief", ["der Brief", "Brief"], "Bức thư là **der Brief** (số nhiều: die Briefe)."),
        (35, "cái ô", "der Regenschirm", ["der Regenschirm", "Regenschirm"], "Cái ô là **der Regenschirm** (số nhiều: die Regenschirme)."),
        (36, "phòng ngủ", "das Schlafzimmer", ["das Schlafzimmer", "Schlafzimmer"], "Phòng ngủ là **das Schlafzimmer** (số nhiều: die Schlafzimmer)."),
        (37, "cái tủ", "der Schrank", ["der Schrank", "Schrank"], "Cái tủ là **der Schrank** (số nhiều: die Schränke)."),
        (38, "căn hộ", "die Wohnung", ["die Wohnung", "Wohnung"], "Căn hộ là **die Wohnung** (số nhiều: die Wohnungen)."),
    ]:
        exs.append({
            "exercise_type": "dich_nghia_vd",
            "question": f"Câu {q_n}: Dịch sang tiếng Đức (kèm mạo từ): „{vi}“",
            "options": [],
            "correct_answer": ans,
            "explanation": pl_note,
            "exp_reward": 15,
            "extra_data": {
                "audio_text": ans,
                "accepted_answers": acc,
                "translation": f"{vi} = {ans}",
            },
        })

    # NHÓM 4: DỊCH TỪ / CÂU NGẮN ĐỨC -> VIỆT (Q39 -> Q44)
    for q_n, de, ans, acc, trans, expl, tts in [
        (39, "abholen", "đón (ai đó)", ["đón", "đón ai đó", "đi đón"], "abholen = đón (ai đó)", "abholen = ab + holen, nghĩa là **đón**; ví dụ Wir holen die Kinder ab.", "abholen"),
        (40, "anfangen", "bắt đầu", ["bắt đầu"], "anfangen = bắt đầu", "anfangen (fängt … an) nghĩa là **bắt đầu**; ví dụ Der Kurs fängt um neun Uhr an.", "anfangen"),
        (41, "aufhören", "dừng lại, kết thúc", ["dừng", "kết thúc", "ngừng", "dừng lại", "dừng lại, kết thúc"], "aufhören = dừng lại, kết thúc", "aufhören (hört … auf) nghĩa là **dừng lại, kết thúc**; ví dụ Das Fest hört um elf Uhr auf.", "aufhören"),
        (42, "mitbringen", "mang theo", ["mang theo", "mang đến", "mang theo cùng"], "mitbringen = mang theo", "mitbringen = mit + bringen, nghĩa là **mang theo**; ví dụ Tom bringt Brot mit.", "mitbringen"),
        (43, "halb drei", "hai giờ rưỡi (2:30)", ["hai giờ rưỡi", "2 giờ rưỡi", "2:30", "hai giờ ba mươi", "2 giờ 30"], "halb drei = hai giờ rưỡi (2:30)", "halb + giờ kế tiếp: **halb drei** là nửa tiếng trước 3 giờ, tức 2:30.", "halb drei"),
        (44, "Wo warst du gestern?", "Hôm qua bạn đã ở đâu?", ["Hôm qua bạn đã ở đâu?", "Hôm qua bạn ở đâu?", "Bạn đã ở đâu hôm qua?"], "Hôm qua bạn đã ở đâu?", "Wo warst du gestern? dùng sein ngôi du ở Präteritum (**warst**) với gestern.", "Wo warst du gestern?"),
    ]:
        exs.append({
            "exercise_type": "dich_nghia_dv",
            "question": f"Câu {q_n}: Dịch sang tiếng Việt: „{de}“",
            "options": [],
            "correct_answer": ans,
            "explanation": expl,
            "exp_reward": 15,
            "extra_data": {
                "audio_text": tts,
                "accepted_answers": acc,
                "translation": trans,
            },
        })

    # NHÓM 5: NỐI Ô (Q45 -> Q52)
    noi_o_specs = [
        (45, "Nối chủ ngữ với mạo từ sở hữu gốc tương ứng:", [("ich", "mein"), ("du", "dein"), ("wir", "unser"), ("ihr", "euer")], "tôi – của tôi | bạn – của bạn | chúng tôi – của chúng tôi | các bạn – của các bạn", "ich → **mein**, du → **dein**, wir → **unser**, ihr → **euer**."),
        (46, "Nối chủ sở hữu + danh từ với cụm mạo từ sở hữu đúng:", [("ich + die Tochter", "meine Tochter"), ("du + der Bruder", "dein Bruder"), ("wir + die Kinder", "unsere Kinder"), ("ihr + das Haus", "euer Haus")], "con gái của tôi | anh trai của bạn | những đứa con của chúng tôi | ngôi nhà của các bạn", "Giống cái và số nhiều thêm e (**meine** Tochter, **unsere** Kinder); giống đực và giống trung không thêm (**dein** Bruder, **euer** Haus)."),
        (47, "Nối dạng Nominativ với dạng Akkusativ tương ứng:", [("ein Apfel", "einen Apfel"), ("eine Suppe", "eine Suppe"), ("ein Bild", "ein Bild"), ("ein Computer", "einen Computer")], "một quả táo | một món súp | một bức tranh | một chiếc máy tính", "Chỉ giống đực đổi (ein → einen): **einen** Apfel, **einen** Computer; giống cái và giống trung giữ nguyên."),
        (48, "Nối động từ tách + ngôi với dạng chia (kèm tiền tố):", [("anrufen + ich", "rufe … an"), ("abholen + du", "holst … ab"), ("mitbringen + er", "bringt … mit"), ("einkaufen + wir", "kaufen … ein")], "tôi gọi điện | bạn đón | anh ấy mang theo | chúng tôi mua sắm", "Động từ gốc chia theo ngôi (**rufe, holst, bringt, kaufen**) và tiền tố (an, ab, mit, ein) đứng cuối câu."),
        (49, "Nối động từ tách bên trái với nghĩa tiếng Việt bên phải:", [("anfangen", "bắt đầu"), ("aufhören", "kết thúc"), ("abholen", "đón"), ("einkaufen", "mua sắm")], "anfangen = bắt đầu | aufhören = kết thúc | abholen = đón | einkaufen = mua sắm", "**anfangen** = bắt đầu, **aufhören** = kết thúc, **abholen** = đón, **einkaufen** = mua sắm."),
        (50, "Nối giờ số với cách đọc thông dụng (informell):", [("8:15", "Viertel nach acht"), ("8:30", "halb neun"), ("8:45", "Viertel vor neun"), ("8:50", "zehn vor neun")], "tám giờ mười lăm | tám giờ rưỡi | tám giờ bốn mươi lăm | tám giờ năm mươi", "8:30 = **halb neun**; 8:45 = **Viertel vor neun**; 8:50 = **zehn vor neun**; 8:15 = **Viertel nach acht**."),
        (51, "Nối giờ số với cách đọc chính thức (formell):", [("10:05", "zehn Uhr fünf"), ("14:30", "vierzehn Uhr dreißig"), ("18:45", "achtzehn Uhr fünfundvierzig"), ("23:10", "dreiundzwanzig Uhr zehn")], "mười giờ năm phút | mười bốn giờ ba mươi | mười tám giờ bốn mươi lăm | hai mươi ba giờ mười", "Cách chính thức đọc số giờ 24h + Uhr + số phút: **vierzehn Uhr dreißig**, **achtzehn Uhr fünfundvierzig**…"),
        (52, "Nối ngôi với dạng Präteritum đúng:", [("du (haben)", "hattest"), ("ihr (sein)", "wart"), ("wir (sein)", "waren"), ("ich (haben)", "hatte")], "bạn có (quá khứ) | các bạn đã ở | chúng tôi đã ở | tôi có (quá khứ)", "du + haben → **hattest**; ihr + sein → **wart**; wir + sein → **waren**; ich + haben → **hatte**."),
    ]
    for q_n, prompt, pairs, trans, expl in noi_o_specs:
        exs.append({
            "exercise_type": "noi_o",
            "question": f"Câu {q_n}: {prompt}",
            "options": [],
            "correct_answer": "; ".join(f"{l}-{r}" for l, r in pairs),
            "explanation": expl,
            "exp_reward": 15,
            "extra_data": {
                "noi_o_pairs": [{"left": l, "right": r} for l, r in pairs],
                "translation": trans,
            },
        })

    # NHÓM 6: ĐIỀN 2 CHỖ TRỐNG TẠO CÂU (Q53 -> Q62)
    dien2_specs = [
        (53, "Điền 2 từ (ngăn cách bởi dấu /):\n„Mein Bruder [1] seine Freundin am Bahnhof [2].“ (abholen)", "holt / ab", "Anh trai tôi đón bạn gái của anh ấy ở nhà ga.", "abholen tách: động từ gốc **holt** (ngôi er, V2) và tiền tố **ab** ở cuối câu → holt / ab.", "Mein Bruder holt seine Freundin am Bahnhof ab."),
        (54, "Điền 2 từ (ngăn cách bởi dấu /):\n„Der Kurs [1] um 9 Uhr [2].“ (anfangen)", "fängt / an", "Khóa học bắt đầu lúc 9 giờ.", "anfangen: ngôi er/sie/es đổi a → ä → **fängt**; tiền tố **an** đứng cuối câu.", "Der Kurs fängt um neun Uhr an."),
        (55, "Điền 2 từ (ngăn cách bởi dấu /):\n„[1] du morgen Brot [2]?“ (einkaufen)", "Kaufst / ein", "Ngày mai bạn có đi mua bánh mì không?", "Câu hỏi Ja/Nein: động từ đứng đầu, ngôi du → **Kaufst**; tiền tố **ein** ở cuối câu.", "Kaufst du morgen Brot ein?"),
        (56, "Điền 2 từ (ngăn cách bởi dấu /):\n„Ihr [1] heute Abend Getränke [2].“ (mitbringen)", "bringt / mit", "Tối nay các bạn mang đồ uống theo nhé.", "Ngôi ihr → gốc bring + -t = **bringt**; tiền tố **mit** ở cuối câu.", "Ihr bringt heute Abend Getränke mit."),
        (57, "Điền 2 từ (ngăn cách bởi dấu /):\n„Lan hat [1] Bruder, und [2] Bruder wohnt in Köln.“", "einen / ihr", "Lan có một người anh trai, và anh trai của cô ấy sống ở Köln.", "der Bruder giống đực, Akkusativ → **einen**; chủ sở hữu là Lan (cô ấy → **ihr**), der Bruder giống đực.", "Lan hat einen Bruder, und ihr Bruder wohnt in Köln."),
        (58, "Điền 2 từ (ngăn cách bởi dấu /):\n„Wir haben [1] Garten. [2] Garten ist klein.“", "einen / Unser", "Chúng tôi có một khu vườn. Khu vườn của chúng tôi nhỏ.", "der Garten giống đực, tân ngữ của haben → **einen**; chủ sở hữu wir → **Unser** Garten.", "Wir haben einen Garten. Unser Garten ist klein."),
        (59, "Điền 2 từ (ngăn cách bởi dấu /):\n„Gestern [1] ich zu Hause, aber meine Eltern [2] im Urlaub.“", "war / waren", "Hôm qua tôi ở nhà, nhưng bố mẹ tôi đi nghỉ.", "ich → **war**; meine Eltern (số nhiều) → **waren**.", "Gestern war ich zu Hause, aber meine Eltern waren im Urlaub."),
        (60, "Điền 2 từ (ngăn cách bởi dấu /):\n„Am Samstag [1] wir viel Arbeit, und [2] ihr frei?“", "hatten / hattet", "Thứ Bảy chúng tôi có nhiều việc, còn các bạn có được nghỉ không?", "wir → **hatten**; ihr → **hattet** (haben ở Präteritum).", "Am Samstag hatten wir viel Arbeit, und hattet ihr frei?"),
        (61, "Điền 2 từ (ngăn cách bởi dấu /):\n„Der Zug fährt um 16:30 Uhr, also um [1] [2].“ (cách nói thông dụng)", "halb / fünf", "Tàu chạy lúc 16:30, tức là lúc bốn rưỡi chiều.", "16:30 = 4:30 chiều → nửa tiếng trước 5 giờ → **halb fünf**.", "Der Zug fährt um sechzehn Uhr dreißig, also um halb fünf."),
        (62, "Điền 2 từ (ngăn cách bởi dấu /):\n„Es ist 9:45. Es ist [1] [2] zehn.“ (cách nói thông dụng)", "Viertel / vor", "Bây giờ là 9:45, tức là mười giờ kém mười lăm.", "9:45 còn 15 phút nữa đến 10 giờ → **Viertel vor** zehn (hoặc viertel / vor).", "Es ist Viertel vor zehn."),
    ]
    for q_n, prompt, ans, trans, expl, tts in dien2_specs:
        exs.append({
            "exercise_type": "dien_tao_cau",
            "question": f"Câu {q_n}: {prompt}",
            "options": [],
            "correct_answer": ans,
            "explanation": expl,
            "exp_reward": 15,
            "extra_data": {
                "audio_text": tts,
                "translation": trans,
            },
        })

    # NHÓM 7: NGHE de-DE VÀ ĐIỀN TỪ (Q63 -> Q72)
    nghe_specs = [
        (63, "Meine Tochter schreibt ___ Brief.", "einen", "Con gái tôi viết một bức thư.", "der Brief giống đực, tân ngữ của schreiben → Akkusativ → **einen** Brief.", "Meine Tochter schreibt einen Brief."),
        (64, "Wir besuchen morgen ___ Museum in Berlin.", "ein", "Ngày mai chúng tôi tham quan một bảo tàng ở Berlin.", "das Museum giống trung → Akkusativ không đổi → **ein** Museum.", "Wir besuchen morgen ein Museum in Berlin."),
        (65, "___ Küche ist modern und sauber.", "Unsere", "Nhà bếp của chúng tôi hiện đại và sạch sẽ.", "Chủ sở hữu wir → unser; die Küche giống cái → thêm e → **Unsere** Küche.", "Unsere Küche ist modern und sauber."),
        (66, "___ Hund ist sehr lieb.", "Euer", "Con chó của các bạn rất ngoan.", "Chủ sở hữu ihr → euer; der Hund giống đực → không thêm e → **Euer** Hund.", "Euer Hund ist sehr lieb."),
        (67, "Der Unterricht fängt um Viertel nach neun ___.", "an", "Giờ học bắt đầu lúc chín giờ mười lăm.", "anfangen tách; tiền tố **an** đứng cuối câu.", "Der Unterricht fängt um Viertel nach neun an."),
        (68, "Holst du mich um halb sieben ___?", "ab", "Bạn đón tôi lúc sáu giờ rưỡi nhé?", "abholen tách: Holst du mich … **ab**; halb sieben = 6:30.", "Holst du mich um halb sieben ab?"),
        (69, "Gestern ___ wir im Kino.", "waren", "Hôm qua chúng tôi đã ở rạp chiếu phim.", "gestern → Präteritum; wir + sein → **waren**.", "Gestern waren wir im Kino."),
        (70, "___ du am Montag Unterricht?", "Hattest", "Thứ Hai bạn có giờ học không?", "Câu hỏi Ja/Nein: động từ đứng đầu; du + haben Präteritum → **Hattest**.", "Hattest du am Montag Unterricht?"),
        (71, "Es ist ___ vor zwölf.", "Viertel", "Bây giờ là mười hai giờ kém mười lăm (11:45).", "**Viertel** vor zwölf = còn 15 phút nữa đến 12 giờ, tức 11:45.", "Es ist Viertel vor zwölf."),
        (72, "Das Konzert endet um ___ Uhr dreißig.", "dreiundzwanzig", "Buổi hòa nhạc kết thúc lúc 23:30.", "23 giờ đọc là **dreiundzwanzig** (đơn vị trước, hàng chục sau).", "Das Konzert endet um dreiundzwanzig Uhr dreißig."),
    ]
    for q_n, blank_sent, ans, trans, expl, tts in nghe_specs:
        # Nghe chép chính tả / nghe điền từ: ở templates/index.html với Bài 14 nghe_dien có full_sentence
        exs.append({
            "exercise_type": "nghe_dien",
            "question": f"Câu {q_n}: Nghe câu tiếng Đức và gõ trọn vẹn câu bạn nghe được (hoặc từ đúng ở chỗ trống):",
            "options": [],
            "correct_answer": tts,
            "explanation": expl,
            "exp_reward": 15,
            "extra_data": {
                "audio_text": tts,
                "display_sentence": blank_sent,
                "full_sentence": tts,
                "dictation_mode": True,
                "accepted_answers": [tts, ans],
                "translation": trans,
            },
        })

    # NHÓM 8: DỊCH CÂU VIỆT -> ĐỨC (Q73 -> Q80)
    dich_vd_specs = [
        (73, "Anh ấy mua một cái bàn.", "Er kauft einen Tisch.", ["Er kauft einen Tisch."], "der Tisch giống đực, tân ngữ Akkusativ → **Er kauft einen Tisch.**"),
        (74, "Tối nay chúng tôi xem một bộ phim.", "Heute Abend sehen wir einen Film.", ["Heute Abend sehen wir einen Film.", "Wir sehen heute Abend einen Film."], "der Film giống đực → **einen Film**; nếu heute Abend đứng đầu thì động từ sehen ở vị trí 2. Câu đúng: **Heute Abend sehen wir einen Film.**"),
        (75, "Bạn gái của tôi có một con mèo.", "Meine Freundin hat eine Katze.", ["Meine Freundin hat eine Katze."], "die Freundin giống cái → **meine** Freundin; die Katze giống cái → **eine Katze**. Câu đúng: **Meine Freundin hat eine Katze.**"),
        (76, "Căn phòng của các bạn rất sáng. (các bạn = ihr)", "Euer Zimmer ist sehr hell.", ["Euer Zimmer ist sehr hell."], "Chủ sở hữu ihr → euer; das Zimmer giống trung → không thêm e → **Euer Zimmer ist sehr hell.**"),
        (77, "Mỗi tối tôi gọi điện cho bà của tôi.", "Ich rufe meine Oma jeden Abend an.", ["Ich rufe meine Oma jeden Abend an.", "Jeden Abend rufe ich meine Oma an."], "anrufen tách → **rufe … an**; die Oma giống cái → **meine Oma**. Câu đúng: **Ich rufe meine Oma jeden Abend an.**"),
        (78, "Buổi hòa nhạc bắt đầu lúc tám giờ.", "Das Konzert fängt um acht Uhr an.", ["Das Konzert fängt um acht Uhr an.", "Um acht Uhr fängt das Konzert an."], "anfangen → **fängt … an**; giờ dùng um: **um acht Uhr**. Câu đúng: **Das Konzert fängt um acht Uhr an.**"),
        (79, "Hôm qua bạn có thời gian không? (bạn = du)", "Hattest du gestern Zeit?", ["Hattest du gestern Zeit?"], "gestern → Präteritum; du + haben → **Hattest du gestern Zeit?**"),
        (80, "Hôm qua các bạn ở trường. (các bạn = ihr)", "Gestern wart ihr in der Schule.", ["Gestern wart ihr in der Schule.", "Ihr wart gestern in der Schule."], "ihr + sein ở Präteritum → **wart**; nếu gestern đứng đầu thì wart ở vị trí 2. Câu đúng: **Gestern wart ihr in der Schule.**"),
    ]
    for q_n, vi, ans, acc, expl in dich_vd_specs:
        exs.append({
            "exercise_type": "dich_cau_vd",
            "question": f"Câu {q_n}: Dịch câu sau sang tiếng Đức:\n„{vi}“",
            "options": [],
            "correct_answer": ans,
            "explanation": expl,
            "exp_reward": 15,
            "extra_data": {
                "audio_text": ans,
                "accepted_answers": acc,
                "translation": vi,
            },
        })

    # NHÓM 9: DỊCH CÂU ĐỨC -> VIỆT (Q81 -> Q88)
    dich_dv_specs = [
        (81, "Ich brauche einen Kuli und ein Buch.", "Tôi cần một cây bút bi và một quyển sách.", ["Tôi cần một cây bút bi và một quyển sách.", "Tôi cần một chiếc bút bi và một cuốn sách."], "brauchen + Akkusativ: **einen Kuli** (der Kuli, m) và **ein Buch** (das Buch, n)."),
        (82, "Sein Haus hat keinen Garten.", "Nhà của anh ấy không có vườn.", ["Nhà của anh ấy không có vườn.", "Ngôi nhà của anh ấy không có khu vườn nào."], "**Sein** Haus = nhà của anh ấy; **keinen Garten** = không có vườn (der Garten, Akk)."),
        (83, "Unsere Eltern holen die Kinder um 17 Uhr ab.", "Bố mẹ chúng tôi đón bọn trẻ lúc 17 giờ.", ["Bố mẹ chúng tôi đón bọn trẻ lúc 17 giờ.", "Bố mẹ chúng tôi đón bọn trẻ lúc năm giờ chiều."], "abholen tách (**holen … ab**); **Unsere** Eltern = bố mẹ của chúng tôi.", "Unsere Eltern holen die Kinder um siebzehn Uhr ab."),
        (84, "Wann fängt der Deutschkurs an? — Um Viertel nach acht.", "Khi nào khóa học tiếng Đức bắt đầu? — Lúc tám giờ mười lăm.", ["Khi nào khóa học tiếng Đức bắt đầu? — Lúc tám giờ mười lăm.", "Khi nào lớp tiếng Đức bắt đầu? — Lúc tám giờ mười lăm."], "anfangen (**fängt … an**); **Viertel nach acht** = 8:15."),
        (85, "Am Sonntag waren wir im Park. Die Kinder hatten viel Spaß.", "Chủ nhật chúng tôi ở công viên. Bọn trẻ đã rất vui.", ["Chủ nhật chúng tôi ở công viên. Bọn trẻ đã rất vui.", "Vào Chủ nhật chúng tôi đã ở công viên. Bọn trẻ rất vui."], "**waren** (wir + sein, quá khứ) và **hatten** (die Kinder + haben, quá khứ); viel Spaß haben = rất vui."),
        (86, "Ihr Mann arbeitet im Büro. Er kommt um halb sieben nach Hause.", "Chồng của cô ấy làm việc ở văn phòng. Anh ấy về nhà lúc sáu giờ rưỡi.", ["Chồng của cô ấy làm việc ở văn phòng. Anh ấy về nhà lúc sáu giờ rưỡi.", "Chồng của bà ấy làm việc ở văn phòng. Anh ấy về nhà lúc sáu giờ rưỡi."], "**Ihr** Mann = chồng của cô ấy (der Mann giống đực); **halb sieben** = 6:30."),
        (87, "Deine Schwester hat einen Computer, aber sie braucht noch eine Tasche.", "Em gái của bạn có một chiếc máy tính nhưng cô ấy vẫn cần một cái túi.", ["Em gái của bạn có một chiếc máy tính nhưng cô ấy vẫn cần một cái túi.", "Chị gái của bạn có một chiếc máy tính nhưng cô ấy vẫn cần một cái túi."], "**Deine** Schwester (die Schwester giống cái → thêm e); **einen Computer** (m, Akk) và **eine Tasche** (f)."),
        (88, "Wo wart ihr am Samstag? Hattet ihr frei?", "Thứ Bảy các bạn đã ở đâu? Các bạn có được nghỉ không?", ["Thứ Bảy các bạn đã ở đâu? Các bạn có được nghỉ không?", "Vào thứ Bảy các bạn ở đâu? Các bạn có được nghỉ không?"], "**wart** (ihr + sein) và **Hattet** (ihr + haben) ở Präteritum; frei haben = được nghỉ."),
    ]
    for item in dich_dv_specs:
        q_n, de, ans, acc, expl = item[:5]
        tts = item[5] if len(item) > 5 else de
        exs.append({
            "exercise_type": "dich_cau_dv",
            "question": f"Câu {q_n}: Dịch câu sau sang tiếng Việt:\n„{de}“",
            "options": [],
            "correct_answer": ans,
            "explanation": expl,
            "exp_reward": 15,
            "extra_data": {
                "audio_text": tts,
                "accepted_answers": acc,
                "translation": ans,
            },
        })

    # NHÓM 10: SẮP XẾP TỪ THÀNH CÂU (Q89 -> Q98)
    sap_xep_specs = [
        (89, "ruft / Meine Mutter / ihre Schwester / an", "Meine Mutter ruft ihre Schwester an.", ["Meine Mutter ruft ihre Schwester an."], "Mẹ tôi gọi điện cho chị / em gái của bà.", "Công thức S + V + … + Tiền tố: **Meine Mutter ruft ihre Schwester an.**", "Meine Mutter ruft ihre Schwester an."),
        (90, "holen / Wir / die Kinder / von der Schule / ab", "Wir holen die Kinder von der Schule ab.", ["Wir holen die Kinder von der Schule ab."], "Chúng tôi đón bọn trẻ từ trường.", "Tiền tố ab ở cuối: **Wir holen die Kinder von der Schule ab.**", "Wir holen die Kinder von der Schule ab."),
        (91, "Kauft / ihr / heute / Obst / ein", "Kauft ihr heute Obst ein?", ["Kauft ihr heute Obst ein?"], "Hôm nay các bạn có đi mua trái cây không?", "Câu hỏi Ja/Nein: động từ đứng đầu, tiền tố ein ở cuối: **Kauft ihr heute Obst ein?**", "Kauft ihr heute Obst ein?"),
        (92, "bringt / Anna / einen Salat / mit", "Anna bringt einen Salat mit.", ["Anna bringt einen Salat mit."], "Anna mang theo một món salad.", "**Anna bringt einen Salat mit.** (mit ở cuối câu; einen Salat: der Salat giống đực, Akk).", "Anna bringt einen Salat mit."),
        (93, "hört / um 22 Uhr / Das Fest / auf", "Das Fest hört um 22 Uhr auf.", ["Das Fest hört um 22 Uhr auf.", "Um 22 Uhr hört das Fest auf.", "Das Fest hört um zweiundzwanzig Uhr auf.", "Um zweiundzwanzig Uhr hört das Fest auf."], "Lễ hội kết thúc lúc 22 giờ.", "**Das Fest hört um 22 Uhr auf.** Nếu trạng ngữ giờ đứng đầu, hört vẫn ở vị trí 2.", "Das Fest hört um zweiundzwanzig Uhr auf."),
        (94, "hat / Euer Haus / keinen Garten", "Euer Haus hat keinen Garten.", ["Euer Haus hat keinen Garten."], "Nhà của các bạn không có vườn.", "**Euer** Haus (giống trung, không thêm e) + hat + **keinen Garten** (der Garten, Akk). Câu đúng: **Euer Haus hat keinen Garten.**", "Euer Haus hat keinen Garten."),
        (95, "ist / Eure Wohnung / groß und hell", "Eure Wohnung ist groß und hell.", ["Eure Wohnung ist groß und hell."], "Căn hộ của các bạn rộng và sáng.", "die Wohnung giống cái → **Eure** Wohnung; ist ở vị trí 2. Câu đúng: **Eure Wohnung ist groß und hell.**", "Eure Wohnung ist groß und hell."),
        (96, "waren / Wir / gestern / in der Stadt", "Wir waren gestern in der Stadt.", ["Wir waren gestern in der Stadt.", "Gestern waren wir in der Stadt."], "Hôm qua chúng tôi ở trong thành phố.", "**Wir waren gestern in der Stadt.** Với gestern đứng đầu: Gestern waren wir in der Stadt.", "Wir waren gestern in der Stadt."),
        (97, "hatte / Der Chef / am Dienstag / viel Stress", "Der Chef hatte am Dienstag viel Stress.", ["Der Chef hatte am Dienstag viel Stress.", "Am Dienstag hatte der Chef viel Stress."], "Thứ Ba sếp bị rất căng thẳng.", "**Der Chef hatte am Dienstag viel Stress.** hatte ở vị trí 2.", "Der Chef hatte am Dienstag viel Stress."),
        (98, "fängt / um halb neun / Der Film / an", "Der Film fängt um halb neun an.", ["Der Film fängt um halb neun an.", "Um halb neun fängt der Film an."], "Bộ phim bắt đầu lúc tám giờ rưỡi.", "**Der Film fängt um halb neun an.** (halb neun = 8:30; an cuối câu).", "Der Film fängt um halb neun an."),
    ]
    for q_n, scrambled, ans, acc, trans, expl, tts in sap_xep_specs:
        exs.append({
            "exercise_type": "sap_xep_cau",
            "question": f"Câu {q_n}: Sắp xếp các từ sau thành câu đúng: {scrambled}",
            "options": [],
            "correct_answer": ans,
            "explanation": expl,
            "exp_reward": 15,
            "extra_data": {
                "audio_text": tts,
                "accepted_answers": acc,
                "translation": trans,
            },
        })

    # NHÓM 11: PHÂN LOẠI der / die / das (Q99 -> Q102)
    gender_specs = [
        (99, [("Film", "der", "bộ phim"), ("Wohnung", "die", "căn hộ"), ("Haus", "das", "ngôi nhà"), ("Schrank", "der", "cái tủ")], "**der Film**, **die Wohnung** (đuôi -ung → giống cái), **das Haus**, **der Schrank**."),
        (100, [("Brief", "der", "bức thư"), ("Suppe", "die", "món súp"), ("Bett", "das", "cái giường"), ("Kuli", "der", "bút bi")], "**der Brief**, **die Suppe** (đuôi -e thường giống cái), **das Bett**, **der Kuli**."),
        (101, [("Küche", "die", "nhà bếp"), ("Museum", "das", "bảo tàng"), ("Apfel", "der", "quả táo"), ("Tochter", "die", "con gái")], "**die Küche**, **das Museum** (đuôi -um → giống trung), **der Apfel**, **die Tochter**."),
        (102, [("Party", "die", "bữa tiệc"), ("Konzert", "das", "buổi hòa nhạc"), ("Computer", "der", "máy tính"), ("Zimmer", "das", "căn phòng")], "**die Party**, **das Konzert**, **der Computer**, **das Zimmer**."),
    ]
    for q_n, rows, expl in gender_specs:
        exs.append({
            "exercise_type": "phan_loai_giong",
            "question": f"Câu {q_n}: Xếp 4 danh từ sau vào đúng mạo từ (der / die / das):",
            "options": [],
            "correct_answer": ", ".join(r[1] for r in rows),
            "explanation": expl,
            "exp_reward": 15,
            "extra_data": {
                "items": [{"word": w, "article": a, "meaning_vi": m} for (w, a, m) in rows],
                "translation": " | ".join(f"{a} {w} = {m}" for (w, a, m) in rows),
            },
        })

    # NHÓM 12: TÌM LỖI VÀ SỬA CÂU (Q103 -> Q112)
    err_ex_specs = [
        (103, "Er kauft ein Hund.", "Er kauft einen Hund.", ["Er kauft einen Hund."], "Anh ấy mua một con chó.", "Lỗi mạo từ Akkusativ: der Hund giống đực → **einen Hund**. Câu đúng: **Er kauft einen Hund.**", "Er kauft einen Hund."),
        (104, "Ich rufe an meine Oma.", "Ich rufe meine Oma an.", ["Ich rufe meine Oma an."], "Tôi gọi điện cho bà của tôi.", "Lỗi vị trí tiền tố: an phải ở cuối câu → **Ich rufe meine Oma an.**", "Ich rufe meine Oma an."),
        (105, "Meine Wohnung sind sehr groß.", "Meine Wohnung ist sehr groß.", ["Meine Wohnung ist sehr groß."], "Căn hộ của tôi rất rộng.", "Lỗi chia động từ: die Wohnung là số ít → **ist** (không phải sind). Câu đúng: **Meine Wohnung ist sehr groß.**", "Meine Wohnung ist sehr groß."),
        (106, "Das ist Maria. Sein Tochter ist fünf.", "Das ist Maria. Ihre Tochter ist fünf.", ["Das ist Maria. Ihre Tochter ist fünf."], "Đây là Maria. Con gái của cô ấy năm tuổi.", "Lỗi mạo từ sở hữu: chủ sở hữu là nữ → ihr, và die Tochter giống cái → **Ihre** Tochter. Câu đúng: **Das ist Maria. Ihre Tochter ist fünf.**", "Das ist Maria. Ihre Tochter ist fünf."),
        (107, "Ich lese eine Buch.", "Ich lese ein Buch.", ["Ich lese ein Buch."], "Tôi đọc một quyển sách.", "Lỗi giống: das Buch giống trung → **ein Buch**. Câu đúng: **Ich lese ein Buch.**", "Ich lese ein Buch."),
        (108, "Wo sind euer Kinder?", "Wo sind eure Kinder?", ["Wo sind eure Kinder?"], "Con cái của các bạn đâu?", "Lỗi đuôi sở hữu: die Kinder là số nhiều → thêm e và bỏ e giữa → **eure** Kinder. Câu đúng: **Wo sind eure Kinder?**", "Wo sind eure Kinder?"),
        (109, "Am Montag warst du Fieber.", "Am Montag hattest du Fieber.", ["Am Montag hattest du Fieber."], "Thứ Hai bạn bị sốt.", "Lỗi chọn động từ: bị sốt = Fieber haben → **hattest** (không dùng warst). Câu đúng: **Am Montag hattest du Fieber.**", "Am Montag hattest du Fieber."),
        (110, "Ihr hattet gestern krank.", "Ihr wart gestern krank.", ["Ihr wart gestern krank."], "Hôm qua các bạn bị ốm.", "Lỗi chọn động từ: bị ốm = krank sein → **wart** (không dùng hattet). Câu đúng: **Ihr wart gestern krank.**", "Ihr wart gestern krank."),
        (111, "Der Kurs fängt um neun Uhr.", "Der Kurs fängt um neun Uhr an.", ["Der Kurs fängt um neun Uhr an."], "Khóa học bắt đầu lúc chín giờ.", "Lỗi thiếu tiền tố: anfangen cần tiền tố **an** ở cuối câu → **Der Kurs fängt um neun Uhr an.**", "Der Kurs fängt um neun Uhr an."),
        (112, "Es ist 8:30 Uhr, also halb acht.", "Es ist 8:30 Uhr, also halb neun.", ["Es ist 8:30 Uhr, also halb neun.", "Es ist acht Uhr dreißig, also halb neun.", "Es ist halb neun.", "halb neun"], "Bây giờ là 8:30, tức là tám giờ rưỡi.", "Lỗi đọc giờ: halb + giờ kế tiếp → 8:30 = **halb neun**. Câu đúng: **Es ist 8:30 Uhr, also halb neun.**", "Es ist acht Uhr dreißig, also halb neun."),
    ]
    for q_n, wrong_s, ans, acc, trans, expl, tts in err_ex_specs:
        exs.append({
            "exercise_type": "tim_loi_sai",
            "question": f"Câu {q_n}: Câu sai: „{wrong_s}“ Hãy viết lại câu đúng.",
            "options": [],
            "correct_answer": ans,
            "explanation": expl,
            "exp_reward": 15,
            "extra_data": {
                "audio_text": tts,
                "accepted_answers": acc,
                "translation": trans,
            },
        })

    # NHÓM 13: ĐỌC HIỂU ĐÚNG / SAI (Q113 -> Q118)
    pass_a = "Lan und ihr Bruder Minh wohnen in Köln. Ihre Wohnung hat zwei Zimmer und eine Küche. Sein Zimmer ist hell, aber ihr Zimmer ist dunkel. Jeden Morgen um Viertel nach sieben ruft Lan ihre Mutter an. Danach kauft sie Brot ein."
    pass_b = "Gestern war Samstag. Wir waren den ganzen Tag zu Hause. Mein Vater hatte keine Arbeit, und meine Schwester hatte Besuch. Um halb vier war ihre Freundin da. Wir hatten viel Spaß."
    for q_n, passage, stmt, ans, trans, expl in [
        (113, pass_a, "Lan und Minh haben ein Haus.", "Falsch", "Lan và Minh có một ngôi nhà.", "**Falsch** — đoạn văn nói họ có một Wohnung (căn hộ) với hai phòng, không phải một ngôi nhà."),
        (114, pass_a, "Lan ruft ihre Mutter um 7:15 Uhr an.", "Richtig", "Lan gọi điện cho mẹ lúc 7:15.", "**Richtig** — Viertel nach sieben = 7:15, và Lan ruft ihre Mutter an."),
        (115, pass_a, "Lans Zimmer ist hell.", "Falsch", "Phòng của Lan sáng.", "**Falsch** — Sein Zimmer ist hell (phòng của Minh sáng), còn ihr Zimmer ist dunkel (phòng của Lan tối)."),
        (116, pass_b, "Der Vater hatte gestern Arbeit.", "Falsch", "Hôm qua người bố có việc làm.", "**Falsch** — đoạn văn viết Mein Vater hatte keine Arbeit: bố **không** có việc."),
        (117, pass_b, "Die Freundin war um 3:30 Uhr da.", "Richtig", "Người bạn có mặt lúc 3:30.", "**Richtig** — Um halb vier war ihre Freundin da; halb vier = 3:30."),
        (118, pass_b, "Die Familie war gestern im Kino.", "Falsch", "Hôm qua cả gia đình ở rạp phim.", "**Falsch** — Wir waren den ganzen Tag zu Hause: cả gia đình ở **nhà**."),
    ]:
        exs.append({
            "exercise_type": "dung_sai",
            "question": f"Câu {q_n}: Đọc đoạn văn và chọn Richtig (Đúng) hoặc Falsch (Sai) cho mệnh đề:\n„{stmt}“",
            "options": ["Richtig", "Falsch"],
            "correct_answer": ans,
            "explanation": expl,
            "exp_reward": 15,
            "extra_data": {
                "passage": passage,
                "audio_text": passage,
                "translation": trans,
            },
        })

    # NHÓM 14: SẮP XẾP HỘI THOẠI (Q119 -> Q122)
    dlg_specs = [
        (
            119,
            "hỏi thăm hôm qua",
            [
                ("A", "Hallo Tim, wo warst du gestern?", "Chào Tim, hôm qua bạn ở đâu?"),
                ("B", "Ich war bei meinem Opa. Er war krank.", "Mình ở nhà ông mình. Ông bị ốm."),
                ("A", "Oh, hatte er Fieber?", "Ồ, ông có bị sốt không?"),
                ("B", "Ja, aber heute ist er wieder gesund.", "Có, nhưng hôm nay ông đã khỏe lại."),
                ("A", "Das freut mich!", "Mình mừng quá!"),
            ],
            [2, 4, 0, 1, 3],  # shuffled order of original indices -> orig 0..4 sit at pos [?]
            "Hỏi (wo warst du) → trả lời (war) → hỏi tiếp (hatte er Fieber) → trả lời → phản hồi. Thứ tự **1 → 2 → 3 → 4 → 5**.",
        ),
        (
            120,
            "chuẩn bị bữa tiệc",
            [
                ("Mai", "Hallo Jan, die Party fängt um acht Uhr an.", "Chào Jan, bữa tiệc bắt đầu lúc tám giờ."),
                ("Jan", "Wer holt Oma ab?", "Ai đón bà?"),
                ("Mai", "Mein Bruder holt sie um halb acht ab.", "Anh trai mình đón bà lúc bảy giờ rưỡi."),
                ("Jan", "Gut. Ich kaufe noch Getränke ein.", "Tốt. Mình đi mua thêm đồ uống."),
                ("Mai", "Und bringst du einen Kuchen mit?", "Và bạn có mang bánh theo không?"),
                ("Jan", "Na klar!", "Dĩ nhiên rồi!"),
            ],
            [3, 0, 5, 1, 4, 2],
            "Thông báo giờ tiệc → hỏi ai đón bà → trả lời → phân công mua đồ → hỏi mang bánh → đồng ý. Thứ tự **1 → 2 → 3 → 4 → 5 → 6**.",
        ),
        (
            121,
            "hỏi giờ",
            [
                ("A", "Entschuldigung, wie spät ist es?", "Xin lỗi, mấy giờ rồi ạ?"),
                ("B", "Es ist zwanzig nach drei.", "Ba giờ hai mươi."),
                ("A", "Danke! Um wie viel Uhr fängt der Film an?", "Cảm ơn! Bộ phim bắt đầu lúc mấy giờ?"),
                ("B", "Um halb vier.", "Lúc ba giờ rưỡi."),
                ("A", "Dann habe ich noch zehn Minuten. Danke!", "Vậy tôi còn mười phút. Cảm ơn!"),
            ],
            [4, 1, 3, 0, 2],
            "Hỏi giờ → trả lời (3:20) → hỏi giờ chiếu → trả lời (3:30) → tính còn 10 phút. Thứ tự **1 → 2 → 3 → 4 → 5**.",
        ),
        (
            122,
            "mua ba lô",
            [
                ("Verkäufer", "Guten Tag! Kann ich Ihnen helfen?", "Chào ngài! Tôi có thể giúp gì ạ?"),
                ("Frau Kim", "Ja, ich suche einen Rucksack für meine Tochter.", "Vâng, tôi tìm một chiếc ba lô cho con gái tôi."),
                ("Verkäufer", "Hier haben wir einen Rucksack. Er kostet vierzig Euro.", "Ở đây chúng tôi có một chiếc ba lô. Nó giá bốn mươi euro."),
                ("Frau Kim", "Gut. Ich nehme ihn. Meine Tochter braucht ihn heute.", "Tốt. Tôi lấy nó. Con gái tôi cần nó hôm nay."),
                ("Verkäufer", "Das macht vierzig Euro, bitte.", "Tổng cộng bốn mươi euro ạ."),
                ("Frau Kim", "Hier, bitte.", "Của ngài đây."),
            ],
            [2, 5, 0, 4, 1, 3],
            "Chào hỏi → nêu nhu cầu → giới thiệu và báo giá → quyết định mua → báo tổng tiền → đưa tiền. Thứ tự **1 → 2 → 3 → 4 → 5 → 6**.",
        ),
    ]
    for q_n, ctx_name, lines, perm, expl in dlg_specs:
        shuffled = [{"id": idx + 1, "speaker": lines[idx][0], "de": lines[idx][1], "vi": lines[idx][2]} for idx in perm]
        seq = [shuffled_pos + 1 for orig_idx in range(len(lines)) for shuffled_pos, it in enumerate(shuffled) if it["id"] == orig_idx + 1]
        exs.append({
            "exercise_type": "hoi_thoai_sap_xep",
            "question": f"Câu {q_n}: Sắp xếp các lượt lời thành hội thoại tự nhiên (Tình huống: {ctx_name}):",
            "options": [],
            "correct_answer": "-".join(str(x) for x in seq),
            "explanation": expl,
            "exp_reward": 15,
            "extra_data": {
                "dialogue_shuffled": shuffled,
                "dialogue_correct_seq": seq,
                "audio_text": " ".join(l[1] for l in lines),
                "translation": " | ".join(f"{l[0]}: {l[2]}" for l in lines),
            },
        })

    # NHÓM 15: 🆕 PHÂN LOẠI NOMINATIV / AKKUSATIV (Q123 -> Q128)
    case_specs = [
        (
            123,
            [
                {"sentence": "Der Lehrer liest ein Buch.", "target_phrase": "Der Lehrer", "case": "Nom", "translation_vi": "Thầy giáo đọc một quyển sách.", "reason_vi": "„Wer liest?“ → Der Lehrer là chủ ngữ (Nominativ)."},
                {"sentence": "Der Lehrer liest ein Buch.", "target_phrase": "ein Buch", "case": "Akk", "translation_vi": "Thầy giáo đọc một quyển sách.", "reason_vi": "„Was liest er?“ → ein Buch là tân ngữ trực tiếp của liest (Akkusativ)."},
                {"sentence": "Wir sehen einen Film.", "target_phrase": "einen Film", "case": "Akk", "translation_vi": "Chúng tôi xem một bộ phim.", "reason_vi": "„Was sehen wir?“ → einen Film là tân ngữ của sehen (Akkusativ)."},
                {"sentence": "Meine Schwester schreibt einen Brief.", "target_phrase": "Meine Schwester", "case": "Nom", "translation_vi": "Chị gái tôi viết một bức thư.", "reason_vi": "„Wer schreibt?“ → Meine Schwester là chủ ngữ (Nominativ)."},
            ],
        ),
        (
            124,
            [
                {"sentence": "Du brauchst eine Jacke.", "target_phrase": "eine Jacke", "case": "Akk", "translation_vi": "Bạn cần một chiếc áo khoác.", "reason_vi": "„Was brauchst du?“ → eine Jacke là tân ngữ của brauchst (Akkusativ)."},
                {"sentence": "Das Kind isst einen Apfel.", "target_phrase": "Das Kind", "case": "Nom", "translation_vi": "Đứa trẻ ăn một quả táo.", "reason_vi": "„Wer isst?“ → Das Kind là chủ ngữ (Nominativ)."},
                {"sentence": "Das Kind isst einen Apfel.", "target_phrase": "einen Apfel", "case": "Akk", "translation_vi": "Đứa trẻ ăn một quả táo.", "reason_vi": "„Was isst das Kind?“ → einen Apfel là tân ngữ của isst (Akkusativ)."},
                {"sentence": "Unsere Eltern besuchen ein Museum.", "target_phrase": "Unsere Eltern", "case": "Nom", "translation_vi": "Bố mẹ chúng tôi tham quan một bảo tàng.", "reason_vi": "„Wer besucht?“ → Unsere Eltern là chủ ngữ (Nominativ)."},
            ],
        ),
        (
            125,
            [
                {"sentence": "Der Hund ist sehr groß.", "target_phrase": "Der Hund", "case": "Nom", "translation_vi": "Con chó rất to.", "reason_vi": "Là chủ ngữ của động từ „ist“ (Nominativ)."},
                {"sentence": "Ich habe einen Hund.", "target_phrase": "einen Hund", "case": "Akk", "translation_vi": "Tôi có một con chó.", "reason_vi": "„Was habe ich?“ → einen Hund là tân ngữ của habe (Akkusativ)."},
                {"sentence": "Ihr Haus hat einen Garten.", "target_phrase": "Ihr Haus", "case": "Nom", "translation_vi": "Nhà của họ có một khu vườn.", "reason_vi": "„Wer/Was hat einen Garten?“ → Ihr Haus là chủ ngữ (Nominativ)."},
                {"sentence": "Sie hat keinen Garten.", "target_phrase": "keinen Garten", "case": "Akk", "translation_vi": "Cô ấy không có vườn.", "reason_vi": "„Was hat sie nicht?“ → keinen Garten là tân ngữ của hat (Akkusativ)."},
            ],
        ),
        (
            126,
            [
                {"sentence": "Heute kauft Tom einen Computer.", "target_phrase": "Tom", "case": "Nom", "translation_vi": "Hôm nay Tom mua một chiếc máy tính.", "reason_vi": "„Wer kauft?“ → Tom là chủ ngữ (Nominativ)."},
                {"sentence": "Heute kauft Tom einen Computer.", "target_phrase": "einen Computer", "case": "Akk", "translation_vi": "Hôm nay Tom mua một chiếc máy tính.", "reason_vi": "„Was kauft Tom?“ → einen Computer là tân ngữ của kauft (Akkusativ)."},
                {"sentence": "Der Computer ist neu.", "target_phrase": "Der Computer", "case": "Nom", "translation_vi": "Chiếc máy tính còn mới.", "reason_vi": "Là chủ ngữ của động từ „ist“ (Nominativ)."},
                {"sentence": "Er braucht kein Handy.", "target_phrase": "kein Handy", "case": "Akk", "translation_vi": "Anh ấy không cần điện thoại.", "reason_vi": "„Was braucht er nicht?“ → kein Handy là tân ngữ của braucht (Akkusativ)."},
            ],
        ),
        (
            127,
            [
                {"sentence": "Euer Zimmer ist hell.", "target_phrase": "Euer Zimmer", "case": "Nom", "translation_vi": "Phòng của các bạn sáng.", "reason_vi": "Là chủ ngữ của động từ „ist“ (Nominativ)."},
                {"sentence": "Ihr habt ein Zimmer.", "target_phrase": "ein Zimmer", "case": "Akk", "translation_vi": "Các bạn có một căn phòng.", "reason_vi": "„Was habt ihr?“ → ein Zimmer là tân ngữ của habt (Akkusativ)."},
                {"sentence": "Wir besuchen unsere Oma.", "target_phrase": "Wir", "case": "Nom", "translation_vi": "Chúng tôi thăm bà của chúng tôi.", "reason_vi": "„Wer besucht?“ → Wir là chủ ngữ (Nominativ)."},
                {"sentence": "Wir besuchen unsere Oma.", "target_phrase": "unsere Oma", "case": "Akk", "translation_vi": "Chúng tôi thăm bà của chúng tôi.", "reason_vi": "„Wen besuchen wir?“ → unsere Oma là tân ngữ của besuchen (Akkusativ)."},
            ],
        ),
        (
            128,
            [
                {"sentence": "Die Party fängt um acht Uhr an.", "target_phrase": "Die Party", "case": "Nom", "translation_vi": "Bữa tiệc bắt đầu lúc tám giờ.", "reason_vi": "„Wer/Was fängt an?“ → Die Party là chủ ngữ (Nominativ)."},
                {"sentence": "Die Freunde holen Lan ab.", "target_phrase": "Lan", "case": "Akk", "translation_vi": "Những người bạn đón Lan.", "reason_vi": "„Wen holen die Freunde ab?“ → Lan là tân ngữ của abholen (Akkusativ)."},
                {"sentence": "Die Freunde holen Lan ab.", "target_phrase": "Die Freunde", "case": "Nom", "translation_vi": "Những người bạn đón Lan.", "reason_vi": "„Wer holt ab?“ → Die Freunde là chủ ngữ (Nominativ)."},
                {"sentence": "Tom bringt eine Pizza mit.", "target_phrase": "eine Pizza", "case": "Akk", "translation_vi": "Tom mang theo một chiếc pizza.", "reason_vi": "„Was bringt Tom mit?“ → eine Pizza là tân ngữ của mitbringen (Akkusativ)."},
            ],
        ),
    ]
    for q_n, items in case_specs:
        ans = ", ".join("Nominativ" if it["case"] == "Nom" else "Akkusativ" for it in items)
        expl = "\n".join(f"{chr(97 + idx)}) {it['reason_vi']}" for idx, it in enumerate(items))
        exs.append({
            "exercise_type": "phan_loai_cach",
            "question": f"Câu {q_n}: Xác định cụm từ in đậm trong 4 câu sau là Nominativ hay Akkusativ:",
            "options": [],
            "correct_answer": ans,
            "explanation": expl,
            "exp_reward": 15,
            "extra_data": {
                "case_pair": "NomAkk",
                "items": items,
                "translation": " | ".join(it["translation_vi"] for it in items),
            },
        })

    # NHÓM 16: 🆕 VIẾT LẠI CÂU VỚI ĐỘNG TỪ TÁCH (Q129 -> Q136)
    trenn_rewrite_specs = [
        (129, "anrufen", "du / deine Oma / heute", "Du rufst deine Oma heute an.", ["Du rufst deine Oma heute an.", "Heute rufst du deine Oma an."], "Hôm nay bạn gọi điện cho bà của bạn.", "Ngôi du → **rufst**; tiền tố **an** xuống cuối câu: **Du rufst deine Oma heute an.**", "Du rufst deine Oma heute an."),
        (130, "abholen", "wir / die Kinder / um 15 Uhr", "Wir holen die Kinder um 15 Uhr ab.", ["Wir holen die Kinder um 15 Uhr ab.", "Um 15 Uhr holen wir die Kinder ab.", "Wir holen die Kinder um fünfzehn Uhr ab.", "Um fünfzehn Uhr holen wir die Kinder ab."], "Chúng tôi đón bọn trẻ lúc 15 giờ.", "Ngôi wir → **holen**; tiền tố **ab** ở cuối: **Wir holen die Kinder um 15 Uhr ab.**", "Wir holen die Kinder um fünfzehn Uhr ab."),
        (131, "einkaufen", "ihr / am Samstag / im Supermarkt", "Ihr kauft am Samstag im Supermarkt ein.", ["Ihr kauft am Samstag im Supermarkt ein.", "Am Samstag kauft ihr im Supermarkt ein."], "Thứ Bảy các bạn đi mua sắm ở siêu thị.", "Ngôi ihr → **kauft**; tiền tố **ein** ở cuối: **Ihr kauft am Samstag im Supermarkt ein.**", "Ihr kauft am Samstag im Supermarkt ein."),
        (132, "mitbringen", "er / seine Gitarre", "Er bringt seine Gitarre mit.", ["Er bringt seine Gitarre mit."], "Anh ấy mang theo cây đàn guitar của anh ấy.", "Ngôi er → **bringt**; die Gitarre giống cái → **seine** Gitarre; tiền tố **mit** ở cuối: **Er bringt seine Gitarre mit.**", "Er bringt seine Gitarre mit."),
        (133, "anfangen", "die Party / am Freitag / um zehn Uhr", "Die Party fängt am Freitag um zehn Uhr an.", ["Die Party fängt am Freitag um zehn Uhr an.", "Am Freitag fängt die Party um zehn Uhr an."], "Bữa tiệc bắt đầu vào thứ Sáu lúc mười giờ.", "Ngôi sie (số ít, die Party) → **fängt** (a → ä); tiền tố **an** ở cuối: **Die Party fängt am Freitag um zehn Uhr an.**", "Die Party fängt am Freitag um zehn Uhr an."),
        (134, "aufhören", "der Regen / am Abend", "Der Regen hört am Abend auf.", ["Der Regen hört am Abend auf.", "Am Abend hört der Regen auf."], "Mưa tạnh vào buổi tối.", "Ngôi er (der Regen) → **hört**; tiền tố **auf** ở cuối: **Der Regen hört am Abend auf.**", "Der Regen hört am Abend auf."),
        (135, "aufmachen", "Frau Kim / die Tür", "Frau Kim macht die Tür auf.", ["Frau Kim macht die Tür auf."], "Bà Kim mở cửa.", "Ngôi sie (Frau Kim) → **macht**; tiền tố **auf** ở cuối: **Frau Kim macht die Tür auf.**", "Frau Kim macht die Tür auf."),
        (136, "zumachen", "ich / das Fenster", "Ich mache das Fenster zu.", ["Ich mache das Fenster zu."], "Tôi đóng cửa sổ.", "Ngôi ich → **mache**; tiền tố **zu** ở cuối: **Ich mache das Fenster zu.**", "Ich mache das Fenster zu."),
    ]
    for q_n, inf, hints, ans, acc, trans, expl, tts in trenn_rewrite_specs:
        exs.append({
            "exercise_type": "viet_lai_dong_tu_tach",
            "question": f"Câu {q_n}: Dùng động từ tách „{inf}“ và gợi ý để viết thành câu hoàn chỉnh:",
            "options": [],
            "correct_answer": ans,
            "explanation": expl,
            "exp_reward": 15,
            "extra_data": {
                "infinitive": inf,
                "hints": hints,
                "accepted_answers": acc,
                "audio_text": tts,
                "translation": trans,
            },
        })

    # NHÓM 17: 🆕 NHÌN ĐỒNG HỒ CHỌN CÁCH ĐỌC (Q137 -> Q142)
    clock_mc_specs = [
        (137, 9, 20, "informell", ["zwanzig nach neun", "zwanzig vor neun", "halb zehn", "Viertel nach neun"], "zwanzig nach neun", "Chín giờ hai mươi.", "20 phút sau 9 giờ → **zwanzig nach neun** (cũng có thể nói zehn vor halb zehn).", "Es ist zwanzig nach neun."),
        (138, 14, 45, "informell", ["Viertel nach zwei", "Viertel vor zwei", "Viertel vor drei", "halb drei"], "Viertel vor drei", "Hai giờ bốn mươi lăm chiều (ba giờ kém mười lăm).", "14:45 = 2:45 → còn 15 phút nữa đến 3 giờ → **Viertel vor drei**.", "Es ist Viertel vor drei."),
        (139, 6, 35, "informell", ["fünf nach halb sieben", "fünf vor halb sieben", "fünfundzwanzig nach sechs", "halb sechs"], "fünf nach halb sieben", "Sáu giờ ba mươi lăm.", "6:30 là halb sieben, thêm 5 phút → **fünf nach halb sieben** (hoặc fünfundzwanzig vor sieben).", "Es ist fünf nach halb sieben."),
        (140, 18, 50, "formell", ["achtzehn Uhr fünfzig", "achtzehn Uhr fünfzehn", "fünf Uhr achtzehn", "zwanzig nach sechs"], "achtzehn Uhr fünfzig", "Mười tám giờ năm mươi.", "Cách chính thức đọc 24 giờ + phút: **achtzehn Uhr fünfzig**.", "Es ist achtzehn Uhr fünfzig."),
        (141, 12, 30, "informell", ["halb eins", "halb zwölf", "zwölf Uhr drei", "halb zwei"], "halb eins", "Mười hai giờ rưỡi.", "halb + giờ kế tiếp: sau 12 giờ là 1 giờ → **halb eins** (đứng một mình dùng eins).", "Es ist halb eins."),
        (142, 22, 5, "informell", ["fünf nach zehn", "fünf vor zehn", "zehn nach fünf", "zweiundzwanzig Uhr fünfzig"], "fünf nach zehn", "Hai mươi hai giờ năm phút (mười giờ năm phút tối).", "22:05 = 10:05 tối → 5 phút sau 10 giờ → **fünf nach zehn**.", "Es ist fünf nach zehn."),
    ]
    for q_n, h, m, mode, opts, ans, trans, expl, tts in clock_mc_specs:
        mode_vi = "thông dụng (informell)" if mode == "informell" else "chính thức (formell)"
        exs.append({
            "exercise_type": "dong_ho_chon_gio",
            "question": f"Câu {q_n}: Đồng hồ hiện {h:02d}:{m:02d}. Chọn cách đọc {mode_vi}:",
            "options": opts,
            "correct_answer": ans,
            "explanation": expl,
            "exp_reward": 15,
            "extra_data": {
                "hour": h,
                "minute": m,
                "mode": mode,
                "audio_text": tts,
                "translation": trans,
            },
        })

    # NHÓM 18: 🆕 VIẾT GIỜ BẰNG CHỮ (Q143 -> Q150)
    clock_write_specs = [
        (143, 7, 45, "informell", "Viertel vor acht", ["Viertel vor acht", "viertel vor acht", "Es ist Viertel vor acht", "Es ist Viertel vor acht."], "Bảy giờ bốn mươi lăm (tám giờ kém mười lăm).", "7:45 còn 15 phút nữa đến 8 giờ → **Viertel vor acht**.", "Es ist Viertel vor acht."),
        (144, 11, 30, "informell", "halb zwölf", ["halb zwölf", "Es ist halb zwölf", "Es ist halb zwölf."], "Mười một giờ rưỡi.", "halb + giờ kế tiếp (12) → **halb zwölf**.", "Es ist halb zwölf."),
        (145, 15, 10, "informell", "zehn nach drei", ["zehn nach drei", "Es ist zehn nach drei", "Es ist zehn nach drei."], "Ba giờ mười phút chiều.", "15:10 = 3:10 chiều → **zehn nach drei**.", "Es ist zehn nach drei."),
        (146, 8, 25, "informell", "fünf vor halb neun", ["fünf vor halb neun", "fünfundzwanzig nach acht", "Es ist fünf vor halb neun", "Es ist fünfundzwanzig nach acht"], "Tám giờ hai mươi lăm.", "8:25 là 5 phút trước 8:30 → **fünf vor halb neun**; hoặc 25 phút sau 8 giờ → **fünfundzwanzig nach acht**.", "Es ist fünf vor halb neun."),
        (147, 13, 0, "formell", "dreizehn Uhr", ["dreizehn Uhr", "Es ist dreizehn Uhr", "Es ist dreizehn Uhr."], "Mười ba giờ (một giờ chiều).", "Giờ chẵn chính thức: số giờ 24h + Uhr → **dreizehn Uhr**.", "Es ist dreizehn Uhr."),
        (148, 19, 35, "formell", "neunzehn Uhr fünfunddreißig", ["neunzehn Uhr fünfunddreißig", "Es ist neunzehn Uhr fünfunddreißig", "Es ist neunzehn Uhr fünfunddreißig."], "Mười chín giờ ba mươi lăm.", "neunzehn (19) + Uhr + fünfunddreißig (35) → **neunzehn Uhr fünfunddreißig**.", "Es ist neunzehn Uhr fünfunddreißig."),
        (149, 21, 15, "formell", "einundzwanzig Uhr fünfzehn", ["einundzwanzig Uhr fünfzehn", "Es ist einundzwanzig Uhr fünfzehn", "Es ist einundzwanzig Uhr fünfzehn."], "Hai mươi mốt giờ mười lăm.", "einundzwanzig (21) + Uhr + fünfzehn (15) → **einundzwanzig Uhr fünfzehn**.", "Es ist einundzwanzig Uhr fünfzehn."),
        (150, 1, 30, "formell", "ein Uhr dreißig", ["ein Uhr dreißig", "Es ist ein Uhr dreißig", "Es ist ein Uhr dreißig."], "Một giờ ba mươi (một giờ rưỡi).", "Trước Uhr dùng **ein** (không phải eins) → **ein Uhr dreißig**.", "Es ist ein Uhr dreißig."),
    ]
    for q_n, h, m, mode, ans, acc, trans, expl, tts in clock_write_specs:
        mode_vi = "thông dụng (informell)" if mode == "informell" else "chính thức (formell)"
        exs.append({
            "exercise_type": "viet_gio_bang_chu",
            "question": f"Câu {q_n}: Đồng hồ hiện {h:02d}:{m:02d}. Viết cách đọc {mode_vi}:",
            "options": [],
            "correct_answer": ans,
            "explanation": expl,
            "exp_reward": 15,
            "extra_data": {
                "hour": h,
                "minute": m,
                "mode": mode,
                "accepted_answers": acc,
                "audio_text": tts,
                "translation": trans,
            },
        })

    assert len(exs) == 150, f"Expected 150 exercises, got {len(exs)}"
    return exs


def seed_lesson_14():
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
    lesson_id = 28
    lesson_title = "Bài 14: Ôn tập A1 — Akkusativ, Possessivartikel, Trennbare Verben, Präteritum (haben/sein) & Uhrzeit"
    grammar_html = build_grammar_html()

    cursor.execute(
        """
        INSERT OR REPLACE INTO lessons (id, level_id, title, grammar_content)
        VALUES (?, ?, ?, ?);
        """,
        (lesson_id, a1_id, lesson_title, grammar_html),
    )

    # 50 thẻ danh từ chuẩn (25 Chủ đề A + 25 Chủ đề B)
    cursor.execute("DELETE FROM vocabularies WHERE lesson_id = ?;", (lesson_id,))
    vocab_items = [
        # Chủ đề A (1..25)
        ("Garten", "der", "vườn (Pl: die Gärten)", "„Unser Garten ist sehr groß.“ — Khu vườn của chúng tôi rất rộng."),
        ("Wohnung", "die", "căn hộ (Pl: die Wohnungen)", "„Ihre Wohnung hat drei Zimmer.“ — Căn hộ của họ có ba phòng."),
        ("Haus", "das", "ngôi nhà (Pl: die Häuser)", "„Mein Haus hat einen Garten.“ — Nhà tôi có một khu vườn."),
        ("Zimmer", "das", "căn phòng (Pl: die Zimmer)", "„Dein Zimmer ist sehr hell.“ — Phòng của bạn rất sáng."),
        ("Schlafzimmer", "das", "phòng ngủ (Pl: die Schlafzimmer)", "„Unser Schlafzimmer ist klein.“ — Phòng ngủ của chúng tôi nhỏ."),
        ("Küche", "die", "nhà bếp (Pl: die Küchen)", "„Meine Küche ist modern.“ — Nhà bếp của tôi hiện đại."),
        ("Bett", "das", "giường (Pl: die Betten)", "„Das Bett ist neu.“ — Chiếc giường còn mới."),
        ("Schrank", "der", "tủ (Pl: die Schränke)", "„Er braucht einen Schrank.“ — Anh ấy cần một cái tủ."),
        ("Tisch", "der", "cái bàn (Pl: die Tische)", "„Wir kaufen einen Tisch.“ — Chúng tôi mua một cái bàn."),
        ("Stuhl", "der", "cái ghế (Pl: die Stühle)", "„Ich suche einen Stuhl.“ — Tôi tìm một cái ghế."),
        ("Lampe", "die", "cái đèn (Pl: die Lampen)", "„Sie macht die Lampe an.“ — Cô ấy bật đèn lên."),
        ("Bild", "das", "bức tranh (Pl: die Bilder)", "„Ich suche ein Bild.“ — Tôi tìm một bức tranh."),
        ("Computer", "der", "máy tính (Pl: die Computer)", "„Er hat einen Computer.“ — Anh ấy có một chiếc máy tính."),
        ("Kuli", "der", "bút bi (Pl: die Kulis)", "„Dein Kuli ist neu.“ — Cây bút bi của bạn còn mới."),
        ("Heft", "das", "quyển vở (Pl: die Hefte)", "„Ich brauche ein Heft.“ — Tôi cần một quyển vở."),
        ("Buch", "das", "quyển sách (Pl: die Bücher)", "„Ich lese ein Buch.“ — Tôi đọc một quyển sách."),
        ("Brief", "der", "bức thư (Pl: die Briefe)", "„Sie schreibt einen Brief.“ — Cô ấy viết một bức thư."),
        ("Regenschirm", "der", "cái ô (Pl: die Regenschirme)", "„Du brauchst einen Regenschirm.“ — Bạn cần một cái ô."),
        ("Tasche", "die", "cái túi (Pl: die Taschen)", "„Brauchst du eine Tasche?“ — Bạn có cần một cái túi không?"),
        ("Rucksack", "der", "ba lô (Pl: die Rucksäcke)", "„Er kauft einen Rucksack.“ — Anh ấy mua một chiếc ba lô."),
        ("Fahrrad", "das", "xe đạp (Pl: die Fahrräder)", "„Wir haben ein Fahrrad.“ — Chúng tôi có một chiếc xe đạp."),
        ("Auto", "das", "ô tô (Pl: die Autos)", "„Sie haben kein Auto.“ — Họ không có ô tô."),
        ("Foto", "das", "bức ảnh (Pl: die Fotos)", "„Ich mache ein Foto.“ — Tôi chụp một bức ảnh."),
        ("Zeitung", "die", "tờ báo (Pl: die Zeitungen)", "„Er liest eine Zeitung.“ — Anh ấy đọc một tờ báo."),
        ("Museum", "das", "bảo tàng (Pl: die Museen)", "„Ihr besucht ein Museum.“ — Các bạn tham quan một bảo tàng."),
        # Chủ đề B (26..50)
        ("Uhr", "die", "đồng hồ; giờ (Pl: die Uhren)", "„Meine Uhr ist neu.“ — Đồng hồ của tôi còn mới."),
        ("Stunde", "die", "giờ (khoảng thời gian) (Pl: die Stunden)", "„Der Film dauert zwei Stunden.“ — Bộ phim kéo dài hai tiếng."),
        ("Minute", "die", "phút (Pl: die Minuten)", "„Ich brauche zehn Minuten.“ — Tôi cần mười phút."),
        ("Morgen", "der", "buổi sáng (Pl: die Morgen)", "„Am Morgen trinke ich Kaffee.“ — Buổi sáng tôi uống cà phê."),
        ("Mittag", "der", "buổi trưa (Pl: die Mittage)", "„Am Mittag essen wir Suppe.“ — Buổi trưa chúng tôi ăn súp."),
        ("Nachmittag", "der", "buổi chiều (Pl: die Nachmittage)", "„Am Nachmittag habe ich Unterricht.“ — Buổi chiều tôi có giờ học."),
        ("Abend", "der", "buổi tối (Pl: die Abende)", "„Am Abend sehen wir einen Film.“ — Buổi tối chúng tôi xem phim."),
        ("Nacht", "die", "ban đêm (Pl: die Nächte)", "„In der Nacht schlafe ich.“ — Ban đêm tôi ngủ."),
        ("Film", "der", "bộ phim (Pl: die Filme)", "„Der Film fängt um acht Uhr an.“ — Bộ phim bắt đầu lúc tám giờ."),
        ("Konzert", "das", "buổi hòa nhạc (Pl: die Konzerte)", "„Das Konzert ist am Samstag.“ — Buổi hòa nhạc diễn ra vào thứ Bảy."),
        ("Party", "die", "bữa tiệc (Pl: die Partys)", "„Die Party fängt am Samstag an.“ — Bữa tiệc bắt đầu vào thứ Bảy."),
        ("Fest", "das", "lễ hội (Pl: die Feste)", "„Das Fest ist am Sonntag.“ — Lễ hội diễn ra vào Chủ nhật."),
        ("Termin", "der", "cuộc hẹn (Pl: die Termine)", "„Ich habe heute einen Termin.“ — Hôm nay tôi có một cuộc hẹn."),
        ("Urlaub", "der", "kỳ nghỉ phép (Pl: nur Sg.)", "„Mein Chef hat im Mai Urlaub.“ — Sếp tôi nghỉ phép vào tháng Năm."),
        ("Arbeit", "die", "công việc (Pl: nur Sg.)", "„Meine Arbeit fängt um acht Uhr an.“ — Công việc của tôi bắt đầu lúc tám giờ."),
        ("Büro", "das", "văn phòng (Pl: die Büros)", "„Mein Chef war im Büro.“ — Sếp tôi đã ở văn phòng."),
        ("Chef", "der", "ông / bà chủ, sếp (Pl: die Chefs)", "„Unser Chef ist nett.“ — Sếp của chúng tôi tốt bụng."),
        ("Stress", "der", "căng thẳng (Pl: nur Sg.)", "„Wir hatten keinen Stress.“ — Chúng tôi đã không bị căng thẳng."),
        ("Käse", "der", "phô mai (Pl: nur Sg.)", "„Kaufst du den Käse ein?“ — Bạn có mua phô mai không?"),
        ("Kuchen", "der", "bánh ngọt (Pl: die Kuchen)", "„Sie bringt einen Kuchen mit.“ — Cô ấy mang theo một chiếc bánh."),
        ("Apfel", "der", "quả táo (Pl: die Äpfel)", "„Sie isst einen Apfel.“ — Cô ấy ăn một quả táo."),
        ("Suppe", "die", "món súp (Pl: die Suppen)", "„Wir nehmen eine Suppe.“ — Chúng tôi gọi một món súp."),
        ("Mädchen", "das", "cô bé (Pl: die Mädchen)", "„Das Mädchen ist fünf Jahre alt.“ — Cô bé năm tuổi."),
        ("Eltern", "die", "bố mẹ (Pl: nur Pl.)", "„Meine Eltern wohnen in Hue.“ — Bố mẹ tôi sống ở Huế."),
        ("Tochter", "die", "con gái (Pl: die Töchter)", "„Ihre Tochter heißt Maria.“ — Con gái của họ tên là Maria."),
    ]
    for word, art, mean, ex_sent in vocab_items:
        cursor.execute(
            """
            INSERT INTO vocabularies (lesson_id, german_word, article, vietnamese_meaning, example_sentence)
            VALUES (?, ?, ?, ?, ?);
            """,
            (lesson_id, word, art, mean, ex_sent),
        )

    exercises_data = _build_exercises()
    cursor.execute("DELETE FROM exercises WHERE lesson_id = ?;", (lesson_id,))
    for ex in exercises_data:
        options_json = json.dumps(ex["options"], ensure_ascii=False) if ex["options"] else None
        extra_data_json = json.dumps(ex["extra_data"], ensure_ascii=False) if ex["extra_data"] else None
        cursor.execute(
            """
            INSERT INTO exercises (lesson_id, exercise_type, question, options_json, correct_answer, explanation, exp_reward, extra_data)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?);
            """,
            (
                lesson_id,
                ex["exercise_type"],
                ex["question"],
                options_json,
                ex["correct_answer"],
                ex["explanation"],
                ex["exp_reward"],
                extra_data_json,
            ),
        )

    conn.commit()
    print(f"Đã nạp thành công Bài 14 mới: {len(vocab_items)} từ vựng và {len(exercises_data)} bài tập (18 dạng).")
    conn.close()


if __name__ == "__main__":
    seed_lesson_14()
