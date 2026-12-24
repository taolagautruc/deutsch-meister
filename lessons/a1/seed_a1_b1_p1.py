import json
import os
import sys

# Đảm bảo đường dẫn import hoạt động dù chạy từ thư mục con hay thư mục gốc
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from database import get_connection


def build_b1_p1_grammar_html():
    # 1. DANH SÁCH 30 CHỮ CÁI: 26 CHỮ LATINH + 4 KÝ TỰ ĐẶC BIỆT
    # Chuẩn hóa theo tài liệu: Chữ hoa/thường, phiên âm IPA, cách đọc tiếng Việt, từ phát âm TTS
    alphabet_data = [
        ("A a", "/aː/", "đọc như a", "A"),
        ("B b", "/beː/", "đọc như bê", "B"),
        ("C c", "/tseː/", "đọc như tsê", "C"),
        ("D d", "/deː/", "đọc như đê", "D"),
        ("E e", "/eː/", "đọc như ê", "E"),
        ("F f", "/ɛf/", "đọc như ép-ph (1 âm tiết)", "F"),
        ("G g", "/geː/", "đọc như ghê", "G"),
        ("H h", "/haː/", "đọc như ha", "H"),
        ("I i", "/iː/", "đọc như i", "I"),
        ("J j", "/jɔt/", "đọc như i-ót (nối âm nhanh) / dót (giọng Nam)", "J"),
        ("K k", "/kaː/", "đọc như ca", "K"),
        ("L l", "/ɛl/", "đọc như e-l (cong lưỡi chạm hàm trên, không đọc \"en\")", "L"),
        ("M m", "/ɛm/", "đọc như em-m (1 âm tiết)", "M"),
        ("N n", "/ɛn/", "đọc như en-n (1 âm tiết)", "N"),
        ("O o", "/oː/", "đọc như ô", "O"),
        ("P p", "/peː/", "đọc như pê", "P"),
        ("Q q", "/kuː/", "đọc như cu", "Q"),
        ("R r", "/ɛʁ/ ~ /ɛɐ̯/", "đọc như e-rờ (rung cuống họng) hoặc e-ơ", "R"),
        ("S s", "/ɛs/", "đọc như ét-x (1 âm tiết, xì hơi nhẹ)", "S"),
        ("T t", "/teː/", "đọc như thê bật hơi", "T"),
        ("U u", "/uː/", "đọc như u", "U"),
        ("V v", "/faʊ̯/", "đọc là phao (vào từ: ph; từ ngoại lai đọc v: Universität, Vase)", "V"),
        ("W w", "/veː/", "đọc là vê (vào từ: v)", "W"),
        ("X x", "/ɪks/", "đọc như ích-xờ", "X"),
        ("Y y", "/ˈʏpsilɔn/", "đọc như uýp-xi-lon", "Y"),
        ("Z z", "/tsɛt/", "đọc như tsét", "Z"),
        # 4 chữ cái đặc biệt (Umlaut & Eszett)
        ("Ä ä", "/ɛː/", "a-Umlaut (mở rộng miệng đọc e)", "Ä"),
        ("Ö ö", "/øː/", "o-Umlaut (tròn môi chữ ô đọc ê)", "Ö"),
        ("Ü ü", "/yː/", "u-Umlaut (giữ cố định môi tròn chữ u nhưng lưỡi phát âm chữ i, không trượt môi thành \"uy\")", "Ü"),
        ("ß", "/ɛsˈtsɛt/", "Eszett (đọc như x nhẹ /s/ vô thanh)", "Eszett")
    ]

    def _fmt_ipa_badge(ipa_str):
        if " ~ " in ipa_str:
            p1, p2 = ipa_str.split(" ~ ", 1)
            return (
                f'<div class="self-start inline-block max-w-full whitespace-normal break-words leading-tight '
                f'font-mono text-[10px] sm:text-[11px] tracking-tight font-bold text-amber-700 '
                f'bg-amber-50/80 px-1.5 py-0.5 rounded-md border border-amber-200/60">'
                f'<span class="whitespace-nowrap">{p1}</span> <span class="whitespace-nowrap">~ {p2}</span></div>'
            )
        return (
            f'<div class="self-start inline-block max-w-full whitespace-nowrap leading-tight '
            f'font-mono text-[10px] sm:text-[11px] tracking-tight font-bold text-amber-700 '
            f'bg-amber-50/80 px-1.5 py-0.5 rounded-md border border-amber-200/60">{ipa_str}</div>'
        )

    alpha_cards = "".join([
        f"""<div onclick="speakGerman('{tts}', 0.85)" class="cursor-pointer p-2.5 sm:p-3 rounded-2xl bg-slate-50/90 hover:bg-indigo-50/80 border border-slate-200/90 hover:border-indigo-400 hover:shadow-md transition-all duration-200 group flex flex-col justify-start gap-2 min-w-0">
            <div class="flex items-center justify-between gap-1">
                <span class="font-black text-base text-slate-900 group-hover:text-indigo-600 transition">{char}</span>
                <span class="w-6 h-6 rounded-lg bg-white group-hover:bg-indigo-600 text-indigo-600 group-hover:text-white flex items-center justify-center text-xs shadow-xs transition shrink-0">🔊</span>
            </div>
            {_fmt_ipa_badge(ipa)}
            <div class="text-[11px] text-slate-500 font-medium leading-snug">{vi}</div>
        </div>"""
        for char, ipa, vi, tts in alphabet_data
    ])

    # Giao diện lý thuyết không có link YouTube, mang thương hiệu DeutschMeister
    grammar_html = f"""
    <div class="space-y-6 text-slate-700 leading-relaxed">
        <!-- BANNER TỔNG QUAN BÀI HỌC DEUTSCHMEISTER (ĐÃ BỎ LINK YOUTUBE) -->
        <div class="p-6 rounded-3xl bg-gradient-to-r from-slate-900 via-indigo-950 to-slate-900 text-white shadow-xl border border-slate-800 relative overflow-hidden">
            <div class="relative z-10 space-y-3">
                <div class="flex items-center justify-between flex-wrap gap-2">
                    <span class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-indigo-500/20 border border-indigo-400/30 text-indigo-300 text-xs font-bold">
                        🇩🇪 DeutschMeister A1 • Bài Học Khởi Đầu (P1)
                    </span>
                    <span class="text-xs text-amber-400 font-semibold flex items-center gap-1.5">
                        ⏱️ Thời lượng ước tính: 45 phút • ⚡ 500+ EXP
                    </span>
                </div>
                <h3 class="text-xl sm:text-2xl font-black text-white tracking-tight">
                    Khám Phá Nền Tảng Tiếng Đức: Bảng Chữ Cái, Ghép Âm & Số Đếm (0 - 9999)
                </h3>
                <p class="text-slate-300 text-xs sm:text-sm leading-relaxed max-w-4xl">
                    <b>Mục tiêu bài học:</b> Nắm vững 26 chữ cái Latinh, 4 ký tự đặc biệt (Ä, Ö, Ü, ß), quy tắc ghép âm chuẩn bản xứ, mẫu câu chào hỏi - giới thiệu bản thân và hệ thống số đếm từ 0 đến 9999.
                </p>
                <div class="flex flex-wrap items-center gap-3 pt-2 text-xs">
                    <div class="flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-white/10 text-slate-200 border border-white/10">
                        <span class="text-emerald-400">✓</span> 30 Thẻ chữ cái tương tác & Audio
                    </div>
                    <div class="flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-white/10 text-slate-200 border border-white/10">
                        <span class="text-emerald-400">✓</span> 30 Thẻ từ vựng có mạo từ der/die/das
                    </div>
                    <div class="flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-white/10 text-slate-200 border border-white/10">
                        <span class="text-emerald-400">✓</span> 50 Câu bài tập kèm Random số đếm
                    </div>
                </div>
            </div>
        </div>

        <!-- PHẦN 1: BẢNG CHỮ CÁI CÓ PHIÊN ÂM & VOICE TỪNG CHỮ -->
        <div class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-4">
            <div class="flex flex-wrap items-center justify-between gap-3">
                <div>
                    <h4 class="text-base font-extrabold text-indigo-700 uppercase tracking-wide flex items-center gap-2">
                        <span>1. Bảng Chữ Cái Tiếng Đức (Das Alphabet) & 4 Ký Tự Đặc Biệt</span>
                    </h4>
                    <p class="text-xs text-slate-500 mt-1">💡 Bấm trực tiếp vào từng ô chữ cái để nghe phát âm chuẩn tiếng Đức kèm phiên âm quốc tế (IPA).</p>
                </div>
                <button onclick="speakGerman('A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z, Ä, Ö, Ü, Eszett', 0.85)" class="px-4 py-2 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white font-bold text-xs shadow-sm hover:shadow transition flex items-center gap-2">
                    <span>🔊</span> Đọc mẫu toàn bộ Bảng chữ cái
                </button>
            </div>

            <!-- Lưới 30 thẻ chữ cái tương tác -->
            <div class="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 lg:grid-cols-5 xl:grid-cols-6 gap-3">
                {alpha_cards}
            </div>

            <div class="grid grid-cols-1 sm:grid-cols-2 gap-4 text-xs pt-3">
                <div class="p-4 rounded-2xl bg-amber-50/70 border border-amber-200 space-y-1.5">
                    <p class="font-bold text-amber-900 text-sm flex items-center gap-1.5">
                        <span>✨</span> Khẩu hình 4 chữ cái đặc biệt (Umlaut & Eszett):
                    </p>
                    <p>• <b>Ä / ä /ɛː/</b>: <i>a-Umlaut</i> — hạ cằm mở rộng miệng đọc âm <b>e kéo dài</b> (<i>Qualität, Universität, Bär</i>)</p>
                    <p>• <b>Ö / ö /øː/</b>: <i>o-Umlaut</i> — giữ tròn môi chữ <b>ô</b> nhưng phát âm chữ <b>ê</b> (<i>mögen, hören</i>)</p>
                    <p>• <b>Ü / ü /yː/</b>: <i>u-Umlaut</i> — giữ cố định môi tròn chữ <b>u</b> nhưng lưỡi phát âm chữ <b>i</b> (không trượt môi thành "uy") (<i>müde, Tür, grün</i>)</p>
                    <p>• <b>ß /ɛsˈtsɛt/</b>: <i>Eszett</i> — đọc như âm <b>x nhẹ</b> (/s/ vô thanh), luôn đứng sau nguyên âm dài hoặc nguyên âm đôi (<i>heißen, groß, dreißig</i>)</p>
                </div>
                <div class="p-4 rounded-2xl bg-emerald-50/70 border border-emerald-200 space-y-2">
                    <p class="font-bold text-emerald-900 text-sm flex items-center gap-1.5">
                        <span>🏙️</span> Luyện đánh vần 4 thành phố Đức (Bấm để nghe):
                    </p>
                    <div class="space-y-1.5 font-mono text-emerald-950">
                        <div class="flex items-center justify-between bg-white/70 p-1.5 rounded-lg border border-emerald-200/60">
                            <span>1) <b>HAMBURG</b>: ha - a - em - be - u - er - ge</span>
                            <div class="flex gap-1">
                                <button onclick="speakGerman('Hamburg')" class="px-2 py-0.5 rounded bg-emerald-600 hover:bg-emerald-700 text-white text-[11px] font-bold">🔊 Từ</button>
                                <button onclick="speakGerman('H, A, M, B, U, R, G')" class="px-2 py-0.5 rounded bg-white hover:bg-emerald-50 text-emerald-700 border border-emerald-300 text-[11px]">🔤 Từng chữ</button>
                            </div>
                        </div>
                        <div class="flex items-center justify-between bg-white/70 p-1.5 rounded-lg border border-emerald-200/60">
                            <span>2) <b>FRANKFURT</b>: ef - er - a - en - ka - ef - u - er - te</span>
                            <div class="flex gap-1">
                                <button onclick="speakGerman('Frankfurt')" class="px-2 py-0.5 rounded bg-emerald-600 hover:bg-emerald-700 text-white text-[11px] font-bold">🔊 Từ</button>
                                <button onclick="speakGerman('F, R, A, N, K, F, U, R, T')" class="px-2 py-0.5 rounded bg-white hover:bg-emerald-50 text-emerald-700 border border-emerald-300 text-[11px]">🔤 Từng chữ</button>
                            </div>
                        </div>
                        <div class="flex items-center justify-between bg-white/70 p-1.5 rounded-lg border border-emerald-200/60">
                            <span>3) <b>BERLIN</b>: be - e - er - el - i - en</span>
                            <div class="flex gap-1">
                                <button onclick="speakGerman('Berlin')" class="px-2 py-0.5 rounded bg-emerald-600 hover:bg-emerald-700 text-white text-[11px] font-bold">🔊 Từ</button>
                                <button onclick="speakGerman('B, E, R, L, I, N')" class="px-2 py-0.5 rounded bg-white hover:bg-emerald-50 text-emerald-700 border border-emerald-300 text-[11px]">🔤 Từng chữ</button>
                            </div>
                        </div>
                        <div class="flex items-center justify-between bg-white/70 p-1.5 rounded-lg border border-emerald-200/60">
                            <span>4) <b>MÜNCHEN</b>: em - ü - en - ce (tsê) - ha - e - en</span>
                            <div class="flex gap-1">
                                <button onclick="speakGerman('München')" class="px-2 py-0.5 rounded bg-emerald-600 hover:bg-emerald-700 text-white text-[11px] font-bold">🔊 Từ</button>
                                <button onclick="speakGerman('M, Ü, N, C, H, E, N')" class="px-2 py-0.5 rounded bg-white hover:bg-emerald-50 text-emerald-700 border border-emerald-300 text-[11px]">🔤 Từng chữ</button>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <!-- PHẦN 2: QUY TẮC ĐÁNH VẦN & PHÁT ÂM -->
        <div class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-3">
            <h4 class="text-base font-extrabold text-indigo-700 uppercase tracking-wide">2. Quy Tắc Đánh Vần Nguyên Âm Ghép & Phụ Âm</h4>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs sm:text-sm">
                <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 space-y-2">
                    <p class="font-extrabold text-slate-900 text-sm">🅰️ Nguyên âm đôi & Tổ hợp có -r:</p>
                    <p>• <b>ei [aɪ̯]</b> → đọc là <b>ai</b>: <button onclick="speakGerman('mein, dein, eins, zwei, drei')" class="text-indigo-600 font-bold underline hover:text-indigo-800">🔊 mein, dein, eins, zwei, drei</button></p>
                    <p>• <b>ie [iː]</b> → đọc là <b>i kéo dài</b> (tuyệt đối không đọc "đai"): <button onclick="speakGerman('die, Sie, wie, sieben')" class="text-indigo-600 font-bold underline hover:text-indigo-800">🔊 die, Sie, wie, sieben</button></p>
                    <p>• <b>eu / äu [ɔʏ̯]</b> → đọc là <b>oi</b>: <button onclick="speakGerman('Deutsch, Verkäufer, neun')" class="text-indigo-600 font-bold underline hover:text-indigo-800">🔊 Deutsch, Verkäufer, neun</button></p>
                    <p>• <b>ir</b> (i-ơ ngắn [ɪɐ̯]): <button onclick="speakGerman('Kirche, Birne, Schirm')" class="text-indigo-600 font-bold underline hover:text-indigo-800">🔊 Kirche, Birne, Schirm</button> | <b>ir / ier</b> (i-ơ dài [iːɐ̯]): <button onclick="speakGerman('mir, dir, wir, vier, hier, das Bier, das Tier')" class="text-indigo-600 font-bold underline hover:text-indigo-800">🔊 mir, dir, wir, vier, hier, Bier, Tier</button></p>
                    <p>• <b>ur</b> (u-ơ): <button onclick="speakGerman('Kurs, Burg')" class="text-indigo-600 font-bold underline hover:text-indigo-800">🔊 Kurs, Burg</button> | <b>ür</b> (ü-ơ dài [yːɐ̯], giữ môi tròn, không trượt thành "uy"): <button onclick="speakGerman('die Tür, für')" class="text-indigo-600 font-bold underline hover:text-indigo-800">🔊 Tür, für</button></p>
                    <p>• <b>or</b> (o-ơ ngắn [ɔɐ̯]): <button onclick="speakGerman('sorgen, Wort, Norden')" class="text-indigo-600 font-bold underline hover:text-indigo-800">🔊 sorgen, Wort, Norden</button> | <b>or / ohr</b> (ô-ơ dài [oːɐ̯]): <button onclick="speakGerman('Tor, Ohr, vor')" class="text-indigo-600 font-bold underline hover:text-indigo-800">🔊 Tor, Ohr, vor</button></p>
                    <p>• <b>er</b> (cuối từ không nhấn trọng âm → đọc là ơ ngắn [ɐ]): <button onclick="speakGerman('Vater, Mutter, oder, Verkäufer')" class="text-indigo-600 font-bold underline hover:text-indigo-800">🔊 Vater, Mutter, oder, Verkäufer</button> | <b>er</b> (nhấn trọng âm → đọc là ê-ơ [eːɐ̯]): <button onclick="speakGerman('der, wer, woher')" class="text-indigo-600 font-bold underline hover:text-indigo-800">🔊 der, wer, woher</button></p>
                </div>
                <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 space-y-2">
                    <p class="font-extrabold text-slate-900 text-sm">🅱️ Phụ âm & Tổ hợp phụ âm đặc trưng:</p>
                    <p>• <b>s [z]</b> (đứng đầu từ hoặc đầu âm tiết trước nguyên âm) → đọc như âm <b>z</b> tiếng Anh (hoặc d giọng Bắc): <button onclick="speakGerman('Sie, sorgen, sieben')" class="text-indigo-600 font-bold underline hover:text-indigo-800">🔊 Sie, sorgen, sieben</button></p>
                    <p>• <b>v [f]</b> → đọc như <b>ph</b>: <button onclick="speakGerman('der Vater, vier')" class="text-indigo-600 font-bold underline hover:text-indigo-800">🔊 Vater, vier</button> <span class="text-slate-500">(Lưu ý: trong từ ngoại lai, <b>v</b> đọc là [v], ví dụ: Universität, Vase)</span> | <b>w [v]</b> → đọc như <b>v</b>: <button onclick="speakGerman('was, wer')" class="text-indigo-600 font-bold underline hover:text-indigo-800">🔊 was, wer</button></p>
                    <p>• <b>z [ts]</b> → siết hai hàm răng đọc <b>ts</b>: <button onclick="speakGerman('der Zahn, der Zoo, zehn, zwei')" class="text-indigo-600 font-bold underline hover:text-indigo-800">🔊 Zahn, Zoo, zehn, zwei</button></p>
                    <p>• <b>ch</b>: sau <b>a, o, u, au</b> đọc là <b>[x]</b> như <b>kh</b> (<button onclick="speakGerman('auch, der Koch, die Nacht')" class="text-indigo-600 font-bold underline hover:text-indigo-800">🔊 auch, Koch, Nacht</button>); còn lại đọc là <b>[ç]</b> như <b>ch nhẹ</b> xì hơi qua vòm miệng (<button onclick="speakGerman('ich, mich, dich, die Küche')" class="text-indigo-600 font-bold underline hover:text-indigo-800">🔊 ich, mich, dich, Küche</button>) <span class="text-slate-500">(Ngoại lệ: tổ hợp <b>chs</b> đọc là [ks], ví dụ: <button onclick="speakGerman('sechs')" class="text-indigo-600 font-bold underline hover:text-indigo-800">🔊 sechs</button>)</span></p>
                    <p>• <b>sch [ʃ]</b> (chu môi s nặng): <button onclick="speakGerman('die Schule, die Schuhe')" class="text-indigo-600 font-bold underline hover:text-indigo-800">🔊 Schule, Schuhe</button></p>
                    <p>• <b>sp [ʃp] / st [ʃt]</b> (đầu từ/âm tiết) → đọc s như <b>sch</b> (s nặng): <button onclick="speakGerman('der Sport, das Spiel, die Stadt, der Stuhl')" class="text-indigo-600 font-bold underline hover:text-indigo-800">🔊 Sport, Spiel, Stadt, Stuhl</button></p>
                    <p>• <b>tsch [tʃ]</b> (ch nặng): <button onclick="speakGerman('Tschüss, Deutsch')" class="text-indigo-600 font-bold underline hover:text-indigo-800">🔊 Tschüss, Deutsch</button></p>
                </div>
            </div>
        </div>

        <!-- PHẦN 3 & 4: CHÀO HỎI & GIỚI THIỆU -->
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-2 text-xs sm:text-sm">
                <h4 class="text-base font-extrabold text-indigo-700 uppercase tracking-wide">3. Chào Hỏi & Tạm Biệt</h4>
                <p>• <b>Hallo!</b>: Xin chào (thông dụng/phổ biến) | <b>Hi! / Grüß dich! / Hallöchen!</b>: Chào thân mật (bạn bè)</p>
                <p>• <b>Guten Morgen</b>: Chào buổi sáng | <b>Guten Tag</b>: Chào buổi trưa/chiều</p>
                <p>• <b>Guten Abend</b>: Chào buổi tối | <b>Gute Nacht</b>: Chúc ngủ ngon</p>
                <p>• <b>Tschüss!</b> [tʃʏs]: Tạm biệt (thân mật) | <b>Auf Wiedersehen!</b>: Hẹn gặp lại (trang trọng)</p>
                <p>• <b>Bis dann / Bis morgen / Bis später</b>: Hẹn gặp sau / Hẹn ngày mai / Hẹn lát gặp</p>
            </div>
            <div class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-2 text-xs sm:text-sm">
                <h4 class="text-base font-extrabold text-indigo-700 uppercase tracking-wide">4. Mẫu Câu Giới Thiệu Bản Thân (5 Mẫu Cơ Bản) <span class="text-xs font-normal text-slate-500 normal-case">(sử dụng đại từ "Sie" - ngài/bạn lịch sự)</span></h4>
                <p>1) <b>Wer sind Sie?</b> (Ngài là ai?) → <i>Ich bin Anna.</i> (Tôi là Anna.)</p>
                <p>2) <b>Wie ist Ihr Name?</b> (Tên của Ngài là gì?) → <i>Mein Name ist Anna.</i> (Tên tôi là Anna.)</p>
                <p>3) <b>Wie heißen Sie?</b> (Ngài tên là gì?) → <i>Ich heiße Anna.</i> (Tôi tên là Anna.)</p>
                <p>4) <b>Woher kommen Sie?</b> (Ngài đến từ đâu?) → <i>Ich komme <b>aus</b> Vietnam.</i> (Tôi đến từ Việt Nam.)</p>
                <p>5) <b>Wo wohnen Sie?</b> (Ngài sống ở đâu?) → <i>Ich wohne <b>in</b> Hai Phong.</i> (Tôi sống ở Hải Phòng.)</p>
            </div>
        </div>

        <!-- PHẦN 5: HỆ THỐNG SỐ ĐẾM (0 – 9999) -->
        <div class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-3 text-xs sm:text-sm">
            <h4 class="text-base font-extrabold text-indigo-700 uppercase tracking-wide">5. Hệ Thống Số Đếm (0 – 9999)</h4>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-3">
                <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200">
                    <p class="font-bold text-slate-900 mb-1">Số 0 – 12:</p>
                    <p>0: <b>null</b> | 1: <b>eins</b> | 2: <b>zwei</b> | 3: <b>drei</b> | 4: <b>vier</b> | 5: <b>fünf</b> | 6: <b>sechs</b> | 7: <b>sieben</b> | 8: <b>acht</b> | 9: <b>neun</b> | 10: <b>zehn</b> | 11: <b>elf</b> | 12: <b>zwölf</b></p>
                </div>
                <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200">
                    <p class="font-bold text-slate-900 mb-1">Số 13 – 19 (Đơn vị + zehn):</p>
                    <p>13: <b>dreizehn</b> | 14: <b>vierzehn</b> | 15: <b>fünfzehn</b> | <span class="text-red-600 font-bold">16: sechzehn (bỏ s)</span> | <span class="text-red-600 font-bold">17: siebzehn (bỏ en)</span> | 18: <b>achtzehn</b> | 19: <b>neunzehn</b></p>
                </div>
                <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200">
                    <p class="font-bold text-slate-900 mb-1">Số tròn chục, trăm, nghìn:</p>
                    <p><span class="text-red-600 font-bold">20: zwanzig (đổi gốc)</span> | <span class="text-red-600 font-bold">30: dreißig (ß)</span> | 40: <b>vierzig</b> | 50: <b>fünfzig</b> | <span class="text-red-600 font-bold">60: sechzig (bỏ s)</span> | <span class="text-red-600 font-bold">70: siebzig (bỏ en)</span> | 80: <b>achtzig</b> | 90: <b>neunzig</b> | 100: <b>(ein)hundert</b> | 1000: <b>(ein)tausend</b></p>
                </div>
            </div>
            <div class="p-4 rounded-2xl bg-indigo-50/70 border border-indigo-200 space-y-1.5">
                <p class="font-extrabold text-indigo-950">🔢 Quy tắc ghép số (Viết liền một từ duy nhất):</p>
                <p>• <b>21–99</b>: <b>[Đơn vị] + und + [Chục]</b> (Số 1 bỏ <i>s</i> thành <b>ein</b>: 21 = <i>einundzwanzig</i>, 34 = <i>vierunddreißig</i>).</p>
                <p>• <b>100–9999</b>: <b>[Nghìn] + [Trăm] + [2 số cuối]</b> (Thường bỏ <i>und</i> sau hundert/tausend: 101 = <i>einhunderteins</i>, 707 = <i>siebenhundertsieben</i>, 912 = <i>neunhundertzwölf</i>, 2026 = <i>zweitausendsechsundzwanzig</i>).</p>
            </div>
        </div>
    </div>
    """
    return grammar_html


def seed_lesson_1_part_1():
    conn = get_connection()
    cursor = conn.cursor()

    # Đảm bảo bảng exercises có cột extra_data
    cursor.execute("PRAGMA table_info(exercises);")
    columns = [col["name"] for col in cursor.fetchall()]
    if "extra_data" not in columns:
        cursor.execute("ALTER TABLE exercises ADD COLUMN extra_data TEXT;")

    cursor.execute("SELECT id FROM levels WHERE code = 'A1';")
    level_a1 = cursor.fetchone()
    if not level_a1:
        print("❌ Hãy chạy database.py trước!")
        return
    a1_id = level_a1["id"]

    # Xóa từ vựng và bài tập cũ của Bài 1 (P1) để nạp lại sạch sẽ, giữ nguyên bản ghi lessons (tránh mất liên kết tiến độ)
    cursor.execute("SELECT id FROM lessons WHERE level_id = ? AND title LIKE 'Bài 1 (P1)%';", (a1_id,))
    existing_lesson = cursor.fetchone()
    fixed_lesson_id = existing_lesson["id"] if existing_lesson else None
    if fixed_lesson_id:
        cursor.execute("DELETE FROM vocabularies WHERE lesson_id = ?;", (fixed_lesson_id,))
        cursor.execute("DELETE FROM exercises WHERE lesson_id = ?;", (fixed_lesson_id,))

    lesson_title = 'Bài 1 (P1): "Làm Quen Với Tiếng Đức, Bảng Chữ Cái và Đếm Số"'
    grammar_html = build_b1_p1_grammar_html()

    if fixed_lesson_id:
        cursor.execute(
            "UPDATE lessons SET level_id = ?, title = ?, grammar_content = ? WHERE id = ?;",
            (a1_id, lesson_title, grammar_html, fixed_lesson_id),
        )
        lesson_id = fixed_lesson_id
    else:
        cursor.execute("INSERT INTO lessons (level_id, title, grammar_content) VALUES (?, ?, ?);", (a1_id, lesson_title, grammar_html))
        lesson_id = cursor.lastrowid

    # 2. 30 THẺ TỪ VỰNG (Chuẩn mạo từ der/die/das và câu ví dụ)
    vocabs = [
        (lesson_id, "Verkäufer", "der", "Người bán hàng (nam) (Pl: die Verkäufer)", "Der Verkäufer ist freundlich. (Người bán hàng thân thiện.)"),
        (lesson_id, "Kurs", "der", "Khóa học (Pl: die Kurse)", "Der Kurs beginnt heute. (Khóa học bắt đầu hôm nay.)"),
        (lesson_id, "Stuhl", "der", "Cái ghế (Pl: die Stühle)", "Der Stuhl ist neu. (Cái ghế mới.)"),
        (lesson_id, "Vater", "der", "Người cha / Bố (Pl: die Väter)", "Mein Vater wohnt in Berlin. (Bố tôi sống ở Berlin.)"),
        (lesson_id, "Zahn", "der", "Cái răng (Pl: die Zähne)", "Der Zahn ist weiß. (Cái răng màu trắng.)"),
        (lesson_id, "Zoo", "der", "Sở thú (Pl: die Zoos)", "Wir gehen in den Zoo. (Chúng tôi đi sở thú.)"),
        (lesson_id, "Koch", "der", "Đầu bếp (nam) (Pl: die Köche)", "Der Koch kocht sehr gut. (Người đầu bếp nấu ăn rất ngon.)"),
        (lesson_id, "Sport", "der", "Thể thao (Pl: kein Plural; ghi chú: die Sportarten = các môn thể thao)", "Sport ist gesund. (Thể thao tốt cho sức khỏe.)"),
        (lesson_id, "Tag", "der", "Ngày / Ban ngày (Pl: die Tage)", "Guten Tag! Wie geht es Ihnen? (Xin chào! Ngài có khỏe không?)"),
        (lesson_id, "Morgen", "der", "Buổi sáng (Pl: die Morgen)", "Guten Morgen! (Chào buổi sáng!)"),
        (lesson_id, "Abend", "der", "Buổi tối (Pl: die Abende)", "Guten Abend! (Chào buổi tối!)"),
        (lesson_id, "Name", "der", "Tên (Pl: die Namen)", "Mein Name ist Anna. (Tên của tôi là Anna.)"),
        (lesson_id, "Qualität", "die", "Chất lượng (Pl: die Qualitäten)", "Die Qualität ist sehr gut. (Chất lượng rất tốt.)"),
        (lesson_id, "Universität", "die", "Trường đại học (Pl: die Universitäten)", "Die Universität ist in Berlin. (Trường đại học ở Berlin.)"),
        (lesson_id, "Küche", "die", "Nhà bếp (Pl: die Küchen)", "Die Küche ist sauber. (Nhà bếp sạch sẽ.)"),
        (lesson_id, "Burg", "die", "Pháo đài / Thành cổ (Pl: die Burgen)", "Die Burg in Nürnberg ist sehr alt. (Thành cổ ở Nürnberg rất cổ kính.)"),
        (lesson_id, "Tür", "die", "Cánh cửa (Pl: die Türen)", "Die Tür ist offen. (Cánh cửa đang mở.)"),
        (lesson_id, "Ruhe", "die", "Sự yên tĩnh (Pl: kein Plural)", "Ruhe, bitte! (Xin hãy giữ yên lặng!)"),
        (lesson_id, "Schule", "die", "Trường học (Pl: die Schulen)", "Die Schule ist groß. (Trường học lớn.)"),
        (lesson_id, "Stadt", "die", "Thành phố (Pl: die Städte)", "Berlin ist eine schöne Stadt. (Berlin là một thành phố đẹp.)"),
        (lesson_id, "Nacht", "die", "Ban đêm (Pl: die Nächte)", "Gute Nacht! (Chúc ngủ ngon!)"),
        (lesson_id, "Bier", "das", "Bia (Pl: die Biere)", "Das Bier aus Deutschland ist gut. (Bia từ nước Đức ngon.)"),
        (lesson_id, "Tier", "das", "Con vật / Động vật (Pl: die Tiere)", "Das Tier ist im Zoo. (Con vật ở trong sở thú.)"),
        (lesson_id, "Tor", "das", "Cái cổng / Khung thành (Pl: die Tore)", "Das Brandenburger Tor ist in Berlin. (Cổng Brandenburg ở Berlin.)"),
        (lesson_id, "Rad", "das", "Bánh xe / Xe đạp (Pl: die Räder)", "Ich fahre mit dem Rad. (Tôi đi bằng xe đạp.)"),
        (lesson_id, "Spiel", "das", "Trò chơi / Trận đấu (Pl: die Spiele)", "Das Spiel ist super. (Trận đấu rất tuyệt vời.)"),
        (lesson_id, "Wort", "das", "Từ (đơn vị ngôn ngữ) / Lời nói (Pl: die Wörter (các từ riêng lẻ) hoặc die Worte (lời nói, phát ngôn))", "Das Wort ist neu. (Từ này mới.)"),
        (lesson_id, "Land", "das", "Đất nước / Quốc gia (Pl: die Länder)", "Vietnam ist ein schönes Land. (Việt Nam là một đất nước đẹp.)"),
        (lesson_id, "Haus", "das", "Ngôi nhà (Pl: die Häuser)", "Das Haus ist groß. (Ngôi nhà lớn.)"),
        (lesson_id, "Buch", "das", "Quyển sách (Pl: die Bücher)", "Das Buch ist gut. (Quyển sách rất hay.)")
    ]
    cursor.executemany("INSERT INTO vocabularies (lesson_id, german_word, article, vietnamese_meaning, example_sentence) VALUES (?, ?, ?, ?, ?);", vocabs)

    # 3. ĐỦ 50 BÀI TẬP PHÂN BỔ ĐÚNG THEO ĐẶC TẢ:
    # 10 trắc nghiệm + 8 điền khuyết + 8 dịch + 7 nghe + 5 sắp xếp + 4 đọc + 8 viết = 50 câu!
    passage_text = (
        "Hội thoại tại quầy lễ tân trung tâm tiếng Đức:\n"
        "- Rezeption: Guten Morgen! Wie heißen Sie?\n"
        "- Frau Nguyen: Guten Morgen! Ich heiße Lan Nguyen.\n"
        "- Rezeption: Woher kommen Sie, Frau Nguyen?\n"
        "- Frau Nguyen: Ich komme aus Vietnam.\n"
        "- Rezeption: Und wo wohnen Sie?\n"
        "- Frau Nguyen: Ich wohne in Hai Phong. Meine Hausnummer ist vierunddreißig."
    )
    passage_translation_vi = (
        "Hội thoại tại quầy lễ tân trung tâm tiếng Đức:\n"
        "- Lễ tân: Chào buổi sáng! Chị tên là gì ạ?\n"
        "- Chị Nguyễn: Chào buổi sáng! Tôi tên là Lan Nguyen.\n"
        "- Lễ tân: Chị đến từ đâu ạ, chị Nguyễn?\n"
        "- Chị Nguyễn: Tôi đến từ Việt Nam.\n"
        "- Lễ tân: Và chị đang sống ở đâu ạ?\n"
        "- Chị Nguyễn: Tôi sống ở Hải Phòng. Số nhà của tôi là 34."
    )

    EXERCISE_TRANSLATIONS = {
    "1": "Phiên âm chữ J trong bảng chữ cái tiếng Đức: /jɔt/ (đọc nối âm i-ót / dót).",
    "2": "Tên hai chữ cái V và W trong bảng chữ cái: V đọc là /faʊ̯/ và W đọc là /veː/.",
    "3": "Phát âm tổ hợp nguyên âm 'ie': đọc là âm 'i' kéo dài (/diː/, /ziː/).",
    "4": "Phát âm tổ hợp nguyên âm 'eu' và 'äu': đọc là âm 'oi' (/ɔʏ̯/).",
    "5": "Phát âm tổ hợp 'ch' sau a, o, u, au: đọc như âm 'kh' ở cuống họng (/x/).",
    "6": "Phát âm 'sp' và 'st' ở đầu từ: chữ 's' đọc như âm 'sch' nặng (/ʃ/).",
    "7": "Chào hỏi lịch sự khi mới gặp: Xin chào! (Guten Tag!).",
    "8": "Cách viết số 16 và 17: sechzehn (16) và siebzehn (17).",
    "9": "Cách viết các số tròn chục: dreißig (30), sechzig (60), siebzig (70).",
    "10": "Số 48: achtundvierzig.",
    "11": "Ngài là ai? -> Tôi là Anna. (Wer sind Sie? -> Ich bin Anna.)",
    "12": "Ngài tên là gì? -> Tôi tên là Anna. (Wie heißen Sie? -> Ich heiße Anna.)",
    "13": "Tên của Ngài là gì? -> Tên của tôi là Anna. (Wie ist Ihr Name? -> Mein Name ist Anna.)",
    "14": "Ngài đến từ đâu? -> Tôi đến từ Việt Nam. (Woher kommen Sie? -> Ich komme aus Vietnam.)",
    "15": "Ngài sống ở đâu? -> Tôi sống ở Hải Phòng. (Wo wohnen Sie? -> Ich wohne in Hai Phong.)",
    "16": "Chào buổi sáng! (Guten Morgen!)",
    "17": "Chúc ngủ ngon! (Gute Nacht!)",
    "18": "Số ba mươi tư (34): vierunddreißig.",
    "19": "Chào buổi sáng! (Guten Morgen!)",
    "20": "Hẹn gặp lại! (Auf Wiedersehen!)",
    "21": "Tôi đến từ Việt Nam. (Ich komme aus Vietnam.)",
    "22": "Ngài sống ở đâu? (hoặc: Bạn sống ở đâu?) (Wo wohnen Sie?)",
    "23": "Số 42: zweiundvierzig.",
    "24": "Chúc ngủ ngon! Hẹn gặp lại ngày mai! (Gute Nacht! Bis morgen!)",
    "25": "Số 238: zweihundertachtunddreißig.",
    "26": "Số 1234: eintausendzweihundertvierunddreißig.",
    "27": "Trường đại học (die Universität).",
    "28": "Tạm biệt! (Tschüss!)",
    "29": "Ngài đến từ đâu? (Woher kommen Sie?)",
    "30": "Tên tôi là Anna. (Mein Name ist Anna.)",
    "31": "Số 67: siebenundsechzig.",
    "32": "Số 357: dreihundertsiebenundfünfzig.",
    "33": "Số 4217: viertausendzweihundertsiebzehn.",
    "34": "Người bán hàng thân thiện. (Der Verkäufer ist freundlich.)",
    "35": "Ngài đến từ đâu? (Woher kommen Sie?)",
    "36": "Xin chào! Tôi tên là Anna. Tôi đến từ Việt Nam. Tôi sống ở Hải Phòng. (Guten Tag! Ich heiße Anna. Ich komme aus Vietnam. Ich wohne in Hai Phong.)",
    "37": "Hẹn gặp lại! Tạm biệt! Hẹn gặp lại ngày mai! (Auf Wiedersehen! Tschüss! Bis morgen!)",
    "38": "Số hai mươi mốt (21): einundzwanzig.",
    "39": passage_translation_vi,
    "40": passage_translation_vi,
    "41": passage_translation_vi,
    "42": passage_translation_vi,
    "43": "Số 16: sechzehn.",
    "44": "Số 30: dreißig.",
    "45": "Ngài tên là gì? Ngài sống ở đâu? (Wie heißen Sie? Wo wohnen Sie?)",
    "46": "Số 83 (dreiundachtzig) và số 92 (zweiundneunzig).",
    "47": "Số 677: sechshundertsiebenundsiebzig.",
    "48": "Số 912: neunhundertzwölf.",
    "49": "Số 2546: zweitausendfünfhundertsechsundvierzig.",
    "50": "Chào buổi sáng! Tôi tên là Minh. Tôi sống ở Berlin. (Guten Morgen! Ich heiße Minh. Ich wohne in Berlin.)"
}

    exercises = [
        # =========================================================================
        # DẠNG 1: TRẮC NGHIỆM (trac_nghiem) - ĐÚNG 10 CÂU (Câu 1 - 10)
        # =========================================================================
        (
            lesson_id, "trac_nghiem",
            "Câu 1: Trong bảng chữ cái tiếng Đức, chữ cái 'J' có phiên âm và cách đọc tên là gì?",
            json.dumps(["/jɔt/ - đọc là i-ót / dót", "/ja/ - đọc là gia", "/dʒeɪ/ - đọc là dây", "/ji/ - đọc là gi"]),
            "/jɔt/ - đọc là i-ót / dót",
            "Chữ `J` trong bảng chữ cái tiếng Đức được đọc tên là `/jɔt/` (đọc nối âm nhanh là i-ót, hoặc dót theo giọng Nam).",
            15, None
        ),
        (
            lesson_id, "trac_nghiem",
            "Câu 2: Hai chữ cái 'V' và 'W' có tên gọi trong bảng chữ cái lần lượt là:",
            json.dumps(["V /faʊ̯/ và W /veː/", "V /veː/ và W /faʊ̯/", "V /vi/ và W /weː/", "V /va/ và W /wa/"]),
            "V /faʊ̯/ và W /veː/",
            "Chữ `V` tên là `/faʊ̯/` (vào từ phát âm như `ph`/`f`; riêng từ ngoại lai như `Universität` đọc là `v`); chữ `W` tên là `/veː/` (vào từ phát âm như `v`).",
            15, None
        ),
        (
            lesson_id, "trac_nghiem",
            "Câu 3: Mạo từ 'die' (giống cái) và đại từ 'Sie' (Ngài) chứa tổ hợp nguyên âm 'ie' được phát âm chuẩn là:",
            json.dumps(["Âm 'i' kéo dài /diː/ và /ziː/", "Âm 'ai' /daɪ̯/ như tiếng Anh", "Âm 'ê' /deː/", "Âm 'i-ơ' /diːɐ̯/"]),
            "Âm 'i' kéo dài /diː/ và /ziː/",
            "Trong tiếng Đức, tổ hợp nguyên âm `ie` luôn đọc là âm 'i kéo dài' (`/diː/`, `/ziː/`), tuyệt đối không đọc là 'đai' như tiếng Anh.",
            15, None
        ),
        (
            lesson_id, "trac_nghiem",
            "Câu 4: Tổ hợp nguyên âm 'eu' và 'äu' (trong 'Deutsch', 'neun', 'Verkäufer') phát âm là:",
            json.dumps(["Âm 'oi' /ɔʏ̯/", "Âm 'ai' /aɪ̯/", "Âm 'êu'", "Âm 'au'"]),
            "Âm 'oi' /ɔʏ̯/",
            "Cả `eu` và `äu` đều phát âm là 'oi' `/ɔʏ̯/`.",
            15, None
        ),
        (
            lesson_id, "trac_nghiem",
            "Câu 5: Khi tổ hợp 'ch' đứng sau các nguyên âm a, o, u, au (ví dụ: 'auch', 'Koch', 'Buch'), ta phát âm như thế nào?",
            json.dumps(["Đọc như âm 'kh' ở cuống họng /x/", "Đọc như âm 'ch' nhẹ /ç/ (như ich, mich)", "Đọc như âm 'k'", "Đọc như âm 'sch'"]),
            "Đọc như âm 'kh' ở cuống họng /x/",
            "Sau `a`, `o`, `u`, `au` thì `ch` đọc như 'kh' `/x/` (`auch`, `Koch`, `acht`); trong các trường hợp còn lại (sau các nguyên âm khác và phụ âm như `l`, `n`, `r`) đọc nhẹ `/ç/` (`ich`, `mich`, `dich`).",
            15, None
        ),
        (
            lesson_id, "trac_nghiem",
            "Câu 6: Khi đứng ở đầu từ, hai tổ hợp 'sp' (Sport, Spiel) và 'st' (Stadt, Stuhl) được phát âm thế nào?",
            json.dumps(["Chữ 's' được đọc tròn môi như 'sch' (/ʃ/)", "Chữ 's' được đọc nhẹ bình thường (/s/)", "Chữ 's' bị câm không phát âm", "Chữ 's' được đọc như chữ 'z' (/z/)"]),
            "Chữ 's' được đọc tròn môi như 'sch' (/ʃ/)",
            "Quy tắc phát âm: `sp` và `st` ở đầu từ luôn đọc chữ `s` thành âm `sch` nặng (`Sport`, `Spiel`, `Stadt`, `Stuhl`).",
            15, None
        ),
        (
            lesson_id, "trac_nghiem",
            "Câu 7: Khi mới gặp một người lạ hoặc cần chào hỏi lịch sự, bạn nên dùng câu nào?",
            json.dumps(["Guten Tag!", "Hi!", "Hallöchen!", "Grüß dich!"]),
            "Guten Tag!",
            "`Guten Tag` là lời chào lịch sự với người lạ. `Hallo` trung tính, hơi thân mật. `Hi`, `Hallöchen`, `Grüß dich` thân mật, dùng với bạn bè, người quen.",
            15, None
        ),
        (
            lesson_id, "trac_nghiem",
            "Câu 8: Đâu là cách viết ĐÚNG của hai số 16 và 17 trong tiếng Đức?",
            json.dumps(["sechzehn và siebzehn", "sechszehn và siebenzehn", "sechzig và siebzig", "sechszig và siebzehn"]),
            "sechzehn và siebzehn",
            "Số 16 (`sechzehn`) lược bỏ chữ `s` ở `sechs`; số 17 (`siebzehn`) lược bỏ đuôi `en` ở `sieben`.",
            20, None
        ),
        (
            lesson_id, "trac_nghiem",
            "Câu 9: Đâu là cách viết ĐÚNG của bộ 3 số tròn chục 30, 60 và 70?",
            json.dumps(["dreißig, sechzig, siebzig", "dreizig, sechszig, siebenzig", "dreißig, sechszig, siebzig", "dreizig, sechzig, siebzig"]),
            "dreißig, sechzig, siebzig",
            "30 dùng chữ `ß` (`dreißig`), 60 bỏ `s` (`sechzig`), 70 bỏ `en` (`siebzig`).",
            20, None
        ),
        (
            lesson_id, "trac_nghiem",
            "Câu 10: Cách viết tiếng Đức chính xác của số 48 là gì?",
            json.dumps(["achtundvierzig", "vierundachtzig", "achtzigundvier", "achtvierzig"]),
            "achtundvierzig",
            "Hàng đơn vị đọc trước + `und` + hàng chục: `acht` (8) + `und` + `vierzig` (40) = `achtundvierzig`.",
            20,
            json.dumps({"dynamic_number": True, "dynamic_mode": "mcq_num_to_de", "min": 21, "max": 99})
        ),

        # =========================================================================
        # DẠNG 2: ĐIỀN KHUYẾT (dien_khuyet) - ĐÚNG 8 CÂU (Câu 11 - 18)
        # =========================================================================
        (
            lesson_id, "dien_khuyet",
            "Câu 11: Điền từ để hỏi còn thiếu: '___ sind Sie? -> Ich bin Anna.' (Ngài là ai?)",
            None, "Wer", "`Wer sind Sie?` = Ngài là ai? Trong giao tiếp nên hỏi `Wie heißen Sie?`, vì `Wer sind Sie?` dễ nghe cộc.", 15, None
        ),
        (
            lesson_id, "dien_khuyet",
            "Câu 12: Điền động từ còn thiếu (chú ý chữ ß): 'Wie ___ Sie? -> Ich heiße Anna.'",
            None, "heißen", "`Wie heißen Sie?` = Ngài tên là gì?", 15, None
        ),
        (
            lesson_id, "dien_khuyet",
            "Câu 13: Điền mạo từ sở hữu (chú ý viết hoa lịch sự): 'Wie ist ___ Name? -> Mein Name ist Anna.'",
            None, "Ihr", "`Wie ist Ihr Name?` = Tên của Ngài là gì? (Chú ý viết hoa chữ `I` trong `Ihr` để chỉ lịch sự 'của Ngài'; viết thường `ihr` nghĩa là 'của cô ấy / của họ').", 15,
            json.dumps({
                "strict_case": True,
                "case_note": "Trong tiếng Đức, 'Ihr' (viết hoa) = của Ngài, còn 'ihr' (viết thường) = của cô ấy / của họ. Hãy viết hoa chữ cái đầu: Ihr."
            }, ensure_ascii=False)
        ),
        (
            lesson_id, "dien_khuyet",
            "Câu 14: Điền giới từ chỉ quê hương/xuất xứ: 'Woher kommen Sie? -> Ich komme ___ Vietnam.'",
            None, "aus", "Khi nói mình đến từ nước hoặc thành phố nào, dùng `kommen aus`.", 15, None
        ),
        (
            lesson_id, "dien_khuyet",
            "Câu 15: Điền giới từ chỉ nơi cư trú: 'Wo wohnen Sie? -> Ich wohne ___ Hai Phong.'",
            None, "in", "Khi nói sống ở thành phố hoặc đất nước nào, dùng `wohnen in`.", 15, None
        ),
        (
            lesson_id, "dien_khuyet",
            "Câu 16: Điền từ còn thiếu vào lời chào buổi sáng: 'Guten ___!'",
            None, "Morgen", "`Guten Morgen!` = Chào buổi sáng! (Lưu ý: danh từ `Morgen` viết hoa = buổi sáng, còn `morgen` viết thường = ngày mai).", 15, None
        ),
        (
            lesson_id, "dien_khuyet",
            "Câu 17: Điền từ còn thiếu để tạo câu chúc ngủ ngon: 'Gute ___!'",
            None, "Nacht", "`Gute Nacht!` = Chúc ngủ ngon! (Lưu ý: mọi danh từ tiếng Đức như `Nacht` đều bắt buộc viết hoa chữ cái đầu).", 15, None
        ),
        (
            lesson_id, "dien_khuyet",
            "Câu 18: Điền từ nối giữa hàng đơn vị và hàng chục trong số 34: 'vier___dreißig'",
            None, "und", "Quy tắc ghép số 21–99 (trừ số tròn chục): [Đơn vị] + `und` + [Chục] -> `vierunddreißig`.", 20, None
        ),

        # =========================================================================
        # DẠNG 3: DỊCH 2 CHIỀU & ĐỔI SỐ (dich) - ĐÚNG 8 CÂU (Câu 19 - 26)
        # =========================================================================
        (
            lesson_id, "dich",
            "Câu 19 [Việt → Đức]: Dịch sang tiếng Đức: 'Chào buổi sáng!'",
            None, "Guten Morgen!", "'Chào buổi sáng!' = `Guten Morgen!`.", 20, None
        ),
        (
            lesson_id, "dich",
            "Câu 20 [Việt → Đức]: Dịch sang tiếng Đức: 'Hẹn gặp lại!' (Trang trọng)",
            None, "Auf Wiedersehen!", "'Hẹn gặp lại!' (trang trọng) = `Auf Wiedersehen!`.", 20, None
        ),
        (
            lesson_id, "dich",
            "Câu 21 [Việt → Đức]: Dịch sang tiếng Đức: 'Tôi đến từ Việt Nam.'",
            None, "Ich komme aus Vietnam.", "Mẫu câu chuẩn: `Ich komme aus Vietnam.`", 20,
            json.dumps({"silent_accepted_answers": ["Ich komme aus Viet Nam.", "Ich komme aus Viet Nam", "Ich bin aus Vietnam.", "Ich bin aus Vietnam", "Ich bin aus Viet Nam."]}, ensure_ascii=False)
        ),
        (
            lesson_id, "dich",
            "Câu 22 [Đức → Việt]: Dịch câu hỏi sau sang tiếng Việt: 'Wo wohnen Sie?'",
            None, "Ngài sống ở đâu? / Bạn sống ở đâu? / Anh sống ở đâu? / Chị sống ở đâu? / Bác sống ở đâu? / Ông sống ở đâu? / Bà sống ở đâu?", "`Wo wohnen Sie?` = 'Ngài sống ở đâu?' (chấp nhận cả các đại từ xưng hô tương đương như bạn, anh, chị).", 20, None
        ),
        (
            lesson_id, "dich",
            "Câu 23 [Đức → Số (Random)]: Đọc số viết bằng chữ tiếng Đức sau và nhập con số tương ứng: 'zweiundvierzig'",
            None, "42", "`zwei` (2) + `und` + `vierzig` (40) = 42.", 20,
            json.dumps({"dynamic_number": True, "dynamic_mode": "de_to_num", "min": 21, "max": 99})
        ),
        (
            lesson_id, "dich",
            "Câu 24 [Việt → Đức]: Dịch sang tiếng Đức: 'Chúc ngủ ngon! Hẹn gặp lại ngày mai!'",
            None, "Gute Nacht! Bis morgen!", "'Chúc ngủ ngon!' = `Gute Nacht!` (`Nacht` giống cái nên dùng `Gute`); 'Hẹn gặp lại ngày mai!' = `Bis morgen!`.", 20,
            json.dumps({"silent_accepted_answers": ["Gute Nacht, bis morgen!", "Gute Nacht! Bis morgen", "Gute Nacht, bis morgen"]}, ensure_ascii=False)
        ),
        (
            lesson_id, "dich",
            "Câu 25 [Đức → Số (Random 3 chữ số)]: Đọc số viết bằng chữ tiếng Đức sau và nhập con số tương ứng: 'zweihundertachtunddreißig'",
            None, "238", "`zweihundert` (200) + `acht` (8) + `und` + `dreißig` (30) = 238.", 25,
            json.dumps({"dynamic_number": True, "dynamic_mode": "de_to_num", "min": 101, "max": 999})
        ),
        (
            lesson_id, "dich",
            "Câu 26 [Đức → Số (Random 4 chữ số)]: Đọc số viết bằng chữ tiếng Đức sau và nhập con số tương ứng: 'eintausendzweihundertvierunddreißig'",
            None, "1234", "`eintausend` (1000) + `zweihundert` (200) + `vierunddreißig` (34) = 1234.", 30,
            json.dumps({"dynamic_number": True, "dynamic_mode": "de_to_num", "min": 1001, "max": 9999})
        ),

        # =========================================================================
        # DẠNG 4: LUYỆN NGHE 1.0x & 0.65x (nghe) - ĐÚNG 7 CÂU (Câu 27 - 33)
        # =========================================================================
        (
            lesson_id, "nghe",
            "Câu 27 [Nghe từ vựng có Umlaut]: Bấm nút Nghe và gõ lại chính xác danh từ tiếng Đức bạn nghe được (Gợi ý: Trường đại học):",
            None, "Universität / Universitaet", "Từ bạn nghe là `die Universität` (trường đại học).", 20,
            json.dumps({"audio_text": "Universität", "translation": "Trường đại học"}, ensure_ascii=False)
        ),
        (
            lesson_id, "nghe",
            "Câu 28 [Nghe từ vựng]: Bấm nút Nghe và gõ lại lời chào tạm biệt thân mật trong tiếng Đức:",
            None, "Tschüss", "Từ phát âm là `Tschüss` `[tʃʏs]` (Tạm biệt).", 20,
            json.dumps({"audio_text": "Tschüss", "translation": "Tạm biệt", "silent_accepted_answers": ["Tschüs", "Tschuess", "tschuess"]}, ensure_ascii=False)
        ),
        (
            lesson_id, "nghe",
            "Câu 29 [Nghe câu giao tiếp]: Nghe câu hỏi và gõ lại chính xác bằng tiếng Đức:",
            None, "Woher kommen Sie?", "Câu hỏi: `Woher kommen Sie?` (Ngài đến từ đâu?).", 20,
            json.dumps({"audio_text": "Woher kommen Sie?", "translation": "Ngài đến từ đâu?"}, ensure_ascii=False)
        ),
        (
            lesson_id, "nghe",
            "Câu 30 [Nghe câu giới thiệu]: Nghe câu tự giới thiệu và gõ lại chính xác bằng tiếng Đức:",
            None, "Mein Name ist Anna.", "Câu nói: `Mein Name ist Anna.` (Tên tôi là Anna.)", 20,
            json.dumps({"audio_text": "Mein Name ist Anna.", "translation": "Tên tôi là Anna."}, ensure_ascii=False)
        ),
        (
            lesson_id, "nghe",
            "Câu 31 [Nghe Số 2 chữ số (Random)]: Bấm nút Nghe phát âm số đếm và nhập con số tự nhiên tương ứng (ví dụ: 47):",
            None, "67", "Âm thanh đọc là `siebenundsechzig` -> Số 67.", 25,
            json.dumps({"audio_text": "siebenundsechzig", "dynamic_number": True, "dynamic_mode": "listen_num", "min": 21, "max": 99, "exclude": [47]})
        ),
        (
            lesson_id, "nghe",
            "Câu 32 [Nghe Số 3 chữ số (Random)]: Bấm nút Nghe phát âm số đếm và nhập con số tự nhiên tương ứng:",
            None, "357", "Âm thanh đọc là `dreihundertsiebenundfünfzig` -> Số 357.", 25,
            json.dumps({"audio_text": "dreihundertsiebenundfünfzig", "dynamic_number": True, "dynamic_mode": "listen_num", "min": 101, "max": 999})
        ),
        (
            lesson_id, "nghe",
            "Câu 33 [Nghe Số 4 chữ số (Random)]: Bấm nút Nghe phát âm số đếm và nhập con số tự nhiên tương ứng:",
            None, "4217", "Âm thanh đọc là `viertausendzweihundertsiebzehn` -> Số 4217.", 30,
            json.dumps({"audio_text": "viertausendzweihundertsiebzehn", "dynamic_number": True, "dynamic_mode": "listen_num", "min": 1001, "max": 4999})
        ),

        # =========================================================================
        # DẠNG 5: SẮP XẾP TỪ THÀNH CÂU (sap_xep) - ĐÚNG 5 CÂU (Câu 34 - 38)
        # =========================================================================
        (
            lesson_id, "sap_xep",
            "Câu 34 [Sắp xếp từ thành câu]: Sắp xếp các từ sau thành câu hoàn chỉnh: [freundlich. / ist / Der / Verkäufer]",
            None, "Der Verkäufer ist freundlich.",
            "Câu trần thuật: động từ đứng ở vị trí thứ 2. `Der Verkäufer` + `ist` + `freundlich`.", 25,
            json.dumps({"audio_text": "Der Verkäufer ist freundlich.", "translation": "Người bán hàng thân thiện."}, ensure_ascii=False)
        ),
        (
            lesson_id, "sap_xep",
            "Câu 35 [Sắp xếp từ thành câu]: Sắp xếp các từ sau thành câu hỏi lịch sự: [kommen / Sie? / Woher]",
            None, "Woher kommen Sie?",
            "Câu hỏi có từ để hỏi (W-Frage): Từ để hỏi (`Woher`) đứng vị trí 1, động từ (`kommen`) đứng vị trí 2, chủ ngữ lịch sự (`Sie`) đứng sau động từ.", 25,
            json.dumps({"audio_text": "Woher kommen Sie?", "translation": "Ngài đến từ đâu?"}, ensure_ascii=False)
        ),
        (
            lesson_id, "sap_xep",
            "Câu 36 [Sắp xếp đoạn giới thiệu]: Sắp xếp các câu sau thành đoạn giới thiệu bản thân 4 câu mạch lạc: [Ich komme aus Vietnam. / Ich heiße Anna. / Guten Tag! / Ich wohne in Hai Phong.]",
            None, "Guten Tag! Ich heiße Anna. Ich komme aus Vietnam. Ich wohne in Hai Phong.",
            "Một trật tự giới thiệu thường gặp: Lời chào (`Guten Tag!`) -> Tên (`Ich heiße Anna.`) -> Quê hương (`Ich komme aus Vietnam.`) -> Nơi ở (`Ich wohne in Hai Phong.`).", 30,
            json.dumps({"audio_text": "Guten Tag! Ich heiße Anna. Ich komme aus Vietnam. Ich wohne in Hai Phong.", "translation": "Xin chào! Tôi tên là Anna. Tôi đến từ Việt Nam. Tôi sống ở Hải Phòng.", "accepted_answers": ["Guten Tag! Ich heiße Anna. Ich komme aus Vietnam. Ich wohne in Hai Phong.", "Guten Tag! Ich heiße Anna. Ich wohne in Hai Phong. Ich komme aus Vietnam."]}, ensure_ascii=False)
        ),
        (
            lesson_id, "sap_xep",
            "Câu 37 [Sắp xếp theo thứ tự]: Sắp xếp 3 lời tạm biệt sau theo đúng thứ tự: Trang trọng -> Thân mật -> Hẹn ngày mai: [Bis morgen! / Auf Wiedersehen! / Tschüss!]",
            None, "Auf Wiedersehen! Tschüss! Bis morgen!",
            "`Auf Wiedersehen!` (trang trọng) -> `Tschüss!` (thân mật hàng ngày) -> `Bis morgen!` (hẹn gặp lại ngày mai).", 25,
            json.dumps({"audio_text": "Auf Wiedersehen! Tschüss! Bis morgen!", "translation": "Hẹn gặp lại! Tạm biệt! Hẹn gặp lại ngày mai!"}, ensure_ascii=False)
        ),
        (
            lesson_id, "sap_xep",
            "Câu 38 [Sắp xếp số tiếng Đức]: Sắp xếp các thành tố sau thành cách viết đúng của số 21 (viết liền thành một từ): [zwanzig / und / ein]",
            None, "einundzwanzig",
            "Quy tắc số đếm tiếng Đức từ 21–99 (trừ số tròn chục) (Hàng đơn vị + `und` + Hàng chục): Đơn vị đọc trước (`eins` bỏ `s` thành `ein`), nối bằng liên từ `und`, rồi đến hàng chục viết liền một từ: `ein` + `und` + `zwanzig` = `einundzwanzig`.", 25,
            json.dumps({"audio_text": "einundzwanzig", "translation": "Số hai mươi mốt (21)", "strict_word_number": True}, ensure_ascii=False)
        ),

        # =========================================================================
        # DẠNG 6: ĐỌC HIỂU HỘI THOẠI (doc) - ĐÚNG 4 CÂU (Câu 39 - 42)
        # =========================================================================
        (
            lesson_id, "doc",
            "Câu 39 [Đọc hiểu 1]: Đọc đoạn hội thoại sau và cho biết Frau Nguyen đến từ quốc gia nào?",
            json.dumps(["Vietnam", "Deutschland", "Österreich", "Schweiz"]),
            "Vietnam",
            "Trong hội thoại, Frau Nguyen nói: `Ich komme aus Vietnam.`", 20,
            json.dumps({"passage": passage_text}, ensure_ascii=False)
        ),
        (
            lesson_id, "doc",
            "Câu 40 [Đọc hiểu 2]: Dựa vào đoạn hội thoại sau, Frau Nguyen hiện đang cư trú ở thành phố nào?",
            json.dumps(["Hai Phong", "Hanoi", "Berlin", "München"]),
            "Hai Phong",
            "Frau Nguyen trả lời: `Ich wohne in Hai Phong.`", 20,
            json.dumps({"passage": passage_text}, ensure_ascii=False)
        ),
        (
            lesson_id, "doc",
            "Câu 41 [Đọc hiểu 3]: Số nhà (Hausnummer) của Frau Nguyen trong đoạn hội thoại là số mấy?",
            json.dumps(["34", "43", "24", "47"]),
            "34",
            "`vierunddreißig` = 4 (`vier`) + 30 (`dreißig`) = 34.", 20,
            json.dumps({"passage": passage_text}, ensure_ascii=False)
        ),
        (
            lesson_id, "doc",
            "Câu 42 [Đọc hiểu 4]: Lời chào nhân viên lễ tân dùng khi bắt đầu cuộc trò chuyện trong hội thoại là gì?",
            json.dumps(["Guten Morgen!", "Gute Nacht!", "Tschüss!", "Auf Wiedersehen!"]),
            "Guten Morgen!",
            "Nhân viên lễ tân mở đầu: `Rezeption: Guten Morgen! Wie heißen Sie?`", 20,
            json.dumps({"passage": passage_text}, ensure_ascii=False)
        ),

        # =========================================================================
        # DẠNG 7: VIẾT SỐ & VIẾT CÂU TIẾNG ĐỨC (viet) - ĐÚNG 8 CÂU (Câu 43 - 50)
        # =========================================================================
        (
            lesson_id, "viet",
            "Câu 43 [Viết số 11–19 (Random)]: Hãy viết số 16 bằng chữ tiếng Đức:",
            None, "sechzehn", "Số 16 lược bỏ chữ `s` ở `sechs` -> `sechzehn`.", 25,
            json.dumps({"dynamic_number": True, "dynamic_mode": "num_to_de", "min": 11, "max": 19, "strict_word_number": True})
        ),
        (
            lesson_id, "viet",
            "Câu 44 [Viết số tròn chục (Random)]: Hãy viết số 30 bằng chữ tiếng Đức:",
            None, "dreißig", "Số 30 viết với chữ `ß` -> `dreißig`.", 25,
            json.dumps({"dynamic_number": True, "dynamic_mode": "tens_to_de", "strict_word_number": True})
        ),
        (
            lesson_id, "viet",
            "Câu 45 [Viết câu hỏi]: Hãy viết 2 câu hỏi lịch sự bằng tiếng Đức: 'Ngài tên là gì? Ngài sống ở đâu?'",
            None, "Wie heißen Sie? Wo wohnen Sie?",
            "Hỏi tên lịch sự: `Wie heißen Sie?` hoặc `Wie ist Ihr Name?`; hỏi nơi ở lịch sự: `Wo wohnen Sie?`.", 25,
            json.dumps({
                "accepted_answers": [
                    "Wie heißen Sie? Wo wohnen Sie?",
                    "Wie ist Ihr Name? Wo wohnen Sie?",
                    "Wie heißen Sie? Und wo wohnen Sie?",
                    "Wie ist Ihr Name? Und wo wohnen Sie?"
                ],
                "audio_text": "Wie heißen Sie? Wo wohnen Sie?"
            }, ensure_ascii=False)
        ),
        (
            lesson_id, "viet",
            "Câu 46 [Viết cặp 2 số (Random)]: Hãy viết số 83 và số 92 bằng chữ tiếng Đức (cách nhau bằng dấu phẩy hoặc khoảng trắng):",
            None, "dreiundachtzig, zweiundneunzig", "83 = `dreiundachtzig`; 92 = `zweiundneunzig`.", 30,
            json.dumps({"dynamic_number": True, "dynamic_mode": "pair_num_to_de", "min": 21, "max": 99, "strict_word_number": True})
        ),
        (
            lesson_id, "viet",
            "Câu 47 [Viết số 3 chữ số (Random)]: Hãy viết số 677 bằng chữ tiếng Đức (viết liền không dấu cách):",
            None, "sechshundertsiebenundsiebzig", "600 (`sechshundert`) + 77 (`siebenundsiebzig`) = `sechshundertsiebenundsiebzig`.", 30,
            json.dumps({"dynamic_number": True, "dynamic_mode": "num_to_de", "min": 101, "max": 999, "strict_word_number": True})
        ),
        (
            lesson_id, "viet",
            "Câu 48 [Viết số 3 chữ số có đuôi 11–19 (Random)]: Hãy viết số 912 bằng chữ tiếng Đức (viết liền không dấu cách):",
            None, "neunhundertzwölf", "900 (`neunhundert`) + 12 (`zwölf`) = `neunhundertzwölf`.", 30,
            json.dumps({"dynamic_number": True, "dynamic_mode": "special_3digit_to_de", "strict_word_number": True})
        ),
        (
            lesson_id, "viet",
            "Câu 49 [Viết số 4 chữ số (Random)]: Hãy viết số 2546 bằng chữ tiếng Đức (viết liền không dấu cách):",
            None, "zweitausendfünfhundertsechsundvierzig", "2000 (`zweitausend`) + 500 (`fünfhundert`) + 46 (`sechsundvierzig`) = `zweitausendfünfhundertsechsundvierzig`.", 35,
            json.dumps({"dynamic_number": True, "dynamic_mode": "num_to_de", "min": 1001, "max": 9999, "strict_word_number": True})
        ),
        (
            lesson_id, "viet",
            "Câu 50 [Viết câu giao tiếp]: Hãy viết đoạn giới thiệu ngắn bằng tiếng Đức: 'Chào buổi sáng! Tôi tên là Minh. Tôi sống ở Berlin.'",
            None, "Guten Morgen! Ich heiße Minh. Ich wohne in Berlin.",
            "Kết hợp lời chào buổi sáng (`Guten Morgen!`) + giới thiệu tên (`Ich heiße Minh.` / `Ich bin Minh.` / `Mein Name ist Minh.`) + nơi ở (`Ich wohne in Berlin.`). Chấp nhận các cách diễn đạt tương đương.", 35,
            json.dumps({
                "accepted_answers": [
                    "Guten Morgen! Ich heiße Minh. Ich wohne in Berlin.",
                    "Guten Morgen! Ich bin Minh. Ich wohne in Berlin.",
                    "Guten Morgen! Mein Name ist Minh. Ich wohne in Berlin.",
                    "Guten Morgen, ich heiße Minh. Ich wohne in Berlin.",
                    "Guten Morgen, ich bin Minh. Ich wohne in Berlin.",
                    "Guten Morgen, mein Name ist Minh. Ich wohne in Berlin.",
                    "Guten Morgen! Ich heiße Minh und wohne in Berlin.",
                    "Guten Morgen! Ich bin Minh und wohne in Berlin.",
                    "Guten Morgen! Ich heiße Minh und ich wohne in Berlin.",
                    "Guten Morgen! Ich bin Minh und ich wohne in Berlin."
                ],
                "audio_text": "Guten Morgen! Ich heiße Minh. Ich wohne in Berlin."
            }, ensure_ascii=False)
        )
    ]

    import random
    shuffled_exercises = []
    for idx, ex in enumerate(exercises):
        ex_list = list(ex)
        q_num = idx + 1
        extra_d = {}
        if ex_list[7]:
            try:
                extra_d = json.loads(ex_list[7]) if isinstance(ex_list[7], str) else dict(ex_list[7])
            except Exception:
                extra_d = {}
        trans_val = EXERCISE_TRANSLATIONS.get(str(q_num)) or EXERCISE_TRANSLATIONS.get(q_num)
        if trans_val and not extra_d.get("translation"):
            extra_d["translation"] = trans_val
            # trans applied
        ex_list[7] = json.dumps(extra_d, ensure_ascii=False) if extra_d else None
        if ex_list[1] == "trac_nghiem" and ex_list[3]:
            try:
                opts = json.loads(ex_list[3])
                if isinstance(opts, list) and len(opts) > 1:
                    random.shuffle(opts)
                    ex_list[3] = json.dumps(opts, ensure_ascii=False)
            except Exception:
                pass
        shuffled_exercises.append(tuple(ex_list))
    exercises = shuffled_exercises

    cursor.executemany("""
        INSERT INTO exercises (lesson_id, exercise_type, question, options_json, correct_answer, explanation, exp_reward, extra_data)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?);
    """, exercises)

    conn.commit()
    conn.close()
    print("✅ Đã cập nhật Bài 1 (P1): Không YouTube + Bảng chữ cái tương tác IPA + ĐỦ 50 BÀI TẬP (10+8+8+7+5+4+8) có Random Số đếm!")

if __name__ == "__main__":
    seed_lesson_1_part_1()
