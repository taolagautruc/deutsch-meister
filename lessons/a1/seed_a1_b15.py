# -*- coding: utf-8 -*-
"""
Nạp dữ liệu hoàn chỉnh cho Bài 15 (A1): Ôn tập A1 (§6 + §7)
- 8 học phần lý thuyết chuẩn hóa theo mục 0.4 + 6 container SVG (V1-V6) + 0 link YouTube
- 40 thẻ danh từ (2 chủ đề × 20 thẻ) theo mục 1.2
- ĐÚNG 150 bài tập cố định độc nhất theo 18 dạng (16,16,6,6,8,10,10,8,8,10,4,10,6,4,6,8,8,6)
"""
from __future__ import annotations

import json
import os
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from database import get_connection
from lessons.a1.b15_engine import (
    VOCABS_40,
    FIXED_DIALOGUES_B15,
    cardinal,
    ordinal,
    date_words,
    date_nom_words,
    price_words,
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
        f'<button type="button" onclick="b15_speakGerman(\'{safe}\')" '
        f'class="inline-flex items-center gap-1 px-2 py-0.5 rounded-md bg-indigo-50 hover:bg-indigo-100 '
        f'text-indigo-700 border border-indigo-200 text-xs font-bold cursor-pointer align-middle" '
        f'title="Nghe phát âm tiếng Đức">{label}</button>'
    )


def build_grammar_html() -> str:
    # Bảng 3.1: 0-20
    rows_0_20 = []
    for base in range(7):
        c1, c2, c3 = base, base + 7, base + 14
        cells = []
        for n in (c1, c2, c3):
            w = cardinal(n)
            cells.append(
                f'<td class="p-2 font-bold text-center border-b border-slate-100">{n}</td>'
                f'<td class="p-2 border-b border-slate-100">{w} {_btn(w)}</td>'
            )
        rows_0_20.append(f"<tr>{''.join(cells)}</tr>")

    # Bảng 4.2: 1.-31.
    rows_ord_31 = []
    irr_notes = {
        1: "bất quy tắc",
        3: "bất quy tắc",
        7: "bất quy tắc (không siebente)",
        8: "bất quy tắc (chỉ một t)",
        19: "1–19 thêm -te",
        20: "từ 20 trở lên thêm -ste",
        31: "einunddreißigste",
    }
    for d in range(1, 32):
        o_nom = ordinal(d, "e")
        o_dat = f"am {ordinal(d, 'en')}"
        note = irr_notes.get(d, "")
        rows_ord_31.append(
            f'<tr class="border-b border-slate-100">'
            f'<td class="p-1.5 text-center font-bold">{d}.</td>'
            f'<td class="p-1.5 font-semibold">{o_nom} {_btn(o_nom)}</td>'
            f'<td class="p-1.5 font-semibold">{o_dat} {_btn(o_dat)}</td>'
            f'<td class="p-1.5 text-xs text-slate-600">{note}</td>'
            f"</tr>"
        )

    # Bảng 4.3: 12 tháng
    months_info = [
        ("Januar", "der erste", "im Januar"),
        ("Februar", "der zweite", "im Februar"),
        ("März", "der dritte", "im März"),
        ("April", "der vierte", "im April"),
        ("Mai", "der fünfte", "im Mai"),
        ("Juni", "der sechste", "im Juni"),
        ("Juli", "der siebte", "im Juli"),
        ("August", "der achte", "im August"),
        ("September", "der neunte", "im September"),
        ("Oktober", "der zehnte", "im Oktober"),
        ("November", "der elfte", "im November"),
        ("Dezember", "der zwölfte", "im Dezember"),
    ]
    rows_months = []
    for idx, (mn, m_ord, m_im) in enumerate(months_info, 1):
        rows_months.append(
            f'<tr class="border-b border-slate-100">'
            f'<td class="p-2 text-center font-bold">{idx}</td>'
            f'<td class="p-2 font-bold">{mn} {_btn(mn)}</td>'
            f'<td class="p-2">{m_ord}</td>'
            f'<td class="p-2">{m_im} {_btn(m_im)}</td>'
            f"</tr>"
        )

    # Bảng 4.4: 6 ngày sinh bảng giảng
    board_dates = [
        ("12.4.1990", date_words(12, 4, 1990, False), date_words(12, 4, 1990, True)),
        ("5.12.2009", date_words(5, 12, 2009, False), date_words(5, 12, 2009, True)),
        ("17.8.1993", date_words(17, 8, 1993, False), date_words(17, 8, 1993, True)),
        ("9.11.2012", date_words(9, 11, 2012, False), date_words(9, 11, 2012, True)),
        ("16.1.1978", date_words(16, 1, 1978, False), date_words(16, 1, 1978, True)),
        ("24.3.2022", date_words(24, 3, 2022, False), date_words(24, 3, 2022, True)),
    ]
    rows_bdates = []
    for raw_d, w1, w2 in board_dates:
        s1 = f"Ich bin am {w1} geboren."
        s2 = f"Ich bin am {w2} geboren."
        rows_bdates.append(
            f'<tr class="border-b border-slate-100">'
            f'<td class="p-2 font-bold text-center">{raw_d}</td>'
            f'<td class="p-2">am {w1} {_btn(s1)}</td>'
            f'<td class="p-2">am {w2} {_btn(s2)}</td>'
            f"</tr>"
        )

    return f"""
<div class="space-y-6">
  <!-- HEADER -->
  <div class="p-6 rounded-3xl bg-gradient-to-br from-slate-900 via-indigo-950 to-slate-900 text-white shadow-xl border border-indigo-500/30 space-y-4">
    <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-indigo-500/20 border border-indigo-400/40 text-indigo-200 text-xs font-extrabold tracking-wide">
      ÔN TẬP A1 · AKKUSATIV · MODALVERBEN · ZAHLEN &amp; DATUM · DATIV (WO?) (BÀI 15)
    </div>
    <h2 class="text-2xl sm:text-3xl font-black tracking-tight leading-snug">
      Ôn tập A1: Akkusativ, Modalverben, Số đếm – Số thứ tự – Ngày tháng &amp; Giới từ + Dativ
    </h2>
    <p class="text-slate-200 text-sm leading-relaxed">
      Hệ thống hóa toàn diện <b>8 học phần lý thuyết</b>, <b>6 sơ đồ tương tác SVG (V1–V6)</b>, <b>40 thẻ danh từ + 14 thẻ động từ</b> và <b>150 bài tập chuẩn 18 dạng</b> cho chặng ôn tập §6 + §7 (Artikelwörter im Akkusativ, Modalverben können/müssen, Zahlen &amp; Ordinalzahlen, Ngày sinh, Sơ đồ tòa nhà và Giới từ + Dativ).
    </p>
    <div class="flex flex-wrap gap-2 pt-1 text-xs font-extrabold">
      <span class="px-3 py-1 rounded-xl bg-blue-500/20 border border-blue-400/40 text-blue-200">Akkusativ</span>
      <span class="px-3 py-1 rounded-xl bg-purple-500/20 border border-purple-400/40 text-purple-200">Modalverben</span>
      <span class="px-3 py-1 rounded-xl bg-amber-500/20 border border-amber-400/40 text-amber-200">Zahlen &amp; Datum</span>
      <span class="px-3 py-1 rounded-xl bg-teal-500/20 border border-teal-400/40 text-teal-200">Gebäude</span>
      <span class="px-3 py-1 rounded-xl bg-rose-500/20 border border-rose-400/40 text-rose-200">Dativ (Wo?)</span>
    </div>
  </div>

  <!-- HỌC PHẦN 1 -->
  <section class="p-5 sm:p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-4">
    <div class="flex items-center gap-3">
      <span class="w-8 h-8 rounded-xl bg-blue-600 text-white font-black flex items-center justify-center text-sm">1</span>
      <h3 class="text-lg sm:text-xl font-black text-slate-900">Artikelwörter im Akkusativ (Mạo từ ở Cách 4)</h3>
    </div>

    <div class="p-4 rounded-2xl bg-blue-50 border border-blue-200 text-sm text-slate-800 space-y-2">
      <p><b>1.1. Akkusativ là gì?</b></p>
      <ul class="list-disc pl-5 space-y-1">
        <li><b>Nominativ (C1)</b> = chủ ngữ — hỏi <code>Wer?</code> (ai) / <code>Was?</code> (cái gì) + động từ.</li>
        <li><b>Akkusativ (C4)</b> = <b>tân ngữ trực tiếp</b> — hỏi <code>Wen?</code> (ai) / <code>Was?</code> (cái gì) + động từ + chủ ngữ.</li>
        <li>Ví dụ <i>„Tom isst einen Kuchen.“</i> {_btn("Tom isst einen Kuchen.")}: <code>Wer isst?</code> → Tom (Nom); <code>Was isst Tom?</code> → einen Kuchen (Akk).</li>
      </ul>
      <div class="p-3 rounded-xl bg-amber-50 border border-amber-300 text-amber-950 font-bold text-xs">
        ⚠️ Chỉ <b>GIỐNG ĐỰC (m)</b> đổi hình thức khi sang Akkusativ. Giống cái (f), giống trung (n) và số nhiều (PL) <b>giữ nguyên</b> như Nominativ!
      </div>
    </div>

    <h4 class="font-black text-slate-800 text-sm">1.2. Bảng Nominativ → Akkusativ</h4>
    <div class="overflow-x-auto">
      <table class="w-full text-xs sm:text-sm border border-slate-200 rounded-xl overflow-hidden">
        <thead class="bg-slate-100 text-slate-800">
          <tr><th class="p-2.5 text-left">Giống</th><th class="p-2.5 text-left">Xác định (Nom → Akk)</th><th class="p-2.5 text-left">Bất định (Nom → Akk)</th><th class="p-2.5 text-left">Phủ định kein</th><th class="p-2.5 text-left">Sở hữu mein</th></tr>
        </thead>
        <tbody class="divide-y divide-slate-100">
          <tr class="bg-amber-50/70 font-bold"><td class="p-2.5">m (đực)</td><td class="p-2.5">der → <b>den</b></td><td class="p-2.5">ein → <b>einen</b></td><td class="p-2.5">kein → <b>keinen</b></td><td class="p-2.5">mein → <b>meinen</b></td></tr>
          <tr><td class="p-2.5 font-bold">f (cái)</td><td class="p-2.5">die → <b>die</b></td><td class="p-2.5">eine → <b>eine</b></td><td class="p-2.5">keine → <b>keine</b></td><td class="p-2.5">meine → <b>meine</b></td></tr>
          <tr><td class="p-2.5 font-bold">n (trung)</td><td class="p-2.5">das → <b>das</b></td><td class="p-2.5">ein → <b>ein</b></td><td class="p-2.5">kein → <b>kein</b></td><td class="p-2.5">mein → <b>mein</b></td></tr>
          <tr><td class="p-2.5 font-bold">PL (số nhiều)</td><td class="p-2.5">die → <b>die</b></td><td class="p-2.5">(không có) → <b>–</b></td><td class="p-2.5">keine → <b>keine</b></td><td class="p-2.5">meine → <b>meine</b></td></tr>
        </tbody>
      </table>
    </div>
    <div class="text-xs sm:text-sm text-slate-700 space-y-1">
      <p>• <i>„Ich habe einen Computer.“</i> — Tôi có một cái máy tính. {_btn("Ich habe einen Computer.")}</p>
      <p>• <i>„Sie hat eine Tasche.“</i> — Cô ấy có một cái túi. {_btn("Sie hat eine Tasche.")}</p>
      <p>• <i>„Er hat ein Auto.“</i> — Anh ấy có một chiếc ô tô. {_btn("Er hat ein Auto.")}</p>
      <p>• <i>„Ich habe keine Kinder.“</i> — Tôi không có con. {_btn("Ich habe keine Kinder.")}</p>
    </div>

    <h4 class="font-black text-slate-800 text-sm">1.3. Mạo từ sở hữu ở Akkusativ (9 chủ sở hữu × 4 loại danh từ)</h4>
    <p class="text-xs text-slate-600">Quy tắc: chủ sở hữu quyết định từ gốc, danh từ bị sở hữu quyết định đuôi Akk (m <b>-en</b>, f <b>-e</b>, n không đuôi, PL <b>-e</b>). Lưu ý: <b>Bài 15 được dùng</b> giống đực Akkusativ (<code>meinen, deinen, seinen, ihren, unseren, euren, Ihren</code>).</p>
    <div class="overflow-x-auto">
      <table class="w-full text-xs border border-slate-200 rounded-xl overflow-hidden">
        <thead class="bg-slate-100"><tr><th class="p-2 text-left">Chủ sở hữu</th><th class="p-2 text-left">m (der Bruder)</th><th class="p-2 text-left">f (die Schwester)</th><th class="p-2 text-left">n (das Auto)</th><th class="p-2 text-left">PL (die Eltern)</th></tr></thead>
        <tbody class="divide-y divide-slate-100">
          <tr><td class="p-2 font-bold">ich</td><td class="p-2"><b>meinen</b> Bruder</td><td class="p-2"><b>meine</b> Schwester</td><td class="p-2"><b>mein</b> Auto</td><td class="p-2"><b>meine</b> Eltern</td></tr>
          <tr><td class="p-2 font-bold">du</td><td class="p-2"><b>deinen</b> Bruder</td><td class="p-2"><b>deine</b> Schwester</td><td class="p-2"><b>dein</b> Auto</td><td class="p-2"><b>deine</b> Eltern</td></tr>
          <tr><td class="p-2 font-bold">er / es</td><td class="p-2"><b>seinen</b> Bruder</td><td class="p-2"><b>seine</b> Schwester</td><td class="p-2"><b>sein</b> Auto</td><td class="p-2"><b>seine</b> Eltern</td></tr>
          <tr><td class="p-2 font-bold">sie (cô ấy) / sie (họ)</td><td class="p-2"><b>ihren</b> Bruder</td><td class="p-2"><b>ihre</b> Schwester</td><td class="p-2"><b>ihr</b> Auto</td><td class="p-2"><b>ihre</b> Eltern</td></tr>
          <tr><td class="p-2 font-bold">wir</td><td class="p-2"><b>unseren</b> Bruder</td><td class="p-2"><b>unsere</b> Schwester</td><td class="p-2"><b>unser</b> Auto</td><td class="p-2"><b>unsere</b> Eltern</td></tr>
          <tr class="bg-amber-50/70"><td class="p-2 font-bold">ihr (các bạn)</td><td class="p-2"><b>euren</b> Bruder</td><td class="p-2"><b>eure</b> Schwester</td><td class="p-2"><b>euer</b> Auto</td><td class="p-2"><b>eure</b> Eltern</td></tr>
          <tr><td class="p-2 font-bold">Sie (ngài)</td><td class="p-2"><b>Ihren</b> Bruder</td><td class="p-2"><b>Ihre</b> Schwester</td><td class="p-2"><b>Ihr</b> Auto</td><td class="p-2"><b>Ihre</b> Eltern</td></tr>
        </tbody>
      </table>
    </div>
    <p class="text-xs text-slate-700">⚠️ <code>euer</code> bỏ <code>e</code> khi thêm đuôi: <b>eure, euren</b>. Phân biệt 3 nghĩa <code>ihr/Ihr</code>: <i>Sie besucht ihren Opa</i> (cô ấy) {_btn("Sie besucht ihren Opa.")} · <i>Sie besuchen ihren Opa</i> (họ) {_btn("Sie besuchen ihren Opa.")} · <i>Besuchen Sie Ihren Opa?</i> (ngài) {_btn("Besuchen Sie Ihren Opa?")}</p>

    <h4 class="font-black text-slate-800 text-sm">1.4 – 1.7. Mạo từ bất định → xác định, kein / nicht &amp; 4 đoạn bảng giảng</h4>
    <div class="overflow-x-auto">
      <table class="w-full text-xs sm:text-sm border border-slate-200 rounded-xl overflow-hidden">
        <thead class="bg-slate-100"><tr><th class="p-2 text-left">Câu tiếng Đức</th><th class="p-2 text-left">Dịch tiếng Việt</th><th class="p-2 text-left">Phân tích</th></tr></thead>
        <tbody class="divide-y divide-slate-100">
          <tr><td class="p-2 font-medium"><i>Thomas hat ein Auto. Sein Auto ist neu und kostet zehntausend Euro.</i> {_btn("Thomas hat ein Auto. Sein Auto ist neu und kostet zehntausend Euro.")}</td><td class="p-2">Thomas có một chiếc ô tô. Ô tô của anh ấy còn mới và giá mười nghìn euro.</td><td class="p-2"><code>ein Auto</code> Akk (n); <code>Sein Auto</code> Nom</td></tr>
          <tr><td class="p-2 font-medium"><i>Anna hat eine Tasche. Sie kauft die Tasche im Supermarkt.</i> {_btn("Anna hat eine Tasche. Sie kauft die Tasche im Supermarkt.")}</td><td class="p-2">Anna có một cái túi. Cô ấy mua cái túi ở siêu thị.</td><td class="p-2"><code>eine</code> (lần đầu) → <code>die</code> (đã biết); <code>im = in dem</code></td></tr>
          <tr><td class="p-2 font-medium"><i>Tom isst einen Kuchen. Seine Mutter macht den Kuchen.</i> {_btn("Tom isst einen Kuchen. Seine Mutter macht den Kuchen.")}</td><td class="p-2">Tom ăn một cái bánh. Mẹ anh ấy làm cái bánh đó.</td><td class="p-2">m Akk: <code>einen</code> → <code>den</code></td></tr>
          <tr><td class="p-2 font-medium"><i>David hat einen Computer. Der Computer funktioniert sehr gut. Und er braucht kein Auto. Denn er arbeitet zu Hause.</i> {_btn("David hat einen Computer. Der Computer funktioniert sehr gut. Und er braucht kein Auto. Denn er arbeitet zu Hause.")}</td><td class="p-2">David có một cái máy tính. Máy tính chạy rất tốt. Và anh ấy không cần ô tô, vì anh ấy làm việc ở nhà.</td><td class="p-2"><code>Der Computer</code> làm chủ ngữ (Nom); <code>denn</code> = vị trí 0</td></tr>
        </tbody>
      </table>
    </div>
    <div class="p-3 rounded-xl bg-slate-50 border border-slate-200 text-xs space-y-1">
      <p><b>Phủ định:</b> <code>kein-</code> phủ định danh từ (<i>Wir haben keine Zeit.</i> {_btn("Wir haben keine Zeit.")}); <code>nicht</code> phủ định động từ/tính từ (<i>Meine Tochter kann nicht kochen.</i> {_btn("Meine Tochter kann nicht kochen.")}).</p>
      <p><span class="px-2 py-0.5 rounded bg-indigo-100 text-indigo-800 font-bold">⭐ Mở rộng</span> Giới từ + Akkusativ (FUDGO: <code>für, um, durch, gegen, ohne</code>): <i>Das Geschenk ist für den Lehrer.</i> {_btn("Das Geschenk ist für den Lehrer.")}</p>
    </div>

    <div id="on-tap-a1-b15-v1"></div>
  </section>

  <!-- HỌC PHẦN 2 -->
  <section class="p-5 sm:p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-4">
    <div class="flex items-center gap-3">
      <span class="w-8 h-8 rounded-xl bg-purple-600 text-white font-black flex items-center justify-center text-sm">2</span>
      <h3 class="text-lg sm:text-xl font-black text-slate-900">Modalverben: können và müssen</h3>
    </div>
    <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
      <div class="overflow-x-auto">
        <table class="w-full text-xs sm:text-sm border border-slate-200 rounded-xl overflow-hidden">
          <thead class="bg-slate-100"><tr><th class="p-2 text-left">Ngôi</th><th class="p-2 text-left">können (có thể)</th><th class="p-2 text-left">müssen (phải)</th></tr></thead>
          <tbody class="divide-y divide-slate-100">
            <tr><td class="p-2 font-bold">ich</td><td class="p-2"><b>kann</b> {_btn("ich kann")}</td><td class="p-2"><b>muss</b> {_btn("ich muss")}</td></tr>
            <tr class="bg-amber-50/70"><td class="p-2 font-bold">du</td><td class="p-2"><b>kannst</b> {_btn("du kannst")}</td><td class="p-2"><b>musst</b> (không ü!) {_btn("du musst")}</td></tr>
            <tr><td class="p-2 font-bold">er / sie / es</td><td class="p-2"><b>kann</b> {_btn("er kann")}</td><td class="p-2"><b>muss</b> {_btn("er muss")}</td></tr>
            <tr><td class="p-2 font-bold">wir</td><td class="p-2"><b>können</b> {_btn("wir können")}</td><td class="p-2"><b>müssen</b> {_btn("wir müssen")}</td></tr>
            <tr class="bg-amber-50/70"><td class="p-2 font-bold">ihr</td><td class="p-2"><b>könnt</b> {_btn("ihr könnt")}</td><td class="p-2"><b>müsst</b> (có ü!) {_btn("ihr müsst")}</td></tr>
            <tr><td class="p-2 font-bold">sie / Sie</td><td class="p-2"><b>können</b> {_btn("Sie können")}</td><td class="p-2"><b>müssen</b> {_btn("Sie müssen")}</td></tr>
          </tbody>
        </table>
      </div>
      <div class="p-4 rounded-2xl bg-purple-50 border border-purple-200 text-xs sm:text-sm space-y-2">
        <p class="font-black text-purple-950">Khung câu (Satzklammer): <code>S + Modal (vị trí 2) + … + Infinitiv (cuối câu)</code></p>
        <p>• Khẳng định: <i>Ich kann drei Sprachen sprechen.</i> — Tôi nói được ba ngôn ngữ. {_btn("Ich kann drei Sprachen sprechen.")}</p>
        <p>• Hỏi Ja/Nein: <i>Kannst du viele Sprachen sprechen?</i> — Bạn nói được nhiều ngôn ngữ không? {_btn("Kannst du viele Sprachen sprechen?")}</p>
        <p>• Động từ tách + modal (KHÔNG tách): <i>Ich muss um sechs Uhr aufstehen.</i> — Tôi phải dậy lúc sáu giờ. {_btn("Ich muss um sechs Uhr aufstehen.")}</p>
        <p>• <i>nicht müssen</i> = không cần phải: <i>Du musst nicht kommen.</i> — Bạn không cần phải đến. {_btn("Du musst nicht kommen.")}</p>
        <p>• <i>Musst du als Lehrerin am Wochenende arbeiten?</i> — Bạn là giáo viên thì cuối tuần có phải làm việc không? {_btn("Musst du als Lehrerin am Wochenende arbeiten?")}</p>
      </div>
    </div>
    <div id="on-tap-a1-b15-v2"></div>
  </section>

  <!-- HỌC PHẦN 3 -->
  <section class="p-5 sm:p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-4">
    <div class="flex items-center gap-3">
      <span class="w-8 h-8 rounded-xl bg-amber-600 text-white font-black flex items-center justify-center text-sm">3</span>
      <h3 class="text-lg sm:text-xl font-black text-slate-900">Số đếm (Kardinalzahlen) — Số ghép, Giá tiền &amp; Năm</h3>
    </div>
    <div class="overflow-x-auto">
      <table class="w-full text-xs sm:text-sm border border-slate-200 rounded-xl overflow-hidden">
        <thead class="bg-slate-100"><tr><th class="p-2">Số</th><th class="p-2 text-left">Chữ (0–6)</th><th class="p-2">Số</th><th class="p-2 text-left">Chữ (7–13)</th><th class="p-2">Số</th><th class="p-2 text-left">Chữ (14–20)</th></tr></thead>
        <tbody>{''.join(rows_0_20)}</tbody>
      </table>
    </div>
    <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs sm:text-sm">
      <div class="p-4 rounded-2xl bg-amber-50 border border-amber-200 space-y-1.5">
        <p class="font-black text-amber-950">Hàng chục &amp; Số ghép (đơn vị trước + und + chục):</p>
        <p>• 21 = <b>einundzwanzig</b> {_btn("einundzwanzig")} · 30 = <b>dreißig</b> {_btn("dreißig")} · 99 = <b>neunundneunzig</b> {_btn("neunundneunzig")}</p>
        <p>• ⚠️ Chính tả: <code>sechzehn</code> (bỏ s), <code>siebzehn</code> (bỏ en), <code>dreißig</code> (có ß), <code>sechzig</code>, <code>siebzig</code>.</p>
        <p>• ⚠️ <code>eins</code> đứng một mình/cuối số (<i>einhunderteins</i> {_btn("einhunderteins")}); trước danh từ dùng <b>ein</b> (<i>ein Euro</i> {_btn("ein Euro")}).</p>
        <p>• Giá tiền: 10.000 Euro = <b>zehntausend Euro</b> {_btn("zehntausend Euro")} · 2,50 € = <b>zwei Euro fünfzig</b> {_btn("zwei Euro fünfzig")}.</p>
      </div>
      <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 space-y-1.5">
        <p class="font-black text-slate-900">Cách đọc năm (Jahreszahlen):</p>
        <p>• <b>1100–1999</b> đọc số trăm: 1978 = <b>neunzehnhundertachtundsiebzig</b> {_btn("neunzehnhundertachtundsiebzig")} · 1990 = <b>neunzehnhundertneunzig</b> {_btn("neunzehnhundertneunzig")}.</p>
        <p>• <b>Từ 2000</b> đọc như số thường: 2009 = <b>zweitausendneun</b> {_btn("zweitausendneun")} · 2012 = <b>zweitausendzwölf</b> {_btn("zweitausendzwölf")} · 2022 = <b>zweitausendzweiundzwanzig</b> {_btn("zweitausendzweiundzwanzig")}.</p>
      </div>
    </div>
    <div id="on-tap-a1-b15-v3"></div>
  </section>

  <!-- HỌC PHẦN 4 -->
  <section class="p-5 sm:p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-4">
    <div class="flex items-center gap-3">
      <span class="w-8 h-8 rounded-xl bg-rose-600 text-white font-black flex items-center justify-center text-sm">4</span>
      <h3 class="text-lg sm:text-xl font-black text-slate-900">Số thứ tự (Ordinalzahlen) &amp; Ngày tháng năm sinh</h3>
    </div>
    <div class="p-4 rounded-2xl bg-rose-50 border border-rose-200 text-xs sm:text-sm space-y-1">
      <p>• <b>1 → 19:</b> số đếm + <code>-te</code> (<code>zweite, vierte, ... neunzehnte</code>). <b>Từ 20 trở lên:</b> + <code>-ste</code> (<code>zwanzigste, ... einunddreißigste</code>).</p>
      <p>• ⚠️ <b>4 từ bất quy tắc:</b> <b>erste</b> (1.), <b>dritte</b> (3.), <b>siebte</b> (7.), <b>achte</b> (8.).</p>
      <p>• <b>Đuôi theo cách:</b> sau <code>der</code> (Nominativ) → <code>-e</code> (<i>Heute ist der dritte Dezember.</i> {_btn("Heute ist der dritte Dezember.")}); sau <code>am</code> / <code>in der</code> (Dativ) → <code>-en</code> (<i>am dritten Mai</i> {_btn("am dritten Mai")}).</p>
    </div>
    <div class="grid grid-cols-1 lg:grid-cols-2 gap-4">
      <div class="overflow-x-auto max-h-80 border border-slate-200 rounded-xl">
        <table class="w-full text-xs"><thead class="bg-slate-100 sticky top-0"><tr><th class="p-1.5">STT</th><th class="p-1.5 text-left">Sau der (Nom)</th><th class="p-1.5 text-left">Sau am (Dativ, +n)</th><th class="p-1.5 text-left">Ghi chú</th></tr></thead><tbody>{''.join(rows_ord_31)}</tbody></table>
      </div>
      <div class="overflow-x-auto border border-slate-200 rounded-xl">
        <table class="w-full text-xs"><thead class="bg-slate-100"><tr><th class="p-2">Tháng</th><th class="p-2 text-left">Tên</th><th class="p-2 text-left">Nói nhanh (số thứ tự)</th><th class="p-2 text-left">Cụm im + tháng</th></tr></thead><tbody>{''.join(rows_months)}</tbody></table>
      </div>
    </div>
    <h4 class="font-black text-slate-800 text-sm">4.4. Mẫu „Ich bin am … geboren“ (2 cách đọc tháng đều hợp lệ)</h4>
    <div class="overflow-x-auto">
      <table class="w-full text-xs sm:text-sm border border-slate-200 rounded-xl overflow-hidden">
        <thead class="bg-slate-100"><tr><th class="p-2">Ngày sinh</th><th class="p-2 text-left">Tên tháng</th><th class="p-2 text-left">Tháng bằng số thứ tự (như bảng giảng)</th></tr></thead>
        <tbody>{''.join(rows_bdates)}</tbody>
      </table>
    </div>
    <div id="on-tap-a1-b15-v4"></div>
  </section>

  <!-- HỌC PHẦN 5 -->
  <section class="p-5 sm:p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-4">
    <div class="flex items-center gap-3">
      <span class="w-8 h-8 rounded-xl bg-emerald-600 text-white font-black flex items-center justify-center text-sm">5</span>
      <h3 class="text-lg sm:text-xl font-black text-slate-900">Giới từ chỉ vị trí + Dativ (Wo?) — 9 giới từ &amp; hängen/stehen/liegen</h3>
    </div>
    <div class="overflow-x-auto">
      <table class="w-full text-xs sm:text-sm border border-slate-200 rounded-xl overflow-hidden">
        <thead class="bg-slate-100"><tr><th class="p-2">Giống</th><th class="p-2 text-left">Nominativ</th><th class="p-2 text-left">Dativ (xác định)</th><th class="p-2 text-left">Dativ (bất định)</th><th class="p-2 text-left">Ví dụ + 🔊</th></tr></thead>
        <tbody class="divide-y divide-slate-100">
          <tr><td class="p-2 font-bold">m (đực)</td><td class="p-2">der Tisch</td><td class="p-2"><b>dem</b> Tisch</td><td class="p-2">einem Tisch</td><td class="p-2">auf <b>dem</b> Tisch {_btn("Der Becher steht auf dem Tisch.")}</td></tr>
          <tr><td class="p-2 font-bold">f (cái)</td><td class="p-2">die Wand</td><td class="p-2"><b>der</b> Wand</td><td class="p-2">einer Wand</td><td class="p-2">an <b>der</b> Wand {_btn("Der Fernseher hängt an der Wand.")}</td></tr>
          <tr><td class="p-2 font-bold">n (trung)</td><td class="p-2">das Fenster</td><td class="p-2"><b>dem</b> Fenster</td><td class="p-2">einem Fenster</td><td class="p-2">vor <b>dem</b> Fenster / am Fenster {_btn("Der Tisch steht am Fenster.")}</td></tr>
          <tr><td class="p-2 font-bold">PL (số nhiều)</td><td class="p-2">die Kinder</td><td class="p-2"><b>den</b> Kindern (+n)</td><td class="p-2">–</td><td class="p-2">neben <b>den</b> Kindern {_btn("Sie steht neben den Kindern.")}</td></tr>
        </tbody>
      </table>
    </div>
    <div class="p-3 rounded-xl bg-emerald-50 border border-emerald-200 text-xs sm:text-sm space-y-1">
      <p>• <b>Rút gọn:</b> <code>an + dem = am</code>, <code>in + dem = im</code> (chỉ rút gọn với <code>dem</code>). Với <code>der</code> giữ nguyên: <i>in der Tasche, an der Wand</i>.</p>
      <p>• <b>Động từ vị trí:</b> <b>stehen</b> (đứng/dựng), <b>liegen</b> (nằm ngang), <b>hängen</b> (treo). Ví dụ bảng giảng: <i>Das Buch liegt unter dem Heft.</i> {_btn("Das Buch liegt unter dem Heft.")} · <i>Die Flasche liegt auf dem Boden.</i> {_btn("Die Flasche liegt auf dem Boden.")} · <i>Der Wein ist in der Flasche.</i> {_btn("Der Wein ist in der Flasche.")}</p>
      <p><span class="px-2 py-0.5 rounded bg-indigo-100 text-indigo-800 font-bold">⭐ Mở rộng</span> <code>Wohin?</code> (đi đâu, có chuyển động) dùng Akkusativ — <i>Ich stelle den Becher auf den Tisch.</i> (không có trong bài tập Bài 15).</p>
    </div>
    <div id="on-tap-a1-b15-v6"></div>
  </section>

  <!-- HỌC PHẦN 6 -->
  <section class="p-5 sm:p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-4">
    <div class="flex items-center gap-3">
      <span class="w-8 h-8 rounded-xl bg-teal-600 text-white font-black flex items-center justify-center text-sm">6</span>
      <h3 class="text-lg sm:text-xl font-black text-slate-900">Sơ đồ tòa nhà (Gebäudeplan) — Tầng &amp; links / rechts</h3>
    </div>
    <div class="p-3.5 rounded-2xl bg-amber-50 border border-amber-300 text-amber-950 text-xs sm:text-sm font-bold">
      ⚠️ Cảnh báo cho người Việt: Ở Đức, <b>tầng trệt (das Erdgeschoss)</b> không đếm là „Etage“ (tương ứng tầng 1 VN). <b>die erste Etage (1.) = tầng 2 VN</b>, <b>die zweite Etage (2.) = tầng 3 VN</b>… Khi nói vị trí: <code>in der + số thứ tự -en + Etage + links/rechts</code> hoặc <code>im Erdgeschoss links/rechts</code>.
    </div>
    <div class="text-xs sm:text-sm text-slate-700 space-y-1">
      <p>• <i>Wo liegt die Bibliothek? — Die Bibliothek liegt in der zweiten Etage links.</i> (Thư viện nằm ở tầng hai (2.) bên trái.) {_btn("Die Bibliothek liegt in der zweiten Etage links.")}</p>
      <p>• <i>Der Eingang liegt im Erdgeschoss links.</i> (Lối vào nằm ở tầng trệt bên trái.) {_btn("Der Eingang liegt im Erdgeschoss links.")}</p>
      <p>• <i>In welcher Etage liegt die Post? — In der vierten Etage.</i> (Bưu điện ở tầng nào? — Ở tầng bốn.) {_btn("In welcher Etage liegt die Post? In der vierten Etage.")}</p>
    </div>
    <div id="on-tap-a1-b15-v5"></div>
  </section>

  <!-- HỌC PHẦN 7 -->
  <section class="p-5 sm:p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-4">
    <div class="flex items-center gap-3">
      <span class="w-8 h-8 rounded-xl bg-indigo-600 text-white font-black flex items-center justify-center text-sm">7</span>
      <h3 class="text-lg sm:text-xl font-black text-slate-900">Bài đọc tổng hợp (Lesetexte T1 &amp; T2)</h3>
    </div>
    <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs sm:text-sm">
      <div class="p-4 rounded-2xl bg-indigo-50/70 border border-indigo-200 space-y-2">
        <div class="flex items-center justify-between gap-2">
          <h4 class="font-black text-indigo-950">7.1. T1: „Steckbrief: Lena“</h4>
          {_btn("Lena ist am neunten Oktober zweitausendfünf geboren. Sie wohnt in der vierten Etage. Sie hat einen Hund, aber sie hat keine Katze. Lena kann zwei Sprachen sprechen: Deutsch und Englisch. Am Wochenende muss sie nicht arbeiten.", "🔊 Nghe T1")}
        </div>
        <p class="font-medium text-slate-900 italic">„Lena ist am neunten Oktober zweitausendfünf geboren. Sie wohnt in der vierten Etage. Sie hat einen Hund, aber sie hat keine Katze. Lena kann zwei Sprachen sprechen: Deutsch und Englisch. Am Wochenende muss sie nicht arbeiten.“</p>
        <p class="text-slate-600"><b>Dịch:</b> Lena sinh ngày 9 tháng 10 năm 2005. Cô ấy sống ở tầng bốn (4.). Cô ấy có một con chó nhưng không có con mèo nào. Lena nói được hai ngôn ngữ: tiếng Đức và tiếng Anh. Cuối tuần cô ấy không phải làm việc.</p>
      </div>
      <div class="p-4 rounded-2xl bg-teal-50/70 border border-teal-200 space-y-2">
        <div class="flex items-center justify-between gap-2">
          <h4 class="font-black text-teal-950">7.2. T2: „Das Gebäude“</h4>
          {_btn("Das Gebäude hat ein Erdgeschoss und vier Etagen. Im Erdgeschoss ist der Eingang links und der Ausgang rechts. In der ersten Etage links ist das Büro. Die Toilette ist in der ersten Etage rechts. Die Bibliothek liegt in der zweiten Etage links und der Lesesaal liegt rechts.", "🔊 Nghe T2")}
        </div>
        <p class="font-medium text-slate-900 italic">„Das Gebäude hat ein Erdgeschoss und vier Etagen. Im Erdgeschoss ist der Eingang links und der Ausgang rechts. In der ersten Etage links ist das Büro. Die Toilette ist in der ersten Etage rechts. Die Bibliothek liegt in der zweiten Etage links und der Lesesaal liegt rechts.“</p>
        <p class="text-slate-600"><b>Dịch:</b> Tòa nhà có một tầng trệt và bốn tầng. Ở tầng trệt, lối vào bên trái, lối ra bên phải. Văn phòng ở tầng một (1.) bên trái. Nhà vệ sinh ở tầng một (1.) bên phải. Thư viện nằm ở tầng hai (2.) bên trái và phòng đọc nằm bên phải.</p>
      </div>
    </div>
  </section>

  <!-- HỌC PHẦN 8: CHEAT SHEET (FONT THƯỜNG SANS-SERIF, KHÔNG MONOSPACE) -->
  <section class="p-5 sm:p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-4 font-sans">
    <div class="flex items-center gap-3">
      <span class="w-8 h-8 rounded-xl bg-slate-800 text-white font-black flex items-center justify-center text-sm">8</span>
      <h3 class="text-lg sm:text-xl font-black text-slate-900">Bảng tổng hợp ghi nhớ nhanh (Cheat Sheet)</h3>
    </div>
    <div class="overflow-x-auto">
      <table class="w-full text-xs sm:text-sm border border-slate-200 rounded-xl overflow-hidden font-sans">
        <thead class="bg-slate-100"><tr><th class="p-2.5 text-left w-40">Chủ điểm</th><th class="p-2.5 text-left">Ghi nhớ nhanh</th></tr></thead>
        <tbody class="divide-y divide-slate-100 font-sans">
          <tr><td class="p-2 font-bold">Akkusativ</td><td class="p-2">Tân ngữ (<b>Wen/Was?</b>). Chỉ giống đực đổi: <b>der → den, ein → einen, kein → keinen, mein → meinen</b>. f, n, PL giữ nguyên.</td></tr>
          <tr><td class="p-2 font-bold">Sở hữu Akk</td><td class="p-2">Từ gốc theo chủ sở hữu; đuôi theo danh từ: m <b>-en</b>, f <b>-e</b>, n ∅, PL <b>-e</b>; <b>euer → eure / euren</b>.</td></tr>
          <tr><td class="p-2 font-bold">ein → der</td><td class="p-2">Lần đầu nhắc dùng <b>ein / eine / einen</b>, nhắc lại dùng <b>der / die / das / den</b>.</td></tr>
          <tr><td class="p-2 font-bold">kein / nicht</td><td class="p-2"><b>kein</b> phủ định danh từ; <b>nicht</b> phủ định động từ / tính từ.</td></tr>
          <tr><td class="p-2 font-bold">können / müssen</td><td class="p-2"><b>können:</b> kann, kannst, kann, können, könnt, können · <b>müssen:</b> muss, musst, muss, müssen, müsst, müssen.</td></tr>
          <tr><td class="p-2 font-bold">Khung modal</td><td class="p-2">S + Modal (vị trí 2) + … + Infinitiv (cuối câu). Động từ tách giữ nguyên mẫu: <i>Ich muss aufstehen.</i></td></tr>
          <tr><td class="p-2 font-bold">Số đếm</td><td class="p-2">21 = <b>einundzwanzig</b> (đơn vị trước); 16 <b>sechzehn</b>, 17 <b>siebzehn</b>, 30 <b>dreißig</b>; 10.000 = <b>zehntausend</b>; <b>eins → ein</b> trước danh từ.</td></tr>
          <tr><td class="p-2 font-bold">Số thứ tự</td><td class="p-2">1–19 thêm <b>-te</b>, từ 20 thêm <b>-ste</b>; bất quy tắc: <b>erste, dritte, siebte, achte</b>.</td></tr>
          <tr><td class="p-2 font-bold">Ngày sinh &amp; Năm</td><td class="p-2"><b>am</b> + số thứ tự <b>-en</b> + tháng + năm: <i>am zwölften April neunzehnhundertneunzig</i>. 1100–1999: <i>…hundert…</i>; từ 2000: <i>zweitausend…</i></td></tr>
          <tr><td class="p-2 font-bold">Tòa nhà</td><td class="p-2"><b>im Erdgeschoss</b>; <b>in der ersten / zweiten / dritten / vierten Etage</b> (<i>links / rechts</i> đứng cuối câu).</td></tr>
          <tr><td class="p-2 font-bold">Giới từ + Dativ</td><td class="p-2"><b>an, auf, hinter, in, neben, über, unter, vor, zwischen</b>; m/n <b>dem</b>, f <b>der</b>, PL <b>den + n</b>; <b>am, im</b>.</td></tr>
          <tr><td class="p-2 font-bold">Động từ vị trí</td><td class="p-2"><b>stehen</b> (đứng), <b>liegen</b> (nằm), <b>hängen</b> (treo).</td></tr>
        </tbody>
      </table>
    </div>
  </section>
</div>
"""


def build_exercises_150() -> list[tuple]:
    exs: list[tuple] = []

    # =========================================================================
    # NHÓM 1: TRẮC NGHIỆM (trac_nghiem — Câu 1 -> 16)
    # =========================================================================
    exs.extend([
        _ex(1, "trac_nghiem", "Chọn mạo từ đúng: „Die Studentin braucht heute ___ Heft.“",
            ["einen", "eine", "ein", "einem"], "ein",
            "`das Heft` là giống trung; ở Akkusativ giống trung không đổi → **ein** Heft.",
            {"translation": "Hôm nay nữ sinh viên cần một quyển vở.", "audio_text": "Die Studentin braucht heute ein Heft."}),
        _ex(2, "trac_nghiem", "Chọn mạo từ đúng: „Wir haben ___ Garten hinter dem Haus.“",
            ["ein", "eine", "einen", "einer"], "einen",
            "`der Garten` là giống đực, tân ngữ của `haben` → Akkusativ → **einen** Garten.",
            {"translation": "Chúng tôi có một khu vườn phía sau nhà.", "audio_text": "Wir haben einen Garten hinter dem Haus."}),
        _ex(3, "trac_nghiem", "Chọn mạo từ đúng: „Ihr habt ___ Wohnung in der Stadt.“",
            ["einen", "ein", "eine", "einem"], "eine",
            "`die Wohnung` là giống cái; Akkusativ giống cái không đổi → **eine** Wohnung.",
            {"translation": "Các bạn có một căn hộ trong thành phố.", "audio_text": "Ihr habt eine Wohnung in der Stadt."}),
        _ex(4, "trac_nghiem", "Chọn từ phủ định đúng: „Ich habe heute ___ Zeit.“",
            ["kein", "keinen", "keine", "keiner"], "keine",
            "`die Zeit` là giống cái → phủ định bằng **keine** Zeit.",
            {"translation": "Hôm nay tôi không có thời gian.", "audio_text": "Ich habe heute keine Zeit."}),
        _ex(5, "trac_nghiem", "Chọn mạo từ sở hữu đúng: „Er besucht am Sonntag ___ Opa.“ (sein)",
            ["seine", "sein", "seinen", "seinem"], "seinen",
            "`der Opa` là giống đực, tân ngữ Akkusativ → thêm `-en` → **seinen** Opa.",
            {"translation": "Chủ nhật anh ấy thăm ông của mình.", "audio_text": "Er besucht am Sonntag seinen Opa."}),
        _ex(6, "trac_nghiem", "Chọn mạo từ sở hữu đúng: „Ich suche ___ Handy.“ (mein)",
            ["meinen", "meine", "mein", "meinem"], "mein",
            "`das Handy` là giống trung → Akkusativ không đổi, không đuôi → **mein** Handy.",
            {"translation": "Tôi tìm điện thoại của tôi.", "audio_text": "Ich suche mein Handy."}),
        _ex(7, "trac_nghiem", "Chọn dạng chia đúng: „Er ___ gut Reis kochen.“",
            ["kannst", "können", "kann", "könnt"], "kann",
            "Ngôi `er` của `können` là **kann** (không có đuôi `-t`).",
            {"translation": "Anh ấy nấu cơm giỏi (biết nấu cơm ngon).", "audio_text": "Er kann gut Reis kochen."}),
        _ex(8, "trac_nghiem", "Chọn dạng chia đúng: „Ihr ___ heute Abend arbeiten.“",
            ["muss", "musst", "müssen", "müsst"], "müsst",
            "Ngôi `ihr` của `müssen` là **müsst** (có `ü`); `du` mới là `musst`.",
            {"translation": "Tối nay các bạn phải làm việc.", "audio_text": "Ihr müsst heute Abend arbeiten."}),
        _ex(9, "trac_nghiem", "Chọn câu đúng.",
            [
                "Ich muss um sieben Uhr aufstehen.",
                "Ich muss um sieben Uhr steht auf.",
                "Ich stehe muss um sieben Uhr auf.",
                "Ich muss um sieben Uhr auf stehen.",
            ],
            "Ich muss um sieben Uhr aufstehen.",
            "Sau modal, động từ tách để **nguyên mẫu, không tách** → **Ich muss um sieben Uhr aufstehen.**",
            {"translation": "Tôi phải dậy lúc bảy giờ.", "audio_text": "Ich muss um sieben Uhr aufstehen."}),
        _ex(10, "trac_nghiem", "Chọn số thứ tự đúng cho ngày 3.: „Mein Geburtstag ist am ___ März.“",
            ["drei", "dritte", "dritten", "dreiten"], "dritten",
            "`am` + Dativ → đuôi `-en`; số 3 là bất quy tắc `dritte` → am **dritten** März.",
            {"translation": "Sinh nhật tôi vào ngày 3 tháng 3.", "audio_text": "Mein Geburtstag ist am dritten März."}),
        _ex(11, "trac_nghiem", "Chọn số thứ tự đúng cho ngày 7.: „Heute ist der ___ Juni.“",
            ["siebzehnte", "siebte", "sieben", "siebten"], "siebte",
            "`Heute ist der ...` là Nominativ → đuôi `-e`; số 7 bất quy tắc → **siebte** (còn `siebzehnte` là 17).",
            {"translation": "Hôm nay là ngày 7 tháng 6.", "audio_text": "Heute ist der siebte Juni."}),
        _ex(12, "trac_nghiem", "Chọn số thứ tự đúng cho ngày 17.: „Sein Geburtstag ist am ___ August.“",
            ["siebzehnten", "siebten", "siebzigsten", "siebzehnsten"], "siebzehnten",
            "1–19 thêm `-te`, sau `am` thêm `-n` → am **siebzehnten** August (`siebzigsten` là 70.).",
            {"translation": "Sinh nhật của anh ấy vào ngày 17 tháng 8.", "audio_text": "Sein Geburtstag ist am siebzehnten August."}),
        _ex(13, "trac_nghiem", "Chọn cách đọc đúng của giá: 10.000 Euro",
            ["hunderttausend Euro", "zehntausend Euro", "tausendzehn Euro", "zehnhundert Euro"],
            "zehntausend Euro",
            "10.000 = 10 × 1.000 → **zehntausend Euro**.",
            {"translation": "Mười nghìn euro.", "audio_text": "zehntausend Euro"}),
        _ex(14, "trac_nghiem", "Chọn cách đọc đúng của số 36.",
            ["sechsunddreißig", "dreißigundsechs", "sechsundsechzig", "dreiundsechzig"],
            "sechsunddreißig",
            "Số đơn vị trước, `und`, rồi số chục: 6 + und + 30 → **sechsunddreißig**.",
            {"translation": "Ba mươi sáu.", "audio_text": "sechsunddreißig"}),
        _ex(15, "trac_nghiem", "Chọn cụm đúng: „Das Foto hängt ___ Tür.“",
            ["an der", "an dem", "auf der", "in den"], "an der",
            "`die Tür` giống cái, `Wo?` → Dativ `der`; vật treo trên mặt đứng → **an der** Tür.",
            {"translation": "Bức ảnh treo trên cửa.", "audio_text": "Das Foto hängt an der Tür."}),
        _ex(16, "trac_nghiem", "Chọn cụm đúng: „Die Katze liegt ___ Sofa.“",
            ["auf der", "auf dem", "auf den", "auf das"], "auf dem",
            "`das Sofa` giống trung, `Wo?` → Dativ `dem` → **auf dem** Sofa.",
            {"translation": "Con mèo nằm trên ghế sofa.", "audio_text": "Die Katze liegt auf dem Sofa."}),
    ])

    # =========================================================================
    # NHÓM 2: ĐIỀN KHUYẾT (dien_khuyet — Câu 17 -> 32)
    # =========================================================================
    dien_khuyet_defs = [
        (17, "Điền mạo từ xác định: „Minh kauft einen Rucksack. Er findet ___ Rucksack sehr schön.“", "den", ["den"],
         "Minh mua một cái ba lô. Anh ấy thấy cái ba lô rất đẹp.", "Minh kauft einen Rucksack. Er findet den Rucksack sehr schön.",
         "Danh từ đã biết → mạo từ xác định; `der Rucksack` giống đực, tân ngữ của `finden` → Akkusativ → **den** Rucksack."),
        (18, "Điền dạng của `kein-`: „Ich habe heute ___ Hunger.“", "keinen", ["keinen"],
         "Hôm nay tôi không đói.", "Ich habe heute keinen Hunger.",
         "`der Hunger` giống đực, Akkusativ → **keinen** Hunger."),
        (19, "Điền dạng của `kein-`: „Hast du ___ Geschwister?“", "keine", ["keine"],
         "Bạn không có anh chị em à?", "Hast du keine Geschwister?",
         "`die Geschwister` là số nhiều → **keine** Geschwister."),
        (20, "Điền mạo từ sở hữu (unser): „Wir besuchen am Samstag ___ Onkel.“", "unseren", ["unseren"],
         "Thứ Bảy chúng tôi thăm chú của chúng tôi.", "Wir besuchen am Samstag unseren Onkel.",
         "`der Onkel` giống đực, tân ngữ Akkusativ → **unseren** Onkel."),
        (21, "Điền mạo từ sở hữu (dein): „Hast du ___ Kuli dabei?“", "deinen", ["deinen"],
         "Bạn có mang bút bi của bạn theo không?", "Hast du deinen Kuli dabei?",
         "`der Kuli` giống đực, Akkusativ → **deinen** Kuli."),
        (22, "Điền mạo từ sở hữu (ihr = của cô ấy): „Lan sucht ___ Tasche.“", "ihre", ["ihre"],
         "Lan tìm cái túi của cô ấy.", "Lan sucht ihre Tasche.",
         "`die Tasche` giống cái → thêm `-e` → **ihre** Tasche."),
        (23, "Điền dạng chia của `können`: „Du ___ sehr gut Gitarre spielen.“", "kannst", ["kannst"],
         "Bạn chơi guitar rất giỏi.", "Du kannst sehr gut Gitarre spielen.",
         "Ngôi `du` của `können` là **kannst**."),
        (24, "Điền dạng chia của `müssen`: „Wir ___ am Montag um halb sieben aufstehen.“", "müssen", ["müssen"],
         "Thứ Hai chúng tôi phải dậy lúc sáu giờ rưỡi.", "Wir müssen am Montag um halb sieben aufstehen.",
         "Ngôi `wir` của `müssen` là **müssen**; `aufstehen` ở nguyên mẫu cuối câu."),
        (25, "Điền dạng chia của `müssen`: „___ ihr am Samstag arbeiten?“", "Müsst", ["Müsst", "müsst"],
         "Thứ Bảy các bạn có phải làm việc không?", "Müsst ihr am Samstag arbeiten?",
         "Ngôi `ihr` của `müssen` là `müsst`; đầu câu hỏi viết hoa → **Müsst** ihr ...?"),
        (26, "Điền số thứ tự (3.): „Heute ist der ___ Dezember.“", "dritte", ["dritte"],
         "Hôm nay là ngày 3 tháng 12.", "Heute ist der dritte Dezember.",
         "Nominativ sau `der` → đuôi `-e`; 3 bất quy tắc → der **dritte** Dezember."),
        (27, "Điền số thứ tự (21.): „Ich habe am ___ Mai Geburtstag.“", "einundzwanzigsten", ["einundzwanzigsten"],
         "Tôi sinh nhật vào ngày 21 tháng 5.", "Ich habe am einundzwanzigsten Mai Geburtstag.",
         "Từ 20 trở lên thêm `-ste`; sau `am` thêm `-n` → am **einundzwanzigsten** Mai."),
        (28, "Điền số thứ tự (8.): „Das Konzert ist am ___ Juli.“", "achten", ["achten"],
         "Buổi hòa nhạc diễn ra vào ngày 8 tháng 7.", "Das Konzert ist am achten Juli.",
         "8 bất quy tắc `achte`; sau `am` → am **achten** Juli."),
        (29, "Điền mạo từ Dativ: „Das Handy liegt auf ___ Tisch.“", "dem", ["dem"],
         "Điện thoại nằm trên bàn.", "Das Handy liegt auf dem Tisch.",
         "`der Tisch` giống đực, `Wo?` → Dativ → auf **dem** Tisch."),
        (30, "Điền mạo từ Dativ: „Der Hund steht vor ___ Tür.“", "der", ["der"],
         "Con chó đứng trước cửa.", "Der Hund steht vor der Tür.",
         "`die Tür` giống cái, Dativ → vor **der** Tür."),
        (31, "Điền mạo từ Dativ: „Die Kinder spielen in ___ Garten.“", "dem", ["dem"],
         "Bọn trẻ chơi trong vườn.", "Die Kinder spielen in dem Garten.",
         "`der Garten` giống đực, `Wo?` → Dativ → in **dem** Garten (có thể nói *im Garten*)."),
        (32, "Điền giới từ (an / auf / in): „Die Jacke hängt ___ der Garderobe.“", "an", ["an"],
         "Áo khoác treo ở chỗ treo áo.", "Die Jacke hängt an der Garderobe.",
         "Vật treo sát mặt đứng/giá treo → **an** der Garderobe."),
    ]
    for qn, prompt, ans, alts, trans, audio, exp in dien_khuyet_defs:
        exs.append(_ex(qn, "dien_khuyet", prompt, None, ans, exp, {
            "translation": trans, "audio_text": audio, "accepted_answers": alts,
        }))

    # =========================================================================
    # NHÓM 3: DỊCH TỪ VIỆT -> ĐỨC (dich_nghia_vd — Câu 33 -> 38)
    # =========================================================================
    vd_word_defs = [
        (33, "Dịch sang tiếng Đức (kèm mạo từ): „tầng trệt“", "das Erdgeschoss", ["das Erdgeschoss", "Erdgeschoss"],
         "tầng trệt = das Erdgeschoss", "das Erdgeschoss",
         "Tầng trệt là **das Erdgeschoss** (số nhiều: `die Erdgeschosse`)."),
        (34, "Dịch sang tiếng Đức (kèm mạo từ): „sinh nhật“", "der Geburtstag", ["der Geburtstag", "Geburtstag"],
         "sinh nhật = der Geburtstag", "der Geburtstag",
         "Sinh nhật là **der Geburtstag** (số nhiều: `die Geburtstage`)."),
        (35, "Dịch sang tiếng Đức (số thứ tự, dạng sau `der`): „thứ bảy (7.)“", "siebte", ["siebte", "die siebte", "der siebte"],
         "thứ bảy (7.) = siebte", "siebte",
         "Số thứ tự 7 là bất quy tắc: **siebte**."),
        (36, "Dịch sang tiếng Đức (kèm mạo từ): „cái chai“", "die Flasche", ["die Flasche", "Flasche"],
         "cái chai = die Flasche", "die Flasche",
         "Cái chai là **die Flasche** (số nhiều: `die Flaschen`)."),
        (37, "Dịch sang tiếng Đức (số đếm): „mười hai“", "zwölf", ["zwölf"],
         "mười hai = zwölf", "zwölf",
         "12 là **zwölf** (có `ö`; `zwölfte` là thứ mười hai)."),
        (38, "Dịch sang tiếng Đức (kèm mạo từ): „tầng (của tòa nhà)“", "die Etage", ["die Etage", "Etage"],
         "tầng (của tòa nhà) = die Etage", "die Etage",
         "Tầng là **die Etage** (số nhiều: `die Etagen`)."),
    ]
    for qn, prompt, ans, alts, trans, audio, exp in vd_word_defs:
        exs.append(_ex(qn, "dich_nghia_vd", prompt, None, ans, exp, {
            "translation": trans, "audio_text": audio, "accepted_answers": alts,
        }))

    # =========================================================================
    # NHÓM 4: DỊCH TỪ ĐỨC -> VIỆT (dich_nghia_dv — Câu 39 -> 44)
    # =========================================================================
    dv_word_defs = [
        (39, "Dịch sang tiếng Việt: „links“", "bên trái", ["bên trái", "trái", "phía bên trái"],
         "links = bên trái", "links",
         "`links` nghĩa là **bên trái**; ví dụ *Der Eingang ist links.*"),
        (40, "Dịch sang tiếng Việt: „hinter“", "phía sau", ["phía sau", "đằng sau", "sau"],
         "hinter = phía sau", "hinter",
         "`hinter` nghĩa là **phía sau**; ví dụ *Der Garten ist hinter dem Haus.*"),
        (41, "Dịch sang tiếng Việt: „geboren“", "sinh ra", ["sinh ra", "được sinh ra"],
         "geboren = (được) sinh ra", "geboren",
         "`geboren` nghĩa là **sinh ra** / được sinh ra; ví dụ *Ich bin am dritten Mai geboren.*"),
        (42, "Dịch sang tiếng Việt: „kosten“", "có giá", ["có giá", "giá", "tốn", "tốn tiền"],
         "kosten = có giá", "kosten",
         "`kosten` nghĩa là **có giá**; ví dụ *Das Buch kostet zwanzig Euro.*"),
        (43, "Dịch sang tiếng Việt: „die Garderobe“", "chỗ treo áo khoác",
         ["chỗ treo áo khoác", "chỗ gửi áo khoác", "chỗ treo áo", "phòng gửi đồ", "chỗ gửi / treo áo khoác"],
         "die Garderobe = chỗ gửi / treo áo khoác", "die Garderobe",
         "`die Garderobe` là **chỗ treo áo khoác** / chỗ gửi áo khoác; ví dụ *Meine Jacke hängt an der Garderobe.*"),
        (44, "Dịch sang tiếng Việt: „neben“", "bên cạnh", ["bên cạnh", "cạnh", "ở cạnh"],
         "neben = bên cạnh", "neben",
         "`neben` nghĩa là **bên cạnh**; ví dụ *Der Becher steht neben dem Glas.*"),
    ]
    for qn, prompt, ans, alts, trans, audio, exp in dv_word_defs:
        exs.append(_ex(qn, "dich_nghia_dv", prompt, None, ans, exp, {
            "translation": trans, "audio_text": audio, "accepted_answers": alts,
        }))

    # =========================================================================
    # NHÓM 5: NỐI Ô (noi_o — Câu 45 -> 52)
    # =========================================================================
    noi_o_defs = [
        (45, "Nối số với cách đọc:",
         [{"left": "13", "right": "dreizehn"}, {"left": "40", "right": "vierzig"}, {"left": "17", "right": "siebzehn"}, {"left": "60", "right": "sechzig"}],
         "mười ba; bốn mươi; mười bảy; sáu mươi.",
         "13 = **dreizehn**, 40 = **vierzig**, 17 = **siebzehn** (bỏ `en`), 60 = **sechzig** (bỏ `s`)."),
        (46, "Nối số thứ tự với cách đọc:",
         [{"left": "1.", "right": "erste"}, {"left": "3.", "right": "dritte"}, {"left": "7.", "right": "siebte"}, {"left": "8.", "right": "achte"}],
         "thứ nhất; thứ ba; thứ bảy; thứ tám.",
         "Bốn số bất quy tắc: 1. **erste**, 3. **dritte**, 7. **siebte**, 8. **achte**."),
        (47, "Nối chủ sở hữu + danh từ với cụm Akkusativ:",
         [{"left": "ich + der Bruder", "right": "meinen Bruder"}, {"left": "du + die Schwester", "right": "deine Schwester"}, {"left": "wir + das Haus", "right": "unser Haus"}, {"left": "er + die Kinder", "right": "seine Kinder"}],
         "anh trai của tôi; chị/em gái của bạn; ngôi nhà của chúng tôi; những đứa con của anh ấy.",
         "Giống đực Akk thêm `-en` (**meinen Bruder**); giống cái và số nhiều thêm `-e` (**deine Schwester**, **seine Kinder**); giống trung không đuôi (**unser Haus**)."),
        (48, "Nối ngôi với dạng của `können`:",
         [{"left": "ich", "right": "kann"}, {"left": "du", "right": "kannst"}, {"left": "wir", "right": "können"}, {"left": "ihr", "right": "könnt"}],
         "tôi có thể; bạn có thể; chúng tôi có thể; các bạn có thể.",
         "ich **kann**, du **kannst**, wir **können**, ihr **könnt**."),
        (49, "Nối ngôi với dạng của `müssen`:",
         [{"left": "er", "right": "muss"}, {"left": "ihr", "right": "müsst"}, {"left": "du", "right": "musst"}, {"left": "sie (họ)", "right": "müssen"}],
         "anh ấy phải; các bạn phải; bạn phải; họ phải.",
         "er **muss**, ihr **müsst**, du **musst**, sie (họ) **müssen**."),
        (50, "Nối giới từ với nghĩa:",
         [{"left": "auf", "right": "trên (bề mặt)"}, {"left": "unter", "right": "dưới"}, {"left": "hinter", "right": "phía sau"}, {"left": "neben", "right": "bên cạnh"}],
         "trên; dưới; phía sau; bên cạnh.",
         "**auf** = trên (bề mặt), **unter** = dưới, **hinter** = phía sau, **neben** = bên cạnh."),
        (51, "Nối giới từ + danh từ với cụm Dativ đúng:",
         [{"left": "in + die Tasche", "right": "in der Tasche"}, {"left": "auf + der Tisch", "right": "auf dem Tisch"}, {"left": "an + das Fenster", "right": "am Fenster"}, {"left": "neben + die Kinder", "right": "neben den Kindern"}],
         "trong cái túi; trên cái bàn; cạnh cửa sổ; bên cạnh bọn trẻ.",
         "f → **in der Tasche**; m → **auf dem Tisch**; n → **am Fenster**; PL → **neben den Kindern**."),
        (52, "Nối ngày tháng với cách đọc sau `am`:",
         [{"left": "1. Mai", "right": "am ersten Mai"}, {"left": "3. Oktober", "right": "am dritten Oktober"}, {"left": "24. Dezember", "right": "am vierundzwanzigsten Dezember"}, {"left": "30. Juni", "right": "am dreißigsten Juni"}],
         "ngày 1 tháng 5; ngày 3 tháng 10; ngày 24 tháng 12; ngày 30 tháng 6.",
         "`am` + Dativ → `-en`: **am ersten Mai**, **am dritten Oktober**, **am vierundzwanzigsten Dezember**, **am dreißigsten Juni**."),
    ]
    for qn, prompt, pairs, trans, exp in noi_o_defs:
        ans_str = "; ".join(f"{p['left']} ↔ {p['right']}" for p in pairs)
        exs.append(_ex(qn, "noi_o", prompt, None, ans_str, exp, {"noi_o_pairs": pairs, "translation": trans}))

    # =========================================================================
    # NHÓM 6: ĐIỀN 2 CHỖ TRỐNG TẠO CÂU (dien_tao_cau — Câu 53 -> 62)
    # =========================================================================
    dien2_defs = [
        (53, "Điền 2 từ (ihr = của cô ấy): `Lan besucht [1] Oma, aber sie sieht [2] Opa nicht.`", "ihre / ihren",
         ["ihre / ihren", "ihre ihren"],
         "`die Oma` giống cái → **ihre**; `der Opa` giống đực Akk → **ihren**.",
         "Lan thăm bà của cô ấy, nhưng cô ấy không gặp ông của mình.",
         "Lan besucht ihre Oma, aber sie sieht ihren Opa nicht."),
        (54, "Điền 2 từ: `Herr Weber hat [1] Computer. [2] Computer ist neu.`", "einen / Der",
         ["einen / Der", "einen Der"],
         "Lần đầu `einen` Computer (giống đực Akk); nhắc lại làm chủ ngữ (Nominativ) → **einen / Der**.",
         "Ông Weber có một cái máy tính. Cái máy tính còn mới.",
         "Herr Weber hat einen Computer. Der Computer ist neu."),
        (55, "Điền 2 từ: `Meine Schwester hat [1] Auto, aber sie hat [2] Fahrrad.`", "kein / ein",
         ["kein / ein", "kein ein"],
         "`das Auto` giống trung → phủ định **kein**; `das Fahrrad` giống trung → **ein** (**kein / ein**).",
         "Chị gái tôi không có ô tô, nhưng chị ấy có một chiếc xe đạp.",
         "Meine Schwester hat kein Auto, aber sie hat ein Fahrrad."),
        (56, "Điền 2 từ: `[1] du heute Abend arbeiten? Nein, ich [2] nicht arbeiten.`", "Musst / muss",
         ["Musst / muss", "Musst muss", "musst / muss"],
         "`du` → **Musst**; `ich` → **muss**; `arbeiten` ở nguyên mẫu cuối câu (**Musst / muss**).",
         "Tối nay bạn phải làm việc à? Không, tôi không phải làm việc.",
         "Musst du heute Abend arbeiten? Nein, ich muss nicht arbeiten."),
        (57, "Điền 2 từ: `Mein Sohn [1] schon lesen, aber meine Töchter [2] noch nicht lesen.`", "kann / können",
         ["kann / können", "kann können"],
         "`Mein Sohn` = `er` → **kann**; `meine Töchter` = `sie` (họ) → **können** (**kann / können**).",
         "Con trai tôi đã biết đọc, nhưng các con gái tôi chưa biết đọc.",
         "Mein Sohn kann schon lesen, aber meine Töchter können noch nicht lesen."),
        (58, "Điền 2 từ (ngày 6.2.1995): `Ich bin am [1] Februar [2] geboren.`", "sechsten / neunzehnhundertfünfundneunzig",
         ["sechsten / neunzehnhundertfünfundneunzig", "sechsten neunzehnhundertfünfundneunzig"],
         "6. + `am` → **sechsten**; năm 1995 = **neunzehnhundertfünfundneunzig** (**sechsten / neunzehnhundertfünfundneunzig**).",
         "Tôi sinh ngày 6 tháng 2 năm 1995.",
         "Ich bin am sechsten Februar neunzehnhundertfünfundneunzig geboren."),
        (59, "Điền 2 từ (13. März; 30. April): `Lara hat am [1] März Geburtstag und ihr Bruder am [2] April.`", "dreizehnten / dreißigsten",
         ["dreizehnten / dreißigsten", "dreizehnten dreißigsten"],
         "13. → **dreizehnten**; 30. (từ 20 trở lên) → **dreißigsten** (**dreizehnten / dreißigsten**).",
         "Lara sinh nhật vào ngày 13 tháng 3 và anh trai cô ấy vào ngày 30 tháng 4.",
         "Lara hat am dreizehnten März Geburtstag und ihr Bruder am dreißigsten April."),
        (60, "Điền 2 từ: `Die Katze liegt auf [1] Sofa und der Hund liegt hinter [2] Tür.`", "dem / der",
         ["dem / der", "dem der"],
         "`das Sofa` n → **dem**; `die Tür` f → **der** (**dem / der**).",
         "Con mèo nằm trên ghế sofa và con chó nằm sau cánh cửa.",
         "Die Katze liegt auf dem Sofa und der Hund liegt hinter der Tür."),
        (61, "Điền 2 từ: `Das Büro liegt in [1] ersten Etage links. Der Eingang liegt [2] Erdgeschoss links.`", "der / im",
         ["der / im", "der im", "der / in dem"],
         "`die Etage` f → in **der** ersten Etage; `das Erdgeschoss` n → `in dem` = **im** Erdgeschoss (**der / im**).",
         "Văn phòng nằm ở tầng một (1.) bên trái. Lối vào nằm ở tầng trệt bên trái.",
         "Das Büro liegt in der ersten Etage links. Der Eingang liegt im Erdgeschoss links."),
        (62, "Điền 2 từ (viết số bằng chữ): `Das Auto kostet [1] (12.000) Euro, das Fahrrad nur [2] (250) Euro.`", "zwölftausend / zweihundertfünfzig",
         ["zwölftausend / zweihundertfünfzig", "zwölftausend zweihundertfünfzig"],
         "12.000 = **zwölftausend**; 250 = **zweihundertfünfzig** (**zwölftausend / zweihundertfünfzig**).",
         "Chiếc ô tô giá 12.000 euro, chiếc xe đạp chỉ 250 euro.",
         "Das Auto kostet zwölftausend Euro, das Fahrrad nur zweihundertfünfzig Euro."),
    ]
    for qn, prompt, ans, alts, exp, trans, audio in dien2_defs:
        exs.append(_ex(qn, "dien_tao_cau", prompt, None, ans, exp, {
            "translation": trans, "audio_text": audio, "accepted_answers": alts,
        }))

    # =========================================================================
    # NHÓM 7: NGHE de-DE VÀ ĐIỀN TỪ (nghe_dien — Câu 63 -> 72)
    # =========================================================================
    nghe_defs = [
        (63, "Nghe audio và điền từ còn thiếu: „Meine Eltern haben ___ Fernseher.“",
         "Meine Eltern haben keinen Fernseher.", "keinen", ["keinen"],
         "Bố mẹ tôi không có ti vi.", "`der Fernseher` giống đực, Akkusativ → **keinen** Fernseher."),
        (64, "Nghe audio và điền từ còn thiếu: „Ich ___ heute leider nicht kommen.“",
         "Ich kann heute leider nicht kommen.", "kann", ["kann"],
         "Tiếc là hôm nay tôi không đến được.", "Ngôi `ich` của `können` là **kann**."),
        (65, "Nghe audio và điền từ còn thiếu: „___ ihr am Sonntag wirklich arbeiten?“",
         "Müsst ihr am Sonntag wirklich arbeiten?", "Müsst", ["Müsst", "müsst"],
         "Chủ nhật các bạn thật sự phải làm việc à?", "Ngôi `ihr` của `müssen` là **Müsst**."),
        (66, "Nghe audio và điền từ còn thiếu: „Er ist am ___ Februar geboren.“",
         "Er ist am vierzehnten Februar geboren.", "vierzehnten", ["vierzehnten"],
         "Anh ấy sinh ngày 14 tháng 2.", "14. + `am` → **vierzehnten**."),
        (67, "Nghe audio và điền từ còn thiếu: „Meine Großeltern wohnen in der ___ Etage.“",
         "Meine Großeltern wohnen in der fünften Etage.", "fünften", ["fünften"],
         "Ông bà tôi sống ở tầng năm (5.).", "`die Etage` f Dativ → số thứ tự thêm `-en`: **fünften** (5. = fünfte)."),
        (68, "Nghe audio và điền từ còn thiếu: „Der Ausgang ist ___ Erdgeschoss rechts.“",
         "Der Ausgang ist im Erdgeschoss rechts.", "im", ["im", "in dem"],
         "Lối ra ở tầng trệt bên phải.", "`das Erdgeschoss` giống trung, Dativ → `in dem` = **im** Erdgeschoss."),
        (69, "Nghe audio và điền từ còn thiếu: „Die Flasche steht neben ___ Computer.“",
         "Die Flasche steht neben dem Computer.", "dem", ["dem"],
         "Cái chai đứng cạnh cái máy tính.", "`der Computer` giống đực, Dativ → neben **dem** Computer."),
        (70, "Nghe audio và điền từ còn thiếu: „Der Rucksack kostet ___ Euro.“",
         "Der Rucksack kostet vierzig Euro.", "vierzig", ["vierzig"],
         "Chiếc ba lô giá 40 euro.", "40 = **vierzig**."),
        (71, "Nghe audio và điền từ còn thiếu: „Meine Tochter ist ___ geboren.“",
         "Meine Tochter ist zweitausendzwölf geboren.", "zweitausendzwölf", ["zweitausendzwölf", "zweitausend zwölf"],
         "Con gái tôi sinh năm 2012.", "Năm 2012 đọc **zweitausendzwölf**."),
        (72, "Nghe audio và điền từ còn thiếu: „Ich rufe ___ Chef am Montag an.“",
         "Ich rufe meinen Chef am Montag an.", "meinen", ["meinen"],
         "Thứ Hai tôi gọi điện cho sếp của tôi.", "`der Chef` giống đực, tân ngữ Akkusativ → **meinen** Chef."),
    ]
    for qn, prompt, audio, ans, alts, trans, exp in nghe_defs:
        disp_s = prompt.split("„", 1)[1].rstrip("“") if "„" in prompt else prompt
        exs.append(_ex(qn, "nghe_dien", prompt, None, ans, exp, {
            "audio_text": audio, "translation": trans, "display_sentence": disp_s, "accepted_answers": alts,
        }))

    # =========================================================================
    # NHÓM 8: DỊCH CÂU VIỆT -> ĐỨC (dich_cau_vd — Câu 73 -> 80)
    # =========================================================================
    vd_sent_defs = [
        (73, "Cô ấy không có ô tô.", ["Sie hat kein Auto."],
         "Sie hat kein Auto.", "`das Auto` giống trung → phủ định **kein** → **Sie hat kein Auto.**", None),
        (74, "Chúng tôi cần một cái tủ.", ["Wir brauchen einen Schrank."],
         "Wir brauchen einen Schrank.", "`der Schrank` giống đực, tân ngữ Akk → **einen** → **Wir brauchen einen Schrank.**", None),
        (75, "Bạn nói được ba ngôn ngữ không?", ["Kannst du drei Sprachen sprechen?"],
         "Kannst du drei Sprachen sprechen?", "Câu hỏi Ja/Nein: modal đứng đầu, `du` → **Kannst du drei Sprachen sprechen?**",
         "Dịch sang tiếng Đức (dùng `du`): „Bạn nói được ba ngôn ngữ không?“"),
        (76, "Các bạn có phải dậy sớm không?", ["Müsst ihr früh aufstehen?"],
         "Müsst ihr früh aufstehen?", "`ihr` → **Müsst**; `aufstehen` nguyên mẫu cuối câu → **Müsst ihr früh aufstehen?**",
         "Dịch sang tiếng Đức (dùng `ihr`): „Các bạn có phải dậy sớm không?“"),
        (77, "Tôi sinh ngày 18 tháng 9.",
         ["Ich bin am achtzehnten September geboren.", "Ich bin am 18. September geboren.", "Ich bin am achtzehnten Neunten geboren."],
         "Ich bin am achtzehnten September geboren.",
         "`am` + số thứ tự `-en`: 18. = `achtzehnten` → **Ich bin am achtzehnten September geboren.**", None),
        (78, "Sinh nhật của anh ấy là ngày 22 tháng 11.",
         ["Sein Geburtstag ist am zweiundzwanzigsten November.", "Sein Geburtstag ist am 22. November.", "Sein Geburtstag ist am zweiundzwanzigsten Elften."],
         "Sein Geburtstag ist am zweiundzwanzigsten November.",
         "`der Geburtstag` giống đực, chủ ngữ → `Sein`; 22. + `am` → `zweiundzwanzigsten` → **Sein Geburtstag ist am zweiundzwanzigsten November.**", None),
        (79, "Bưu điện nằm ở tầng bốn (4.) bên trái.",
         ["Die Post liegt in der vierten Etage links.", "Die Post ist in der vierten Etage links."],
         "Die Post liegt in der vierten Etage links.",
         "`die Etage` f Dativ + `-en` → **Die Post liegt in der vierten Etage links.**", None),
        (80, "Quyển sách nằm dưới cái ghế.", ["Das Buch liegt unter dem Stuhl."],
         "Das Buch liegt unter dem Stuhl.",
         "Sách nằm ngang → `liegen`; `der Stuhl` m Dativ → **Das Buch liegt unter dem Stuhl.**", None),
    ]
    for qn, vi, alts, audio, exp, custom_prompt in vd_sent_defs:
        prompt = custom_prompt or f"Dịch sang tiếng Đức: „{vi}“"
        exs.append(_ex(qn, "dich_cau_vd", prompt, None, alts[0], exp, {
            "translation": vi, "audio_text": audio, "accepted_answers": alts,
        }))

    # =========================================================================
    # NHÓM 9: DỊCH CÂU ĐỨC -> VIỆT (dich_cau_dv — Câu 81 -> 88)
    # =========================================================================
    dv_sent_defs = [
        (81, "Meine Tochter kann noch nicht lesen.",
         ["Con gái tôi chưa biết đọc.", "Con gái tôi vẫn chưa đọc được."],
         "`kann noch nicht lesen` = chưa biết/chưa thể đọc; `Meine Tochter` = **Con gái tôi chưa biết đọc.**"),
        (82, "Ihr müsst heute nicht arbeiten.",
         ["Hôm nay các bạn không phải làm việc.", "Hôm nay các bạn không cần làm việc."],
         "`nicht müssen` = không phải / không cần → **Hôm nay các bạn không phải làm việc.**"),
        (83, "Die Katze liegt unter dem Tisch.",
         ["Con mèo nằm dưới cái bàn.", "Con mèo nằm dưới bàn."],
         "`liegt unter dem Tisch` = **Con mèo nằm dưới cái bàn.**"),
        (84, "Mein Onkel hat einen Hund und eine Katze.",
         ["Chú tôi có một con chó và một con mèo.", "Bác tôi có một con chó và một con mèo.", "Cậu tôi có một con chó và một con mèo."],
         "`einen Hund` (`der Hund`, Akk) và `eine Katze` (`die Katze`) → **Chú tôi có một con chó và một con mèo.**"),
        (85, "Der Kurs fängt am fünften Januar an.",
         ["Khóa học bắt đầu vào ngày 5 tháng 1.", "Khóa học bắt đầu ngày 5 tháng 1."],
         "`am fünften Januar` = ngày 5 tháng 1; `fängt ... an` = bắt đầu → **Khóa học bắt đầu vào ngày 5 tháng 1.**"),
        (86, "Der Tisch steht vor dem Fenster.",
         ["Cái bàn đứng trước cửa sổ.", "Cái bàn đặt trước cửa sổ."],
         "`vor dem Fenster` = trước cửa sổ → **Cái bàn đứng trước cửa sổ.**"),
        (87, "Meine Großmutter ist neunundachtzig Jahre alt.",
         ["Bà tôi 89 tuổi.", "Bà của tôi 89 tuổi.", "Bà tôi tám mươi chín tuổi."],
         "`neunundachtzig` = 89 (9 + und + 80); `Großmutter` = bà → **Bà tôi 89 tuổi.**"),
        (88, "Der Lesesaal liegt in der zweiten Etage rechts, und die Bibliothek ist links.",
         ["Phòng đọc nằm ở tầng hai (2.) bên phải, còn thư viện ở bên trái.", "Phòng đọc nằm ở tầng hai bên phải, và thư viện ở bên trái.", "Phòng đọc nằm ở tầng 2 bên phải, còn thư viện ở bên trái."],
         "`in der zweiten Etage rechts` = tầng hai (2.) bên phải; `links` = bên trái → **Phòng đọc nằm ở tầng hai (2.) bên phải, còn thư viện ở bên trái.**"),
    ]
    for qn, de_s, alts, exp in dv_sent_defs:
        exs.append(_ex(qn, "dich_cau_dv", f"Dịch sang tiếng Việt: „{de_s}“", None, alts[0], exp, {
            "translation": alts[0], "audio_text": de_s, "accepted_answers": alts,
        }))

    # =========================================================================
    # NHÓM 10: SẮP XẾP TỪ THÀNH CÂU (sap_xep_cau — Câu 89 -> 98)
    # =========================================================================
    sap_xep_defs = [
        (89, ["kauft", "Mein Onkel", "einen Rucksack", "heute"],
         ["Mein Onkel kauft heute einen Rucksack.", "Heute kauft mein Onkel einen Rucksack."],
         "Hôm nay chú tôi mua một cái ba lô.",
         "Động từ chia ở **vị trí 2**: **Mein Onkel kauft heute einen Rucksack.** (hoặc `Heute kauft mein Onkel einen Rucksack.`)."),
        (90, ["kann", "Meine Tochter", "nicht", "kochen"],
         ["Meine Tochter kann nicht kochen."],
         "Con gái tôi không biết nấu ăn.",
         "Modal ở vị trí 2, `nicht` trước nguyên mẫu cuối câu: **Meine Tochter kann nicht kochen.**"),
        (91, ["muss", "Ich", "um sechs Uhr", "aufstehen"],
         ["Ich muss um sechs Uhr aufstehen.", "Um sechs Uhr muss ich aufstehen."],
         "Tôi phải dậy lúc sáu giờ.",
         "`muss` ở vị trí 2, `aufstehen` nguyên mẫu cuối câu: **Ich muss um sechs Uhr aufstehen.**"),
        (92, ["Musst", "du", "am Samstag", "arbeiten", "?"],
         ["Musst du am Samstag arbeiten?"],
         "Thứ Bảy bạn có phải làm việc không?",
         "Câu hỏi Ja/Nein: modal đứng đầu → **Musst du am Samstag arbeiten?**"),
        (93, ["können", "Wir", "drei Sprachen", "sprechen"],
         ["Wir können drei Sprachen sprechen."],
         "Chúng tôi nói được ba ngôn ngữ.",
         "**Wir können drei Sprachen sprechen.** — `können` vị trí 2, `sprechen` cuối câu."),
        (94, ["bin", "Ich", "am zwölften April", "geboren"],
         ["Ich bin am zwölften April geboren."],
         "Tôi sinh ngày 12 tháng 4.",
         "`geboren` ở cuối câu: **Ich bin am zwölften April geboren.**"),
        (95, ["liegt", "Die Bibliothek", "in der zweiten Etage", "links"],
         ["Die Bibliothek liegt in der zweiten Etage links."],
         "Thư viện nằm ở tầng hai (2.) bên trái.",
         "**Die Bibliothek liegt in der zweiten Etage links.** — `links` đứng cuối câu."),
        (96, ["steht", "Das Glas", "auf", "dem Fensterbrett"],
         ["Das Glas steht auf dem Fensterbrett."],
         "Cái ly đứng trên bệ cửa sổ.",
         "`das Fensterbrett` n, Dativ → `auf dem Fensterbrett`: **Das Glas steht auf dem Fensterbrett.**"),
        (97, ["hat", "Er", "keinen", "Computer"],
         ["Er hat keinen Computer."],
         "Anh ấy không có máy tính.",
         "`der Computer` m Akk → `keinen`: **Er hat keinen Computer.**"),
        (98, ["ist", "Wo", "die Toilette", "?"],
         ["Wo ist die Toilette?"],
         "Nhà vệ sinh ở đâu?",
         "Câu hỏi W: từ hỏi + động từ ở vị trí 2: **Wo ist die Toilette?**"),
    ]
    for qn, toks, alts, trans, exp in sap_xep_defs:
        exs.append(_ex(qn, "sap_xep_cau", f"Sắp xếp: [{' | '.join(toks)}]", None, alts[0], exp, {
            "tokens": toks, "translation": trans, "audio_text": alts[0], "accepted_answers": alts,
        }))

    # =========================================================================
    # NHÓM 11: PHÂN LOẠI der / die / das (phan_loai_giong — Câu 99 -> 102)
    # =========================================================================
    giong_defs = [
        (99, [("Eingang", "der", "lối vào"), ("Etage", "die", "tầng"), ("Büro", "das", "văn phòng"), ("Ausgang", "der", "lối ra")],
         "lối vào; tầng; văn phòng; lối ra.",
         "**der Eingang**, **die Etage** (đuôi `-e` thường giống cái), **das Büro**, **der Ausgang**."),
        (100, [("Bibliothek", "die", "thư viện"), ("Lesesaal", "der", "phòng đọc"), ("Garderobe", "die", "chỗ treo áo"), ("Café", "das", "quán cà phê")],
         "thư viện; phòng đọc; chỗ treo áo; quán cà phê.",
         "**die Bibliothek**, **der Lesesaal**, **die Garderobe**, **das Café**."),
        (101, [("Fernseher", "der", "ti vi"), ("Wand", "die", "bức tường"), ("Fenster", "das", "cửa sổ"), ("Boden", "der", "sàn nhà")],
         "ti vi; bức tường; cửa sổ; sàn nhà.",
         "**der Fernseher**, **die Wand**, **das Fenster**, **der Boden**."),
        (102, [("Flasche", "die", "cái chai"), ("Wein", "der", "rượu vang"), ("Glas", "das", "cái ly"), ("Becher", "der", "cái cốc")],
         "cái chai; rượu vang; cái ly; cái cốc.",
         "**die Flasche**, **der Wein**, **das Glas**, **der Becher**."),
    ]
    for qn, items, trans, exp in giong_defs:
        prompt = f"Xếp 4 danh từ vào đúng mạo từ: {' | '.join(it[0] for it in items)}"
        ans = "; ".join(f"{it[0]} = {it[1]}" for it in items)
        items_obj = [{"noun": it[0], "article": it[1], "meaning_vi": it[2]} for it in items]
        exs.append(_ex(qn, "phan_loai_giong", prompt, None, ans, exp, {
            "items": items_obj, "translation": trans,
        }))

    # =========================================================================
    # NHÓM 12: TÌM LỖI VÀ SỬA CÂU (tim_loi_sai — Câu 103 -> 112)
    # =========================================================================
    sai_defs = [
        (103, "Ich habe ein Bruder.", "Ich habe einen Bruder.", "Tôi có một người anh/em trai.",
         "Lỗi **mạo từ Akkusativ**: `der Bruder` giống đực → `einen Bruder`. Câu đúng: **Ich habe einen Bruder.**"),
        (104, "Sie besucht ihre Opa.", "Sie besucht ihren Opa.", "Cô ấy thăm ông của mình.",
         "Lỗi **đuôi sở hữu Akk**: `der Opa` giống đực → `ihren Opa`. Câu đúng: **Sie besucht ihren Opa.**"),
        (105, "Ich kannst gut kochen.", "Ich kann gut kochen.", "Tôi nấu ăn giỏi.",
         "Lỗi **chia động từ**: ngôi `ich` → `kann` (`kannst` là của `du`). Câu đúng: **Ich kann gut kochen.**"),
        (106, "Wir müssen um sieben Uhr steht auf.", "Wir müssen um sieben Uhr aufstehen.", "Chúng tôi phải dậy lúc bảy giờ.",
         "Lỗi **động từ chính sau modal**: phải ở nguyên mẫu, không tách → `aufstehen`. Câu đúng: **Wir müssen um sieben Uhr aufstehen.**"),
        (107, "Er kann sprechen drei Sprachen.", "Er kann drei Sprachen sprechen.", "Anh ấy nói được ba ngôn ngữ.",
         "Lỗi **vị trí nguyên mẫu**: phải ở cuối câu. Câu đúng: **Er kann drei Sprachen sprechen.**"),
        (108, "Meine Schwester ist am zwanzigste Juni geboren.", "Meine Schwester ist am zwanzigsten Juni geboren.", "Chị/em gái tôi sinh ngày 20 tháng 6.",
         "Lỗi **đuôi số thứ tự**: sau `am` (Dativ) phải thêm `-n` → `zwanzigsten`. Câu đúng: **Meine Schwester ist am zwanzigsten Juni geboren.**"),
        (109, "Das Büro liegt in die erste Etage links.", "Das Büro liegt in der ersten Etage links.", "Văn phòng nằm ở tầng một (1.) bên trái.",
         "Lỗi **Dativ chỉ vị trí**: `Wo?` + `die Etage` → `in der ersten Etage`. Câu đúng: **Das Büro liegt in der ersten Etage links.**"),
        (110, "Das Foto hängt auf der Wand.", "Das Foto hängt an der Wand.", "Bức ảnh treo trên tường.",
         "Lỗi **chọn giới từ**: mặt tường thẳng đứng → `an`, không phải `auf`. Câu đúng: **Das Foto hängt an der Wand.**"),
        (111, "Die Flasche steht auf der Tisch.", "Die Flasche steht auf dem Tisch.", "Cái chai đứng trên bàn.",
         "Lỗi **mạo từ Dativ**: `der Tisch` giống đực → `dem`. Câu đúng: **Die Flasche steht auf dem Tisch.**"),
        (112, "Mein Sohn ist siebenzehn Jahre alt.", "Mein Sohn ist siebzehn Jahre alt.", "Con trai tôi 17 (mười bảy) tuổi.",
         "Lỗi **chính tả số đếm**: 17 = `siebzehn` (bỏ `en`). Câu đúng: **Mein Sohn ist siebzehn Jahre alt.**"),
    ]
    for qn, wrong_s, right_s, trans, exp in sai_defs:
        exs.append(_ex(qn, "tim_loi_sai", f"Câu sai: „{wrong_s}“ Hãy sửa lại.", None, right_s, exp, {
            "translation": trans, "audio_text": right_s, "accepted_answers": [right_s],
        }))

    # =========================================================================
    # NHÓM 13: ĐỌC HIỂU ĐÚNG / SAI (dung_sai — Câu 113 -> 118)
    # =========================================================================
    t1_text = "Lena ist am neunten Oktober zweitausendfünf geboren. Sie wohnt in der vierten Etage. Sie hat einen Hund, aber sie hat keine Katze. Lena kann zwei Sprachen sprechen: Deutsch und Englisch. Am Wochenende muss sie nicht arbeiten."
    t1_vi = "Lena sinh ngày 9 tháng 10 năm 2005. Cô ấy sống ở tầng bốn (4.). Cô ấy có một con chó nhưng không có con mèo nào. Lena nói được hai ngôn ngữ: tiếng Đức và tiếng Anh. Cuối tuần cô ấy không phải làm việc."
    t2_text = "Das Gebäude hat ein Erdgeschoss und vier Etagen. Im Erdgeschoss ist der Eingang links und der Ausgang rechts. In der ersten Etage links ist das Büro. Die Toilette ist in der ersten Etage rechts. Die Bibliothek liegt in der zweiten Etage links und der Lesesaal liegt rechts."
    t2_vi = "Tòa nhà có một tầng trệt và bốn tầng. Ở tầng trệt, lối vào bên trái, lối ra bên phải. Văn phòng ở tầng một (1.) bên trái. Nhà vệ sinh ở tầng một (1.) bên phải. Thư viện nằm ở tầng hai (2.) bên trái và phòng đọc nằm bên phải."

    dung_sai_defs = [
        (113, "Steckbrief: Lena", t1_text, t1_vi, "Lena ist am neunten Oktober geboren.", "Richtig",
         "Lena sinh ngày 9 tháng 10.", "**Richtig** — đoạn văn nói *Lena ist am neunten Oktober zweitausendfünf geboren.*"),
        (114, "Steckbrief: Lena", t1_text, t1_vi, "Lena hat eine Katze.", "Falsch",
         "Lena có một con mèo.", "**Falsch** — Lena có **einen Hund** và **keine Katze**."),
        (115, "Steckbrief: Lena", t1_text, t1_vi, "Lena kann drei Sprachen sprechen.", "Falsch",
         "Lena nói được ba ngôn ngữ.", "**Falsch** — Lena nói được **zwei Sprachen** (Deutsch und Englisch), không phải ba."),
        (116, "Das Gebäude", t2_text, t2_vi, "Der Ausgang ist im Erdgeschoss rechts.", "Richtig",
         "Lối ra ở tầng trệt bên phải.", "**Richtig** — *Im Erdgeschoss ist der Eingang links und der Ausgang rechts.*"),
        (117, "Das Gebäude", t2_text, t2_vi, "Die Toilette liegt in der zweiten Etage.", "Falsch",
         "Nhà vệ sinh nằm ở tầng hai (2.).", "**Falsch** — nhà vệ sinh ở **der ersten Etage** rechts, không phải tầng hai."),
        (118, "Das Gebäude", t2_text, t2_vi, "Der Lesesaal liegt in der zweiten Etage rechts.", "Richtig",
         "Phòng đọc nằm ở tầng hai (2.) bên phải.", "**Richtig** — *Die Bibliothek liegt in der zweiten Etage links und der Lesesaal liegt rechts.*"),
    ]
    for qn, title, r_txt, r_vi, stmt, ans, stmt_vi, exp in dung_sai_defs:
        exs.append(_ex(qn, "dung_sai", f"Mệnh đề: „{stmt}“", ["Richtig", "Falsch"], ans, exp, {
            "reading_title": title, "reading_text": r_txt, "reading_vi": r_vi,
            "audio_text": r_txt, "translation": stmt_vi,
        }))

    # =========================================================================
    # NHÓM 14: SẮP XẾP HỘI THOẠI (hoi_thoai_sap_xep — Câu 119 -> 122)
    # =========================================================================
    for idx, dlg in enumerate(FIXED_DIALOGUES_B15):
        qn = 119 + idx
        lines = dlg["lines"]
        correct_order = [ln["id"] for ln in lines]
        ans = ", ".join(str(x) for x in correct_order)
        exs.append(_ex(qn, "hoi_thoai_sap_xep", dlg["question_base"], None, ans, dlg["explanation"], {
            "lines": lines, "correct_order": correct_order, "translation": dlg["translation"],
            "audio_text": " ".join(ln["text"] for ln in lines),
        }))

    # =========================================================================
    # NHÓM 15: PHÂN LOẠI NOMINATIV / AKKUSATIV / DATIV (phan_loai_cach — Câu 123 -> 128)
    # =========================================================================
    case_defs = [
        (123, [
            ("Der Hund liegt unter dem Tisch.", "Der Hund", "Nominativ", "`Wer liegt?` → Der Hund = **Nominativ**.", "Con chó nằm dưới cái bàn."),
            ("Der Hund liegt unter dem Tisch.", "dem Tisch", "Dativ", "`unter` + `Wo?` → dem Tisch = **Dativ**.", "Con chó nằm dưới cái bàn."),
            ("Wir kaufen einen Hund.", "einen Hund", "Akkusativ", "`Was kaufen wir?` → einen Hund = **Akkusativ**.", "Chúng tôi mua một con chó."),
            ("Meine Mutter kocht Reis.", "Meine Mutter", "Nominativ", "`Wer kocht?` → Meine Mutter = **Nominativ**.", "Mẹ tôi nấu cơm."),
        ]),
        (124, [
            ("Ich suche meinen Kuli.", "meinen Kuli", "Akkusativ", "`Was suche ich?` → meinen Kuli = **Akkusativ**.", "Tôi tìm bút bi của tôi."),
            ("Mein Kuli liegt auf dem Boden.", "dem Boden", "Dativ", "`auf` + `Wo?` → dem Boden = **Dativ**.", "Bút bi của tôi nằm trên sàn."),
            ("Mein Kuli ist neu.", "Mein Kuli", "Nominativ", "`Was ist neu?` → Mein Kuli = **Nominativ**.", "Bút bi của tôi còn mới."),
            ("Sie hat keine Zeit.", "keine Zeit", "Akkusativ", "`Was hat sie?` → keine Zeit = **Akkusativ**.", "Cô ấy không có thời gian."),
        ]),
        (125, [
            ("Die Lehrerin spricht drei Sprachen.", "Die Lehrerin", "Nominativ", "`Wer spricht?` → Die Lehrerin = **Nominativ**.", "Cô giáo nói ba ngôn ngữ."),
            ("Die Lehrerin spricht drei Sprachen.", "drei Sprachen", "Akkusativ", "`Was spricht sie?` → drei Sprachen = **Akkusativ**.", "Cô giáo nói ba ngôn ngữ."),
            ("Die Lehrerin wohnt in der ersten Etage.", "der ersten Etage", "Dativ", "`in` + `Wo?` → der ersten Etage = **Dativ**.", "Cô giáo sống ở tầng một (1.)."),
            ("Ihr Mann kocht gern.", "Ihr Mann", "Nominativ", "`Wer kocht?` → Ihr Mann = **Nominativ**.", "Chồng cô ấy thích nấu ăn."),
        ]),
        (126, [
            ("Der Becher steht auf dem Tisch.", "dem Tisch", "Dativ", "`auf` + `Wo?` → dem Tisch = **Dativ**.", "Cái cốc đứng trên bàn."),
            ("Du brauchst einen Becher.", "einen Becher", "Akkusativ", "`Was brauchst du?` → einen Becher = **Akkusativ**.", "Bạn cần một cái cốc."),
            ("Der Becher ist neu.", "Der Becher", "Nominativ", "`Was ist neu?` → Der Becher = **Nominativ**.", "Cái cốc còn mới."),
            ("Das Bild hängt an der Wand.", "der Wand", "Dativ", "`an` + `Wo?` → der Wand = **Dativ**.", "Bức tranh treo trên tường."),
        ]),
        (127, [
            ("Wir haben ein Haus.", "Wir", "Nominativ", "`Wer hat?` → Wir = **Nominativ**.", "Chúng tôi có một ngôi nhà."),
            ("Wir haben ein Haus.", "ein Haus", "Akkusativ", "`Was haben wir?` → ein Haus = **Akkusativ**.", "Chúng tôi có một ngôi nhà."),
            ("Das Haus hat keinen Garten.", "keinen Garten", "Akkusativ", "`Was hat das Haus?` → keinen Garten = **Akkusativ**.", "Ngôi nhà không có vườn."),
            ("Das Haus steht neben dem Café.", "dem Café", "Dativ", "`neben` + `Wo?` → dem Café = **Dativ**.", "Ngôi nhà đứng cạnh quán cà phê."),
        ]),
        (128, [
            ("Ihr müsst früh aufstehen.", "Ihr", "Nominativ", "`Wer muss?` → Ihr = **Nominativ**.", "Các bạn phải dậy sớm."),
            ("Die Kinder essen den Kuchen.", "den Kuchen", "Akkusativ", "`Was essen die Kinder?` → den Kuchen = **Akkusativ**.", "Bọn trẻ ăn cái bánh."),
            ("Der Kuchen liegt in der Küche.", "Der Kuchen", "Nominativ", "`Was liegt in der Küche?` → Der Kuchen = **Nominativ**.", "Cái bánh nằm trong bếp."),
            ("Der Kuchen liegt in der Küche.", "der Küche", "Dativ", "`in` + `Wo?` → der Küche = **Dativ**.", "Cái bánh nằm trong bếp."),
        ]),
    ]
    letters = ["a", "b", "c", "d"]
    for qn, rows in case_defs:
        items = [{"sentence": s, "target_phrase": tp, "case": c, "reason_vi": r, "translation_vi": tr} for s, tp, c, r, tr in rows]
        prompt = " · ".join(f"{lt}) „{s.replace(tp, '**' + tp + '**', 1)}“" for lt, (s, tp, _, _, _) in zip(letters, rows))
        ans = " / ".join(c for _, _, c, _, _ in rows)
        trans = " ".join(f"{lt}) {tr}" for lt, (_, _, _, _, tr) in zip(letters, rows))
        exp = " ".join(f"{lt}) {r}" for lt, (_, _, _, r, _) in zip(letters, rows))
        exs.append(_ex(qn, "phan_loai_cach", prompt, None, ans, exp, {
            "items": items, "categories": ["Nominativ", "Akkusativ", "Dativ"], "translation": trans,
        }))

    # =========================================================================
    # NHÓM 16: VIẾT SỐ BẰNG CHỮ (viet_so_bang_chu — Câu 129 -> 136)
    # =========================================================================
    num_write_defs = [
        (129, "Viết bằng chữ: **14**", "vierzehn", ["vierzehn"], "Số 14 (mười bốn)",
         "vierzehn", "14 = 4 + 10 → **vierzehn**.", {"number": 14}),
        (130, "Viết bằng chữ: **26**", "sechsundzwanzig", ["sechsundzwanzig"], "Số 26 (hai mươi sáu)",
         "sechsundzwanzig", "Đơn vị trước: 6 + und + 20 → **sechsundzwanzig** (trong số ghép `sechs` giữ nguyên, chỉ `sechzehn`/`sechzig` mới bỏ `s`).", {"number": 26}),
        (131, "Viết bằng chữ: **53**", "dreiundfünfzig", ["dreiundfünfzig"], "Số 53 (năm mươi ba)",
         "dreiundfünfzig", "3 + und + 50 → **dreiundfünfzig**.", {"number": 53}),
        (132, "Viết bằng chữ: **87**", "siebenundachtzig", ["siebenundachtzig"], "Số 87 (tám mươi bảy)",
         "siebenundachtzig", "7 + und + 80 → **siebenundachtzig** (ở số ghép `sieben` giữ đủ `en`).", {"number": 87}),
        (133, "Viết bằng chữ: **101**", "hunderteins", ["hunderteins", "einhunderteins"], "Số 101 (một trăm linh một)",
         "einhunderteins", "100 + 1; số 1 ở cuối là `eins` → **hunderteins** (hoặc *einhunderteins*).", {"number": 101}),
        (134, "Viết bằng chữ (giá tiền): **1.250 Euro**", "eintausendzweihundertfünfzig Euro",
         ["eintausendzweihundertfünfzig Euro", "tausendzweihundertfünfzig Euro", "zwölfhundertfünfzig Euro",
          "eintausendzweihundertfünfzig", "tausendzweihundertfünfzig", "zwölfhundertfünfzig"],
         "1.250 euro (một nghìn hai trăm năm mươi euro)",
         "eintausendzweihundertfünfzig Euro",
         "1.000 + 250 → **eintausendzweihundertfünfzig Euro** (giá tiền cũng đọc *zwölfhundertfünfzig Euro*).", {"euro": 1250, "cent": 0}),
        (135, "Viết bằng chữ (giá tiền): **45.000 Euro**", "fünfundvierzigtausend Euro",
         ["fünfundvierzigtausend Euro", "fünfundvierzigtausend"], "45.000 euro (bốn mươi lăm nghìn euro)",
         "fünfundvierzigtausend Euro",
         "45 + tausend → **fünfundvierzigtausend Euro**.", {"euro": 45000, "cent": 0}),
        (136, "Viết bằng chữ (giá tiền): **2,50 €**", "zwei Euro fünfzig",
         ["zwei Euro fünfzig", "zwei Euro fünfzig Cent"], "2 euro 50 xu (hai euro năm mươi)",
         "zwei Euro fünfzig",
         "Phần euro + `Euro` + phần xu (đọc như số thường) → **zwei Euro fünfzig**.", {"euro": 2, "cent": 50}),
    ]
    for qn, prompt, ans, alts, trans, audio, exp, meta in num_write_defs:
        extra = dict(meta)
        extra.update({"accepted_answers": alts, "translation": trans, "audio_text": audio})
        exs.append(_ex(qn, "viet_so_bang_chu", prompt, None, ans, exp, extra))

    # =========================================================================
    # NHÓM 17: VIẾT NGÀY THÁNG NĂM SINH BẰNG CHỮ (viet_ngay_thang — Câu 137 -> 144)
    # =========================================================================
    date_write_defs = [
        (137, "Viết phần sau `am`: „Ich bin am **3.5.1985** geboren.“", 3, 5, 1985, "dat",
         "dritten Mai neunzehnhundertfünfundachtzig", "dritten Fünften neunzehnhundertfünfundachtzig",
         "Tôi sinh ngày 3 tháng 5 năm 1985.",
         "Ich bin am dritten Mai neunzehnhundertfünfundachtzig geboren.",
         "3. → `dritten`; tháng 5 = Mai (hoặc Fünften); năm 1985 = `neunzehnhundertfünfundachtzig` → **dritten Mai neunzehnhundertfünfundachtzig**."),
        (138, "Viết phần sau `am`: „Meine Tochter ist am **21.6.2003** geboren.“", 21, 6, 2003, "dat",
         "einundzwanzigsten Juni zweitausenddrei", "einundzwanzigsten Sechsten zweitausenddrei",
         "Con gái tôi sinh ngày 21 tháng 6 năm 2003.",
         "Meine Tochter ist am einundzwanzigsten Juni zweitausenddrei geboren.",
         "21. → `einundzwanzigsten`; tháng 6 = Juni (hoặc Sechsten); năm 2003 = `zweitausenddrei` → **einundzwanzigsten Juni zweitausenddrei**."),
        (139, "Viết phần sau `am`: „Lan ist am **8.8.2010** geboren.“", 8, 8, 2010, "dat",
         "achten August zweitausendzehn", "achten Achten zweitausendzehn",
         "Lan sinh ngày 8 tháng 8 năm 2010.",
         "Lan ist am achten August zweitausendzehn geboren.",
         "8. → `achten`; tháng 8 = August (hoặc Achten); năm 2010 = `zweitausendzehn` → **achten August zweitausendzehn**."),
        (140, "Viết phần sau `am`: „Herr Weber ist am **30.11.1999** geboren.“", 30, 11, 1999, "dat",
         "dreißigsten November neunzehnhundertneunundneunzig", "dreißigsten Elften neunzehnhundertneunundneunzig",
         "Ông Weber sinh ngày 30 tháng 11 năm 1999.",
         "Herr Weber ist am dreißigsten November neunzehnhundertneunundneunzig geboren.",
         "30. → `dreißigsten`; tháng 11 = November (hoặc Elften); năm 1999 = `neunzehnhundertneunundneunzig` → **dreißigsten November neunzehnhundertneunundneunzig**."),
        (141, "Viết phần sau `am`: „Meine Oma ist am **15.2.1976** geboren.“", 15, 2, 1976, "dat",
         "fünfzehnten Februar neunzehnhundertsechsundsiebzig", "fünfzehnten Zweiten neunzehnhundertsechsundsiebzig",
         "Bà tôi sinh ngày 15 tháng 2 năm 1976.",
         "Meine Oma ist am fünfzehnten Februar neunzehnhundertsechsundsiebzig geboren.",
         "15. → `fünfzehnten`; tháng 2 = Februar (hoặc Zweiten); năm 1976 = `neunzehnhundertsechsundsiebzig` → **fünfzehnten Februar neunzehnhundertsechsundsiebzig**."),
        (142, "Viết phần sau `am`: „Sein Sohn ist am **27.9.2015** geboren.“", 27, 9, 2015, "dat",
         "siebenundzwanzigsten September zweitausendfünfzehn", "siebenundzwanzigsten Neunten zweitausendfünfzehn",
         "Con trai anh ấy sinh ngày 27 tháng 9 năm 2015.",
         "Sein Sohn ist am siebenundzwanzigsten September zweitausendfünfzehn geboren.",
         "27. → `siebenundzwanzigsten`; tháng 9 = September (hoặc Neunten); năm 2015 = `zweitausendfünfzehn` → **siebenundzwanzigsten September zweitausendfünfzehn**."),
        (143, "Viết phần sau `Heute ist der` (Nominativ, không có năm): „Heute ist der **12.3.**“", 12, 3, None, "nom",
         "zwölfte März", "zwölfte Dritte",
         "Hôm nay là ngày 12 tháng 3.",
         "Heute ist der zwölfte März.",
         "`Heute ist der ...` là Nominativ → đuôi `-e`: 12. = `zwölfte`; tháng 3 = März (hoặc Dritte) → **zwölfte März**."),
        (144, "Viết phần sau `am`: „Der Kurs fängt am **1.7.2020** an.“", 1, 7, 2020, "dat",
         "ersten Juli zweitausendzwanzig", "ersten Siebten zweitausendzwanzig",
         "Khóa học bắt đầu vào ngày 1 tháng 7 năm 2020.",
         "Der Kurs fängt am ersten Juli zweitausendzwanzig an.",
         "1. → `ersten`; tháng 7 = Juli (hoặc Siebten); năm 2020 = `zweitausendzwanzig` → **ersten Juli zweitausendzwanzig**."),
    ]
    for qn, prompt, d, m, y, c_case, ans1, ans2, trans, audio, exp in date_write_defs:
        alts = [ans1, ans2]
        if y and y >= 2000:
            alts.append(ans1.replace("zweitausend", "zweitausend "))
            alts.append(ans2.replace("zweitausend", "zweitausend "))
        exs.append(_ex(qn, "viet_ngay_thang", prompt, None, ans1, exp, {
            "day": d, "month": m, "year": y, "case": c_case,
            "accepted_answers": alts, "translation": trans, "audio_text": audio,
        }))

    # =========================================================================
    # NHÓM 18: TÒA NHÀ — CHỌN CÂU CHỈ VỊ TRÍ ĐÚNG (toa_nha_vi_tri — Câu 145 -> 150)
    # =========================================================================
    gebaeude_defs = [
        (145, "das Büro", 1, "links",
         "Theo sơ đồ: `das Büro` ở **tầng 1 (erste Etage), bên trái**. Wo liegt das Büro?",
         ["In der ersten Etage links.", "In der zweiten Etage links.", "In der ersten Etage rechts.", "Im Erdgeschoss links."],
         "In der ersten Etage links.", "Văn phòng nằm ở đâu? — Ở tầng 1 (tầng một / 1. Etage) bên trái.",
         "Büro = tầng 1 + bên trái → **In der ersten Etage links.**"),
        (146, "die Toilette", 1, "rechts",
         "Theo sơ đồ: `die Toilette` ở **tầng 1 (erste Etage), bên phải**. Wo ist die Toilette?",
         ["In der ersten Etage links.", "In der zweiten Etage rechts.", "In der ersten Etage rechts.", "Im Erdgeschoss rechts."],
         "In der ersten Etage rechts.", "Nhà vệ sinh ở đâu? — Ở tầng 1 (tầng một / 1. Etage) bên phải.",
         "Toilette = tầng 1 + bên phải → **In der ersten Etage rechts.**"),
        (147, "die Garderobe", 3, "links",
         "Theo sơ đồ: `die Garderobe` ở **tầng 3 (dritte Etage), bên trái**. In welcher Etage liegt die Garderobe?",
         ["In der dritten Etage.", "In der vierten Etage.", "In dem dritte Etage.", "Im Erdgeschoss."],
         "In der dritten Etage.", "Chỗ treo áo nằm ở tầng nào? — Ở tầng 3 (tầng ba / 3. Etage).",
         "Garderobe = tầng 3; `die Etage` f Dativ + `-en` → **In der dritten Etage.**"),
        (148, "das Café", 4, "rechts",
         "Theo sơ đồ: `das Café` ở **tầng 4 (vierte Etage), bên phải**. Wo liegt das Café?",
         ["In der vierten Etage links.", "In der vierten Etage rechts.", "In der dritten Etage rechts.", "In der zweiten Etage rechts."],
         "In der vierten Etage rechts.", "Quán cà phê nằm ở đâu? — Ở tầng 4 (tầng bốn / 4. Etage) bên phải.",
         "Café = tầng 4 + bên phải → **In der vierten Etage rechts.**"),
        (149, "der Ausgang", 0, "rechts",
         "Theo sơ đồ: `der Ausgang` ở **tầng trệt (Erdgeschoss), bên phải**. Wo ist der Ausgang?",
         ["Im Erdgeschoss links.", "In der ersten Etage rechts.", "Im Erdgeschoss rechts.", "In der ersten Etage links."],
         "Im Erdgeschoss rechts.", "Lối ra ở đâu? — Ở tầng trệt bên phải.",
         "Ausgang = tầng trệt + bên phải; `das Erdgeschoss` dùng `im` → **Im Erdgeschoss rechts.**"),
        (150, "die Bibliothek", 2, "links",
         "Theo sơ đồ: `die Bibliothek` ở **tầng 2 (zweite Etage), bên trái**. Wo liegt die Bibliothek?",
         ["In der zweiten Etage rechts.", "In der zweiten Etage links.", "In der dritten Etage links.", "In der ersten Etage links."],
         "In der zweiten Etage links.", "Thư viện nằm ở đâu? — Ở tầng 2 (tầng hai / 2. Etage) bên trái.",
         "Bibliothek = tầng 2 + bên trái → **In der zweiten Etage links.**"),
    ]
    for qn, room, fl, side, prompt, opts, ans, trans, exp in gebaeude_defs:
        exs.append(_ex(qn, "toa_nha_vi_tri", prompt, opts, ans, exp, {
            "room": room, "floor": fl, "side": side,
            "translation": trans, "audio_text": ans, "accepted_answers": [ans],
        }))

    return exs


def seed_lesson_15():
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
    lesson_title = "Bài 15: Ôn tập A1 — Akkusativ, Modalverben (können/müssen), Số đếm – Số thứ tự – Ngày tháng & Giới từ chỉ vị trí + Dativ"
    grammar_html = build_grammar_html()

    # Kiểm tra Bài 15 đã tồn tại chưa theo tiêu đề (tránh đụng Bài 1-14)
    cursor.execute(
        "SELECT id, title FROM lessons WHERE level_id = ? AND title LIKE '%Bài 15%' ORDER BY id LIMIT 1;",
        (a1_id,),
    )
    existing_b15 = cursor.fetchone()
    if existing_b15:
        lesson_id = existing_b15["id"]
        cursor.execute(
            "UPDATE lessons SET level_id = ?, title = ?, grammar_content = ? WHERE id = ?;",
            (a1_id, lesson_title, grammar_html, lesson_id),
        )
    else:
        cursor.execute("SELECT COALESCE(MAX(id), 28) + 1 AS next_id FROM lessons;")
        next_id_row = cursor.fetchone()
        lesson_id = max(29, int(next_id_row["next_id"]))
        cursor.execute(
            "INSERT INTO lessons (id, level_id, title, grammar_content) VALUES (?, ?, ?, ?);",
            (lesson_id, a1_id, lesson_title, grammar_html),
        )

    # Chỉ xóa dữ liệu của Bài 15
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
    seed_lesson_15()
