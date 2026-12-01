# -*- coding: utf-8 -*-
"""
Seed file Bài 13 (A1) — "ÔN TẬP A1" (§2 + §3)
Chủ đề: Mạo từ (Nominativ) · Động từ sein (Präsens & Präteritum) · Quốc gia – Ngôn ngữ · Phương hướng · Câu hỏi – Satzbau
Vị trí: lesson_id = 27 (Bài 13)
Bao gồm: 8 Học phần Lý thuyết + 6 Sơ đồ SVG (V1-V6) + 50 Thẻ Từ vựng + 150 Bài tập độc nhất (18 Dạng bài)
"""

import html
import json
import os
import sys

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from database import get_connection


def _esc_js(text: str) -> str:
    return str(text).replace("\\", "\\\\").replace("'", "\\'")


def _clean_speak(text: str) -> str:
    s = str(text)
    for ch in ['„', '“', '"', '___', '[1]', '[2]', '→', '↔', '⚠️', '✅', '❌']:
        s = s.replace(ch, ' ')
    return " ".join(s.split())


def _spk_btn(speak_text: str, label: str = "🔊") -> str:
    clean = _esc_js(_clean_speak(speak_text))
    return (
        f'<button type="button" onclick="b13_speakGerman(\'{clean}\')" '
        f'class="px-2 py-0.5 rounded-lg bg-slate-100 hover:bg-indigo-100 text-indigo-700 text-xs font-bold cursor-pointer shrink-0 transition" '
        f'title="Nghe phát âm tiếng Đức">{label}</button>'
    )


def _de_quote(text: str) -> str:
    """Wrap closing quote with last word so closing quote never wraps onto its own line."""
    parts = html.escape(text).rsplit(" ", 1)
    if len(parts) == 2:
        return f'„{parts[0]} <span class="whitespace-nowrap">{parts[1]}“</span>'
    return f'<span class="whitespace-nowrap">„{parts[0]}“</span>'


def _table_wrap(headers: list[str], rows_html: str) -> str:
    ths = "".join(f'<th class="px-3.5 py-2.5 font-extrabold text-left">{h}</th>' for h in headers)
    return (
        '<div class="overflow-x-auto rounded-2xl border border-slate-200 bg-white shadow-xs">'
        '<table class="w-full text-left border-collapse text-xs sm:text-sm min-w-[540px]">'
        f'<thead><tr class="bg-slate-100 text-slate-900 border-b border-slate-200">{ths}</tr></thead>'
        f'<tbody class="divide-y divide-slate-100 text-slate-800 bg-white">{rows_html}</tbody>'
        '</table></div>'
    )


def _err_table(rows: list[tuple[int, str, str, str]]) -> str:
    body = []
    for num, wrong, right, reason in rows:
        body.append(
            f'<tr class="hover:bg-slate-50">'
            f'<td class="px-3 py-2 font-bold text-slate-500 text-center">{num}</td>'
            f'<td class="px-3 py-2 text-rose-700 font-medium line-through">{wrong}</td>'
            f'<td class="px-3 py-2 text-emerald-700 font-bold"><div class="flex items-center justify-between gap-2"><span>{right}</span>{_spk_btn(right)}</div></td>'
            f'<td class="px-3 py-2 text-slate-600">{reason}</td>'
            f'</tr>'
        )
    return _table_wrap(["#", "Sai ❌", "Đúng ✅", "Lý do"], "".join(body))


def _section_card(num: int, title: str, badge_color: str, inner_html: str) -> str:
    return (
        f'<section class="p-5 sm:p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-5">'
        f'<div class="flex items-center gap-3 border-b border-slate-200 pb-3">'
        f'<span class="w-8 h-8 rounded-xl {badge_color} text-white font-black flex items-center justify-center text-sm shrink-0">{num}</span>'
        f'<h2 class="text-lg sm:text-xl font-black text-slate-900">{title}</h2>'
        f'</div>'
        f'{inner_html}'
        f'</section>'
    )


def build_grammar_html() -> str:
    # -------------------------------------------------------------------------
    # BANNER ĐẦU TRANG (KHÔNG YOUTUBE LINK/IFRAME)
    # -------------------------------------------------------------------------
    banner = """
    <div class="p-6 sm:p-8 rounded-3xl bg-gradient-to-br from-slate-900 via-indigo-950 to-emerald-950 text-white shadow-xl relative overflow-hidden">
        <div class="relative z-10 space-y-3">
            <span class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-white/15 backdrop-blur-md text-amber-200 text-xs font-black uppercase tracking-wider">
                ÔN TẬP A1 · ARTIKEL · SEIN · LÄNDER &amp; SPRACHEN · HIMMELSRICHTUNGEN
            </span>
            <h1 class="text-2xl sm:text-3xl font-black text-white tracking-tight">
                Bài 13: Ôn tập A1 — Mạo từ, Động từ sein, Quốc gia – Ngôn ngữ &amp; Phương hướng
            </h1>
            <p class="text-slate-200 text-sm sm:text-base leading-relaxed max-w-4xl">
                Hệ thống hóa toàn bộ kiến thức ôn tập A1 (§2 + §3): mạo từ xác định / không xác định / phủ định <code>kein</code> ở Nominativ, động từ <code>sein</code> ở Präsens và Präteritum, quốc gia – ngôn ngữ – giới từ <code>aus / in / nach</code>, 8 phương hướng phân biệt rạch ròi <b>nằm trong</b> (<code>im … von</code>) và <b>tách rời</b> (<code>…lich von</code>), cùng trật tự từ <code>Satzbau</code> và hội thoại thực tế.
            </p>
            <div class="pt-2 flex flex-wrap gap-2 text-xs font-bold">
                <span class="px-3 py-1.5 rounded-xl bg-blue-500/25 border border-blue-300/35 whitespace-nowrap">🟦 Mạo từ Nominativ</span>
                <span class="px-3 py-1.5 rounded-xl bg-purple-500/25 border border-purple-300/35 whitespace-nowrap">⏱️ sein (Präsens &amp; Präteritum)</span>
                <span class="px-3 py-1.5 rounded-xl bg-sky-500/25 border border-sky-300/35 whitespace-nowrap">🌍 Quốc gia &amp; Ngôn ngữ</span>
                <span class="px-3 py-1.5 rounded-xl bg-emerald-500/25 border border-emerald-300/35 whitespace-nowrap">🧭 8 Phương hướng (im vs. -lich)</span>
                <span class="px-3 py-1.5 rounded-xl bg-amber-500/25 border border-amber-300/35 whitespace-nowrap">💬 Câu hỏi, Satzbau &amp; Hội thoại</span>
            </div>
        </div>
    </div>
    """

    # -------------------------------------------------------------------------
    # HỌC PHẦN 1: MẠO TỪ Ở NOMINATIV
    # -------------------------------------------------------------------------
    hp1_1_rows = "".join([
        f'<tr><td class="px-3.5 py-2.5 font-bold">{t}</td><td class="px-3.5 py-2.5 italic">{de}</td><td class="px-3.5 py-2.5">{when}</td>'
        f'<td class="px-3.5 py-2.5 font-semibold"><div class="flex items-center justify-between gap-2"><span>{_de_quote(ex)}</span>{_spk_btn(ex)}</div></td>'
        f'<td class="px-3.5 py-2.5 text-slate-600">{vi}</td></tr>'
        for t, de, when, ex, vi in [
            ("Mạo từ xác định", "bestimmter Artikel", "Vật <b>đã biết</b>, <b>đã được nhắc đến</b>, hoặc duy nhất", "Das Buch ist alt.", "Quyển sách (đó) thì cũ."),
            ("Mạo từ không xác định", "unbestimmter Artikel", "Vật <b>chưa biết</b>, <b>nhắc đến lần đầu</b>", "Das ist ein Buch.", "Đây là một quyển sách."),
            ("Mạo từ phủ định", "Verneinung mit „kein“", "<b>Phủ định</b> một danh từ", "Das ist kein Buch.", "Đây không phải quyển sách."),
        ]
    ])

    hp1_2_rows = (
        '<tr><td class="px-3.5 py-2.5 font-bold">Xác định</td><td class="px-3.5 py-2.5 font-bold text-blue-700">der Tisch</td><td class="px-3.5 py-2.5 font-bold text-rose-700">die Tafel</td><td class="px-3.5 py-2.5 font-bold text-emerald-700">das Heft</td><td class="px-3.5 py-2.5 font-bold text-purple-700">die Tische</td></tr>'
        '<tr><td class="px-3.5 py-2.5 font-bold">Không xác định</td><td class="px-3.5 py-2.5 font-bold text-blue-700">ein Tisch</td><td class="px-3.5 py-2.5 font-bold text-rose-700">eine Tafel</td><td class="px-3.5 py-2.5 font-bold text-emerald-700">ein Heft</td><td class="px-3.5 py-2.5 font-bold text-rose-600">✗ (không có)</td></tr>'
        '<tr><td class="px-3.5 py-2.5 font-bold">Phủ định</td><td class="px-3.5 py-2.5 font-bold text-blue-700">kein Tisch</td><td class="px-3.5 py-2.5 font-bold text-rose-700">keine Tafel</td><td class="px-3.5 py-2.5 font-bold text-emerald-700">kein Heft</td><td class="px-3.5 py-2.5 font-bold text-purple-700">keine Tische</td></tr>'
    )

    hp1_3_rows = "".join([
        f'<tr><td class="px-3.5 py-2.5 font-semibold"><div class="flex items-center justify-between gap-2"><span>{q}</span>{_spk_btn(q)}</div></td>'
        f'<td class="px-3.5 py-2.5 font-semibold"><div class="flex items-center justify-between gap-2"><span>{a}</span>{_spk_btn(a)}</div></td>'
        f'<td class="px-3.5 py-2.5 text-slate-600">{vi}</td></tr>'
        for q, a, vi in [
            ("Was ist das?", "Das ist ein Kuli.", "Đây là gì? — Đây là một cây bút bi."),
            ("Ist das ein Buch?", "Ja, das ist ein Buch.", "Đây có phải một quyển sách không? — Vâng, đây là một quyển sách."),
            ("Ist das ein Buch?", "Nein, das ist kein Buch. Das ist ein Heft.", "Không, đây không phải quyển sách. Đây là một quyển vở."),
            ("Ist das eine Brille?", "Nein, das ist keine Brille. Das ist ein Handy.", "Đây có phải kính không? — Không, đây không phải kính. Đây là điện thoại."),
            ("Sind das Stühle?", "Nein, das sind keine Stühle. Das sind Tische.", "Đây có phải những cái ghế không? — Không, đây không phải ghế. Đây là những cái bàn."),
        ]
    ])

    hp1_10_rows = "".join([
        f'<tr><td class="px-3 py-2 text-center font-bold text-slate-500">{n}</td>'
        f'<td class="px-3 py-2 font-semibold"><div class="flex items-center justify-between gap-2"><span>{sent}</span>{_spk_btn(sent)}</div></td>'
        f'<td class="px-3 py-2 text-slate-600">{vi}</td><td class="px-3 py-2 text-indigo-700 font-semibold">{form}</td></tr>'
        for n, sent, vi, form in [
            (1, "Was ist das? Das ist ein Kuli.", "Đây là gì? — Đây là một cây bút bi.", "ein + der Kuli (m)"),
            (2, "Ist das ein Buch? Nein, das ist kein Buch. Das ist ein Heft.", "Không phải sách, là vở.", "kein + n; ein + n"),
            (3, "Ist das ein Tisch? Nein, das ist kein Tisch. Das ist ein Bleistift.", "Không phải bàn, là bút chì.", "kein + m; ein + m"),
            (4, "Ist das eine Brille? Nein, das ist keine Brille. Das ist ein Handy.", "Không phải kính, là điện thoại.", "keine + f; ein + n"),
            (5, "Ist das ein Computer? Nein, das ist kein Computer. Das ist ein Laptop.", "Không phải máy tính để bàn, là laptop.", "kein + m"),
            (6, "Ist das eine Tafel? Nein, das ist keine Tafel. Das ist ein Whiteboard.", "Không phải bảng đen, là bảng trắng.", "keine + f; ein + n"),
            (7, "Ist das der Stuhl von Anna? Nein, das ist der Stuhl von David.", "Đây có phải ghế của Anna không? — Không, là ghế của David.", "der + von"),
            (8, "Ist das ein Heft? Nein, das ist kein Heft. Das ist ein Buch.", "Hình Studio 21: Không phải vở, là sách.", "kein + n; ein + n"),
            (9, "Ist das ein Füller? Nein, das ist kein Füller. Das ist ein Bleistift.", "Hình bút chì: Không phải bút máy, là bút chì.", "kein + m; ein + m"),
            (10, "Ist das ein Radio? Nein, das ist kein Radio. Das ist ein Bild.", "Hình bức tranh: Không phải cái đài, là bức tranh.", "kein + n; ein + n"),
            (11, "Ist das ein Fernseher? Nein, das ist kein Fernseher. Das ist ein Handy.", "Hình điện thoại: Không phải tivi, là điện thoại.", "kein + m; ein + n"),
        ]
    ])

    hp1_html = f"""
    <div class="space-y-4 text-sm">
        <h3 class="font-black text-slate-900">1.1. Mạo từ phản ánh điều gì?</h3>
        <p>Mạo từ cho biết <b>số</b> (ít / nhiều), <b>giống</b> (đực / cái / trung) và <b>cách</b> (1, 2, 3, 4). Bài này chỉ dùng <b>cách 1 (Nominativ)</b> — cách của <b>chủ ngữ</b> và danh từ đứng sau <code>sein</code>.</p>
        {_table_wrap(["Loại", "Tên Đức", "Dùng khi", "Ví dụ", "Dịch"], hp1_1_rows)}

        <h3 class="font-black text-slate-900 pt-2">1.2. Bảng mạo từ ở Nominativ</h3>
        {_table_wrap(["", "Maskulinum (đực)", "Femininum (cái)", "Neutrum (trung)", "Plural (số nhiều)"], hp1_2_rows)}
        <div class="p-3.5 rounded-2xl bg-indigo-50 border border-indigo-200 text-xs sm:text-sm space-y-1">
            <div>🔑 <b><code>ein</code> và <code>kein</code> chia giống nhau:</b> thêm <code>-e</code> ở giống cái và số nhiều (<code>eine / keine</code>); giống đực và giống trung không đổi (<code>ein / kein</code>).</div>
            <div>• Số nhiều <b>không có</b> mạo từ không xác định: <i>„Das sind Tische.“</i> {_spk_btn("Das sind Tische.")} (không nói <i>„Das sind eine Tische“</i>).</div>
        </div>

        <h3 class="font-black text-slate-900 pt-2">1.3. Mẫu hỏi – đáp với <code>Was ist das?</code> và <code>Ist das …?</code></h3>
        {_table_wrap(["Câu hỏi", "Trả lời", "Dịch"], hp1_3_rows)}
        <p class="text-xs text-slate-600">Công thức phủ định: <code>Nein, das ist kein/keine + Danh từ. Das ist ein/eine + Danh từ khác.</code> • <code>Das</code> là đại từ chỉ định (đây/đó) nên luôn là <code>das</code> dù danh từ giống gì.</p>

        <h3 class="font-black text-slate-900 pt-2">1.4. Mạo từ xác định ↔ không xác định (câu chuyện của một vật)</h3>
        <div class="p-3.5 rounded-2xl bg-slate-50 border border-slate-200 space-y-1.5 text-xs sm:text-sm">
            <div class="flex items-center justify-between gap-2"><span>• <i>„Das ist <b>ein</b> Handy. <b>Das</b> Handy ist neu.“</i> (Đây là một chiếc điện thoại. Chiếc điện thoại đó còn mới.)</span>{_spk_btn("Das ist ein Handy. Das Handy ist neu.")}</div>
            <div class="flex items-center justify-between gap-2"><span>• <i>„Ich habe <b>eine</b> Tasche. <b>Die</b> Tasche ist alt.“</i> (Tôi có một cái túi. Cái túi đó thì cũ.)</span>{_spk_btn("Ich habe eine Tasche. Die Tasche ist alt.")}</div>
            <div class="flex items-center justify-between gap-2"><span>• <i>„Hier ist <b>ein</b> Stuhl. <b>Der</b> Stuhl ist von David.“</i> (Đây là một cái ghế. Cái ghế đó của David.)</span>{_spk_btn("Hier ist ein Stuhl. Der Stuhl ist von David.")}</div>
        </div>

        <!-- SƠ ĐỒ V1 & V2 -->
        <div id="b13-svg-v1-container"></div>
        <div id="b13-svg-v2-container"></div>

        <div class="p-4 rounded-2xl bg-amber-50/70 border border-amber-200 space-y-3">
            <div class="flex items-center gap-2"><span class="px-2 py-0.5 rounded-md bg-amber-500 text-white text-xs font-black">⭐ Mở rộng</span><h3 class="font-black text-slate-900">1.5. <code>kein</code> hay <code>nicht</code>?</h3></div>
            {_table_wrap(["Phủ định", "Dùng", "Ví dụ", "Dịch"], "".join([
                f'<tr><td class="px-3.5 py-2 font-bold">{a}</td><td class="px-3.5 py-2">{b}</td><td class="px-3.5 py-2 font-semibold"><div class="flex items-center justify-between gap-2"><span>{c}</span>{_spk_btn(c)}</div></td><td class="px-3.5 py-2 text-slate-600">{d}</td></tr>'
                for a, b, c, d in [
                    ("kein / keine", "trước <b>danh từ có <code>ein</code> hoặc không mạo từ</b>", "Das ist kein Tisch.", "Đây không phải cái bàn."),
                    ("nicht", "phủ định <b>động từ, tính từ, danh từ có <code>der/die/das</code></b>", "Das Buch ist nicht neu.", "Quyển sách không mới."),
                    ("nicht", "trước danh từ xác định", "Das ist nicht der Stuhl von Anna.", "Đây không phải cái ghế của Anna."),
                ]
            ]))}

            <div class="flex items-center gap-2 pt-2"><span class="px-2 py-0.5 rounded-md bg-amber-500 text-white text-xs font-black">⭐ Mở rộng</span><h3 class="font-black text-slate-900">1.6. Hình thành số nhiều</h3></div>
            {_table_wrap(["Kiểu", "Ví dụ"], "".join([
                f'<tr><td class="px-3.5 py-2 font-bold">{k}</td><td class="px-3.5 py-2"><div class="flex items-center justify-between gap-2"><span>{v}</span>{_spk_btn(v)}</div></td></tr>'
                for k, v in [
                    ("-e", "das Heft, die Hefte; der Tisch, die Tische"),
                    ("-e + Umlaut", "der Stuhl, die Stühle; der Schrank, die Schränke"),
                    ("-er + Umlaut", "das Buch, die Bücher; das Wörterbuch, die Wörterbücher"),
                    ("-n / -en", "die Lampe, die Lampen; die Brille, die Brillen"),
                    ("-s", "das Handy, die Handys; das Radio, die Radios"),
                    ("không đổi", "der Fernseher, die Fernseher; das Fenster, die Fenster"),
                ]
            ]))}

            <div class="flex items-center gap-2 pt-2"><span class="px-2 py-0.5 rounded-md bg-amber-500 text-white text-xs font-black">⭐ Mở rộng</span><h3 class="font-black text-slate-900">1.7. Đại từ thay thế danh từ (<code>er / sie / es</code>)</h3></div>
            {_table_wrap(["Danh từ", "Đại từ", "Ví dụ", "Dịch"], "".join([
                f'<tr><td class="px-3.5 py-2 font-bold">{dn}</td><td class="px-3.5 py-2 font-black text-indigo-700">{pr}</td><td class="px-3.5 py-2"><div class="flex items-center justify-between gap-2"><span>{ex}</span>{_spk_btn(ex)}</div></td><td class="px-3.5 py-2 text-slate-600">{vi}</td></tr>'
                for dn, pr, ex, vi in [
                    ("der Stuhl (m)", "er", "Der Stuhl ist neu. Er ist von David.", "Cái ghế thì mới. Nó của David."),
                    ("die Lampe (f)", "sie", "Die Lampe ist alt. Sie ist von Anna.", "Cái đèn thì cũ. Nó của Anna."),
                    ("das Buch (n)", "es", "Das Buch ist alt. Es ist von Tom.", "Quyển sách thì cũ. Nó của Tom."),
                    ("die Stühle (PL)", "sie", "Die Stühle sind neu. Sie sind von David.", "Những cái ghế mới. Chúng của David."),
                ]
            ]))}

            <div class="flex items-center gap-2 pt-2"><span class="px-2 py-0.5 rounded-md bg-amber-500 text-white text-xs font-black">⭐ Mở rộng</span><h3 class="font-black text-slate-900">1.8. Chỉ sở hữu bằng <code>von</code> &amp; 1.9. Mẹo đoán giống</h3></div>
            <div class="text-xs sm:text-sm space-y-1">
                <div class="flex items-center justify-between gap-2"><span>• <i>„Ist das der Stuhl von Anna? — Nein, das ist der Stuhl von David.“</i> (Đây có phải ghế của Anna không? — Không, là ghế của David.) Hoặc viết ngắn với tên riêng: <i>Annas Stuhl, Davids Tasche</i>.</span>{_spk_btn("Ist das der Stuhl von Anna? Nein, das ist der Stuhl von David.")}</div>
                <div>• Mẹo đuôi: <code>-ung, -heit, -keit, -ion, -tät</code>, đa số <code>-e</code> → <b>die</b>; <code>-er</code> (đồ vật/nghề), hướng/mùa/thứ/tháng → <b>der</b>; <code>-chen, -lein, -um, -ment</code> → <b>das</b>. Luôn học kèm mạo từ vì có ngoại lệ (<code>die Mitte</code>…).</div>
            </div>
        </div>

        <h3 class="font-black text-slate-900 pt-2">1.10. Phân tích các câu trên bảng giảng</h3>
        {_table_wrap(["#", "Câu mẫu", "Dịch", "Dạng"], hp1_10_rows)}

        <h3 class="font-black text-slate-900 pt-2">1.11. 10 lỗi hay gặp về Mạo từ</h3>
        {_err_table([
            (1, "Das ist eine Kuli.", "Das ist ein Kuli.", "der Kuli giống đực."),
            (2, "Das ist ein Brille.", "Das ist eine Brille.", "die Brille giống cái."),
            (3, "Das ist keine Heft.", "Das ist kein Heft.", "das Heft giống trung."),
            (4, "Das sind kein Stühle.", "Das sind keine Stühle.", "Số nhiều → keine."),
            (5, "Das sind eine Tische.", "Das sind Tische.", "Số nhiều không có ein/eine."),
            (6, "Das ist nicht ein Tisch.", "Das ist kein Tisch.", "Trước danh từ có ein dùng kein."),
            (7, "Das Buch ist kein alt.", "Das Buch ist nicht alt.", "Phủ định tính từ dùng nicht."),
            (8, "Ein Buch ist alt.", "Das Buch ist alt.", "Vật đã biết → mạo từ xác định."),
            (9, "Der Lampe ist neu.", "Die Lampe ist neu.", "die Lampe giống cái."),
            (10, "Ist das die Computer?", "Ist das ein Computer?", "der Computer; hỏi vật chưa biết dùng ein."),
        ])}
    </div>
    """

    # -------------------------------------------------------------------------
    # HỌC PHẦN 2: ĐỘNG TỪ sein
    # -------------------------------------------------------------------------
    hp2_2_rows = "".join([
        f'<tr><td class="px-3.5 py-2 font-bold">{ngoi}</td>'
        f'<td class="px-3.5 py-2 font-extrabold text-indigo-700"><div class="flex items-center justify-between gap-2"><span>{pr}</span>{_spk_btn(pr)}</div></td>'
        f'<td class="px-3.5 py-2 font-extrabold text-amber-700"><div class="flex items-center justify-between gap-2"><span>{pt}</span>{_spk_btn(pt)}</div></td></tr>'
        for ngoi, pr, pt in [
            ("ich", "bin", "war"),
            ("du", "bist", "warst"),
            ("er / sie / es", "ist", "war"),
            ("wir", "sind", "waren"),
            ("ihr", "seid", "wart"),
            ("sie / Sie", "sind", "waren"),
        ]
    ])

    hp2_3_rows = "".join([
        f'<tr><td class="px-3 py-2 font-bold">{ng}</td>'
        f'<td class="px-3 py-2"><span class="px-1.5 py-0.5 rounded bg-indigo-100 text-indigo-800 text-[10px] font-black mr-1">Hiện tại</span><div class="flex items-center justify-between gap-2 mt-0.5"><span class="font-semibold">{_de_quote(ht)}</span>{_spk_btn(ht)}</div></td>'
        f'<td class="px-3 py-2 text-slate-600">{ht_vi}</td>'
        f'<td class="px-3 py-2"><span class="px-1.5 py-0.5 rounded bg-amber-100 text-amber-800 text-[10px] font-black mr-1">Quá khứ</span><div class="flex items-center justify-between gap-2 mt-0.5"><span class="font-semibold">{_de_quote(qk)}</span>{_spk_btn(qk)}</div></td>'
        f'<td class="px-3 py-2 text-slate-600">{qk_vi}</td></tr>'
        for ng, ht, ht_vi, qk, qk_vi in [
            ("ich", "Ich bin in der Oper.", "Tôi đang ở nhà hát opera.", "Ich war im Stadttheater.", "Tôi đã ở nhà hát thành phố."),
            ("du", "Wo bist du jetzt?", "Bây giờ bạn ở đâu?", "Warst du schon mal im Theater?", "Bạn đã từng đến nhà hát chưa?"),
            ("er", "Er ist hier im Kurs.", "Anh ấy ở đây trong lớp.", "Er war gestern krank.", "Hôm qua anh ấy bị ốm."),
            ("sie (cô ấy)", "Sie ist zu Hause.", "Cô ấy ở nhà.", "Sie war in Madrid.", "Cô ấy đã ở Madrid."),
            ("es", "Es ist fantastisch!", "Thật tuyệt vời!", "Es war sehr schön.", "Nó (đã) rất đẹp."),
            ("wir", "Wir sind in der Bar.", "Chúng tôi đang ở quán bar.", "Wir waren in Hai Phong.", "Chúng tôi đã ở Hải Phòng."),
            ("ihr", "Seid ihr auch im Deutschkurs?", "Các bạn cũng học lớp tiếng Đức à?", "Wo wart ihr gestern?", "Hôm qua các bạn ở đâu?"),
            ("sie (họ)", "Sie sind aus Polen.", "Họ đến từ Ba Lan.", "Sie waren im Park.", "Họ đã ở công viên."),
            ("Sie", "Sind Sie aus der Türkei?", "Ngài đến từ Thổ Nhĩ Kỳ phải không?", "Waren Sie schon mal in Berlin?", "Ngài đã từng ở Berlin chưa?"),
        ]
    ])

    hp2_html = f"""
    <div class="space-y-4 text-sm">
        <p><b>2.1.</b> <code>sein</code> = <b>thì, là, ở</b>. Dùng cho danh tính (<i>Ich bin Mai.</i>), trạng thái (<i>Es ist sehr schön.</i>), vị trí (<i>Ich bin in der Oper.</i>), quê quán (<i>Er ist aus Polen.</i>).</p>
        <h3 class="font-black text-slate-900">2.2. Bảng chia <code>sein</code></h3>
        {_table_wrap(["Ngôi", "Präsens (HT — hiện tại)", "Präteritum (QKĐ — quá khứ đơn)"], hp2_2_rows)}
        <div class="p-3.5 rounded-2xl bg-purple-50 border border-purple-200 text-xs sm:text-sm space-y-1">
            <div>🔑 <code>sein</code> bất quy tắc hoàn toàn. Ở Präteritum: <code>ich</code> và <code>er/sie/es</code> giống nhau (<code>war</code>); <code>wir</code> và <code>sie/Sie</code> giống nhau (<code>waren</code>).</div>
            <div>• <b>Dấu hiệu thời gian:</b> Präsens — <code>jetzt, heute, hier</code> • Präteritum — <code>gestern, letzte Woche, früher, am Montag (đã qua)</code>.</div>
        </div>

        <!-- SƠ ĐỒ V3 -->
        <div id="b13-svg-v3-container"></div>

        <h3 class="font-black text-slate-900 pt-2">2.3. Mỗi ngôi 2 ví dụ (Hiện tại &amp; Quá khứ)</h3>
        {_table_wrap(["Ngôi", "Hiện tại", "Dịch", "Quá khứ", "Dịch"], hp2_3_rows)}

        <h3 class="font-black text-slate-900 pt-2">2.4. Phân tích hai hội thoại trên bảng giảng</h3>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs sm:text-sm">
            <div class="p-4 rounded-2xl bg-indigo-50/70 border border-indigo-200 space-y-2">
                <div class="font-black text-indigo-900">Hội thoại 1 — sein im Präsens</div>
                <div class="flex items-start justify-between gap-2"><div><b>Tom:</b> „Hallo Carol Ann! <b>Ich bin</b> in der Oper. <b>Es ist</b> fantastisch! Wo <b>bist du</b> jetzt?“<div class="text-slate-600">Chào Carol Ann! Mình đang ở nhà hát opera. Tuyệt vời lắm! Bây giờ bạn đang ở đâu?</div></div>{_spk_btn("Hallo Carol Ann! Ich bin in der Oper. Es ist fantastisch! Wo bist du jetzt?")}</div>
                <div class="flex items-start justify-between gap-2"><div><b>Carol Ann:</b> „Hallo Tom! <b>Wir sind</b> in der Bar. <b>Ich bin</b> mit Freunden zusammen. Steven <b>ist</b> auch hier. Kommst du?“<div class="text-slate-600">Chào Tom! Chúng mình đang ở quán bar. Mình ở cùng bạn bè. Steven cũng ở đây. Bạn có đến không?</div></div>{_spk_btn("Hallo Tom! Wir sind in der Bar. Ich bin mit Freunden zusammen. Steven ist auch hier. Kommst du?")}</div>
            </div>
            <div class="p-4 rounded-2xl bg-amber-50/70 border border-amber-200 space-y-2">
                <div class="font-black text-amber-900">Hội thoại 2 — sein im Präteritum</div>
                <div class="flex items-start justify-between gap-2"><div><b>Martin:</b> „Hallo Lan, gestern <b>waren wir</b> in Hai Phong. <b>Es war</b> sehr schön. <b>Ich war</b> im Stadttheater. <b>Warst du</b> schon mal im Theater? <b>Wir waren</b> dann noch in einer Bar. Tschüss, Martin.“<div class="text-slate-600">Chào Lan, hôm qua chúng mình ở Hải Phòng. Rất đẹp. Mình đã ở nhà hát thành phố. Bạn đã từng đến nhà hát chưa? Sau đó chúng mình còn ở một quán bar. Tạm biệt, Martin.</div></div>{_spk_btn("Hallo Lan, gestern waren wir in Hai Phong. Es war sehr schön. Ich war im Stadttheater. Warst du schon mal im Theater? Wir waren dann noch in einer Bar. Tschüss, Martin.")}</div>
            </div>
        </div>

        <h3 class="font-black text-slate-900 pt-2">2.5. Câu hỏi, phủ định và cụm hay gặp</h3>
        {_table_wrap(["Mẫu", "Ví dụ", "Dịch"], "".join([
            f'<tr><td class="px-3.5 py-2 font-bold">{m}</td><td class="px-3.5 py-2"><div class="flex items-center justify-between gap-2"><span>{ex}</span>{_spk_btn(ex)}</div></td><td class="px-3.5 py-2 text-slate-600">{vi}</td></tr>'
            for m, ex, vi in [
                ("Câu hỏi Ja/Nein (động từ đầu câu)", "Bist du müde? Wart ihr im Kino?", "Bạn có mệt không? Các bạn có ở rạp phim không?"),
                ("Câu hỏi W-Frage", "Wo warst du gestern?", "Hôm qua bạn ở đâu?"),
                ("Phủ định với nicht", "Ich bin nicht zu Hause. Er war nicht da.", "Tôi không ở nhà. Anh ấy không có mặt."),
                ("schon mal (đã từng)", "Ich war schon mal in Madrid.", "Tôi đã từng ở Madrid."),
                ("⭐ Mở rộng: noch nie (chưa bao giờ)", "Ich war noch nie in Wien.", "Tôi chưa bao giờ ở Wien."),
            ]
        ]))}

        <h3 class="font-black text-slate-900 pt-2">2.6. 10 lỗi hay gặp về <code>sein</code></h3>
        {_err_table([
            (1, "Gestern bin ich in Köln.", "Gestern war ich in Köln.", "gestern → Präteritum."),
            (2, "Heute war ich müde.", "Heute bin ich müde.", "Hiện tại dùng bin."),
            (3, "Du bin zu Hause.", "Du bist zu Hause.", "du bist."),
            (4, "Wir ist in der Bar.", "Wir sind in der Bar.", "wir sind."),
            (5, "Ihr sind im Kurs.", "Ihr seid im Kurs.", "ihr seid."),
            (6, "Ihr waren gestern da.", "Ihr wart gestern da.", "ihr wart."),
            (7, "Er warst krank.", "Er war krank.", "er war (không -st)."),
            (8, "Sie waren (cô ấy) in Madrid.", "Sie war in Madrid.", "sie số ít → war."),
            (9, "Warst ihr schon mal in Rom?", "Wart ihr schon mal in Rom?", "ihr wart."),
            (10, "Ich war gewesen in Berlin.", "Ich war in Berlin.", "Dùng war trực tiếp."),
        ])}
    </div>
    """

    # -------------------------------------------------------------------------
    # HỌC PHẦN 3: QUỐC GIA VÀ NGÔN NGỮ
    # -------------------------------------------------------------------------
    hp3_1_rows = "".join([
        f'<tr><td class="px-3 py-2 text-center font-bold text-slate-500">{n}</td>'
        f'<td class="px-3 py-2 font-bold"><div class="flex items-center justify-between gap-2"><span>{c}</span>{_spk_btn(c)}</div></td>'
        f'<td class="px-3 py-2 font-bold"><div class="flex items-center justify-between gap-2"><span>{l}</span>{_spk_btn(l_spk)}</div></td>'
        f'<td class="px-3 py-2">{vi}</td><td class="px-3 py-2 text-xs text-slate-600">{note}</td></tr>'
        for n, c, l, l_spk, vi, note in [
            (1, "Deutschland", "Deutsch", "Deutsch", "Đức – tiếng Đức", ""),
            (2, "Ägypten", "Arabisch (bảng giảng: Ägyptisch ⚠️)", "Arabisch", "Ai Cập", "⚠️ Bảng giảng ghi Ägyptisch; ngôn ngữ thông dụng là <b>Arabisch</b> (tiếng Ả Rập)."),
            (3, "Belgien", "Niederländisch, Französisch, Deutsch (bảng giảng: Belgisch ⚠️)", "Niederländisch, Französisch, Deutsch", "Bỉ", "⚠️ Belgisch là tính từ 'thuộc Bỉ', <b>không phải tên ngôn ngữ</b>."),
            (4, "Dänemark", "Dänisch", "Dänisch", "Đan Mạch", ""),
            (5, "Finnland", "Finnisch", "Finnisch", "Phần Lan", ""),
            (6, "Frankreich", "Französisch", "Französisch", "Pháp", "Französisch là ngoại lệ không theo Land + isch."),
            (7, "Griechenland", "Griechisch", "Griechisch", "Hy Lạp", ""),
            (8, "die Niederlande", "Niederländisch", "Niederländisch", "Hà Lan", "⚠️ luôn <b>số nhiều</b>: aus den Niederlanden."),
            (9, "Österreich", "Deutsch", "Deutsch", "Áo", "Áo cũng nói tiếng Đức."),
            (10, "Italien", "Italienisch", "Italienisch", "Ý", ""),
            (11, "Polen", "Polnisch", "Polnisch", "Ba Lan", ""),
            (12, "Russland", "Russisch", "Russisch", "Nga", ""),
            (13, "die Türkei", "Türkisch", "Türkisch", "Thổ Nhĩ Kỳ", "luôn có mạo từ die: aus der Türkei."),
        ]
    ])

    hp3_2_rows = "".join([
        f'<tr><td class="px-3 py-2 font-bold">{c1}</td><td class="px-3 py-2">{l1}</td><td class="px-3 py-2 font-bold">{c2}</td><td class="px-3 py-2">{l2}</td></tr>'
        for c1, l1, c2, l2 in [
            ("Spanien (Tây Ban Nha)", "Spanisch", "Vietnam (Việt Nam)", "Vietnamesisch"),
            ("Portugal (Bồ Đào Nha)", "Portugiesisch", "China (Trung Quốc)", "Chinesisch"),
            ("Großbritannien / England (Anh)", "Englisch", "Japan (Nhật Bản)", "Japanisch"),
            ("die USA (Hoa Kỳ)", "Englisch", "Korea (Hàn Quốc)", "Koreanisch"),
            ("Schweden (Thụy Điển)", "Schwedisch", "Thailand (Thái Lan)", "Thailändisch"),
            ("Norwegen (Na Uy)", "Norwegisch", "Ungarn (Hungary)", "Ungarisch"),
            ("Tschechien (Séc)", "Tschechisch", "die Schweiz (Thụy Sĩ)", "Deutsch, Französisch, Italienisch"),
        ]
    ])

    hp3_html = f"""
    <div class="space-y-4 text-sm">
        <h3 class="font-black text-slate-900">3.1. 13 cặp trên bảng giảng (đã đối chiếu &amp; chuẩn hóa)</h3>
        {_table_wrap(["#", "Quốc gia", "Ngôn ngữ", "Nghĩa", "Ghi chú"], hp3_1_rows)}

        <div class="p-3.5 rounded-2xl bg-sky-50 border border-sky-200 space-y-2">
            <div class="flex items-center gap-2"><span class="px-2 py-0.5 rounded-md bg-amber-500 text-white text-xs font-black">⭐ Mở rộng</span><h3 class="font-black text-slate-900">3.2. Thêm quốc gia và ngôn ngữ</h3></div>
            {_table_wrap(["Quốc gia", "Ngôn ngữ", "Quốc gia", "Ngôn ngữ"], hp3_2_rows)}
        </div>

        <h3 class="font-black text-slate-900">3.3. Quy tắc tên ngôn ngữ &amp; 3.4. Giới từ <code>aus / in / nach</code></h3>
        <div class="p-3.5 rounded-2xl bg-slate-50 border border-slate-200 text-xs sm:text-sm space-y-1">
            <div>• Đa số kết thúc bằng <b><code>-isch</code></b> (<i>Polen → Polnisch, Russland → Russisch</i>). <b>Ngoại lệ phải học thuộc:</b> <code>Deutsch, Englisch, Französisch</code>.</div>
            <div>• Tên ngôn ngữ viết hoa, không dùng mạo từ: <i>„Sprichst du Russisch?“</i> {_spk_btn("Sprichst du Russisch?")} • <i>auf Deutsch</i> = bằng tiếng Đức.</div>
            <div>• <code>Europa, Asien</code> (châu lục) <b>không</b> có mạo từ.</div>
        </div>
        {_table_wrap(["Câu hỏi", "Giới từ", "Nước không mạo từ", "Nước có mạo từ", "Ví dụ"], "".join([
            f'<tr><td class="px-3 py-2 font-bold">{q}</td><td class="px-3 py-2 font-black text-indigo-700">{g}</td><td class="px-3 py-2">{no_art}</td><td class="px-3 py-2">{art}</td><td class="px-3 py-2"><div class="flex items-center justify-between gap-2"><span>{ex}</span>{_spk_btn(ex)}</div></td></tr>'
            for q, g, no_art, art, ex in [
                ("Woher? (từ đâu)", "aus", "aus Polen", "aus der Türkei · aus der Schweiz · aus den Niederlanden · aus den USA", "Ich komme aus Polen. Sie kommt aus der Türkei."),
                ("Wo? (ở đâu)", "in", "in Polen", "in der Türkei · in den Niederlanden", "Ich war in Madrid. Wir waren in der Türkei."),
                ("⭐ Mở rộng: Wohin? (đi đâu)", "nach", "nach Polen", "(dùng in die …)", "Wir fahren nach Polen."),
            ]
        ]))}

        <!-- SƠ ĐỒ V4 -->
        <div id="b13-svg-v4-container"></div>

        <div class="p-3.5 rounded-2xl bg-amber-50/70 border border-amber-200 space-y-2">
            <div class="flex items-center gap-2"><span class="px-2 py-0.5 rounded-md bg-amber-500 text-white text-xs font-black">⭐ Mở rộng</span><h3 class="font-black text-slate-900">3.5. Quốc tịch (nam / nữ)</h3></div>
            <div class="grid grid-cols-2 sm:grid-cols-4 gap-2 text-xs">
                <div class="p-2 rounded-xl bg-white border">Deutscher / Deutsche</div>
                <div class="p-2 rounded-xl bg-white border">Vietnamese / Vietnamesin</div>
                <div class="p-2 rounded-xl bg-white border">Franzose / Französin</div>
                <div class="p-2 rounded-xl bg-white border">Spanier / Spanierin</div>
                <div class="p-2 rounded-xl bg-white border">Italiener / Italienerin</div>
                <div class="p-2 rounded-xl bg-white border">Pole / Polin</div>
                <div class="p-2 rounded-xl bg-white border">Russe / Russin</div>
                <div class="p-2 rounded-xl bg-white border">Türke / Türkin</div>
            </div>
        </div>

        <h3 class="font-black text-slate-900">3.6. Câu hỏi – đáp về ngôn ngữ &amp; 3.7. 8 lỗi hay gặp</h3>
        {_table_wrap(["Câu hỏi", "Trả lời", "Dịch"], "".join([
            f'<tr><td class="px-3 py-2"><div class="flex items-center justify-between gap-2"><span>{q}</span>{_spk_btn(q)}</div></td><td class="px-3 py-2"><div class="flex items-center justify-between gap-2"><span>{a}</span>{_spk_btn(a)}</div></td><td class="px-3 py-2 text-slate-600">{vi}</td></tr>'
            for q, a, vi in [
                ("Woher kommst du?", "Ich komme aus Russland.", "Bạn đến từ đâu? — Tôi đến từ Nga."),
                ("Sprichst du Russisch?", "Nein, ich spreche Deutsch, Englisch und Französisch.", "Bạn có nói tiếng Nga không? — Không, tôi nói tiếng Đức, tiếng Anh và tiếng Pháp."),
                ("Warst du schon mal in Moskau?", "Ich war schon mal in Moskau.", "Bạn đã từng ở Moskva chưa? — Tôi đã từng ở Moskva."),
                ("Welche Sprache sprichst du?", "Ich spreche Vietnamesisch und ein bisschen Deutsch.", "Bạn nói ngôn ngữ nào? — Tôi nói tiếng Việt và một chút tiếng Đức."),
            ]
        ]))}
        {_err_table([
            (1, "Ich komme von Polen.", "Ich komme aus Polen.", "Quê quán → aus."),
            (2, "Ich komme aus Türkei.", "Ich komme aus der Türkei.", "Nước có mạo từ."),
            (3, "Er spricht Polen.", "Er spricht Polnisch.", "Ngôn ngữ khác tên nước."),
            (4, "Sie spricht Deutschisch.", "Sie spricht Deutsch.", "Deutsch là ngoại lệ."),
            (5, "Ich spreche das Deutsch.", "Ich spreche Deutsch.", "Không dùng mạo từ trước ngôn ngữ."),
            (6, "Ich war in Spanisch.", "Ich war in Spanien.", "in + tên nước."),
            (7, "Ich komme aus der Polen.", "Ich komme aus Polen.", "Polen không có mạo từ."),
            (8, "Wir kommen aus Niederlande.", "Wir kommen aus den Niederlanden.", "Số nhiều, có mạo từ."),
        ])}
    </div>
    """

    # -------------------------------------------------------------------------
    # HỌC PHẦN 4: PHƯƠNG HƯỚNG (HIMMELSRICHTUNGEN)
    # -------------------------------------------------------------------------
    hp4_1_rows = "".join([
        f'<tr><td class="px-3 py-2 font-bold">{vi}</td><td class="px-3 py-2 font-bold text-blue-700"><div class="flex items-center justify-between gap-2"><span>{dn}</span>{_spk_btn(dn)}</div></td><td class="px-3 py-2 font-bold text-emerald-700"><div class="flex items-center justify-between gap-2"><span>{adj}</span>{_spk_btn(adj)}</div></td><td class="px-3 py-2 text-center font-bold">{de_ab}</td><td class="px-3 py-2 text-center font-bold">{vn_ab}</td></tr>'
        for vi, dn, adj, de_ab, vn_ab in [
            ("Bắc", "der Norden", "nördlich", "N", "B"),
            ("Nam", "der Süden", "südlich", "S", "N"),
            ("Đông", "der Osten", "östlich", "O", "Đ"),
            ("Tây", "der Westen", "westlich", "W", "T"),
            ("Đông Bắc", "der Nordosten", "nordöstlich", "NO", "ĐB"),
            ("Tây Bắc", "der Nordwesten", "nordwestlich", "NW", "TB"),
            ("Đông Nam", "der Südosten", "südöstlich", "SO", "ĐN"),
            ("Tây Nam", "der Südwesten", "südwestlich", "SW", "TN"),
        ]
    ])

    hp4_3_rows = "".join([
        f'<tr><td class="px-3 py-2 text-center font-bold text-slate-500">{n}</td>'
        f'<td class="px-3 py-2">{vi}</td>'
        f'<td class="px-3 py-2 text-xs">{board}</td>'
        f'<td class="px-3 py-2 font-bold text-emerald-700"><div class="flex items-center justify-between gap-2"><span>{std}</span>{_spk_btn(std)}</div></td></tr>'
        for n, vi, board, std in [
            (1, "Berlin nằm ở hướng Đông Bắc của Đức.", '<span class="line-through text-rose-600">Berlin liegt nordöstlich von Deutschland.</span> (lỗi bảng giảng)', "Berlin liegt im Nordosten von Deutschland."),
            (2, "München nằm ở hướng Nam của Đức.", "München liegt im Süden von Deutschland. ✅", "München liegt im Süden von Deutschland."),
            (3, "Bremen nằm ở hướng Tây Bắc của Đức.", '<span class="line-through text-rose-600">Bremen liegt nordwestlich von Deutschland.</span> (lỗi bảng giảng)', "Bremen liegt im Nordwesten von Deutschland."),
            (4, "Hannover nằm ở hướng nam của Hamburg.", "Hannover liegt südlich von Hamburg. ✅", "Hannover liegt südlich von Hamburg."),
            (5, "Dresden nằm ở hướng đông của Köln.", '<span class="line-through text-rose-600">Dresden liegt im Osten von Köln.</span> (lỗi bảng giảng)', "Dresden liegt östlich von Köln."),
            (6, "Bonn nằm ở hướng tây nam của Rostock.", "Bonn liegt südwestlich von Rostock. ✅", "Bonn liegt südwestlich von Rostock."),
        ]
    ])

    hp4_inside_rows = "".join([
        f'<tr><td class="px-3 py-2 font-semibold"><div class="flex items-center justify-between gap-2"><span>{de}</span>{_spk_btn(de)}</div></td><td class="px-3 py-2 text-slate-600">{vi}</td></tr>'
        for de, vi in [
            ("Hanoi liegt im Norden von Vietnam.", "Hà Nội nằm ở miền bắc Việt Nam."),
            ("Saigon liegt im Süden von Vietnam.", "Sài Gòn nằm ở miền nam Việt Nam."),
            ("Da Nang liegt in der Mitte von Vietnam.", "Đà Nẵng nằm ở miền trung Việt Nam."),
            ("Haiphong liegt im Nordosten von Vietnam.", "Hải Phòng nằm ở phía đông bắc Việt Nam."),
            ("Köln liegt im Westen von Deutschland.", "Köln nằm ở miền tây nước Đức."),
            ("Dresden liegt im Osten von Deutschland.", "Dresden nằm ở miền đông nước Đức."),
            ("Spanien liegt im Südwesten von Europa.", "Tây Ban Nha nằm ở phía tây nam châu Âu."),
            ("Griechenland liegt im Südosten von Europa.", "Hy Lạp nằm ở phía đông nam châu Âu."),
            ("Finnland liegt im Norden von Europa.", "Phần Lan nằm ở phía bắc châu Âu."),
        ]
    ])

    hp4_outside_rows = "".join([
        f'<tr><td class="px-3 py-2 font-semibold"><div class="flex items-center justify-between gap-2"><span>{de}</span>{_spk_btn(de)}</div></td><td class="px-3 py-2 text-slate-600">{vi}</td></tr>'
        for de, vi in [
            ("München liegt südlich von Berlin.", "München nằm ở phía nam của Berlin."),
            ("Hamburg liegt nördlich von Hannover.", "Hamburg nằm ở phía bắc của Hannover."),
            ("Köln liegt westlich von Dresden.", "Köln nằm ở phía tây của Dresden."),
            ("Rostock liegt nordöstlich von Köln.", "Rostock nằm ở phía đông bắc của Köln."),
            ("Polen liegt östlich von Deutschland.", "Ba Lan nằm ở phía đông của nước Đức."),
            ("Frankreich liegt westlich von Deutschland.", "Pháp nằm ở phía tây của nước Đức."),
            ("Dänemark liegt nördlich von Deutschland.", "Đan Mạch nằm ở phía bắc của nước Đức."),
            ("Wien liegt östlich von Salzburg.", "Viên nằm ở phía đông của Salzburg."),
            ("Hanoi liegt nördlich von Hue.", "Hà Nội nằm ở phía bắc của Huế."),
        ]
    ])

    hp4_html = f"""
    <div class="space-y-4 text-sm">
        <h3 class="font-black text-slate-900">4.1. Tám hướng &amp; viết tắt (Đức: NO, NW, SO, SW · VN: ĐB, TB, ĐN, TN)</h3>
        {_table_wrap(["Tiếng Việt", "Danh từ (đều der)", "Tính từ (-lich)", "Viết tắt (Đức)", "Viết tắt (VN)"], hp4_1_rows)}
        <p class="text-xs text-slate-600">Cách lập tính từ: bỏ <code>-en</code> cuối danh từ rồi thêm <code>-lich</code> (<i>Norden → nördlich</i> có Umlaut; <i>Westen → westlich</i> không Umlaut). Giữa bản đồ là <b>die Mitte</b> (<code>in der Mitte von …</code>).</p>

        <h3 class="font-black text-slate-900">4.2. Hai cách nói — KHÁC NGHĨA (quy tắc cốt lõi)</h3>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs sm:text-sm">
            <div class="p-4 rounded-2xl bg-blue-50 border-2 border-blue-200 space-y-1.5">
                <div class="font-black text-blue-900">Cách 1: <code>im + Danh từ hướng + von</code></div>
                <div>Dùng khi <b>A nằm BÊN TRONG B</b> (B chứa A).</div>
                <div>Cấu trúc: <code>A liegt im Norden von B.</code> (<code>im = in dem</code>)</div>
                <div class="flex items-center justify-between gap-2 font-semibold"><span>• München liegt im Süden von Deutschland.</span>{_spk_btn("München liegt im Süden von Deutschland.")}</div>
                <div class="flex items-center justify-between gap-2 font-semibold"><span>• Berlin liegt im Nordosten von Deutschland.</span>{_spk_btn("Berlin liegt im Nordosten von Deutschland.")}</div>
            </div>
            <div class="p-4 rounded-2xl bg-emerald-50 border-2 border-emerald-200 space-y-1.5">
                <div class="font-black text-emerald-900">Cách 2: <code>Tính từ hướng + von</code></div>
                <div>Dùng khi <b>A và B TÁCH RỜI</b>; A ở phía X so với B.</div>
                <div>Cấu trúc: <code>A liegt nördlich von B.</code> (tuyệt đối không dùng <code>im</code>)</div>
                <div class="flex items-center justify-between gap-2 font-semibold"><span>• Hannover liegt südlich von Hamburg.</span>{_spk_btn("Hannover liegt südlich von Hamburg.")}</div>
                <div class="flex items-center justify-between gap-2 font-semibold"><span>• Polen liegt östlich von Deutschland.</span>{_spk_btn("Polen liegt östlich von Deutschland.")}</div>
            </div>
        </div>
        <div class="p-3 rounded-2xl bg-rose-50 border border-rose-200 text-xs sm:text-sm">
            🔑 <b>Câu hỏi kiểm tra:</b> <i>„A có nằm bên trong B không?“</i> Có → <code>im … von</code>. Không → tính từ <code>…lich von</code>.<br>
            ⚠️ <b>Sai kinh điển:</b> <span class="line-through">„Hanoi liegt nördlich von Vietnam.“</span> → Đúng: <b>„Hanoi liegt im Norden von Vietnam.“</b> (Hà Nội nằm trong Việt Nam). Còn <b>„Hanoi liegt nördlich von Hue.“</b> (Hà Nội và Huế tách rời).
        </div>

        <!-- SƠ ĐỒ V5 -->
        <div id="b13-svg-v5-container"></div>

        <h3 class="font-black text-slate-900">4.3. Sáu câu trên bảng giảng — đã chuẩn hóa</h3>
        {_table_wrap(["#", "Tiếng Việt", "Bảng giảng viết", "Chuẩn dùng trong web"], hp4_3_rows)}
        <p class="text-xs text-slate-600">Giải thích: Berlin và Bremen <b>nằm trong</b> nước Đức → dùng <code>im … von</code>. Dresden <b>không nằm trong</b> Köln (hai thành phố riêng) → dùng <code>östlich von</code>.</p>

        <div class="grid grid-cols-1 lg:grid-cols-2 gap-4">
            <div>
                <h4 class="font-black text-blue-900 mb-2">4.4. Ví dụ nằm TRONG vùng (<code>im … von</code>)</h4>
                {_table_wrap(["Câu Đức", "Dịch"], hp4_inside_rows)}
            </div>
            <div>
                <h4 class="font-black text-emerald-900 mb-2">4.5. Ví dụ hai nơi TÁCH RỜI (<code>…lich von</code>)</h4>
                {_table_wrap(["Câu Đức", "Dịch"], hp4_outside_rows)}
            </div>
        </div>

        <h3 class="font-black text-slate-900">4.6. 8 lỗi hay gặp về Phương hướng</h3>
        {_err_table([
            (1, "Hanoi liegt nördlich von Vietnam.", "Hanoi liegt im Norden von Vietnam.", "Hà Nội nằm trong Việt Nam."),
            (2, "München liegt südlich von Deutschland.", "München liegt im Süden von Deutschland.", "München nằm trong Đức."),
            (3, "Dresden liegt im Osten von Köln.", "Dresden liegt östlich von Köln.", "Hai thành phố tách rời."),
            (4, "Polen liegt im Osten von Deutschland.", "Polen liegt östlich von Deutschland.", "Ba Lan không nằm trong Đức."),
            (5, "Köln liegt Westen von Deutschland.", "Köln liegt im Westen von Deutschland.", "Thiếu im."),
            (6, "Hamburg liegt im Nördlich von Hannover.", "Hamburg liegt nördlich von Hannover.", "Tính từ không có im."),
            (7, "Berlin liegt nordöstlich von Deutschland.", "Berlin liegt im Nordosten von Deutschland.", "Berlin nằm trong Đức."),
            (8, "Bremen liegt Nordwesten von Deutschland.", "Bremen liegt im Nordwesten von Deutschland.", "Thiếu im."),
        ])}
    </div>
    """

    # -------------------------------------------------------------------------
    # HỌC PHẦN 5: CÂU HỎI VÀ TRẬT TỰ TỪ (SATZBAU)
    # -------------------------------------------------------------------------
    hp5_3_rows = "".join([
        f'<tr><td class="px-3 py-2 text-center font-bold">{n}</td><td class="px-3 py-2 text-slate-600">{shuf}</td>'
        f'<td class="px-3 py-2 font-bold"><div class="flex items-center justify-between gap-2"><span>{ok}</span>{_spk_btn(ok)}</div></td>'
        f'<td class="px-3 py-2 text-slate-600">{vi}</td></tr>'
        for n, shuf, ok, vi in [
            (1, "du – Woher – kommst – ?", "Woher kommst du?", "Bạn đến từ đâu?"),
            (2, "Russland – aus – komme – Ich", "Ich komme aus Russland.", "Tôi đến từ Nga."),
            (3, "mal – war – schon – in – Ich – Moskau", "Ich war schon mal in Moskau.", "Tôi đã từng ở Moskva."),
            (4, "Russisch – Sprichst – du – ?", "Sprichst du Russisch?", "Bạn có nói tiếng Nga không?"),
            (5, "ich – Nein – Englisch – spreche – und – Französisch – Deutsch", "Nein, ich spreche Deutsch, Englisch und Französisch.", "Không, tôi nói tiếng Đức, tiếng Anh và tiếng Pháp."),
            (6, "zusammen – wir – Trinken – Kaffee – ?", "Trinken wir zusammen Kaffee?", "Chúng ta cùng uống cà phê nhé?"),
        ]
    ])

    hp5_html = f"""
    <div class="space-y-4 text-sm">
        <h3 class="font-black text-slate-900">5.1. Ba kiểu câu &amp; 5.2. W-Fragen</h3>
        {_table_wrap(["Kiểu câu", "Quy tắc", "Ví dụ", "Dịch"], "".join([
            f'<tr><td class="px-3 py-2 font-bold">{k}</td><td class="px-3 py-2">{r}</td><td class="px-3 py-2"><div class="flex items-center justify-between gap-2"><span>{ex}</span>{_spk_btn(ex)}</div></td><td class="px-3 py-2 text-slate-600">{vi}</td></tr>'
            for k, r, ex, vi in [
                ("Câu trần thuật", "<b>Chủ ngữ + V (vị trí 2) + …</b>", "Ich komme aus Russland.", "Tôi đến từ Nga."),
                ("Câu hỏi W-Frage", "<b>W-từ + V + chủ ngữ + …?</b>", "Woher kommst du?", "Bạn đến từ đâu?"),
                ("Câu hỏi Ja/Nein", "<b>V + chủ ngữ + …?</b>", "Sprichst du Russisch? Trinken wir zusammen Kaffee?", "Bạn có nói tiếng Nga không? Chúng ta cùng uống cà phê nhé?"),
            ]
        ]))}
        <p class="text-xs text-slate-600">Động từ luôn ở <b>vị trí 2</b> trong câu trần thuật và W-Frage. Nếu trạng ngữ đứng đầu, chủ ngữ ra sau động từ: <i>„Gestern waren wir in Hai Phong.“</i> {_spk_btn("Gestern waren wir in Hai Phong.")}</p>

        {_table_wrap(["W-từ", "Nghĩa", "Ví dụ", "Trả lời"], "".join([
            f'<tr><td class="px-3 py-2 font-black text-indigo-700">{w}</td><td class="px-3 py-2">{m}</td><td class="px-3 py-2"><div class="flex items-center justify-between gap-2"><span>{ex}</span>{_spk_btn(ex)}</div></td><td class="px-3 py-2"><div class="flex items-center justify-between gap-2"><span>{ans}</span>{_spk_btn(ans)}</div></td></tr>'
            for w, m, ex, ans in [
                ("Wie", "như thế nào", "Wie heißt du?", "Ich heiße Mai."),
                ("Woher", "từ đâu", "Woher kommst du?", "Aus Polen."),
                ("Wo", "ở đâu", "Wo wohnst du?", "In Berlin."),
                ("Was", "cái gì", "Was ist das?", "Das ist ein Kuli."),
                ("Wann", "khi nào", "Wann warst du in Madrid?", "Letzte Woche."),
            ]
        ]))}

        <h3 class="font-black text-slate-900">5.3. Sáu câu sắp xếp trên bảng giảng</h3>
        {_table_wrap(["#", "Các từ bị xáo", "Câu đúng", "Dịch"], hp5_3_rows)}

        <h3 class="font-black text-slate-900">5.4. Chia động từ cần nhớ</h3>
        {_table_wrap(["Ngôi", "sprechen", "kommen", "sagen", "trinken", "sein"], "".join([
            f'<tr><td class="px-3 py-2 font-bold">{ng}</td><td class="px-3 py-2">{sp}</td><td class="px-3 py-2">{ko}</td><td class="px-3 py-2">{sa}</td><td class="px-3 py-2">{tr}</td><td class="px-3 py-2 font-bold text-purple-700">{se}</td></tr>'
            for ng, sp, ko, sa, tr, se in [
                ("ich", "spreche", "komme", "sage", "trinke", "bin / war"),
                ("du", "<b>sprichst</b>", "kommst", "sagst", "trinkst", "bist / warst"),
                ("er/sie/es", "<b>spricht</b>", "kommt", "sagt", "trinkt", "ist / war"),
                ("wir", "sprechen", "kommen", "sagen", "trinken", "sind / waren"),
                ("ihr", "sprecht", "kommt", "sagt", "trinkt", "seid / wart"),
                ("sie/Sie", "sprechen", "kommen", "sagen", "trinken", "sind / waren"),
            ]
        ]))}

        <h3 class="font-black text-slate-900">5.5. 8 lỗi hay gặp về Trật tự từ</h3>
        {_err_table([
            (1, "Woher du kommst?", "Woher kommst du?", "W-Frage: động từ ở vị trí 2."),
            (2, "Du sprichst Russisch?", "Sprichst du Russisch?", "Câu hỏi Ja/Nein: động từ đứng đầu."),
            (3, "Ich komme Russland aus.", "Ich komme aus Russland.", "aus là giới từ, không tách."),
            (4, "Ich spreche Englisch, Deutsch, und Französisch.", "Ich spreche Englisch, Deutsch und Französisch.", "Không đặt dấu phẩy trước und."),
            (5, "Gestern wir waren in Köln.", "Gestern waren wir in Köln.", "Động từ ở vị trí 2."),
            (6, "Wir trinken zusammen Kaffee?", "Trinken wir zusammen Kaffee?", "Câu hỏi Ja/Nein."),
            (7, "War du schon mal in Rom?", "Warst du schon mal in Rom?", "du warst."),
            (8, "Ich schon mal war in Moskau.", "Ich war schon mal in Moskau.", "Động từ ở vị trí 2."),
        ])}
    </div>
    """

    # -------------------------------------------------------------------------
    # HỌC PHẦN 6: HỘI THOẠI — „IM DEUTSCHKURS“
    # -------------------------------------------------------------------------
    hp6_html = f"""
    <div class="space-y-4 text-sm">
        <p><b>6.1. Hội thoại trên bảng giảng:</b> bấm từng lượt trong sơ đồ V6 bên dưới để nghe và đối chiếu lỗi chính tả <code>Espana → Spanien</code>.</p>
        <div id="b13-svg-v6-container"></div>

        <h3 class="font-black text-slate-900">6.2. <code>duzen</code> hay <code>siezen</code>?</h3>
        {_table_wrap(["", "siezen (xưng Sie)", "duzen (xưng du)"], "".join([
            '<tr><td class="px-3 py-2 font-bold">Dùng với</td><td class="px-3 py-2">người lạ, người lớn tuổi, cấp trên</td><td class="px-3 py-2">bạn bè, người thân, trẻ em, bạn cùng lớp</td></tr>',
            f'<tr><td class="px-3 py-2 font-bold">Câu hỏi</td><td class="px-3 py-2"><div class="flex items-center justify-between gap-2"><span>Woher kommen Sie?</span>{_spk_btn("Woher kommen Sie?")}</div></td><td class="px-3 py-2"><div class="flex items-center justify-between gap-2"><span>Woher kommst du?</span>{_spk_btn("Woher kommst du?")}</div></td></tr>',
            f'<tr><td class="px-3 py-2 font-bold">Đề nghị chuyển</td><td class="px-3 py-2">—</td><td class="px-3 py-2"><div class="flex items-center justify-between gap-2"><span>Sagen wir „du“? Wir können „du“ sagen.</span>{_spk_btn("Sagen wir du? Wir können du sagen.")}</div></td></tr>',
        ]))}

        <h3 class="font-black text-slate-900">6.3. Ba hội thoại bổ sung</h3>
        <div class="grid grid-cols-1 md:grid-cols-3 gap-3 text-xs sm:text-sm">
            <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 space-y-2">
                <div class="flex items-center justify-between"><span class="font-black text-indigo-900">Hội thoại 1 — Hỏi đồ vật</span>{_spk_btn("Was ist das? Ist das ein Handy? Nein, das ist kein Handy. Dann ist das ein Radio? Ja, genau.")}</div>
                <div><b>Lehrerin:</b> „Was ist das?“ — Đây là gì?</div>
                <div><b>Tom:</b> „Ist das ein Handy?“ — Đây có phải điện thoại không?</div>
                <div><b>Lehrerin:</b> „Nein, das ist kein Handy.“ — Không, đây không phải điện thoại.</div>
                <div><b>Tom:</b> „Dann ist das ein Radio?“ — Vậy đây là cái đài?</div>
                <div><b>Lehrerin:</b> „Ja, genau.“ — Vâng, đúng rồi.</div>
            </div>
            <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 space-y-2">
                <div class="flex items-center justify-between"><span class="font-black text-indigo-900">Hội thoại 2 — Hôm qua ở đâu?</span>{_spk_btn("Wo warst du gestern? Ich war in der Oper. Und? Wie war es? Es war fantastisch!")}</div>
                <div><b>Lena:</b> „Wo warst du gestern?“ — Hôm qua bạn ở đâu?</div>
                <div><b>Jan:</b> „Ich war in der Oper.“ — Mình ở nhà hát opera.</div>
                <div><b>Lena:</b> „Und? Wie war es?“ — Thế nào?</div>
                <div><b>Jan:</b> „Es war fantastisch!“ — Tuyệt vời!</div>
            </div>
            <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 space-y-2">
                <div class="flex items-center justify-between"><span class="font-black text-indigo-900">Hội thoại 3 — Quê quán &amp; ngôn ngữ</span>{_spk_btn("Woher kommt dein Lehrer? Er kommt aus Österreich. Spricht er Deutsch? Ja, und ein bisschen Französisch.")}</div>
                <div><b>Mai:</b> „Woher kommt dein Lehrer?“ — Thầy giáo của bạn đến từ đâu?</div>
                <div><b>Tom:</b> „Er kommt aus Österreich.“ — Thầy đến từ Áo.</div>
                <div><b>Mai:</b> „Spricht er Deutsch?“ — Thầy nói tiếng Đức à?</div>
                <div><b>Tom:</b> „Ja, und ein bisschen Französisch.“ — Vâng, và một chút tiếng Pháp.</div>
            </div>
        </div>
    </div>
    """

    # -------------------------------------------------------------------------
    # HỌC PHẦN 7: ĐỌC HIỂU BỔ SUNG
    # -------------------------------------------------------------------------
    t71 = "Hallo, ich bin Lan. Ich komme aus Vietnam und wohne jetzt in Berlin. Meine Muttersprache ist Vietnamesisch, aber ich spreche auch Deutsch und ein bisschen Englisch. Gestern war ich mit meiner Freundin im Theater. Sie kommt aus Polen und spricht Polnisch. Das Theater war sehr schön."
    t72 = "Das ist mein Klassenzimmer. Hier ist eine Tafel und ein Tisch. Der Tisch ist alt. Das ist kein Computer, das ist ein Fernseher. Mein Handy liegt auf dem Tisch. Es ist neu. Wir haben kein Radio, aber wir haben ein Whiteboard."
    t73 = "Deutschland liegt in der Mitte von Europa. Dänemark liegt nördlich von Deutschland. Polen liegt östlich von Deutschland. Frankreich liegt westlich von Deutschland. Österreich und die Schweiz liegen südlich von Deutschland. Hamburg liegt im Norden von Deutschland, und München liegt im Süden von Deutschland."

    hp7_html = f"""
    <div class="space-y-4 text-sm">
        <div class="p-4 rounded-2xl bg-indigo-50/70 border border-indigo-200 space-y-2">
            <div class="flex items-center justify-between gap-2"><h3 class="font-black text-indigo-950">7.1. „Hallo, ich bin Lan“ (sein, Länder, Sprachen)</h3>{_spk_btn(t71, "🔊 Nghe văn bản")}</div>
            <p class="italic text-slate-900 font-medium">„{t71}“</p>
            <p class="text-slate-700"><b>Dịch:</b> „Chào, mình là Lan. Mình đến từ Việt Nam và hiện sống ở Berlin. Tiếng mẹ đẻ của mình là tiếng Việt, nhưng mình cũng nói tiếng Đức và một chút tiếng Anh. Hôm qua mình đã ở nhà hát cùng bạn gái. Bạn ấy đến từ Ba Lan và nói tiếng Ba Lan. Nhà hát rất đẹp.“</p>
            <p class="text-xs text-slate-600">Phân tích: <i>ich bin</i> (Präsens) · <i>war ich</i> (Präteritum, <code>gestern</code>) · <i>aus Vietnam</i> (không mạo từ) · <i>spricht Polnisch</i> (không mạo từ) · <i>war sehr schön</i> (<code>das Theater → war</code>).</p>
        </div>

        <div class="p-4 rounded-2xl bg-emerald-50/70 border border-emerald-200 space-y-2">
            <div class="flex items-center justify-between gap-2"><h3 class="font-black text-emerald-950">7.2. „Das ist mein Klassenzimmer“ (Artikel, kein)</h3>{_spk_btn(t72, "🔊 Nghe văn bản")}</div>
            <p class="italic text-slate-900 font-medium">„{t72}“</p>
            <p class="text-slate-700"><b>Dịch:</b> „Đây là phòng học của mình. Ở đây có một cái bảng và một cái bàn. Cái bàn thì cũ. Đây không phải máy tính, đây là tivi. Điện thoại của mình nằm trên bàn. Nó còn mới. Chúng mình không có cái đài, nhưng có một cái bảng trắng.“</p>
            <p class="text-xs text-slate-600">Phân tích: <i>eine Tafel / ein Tisch</i> (lần đầu → <code>ein/eine</code>) · <i>Der Tisch</i> (đã biết → <code>der</code>) · <i>kein Computer</i> · <i>kein Radio</i> · <i>Es ist neu</i> (<code>es = das Handy</code>).</p>
        </div>

        <div class="p-4 rounded-2xl bg-sky-50/70 border border-sky-200 space-y-2">
            <div class="flex items-center justify-between gap-2"><h3 class="font-black text-sky-950">7.3. „Deutschland und seine Nachbarn“ (Himmelsrichtungen)</h3>{_spk_btn(t73, "🔊 Nghe văn bản")}</div>
            <p class="italic text-slate-900 font-medium">„{t73}“</p>
            <p class="text-slate-700"><b>Dịch:</b> „Nước Đức nằm ở trung tâm châu Âu. Đan Mạch nằm ở phía bắc của nước Đức. Ba Lan nằm ở phía đông của nước Đức. Pháp nằm ở phía tây của nước Đức. Áo và Thụy Sĩ nằm ở phía nam của nước Đức. Hamburg nằm ở miền bắc nước Đức, còn München nằm ở miền nam nước Đức.“</p>
            <p class="text-xs text-slate-600">Phân tích: các <b>nước láng giềng</b> (tách rời) dùng <code>…lich von Deutschland</code>; các <b>thành phố trong nước Đức</b> dùng <code>im Norden/Süden von Deutschland</code>.</p>
        </div>
    </div>
    """

    # -------------------------------------------------------------------------
    # HỌC PHẦN 8: BẢNG TỔNG HỢP (CHEAT SHEET 1 TRANG)
    # -------------------------------------------------------------------------
    hp8_html = _table_wrap(["Chủ điểm", "Ghi nhớ nhanh"], "".join([
        f'<tr><td class="px-3.5 py-2.5 font-black text-indigo-900">{k}</td><td class="px-3.5 py-2.5">{v}</td></tr>'
        for k, v in [
            ("Mạo từ Nominativ", "m: <code>der / ein / kein</code> · f: <code>die / eine / keine</code> · n: <code>das / ein / kein</code> · PL: <code>die / — / keine</code>."),
            ("Khi nào dùng", "Đã biết → <code>der/die/das</code>; lần đầu → <code>ein/eine</code>; phủ định danh từ → <code>kein/keine</code>."),
            ("Hỏi – đáp", "<code>Was ist das? Das ist ein …</code> · <code>Ist das ein …? Nein, das ist kein … Das ist ein …</code>"),
            ("sein", "<code>bin/war · bist/warst · ist/war · sind/waren · seid/wart · sind/waren</code>"),
            ("Dấu hiệu", "<code>jetzt/heute</code> → Präsens; <code>gestern/früher</code> → Präteritum."),
            ("Ngôn ngữ", "Tên nước + <code>-isch</code> (ngoại lệ: <code>Deutsch, Englisch, Französisch</code>); viết hoa; không mạo từ."),
            ("Quê quán", "<code>aus</code> + nước (<code>aus der Türkei, aus den Niederlanden</code>); <code>in</code> + nước (ở)."),
            ("Phương hướng", "<b>Trong</b> vùng: <code>im Norden von …</code> (giữa: <code>in der Mitte von …</code>). <b>Tách rời:</b> <code>nördlich von …</code>."),
            ("Trật tự", "Động từ ở <b>vị trí 2</b>; câu hỏi Ja/Nein: động từ <b>đứng đầu</b>."),
        ]
    ]))

    return (
        '<div id="on-tap-a1-b13-v1" class="space-y-6 text-slate-700 leading-relaxed font-sans">'
        + banner
        + _section_card(1, "Mạo từ (Artikel) ở Nominativ — Xác định · Không xác định · Phủ định", "bg-indigo-600", hp1_html)
        + _section_card(2, "Động từ sein — Präsens (Hiện tại) &amp; Präteritum (Quá khứ)", "bg-purple-600", hp2_html)
        + _section_card(3, "Quốc gia và Ngôn ngữ (Länder und Sprachen)", "bg-sky-600", hp3_html)
        + _section_card(4, "Phương hướng (Himmelsrichtungen): Trong vùng vs. Tách rời", "bg-emerald-600", hp4_html)
        + _section_card(5, "Câu hỏi và Trật tự từ (Satzbau)", "bg-amber-600", hp5_html)
        + _section_card(6, "Hội thoại — „Im Deutschkurs“ (duzen vs. siezen)", "bg-rose-600", hp6_html)
        + _section_card(7, "Đọc hiểu bổ sung (Có dịch + Audio de-DE)", "bg-teal-600", hp7_html)
        + _section_card(8, "Bảng tổng hợp nhanh (Cheat Sheet)", "bg-slate-800", hp8_html)
        + "</div>"
    )


# =============================================================================
# 50 THẺ TỪ VỰNG (PHẦN 1.2: 25 CHỦ ĐỀ A + 25 CHỦ ĐỀ B)
# =============================================================================
VOCABS_50 = [
    # Chủ đề A (1-25)
    ("Kuli", "der", "bút bi (Pl: die Kulis)", "„Das ist ein Kuli.“ — Đây là một cây bút bi."),
    ("Heft", "das", "quyển vở (Pl: die Hefte)", "„Das ist kein Heft.“ — Đây không phải quyển vở."),
    ("Buch", "das", "quyển sách (Pl: die Bücher)", "„Das Buch ist alt.“ — Quyển sách thì cũ."),
    ("Bleistift", "der", "bút chì (Pl: die Bleistifte)", "„Das ist ein Bleistift.“ — Đây là một cây bút chì."),
    ("Füller", "der", "bút máy (Pl: die Füller)", "„Das ist kein Füller.“ — Đây không phải bút máy."),
    ("Brille", "die", "kính đeo mắt (Pl: die Brillen)", "„Das ist keine Brille.“ — Đây không phải kính đeo mắt."),
    ("Handy", "das", "điện thoại di động (Pl: die Handys)", "„Das ist ein Handy.“ — Đây là một chiếc điện thoại di động."),
    ("Computer", "der", "máy tính (Pl: die Computer)", "„Ist das ein Computer?“ — Đây có phải máy tính không?"),
    ("Laptop", "der", "máy tính xách tay (Pl: die Laptops)", "„Mein Laptop ist neu.“ — Máy tính xách tay của tôi còn mới."),
    ("Tafel", "die", "bảng (lớp học) (Pl: die Tafeln)", "„Das ist eine Tafel.“ — Đây là một cái bảng."),
    ("Whiteboard", "das", "bảng trắng (Pl: die Whiteboards)", "„Das ist ein Whiteboard.“ — Đây là một cái bảng trắng."),
    ("Stuhl", "der", "cái ghế (Pl: die Stühle)", "„Das ist der Stuhl von David.“ — Đây là cái ghế của David."),
    ("Tisch", "der", "cái bàn (Pl: die Tische)", "„Ist das ein Tisch?“ — Đây có phải cái bàn không?"),
    ("Radio", "das", "cái đài (Pl: die Radios)", "„Das ist kein Radio.“ — Đây không phải cái đài."),
    ("Bild", "das", "bức tranh (Pl: die Bilder)", "„Das ist ein Bild.“ — Đây là một bức tranh."),
    ("Fernseher", "der", "tivi (Pl: die Fernseher)", "„Das ist kein Fernseher.“ — Đây không phải tivi."),
    ("Tasche", "die", "cái túi (Pl: die Taschen)", "„Die Tasche ist neu.“ — Cái túi thì mới."),
    ("Lampe", "die", "cái đèn (Pl: die Lampen)", "„Das ist keine Lampe.“ — Đây không phải cái đèn."),
    ("Uhr", "die", "đồng hồ (Pl: die Uhren)", "„Die Uhr ist alt.“ — Cái đồng hồ thì cũ."),
    ("Fenster", "das", "cửa sổ (Pl: die Fenster)", "„Das Fenster ist groß.“ — Cửa sổ thì to."),
    ("Tür", "die", "cửa ra vào (Pl: die Türen)", "„Die Tür ist alt.“ — Cánh cửa thì cũ."),
    ("Schrank", "der", "cái tủ (Pl: die Schränke)", "„Der Schrank ist neu.“ — Cái tủ thì mới."),
    ("Wörterbuch", "das", "từ điển (Pl: die Wörterbücher)", "„Das ist ein Wörterbuch.“ — Đây là một quyển từ điển."),
    ("Kalender", "der", "quyển lịch (Pl: die Kalender)", "„Der Kalender ist neu.“ — Quyển lịch thì mới."),
    ("Papier", "das", "giấy (Pl: nur Sg.)", "„Ich brauche Papier.“ — Tôi cần giấy."),
    # Chủ đề B (26-50)
    ("Land", "das", "đất nước (Pl: die Länder)", "„Deutschland ist ein Land in Europa.“ — Đức là một đất nước ở châu Âu."),
    ("Sprache", "die", "ngôn ngữ (Pl: die Sprachen)", "„Welche Sprache sprichst du?“ — Bạn nói ngôn ngữ nào?"),
    ("Muttersprache", "die", "tiếng mẹ đẻ (Pl: die Muttersprachen)", "„Meine Muttersprache ist Vietnamesisch.“ — Tiếng mẹ đẻ của tôi là tiếng Việt."),
    ("Norden", "der", "phía bắc, miền bắc (Pl: nur Sg.)", "„Hanoi liegt im Norden von Vietnam.“ — Hà Nội nằm ở miền bắc Việt Nam."),
    ("Süden", "der", "phía nam, miền nam (Pl: nur Sg.)", "„München liegt im Süden von Deutschland.“ — München nằm ở miền nam nước Đức."),
    ("Osten", "der", "phía đông (Pl: nur Sg.)", "„Dresden liegt im Osten von Deutschland.“ — Dresden nằm ở miền đông nước Đức."),
    ("Westen", "der", "phía tây (Pl: nur Sg.)", "„Köln liegt im Westen von Deutschland.“ — Köln nằm ở miền tây nước Đức."),
    ("Nordosten", "der", "phía đông bắc (Pl: nur Sg.)", "„Berlin liegt im Nordosten von Deutschland.“ — Berlin nằm ở miền đông bắc nước Đức."),
    ("Nordwesten", "der", "phía tây bắc (Pl: nur Sg.)", "„Bremen liegt im Nordwesten von Deutschland.“ — Bremen nằm ở miền tây bắc nước Đức."),
    ("Südosten", "der", "phía đông nam (Pl: nur Sg.)", "„Griechenland liegt im Südosten von Europa.“ — Hy Lạp nằm ở phía đông nam châu Âu."),
    ("Südwesten", "der", "phía tây nam (Pl: nur Sg.)", "„Spanien liegt im Südwesten von Europa.“ — Tây Ban Nha nằm ở phía tây nam châu Âu."),
    ("Mitte", "die", "phần giữa, trung tâm (Pl: nur Sg.)", "„Da Nang liegt in der Mitte von Vietnam.“ — Đà Nẵng nằm ở miền trung Việt Nam."),
    ("Stadt", "die", "thành phố (Pl: die Städte)", "„Köln ist eine Stadt in Deutschland.“ — Köln là một thành phố ở Đức."),
    ("Hauptstadt", "die", "thủ đô (Pl: die Hauptstädte)", "„Berlin ist die Hauptstadt von Deutschland.“ — Berlin là thủ đô của nước Đức."),
    ("Karte", "die", "bản đồ; tấm thẻ (Pl: die Karten)", "„Auf der Karte siehst du Europa.“ — Trên bản đồ bạn thấy châu Âu."),
    ("Meer", "das", "biển (Pl: die Meere)", "„Rostock liegt am Meer.“ — Rostock nằm bên bờ biển."),
    ("Deutschkurs", "der", "lớp / khóa tiếng Đức (Pl: die Deutschkurse)", "„Wir sind im Deutschkurs.“ — Chúng tôi đang ở lớp tiếng Đức."),
    ("Bar", "die", "quán bar (Pl: die Bars)", "„Gestern war ich in der Bar.“ — Hôm qua tôi ở quán bar."),
    ("Oper", "die", "nhà hát opera (Pl: die Opern)", "„Wir waren gestern in der Oper.“ — Hôm qua chúng tôi ở nhà hát opera."),
    ("Theater", "das", "nhà hát, kịch (Pl: die Theater)", "„Warst du schon mal im Theater?“ — Bạn đã từng đến nhà hát chưa?"),
    ("Platz", "der", "chỗ ngồi; quảng trường (Pl: die Plätze)", "„Ist hier noch ein Platz frei?“ — Ở đây còn chỗ ngồi trống không?"),
    ("Türkei", "die", "Thổ Nhĩ Kỳ (Pl: nur Sg.)", "„Sie kommt aus der Türkei.“ — Cô ấy đến từ Thổ Nhĩ Kỳ."),
    ("Schweiz", "die", "Thụy Sĩ (Pl: nur Sg.)", "„Er kommt aus der Schweiz.“ — Anh ấy đến từ Thụy Sĩ."),
    ("Niederlande", "die", "Hà Lan (Pl: nur Pl.)", "„Sie kommt aus den Niederlanden.“ — Cô ấy đến từ Hà Lan."),
    ("USA", "die", "Hoa Kỳ (Pl: nur Pl.)", "„Mein Onkel kommt aus den USA.“ — Chú tôi đến từ Hoa Kỳ."),
]


def _ex(num: int, ex_type: str, q: str, opts, ans: str, exp: str, extra: dict) -> tuple:
    return (
        ex_type,
        f"Câu {num}: {q}",
        json.dumps(opts, ensure_ascii=False) if opts is not None else None,
        ans,
        exp,
        10,
        json.dumps(extra, ensure_ascii=False),
    )


def build_exercises_150() -> list[tuple]:
    from lessons.a1.b13_engine import NOUN_BY_NAME, neg_answer

    exs: list[tuple] = []

    # =========================================================================
    # NHÓM 1: TRẮC NGHIỆM (trac_nghiem — Câu 1 -> 16)
    # =========================================================================
    exs.append(_ex(1, "trac_nghiem", 'Chọn mạo từ đúng: „Das ist ___ Kuli.“',
                   ["ein", "eine", "einen", "einem"], "ein",
                   "`der Kuli` là giống đực; ở Nominativ mạo từ không xác định là **ein** → *Das ist ein Kuli.*",
                   {"translation": "Đây là một cây bút bi.", "audio_text": "Das ist ein Kuli."}))
    exs.append(_ex(2, "trac_nghiem", 'Chọn mạo từ đúng: „Ist das ___ Brille? — Ja, das ist eine Brille.“',
                   ["ein", "eine", "kein", "der"], "eine",
                   "`die Brille` là giống cái → **eine** Brille.",
                   {"translation": "Đây có phải một chiếc kính không? — Vâng, đây là một chiếc kính.", "audio_text": "Ist das eine Brille? Ja, das ist eine Brille."}))
    exs.append(_ex(3, "trac_nghiem", 'Chọn từ đúng: „Nein, das ist ___ Tisch. Das ist ein Stuhl.“',
                   ["nicht", "kein", "keine", "eine"], "kein",
                   "Phủ định danh từ giống đực `der Tisch` → **kein** Tisch.",
                   {"translation": "Không, đây không phải cái bàn. Đây là cái ghế.", "audio_text": "Nein, das ist kein Tisch. Das ist ein Stuhl."}))
    exs.append(_ex(4, "trac_nghiem", 'Chọn từ đúng: „Nein, das ist ___ Tasche. Das ist ein Rucksack.“',
                   ["kein", "keine", "nicht", "ein"], "keine",
                   "`die Tasche` là giống cái → **keine** Tasche.",
                   {"translation": "Không, đây không phải cái túi. Đây là một chiếc ba lô.", "audio_text": "Nein, das ist keine Tasche. Das ist ein Rucksack."}))
    exs.append(_ex(5, "trac_nghiem", 'Chọn mạo từ xác định đúng (vật đã biết): „___ Buch ist alt.“',
                   ["Der", "Die", "Das", "Den"], "Das",
                   "`das Buch` là giống trung → **Das** Buch ist alt.",
                   {"translation": "Quyển sách (đó) thì cũ.", "audio_text": "Das Buch ist alt."}))
    exs.append(_ex(6, "trac_nghiem", 'Chọn cặp mạo từ đúng: „Das ist ___ Handy. ___ Handy ist neu.“',
                   ["ein / Das", "das / Ein", "ein / Ein", "das / Das"], "ein / Das",
                   "Lần đầu nhắc đến → `ein`; lần sau đã biết → `das`: **ein / Das**.",
                   {"translation": "Đây là một chiếc điện thoại. Chiếc điện thoại (đó) thì mới.", "audio_text": "Das ist ein Handy. Das Handy ist neu."}))
    exs.append(_ex(7, "trac_nghiem", 'Chọn từ đúng (số nhiều): „Das sind ___ Kinder.“ (phủ định)',
                   ["kein", "keine", "keinen", "nicht"], "keine",
                   "Số nhiều phủ định dùng **keine**.",
                   {"translation": "Đây không phải những đứa trẻ.", "audio_text": "Das sind keine Kinder."}))
    exs.append(_ex(8, "trac_nghiem", 'Chọn dạng đúng: „Wo ___ du gestern?“',
                   ["bist", "warst", "war", "waren"], "warst",
                   "`gestern` → Präteritum; `du` + `sein` → **warst**.",
                   {"translation": "Hôm qua bạn ở đâu?", "audio_text": "Wo warst du gestern?"}))
    exs.append(_ex(9, "trac_nghiem", 'Chọn dạng đúng: „Wir ___ jetzt in der Bar.“',
                   ["sind", "waren", "seid", "bin"], "sind",
                   "`jetzt` → Präsens; `wir` + `sein` → **sind**.",
                   {"translation": "Bây giờ chúng tôi đang ở quán bar.", "audio_text": "Wir sind jetzt in der Bar."}))
    exs.append(_ex(10, "trac_nghiem", 'Chọn dạng đúng: „Gestern ___ es sehr schön in Hai Phong.“',
                   ["ist", "war", "waren", "wart"], "war",
                   "`gestern` → quá khứ; `es` + `sein` → **war**.",
                   {"translation": "Hôm qua ở Hải Phòng rất đẹp.", "audio_text": "Gestern war es sehr schön in Hai Phong."}))
    exs.append(_ex(11, "trac_nghiem", 'Chọn dạng đúng: „Ihr ___ gestern im Theater, oder?“',
                   ["seid", "wart", "warst", "waren"], "wart",
                   "`ihr` + `sein` ở Präteritum là **wart**.",
                   {"translation": "Hôm qua các bạn ở nhà hát, đúng không?", "audio_text": "Ihr wart gestern im Theater, oder?"}))
    exs.append(_ex(12, "trac_nghiem", 'Chọn từ đúng: „In Polen spricht man ___.“',
                   ["Polisch", "Polnisch", "Polonisch", "Polen"], "Polnisch",
                   "Polen → **Polnisch** (tên nước + `-isch`, bỏ đuôi).",
                   {"translation": "Ở Ba Lan người ta nói tiếng Ba Lan.", "audio_text": "In Polen spricht man Polnisch."}))
    exs.append(_ex(13, "trac_nghiem", 'Chọn mạo từ đúng: „Woher kommst du? — Aus ___ Türkei.“',
                   ["dem", "der", "die", "den"], "der",
                   "`die Türkei` có mạo từ, sau `aus` đổi thành **der** → *aus der Türkei*.",
                   {"translation": "Bạn đến từ đâu? — Từ Thổ Nhĩ Kỳ.", "audio_text": "Woher kommst du? Aus der Türkei."}))
    exs.append(_ex(14, "trac_nghiem", 'Chọn cách nói đúng: „Hamburg liegt ___ von Hannover.“ (hai thành phố riêng biệt)',
                   ["im Norden", "nördlich", "nord", "der Norden"], "nördlich",
                   "Hai nơi tách rời → dùng tính từ **nördlich** von.",
                   {"translation": "Hamburg nằm ở phía bắc của Hannover.", "audio_text": "Hamburg liegt nördlich von Hannover.", "fact_id": "F20"}))
    exs.append(_ex(15, "trac_nghiem", 'Chọn cách nói đúng: „München liegt ___ von Deutschland.“ (München nằm trong nước Đức)',
                   ["südlich", "im Süden", "Süden", "südlichen"], "im Süden",
                   "München nằm **trong** nước Đức → **im Süden** von Deutschland.",
                   {"translation": "München nằm ở miền nam nước Đức.", "audio_text": "München liegt im Süden von Deutschland.", "fact_id": "F05"}))
    exs.append(_ex(16, "trac_nghiem", 'Chọn dòng ghi đúng mạo từ của cả ba danh từ (bút bi – kính – vở):',
                   ["der Kuli – die Brille – das Heft", "die Kuli – der Brille – das Heft", "der Kuli – das Brille – die Heft", "das Kuli – die Brille – der Heft"],
                   "der Kuli – die Brille – das Heft",
                   "**der Kuli**, **die Brille**, **das Heft** là giống đực, cái, trung tương ứng.",
                   {"translation": "bút bi – kính đeo mắt – quyển vở.", "audio_text": "der Kuli, die Brille, das Heft"}))

    # =========================================================================
    # NHÓM 2: ĐIỀN KHUYẾT (dien_khuyet — Câu 17 -> 32)
    # =========================================================================
    exs.append(_ex(17, "dien_khuyet", 'Điền mạo từ không xác định: „Was ist das? — Das ist ___ Whiteboard.“',
                   None, "ein", "`das Whiteboard` giống trung → **ein** Whiteboard.",
                   {"translation": "Đây là gì? — Đây là một cái bảng trắng.", "audio_text": "Was ist das? Das ist ein Whiteboard.", "accepted_answers": ["ein"]}))
    exs.append(_ex(18, "dien_khuyet", 'Điền mạo từ không xác định: „Ist das ___ Tafel? — Nein, das ist keine Tafel.“',
                   None, "eine", "`die Tafel` giống cái → **eine** Tafel.",
                   {"translation": "Đây có phải cái bảng không? — Không, đây không phải cái bảng.", "audio_text": "Ist das eine Tafel? Nein, das ist keine Tafel.", "accepted_answers": ["eine"]}))
    exs.append(_ex(19, "dien_khuyet", 'Điền mạo từ phủ định: „Nein, das ist ___ Radio. Das ist ein Fernseher.“',
                   None, "kein", "`das Radio` giống trung → **kein** Radio.",
                   {"translation": "Không, đây không phải cái đài. Đây là tivi.", "audio_text": "Nein, das ist kein Radio. Das ist ein Fernseher.", "accepted_answers": ["kein"]}))
    exs.append(_ex(20, "dien_khuyet", 'Điền mạo từ phủ định: „Nein, das ist ___ Lampe. Das ist eine Uhr.“',
                   None, "keine", "`die Lampe` giống cái → **keine** Lampe.",
                   {"translation": "Không, đây không phải cái đèn. Đây là cái đồng hồ.", "audio_text": "Nein, das ist keine Lampe. Das ist eine Uhr.", "accepted_answers": ["keine"]}))
    exs.append(_ex(21, "dien_khuyet", 'Điền mạo từ xác định (vật đã nhắc): „___ Wörterbuch ist neu.“',
                   None, "Das", "`das Wörterbuch` giống trung → **Das** Wörterbuch.",
                   {"translation": "Quyển từ điển (đó) thì mới.", "audio_text": "Das Wörterbuch ist neu.", "accepted_answers": ["Das", "das"]}))
    exs.append(_ex(22, "dien_khuyet", 'Điền mạo từ xác định: „Ich habe eine Tasche. ___ Tasche ist neu.“',
                   None, "Die", "Đã nhắc `eine Tasche` → lần sau dùng mạo từ xác định; `die Tasche` giống cái → **Die** Tasche.",
                   {"translation": "Tôi có một cái túi. Cái túi (đó) thì mới.", "audio_text": "Ich habe eine Tasche. Die Tasche ist neu.", "accepted_answers": ["Die", "die"]}))
    exs.append(_ex(23, "dien_khuyet", 'Điền mạo từ phủ định: „Das sind ___ Stühle. Das sind Tische.“',
                   None, "keine", "Số nhiều phủ định → **keine** Stühle.",
                   {"translation": "Đây không phải những cái ghế. Đây là những cái bàn.", "audio_text": "Das sind keine Stühle. Das sind Tische.", "accepted_answers": ["keine"]}))
    exs.append(_ex(24, "dien_khuyet", 'Chia `sein` ở Präsens: „Du ___ jetzt im Deutschkurs.“',
                   None, "bist", "`du` + `sein` ở Präsens là **bist**.",
                   {"translation": "Bây giờ bạn đang ở lớp tiếng Đức.", "audio_text": "Du bist jetzt im Deutschkurs.", "accepted_answers": ["bist"]}))
    exs.append(_ex(25, "dien_khuyet", 'Chia `sein` ở Präteritum: „Er ___ gestern nicht zu Hause.“',
                   None, "war", "`gestern` → Präteritum; `er` + `sein` → **war**.",
                   {"translation": "Hôm qua anh ấy không ở nhà.", "audio_text": "Er war gestern nicht zu Hause.", "accepted_answers": ["war"]}))
    exs.append(_ex(26, "dien_khuyet", 'Chia `sein` ở Präsens: „Ihr ___ heute in der Oper.“',
                   None, "seid", "`ihr` + `sein` ở Präsens là **seid**.",
                   {"translation": "Hôm nay các bạn ở nhà hát opera.", "audio_text": "Ihr seid heute in der Oper.", "accepted_answers": ["seid"]}))
    exs.append(_ex(27, "dien_khuyet", 'Chia `sein` ở Präteritum: „Meine Eltern ___ letzten Sommer in Spanien.“',
                   None, "waren", "`meine Eltern` = `sie` (họ) → Präteritum **waren**.",
                   {"translation": "Mùa hè năm ngoái bố mẹ tôi ở Tây Ban Nha.", "audio_text": "Meine Eltern waren letzten Sommer in Spanien.", "accepted_answers": ["waren"]}))
    exs.append(_ex(28, "dien_khuyet", 'Chia `sein` ở Präteritum: „Frau Kim, ___ Sie schon mal in Berlin?“',
                   None, "Waren", "`Sie` (lịch sự) + `sein` ở Präteritum là **Waren** (đứng đầu câu hỏi).",
                   {"translation": "Bà Kim, bà đã từng ở Berlin chưa?", "audio_text": "Frau Kim, waren Sie schon mal in Berlin?", "accepted_answers": ["Waren", "waren"]}))
    exs.append(_ex(29, "dien_khuyet", 'Điền giới từ: „Ich komme ___ Frankreich.“',
                   None, "aus", "Quê quán (`Woher?`) → giới từ **aus**.",
                   {"translation": "Tôi đến từ Pháp.", "audio_text": "Ich komme aus Frankreich.", "accepted_answers": ["aus"]}))
    exs.append(_ex(30, "dien_khuyet", 'Điền tên nước: „Mein Freund spricht Russisch und kommt aus ___.“',
                   None, "Russland", "Russisch ↔ **Russland**.",
                   {"translation": "Bạn tôi nói tiếng Nga và đến từ nước Nga.", "audio_text": "Mein Freund spricht Russisch und kommt aus Russland.", "accepted_answers": ["Russland"]}))
    exs.append(_ex(31, "dien_khuyet", 'Điền từ: „Köln liegt ___ Westen von Deutschland.“',
                   None, "im", "Köln nằm **trong** Đức → **im** Westen von Deutschland (`im` = `in dem`).",
                   {"translation": "Köln nằm ở miền tây nước Đức.", "audio_text": "Köln liegt im Westen von Deutschland.", "accepted_answers": ["im"], "fact_id": "F06"}))
    exs.append(_ex(32, "dien_khuyet", 'Điền tính từ chỉ hướng: „Rostock liegt ___ von Köln.“ (hướng đông bắc; hai thành phố riêng)',
                   None, "nordöstlich", "Hai nơi tách rời → tính từ **nordöstlich** von Köln.",
                   {"translation": "Rostock nằm ở phía đông bắc của Köln.", "audio_text": "Rostock liegt nordöstlich von Köln.", "accepted_answers": ["nordöstlich", "nordoestlich"], "fact_id": "F25"}))

    # =========================================================================
    # NHÓM 3: DỊCH TỪ VIỆT -> ĐỨC (dich_nghia_vd — Câu 33 -> 38)
    # =========================================================================
    exs.append(_ex(33, "dich_nghia_vd", 'Dịch sang tiếng Đức (kèm mạo từ): „kính đeo mắt“',
                   None, "die Brille", "Kính đeo mắt là **die Brille** (số nhiều: `die Brillen`).",
                   {"translation": "kính đeo mắt = die Brille", "audio_text": "die Brille", "accepted_answers": ["die Brille", "Brille"]}))
    exs.append(_ex(34, "dich_nghia_vd", 'Dịch sang tiếng Đức (kèm mạo từ): „bảng (trong lớp học)“',
                   None, "die Tafel", "Cái bảng là **die Tafel** (số nhiều: `die Tafeln`).",
                   {"translation": "bảng (lớp học) = die Tafel", "audio_text": "die Tafel", "accepted_answers": ["die Tafel", "Tafel"]}))
    exs.append(_ex(35, "dich_nghia_vd", 'Dịch sang tiếng Đức (kèm mạo từ): „điện thoại di động“',
                   None, "das Handy", "Điện thoại di động là **das Handy** (số nhiều: `die Handys`).",
                   {"translation": "điện thoại di động = das Handy", "audio_text": "das Handy", "accepted_answers": ["das Handy", "Handy"]}))
    exs.append(_ex(36, "dich_nghia_vd", 'Dịch sang tiếng Đức (kèm mạo từ): „tiếng mẹ đẻ“',
                   None, "die Muttersprache", "Tiếng mẹ đẻ là **die Muttersprache** (số nhiều: `die Muttersprachen`).",
                   {"translation": "tiếng mẹ đẻ = die Muttersprache", "audio_text": "die Muttersprache", "accepted_answers": ["die Muttersprache", "Muttersprache"]}))
    exs.append(_ex(37, "dich_nghia_vd", 'Dịch sang tiếng Đức (kèm mạo từ): „thủ đô“',
                   None, "die Hauptstadt", "Thủ đô là **die Hauptstadt** (số nhiều: `die Hauptstädte`).",
                   {"translation": "thủ đô = die Hauptstadt", "audio_text": "die Hauptstadt", "accepted_answers": ["die Hauptstadt", "Hauptstadt"]}))
    exs.append(_ex(38, "dich_nghia_vd", 'Dịch sang tiếng Đức (kèm mạo từ): „phía tây“',
                   None, "der Westen", "Phía tây là **der Westen**; tính từ tương ứng là `westlich`.",
                   {"translation": "phía tây = der Westen", "audio_text": "der Westen", "accepted_answers": ["der Westen", "Westen"]}))

    # =========================================================================
    # NHÓM 4: DỊCH TỪ / CÂU NGẮN ĐỨC -> VIỆT (dich_nghia_dv — Câu 39 -> 44)
    # =========================================================================
    exs.append(_ex(39, "dich_nghia_dv", 'Dịch sang tiếng Việt: „das Wörterbuch“',
                   None, "từ điển", "**das Wörterbuch** là quyển từ điển (từ điển; số nhiều: `die Wörterbücher`).",
                   {"translation": "từ điển", "audio_text": "das Wörterbuch", "accepted_answers": ["từ điển", "quyển từ điển"]}))
    exs.append(_ex(40, "dich_nghia_dv", 'Dịch sang tiếng Việt: „der Fernseher“',
                   None, "tivi", "**der Fernseher** là cái tivi (tivi; số nhiều: `die Fernseher`).",
                   {"translation": "tivi", "audio_text": "der Fernseher", "accepted_answers": ["tivi", "cái tivi", "ti vi"]}))
    exs.append(_ex(41, "dich_nghia_dv", 'Dịch sang tiếng Việt: „nördlich“',
                   None, "ở phía bắc", "**nördlich** là tính từ chỉ hướng: ở phía bắc, tương ứng danh từ `der Norden`.",
                   {"translation": "ở phía bắc", "audio_text": "nördlich", "accepted_answers": ["phía bắc", "ở phía bắc", "thuộc phía bắc", "hướng bắc"]}))
    exs.append(_ex(42, "dich_nghia_dv", 'Dịch sang tiếng Việt: „Polnisch“',
                   None, "tiếng Ba Lan", "**Polnisch** là tiếng Ba Lan (nước: `Polen`).",
                   {"translation": "tiếng Ba Lan", "audio_text": "Polnisch", "accepted_answers": ["tiếng Ba Lan"]}))
    exs.append(_ex(43, "dich_nghia_dv", 'Dịch sang tiếng Việt: „Wo waren Sie gestern?“',
                   None, "Hôm qua ngài đã ở đâu?", "**Wo waren Sie gestern?** = Hôm qua ngài đã ở đâu? (dùng `sein` ngôi `Sie` lịch sự ở Präteritum `waren`).",
                   {"translation": "Hôm qua ngài đã ở đâu?", "audio_text": "Wo waren Sie gestern?", "accepted_answers": ["Hôm qua ngài đã ở đâu?", "Hôm qua ngài ở đâu?", "Hôm qua ông đã ở đâu?", "Hôm qua bà đã ở đâu?", "Ngài đã ở đâu hôm qua?"]}))
    exs.append(_ex(44, "dich_nghia_dv", 'Dịch sang tiếng Việt: „Warst du schon mal in Italien?“',
                   None, "Bạn đã từng ở Ý chưa?", "**Warst du schon mal in Italien?** = Bạn đã từng ở Ý chưa? (`schon mal` = đã từng).",
                   {"translation": "Bạn đã từng ở Ý chưa?", "audio_text": "Warst du schon mal in Italien?", "accepted_answers": ["Bạn đã từng ở Ý chưa?", "Bạn đã từng đến Ý chưa?", "Bạn đã từng ở nước Ý chưa?"]}))

    # =========================================================================
    # NHÓM 5: NỐI Ô (noi_o — Câu 45 -> 56)
    # =========================================================================
    noi_o_defs = [
        (45, "Nối danh từ với nghĩa tiếng Việt:",
         [{"left": "der Kuli", "right": "bút bi"}, {"left": "die Brille", "right": "kính đeo mắt"}, {"left": "das Heft", "right": "quyển vở"}, {"left": "das Handy", "right": "điện thoại di động"}],
         "bút bi; kính đeo mắt; quyển vở; điện thoại di động.",
         "**der Kuli** = bút bi, **die Brille** = kính đeo mắt, **das Heft** = quyển vở, **das Handy** = điện thoại di động."),
        (46, "Nối mạo từ xác định với mạo từ không xác định:",
         [{"left": "der Stuhl", "right": "ein Stuhl"}, {"left": "die Tafel", "right": "eine Tafel"}, {"left": "das Radio", "right": "ein Radio"}, {"left": "der Tisch", "right": "ein Tisch"}],
         "một cái ghế; một cái bảng; một cái đài; một cái bàn.",
         "Giống đực và trung → **ein**; giống cái → **eine**: *ein Stuhl, eine Tafel, ein Radio, ein Tisch*."),
        (47, "Nối cụm xác định với cụm phủ định:",
         [{"left": "der Füller", "right": "kein Füller"}, {"left": "die Lampe", "right": "keine Lampe"}, {"left": "das Bild", "right": "kein Bild"}, {"left": "die Stühle", "right": "keine Stühle"}],
         "không phải bút máy; không phải cái đèn; không phải bức tranh; không phải những cái ghế.",
         "Giống đực và trung → **kein**; giống cái và số nhiều → **keine**: *kein Füller, keine Lampe, kein Bild, keine Stühle*."),
        (48, "Nối ngôi với `sein` ở Präsens:",
         [{"left": "ich", "right": "bin"}, {"left": "du", "right": "bist"}, {"left": "wir", "right": "sind"}, {"left": "ihr", "right": "seid"}],
         "tôi là; bạn là; chúng tôi là; các bạn là.",
         "**bin, bist, sind, seid** là dạng Präsens của `sein`."),
        (49, "Nối ngôi với `sein` ở Präteritum:",
         [{"left": "ich", "right": "war"}, {"left": "du", "right": "warst"}, {"left": "wir", "right": "waren"}, {"left": "ihr", "right": "wart"}],
         "tôi đã là / ở; bạn đã là / ở; chúng tôi đã là / ở; các bạn đã là / ở.",
         "**war, warst, waren, wart** là dạng Präteritum của `sein`."),
        (50, "Nối quốc gia với ngôn ngữ (nhóm 1):",
         [{"left": "Polen", "right": "Polnisch"}, {"left": "Frankreich", "right": "Französisch"}, {"left": "Italien", "right": "Italienisch"}, {"left": "Russland", "right": "Russisch"}],
         "tiếng Ba Lan; tiếng Pháp; tiếng Ý; tiếng Nga.",
         "**Polnisch, Französisch, Italienisch, Russisch** — ngôn ngữ của Ba Lan, Pháp, Ý, Nga."),
        (51, "Nối quốc gia với ngôn ngữ (nhóm 2):",
         [{"left": "Spanien", "right": "Spanisch"}, {"left": "Dänemark", "right": "Dänisch"}, {"left": "Griechenland", "right": "Griechisch"}, {"left": "Finnland", "right": "Finnisch"}],
         "tiếng Tây Ban Nha; tiếng Đan Mạch; tiếng Hy Lạp; tiếng Phần Lan.",
         "**Spanisch, Dänisch, Griechisch, Finnisch** — theo quy tắc tên nước + `-isch`."),
        (52, "Nối quốc gia với ngôn ngữ (nhóm 3):",
         [{"left": "Österreich", "right": "Deutsch"}, {"left": "die Türkei", "right": "Türkisch"}, {"left": "die Niederlande", "right": "Niederländisch"}, {"left": "Vietnam", "right": "Vietnamesisch"}],
         "tiếng Đức; tiếng Thổ Nhĩ Kỳ; tiếng Hà Lan; tiếng Việt.",
         "Áo nói **Deutsch**; **Türkisch**, **Niederländisch**, **Vietnamesisch** theo thứ tự."),
        (53, "Nối danh từ hướng với tính từ hướng (4 hướng chính):",
         [{"left": "der Norden", "right": "nördlich"}, {"left": "der Süden", "right": "südlich"}, {"left": "der Osten", "right": "östlich"}, {"left": "der Westen", "right": "westlich"}],
         "bắc; nam; đông; tây.",
         "**nördlich, südlich, östlich, westlich** là tính từ của bốn hướng chính."),
        (54, "Nối danh từ hướng với tính từ hướng (4 hướng phụ):",
         [{"left": "der Nordosten", "right": "nordöstlich"}, {"left": "der Nordwesten", "right": "nordwestlich"}, {"left": "der Südosten", "right": "südöstlich"}, {"left": "der Südwesten", "right": "südwestlich"}],
         "đông bắc; tây bắc; đông nam; tây nam.",
         "**nordöstlich, nordwestlich, südöstlich, südwestlich** là tính từ của bốn hướng phụ."),
        (55, "Nối hướng tiếng Việt với danh từ tiếng Đức:",
         [{"left": "Đông Bắc", "right": "der Nordosten"}, {"left": "Tây Bắc", "right": "der Nordwesten"}, {"left": "Đông Nam", "right": "der Südosten"}, {"left": "Tây Nam", "right": "der Südwesten"}],
         "đông bắc; tây bắc; đông nam; tây nam.",
         "**der Nordosten** = Đông Bắc, **der Nordwesten** = Tây Bắc, **der Südosten** = Đông Nam, **der Südwesten** = Tây Nam."),
        (56, "Nối câu hỏi với câu trả lời:",
         [{"left": "Woher kommst du?", "right": "Aus Polen."}, {"left": "Wo wohnst du?", "right": "In Hanoi."}, {"left": "Wo warst du gestern?", "right": "Im Theater."}, {"left": "Was ist das?", "right": "Das ist ein Kuli."}],
         "Bạn đến từ đâu? — Từ Ba Lan. · Bạn sống ở đâu? — Ở Hà Nội. · Hôm qua bạn ở đâu? — Ở nhà hát. · Đây là gì? — Đây là một cây bút bi.",
         "`Woher` → **Aus Polen.**; `Wo` → **In Hanoi.** / **Im Theater.**; `Was ist das?` → **Das ist ein Kuli.**."),
    ]
    for qn, prompt, pairs, trans, exp in noi_o_defs:
        ans_str = "; ".join(f"{p['left']} ↔ {p['right']}" for p in pairs)
        exs.append(_ex(qn, "noi_o", prompt, None, ans_str, exp, {"noi_o_pairs": pairs, "translation": trans}))

    # =========================================================================
    # NHÓM 6: ĐIỀN 2 CHỖ TRỐNG TẠO CÂU (dien_tao_cau — Câu 57 -> 68)
    # =========================================================================
    dien2_defs = [
        (57, "Điền 2 từ: `Ist das [1] Heft? Nein, das ist [2] Heft.`", "ein / kein",
         "`das Heft` giống trung → hỏi bằng **ein** Heft, phủ định bằng **kein** Heft.",
         "Đây có phải quyển vở không? Không, đây không phải quyển vở.", "Ist das ein Heft? Nein, das ist kein Heft."),
        (58, "Điền 2 từ: `Ist das [1] Brille? Nein, das ist [2] Brille.`", "eine / keine",
         "`die Brille` giống cái → **eine** Brille, **keine** Brille.",
         "Đây có phải một chiếc kính không? Không, đây không phải kính.", "Ist das eine Brille? Nein, das ist keine Brille."),
        (59, "Điền 2 từ: `Das ist [1] Laptop. [2] Laptop ist neu.`", "ein / Der",
         "Lần đầu nhắc → **ein** Laptop; lần sau đã biết → **Der** Laptop (`der Laptop` giống đực).",
         "Đây là một chiếc laptop. Chiếc laptop (đó) thì mới.", "Das ist ein Laptop. Der Laptop ist neu."),
        (60, "Điền 2 từ: `Wir [1] heute in Köln, aber gestern [2] wir in Bonn.`", "sind / waren",
         "`heute` → Präsens, `wir` → **sind**; `gestern` → Präteritum, `wir` → **waren**.",
         "Hôm nay chúng tôi ở Köln, nhưng hôm qua chúng tôi ở Bonn.", "Wir sind heute in Köln, aber gestern waren wir in Bonn."),
        (61, "Điền 2 từ: `Wo [1] du jetzt? Gestern [2] du im Theater.`", "bist / warst",
         "`jetzt` → **bist**; `gestern` → **warst** (ngôi `du`).",
         "Bây giờ bạn ở đâu? Hôm qua bạn ở nhà hát.", "Wo bist du jetzt? Gestern warst du im Theater."),
        (62, "Điền 2 từ: `Ich [1] schon mal in Paris. [2] du schon mal in Rom?`", "war / Warst",
         "`ich` → **war**; câu hỏi Ja/Nein, `du` → **Warst** đứng đầu.",
         "Tôi đã từng ở Paris. Bạn đã từng ở Rome chưa?", "Ich war schon mal in Paris. Warst du schon mal in Rom?"),
        (63, "Điền 2 từ: `Er kommt [1] Italien und spricht [2].`", "aus / Italienisch",
         "Quê quán → **aus** Italien; ngôn ngữ của Ý là **Italienisch**.",
         "Anh ấy đến từ Ý và nói tiếng Ý.", "Er kommt aus Italien und spricht Italienisch."),
        (64, "Điền 2 từ: `Sie kommt [1] der Schweiz und wohnt [2] Berlin.`", "aus / in",
         "Quê quán → **aus** der Schweiz; nơi ở (`Wo?`) → **in** Berlin.",
         "Cô ấy đến từ Thụy Sĩ và sống ở Berlin.", "Sie kommt aus der Schweiz und wohnt in Berlin."),
        (65, "Điền 2 từ: `Hamburg liegt [1] von Hannover, und München liegt [2] von Hannover.`", "nördlich / südlich",
         "Các thành phố tách rời → **nördlich** von Hannover và **südlich** von Hannover.",
         "Hamburg nằm ở phía bắc của Hannover, còn München nằm ở phía nam của Hannover.", "Hamburg liegt nördlich von Hannover, und München liegt südlich von Hannover."),
        (66, "Điền 2 từ: `Bonn liegt [1] Westen von Deutschland, und Dresden liegt [2] Osten von Deutschland.`", "im / im",
         "Cả hai thành phố nằm **trong** nước Đức → **im** Westen, **im** Osten von Deutschland.",
         "Bonn nằm ở miền tây nước Đức, còn Dresden nằm ở miền đông nước Đức.", "Bonn liegt im Westen von Deutschland, und Dresden liegt im Osten von Deutschland."),
        (67, "Điền 2 từ: `Hallo Tom, ich [1] in der Oper. Es [2] sehr schön!`", "bin / ist",
         "Hiện tại: `ich` → **bin**; `es` → **ist**.",
         "Chào Tom, mình đang ở nhà hát opera. Ở đây rất đẹp!", "Hallo Tom, ich bin in der Oper. Es ist sehr schön!"),
        (68, "Điền 2 từ: `Wann [1] ihr in Berlin? Wir [2] letzte Woche dort.`", "wart / waren",
         "`ihr` → **wart**; `wir` → **waren** (quá khứ: `letzte Woche`).",
         "Khi nào các bạn ở Berlin? Chúng tôi đã ở đó tuần trước.", "Wann wart ihr in Berlin? Wir waren letzte Woche dort."),
    ]
    for qn, prompt, ans, exp, trans, audio in dien2_defs:
        p1, p2 = [x.strip() for x in ans.split("/")]
        alts = [f"{p1} / {p2}", f"{p1}/{p2}", f"{p1} {p2}"]
        extra = {"translation": trans, "audio_text": audio, "accepted_answers": alts}
        if qn == 66:
            extra["fact_id"] = "F11"
        exs.append(_ex(qn, "dien_tao_cau", prompt, None, ans, exp, extra))

    # =========================================================================
    # NHÓM 7: NGHE de-DE VÀ ĐIỀN TỪ (nghe_dien — Câu 69 -> 76)
    # =========================================================================
    nghe_defs = [
        (69, "Das ist keine Tasche.", "Das ist ___ Tasche.", "keine", "Đây không phải cái túi.", "`die Tasche` giống cái → phủ định **keine** Tasche.", None),
        (70, "Ist das ein Fernseher?", "Ist das ___ Fernseher?", "ein", "Đây có phải cái tivi không?", "`der Fernseher` giống đực → **ein** Fernseher.", None),
        (71, "Am Samstag waren wir in der Oper.", "Am Samstag ___ wir in der Oper.", "waren", "Hôm thứ Bảy chúng tôi ở nhà hát opera.", "Quá khứ; `wir` + `sein` → **waren**.", None),
        (72, "Warst du schon mal in Portugal?", "___ du schon mal in Portugal?", "Warst", "Bạn đã từng ở Bồ Đào Nha chưa?", "Câu hỏi Ja/Nein: động từ đứng đầu; `du` + `sein` quá khứ → **Warst**.", None),
        (73, "Mein Lehrer kommt aus Österreich.", "Mein Lehrer kommt ___ Österreich.", "aus", "Thầy giáo của tôi đến từ Áo.", "Quê quán → giới từ **aus**.", None),
        (74, "Spricht deine Mutter Polnisch?", "Spricht deine Mutter ___?", "Polnisch", "Mẹ của bạn có nói tiếng Ba Lan không?", "Tên ngôn ngữ của Polen là **Polnisch** (viết hoa, không mạo từ).", None),
        (75, "Bremen liegt im Nordwesten von Deutschland.", "Bremen liegt im ___ von Deutschland.", "Nordwesten", "Bremen nằm ở miền tây bắc nước Đức.", "Bremen nằm **trong** Đức, hướng Tây Bắc → **Nordwesten** (im Nordwesten von Deutschland).", "F09"),
        (76, "Hannover liegt südlich von Hamburg.", "Hannover liegt ___ von Hamburg.", "südlich", "Hannover nằm ở phía nam của Hamburg.", "Hai thành phố tách rời → tính từ **südlich** von Hamburg.", "F21"),
    ]
    for qn, audio, disp, ans, trans, exp, fid in nghe_defs:
        extra = {
            "audio_text": audio,
            "display_sentence": disp,
            "full_sentence": audio,
            "translation": trans,
            "accepted_answers": [ans],
        }
        if fid:
            extra["fact_id"] = fid
        exs.append(_ex(qn, "nghe_dien", f'Nghe và điền từ còn thiếu: „{disp}“', None, ans, exp, extra))

    # =========================================================================
    # NHÓM 8: DỊCH CÂU VIỆT -> ĐỨC (dich_cau_vd — Câu 77 -> 84)
    # =========================================================================
    vd_defs = [
        (77, "Đây là một cây bút chì.", ["Das ist ein Bleistift."], "`der Bleistift` giống đực → **Das ist ein Bleistift.**", None),
        (78, "Đây không phải một chiếc kính. Đây là một chiếc điện thoại.", ["Das ist keine Brille. Das ist ein Handy."], "`die Brille` giống cái → `keine`; `das Handy` giống trung → `ein`: **Das ist keine Brille. Das ist ein Handy.**", None),
        (79, "Tôi có một cái túi. Cái túi thì mới.", ["Ich habe eine Tasche. Die Tasche ist neu."], "Lần đầu → `eine Tasche`; lần sau đã biết → `die Tasche`: **Ich habe eine Tasche. Die Tasche ist neu.**", None),
        (80, "Hôm qua chúng tôi ở nhà hát.", ["Gestern waren wir im Theater.", "Wir waren gestern im Theater."], "`wir` + `sein` quá khứ → `waren`; nếu `gestern` đứng đầu, động từ ở vị trí 2: **Gestern waren wir im Theater.**", None),
        (81, "Bạn đã từng ở Thụy Sĩ chưa? (bạn = du)", ["Warst du schon mal in der Schweiz?"], "`die Schweiz` có mạo từ: **Warst du schon mal in der Schweiz?**", None),
        (82, "Anh ấy đến từ Thổ Nhĩ Kỳ và nói tiếng Thổ Nhĩ Kỳ.", ["Er kommt aus der Türkei und spricht Türkisch."], "`aus der Türkei` (nước có mạo từ) và `Türkisch` (không mạo từ): **Er kommt aus der Türkei und spricht Türkisch.**", None),
        (83, "Hà Nội nằm ở miền bắc Việt Nam.", ["Hanoi liegt im Norden von Vietnam."], "Hà Nội nằm **trong** Việt Nam → **Hanoi liegt im Norden von Vietnam.**", "F01"),
        (84, "München nằm ở phía nam của Berlin.", ["München liegt südlich von Berlin."], "Hai thành phố tách rời → **München liegt südlich von Berlin.**", "F22"),
    ]
    for qn, vi, alts, exp, fid in vd_defs:
        extra = {"translation": vi, "audio_text": alts[0], "accepted_answers": alts}
        if fid:
            extra["fact_id"] = fid
        exs.append(_ex(qn, "dich_cau_vd", f'Dịch sang tiếng Đức: „{vi}“', None, alts[0], exp, extra))

    # =========================================================================
    # NHÓM 9: DỊCH CÂU ĐỨC -> VIỆT (dich_cau_dv — Câu 85 -> 92)
    # =========================================================================
    dv_defs = [
        (85, "Ist das ein Radio? Nein, das ist kein Radio. Das ist ein Fernseher.",
         ["Đây có phải cái đài không? Không, đây không phải cái đài. Đây là cái tivi.", "Đây có phải cái đài không? Không, đây không phải cái đài. Đây là tivi."],
         "**kein Radio** (`das Radio`, n) và **ein Fernseher** (`der Fernseher`, m) = Đây có phải cái đài không? Không, đây không phải cái đài. Đây là cái tivi.", None),
        (86, "Ich war gestern in der Bar. Es war sehr schön.",
         ["Hôm qua tôi ở quán bar. Ở đó rất tuyệt.", "Hôm qua tôi đã ở quán bar. Ở đó rất đẹp.", "Hôm qua tôi ở quán bar. Rất tuyệt."],
         "**war** = quá khứ của `sein` (`ich war`, `es war`); `gestern` = hôm qua → Hôm qua tôi ở quán bar. Ở đó rất tuyệt.", None),
        (87, "Wo wart ihr am Wochenende?",
         ["Cuối tuần các bạn đã ở đâu?", "Cuối tuần các bạn ở đâu?", "Vào cuối tuần các bạn ở đâu?"],
         "**wart** = `ihr` + `sein` ở quá khứ; `am Wochenende` = vào cuối tuần → Cuối tuần các bạn đã ở đâu?", None),
        (88, "Sie kommt aus den Niederlanden und spricht Niederländisch.",
         ["Cô ấy đến từ Hà Lan và nói tiếng Hà Lan."],
         "**aus den Niederlanden** (Hà Lan, số nhiều) và **Niederländisch** (tiếng Hà Lan) → Cô ấy đến từ Hà Lan và nói tiếng Hà Lan.", None),
        (89, "Entschuldigung, sind Sie aus der Schweiz?",
         ["Xin lỗi, ngài đến từ Thụy Sĩ phải không?", "Xin lỗi, ông là người Thụy Sĩ phải không?", "Xin lỗi, bà đến từ Thụy Sĩ phải không?"],
         "**Sie** (lịch sự) + **sind**; **aus der Schweiz** = từ Thụy Sĩ → Xin lỗi, ngài đến từ Thụy Sĩ phải không?", None),
        (90, "Wien liegt östlich von Salzburg.",
         ["Viên nằm ở phía đông của Salzburg.", "Wien nằm ở phía đông của Salzburg.", "Viên nằm ở phía đông Salzburg."],
         "**östlich von** = ở phía đông của (hai thành phố tách rời) → Viên nằm ở phía đông của Salzburg.", "F31"),
        (91, "Spanien liegt im Südwesten von Europa.",
         ["Tây Ban Nha nằm ở phía tây nam châu Âu.", "Tây Ban Nha nằm ở phía tây nam của châu Âu."],
         "**im Südwesten von Europa** = ở phía tây nam châu Âu (Tây Ban Nha nằm **trong** châu Âu) → Tây Ban Nha nằm ở phía tây nam châu Âu.", "F12"),
        (92, 'Sagen wir „du“? Ja, gern!',
         ['Chúng ta xưng „du“ nhé? Vâng, rất sẵn lòng!', 'Chúng ta xưng "du" nhé? Vâng, rất sẵn lòng!', 'Chúng ta gọi nhau là „du“ nhé? Vâng, rất sẵn lòng!'],
         "**Sagen wir „du“?** = Chúng ta xưng „du“ nhé? Vâng, rất sẵn lòng!", None),
    ]
    for qn, de, alts, exp, fid in dv_defs:
        extra = {"translation": alts[0], "audio_text": de, "accepted_answers": alts}
        if fid:
            extra["fact_id"] = fid
        exs.append(_ex(qn, "dich_cau_dv", f'Dịch sang tiếng Việt: „{de}“', None, alts[0], exp, extra))

    # =========================================================================
    # NHÓM 10: SẮP XẾP TỪ THÀNH CÂU (sap_xep_cau — Câu 93 -> 102)
    # =========================================================================
    sap_defs = [
        (93, ["kein Computer", "ist", "Das"], ["Das ist kein Computer."], "Đây không phải máy tính.", "Công thức `S + V + …`: **Das ist kein Computer.**", None),
        (94, ["ein Buch", "das", "Ist"], ["Ist das ein Buch?"], "Đây có phải một quyển sách không?", "Câu hỏi Ja/Nein: động từ đứng đầu: **Ist das ein Buch?**", None),
        (95, ["waren", "Wir", "gestern", "in der Oper"], ["Wir waren gestern in der Oper.", "Gestern waren wir in der Oper."], "Hôm qua chúng tôi ở nhà hát opera.", "**Wir waren gestern in der Oper.** Nếu `gestern` đứng đầu, `waren` vẫn ở vị trí 2.", None),
        (96, ["bist", "Wo", "jetzt", "du"], ["Wo bist du jetzt?"], "Bây giờ bạn ở đâu?", "W-Frage: **Wo bist du jetzt?** (động từ ở vị trí 2).", None),
        (97, ["schon mal", "Warst", "in Wien", "du"], ["Warst du schon mal in Wien?"], "Bạn đã từng ở Wien chưa?", "Câu hỏi Ja/Nein: **Warst du schon mal in Wien?**", None),
        (98, ["aus der Türkei", "kommt", "Meine Freundin"], ["Meine Freundin kommt aus der Türkei."], "Bạn gái của tôi đến từ Thổ Nhĩ Kỳ.", "**Meine Freundin kommt aus der Türkei.** (`aus der Türkei` đi cùng nhau).", None),
        (99, ["spricht", "Mein Opa", "Deutsch und Polnisch"], ["Mein Opa spricht Deutsch und Polnisch."], "Ông tôi nói tiếng Đức và tiếng Ba Lan.", "**Mein Opa spricht Deutsch und Polnisch.**", None),
        (100, ["liegt", "Köln", "im Westen", "von Deutschland"], ["Köln liegt im Westen von Deutschland."], "Köln nằm ở miền tây nước Đức.", "**Köln liegt im Westen von Deutschland.** (Köln nằm trong Đức).", "F06"),
        (101, ["nördlich", "liegt", "von Hannover", "Hamburg"], ["Hamburg liegt nördlich von Hannover."], "Hamburg nằm ở phía bắc của Hannover.", "**Hamburg liegt nördlich von Hannover.**", "F20"),
        (102, ["wir", "Trinken", "zusammen", "Tee"], ["Trinken wir zusammen Tee?"], "Chúng ta cùng uống trà nhé?", "Câu hỏi Ja/Nein: **Trinken wir zusammen Tee?**", None),
    ]
    for qn, toks, alts, trans, exp, fid in sap_defs:
        extra = {"tokens": toks, "translation": trans, "audio_text": alts[0], "accepted_answers": alts}
        if fid:
            extra["fact_id"] = fid
        exs.append(_ex(qn, "sap_xep_cau", f"Sắp xếp: [{' | '.join(toks)}]", None, alts[0], exp, extra))

    # =========================================================================
    # NHÓM 11: PHÂN LOẠI der / die / das (phan_loai_giong — Câu 103 -> 106)
    # =========================================================================
    giong_defs = [
        (103, [("Kuli", "der", "bút bi"), ("Brille", "die", "kính đeo mắt"), ("Heft", "das", "quyển vở"), ("Tisch", "der", "cái bàn")]),
        (104, [("Tafel", "die", "cái bảng"), ("Handy", "das", "điện thoại"), ("Stuhl", "der", "cái ghế"), ("Lampe", "die", "cái đèn")]),
        (105, [("Fernseher", "der", "tivi"), ("Uhr", "die", "đồng hồ"), ("Fenster", "das", "cửa sổ"), ("Tür", "die", "cửa ra vào")]),
        (106, [("Wörterbuch", "das", "từ điển"), ("Kalender", "der", "quyển lịch"), ("Tasche", "die", "cái túi"), ("Radio", "das", "cái đài")]),
    ]
    for qn, items_t in giong_defs:
        items = [{"noun": n, "article": a, "meaning_vi": vi} for n, a, vi in items_t]
        ans = ", ".join(a for _, a, _ in items_t)
        exp = ", ".join(f"**{a} {n}**" for n, a, _ in items_t)
        exs.append(_ex(qn, "phan_loai_giong",
                       f"Xếp 4 danh từ vào đúng mạo từ: {' | '.join(n for n, _, _ in items_t)}",
                       None, ans, exp,
                       {"items": items, "translation": "; ".join(vi for _, _, vi in items_t), "audio_text": ", ".join(f"{a} {n}" for n, a, _ in items_t)}))

    # =========================================================================
    # NHÓM 12: TÌM LỖI VÀ SỬA CÂU (tim_loi_sai — Câu 107 -> 116)
    # =========================================================================
    loi_defs = [
        (107, "Das ist eine Kuli.", "Das ist ein Kuli.", "Đây là một cây bút bi.", "Lỗi **mạo từ**: `der Kuli` giống đực → **Das ist ein Kuli.**", None),
        (108, "Nein, das ist keine Tisch.", "Nein, das ist kein Tisch.", "Không, đây không phải cái bàn.", "Lỗi **phủ định**: `der Tisch` giống đực → **Nein, das ist kein Tisch.**", None),
        (109, "Das sind kein Stühle.", "Das sind keine Stühle.", "Đây không phải những cái ghế.", "Lỗi **số nhiều**: số nhiều phủ định dùng `keine` → **Das sind keine Stühle.**", None),
        (110, "Gestern bin ich in der Bar.", "Gestern war ich in der Bar.", "Hôm qua tôi ở quán bar.", "Lỗi **thì**: `gestern` → Präteritum → **Gestern war ich in der Bar.**", None),
        (111, "Wo warst ihr gestern?", "Wo wart ihr gestern?", "Hôm qua các bạn ở đâu?", "Lỗi **chia động từ**: `ihr` → `wart` → **Wo wart ihr gestern?**", None),
        (112, "Er kommt in Polen.", "Er kommt aus Polen.", "Anh ấy đến từ Ba Lan.", "Lỗi **giới từ**: quê quán dùng `aus` → **Er kommt aus Polen.**", None),
        (113, "Sie spricht Polen.", "Sie spricht Polnisch.", "Cô ấy nói tiếng Ba Lan.", "Lỗi **tên ngôn ngữ**: nói tiếng Ba Lan là `Polnisch`, không phải `Polen` → **Sie spricht Polnisch.**", None),
        (114, "Ich komme aus Türkei.", "Ich komme aus der Türkei.", "Tôi đến từ Thổ Nhĩ Kỳ.", "Lỗi **thiếu mạo từ**: `die Türkei` → **Ich komme aus der Türkei.**", None),
        (115, "Hanoi liegt nördlich von Vietnam.", "Hanoi liegt im Norden von Vietnam.", "Hà Nội nằm ở miền bắc Việt Nam.", "Lỗi **phương hướng**: Hà Nội nằm **trong** Việt Nam → **Hanoi liegt im Norden von Vietnam.**", "F01"),
        (116, "Dresden liegt im Osten von Köln.", "Dresden liegt östlich von Köln.", "Dresden nằm ở phía đông của Köln.", "Lỗi **phương hướng** (cũng là lỗi trên bảng giảng): Dresden không nằm trong Köln → **Dresden liegt östlich von Köln.**", "F24"),
    ]
    for qn, wrong, right, trans, exp, fid in loi_defs:
        extra = {"translation": trans, "audio_text": right, "accepted_answers": [right]}
        if fid:
            extra["fact_id"] = fid
        exs.append(_ex(qn, "tim_loi_sai", f'Câu sai: „{wrong}“ Hãy sửa lại.', None, right, exp, extra))

    # =========================================================================
    # NHÓM 13: ĐỌC HIỂU ĐÚNG / SAI (dung_sai — Câu 117 -> 122)
    # =========================================================================
    txt_a = "Hallo, ich bin Mai. Ich komme aus Vietnam und wohne jetzt in Köln. Meine Muttersprache ist Vietnamesisch, aber ich spreche auch Deutsch und ein bisschen Englisch. Gestern war ich mit meinem Freund Tom im Theater. Er kommt aus der Schweiz. Das Theater war sehr schön."
    txt_a_vi = "Chào, mình là Mai. Mình đến từ Việt Nam và hiện sống ở Köln. Tiếng mẹ đẻ của mình là tiếng Việt, nhưng mình cũng nói tiếng Đức và một chút tiếng Anh. Hôm qua mình đã ở nhà hát cùng bạn Tom. Anh ấy đến từ Thụy Sĩ. Nhà hát rất đẹp."
    txt_b = "Das ist mein Zimmer. Hier ist ein Tisch, ein Stuhl und eine Lampe. Der Tisch ist alt. Das ist kein Computer, das ist ein Fernseher. Mein Handy liegt auf dem Tisch. Es ist neu. Ich habe keine Tafel, aber ich habe ein Whiteboard."
    txt_b_vi = "Đây là phòng của mình. Ở đây có một cái bàn, một cái ghế và một cái đèn. Cái bàn thì cũ. Đây không phải máy tính, đây là tivi. Điện thoại của mình nằm trên bàn. Nó còn mới. Mình không có cái bảng đen, nhưng mình có một cái bảng trắng."

    ds_defs = [
        (117, txt_a, txt_a_vi, "Mai wohnt in Vietnam.", "Mai sống ở Việt Nam.", "Falsch", "**Falsch** — Mai *komme aus Vietnam* nhưng *wohnt jetzt in Köln* (hiện sống ở Köln)."),
        (118, txt_a, txt_a_vi, "Mai spricht Vietnamesisch, Deutsch und ein bisschen Englisch.", "Mai nói tiếng Việt, tiếng Đức và một chút tiếng Anh.", "Richtig", "**Richtig** — Muttersprache Vietnamesisch, dazu Deutsch và ein bisschen Englisch."),
        (119, txt_a, txt_a_vi, "Tom kommt aus Österreich.", "Tom đến từ Áo.", "Falsch", "**Falsch** — *Er kommt aus der Schweiz*: Tom đến từ **Thụy Sĩ**, không phải Áo."),
        (120, txt_b, txt_b_vi, "Der Tisch ist neu.", "Cái bàn thì mới.", "Falsch", "**Falsch** — *Der Tisch ist alt*: cái bàn **cũ**."),
        (121, txt_b, txt_b_vi, "Das Handy ist neu.", "Chiếc điện thoại thì mới.", "Richtig", "**Richtig** — *Mein Handy liegt auf dem Tisch. Es ist neu.* (`es` = `das Handy`)."),
        (122, txt_b, txt_b_vi, "Der Sprecher hat ein Whiteboard.", "Người nói có một cái bảng trắng.", "Richtig", "**Richtig** — *Ich habe keine Tafel, aber ich habe ein Whiteboard.*"),
    ]
    for qn, r_txt, r_vi, stmt, stmt_vi, ans, exp in ds_defs:
        exs.append(_ex(qn, "dung_sai", f'Mệnh đề: „{stmt}“', ["Richtig", "Falsch"], ans, exp,
                       {"reading_text": r_txt, "reading_translation_vi": r_vi, "translation": stmt_vi, "audio_text": r_txt}))

    # =========================================================================
    # NHÓM 14: SẮP XẾP HỘI THOẠI (hoi_thoai_sap_xep — Câu 123 -> 126)
    # =========================================================================
    dlg_defs = [
        (123, "Tình huống: làm quen ở lớp học.", [
            {"id": 1, "speaker": "A", "text": "Entschuldigung, ist hier noch frei?"},
            {"id": 2, "speaker": "B", "text": "Ja, bitte. Sind Sie neu im Deutschkurs?"},
            {"id": 3, "speaker": "A", "text": "Ja, ich bin neu. Sagen wir „du“?"},
            {"id": 4, "speaker": "B", "text": "Gern. Woher kommst du?"},
            {"id": 5, "speaker": "A", "text": "Ich komme aus der Türkei. Und du?"},
            {"id": 6, "speaker": "B", "text": "Ich komme aus Polen."},
        ], "\n".join([
            "1. A: Xin lỗi, ở đây còn trống không ạ?",
            "2. B: Vâng, mời bạn. Bạn mới vào lớp tiếng Đức à?",
            "3. A: Vâng, mình mới vào. Chúng ta xưng „du“ nhé?",
            "4. B: Rất sẵn lòng. Bạn đến từ đâu?",
            "5. A: Mình đến từ Thổ Nhĩ Kỳ. Còn bạn?",
            "6. B: Mình đến từ Ba Lan.",
        ]), "Hỏi chỗ ngồi → trả lời và hỏi lớp → đề nghị `du` → hỏi quê quán → trả lời và hỏi lại → trả lời. Thứ tự 1, 2, 3, 4, 5, 6."),
        (124, "Tình huống: hôm qua bạn ở đâu?", [
            {"id": 1, "speaker": "A", "text": "Hallo Lena! Wo warst du gestern?"},
            {"id": 2, "speaker": "B", "text": "Ich war in der Oper."},
            {"id": 3, "speaker": "A", "text": "Und? Wie war es?"},
            {"id": 4, "speaker": "B", "text": "Es war fantastisch! Warst du schon mal in der Oper?"},
            {"id": 5, "speaker": "A", "text": "Nein, noch nie."},
        ], "\n".join([
            "1. A: Chào Lena! Hôm qua bạn ở đâu?",
            "2. B: Mình ở nhà hát opera.",
            "3. A: Thế nào? Có hay không?",
            "4. B: Tuyệt vời! Bạn đã từng đến nhà hát opera chưa?",
            "5. A: Chưa, chưa bao giờ.",
        ]), "Hỏi (**wo warst du**) → trả lời (**war**) → hỏi cảm nhận → trả lời và hỏi lại → đáp. Thứ tự 1, 2, 3, 4, 5."),
        (125, "Tình huống: đoán đồ vật.", [
            {"id": 1, "speaker": "Lehrerin", "text": "Was ist das?"},
            {"id": 2, "speaker": "Tom", "text": "Ist das ein Handy?"},
            {"id": 3, "speaker": "Lehrerin", "text": "Nein, das ist kein Handy."},
            {"id": 4, "speaker": "Tom", "text": "Dann ist das ein Radio?"},
            {"id": 5, "speaker": "Lehrerin", "text": "Ja, genau. Das ist ein Radio."},
        ], "\n".join([
            "1. Lehrerin: Đây là gì?",
            "2. Tom: Đây có phải điện thoại không?",
            "3. Lehrerin: Không, đây không phải điện thoại.",
            "4. Tom: Vậy đây là cái đài?",
            "5. Lehrerin: Vâng, đúng rồi. Đây là cái đài.",
        ]), "Cô hỏi → đoán lần 1 → phủ định (**kein Handy**) → đoán lần 2 → xác nhận (**ein Radio**). Thứ tự 1, 2, 3, 4, 5."),
        (126, "Tình huống: ngôn ngữ và quê quán.", [
            {"id": 1, "speaker": "A", "text": "Woher kommt dein Lehrer?"},
            {"id": 2, "speaker": "B", "text": "Er kommt aus Österreich."},
            {"id": 3, "speaker": "A", "text": "Spricht er Deutsch?"},
            {"id": 4, "speaker": "B", "text": "Ja, und er spricht auch ein bisschen Französisch."},
            {"id": 5, "speaker": "A", "text": "Toll! Ich möchte auch Französisch lernen."},
        ], "\n".join([
            "1. A: Thầy giáo của bạn đến từ đâu?",
            "2. B: Thầy đến từ Áo.",
            "3. A: Thầy có nói tiếng Đức không?",
            "4. B: Có, và thầy cũng nói một chút tiếng Pháp.",
            "5. A: Hay quá! Mình cũng muốn học tiếng Pháp.",
        ]), "Hỏi quê quán → trả lời → hỏi ngôn ngữ → trả lời → bình luận. Thứ tự 1, 2, 3, 4, 5."),
    ]
    for qn, sit, lines, trans, exp in dlg_defs:
        ord_list = [l["id"] for l in lines]
        exs.append(_ex(qn, "hoi_thoai_sap_xep",
                       f"Sắp xếp các lượt lời thành hội thoại đúng. {sit}",
                       None, ", ".join(str(x) for x in ord_list), exp,
                       {"lines": lines, "correct_order": ord_list, "translation": trans, "audio_text": " ".join(l["text"] for l in lines)}))

    # =========================================================================
    # NHÓM 15: 🆕 ĐIỀN BẢNG CHIA sein (chia_sein_bang — Câu 127 -> 130)
    # =========================================================================
    exs.append(_ex(127, "chia_sein_bang", "Điền bảng chia `sein` ở **Präsens**: ich | du | er/sie/es | wir | ihr | sie/Sie",
                   None, "ich = bin; du = bist; er/sie/es = ist; wir = sind; ihr = seid; sie/Sie = sind",
                   "Präsens của `sein`: **bin, bist, ist, sind, seid, sind**.",
                   {
                       "tense": "Präsens",
                       "rows": [
                           {"pronoun": "ich", "label": "ich", "accepted_answers": ["bin"]},
                           {"pronoun": "du", "label": "du", "accepted_answers": ["bist"]},
                           {"pronoun": "er/sie/es", "label": "er/sie/es", "accepted_answers": ["ist"]},
                           {"pronoun": "wir", "label": "wir", "accepted_answers": ["sind"]},
                           {"pronoun": "ihr", "label": "ihr", "accepted_answers": ["seid"]},
                           {"pronoun": "sie/Sie", "label": "sie/Sie", "accepted_answers": ["sind"]},
                       ],
                       "translation": "tôi là; bạn là; anh ấy / cô ấy / nó là; chúng tôi là; các bạn là; họ / ngài là.",
                       "audio_text": "ich bin, du bist, er ist, wir sind, ihr seid, sie sind",
                   }))
    exs.append(_ex(128, "chia_sein_bang", "Điền bảng chia `sein` ở **Präteritum**: ich | du | er/sie/es | wir | ihr | sie/Sie",
                   None, "ich = war; du = warst; er/sie/es = war; wir = waren; ihr = wart; sie/Sie = waren",
                   "Präteritum của `sein`: **war, warst, war, waren, wart, waren**.",
                   {
                       "tense": "Präteritum",
                       "rows": [
                           {"pronoun": "ich", "label": "ich", "accepted_answers": ["war"]},
                           {"pronoun": "du", "label": "du", "accepted_answers": ["warst"]},
                           {"pronoun": "er/sie/es", "label": "er/sie/es", "accepted_answers": ["war"]},
                           {"pronoun": "wir", "label": "wir", "accepted_answers": ["waren"]},
                           {"pronoun": "ihr", "label": "ihr", "accepted_answers": ["wart"]},
                           {"pronoun": "sie/Sie", "label": "sie/Sie", "accepted_answers": ["waren"]},
                       ],
                       "translation": "tôi đã là / ở; bạn đã là / ở; anh ấy / cô ấy / nó đã là / ở; chúng tôi đã là / ở; các bạn đã là / ở; họ / ngài đã là / ở.",
                       "audio_text": "ich war, du warst, er war, wir waren, ihr wart, sie waren",
                   }))
    exs.append(_ex(129, "chia_sein_bang", "Điền `sein` ở **Präteritum**: `Gestern [ich] ___ in Köln, [du] ___ in Bonn, [Lan] ___ zu Hause, [wir] ___ im Kino, [ihr] ___ im Park, [die Kinder] ___ in der Schule.`",
                   None, "1) war; 2) warst; 3) war; 4) waren; 5) wart; 6) waren",
                   "`gestern` → Präteritum: **war** (ich), **warst** (du), **war** (Lan = sie), **waren** (wir), **wart** (ihr), **waren** (die Kinder).",
                   {
                       "tense": "Präteritum",
                       "rows": [
                           {"pronoun": "ich", "label": "1) Gestern [ich] ___ in Köln", "accepted_answers": ["war"]},
                           {"pronoun": "du", "label": "2) [du] ___ in Bonn", "accepted_answers": ["warst"]},
                           {"pronoun": "Lan (sie)", "label": "3) [Lan] ___ zu Hause", "accepted_answers": ["war"]},
                           {"pronoun": "wir", "label": "4) [wir] ___ im Kino", "accepted_answers": ["waren"]},
                           {"pronoun": "ihr", "label": "5) [ihr] ___ im Park", "accepted_answers": ["wart"]},
                           {"pronoun": "die Kinder", "label": "6) [die Kinder] ___ in der Schule", "accepted_answers": ["waren"]},
                       ],
                       "translation": "Hôm qua tôi ở Köln, bạn ở Bonn, Lan ở nhà, chúng tôi ở rạp phim, các bạn ở công viên, bọn trẻ ở trường.",
                       "audio_text": "Gestern war ich in Köln, du warst in Bonn, Lan war zu Hause, wir waren im Kino, ihr wart im Park, die Kinder waren in der Schule.",
                   }))
    exs.append(_ex(130, "chia_sein_bang", "Điền `sein` ở **Präsens**: `Heute [ich] ___ müde, [du] ___ da, [Tom] ___ krank, [wir] ___ im Kurs, [ihr] ___ hier, [Sie] ___ nett.`",
                   None, "1) bin; 2) bist; 3) ist; 4) sind; 5) seid; 6) sind",
                   "`heute` → Präsens: **bin** (ich), **bist** (du), **ist** (Tom), **sind** (wir), **seid** (ihr), **sind** (Sie).",
                   {
                       "tense": "Präsens",
                       "rows": [
                           {"pronoun": "ich", "label": "1) Heute [ich] ___ müde", "accepted_answers": ["bin"]},
                           {"pronoun": "du", "label": "2) [du] ___ da", "accepted_answers": ["bist"]},
                           {"pronoun": "Tom (er)", "label": "3) [Tom] ___ krank", "accepted_answers": ["ist"]},
                           {"pronoun": "wir", "label": "4) [wir] ___ im Kurs", "accepted_answers": ["sind"]},
                           {"pronoun": "ihr", "label": "5) [ihr] ___ hier", "accepted_answers": ["seid"]},
                           {"pronoun": "Sie", "label": "6) [Sie] ___ nett", "accepted_answers": ["sind"]},
                       ],
                       "translation": "Hôm nay tôi mệt, bạn có mặt, Tom bị ốm, chúng tôi ở trong lớp, các bạn ở đây, ngài tốt bụng.",
                       "audio_text": "Heute bin ich müde, du bist da, Tom ist krank, wir sind im Kurs, ihr seid hier, Sie sind nett.",
                   }))

    # =========================================================================
    # NHÓM 16: 🆕 VIẾT CÂU TRẢ LỜI PHỦ ĐỊNH (viet_lai_cau_kein — Câu 131 -> 136)
    # =========================================================================
    kein_defs = [
        (131, "Ist das ein Bleistift?", "Bleistift", "Füller", "der Füller", "🖋️", "bút máy",
         "Không, đây không phải bút chì. Đây là bút máy.", "`der Bleistift` và `der Füller` giống đực: **Nein, das ist kein Bleistift. Das ist ein Füller.**"),
        (132, "Ist das eine Lampe?", "Lampe", "Uhr", "die Uhr", "⌚", "đồng hồ",
         "Không, đây không phải cái đèn. Đây là cái đồng hồ.", "`die Lampe` và `die Uhr` giống cái: **Nein, das ist keine Lampe. Das ist eine Uhr.**"),
        (133, "Ist das ein Fenster?", "Fenster", "Tür", "die Tür", "🚪", "cửa ra vào",
         "Không, đây không phải cửa sổ. Đây là cửa ra vào.", "`das Fenster` giống trung → `kein`; `die Tür` giống cái → `eine`: **Nein, das ist kein Fenster. Das ist eine Tür.**"),
        (134, "Ist das ein Laptop?", "Laptop", "Computer", "der Computer", "🖥️", "máy tính (để bàn)",
         "Không, đây không phải laptop. Đây là máy tính (để bàn).", "Cả hai giống đực: **Nein, das ist kein Laptop. Das ist ein Computer.**"),
        (135, "Sind das Stühle?", "Stuhl", "Tisch", "die Tische", "🪵", "những cái bàn",
         "Không, đây không phải những cái ghế. Đây là những cái bàn.", "Số nhiều: `keine Stühle`, và không dùng `ein`: **Nein, das sind keine Stühle. Das sind Tische.**"),
        (136, "Ist das eine Tasche?", "Tasche", "Rucksack", "der Rucksack", "🎒", "chiếc ba lô",
         "Không, đây không phải cái túi. Đây là một chiếc ba lô.", "`die Tasche` giống cái → `keine`; `der Rucksack` giống đực → `ein`: **Nein, das ist keine Tasche. Das ist ein Rucksack.**"),
    ]
    for qn, q_de, asked_k, real_k, real_lbl, emoji, real_vi, trans, exp in kein_defs:
        a_obj = dict(NOUN_BY_NAME[asked_k])
        r_obj = dict(NOUN_BY_NAME[real_k])
        if qn == 135:
            a_obj["gender"] = "pl"
            r_obj["gender"] = "pl"
        ans = neg_answer(a_obj, r_obj)
        alts = [ans, ans.replace(". Das", ", das")]
        exs.append(_ex(qn, "viet_lai_cau_kein",
                       f'Câu hỏi: „{q_de}“ — Vật thật: {real_lbl}. Hãy trả lời phủ định rồi nêu vật đúng.',
                       None, ans, exp,
                       {
                           "question_de": q_de,
                           "real_object": {"noun": real_lbl, "emoji": emoji, "meaning_vi": real_vi},
                           "accepted_answers": alts,
                           "translation": trans,
                           "audio_text": ans,
                       }))

    # =========================================================================
    # NHÓM 17: 🆕 NHÌN LA BÀN CHỌN HƯỚNG (chon_huong_la_ban — Câu 137 -> 142)
    # =========================================================================
    lb_defs = [
        (137, "N", "noun", "La bàn tô sáng hướng **Bắc (N)**. Chọn danh từ đúng.",
         ["der Süden", "der Norden", "der Osten", "der Westen"], "der Norden", "Phía bắc.", "Hướng Bắc là **der Norden** (tính từ: `nördlich`)."),
        (138, "SO", "noun", "La bàn tô sáng hướng **Đông Nam (SO)**. Chọn danh từ đúng.",
         ["der Südosten", "der Südwesten", "der Nordosten", "der Osten"], "der Südosten", "Phía đông nam.", "Đông Nam là **der Südosten** (tính từ: `südöstlich`)."),
        (139, "W", "adjective", "La bàn tô sáng hướng **Tây (W)**. Chọn tính từ đúng.",
         ["nördlich", "westlich", "östlich", "südlich"], "westlich", "Ở phía tây.", "Hướng Tây → tính từ **westlich** (danh từ: `der Westen`)."),
        (140, "NW", "adjective", "La bàn tô sáng hướng **Tây Bắc (NW)**. Chọn tính từ đúng.",
         ["nordwestlich", "nordöstlich", "südwestlich", "westlich"], "nordwestlich", "Ở phía tây bắc.", "Tây Bắc → tính từ **nordwestlich** (danh từ: `der Nordwesten`)."),
        (141, "NO", "noun", "La bàn tô sáng hướng **Đông Bắc (NO)**. Chọn danh từ đúng.",
         ["der Nordosten", "der Nordwesten", "der Südosten", "der Norden"], "der Nordosten", "Phía đông bắc.", "Đông Bắc là **der Nordosten** (tính từ: `nordöstlich`)."),
        (142, "SW", "adjective", "La bàn tô sáng hướng **Tây Nam (SW)**. Chọn tính từ đúng.",
         ["südwestlich", "südöstlich", "nordwestlich", "südlich"], "südwestlich", "Ở phía tây nam.", "Tây Nam → tính từ **südwestlich** (danh từ: `der Südwesten`)."),
    ]
    for qn, dcode, mode, prompt, opts, ans, trans, exp in lb_defs:
        exs.append(_ex(qn, "chon_huong_la_ban", prompt, opts, ans, exp,
                       {"direction_code": dcode, "mode": mode, "translation": trans, "audio_text": ans}))

    # =========================================================================
    # NHÓM 18: 🆕 NHÌN BẢN ĐỒ CHỌN CÂU ĐÚNG (chon_cau_dia_ly — Câu 143 -> 150)
    # =========================================================================
    geo_defs = [
        (143, "F20", "Bản đồ (A = Hamburg, B = Hannover; hai thành phố riêng): Hamburg nằm ở phía bắc của Hannover. Chọn câu đúng.",
         ["Hamburg liegt nördlich von Hannover.", "Hamburg liegt Norden von Hannover.", "Hamburg liegt südlich von Hannover.", "Hamburg liegt im Süden von Hannover."],
         "Hamburg liegt nördlich von Hannover.", "Hamburg nằm ở phía bắc của Hannover.", "Hai nơi tách rời → tính từ: **Hamburg liegt nördlich von Hannover.**"),
        (144, "F05", "Bản đồ (A = München nằm trong B = Deutschland): München nằm ở miền nam nước Đức. Chọn câu đúng.",
         ["München liegt südlich von Deutschland.", "München liegt im Süden von Deutschland.", "München liegt im Norden von Deutschland.", "München liegt nördlich von Deutschland."],
         "München liegt im Süden von Deutschland.", "München nằm ở miền nam nước Đức.", "München nằm **trong** Đức → **München liegt im Süden von Deutschland.**"),
        (145, "F24", "Bản đồ (A = Dresden, B = Köln; hai thành phố riêng): Dresden nằm ở phía đông của Köln. Chọn câu đúng.",
         ["Dresden liegt westlich von Köln.", "Dresden liegt im Osten von Köln.", "Dresden liegt östlich von Köln.", "Dresden liegt östlich Köln."],
         "Dresden liegt östlich von Köln.", "Dresden nằm ở phía đông của Köln.", "Dresden không nằm trong Köln → **Dresden liegt östlich von Köln.** (Câu `im Osten von Köln` là lỗi trên bảng giảng.)"),
        (146, "F09", "Bản đồ (A = Bremen nằm trong B = Deutschland): Bremen nằm ở miền tây bắc nước Đức. Chọn câu đúng.",
         ["Bremen liegt nordwestlich von Deutschland.", "Bremen liegt im Nordwesten von Deutschland.", "Bremen liegt im Südosten von Deutschland.", "Bremen liegt südöstlich von Deutschland."],
         "Bremen liegt im Nordwesten von Deutschland.", "Bremen nằm ở miền tây bắc nước Đức.", "Bremen nằm **trong** Đức → **Bremen liegt im Nordwesten von Deutschland.**"),
        (147, "F36", "Bản đồ (A = Haiphong, B = Hanoi; hai thành phố riêng): Hải Phòng nằm ở phía đông của Hà Nội. Chọn câu đúng.",
         ["Haiphong liegt im Osten von Hanoi.", "Haiphong liegt westlich von Hanoi.", "Haiphong liegt östlich von Hanoi.", "Haiphong liegt im Westen von Hanoi."],
         "Haiphong liegt östlich von Hanoi.", "Hải Phòng nằm ở phía đông của Hà Nội.", "Hai thành phố tách rời → **Haiphong liegt östlich von Hanoi.**"),
        (148, "F27", "Bản đồ (A = Polen, B = Deutschland; hai nước riêng): Ba Lan nằm ở phía đông của nước Đức. Chọn câu đúng.",
         ["Polen liegt westlich von Deutschland.", "Polen liegt im Osten von Deutschland.", "Polen liegt östlich von Deutschland.", "Polen liegt nördlich von Deutschland."],
         "Polen liegt östlich von Deutschland.", "Ba Lan nằm ở phía đông của nước Đức.", "Ba Lan không nằm trong Đức → **Polen liegt östlich von Deutschland.**"),
        (149, "F12", "Bản đồ (A = Spanien nằm trong B = Europa): Tây Ban Nha nằm ở phía tây nam châu Âu. Chọn câu đúng.",
         ["Spanien liegt südwestlich von Europa.", "Spanien liegt im Südwesten von Europa.", "Spanien liegt im Nordosten von Europa.", "Spanien liegt nordöstlich von Europa."],
         "Spanien liegt im Südwesten von Europa.", "Tây Ban Nha nằm ở phía tây nam châu Âu.", "Tây Ban Nha nằm **trong** châu Âu → **Spanien liegt im Südwesten von Europa.**"),
        (150, "F28", "Bản đồ (A = Frankreich, B = Deutschland; hai nước riêng): Pháp nằm ở phía tây của nước Đức. Chọn câu đúng.",
         ["Frankreich liegt westlich von Deutschland.", "Frankreich liegt im Westen von Deutschland.", "Frankreich liegt östlich von Deutschland.", "Frankreich liegt im Osten von Deutschland."],
         "Frankreich liegt westlich von Deutschland.", "Pháp nằm ở phía tây của nước Đức.", "Pháp không nằm trong Đức → **Frankreich liegt westlich von Deutschland.**"),
    ]
    for qn, fid, prompt, opts, ans, trans, exp in geo_defs:
        exs.append(_ex(qn, "chon_cau_dia_ly", prompt, opts, ans, exp,
                       {"fact_id": fid, "translation": trans, "audio_text": ans}))

    return exs


def seed_lesson_13():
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
    lesson_title = "Bài 13: Ôn tập A1 — Mạo từ, Động từ sein, Quốc gia – Ngôn ngữ & Phương hướng"
    grammar_html = build_grammar_html()

    cursor.execute(
        "SELECT id FROM lessons WHERE level_id = ? AND title LIKE '%Bài 13%' ORDER BY CASE WHEN id = 27 THEN 0 ELSE 1 END, id LIMIT 1;",
        (a1_id,),
    )
    existing_b13 = cursor.fetchone()
    if existing_b13:
        lesson_id = existing_b13["id"]
        cursor.execute(
            "UPDATE lessons SET level_id = ?, title = ?, grammar_content = ? WHERE id = ?;",
            (a1_id, lesson_title, grammar_html, lesson_id),
        )
    else:
        lesson_id = 27
        cursor.execute("SELECT id FROM lessons WHERE id = ?;", (lesson_id,))
        existing = cursor.fetchone()
        if existing:
            cursor.execute(
                "UPDATE lessons SET level_id = ?, title = ?, grammar_content = ? WHERE id = ?;",
                (a1_id, lesson_title, grammar_html, lesson_id),
            )
        else:
            cursor.execute(
                "INSERT INTO lessons (id, level_id, title, grammar_content) VALUES (?, ?, ?, ?);",
                (lesson_id, a1_id, lesson_title, grammar_html),
            )

    # Xóa chỉ dữ liệu của Bài 13 để nạp lại sạch sẽ
    cursor.execute("DELETE FROM vocabularies WHERE lesson_id = ?;", (lesson_id,))
    cursor.execute("DELETE FROM exercises WHERE lesson_id = ?;", (lesson_id,))

    for word, article, meaning, example in VOCABS_50:
        cursor.execute(
            "INSERT INTO vocabularies (lesson_id, german_word, article, vietnamese_meaning, example_sentence) VALUES (?, ?, ?, ?, ?);",
            (lesson_id, word, article, meaning, example),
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
    print(f"✅ Đã xây dựng lại hoàn chỉnh {lesson_title} (id={lesson_id}): {len(VOCABS_50)} từ vựng, {len(exercises_150)} bài tập.")


if __name__ == "__main__":
    seed_lesson_13()
