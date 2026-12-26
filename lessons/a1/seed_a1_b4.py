import json
import os
import sys

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from database import get_connection


def build_b4_grammar_html():
    return """
    <div class="space-y-8 text-slate-700 leading-relaxed">
        <!-- BANNER TỔNG QUAN BÀI 4 DEUTSCHMEISTER -->
        <div class="p-6 sm:p-8 rounded-3xl bg-gradient-to-r from-slate-900 via-indigo-950 to-slate-900 text-white shadow-xl border border-slate-800 relative overflow-hidden">
            <div class="relative z-10 space-y-3">
                <div class="flex items-center justify-between flex-wrap gap-2">
                    <span class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-indigo-500/20 border border-indigo-400/30 text-indigo-300 text-xs font-bold">
                        🇩🇪 DeutschMeister A1 • Ngữ Pháp Cốt Lõi: Nominativ & Akkusativ • Mạo Từ Sở Hữu (Bài 4)
                    </span>
                    <span class="text-xs text-amber-400 font-semibold flex items-center gap-1.5">
                        ⏱️ Thời lượng ước tính: 85 phút • ⚡ 850+ EXP
                    </span>
                </div>
                <h3 class="text-xl sm:text-2xl font-black text-white tracking-tight">
                    Menschen und Häuser • Nhà Ở, Cách 1 (Nominativ) vs. Cách 4 (Akkusativ) & Mạo Từ Sở Hữu
                </h3>
                <p class="text-slate-300 text-xs sm:text-sm leading-relaxed max-w-4xl">
                    <b>Mục tiêu bài học:</b> Làm chủ toàn diện danh từ không gian sống (nhà ở, các phòng <i>-zimmer</i>, đồ nội thất và 9 cặp tính từ đối lập); thấu hiểu bản chất ngữ pháp của <b>Cách 1 (Nominativ - Chủ ngữ)</b> và <b>Cách 4 (Akkusativ - Tân ngữ trực tiếp)</b>; nắm vững <i>Quy luật Vàng</i>: 3/4 nhóm giống (giống cái <b>die</b>, giống trung <b>das</b> và số nhiều) giữ nguyên, chỉ duy nhất giống đực (<b>der</b>) đổi sang đuôi <b>-en</b> (<i>den, einen, keinen</i>); làm chủ hệ thống <b>Mạo từ sở hữu (Possessivartikel)</b> theo 9 ngôi nhân xưng và quy tắc lược bỏ chữ <i>e</i> của ngôi <i>ihr → eure / euren</i>; giải mã ngữ pháp bức thư kinh điển của Julia gửi Claudia và tự tin miêu tả trọn vẹn ngôi nhà của bạn.
                </p>
            </div>
        </div>

        <!-- HỌC PHẦN 1: TỪ VỰNG CHỦ ĐỀ NHÀ Ở & CÁC PHÒNG (MENSCHEN UND HÄUSER) -->
        <div class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-5">
            <div class="flex items-center gap-3">
                <span class="w-8 h-8 rounded-xl bg-blue-100 text-blue-700 flex items-center justify-center font-bold text-sm">1</span>
                <h4 class="text-lg font-bold text-slate-900">Từ Vựng Chủ Đề Nhà Ở & Các Phòng Trong Nhà</h4>
            </div>

            <p class="text-xs sm:text-sm text-slate-600">
                Trong tiếng Đức, mọi không gian sống đều được phân chia theo 3 giống (<b>der</b> - Đực, <b>die</b> - Cái, <b>das</b> - Trung). Dưới đây là bảng phân loại chuẩn xác kèm dạng số nhiều:
            </p>

            <!-- Bảng phân loại danh từ theo 3 giống -->
            <div class="grid grid-cols-1 md:grid-cols-3 gap-4 text-xs sm:text-sm">
                <!-- Giống Đực (der) -->
                <div class="p-4 rounded-2xl bg-blue-50/60 border border-blue-200 space-y-2.5">
                    <div class="flex items-center justify-between border-b border-blue-200 pb-2">
                        <span class="font-extrabold text-blue-800">🔵 Giống Đực (der)</span>
                        <span class="text-[11px] font-bold px-2 py-0.5 rounded bg-blue-200/60 text-blue-900">Maskulinum</span>
                    </div>
                    <ul class="space-y-2 text-slate-800">
                        <li class="flex items-start justify-between gap-1">
                            <div><b>der Garten</b> <span class="text-slate-500 text-xs">(Pl: die Gärten)</span><br><span class="text-xs text-slate-600">Khu vườn (biến âm a→ä)</span></div>
                            <button onclick="speakGerman('der Garten')" class="p-1 rounded bg-blue-100 hover:bg-blue-200 text-xs cursor-pointer">🔊</button>
                        </li>
                        <li class="flex items-start justify-between gap-1">
                            <div><b>der Balkon</b> <span class="text-slate-500 text-xs">(Pl: die Balkone)</span><br><span class="text-xs text-slate-600">Ban công</span></div>
                            <button onclick="speakGerman('der Balkon')" class="p-1 rounded bg-blue-100 hover:bg-blue-200 text-xs cursor-pointer">🔊</button>
                        </li>
                        <li class="flex items-start justify-between gap-1">
                            <div><b>der Flur</b> <span class="text-slate-500 text-xs">(Pl: die Flure)</span><br><span class="text-xs text-slate-600">Hành lang</span></div>
                            <button onclick="speakGerman('der Flur')" class="p-1 rounded bg-blue-100 hover:bg-blue-200 text-xs cursor-pointer">🔊</button>
                        </li>
                        <li class="flex items-start justify-between gap-1">
                            <div><b>der Keller</b> <span class="text-slate-500 text-xs">(Pl: die Keller)</span><br><span class="text-xs text-slate-600">Tầng hầm (đuôi -er giữ nguyên)</span></div>
                            <button onclick="speakGerman('der Keller')" class="p-1 rounded bg-blue-100 hover:bg-blue-200 text-xs cursor-pointer">🔊</button>
                        </li>
                        <li class="flex items-start justify-between gap-1">
                            <div><b>der Stock</b> <span class="text-slate-500 text-xs">(Pl: die Stockwerke)</span><br><span class="text-xs text-slate-600">Tầng lầu (der 1. Stock = lầu 1 / tầng 2 theo cách đếm Việt Nam; die Stöcke = những cây gậy)</span></div>
                            <button onclick="speakGerman('der Stock')" class="p-1 rounded bg-blue-100 hover:bg-blue-200 text-xs cursor-pointer">🔊</button>
                        </li>
                    </ul>
                </div>

                <!-- Giống Cái (die) -->
                <div class="p-4 rounded-2xl bg-rose-50/60 border border-rose-200 space-y-2.5">
                    <div class="flex items-center justify-between border-b border-rose-200 pb-2">
                        <span class="font-extrabold text-rose-800">🔴 Giống Cái (die)</span>
                        <span class="text-[11px] font-bold px-2 py-0.5 rounded bg-rose-200/60 text-rose-900">Femininum</span>
                    </div>
                    <ul class="space-y-2 text-slate-800">
                        <li class="flex items-start justify-between gap-1">
                            <div><b>die Wohnung</b> <span class="text-slate-500 text-xs">(Pl: die Wohnungen)</span><br><span class="text-xs text-slate-600">Căn hộ (hậu tố -ung luôn là die)</span></div>
                            <button onclick="speakGerman('die Wohnung')" class="p-1 rounded bg-rose-100 hover:bg-rose-200 text-xs cursor-pointer">🔊</button>
                        </li>
                        <li class="flex items-start justify-between gap-1">
                            <div><b>die Küche</b> <span class="text-slate-500 text-xs">(Pl: die Küchen)</span><br><span class="text-xs text-slate-600">Phòng bếp / Nhà bếp</span></div>
                            <button onclick="speakGerman('die Küche')" class="p-1 rounded bg-rose-100 hover:bg-rose-200 text-xs cursor-pointer">🔊</button>
                        </li>
                        <li class="flex items-start justify-between gap-1">
                            <div><b>die Garage</b> <span class="text-slate-500 text-xs">(Pl: die Garagen)</span><br><span class="text-xs text-slate-600">Ga-ra ô tô</span></div>
                            <button onclick="speakGerman('die Garage')" class="p-1 rounded bg-rose-100 hover:bg-rose-200 text-xs cursor-pointer">🔊</button>
                        </li>
                        <li class="flex items-start justify-between gap-1">
                            <div><b>die Terrasse</b> <span class="text-slate-500 text-xs">(Pl: die Terrassen)</span><br><span class="text-xs text-slate-600">Hiên nhà / Sân hiên</span></div>
                            <button onclick="speakGerman('die Terrasse')" class="p-1 rounded bg-rose-100 hover:bg-rose-200 text-xs cursor-pointer">🔊</button>
                        </li>
                        <li class="flex items-start justify-between gap-1">
                            <div><b>die Toilette</b> <span class="text-slate-500 text-xs">(Pl: die Toiletten)</span><br><span class="text-xs text-slate-600">Nhà vệ sinh</span></div>
                            <button onclick="speakGerman('die Toilette')" class="p-1 rounded bg-rose-100 hover:bg-rose-200 text-xs cursor-pointer">🔊</button>
                        </li>
                    </ul>
                </div>

                <!-- Giống Trung (das) -->
                <div class="p-4 rounded-2xl bg-emerald-50/60 border border-emerald-200 space-y-2.5">
                    <div class="flex items-center justify-between border-b border-emerald-200 pb-2">
                        <span class="font-extrabold text-emerald-800">🟢 Giống Trung (das)</span>
                        <span class="text-[11px] font-bold px-2 py-0.5 rounded bg-emerald-200/60 text-emerald-900">Neutrum</span>
                    </div>
                    <ul class="space-y-2 text-slate-800">
                        <li class="flex items-start justify-between gap-1">
                            <div><b>das Haus</b> <span class="text-slate-500 text-xs">(Pl: die Häuser)</span><br><span class="text-xs text-slate-600">Ngôi nhà (biến âm au → äu + -er)</span></div>
                            <button onclick="speakGerman('das Haus')" class="p-1 rounded bg-emerald-100 hover:bg-emerald-200 text-xs cursor-pointer">🔊</button>
                        </li>
                        <li class="flex items-start justify-between gap-1">
                            <div><b>das Zimmer</b> <span class="text-slate-500 text-xs">(Pl: die Zimmer)</span><br><span class="text-xs text-slate-600">Căn phòng (số nhiều giữ nguyên)</span></div>
                            <button onclick="speakGerman('das Zimmer')" class="p-1 rounded bg-emerald-100 hover:bg-emerald-200 text-xs cursor-pointer">🔊</button>
                        </li>
                        <li class="flex items-start justify-between gap-1">
                            <div><b>das Fenster</b> <span class="text-slate-500 text-xs">(Pl: die Fenster)</span><br><span class="text-xs text-slate-600">Cửa sổ (số nhiều giữ nguyên)</span></div>
                            <button onclick="speakGerman('das Fenster')" class="p-1 rounded bg-emerald-100 hover:bg-emerald-200 text-xs cursor-pointer">🔊</button>
                        </li>
                        <li class="flex items-start justify-between gap-1">
                            <div><b>das Wohnheim</b> <span class="text-slate-500 text-xs">(Pl: die Wohnheime)</span><br><span class="text-xs text-slate-600">Ký túc xá (das Heim)</span></div>
                            <button onclick="speakGerman('das Wohnheim')" class="p-1 rounded bg-emerald-100 hover:bg-emerald-200 text-xs cursor-pointer">🔊</button>
                        </li>
                        <li class="flex items-start justify-between gap-1">
                            <div><b>das Bad</b> <span class="text-slate-500 text-xs">(Pl: die Bäder)</span><br><span class="text-xs text-slate-600">Phòng tắm (cũng: bồn tắm, việc tắm; = das Badezimmer)</span></div>
                            <button onclick="speakGerman('das Bad')" class="p-1 rounded bg-emerald-100 hover:bg-emerald-200 text-xs cursor-pointer">🔊</button>
                        </li>
                    </ul>
                </div>
            </div>

            <!-- Quy tắc danh từ ghép với -zimmer -->
            <div class="p-4 rounded-2xl bg-amber-50 border border-amber-200 text-xs sm:text-sm space-y-2">
                <div class="flex items-center gap-2 text-amber-900 font-extrabold">
                    <span>💡 Quy tắc Vàng về Danh từ Ghép (Komposita mit "-zimmer"):</span>
                </div>
                <p class="text-slate-700">
                    Vì từ gốc đứng cuối cùng là <b>das Zimmer</b> (căn phòng - giống trung, số nhiều <b>die Zimmer</b> giữ nguyên), nên <b>TẤT CẢ các phòng ghép với đuôi -zimmer đều mang giống trung (das)</b> và <b>dạng số nhiều luôn giữ nguyên không thêm đuôi</b>:
                </p>
                <div class="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-2 pt-1 font-mono text-xs">
                    <div class="p-2 bg-white rounded-lg border border-amber-200/80"><b>das Wohnzimmer</b>: Phòng khách</div>
                    <div class="p-2 bg-white rounded-lg border border-amber-200/80"><b>das Badezimmer</b>: Phòng tắm</div>
                    <div class="p-2 bg-white rounded-lg border border-amber-200/80"><b>das Schlafzimmer</b>: Phòng ngủ</div>
                    <div class="p-2 bg-white rounded-lg border border-amber-200/80"><b>das Esszimmer</b>: Phòng ăn</div>
                    <div class="p-2 bg-white rounded-lg border border-amber-200/80"><b>das Arbeitszimmer</b>: Phòng làm việc</div>
                    <div class="p-2 bg-white rounded-lg border border-amber-200/80"><b>das Kinderzimmer</b>: Phòng trẻ em</div>
                </div>
            </div>
        </div>

        <!-- HỌC PHẦN 2: HỆ THỐNG 4 CÁCH & SO SÁNH NOMINATIV (CÁCH 1) VS. AKKUSATIV (CÁCH 4) -->
        <div class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-5">
            <div class="flex items-center gap-3">
                <span class="w-8 h-8 rounded-xl bg-purple-100 text-purple-700 flex items-center justify-center font-bold text-sm">2</span>
                <h4 class="text-lg font-bold text-slate-900">Hệ Thống 4 Cách Trong Tiếng Đức & Trọng Tâm Nominativ vs. Akkusativ</h4>
            </div>

            <!-- Bảng 4 cách -->
            <div class="overflow-x-auto rounded-2xl border border-slate-200 shadow-xs">
                <table class="w-full text-left text-xs sm:text-sm">
                    <thead class="bg-slate-100 text-slate-800 font-bold border-b border-slate-200">
                        <tr>
                            <th class="p-3">Ký hiệu</th>
                            <th class="p-3">Tên tiếng Đức</th>
                            <th class="p-3">Tên tiếng Việt</th>
                            <th class="p-3">Chức năng cốt lõi</th>
                            <th class="p-3">Câu hỏi nhận diện</th>
                        </tr>
                    </thead>
                    <tbody class="divide-y divide-slate-100">
                        <tr class="bg-indigo-50/40">
                            <td class="p-3 font-black text-indigo-700">C1</td>
                            <td class="p-3 font-bold">Nominativ</td>
                            <td class="p-3">Chủ ngữ cách</td>
                            <td class="p-3">Chủ ngữ thực hiện hành động; đứng sau động từ nối <b>sein</b> (bin, ist, sind...)</td>
                            <td class="p-3 font-mono text-indigo-600">Wer? (Ai?) / Was? (Cái gì?)</td>
                        </tr>
                        <tr class="text-slate-500">
                            <td class="p-3 font-semibold">C2</td>
                            <td class="p-3 font-medium">Genitiv</td>
                            <td class="p-3">Sở hữu cách</td>
                            <td class="p-3">Biểu thị quyền sở hữu (ở A1 thường dùng cấu trúc <i>von + Dativ</i>)</td>
                            <td class="p-3 font-mono">Wessen? (Của ai?)</td>
                        </tr>
                        <tr class="text-slate-500">
                            <td class="p-3 font-semibold">C3</td>
                            <td class="p-3 font-medium">Dativ</td>
                            <td class="p-3">Tân ngữ gián tiếp</td>
                            <td class="p-3">Người/vật nhận tác động gián tiếp; đứng sau giới từ luôn đi với Dativ (<i>mit, aus, bei, zu...</i>)</td>
                            <td class="p-3 font-mono">Wem? (Cho ai?)<br><span class="text-[11px] text-slate-500 font-sans italic block pt-0.5">(Ghi chú: Giới từ 2 chiều in, an, auf... + Dativ khi hỏi vị trí tĩnh "Wo? - Ở đâu?")</span></td>
                        </tr>
                        <tr class="bg-rose-50/40">
                            <td class="p-3 font-black text-rose-700">C4</td>
                            <td class="p-3 font-bold">Akkusativ</td>
                            <td class="p-3">Tân ngữ trực tiếp</td>
                            <td class="p-3">Chịu tác động trực tiếp của ngoại động từ (<b>haben, finden, brauchen, suchen, kaufen, sehen, es gibt...</b>)</td>
                            <td class="p-3 font-mono text-rose-600">Wen? (Ai?) / Was? (Cái gì?)<br><span class="text-[11px] text-slate-500 font-sans italic block pt-0.5">(Ghi chú: Giới từ 2 chiều + Akkusativ khi hỏi hướng chuyển động "Wohin? - Đi đâu?")</span></td>
                        </tr>
                    </tbody>
                </table>
            </div>

            <!-- QUY LUẬT VÀNG KHI CHUYỂN C1 -> C4 -->
            <div class="p-5 rounded-2xl bg-gradient-to-r from-amber-50 to-orange-50 border-2 border-amber-300 space-y-3">
                <div class="flex items-center gap-2 text-amber-900 font-black text-sm sm:text-base">
                    <span>🔥 QUY LUẬT VÀNG KHI CHUYỂN TỪ NOMINATIV SANG AKKUSATIV:</span>
                </div>
                <div class="text-xs sm:text-sm text-slate-800 space-y-1.5 leading-relaxed">
                    <p>• <b>Chỉ duy nhất Giống Đực (der) bị biến đổi mạo từ sang đuôi <u>-en</u>:</b></p>
                    <div class="pl-4 font-mono font-bold space-y-0.5 text-rose-700 text-xs sm:text-sm">
                        <div>der → <span class="bg-rose-100 px-1.5 py-0.5 rounded text-rose-900">den</span> (Mạo từ xác định)</div>
                        <div>ein → <span class="bg-rose-100 px-1.5 py-0.5 rounded text-rose-900">einen</span> (Mạo từ bất định)</div>
                        <div>kein → <span class="bg-rose-100 px-1.5 py-0.5 rounded text-rose-900">keinen</span> (Mạo từ phủ định)</div>
                        <div>mein / dein / sein... → <span class="bg-rose-100 px-1.5 py-0.5 rounded text-rose-900">meinen / deinen / seinen...</span> (Mạo từ sở hữu)</div>
                    </div>
                    <p class="pt-1.5">• <b>Tất cả các giống còn lại: Giống Cái (die), Giống Trung (das) và Số Nhiều (die Pl.) GIỮ NGUYÊN 100% NHƯ Ở NOMINATIV!</b></p>
                </div>
            </div>

            <!-- BẢNG MA TRẬN ĐỐI CHIẾU 3 LOẠI MẠO TỪ -->
            <div class="space-y-4 pt-2">
                <h5 class="text-sm font-extrabold text-slate-800 uppercase tracking-wider">Bảng Ma Trận Đối Chiếu Chi Tiết 3 Loại Mạo Từ:</h5>
                <div class="overflow-x-auto rounded-2xl border border-slate-200">
                    <table class="w-full text-left text-xs sm:text-sm">
                        <thead class="bg-slate-100 text-slate-800 font-bold border-b border-slate-200">
                            <tr>
                                <th class="p-3">Giống / Số</th>
                                <th class="p-3">Nominativ (Cách 1)</th>
                                <th class="p-3 text-center">→</th>
                                <th class="p-3">Akkusativ (Cách 4)</th>
                                <th class="p-3">Ví dụ thực tế đối chiếu</th>
                            </tr>
                        </thead>
                        <tbody class="divide-y divide-slate-100">
                            <tr class="bg-blue-50/30">
                                <td class="p-3 font-bold text-blue-800">🔵 Giống Đực (der)</td>
                                <td class="p-3 font-mono"><b>der</b> / <b>ein</b> / <b>kein</b> Garten</td>
                                <td class="p-3 text-center text-rose-600 font-bold">→</td>
                                <td class="p-3 font-mono font-bold text-rose-700 bg-rose-50/50"><b>den</b> / <b>einen</b> / <b>keinen</b> Garten</td>
                                <td class="p-3 text-xs"><i>Der Garten ist groß. → Ich finde <b>den Garten</b> schön.</i></td>
                            </tr>
                            <tr class="bg-rose-50/30">
                                <td class="p-3 font-bold text-rose-800">🔴 Giống Cái (die)</td>
                                <td class="p-3 font-mono"><b>die</b> / <b>eine</b> / <b>keine</b> Küche</td>
                                <td class="p-3 text-center text-slate-400 font-bold">→</td>
                                <td class="p-3 font-mono font-bold text-slate-700"><b>die</b> / <b>eine</b> / <b>keine</b> Küche <span class="text-slate-400 text-xs font-normal">(giữ nguyên)</span></td>
                                <td class="p-3 text-xs"><i>Die Küche ist neu. → Ich finde <b>die Küche</b> zu klein.</i></td>
                            </tr>
                            <tr class="bg-emerald-50/30">
                                <td class="p-3 font-bold text-emerald-800">🟢 Giống Trung (das)</td>
                                <td class="p-3 font-mono"><b>das</b> / <b>ein</b> / <b>kein</b> Haus</td>
                                <td class="p-3 text-center text-slate-400 font-bold">→</td>
                                <td class="p-3 font-mono font-bold text-slate-700"><b>das</b> / <b>ein</b> / <b>kein</b> Haus <span class="text-slate-400 text-xs font-normal">(giữ nguyên)</span></td>
                                <td class="p-3 text-xs"><i>Das Haus ist alt. → Wir haben <b>ein Haus</b>.</i></td>
                            </tr>
                            <tr class="bg-purple-50/30">
                                <td class="p-3 font-bold text-purple-800">🟣 Số Nhiều (die Pl.)</td>
                                <td class="p-3 font-mono"><b>die</b> / <b>—</b> / <b>keine</b> Zimmer</td>
                                <td class="p-3 text-center text-slate-400 font-bold">→</td>
                                <td class="p-3 font-mono font-bold text-slate-700"><b>die</b> / <b>—</b> / <b>keine</b> Zimmer <span class="text-slate-400 text-xs font-normal">(giữ nguyên)</span></td>
                                <td class="p-3 text-xs"><i>Hier gibt es <b>keine Toiletten</b>.</i></td>
                            </tr>
                        </tbody>
                    </table>
                </div>
            </div>
        </div>

        <!-- HỌC PHẦN 3: PHÂN TÍCH BỨC THƯ CỦA JULIA GỬI CLAUDIA (THEO SÁT BẢNG VIẾT) -->
        <div class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-5">
            <div class="flex items-center gap-3">
                <span class="w-8 h-8 rounded-xl bg-amber-100 text-amber-700 flex items-center justify-center font-bold text-sm">3</span>
                <h4 class="text-lg font-bold text-slate-900">Giải Mã Ngữ Pháp Bức Thư Của Julia Gửi Claudia</h4>
            </div>

            <!-- Khung bức thư nguyên văn -->
            <div class="p-5 rounded-2xl bg-amber-50/60 border border-amber-200 space-y-3 font-serif">
                <div class="flex items-center justify-between flex-wrap gap-2 font-sans">
                    <div class="text-amber-900 font-bold text-sm uppercase tracking-wider">✉️ Bức Thư Nguyên Văn (Văn Bản Chuẩn Trên Bảng):</div>
                    <button onclick="speakGerman('Liebe Claudia, wir haben ein Haus. Unser Haus ist sehr alt und hat 5 Zimmer. Oben gibt es einen Balkon. Das Wohnzimmer ist groß, aber ich finde die Küche zu klein. Das Haus hat einen Flur. Er ist lang und dunkel. Wir haben auch einen Garten. Ich finde den Garten sehr schön. Viele Grüße, Julia')" class="px-3 py-1.5 rounded-xl bg-amber-600 text-white font-bold text-xs hover:bg-amber-700 transition flex items-center gap-1.5 cursor-pointer shrink-0">
                        🔊 Nghe toàn bộ bức thư
                    </button>
                </div>
                <div class="text-slate-800 text-sm sm:text-base leading-relaxed pl-2 border-l-4 border-amber-400">
                    <p><i>Liebe Claudia,</i></p>
                    <p class="pt-1.5">
                        <i>wir haben <b>ein</b> Haus. Unser Haus ist sehr alt und hat 5 Zimmer. Oben gibt es <b>einen</b> Balkon. Das Wohnzimmer ist groß, aber ich finde <b>die</b> Küche <b>zu klein</b>. Das Haus hat <b>einen</b> Flur. Er ist lang und dunkel. Wir haben auch <b>einen</b> Garten. Ich finde <b>den</b> Garten sehr schön.</i>
                    </p>
                    <p class="pt-2"><i>Viele Grüße<br>Julia</i></p>
                </div>
                <div class="text-xs text-slate-600 font-sans pt-1 border-t border-amber-200/60">
                    <b>Dịch nghĩa:</b> <i>"Claudia thân mến, chúng mình có một ngôi nhà. Ngôi nhà của chúng mình rất cũ và có 5 phòng. Ở phía trên có một ban công. Phòng khách thì rộng, nhưng mình thấy nhà bếp quá nhỏ. Ngôi nhà có một hành lang. Nó dài và tối. Chúng mình cũng có một khu vườn. Mình thấy khu vườn đó rất đẹp. Thân ái, Julia"</i>
                </div>
            </div>

            <!-- 5 Điểm ngữ pháp đắt giá -->
            <div class="space-y-3 text-xs sm:text-sm">
                <h5 class="font-extrabold text-slate-800">5 Điểm Ngữ Pháp Cốt Lõi Được Rút Ra Từ Bức Thư:</h5>
                <ol class="space-y-2 list-decimal list-inside text-slate-700 leading-relaxed">
                    <li>
                        <b>Chuyển đổi từ lần 1 (bất định) sang lần 2 (xác định / sở hữu):</b><br>
                        <span class="pl-5 text-slate-600 block">Câu trước: <i>"wir haben <b>ein</b> Haus"</i> (nhắc lần đầu sau haben → mạo từ bất định <i>ein</i>). Câu ngay sau: <i>"<b>Unser Haus</b> ist..."</i> (ngôi nhà đã xác định, thuộc sở hữu của ngôi <i>wir</i> và đứng làm chủ ngữ của câu → dùng mạo từ sở hữu <i>Unser</i>).</span>
                    </li>
                    <li>
                        <b>Cấu trúc "es gibt + Akkusativ" (Có / Tồn tại cái gì):</b><br>
                        <span class="pl-5 text-slate-600 block"><i>"Oben gibt es <b>einen</b> Balkon."</i> → <b>oben</b> là trạng từ chỉ nơi chốn (phía trên / tầng trên, trái nghĩa với <b>unten</b>). Vì <i>der Balkon</i> là giống đực, đứng sau <i>es gibt</i> bắt buộc đổi <i>ein → <b>einen Balkon</b></i>.</span>
                    </li>
                    <li>
                        <b>Cấu trúc đánh giá "finden + Akkusativ + Tính từ":</b><br>
                        <span class="pl-5 text-slate-600 block"><i>"...aber ich finde <b>die</b> Küche <b>zu klein</b>."</i> → Căn bếp là giống cái xác định (<i>die Küche</i>), giữ nguyên ở Akkusativ. Phó từ <b>zu + tính từ</b> (<i>zu klein, zu teuer, zu laut</i>) mang sắc thái phàn nàn: "quá mức mong muốn".</span>
                    </li>
                    <li>
                        <b>Đại từ nhân xưng thay thế danh từ theo giống (er / sie / es):</b><br>
                        <span class="pl-5 text-slate-600 block"><i>"Das Haus hat <b>einen Flur</b>. <b>Er</b> ist lang und dunkel."</i> → Đại từ <b>Er</b> ở câu sau thay thế trực tiếp cho danh từ giống đực <i>der Flur</i> (trong tiếng Đức: <i>der → er, die → sie, das → es</i>).</span>
                    </li>
                    <li>
                        <b>Sự biến đổi kinh điển: "einen Garten" (lần 1) → "den Garten" (lần 2):</b><br>
                        <span class="pl-5 text-slate-600 block">Lần 1: <i>"Wir haben auch <b>einen</b> Garten"</i> (mới giới thiệu sau haben → bất định <i>einen</i>). Lần 2: <i>"Ich finde <b>den</b> Garten sehr schön"</i> (khu vườn đã xác định sau finden → xác định <i>den</i>).</span>
                    </li>
                </ol>
            </div>
        </div>

        <!-- HỌC PHẦN 4: HỆ THỐNG MẠO TỪ SỞ HỮU (POSSESSIVARTIKEL) THEO 9 NGÔI & 4 GIỐNG -->
        <div class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-5">
            <div class="flex items-center gap-3">
                <span class="w-8 h-8 rounded-xl bg-teal-100 text-teal-700 flex items-center justify-center font-bold text-sm">4</span>
                <h4 class="text-lg font-bold text-slate-900">Bảng Ma Trận Toàn Diện: Mạo Từ Sở Hữu Theo 9 Ngôi Nhân Xưng (Cách 1 – Nominativ)</h4>
            </div>

            <p class="text-xs sm:text-sm text-slate-600">
                Để chia mạo từ sở hữu, người học thực hiện 2 bước: <b>(1) Chọn gốc sở hữu</b> theo người sở hữu; <b>(2) Gắn đuôi</b> theo Giống, Số và Cách của danh từ đứng ngay sau nó (giống hệt cách gắn đuôi của từ phủ định <i>kein-</i>).
            </p>

            <!-- BẢNG MA TRẬN 9 NGÔI Ở NOMINATIV (CÁCH 1) -->
            <div class="overflow-x-auto rounded-2xl border border-slate-200 shadow-xs">
                <table class="w-full text-left text-xs sm:text-sm">
                    <thead class="bg-slate-100 text-slate-800 font-bold border-b border-slate-200">
                        <tr>
                            <th class="p-3">Ngôi nhân xưng</th>
                            <th class="p-3">Gốc sở hữu</th>
                            <th class="p-3">Giống Đực (der)</th>
                            <th class="p-3">Giống Trung (das)</th>
                            <th class="p-3 text-rose-700">Giống Cái (die) (+e)</th>
                            <th class="p-3 text-purple-700">Số Nhiều (Pl.) (+e)</th>
                        </tr>
                    </thead>
                    <tbody class="divide-y divide-slate-100">
                        <tr>
                            <td class="p-3 font-bold">ich (tôi)</td>
                            <td class="p-3 font-mono text-indigo-600">mein-</td>
                            <td class="p-3">mein Garten</td>
                            <td class="p-3">mein Haus</td>
                            <td class="p-3 font-bold text-rose-700">meine Wohnung</td>
                            <td class="p-3 font-bold text-purple-700">meine Kinder</td>
                        </tr>
                        <tr class="bg-slate-50/50">
                            <td class="p-3 font-bold">du (bạn)</td>
                            <td class="p-3 font-mono text-indigo-600">dein-</td>
                            <td class="p-3">dein Garten</td>
                            <td class="p-3">dein Haus</td>
                            <td class="p-3 font-bold text-rose-700">deine Wohnung</td>
                            <td class="p-3 font-bold text-purple-700">deine Kinder</td>
                        </tr>
                        <tr>
                            <td class="p-3 font-bold">er / es (anh ấy / nó)</td>
                            <td class="p-3 font-mono text-indigo-600">sein-</td>
                            <td class="p-3">sein Garten</td>
                            <td class="p-3">sein Haus</td>
                            <td class="p-3 font-bold text-rose-700">seine Wohnung</td>
                            <td class="p-3 font-bold text-purple-700">seine Kinder</td>
                        </tr>
                        <tr class="bg-slate-50/50">
                            <td class="p-3 font-bold">sie (cô ấy)</td>
                            <td class="p-3 font-mono text-indigo-600">ihr-</td>
                            <td class="p-3">ihr Garten</td>
                            <td class="p-3">ihr Haus</td>
                            <td class="p-3 font-bold text-rose-700">ihre Wohnung</td>
                            <td class="p-3 font-bold text-purple-700">ihre Kinder</td>
                        </tr>
                        <tr>
                            <td class="p-3 font-bold">wir (chúng tôi)</td>
                            <td class="p-3 font-mono text-indigo-600">unser-</td>
                            <td class="p-3">unser Garten</td>
                            <td class="p-3">unser Haus</td>
                            <td class="p-3 font-bold text-rose-700">unsere Wohnung</td>
                            <td class="p-3 font-bold text-purple-700">unsere Kinder</td>
                        </tr>
                        <tr class="bg-amber-50/60">
                            <td class="p-3 font-bold text-amber-900">ihr (các bạn) ⚠️</td>
                            <td class="p-3 font-mono text-amber-700 font-bold">euer-</td>
                            <td class="p-3 font-mono">euer Garten</td>
                            <td class="p-3 font-mono">euer Haus</td>
                            <td class="p-3 font-mono font-bold text-rose-700 bg-amber-100/60">eure Wohnung (bỏ e)</td>
                            <td class="p-3 font-mono font-bold text-purple-700 bg-amber-100/60">eure Kinder (bỏ e)</td>
                        </tr>
                        <tr>
                            <td class="p-3 font-bold">sie (họ)</td>
                            <td class="p-3 font-mono text-indigo-600">ihr-</td>
                            <td class="p-3">ihr Garten</td>
                            <td class="p-3">ihr Haus</td>
                            <td class="p-3 font-bold text-rose-700">ihre Wohnung</td>
                            <td class="p-3 font-bold text-purple-700">ihre Kinder</td>
                        </tr>
                        <tr class="bg-indigo-50/40">
                            <td class="p-3 font-bold text-indigo-900">Sie (Ngài / Các Ngài) ⭐</td>
                            <td class="p-3 font-mono font-bold text-indigo-700">Ihr- (VIẾT HOA)</td>
                            <td class="p-3 font-mono">Ihr Garten</td>
                            <td class="p-3 font-mono">Ihr Haus</td>
                            <td class="p-3 font-mono font-bold text-rose-700">Ihre Wohnung</td>
                            <td class="p-3 font-mono font-bold text-purple-700">Ihre Kinder</td>
                        </tr>
                    </tbody>
                </table>
            </div>

            <!-- LƯU Ý ĐẶC BIỆT KHI SANG AKKUSATIV -->
            <div class="p-4 rounded-2xl bg-rose-50 border border-rose-200 text-xs sm:text-sm space-y-2">
                <span class="font-extrabold text-rose-900 block">🚨 Khi Đứng Ở Tân Ngữ Akkusativ (Sau haben, finden, suchen, brauchen, kaufen...):</span>
                <p class="text-slate-800">
                    Chỉ duy nhất cột <b>Giống Đực (der)</b> thêm đuôi <b>-en</b>: <i>meinen Garten, deinen Garten, seinen Garten, ihren Garten, unseren Garten, <b>euren Garten (bỏ e)</b>, Ihren Garten</i>. Các cột Giống Trung, Giống Cái và Số Nhiều giữ nguyên 100% như bảng Nominativ trên!
                </p>
            </div>
        </div>

        <!-- HỌC PHẦN 5: TỪ VỰNG ĐỒ NỘI THẤT & 9 CẶP TÍNH TỪ ĐỐI LẬP (MÖBEL & ADJEKTIVE) -->
        <div class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-5">
            <div class="flex items-center gap-3">
                <span class="w-8 h-8 rounded-xl bg-orange-100 text-orange-700 flex items-center justify-center font-bold text-sm">5</span>
                <h4 class="text-lg font-bold text-slate-900">Đồ Nội Thất (Möbel) & 9 Cặp Tính Từ Đối Lập (Gegenteile)</h4>
            </div>

            <!-- Bảng Đồ Nội Thất -->
            <div class="overflow-x-auto rounded-2xl border border-slate-200 shadow-xs">
                <table class="w-full text-left text-xs sm:text-sm">
                    <thead class="bg-slate-100 text-slate-800 font-bold border-b border-slate-200">
                        <tr>
                            <th class="p-3">Giống</th>
                            <th class="p-3">Danh từ Nominativ</th>
                            <th class="p-3">Số nhiều (Plural)</th>
                            <th class="p-3">Dạng Akkusativ (sau haben / finden...)</th>
                            <th class="p-3">Nghĩa tiếng Việt</th>
                        </tr>
                    </thead>
                    <tbody class="divide-y divide-slate-100">
                        <tr class="bg-blue-50/20">
                            <td class="p-3 font-bold text-blue-700">🔵 Đực</td>
                            <td class="p-3 font-bold">der Schrank</td>
                            <td class="p-3 text-slate-500">die Schränke</td>
                            <td class="p-3 font-mono font-bold text-rose-700">einen Schrank / den Schrank</td>
                            <td class="p-3">Tủ quần áo / Tủ đồ</td>
                        </tr>
                        <tr class="bg-blue-50/20">
                            <td class="p-3 font-bold text-blue-700">🔵 Đực</td>
                            <td class="p-3 font-bold">der Kühlschrank</td>
                            <td class="p-3 text-slate-500">die Kühlschränke</td>
                            <td class="p-3 font-mono font-bold text-rose-700">einen Kühlschrank / den Kühlschrank</td>
                            <td class="p-3">Tủ lạnh (kühl + Schrank)</td>
                        </tr>
                        <tr class="bg-blue-50/20">
                            <td class="p-3 font-bold text-blue-700">🔵 Đực</td>
                            <td class="p-3 font-bold">der Tisch</td>
                            <td class="p-3 text-slate-500">die Tische</td>
                            <td class="p-3 font-mono font-bold text-rose-700">einen Tisch / den Tisch</td>
                            <td class="p-3">Cái bàn (Schreibtisch: bàn học)</td>
                        </tr>
                        <tr class="bg-blue-50/20">
                            <td class="p-3 font-bold text-blue-700">🔵 Đực</td>
                            <td class="p-3 font-bold">der Stuhl</td>
                            <td class="p-3 text-slate-500">die Stühle</td>
                            <td class="p-3 font-mono font-bold text-rose-700">einen Stuhl / den Stuhl</td>
                            <td class="p-3">Cái ghế (biến âm u → ü + -e)</td>
                        </tr>
                        <tr class="bg-blue-50/20">
                            <td class="p-3 font-bold text-blue-700">🔵 Đực</td>
                            <td class="p-3 font-bold">der Fernseher</td>
                            <td class="p-3 text-slate-500">die Fernseher</td>
                            <td class="p-3 font-mono font-bold text-rose-700">einen Fernseher / den Fernseher</td>
                            <td class="p-3">Chiếc tivi</td>
                        </tr>
                        <tr class="bg-blue-50/20">
                            <td class="p-3 font-bold text-blue-700">🔵 Đực</td>
                            <td class="p-3 font-bold">der Teppich</td>
                            <td class="p-3 text-slate-500">die Teppiche</td>
                            <td class="p-3 font-mono font-bold text-rose-700">einen Teppich / den Teppich</td>
                            <td class="p-3">Tấm thảm (đuôi -ich thường là der)</td>
                        </tr>
                        <tr class="bg-blue-50/20">
                            <td class="p-3 font-bold text-blue-700">🔵 Đực</td>
                            <td class="p-3 font-bold">der Spiegel</td>
                            <td class="p-3 text-slate-500">die Spiegel</td>
                            <td class="p-3 font-mono font-bold text-rose-700">einen Spiegel / den Spiegel</td>
                            <td class="p-3">Cái gương</td>
                        </tr>
                        <tr class="bg-rose-50/20">
                            <td class="p-3 font-bold text-rose-700">🔴 Cái</td>
                            <td class="p-3 font-bold">die Lampe</td>
                            <td class="p-3 text-slate-500">die Lampen</td>
                            <td class="p-3 font-mono font-bold text-slate-700">eine Lampe / die Lampe</td>
                            <td class="p-3">Cây đèn</td>
                        </tr>
                        <tr class="bg-rose-50/20">
                            <td class="p-3 font-bold text-rose-700">🔴 Cái</td>
                            <td class="p-3 font-bold">die Spüle</td>
                            <td class="p-3 text-slate-500">die Spülen</td>
                            <td class="p-3 font-mono font-bold text-slate-700">eine Spüle / die Spüle</td>
                            <td class="p-3">Bồn rửa bát</td>
                        </tr>
                        <tr class="bg-emerald-50/20">
                            <td class="p-3 font-bold text-emerald-700">🟢 Trung</td>
                            <td class="p-3 font-bold">das Bett</td>
                            <td class="p-3 text-slate-500">die Betten</td>
                            <td class="p-3 font-mono font-bold text-slate-700">ein Bett / das Bett</td>
                            <td class="p-3">Chiếc giường</td>
                        </tr>
                        <tr class="bg-emerald-50/20">
                            <td class="p-3 font-bold text-emerald-700">🟢 Trung</td>
                            <td class="p-3 font-bold">das Regal / Bücherregal</td>
                            <td class="p-3 text-slate-500">die Regale / die Bücherregale</td>
                            <td class="p-3 font-mono font-bold text-slate-700">ein Regal / das Regal • ein Bücherregal / das Bücherregal</td>
                            <td class="p-3">Cái giá / Kệ sách</td>
                        </tr>
                        <tr class="bg-emerald-50/20">
                            <td class="p-3 font-bold text-emerald-700">🟢 Trung</td>
                            <td class="p-3 font-bold">das Sofa</td>
                            <td class="p-3 text-slate-500">die Sofas</td>
                            <td class="p-3 font-mono font-bold text-slate-700">ein Sofa / das Sofa</td>
                            <td class="p-3">Ghế sofa</td>
                        </tr>
                        <tr class="bg-purple-50/20">
                            <td class="p-3 font-bold text-purple-700">🟣 Số nhiều</td>
                            <td class="p-3 font-bold">die Möbel</td>
                            <td class="p-3 text-slate-500">die Möbel (Pl.)</td>
                            <td class="p-3 font-mono font-bold text-slate-700">Möbel / die Möbel</td>
                            <td class="p-3">Đồ nội thất (thường chỉ dùng ở số nhiều; 1 món đồ = das Möbelstück)</td>
                        </tr>
                    </tbody>
                </table>
            </div>

            <!-- Bảng 9 cặp tính từ đối lập -->
            <div class="space-y-3 pt-2">
                <h5 class="text-sm font-extrabold text-slate-800 uppercase tracking-wider">9 Cặp Tính Từ Đối Lập Miêu Tả Nhà Cửa (Gegenteile):</h5>
                <div class="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-3 text-xs sm:text-sm">
                    <div class="p-3 rounded-xl bg-slate-50 border border-slate-200"><b>hell</b> (sáng) >< <b>dunkel</b> (tối)</div>
                    <div class="p-3 rounded-xl bg-slate-50 border border-slate-200"><b>groß</b> (lớn/rộng) >< <b>klein</b> (nhỏ/hẹp)</div>
                    <div class="p-3 rounded-xl bg-slate-50 border border-slate-200"><b>ruhig</b> (yên tĩnh - phòng/nhà) / <b>leise</b> (nhỏ tiếng) >< <b>laut</b> (ồn ào / to tiếng)</div>
                    <div class="p-3 rounded-xl bg-slate-50 border border-slate-200"><b>lang</b> (dài) >< <b>kurz</b> (ngắn)</div>
                    <div class="p-3 rounded-xl bg-slate-50 border border-slate-200"><b>neu</b> (mới) >< <b>alt</b> (cũ/cổ)</div>
                    <div class="p-3 rounded-xl bg-slate-50 border border-slate-200"><b>billig / günstig</b> (rẻ) >< <b>teuer</b> (đắt)</div>
                    <div class="p-3 rounded-xl bg-slate-50 border border-slate-200"><b>schön</b> (đẹp) >< <b>hässlich</b> (xấu)</div>
                    <div class="p-3 rounded-xl bg-slate-50 border border-slate-200"><b>modern</b> (hiện đại) >< <b>altmodisch</b> (lỗi thời / kiểu cũ)</div>
                    <div class="p-3 rounded-xl bg-slate-50 border border-slate-200"><b>gemütlich</b> (ấm cúng) >< <b>ungemütlich</b> (không ấm cúng, khó chịu)</div>
                </div>
            </div>
        </div>

        <!-- HỌC PHẦN 6: BÀI DỊCH MẪU MIÊU TẢ NGÔI NHÀ CỦA TÔI (THEO SÁT BẢNG VIẾT) -->
        <div class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-5">
            <div class="flex items-center gap-3">
                <span class="w-8 h-8 rounded-xl bg-emerald-100 text-emerald-700 flex items-center justify-center font-bold text-sm">6</span>
                <h4 class="text-lg font-bold text-slate-900">Bài Dịch Mẫu Miêu Tả Ngôi Nhà Của Tôi (5 Câu Cốt Lõi Trên Bảng)</h4>
            </div>

            <p class="text-xs sm:text-sm text-slate-600">
                Đây là bài tập dịch tổng hợp toàn bộ các kỹ năng ngữ pháp của Bài 4 (kết hợp mạo từ sở hữu, động từ <i>sein + tính từ</i>, và ngoại động từ <i>haben + Akkusativ</i>):
            </p>

            <div class="space-y-3 text-xs sm:text-sm">
                <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 space-y-1.5">
                    <div class="font-bold text-slate-900">Câu 1: "Tôi có một ngôi nhà. Ngôi nhà của tôi có 4 phòng và 1 phòng bếp: 1 phòng khách, 2 phòng ngủ, 1 phòng làm việc và 1 phòng bếp."</div>
                    <div class="font-mono text-indigo-700 font-bold">→ Ich habe ein Haus. Mein Haus hat vier Zimmer und eine Küche: ein Wohnzimmer, zwei Schlafzimmer, ein Arbeitszimmer und eine Küche.</div>
                    <div class="text-xs text-slate-500">Phân tích: das Haus đứng sau habe (Akkusativ) → ein Haus; làm chủ ngữ (Nominativ) → Mein Haus; die Küche (giống cái) tách riêng với 4 phòng ở (Zimmer) → vier Zimmer und eine Küche.</div>
                </div>

                <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 space-y-1.5">
                    <div class="font-bold text-slate-900">Câu 2: "Phòng khách của tôi thì sáng và hiện đại. Nó có 1 Tivi và 1 giá sách."</div>
                    <div class="font-mono text-indigo-700 font-bold">→ Mein Wohnzimmer ist hell und modern. Es hat einen Fernseher und ein Bücherregal.</div>
                    <div class="text-xs text-slate-500">Phân tích: Đại từ 'Es' thay cho das Wohnzimmer; der Fernseher (giống đực) sau hat đổi thành 'einen Fernseher'; das Bücherregal giữ nguyên 'ein'.</div>
                </div>

                <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 space-y-1.5">
                    <div class="font-bold text-slate-900">Câu 3: "Phòng ngủ của tôi thì ấm cúng và có 1 giường."</div>
                    <div class="font-mono text-indigo-700 font-bold">→ Mein Schlafzimmer ist gemütlich und hat ein Bett.</div>
                    <div class="text-xs text-slate-500">Phân tích: das Schlafzimmer → Mein; das Bett (giống trung) đứng sau hat → ein Bett.</div>
                </div>

                <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 space-y-1.5">
                    <div class="font-bold text-slate-900">Câu 4: "Phòng làm việc của tôi thì nhỏ nhưng sáng. Nó có 1 bàn và 1 ghế."</div>
                    <div class="font-mono text-indigo-700 font-bold">→ Mein Arbeitszimmer ist klein, aber hell. Es hat einen Tisch und einen Stuhl.</div>
                    <div class="text-xs text-slate-500">Phân tích: Liên từ aber nối 2 tính từ trái nghĩa; Cả der Tisch và der Stuhl đều là giống đực nên sau hat đổi thành 'einen Tisch und einen Stuhl'.</div>
                </div>

                <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 space-y-1.5">
                    <div class="font-bold text-slate-900">Câu 5: "Phòng bếp của tôi thì nhỏ và đẹp."</div>
                    <div class="font-mono text-indigo-700 font-bold">→ Meine Küche ist klein und schön.</div>
                    <div class="text-xs text-slate-500">Phân tích: die Küche là giống cái (die) nên mạo từ sở hữu làm chủ ngữ bắt buộc phải có đuôi -e: Meine Küche.</div>
                </div>
            </div>
        </div>

        <!-- HỌC PHẦN 7: TỔNG KẾT & MẸO GHI NHỚ PHẢN XẠ NHANH A1 -->
        <div class="p-6 rounded-3xl bg-indigo-50/60 border border-indigo-200 shadow-sm space-y-4 text-xs sm:text-sm">
            <div class="flex items-center gap-3">
                <span class="w-8 h-8 rounded-xl bg-indigo-200 text-indigo-800 flex items-center justify-center font-bold text-sm">7</span>
                <h4 class="text-lg font-bold text-indigo-950">Mẹo Ghi Nhớ Nhanh & Tránh 4 Cạm Bẫy Phổ Biến</h4>
            </div>

            <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-slate-700">
                <div class="p-4 rounded-2xl bg-white border border-indigo-100 space-y-2">
                    <b class="text-indigo-900">1. Động từ "sein" KHÔNG BAO GIỜ đi với Akkusativ:</b>
                    <p class="text-xs">Sau <i>ist / sind / war / waren</i> luôn là Nominativ: <i>"Das ist <b>ein</b> Garten"</i> (chứ không bao giờ là <i>einen</i>).</p>
                </div>
                <div class="p-4 rounded-2xl bg-white border border-indigo-100 space-y-2">
                    <b class="text-indigo-900">2. Cấu trúc "es gibt" LUÔN LUÔN đòi hỏi Akkusativ:</b>
                    <p class="text-xs">Dù dịch là "có", sau <i>es gibt</i> giống đực luôn là <b>einen / keinen / den</b>: <i>"Oben gibt es <b>einen</b> Balkon"</i>.</p>
                </div>
                <div class="p-4 rounded-2xl bg-white border border-indigo-100 space-y-2">
                    <b class="text-indigo-900">3. Ngôi "ihr" khi thêm đuôi phải rụng chữ "e" ở giữa:</b>
                    <p class="text-xs">Không viết <i>euere / eueren</i> mà phải viết là <b>eure</b> và <b>euren</b>.</p>
                </div>
                <div class="p-4 rounded-2xl bg-white border border-indigo-100 space-y-2">
                    <b class="text-indigo-900">4. Tính từ đứng sau "sein" & "finden" giữ nguyên không chia đuôi:</b>
                    <p class="text-xs"><i>"Ich finde den Garten <b>schön</b>"</i>, <i>"Die Küche ist <b>klein</b>"</i> (không thêm đuôi -e hay -en ở cuối tính từ).</p>
                </div>
            </div>
        </div>
    </div>
    """


def build_b4_vocabs(lesson_id):
    return [
        (lesson_id, "Garten", "der", "khu vườn (Pl: die Gärten)", "Wir haben einen Garten. Ich finde den Garten sehr schön. (Chúng tôi có một khu vườn. Tôi thấy khu vườn rất đẹp.)"),
        (lesson_id, "Balkon", "der", "ban công (Pl: die Balkone)", "Oben gibt es einen Balkon. (Ở phía trên có một ban công.)"),
        (lesson_id, "Flur", "der", "hành lang (Pl: die Flure)", "Das Haus hat einen Flur. Er ist lang und dunkel. (Ngôi nhà có một hành lang. Nó dài và tối.)"),
        (lesson_id, "Keller", "der", "tầng hầm (Pl: die Keller)", "Die Wohnung hat einen Keller. (Căn hộ có một tầng hầm.)"),
        (lesson_id, "Stock", "der", "tầng lầu (Pl: die Stockwerke; ghi chú: der erste Stock = lầu 1 (tầng 2 theo cách đếm Việt Nam); die Stöcke = những cây gậy (nghĩa khác))", "Die Wohnung liegt im ersten Stock. (Căn hộ nằm ở lầu 1 / tầng 2.)"),
        (lesson_id, "Wohnung", "die", "căn hộ (Pl: die Wohnungen)", "Wir suchen eine Wohnung in Berlin. (Chúng tôi đang tìm một căn hộ ở Berlin.)"),
        (lesson_id, "Küche", "die", "phòng bếp (Pl: die Küchen)", "Ich finde die Küche zu klein. (Tôi thấy căn bếp quá nhỏ.)"),
        (lesson_id, "Garage", "die", "nhà để xe / ga-ra (Pl: die Garagen)", "Das Haus hat eine Garage. (Ngôi nhà có một nhà để xe.)"),
        (lesson_id, "Terrasse", "die", "sân hiên / hiên nhà (Pl: die Terrassen)", "Wir sitzen auf der Terrasse. (Chúng tôi ngồi trên sân hiên.)"),
        (lesson_id, "Toilette", "die", "nhà vệ sinh (Pl: die Toiletten)", "Hier gibt es keine Toiletten. (Ở đây không có nhà vệ sinh nào.)"),
        (lesson_id, "Haus", "das", "ngôi nhà (Pl: die Häuser)", "Wir haben ein Haus. Unser Haus ist sehr alt. (Chúng tôi có một ngôi nhà. Ngôi nhà của chúng tôi rất cũ.)"),
        (lesson_id, "Zimmer", "das", "căn phòng (Pl: die Zimmer)", "Unser Haus hat 5 Zimmer. (Ngôi nhà của chúng tôi có 5 phòng.)"),
        (lesson_id, "Wohnzimmer", "das", "phòng khách (Pl: die Wohnzimmer)", "Mein Wohnzimmer ist hell und modern. (Phòng khách của tôi sáng sủa và hiện đại.)"),
        (lesson_id, "Schlafzimmer", "das", "phòng ngủ (Pl: die Schlafzimmer)", "Mein Schlafzimmer ist sehr gemütlich. (Phòng ngủ của tôi rất ấm cúng.)"),
        (lesson_id, "Badezimmer", "das", "phòng tắm (Pl: die Badezimmer)", "Das Badezimmer hat ein Fenster. (Phòng tắm có một cửa sổ.)"),
        (lesson_id, "Arbeitszimmer", "das", "phòng làm việc (Pl: die Arbeitszimmer)", "Mein Arbeitszimmer ist klein, aber hell. (Phòng làm việc của tôi nhỏ nhưng sáng sủa.)"),
        (lesson_id, "Esszimmer", "das", "phòng ăn (Pl: die Esszimmer)", "Wir essen im Esszimmer. (Chúng tôi ăn cơm trong phòng ăn.)"),
        (lesson_id, "Kinderzimmer", "das", "phòng trẻ em (Pl: die Kinderzimmer)", "Das Kinderzimmer ist groß. (Phòng trẻ em rộng.)"),
        (lesson_id, "Fenster", "das", "cửa sổ (Pl: die Fenster)", "Das Zimmer hat kein Fenster. (Căn phòng không có cửa sổ.)"),
        (lesson_id, "Wohnheim", "das", "ký túc xá (Pl: die Wohnheime)", "David wohnt im Studentenwohnheim. (David sống trong ký túc xá sinh viên.)"),
        (lesson_id, "Bad", "das", "phòng tắm (cũng: bồn tắm, việc tắm; = das Badezimmer; Pl: die Bäder)", "Im Bad gibt es einen Spiegel. (Trong phòng tắm có một cái gương.)"),
        (lesson_id, "Schrank", "der", "cái tủ (Pl: die Schränke)", "Er kauft einen Schrank. (Anh ấy mua một chiếc tủ.)"),
        (lesson_id, "Kühlschrank", "der", "tủ lạnh (Pl: die Kühlschränke)", "Die Küche hat einen Kühlschrank. (Phòng bếp có một chiếc tủ lạnh.)"),
        (lesson_id, "Tisch", "der", "cái bàn (Pl: die Tische)", "Ich brauche einen Tisch. (Tôi cần một cái bàn.)"),
        (lesson_id, "Stuhl", "der", "cái ghế (Pl: die Stühle)", "Das Arbeitszimmer hat einen Tisch und einen Stuhl. (Phòng làm việc có một cái bàn và một cái ghế.)"),
        (lesson_id, "Teppich", "der", "tấm thảm (Pl: die Teppiche)", "Das Wohnzimmer hat einen Teppich. (Phòng khách có một tấm thảm.)"),
        (lesson_id, "Spiegel", "der", "cái gương (Pl: die Spiegel)", "Im Bad gibt es einen Spiegel. (Trong phòng tắm có một cái gương.)"),
        (lesson_id, "Fernseher", "der", "chiếc tivi (Pl: die Fernseher)", "Das Wohnzimmer hat einen Fernseher. (Phòng khách có một chiếc tivi.)"),
        (lesson_id, "Lampe", "die", "cây đèn (Pl: die Lampen)", "Ich kaufe eine Lampe. (Tôi mua một cây đèn.)"),
        (lesson_id, "Spüle", "die", "bồn rửa bát (Pl: die Spülen)", "Die Küche hat eine Spüle. (Phòng bếp có một bồn rửa bát.)"),
        (lesson_id, "Bett", "das", "chiếc giường (Pl: die Betten)", "Mein Schlafzimmer hat ein Bett. (Phòng ngủ của tôi có một chiếc giường.)"),
        (lesson_id, "Regal", "das", "cái kệ / giá (Pl: die Regale)", "Wir haben ein Regal. (Chúng tôi có một cái kệ.)"),
        (lesson_id, "Bücherregal", "das", "kệ sách / giá sách (Pl: die Bücherregale)", "Das Wohnzimmer hat ein Bücherregal. (Phòng khách có một chiếc kệ sách.)"),
        (lesson_id, "Sofa", "das", "ghế sofa (Pl: die Sofas)", "Ich finde das Sofa ein bisschen altmodisch. (Tôi thấy chiếc ghế sofa hơi lỗi thời một chút.)"),
        (lesson_id, "Möbel", "die (Pl.)", "đồ nội thất (thường chỉ dùng ở số nhiều; 1 món đồ = das Möbelstück)", "Die Möbel sind neu. (Đồ nội thất thì mới.)"),
        (lesson_id, "hell", "Tính từ", "sáng sủa", "Mein Arbeitszimmer ist hell. (Phòng làm việc của tôi sáng sủa.)"),
        (lesson_id, "dunkel", "Tính từ", "tối tăm", "Der Flur ist dunkel. (Hành lang thì tối tăm.)"),
        (lesson_id, "groß", "Tính từ", "to, lớn, rộng", "Das Wohnzimmer ist groß. (Phòng khách thì rộng lớn.)"),
        (lesson_id, "klein", "Tính từ", "nhỏ, hẹp", "Die Küche ist zu klein. (Căn bếp thì quá nhỏ.)"),
        (lesson_id, "ruhig", "Tính từ", "yên tĩnh, thanh bình", "Mein Zimmer ist sehr ruhig. (Phòng của tôi rất yên tĩnh.)"),
        (lesson_id, "leise", "Tính từ", "nhỏ tiếng, êm ái", "Die Musik ist sehr leise. (Âm nhạc rất nhỏ tiếng / êm dịu.)"),
        (lesson_id, "laut", "Tính từ", "ồn ào, ầm ĩ", "Die Straße ist sehr laut. (Con đường thì rất ồn ào.)"),
        (lesson_id, "lang", "Tính từ", "dài", "Der Flur ist lang und dunkel. (Hành lang thì dài và tối.)"),
        (lesson_id, "kurz", "Tính từ", "ngắn", "Der Weg ist kurz. (Quãng đường thì ngắn.)"),
        (lesson_id, "neu", "Tính từ", "mới", "Die Möbel sind neu. (Đồ nội thất thì mới.)"),
        (lesson_id, "alt", "Tính từ", "cũ, lâu năm, già", "Unser Haus ist sehr alt. (Ngôi nhà của chúng tôi rất cũ.)"),
        (lesson_id, "billig", "Tính từ", "rẻ", "Das Zimmer hier ist billig. (Căn phòng ở đây thì rẻ.)"),
        (lesson_id, "günstig", "Tính từ", "giá phải chăng, hợp lý", "Die Wohnung ist hell und günstig. (Căn hộ vừa sáng sủa vừa có giá phải chăng.)"),
        (lesson_id, "teuer", "Tính từ", "đắt đỏ", "Die Wohnung ist teuer. (Căn hộ thì đắt đỏ.)"),
        (lesson_id, "schön", "Tính từ", "đẹp", "Ich finde den Garten schön. (Tôi thấy khu vườn đẹp.)"),
        (lesson_id, "hässlich", "Tính từ", "xấu xí", "Der alte Schrank ist hässlich. (Chiếc tủ cũ thì xấu xí.)"),
        (lesson_id, "modern", "Tính từ", "hiện đại", "Das Wohnzimmer ist modern. (Phòng khách thì hiện đại.)"),
        (lesson_id, "altmodisch", "Tính từ", "lỗi thời, kiểu cũ", "Ich finde das Sofa ein bisschen altmodisch. (Tôi thấy chiếc ghế sofa hơi lỗi thời một chút.)"),
        (lesson_id, "gemütlich", "Tính từ", "ấm cúng, thoải mái", "Mein Schlafzimmer ist gemütlich. (Phòng ngủ của tôi thì ấm cúng.)"),
        (lesson_id, "ungemütlich", "Tính từ", "không ấm cúng, khó chịu", "Der Flur ist dunkel und ungemütlich. (Hành lang tối và không ấm cúng.)"),
        (lesson_id, "finden", "Động từ", "thấy, nhận thấy (+ Akkusativ)", "Ich finde den Garten sehr schön. (Tôi thấy khu vườn rất đẹp.)"),
        (lesson_id, "brauchen", "Động từ", "cần (+ Akkusativ)", "Ich brauche einen Tisch và/und... -> Ich brauche einen Tisch und einen Stuhl. (Tôi cần một cái bàn và một cái ghế.)") if False else (lesson_id, "brauchen", "Động từ", "cần (+ Akkusativ)", "Ich brauche einen Tisch und einen Stuhl. (Tôi cần một cái bàn và một cái ghế.)"),
        (lesson_id, "suchen", "Động từ", "tìm kiếm (+ Akkusativ)", "Wir suchen eine Wohnung in Berlin. (Chúng tôi đang tìm một căn hộ ở Berlin.)"),
        (lesson_id, "kaufen", "Động từ", "mua (+ Akkusativ)", "Er kauft einen Schrank und eine Lampe. (Anh ấy mua một chiếc tủ và một cây đèn.)")
    ]


def build_b4_exercises_125(lesson_id: int) -> list[tuple]:
    """
    Xây dựng trọn vẹn 125 bài tập độc nhất thuộc 16 dạng chuẩn Đặc tả kỹ thuật Bài 4:
    14 + 14 + 6 + 6 + 6 + 10 + 10 + 8 + 8 + 8 + 5 + 8 + 6 + 4 + 6 + 6 = 125.
    """
    exs: list[tuple] = []

    def add_ex(
        q_num: int,
        ex_type: str,
        prompt_body: str,
        options,
        ans: str,
        exp: str,
        extra: dict,
        xp: int = 15,
    ) -> None:
        ext_copy = dict(extra)
        if options and isinstance(options, list):
            try:
                ext_copy["correct_option_index"] = options.index(ans)
            except ValueError:
                pass
        opts_json = json.dumps(options, ensure_ascii=False) if options else None
        extra_json = json.dumps(ext_copy, ensure_ascii=False)
        exs.append((
            lesson_id,
            ex_type,
            f"Câu {q_num}: {prompt_body}",
            opts_json,
            ans,
            exp,
            xp,
            extra_json,
        ))

    def fmt_tr_b4(vi_sent: str, de_sent: str) -> str:
        vi_clean = vi_sent.strip()
        if vi_clean and vi_clean[-1] not in ".!?":
            vi_clean += "."
        return f"{vi_clean} ({de_sent.strip()})"

    # =========================================================================
    # NHÓM 1: TRẮC NGHIỆM (trac_nghiem — Câu 1 -> 14)
    # =========================================================================
    mc_specs = [
        (1, "Chọn mạo từ đúng: \"Das ist ___ Kühlschrank.\"", ["ein", "einen", "den", "eine"], "ein",
         "Đó là một chiếc tủ lạnh.",
         "Động từ `sein` (`ist`) luôn đi với Cách 1 (Nominativ), nên `der Kühlschrank` dùng `ein` (không đổi sang `einen`).",
         "Das ist ein Kühlschrank."),
        (2, "Chọn mạo từ đúng: \"Oben gibt es ___ Balkon.\"", ["ein", "der", "eine", "einen"], "einen",
         "Ở phía trên có một ban công.",
         "Cấu trúc `es gibt` luôn đi với Cách 4 (Akkusativ); `der Balkon` (giống đực) đổi `ein` → `einen`.",
         "Oben gibt es einen Balkon."),
        (3, "Chọn mạo từ đúng: \"Ich finde ___ Garten sehr schön.\"", ["die", "den", "der", "das"], "den",
         "Tôi thấy khu vườn đó rất đẹp.",
         "`finden` đòi hỏi Akkusativ; `der Garten` (giống đực) đổi `der` → `den`.",
         "Ich finde den Garten sehr schön."),
        (4, "Chọn mạo từ đúng: \"Das Wohnzimmer ist groß, aber ich finde ___ Küche zu klein.\"", ["den", "der", "die", "das"], "die",
         "Phòng khách thì rộng, nhưng tôi thấy phòng bếp quá nhỏ.",
         "`die Küche` là giống cái, ở Akkusativ mạo từ `die` giữ nguyên.",
         "Das Wohnzimmer ist groß, aber ich finde die Küche zu klein."),
        (5, "Chọn mạo từ đúng: \"Ich brauche ___ Bett für mein Schlafzimmer.\"", ["ein", "einen", "eine", "den"], "ein",
         "Tôi cần một chiếc giường cho phòng ngủ của tôi.",
         "`das Bett` là giống trung, ở Akkusativ mạo từ bất định `ein` giữ nguyên.",
         "Ich brauche ein Bett für mein Schlafzimmer."),
        (6, "Chọn từ phủ định đúng: \"Wir kaufen ___ Fernseher. Er ist zu teuer.\"", ["kein", "keine", "keinen", "nicht"], "keinen",
         "Chúng tôi không mua tivi. Nó quá đắt.",
         "`der Fernseher` (giống đực) đứng sau `kaufen` (Akkusativ) → phủ định bằng `keinen`.",
         "Wir kaufen keinen Fernseher. Er ist zu teuer."),
        (7, "Chọn từ phủ định đúng: \"Hier gibt es ___ Toiletten.\"", ["kein", "keinen", "nicht", "keine"], "keine",
         "Ở đây không có nhà vệ sinh nào.",
         "`die Toiletten` là danh từ số nhiều → phủ định ở Akkusativ dùng `keine`.",
         "Hier gibt es keine Toiletten."),
        (8, "Chọn đại từ thay thế cho `Flur`: \"Das Haus hat einen Flur. ___ ist lang und dunkel.\"", ["Es", "Er", "Ihn", "Sie"], "Er",
         "Ngôi nhà có một hành lang. Nó dài và tối.",
         "Thay thế chủ ngữ cho danh từ giống đực `der Flur` dùng `er` (viết hoa đầu câu: `Er`).",
         "Das Haus hat einen Flur. Er ist lang und dunkel."),
        (9, "Chọn đại từ thay thế cho `Lampe`: \"Ich kaufe eine Lampe. ___ ist modern und günstig.\"", ["Er", "Es", "Sie", "Ihr"], "Sie",
         "Tôi mua một cây đèn. Nó hiện đại và giá phải chăng.",
         "Thay thế chủ ngữ cho danh từ giống cái `die Lampe` dùng `sie` (viết hoa đầu câu: `Sie`).",
         "Ich kaufe eine Lampe. Sie ist modern und günstig."),
        (10, "Chọn mạo từ sở hữu đúng: \"Sind das ___ Kinder, Maria und Lukas?\" (nói chuyện với 2 người bạn)", ["euren", "eurer", "euer", "eure"], "eure",
         "Maria và Lukas, đó có phải là các con của hai bạn không?",
         "Ngôi `ihr` có gốc `euer-`; khi thêm `-e` cho số nhiều (`Kinder`), dạng chuẩn thường dùng lược chữ `e` ở giữa → `eure`.",
         "Sind das eure Kinder, Maria und Lukas?"),
        (11, "Chọn mạo từ sở hữu đúng: \"Maria und Lukas, ich finde ___ Garten sehr schön!\"", ["eure", "euer", "euren", "deinen"], "euren",
         "Maria và Lukas ơi, mình thấy khu vườn của hai bạn rất đẹp!",
         "`der Garten` (giống đực) ở Akkusativ sau `finden` + ngôi `ihr` (`euer-` + `-en`), dạng chuẩn thường dùng lược chữ `e` → `euren`.",
         "Maria und Lukas, ich finde euren Garten sehr schön!"),
        (12, "Chọn mạo từ sở hữu đúng: \"Das ist Anna. Sie sucht ___ Spiegel.\" (gương của cô ấy)", ["seinen", "ihren", "ihr", "ihre"], "ihren",
         "Đây là Anna. Cô ấy đang tìm chiếc gương của cô ấy.",
         "Chủ sở hữu là Anna (`sie` → `ihr-`), `der Spiegel` (giống đực) ở Akkusativ sau `suchen` → `ihren`.",
         "Das ist Anna. Sie sucht ihren Spiegel."),
        (13, "Chọn mạo từ sở hữu đúng: \"Das ist Peter. ___ Wohnung liegt im ersten Stock.\" (căn hộ của anh ấy)", ["Seine", "Ihre", "Sein", "Seinen"], "Seine",
         "Đây là Peter. Căn hộ của anh ấy nằm ở lầu 1 (miền Bắc gọi là tầng 2).",
         "Chủ sở hữu là Peter (`er` → `sein-`), `die Wohnung` (giống cái) làm chủ ngữ Nominativ → `Seine`.",
         "Das ist Peter. Seine Wohnung liegt im ersten Stock."),
        (14, "Chọn mạo từ sở hữu lịch sự đúng: \"Herr Müller, ich finde ___ Schrank sehr modern.\"", ["Ihr", "Ihre", "deinen", "Ihren"], "Ihren",
         "Ông Müller, tôi thấy chiếc tủ của ông rất hiện đại.",
         "Ngôi lịch sự `Sie` luôn viết hoa `Ihr-`; `der Schrank` (giống đực) ở Akkusativ sau `finden` → `Ihren`.",
         "Herr Müller, ich finde Ihren Schrank sehr modern."),
    ]
    for qn, prm, opts, ans, tr, exp, spk in mc_specs:
        add_ex(qn, "trac_nghiem", prm, opts, ans, exp, {"translation": fmt_tr_b4(tr, spk), "audio_text": spk})

    # =========================================================================
    # NHÓM 2: ĐIỀN KHUYẾT — 1 CHỖ TRỐNG (dien_khuyet — Câu 15 -> 28)
    # =========================================================================
    dk_specs = [
        (15, "Điền mạo từ bất định: \"Wir haben ___ Haus. Es ist sehr alt.\"", "ein",
         "Chúng tôi có một ngôi nhà. Nó rất cũ.",
         "`das Haus` là giống trung nên ở Akkusativ giữ nguyên `ein`.",
         "Wir haben ein Haus. Es ist sehr alt."),
        (16, "Điền mạo từ bất định: \"Das Haus hat ___ Flur.\"", "einen",
         "Ngôi nhà có một hành lang.",
         "`der Flur` (giống đực) đứng sau `hat` (Akkusativ) → `einen`.",
         "Das Haus hat einen Flur."),
        (17, "Điền mạo từ phủ định (`kein-`): \"Die Wohnung hat ___ Keller.\" (danh từ số ít)", "keinen",
         "Căn hộ không có tầng hầm.",
         "`der Keller` (giống đực, số ít) ở Akkusativ → phủ định là `keinen`.",
         "Die Wohnung hat keinen Keller."),
        (18, "Điền mạo từ phủ định (`kein-`): \"Das Zimmer hat ___ Fenster.\" (danh từ số ít)", "kein",
         "Căn phòng không có cửa sổ.",
         "`das Fenster` (giống trung, số ít) ở Akkusativ giữ nguyên `kein`.",
         "Das Zimmer hat kein Fenster."),
        (19, "Điền mạo từ phủ định (`kein-`): \"Das Haus hat ___ Garage.\"", "keine",
         "Ngôi nhà không có ga-ra.",
         "`die Garage` (giống cái) ở Akkusativ giữ nguyên `keine`.",
         "Das Haus hat keine Garage."),
        (20, "Điền phó từ mang sắc thái phàn nàn (\"quá mức\"): \"Ich finde die Küche ___ klein.\"", "zu",
         "Tôi thấy phòng bếp quá nhỏ.",
         "`zu` + tính từ (`zu klein`) diễn tả mức độ vượt quá mong muốn.",
         "Ich finde die Küche zu klein."),
        (21, "Điền mạo từ sở hữu của ngôi `wir`: \"Das ist ___ Wohnung.\" (Căn hộ của chúng tôi)", "unsere",
         "Đó là căn hộ của chúng tôi.",
         "Ngôi `wir` (`unser-`) + `die Wohnung` (giống cái, Nominativ) → `unsere`.",
         "Das ist unsere Wohnung."),
        (22, "Điền mạo từ sở hữu của ngôi `wir`: \"Wir suchen ___ Bücherregal.\" (Kệ sách của chúng tôi)", "unser",
         "Chúng tôi đang tìm kệ sách của mình.",
         "`das Bücherregal` là giống trung nên ở Akkusativ giữ nguyên `unser`.",
         "Wir suchen unser Bücherregal."),
        (23, "Điền mạo từ sở hữu của ngôi `du`: \"Paul, ich finde ___ Schrank sehr modern.\" (Cái tủ của bạn)", "deinen",
         "Paul, mình thấy cái tủ của bạn rất hiện đại.",
         "Ngôi `du` (`dein-`) + `der Schrank` (giống đực, Akkusativ) → `deinen`.",
         "Paul, ich finde deinen Schrank sehr modern."),
        (24, "Điền mạo từ sở hữu của ngôi `du`: \"Anna, ist das ___ Lampe?\" (Cây đèn của bạn)", "deine",
         "Anna, đó có phải là cây đèn của bạn không?",
         "Ngôi `du` (`dein-`) + `die Lampe` (giống cái, Nominativ) → `deine`.",
         "Anna, ist das deine Lampe?"),
        (25, "Điền mạo từ sở hữu của ngôi `sie` (họ): \"Paul und Lisa wohnen hier. Ich finde ___ Haus sehr schön.\"", "ihr",
         "Paul và Lisa sống ở đây. Tôi thấy ngôi nhà của họ rất đẹp.",
         "Ngôi `sie` (họ → `ihr-`) + `das Haus` (giống trung, Akkusativ) → `ihr`.",
         "Paul und Lisa wohnen hier. Ich finde ihr Haus sehr schön."),
        (26, "Điền mạo từ bất định: \"Ich kaufe ___ Tisch, aber er ist ein bisschen teuer.\"", "einen",
         "Tôi mua một cái bàn, nhưng nó hơi đắt một chút.",
         "`der Tisch` (giống đực) đứng sau động từ `kaufen` (Akkusativ) → `einen`.",
         "Ich kaufe einen Tisch, aber er ist ein bisschen teuer."),
        (27, "Điền mạo từ bất định: \"Im Bad gibt es ___ Spiegel.\"", "einen",
         "Trong phòng tắm có một chiếc gương.",
         "`der Spiegel` (giống đực) đứng sau `es gibt` (Akkusativ) → `einen`.",
         "Im Bad gibt es einen Spiegel."),
        (28, "Điền mạo từ sở hữu lịch sự của ngôi `Sie`: \"Frau Schiller, ist das ___ Arbeitszimmer?\"", "Ihr",
         "Bà Schiller, đó có phải là phòng làm việc của bà không?",
         "Ngôi lịch sự `Sie` luôn viết hoa `Ihr` (`das Arbeitszimmer` giống trung, Nominativ).",
         "Frau Schiller, ist das Ihr Arbeitszimmer?"),
    ]
    for qn, prm, ans, tr, exp, spk in dk_specs:
        ext_dk = {"translation": fmt_tr_b4(tr, spk), "audio_text": spk, "accepted_answers": [ans]}
        add_ex(qn, "dien_khuyet", prm, None, ans, exp, ext_dk)

    # =========================================================================
    # NHÓM 3: DỊCH TỪ: VIỆT → ĐỨC (dich_nghia_vd — Câu 29 -> 34)
    # =========================================================================
    vd_word_specs = [
        (29, "Dịch sang tiếng Đức (kèm mạo từ `der / die / das`): \"tủ lạnh\"", "der Kühlschrank",
         ["der Kühlschrank"],
         "tủ lạnh = der Kühlschrank",
         "Tủ lạnh là `der Kühlschrank` (ghép từ `kühl` + `der Schrank`, số nhiều: `die Kühlschränke`)."),
        (30, "Dịch sang tiếng Đức (kèm mạo từ `der / die / das`): \"phòng làm việc\"", "das Arbeitszimmer",
         ["das Arbeitszimmer", "das Büro"],
         "phòng làm việc = das Arbeitszimmer",
         "Mọi phòng ghép với `-zimmer` đều mang giống trung → `das Arbeitszimmer` (ngoài ra cũng có thể dùng `das Büro`)."),
        (31, "Dịch sang tiếng Đức (kèm mạo từ `der / die / das`): \"bồn rửa bát\"", "die Spüle",
         ["die Spüle", "das Spülbecken"],
         "bồn rửa bát = die Spüle",
         "Bồn rửa bát là `die Spüle` (số nhiều: `die Spülen`; cũng chấp nhận `das Spülbecken`)."),
        (32, "Dịch sang tiếng Đức (kèm mạo từ `der / die / das`): \"tầng hầm\"", "der Keller",
         ["der Keller"],
         "tầng hầm = der Keller",
         "Tầng hầm là `der Keller` (số nhiều giữ nguyên: `die Keller`)."),
        (33, "Dịch sang tiếng Đức (kèm mạo từ `der / die / das`): \"sân hiên / hiên nhà\"", "die Terrasse",
         ["die Terrasse", "die Veranda"],
         "sân hiên = die Terrasse",
         "Sân hiên / hiên nhà là `die Terrasse` (số nhiều: `die Terrassen`; cũng chấp nhận `die Veranda`)."),
        (34, "Dịch tính từ sang tiếng Đức: \"ấm cúng\"", "gemütlich",
         ["gemütlich", "behaglich"],
         "ấm cúng = gemütlich",
         "Tính từ `gemütlich` (trái nghĩa: `ungemütlich`; cũng chấp nhận `behaglich`)."),
    ]
    for qn, prm, ans, acc, tr, exp in vd_word_specs:
        add_ex(qn, "dich_nghia_vd", prm, None, ans, exp, {
            "translation": tr, "audio_text": ans, "accepted_answers": acc,
        })

    # =========================================================================
    # NHÓM 4: DỊCH TỪ: ĐỨC → VIỆT (dich_nghia_dv — Câu 35 -> 40)
    # =========================================================================
    dv_word_specs = [
        (35, "Dịch sang tiếng Việt: \"das Wohnheim\"", "ký túc xá",
         ["ký túc xá", "khu ký túc xá", "ký túc", "KTX", "ký túc xá sinh viên", "nhà nội trú sinh viên"],
         "das Wohnheim = ký túc xá",
         "`das Wohnheim` (số nhiều: `die Wohnheime`) nghĩa là **ký túc xá**.",
         "das Wohnheim"),
        (36, "Dịch sang tiếng Việt: \"der Teppich\"", "tấm thảm",
         ["tấm thảm", "cái thảm", "thảm", "thảm trải sàn", "chiếc thảm"],
         "der Teppich = tấm thảm",
         "`der Teppich` (số nhiều: `die Teppiche`) nghĩa là **tấm thảm**.",
         "der Teppich"),
        (37, "Dịch sang tiếng Việt: \"das Bücherregal\"", "kệ sách",
         ["kệ sách", "giá sách", "kệ để sách", "giá để sách", "cái kệ sách", "cái giá sách", "cái kệ để sách", "cái giá để sách", "tủ sách"],
         "das Bücherregal = kệ sách, giá sách",
         "`das Bücherregal` ghép từ `Bücher` (sách) + `das Regal` (cái kệ), nghĩa là **kệ sách** (giá sách).",
         "das Bücherregal"),
        (38, "Dịch sang tiếng Việt: \"die Möbel (Pl.)\"", "đồ nội thất",
         ["đồ nội thất", "nội thất", "đồ đạc", "đồ đạc trong nhà"],
         "die Möbel = đồ nội thất",
         "`die Möbel` thường chỉ dùng ở số nhiều, nghĩa là **đồ nội thất**.",
         "die Möbel"),
        (39, "Dịch sang tiếng Việt: \"altmodisch\"", "lỗi thời",
         ["lỗi thời", "lỗi mốt", "kiểu cũ", "cổ lỗ", "cũ kỹ", "lạc hậu"],
         "altmodisch = lỗi thời, kiểu cũ",
         "`altmodisch` (nghĩa là **lỗi thời** / kiểu cũ) là từ trái nghĩa của `modern` (hiện đại).",
         "altmodisch"),
        (40, "Dịch sang tiếng Việt: \"günstig\"", "giá phải chăng",
         ["giá phải chăng", "phải chăng", "hợp lý", "giá hợp lý", "rẻ", "giá rẻ", "giá tốt", "giá cả phải chăng", "vừa túi tiền"],
         "günstig = giá phải chăng, hợp lý",
         "`günstig` (**giá phải chăng**, hợp lý) trái nghĩa với `teuer` (đắt đỏ).",
         "günstig"),
    ]
    for qn, prm, ans, acc, tr, exp, spk in dv_word_specs:
        add_ex(qn, "dich_nghia_dv", prm, None, ans, exp, {
            "translation": tr, "audio_text": spk, "accepted_answers": acc,
        })

    # =========================================================================
    # NHÓM 5: NỐI Ô (noi_o — Câu 41 -> 46, mỗi bài 4 cặp)
    # =========================================================================
    noi_o_specs = [
        (41, "Nối 4 cặp tính từ đối lập (Nhóm 1).",
         [("hell", "dunkel"), ("groß", "klein"), ("lang", "kurz"), ("neu", "alt")],
         "sáng – tối; rộng – nhỏ; dài – ngắn; mới – cũ.",
         "4 cặp tính từ cơ bản: `hell/dunkel`, `groß/klein`, `lang/kurz`, `neu/alt`."),
        (42, "Nối 4 cặp tính từ đối lập (Nhóm 2).",
         [("schön", "hässlich"), ("modern", "altmodisch"), ("gemütlich", "ungemütlich"), ("günstig", "teuer")],
         "đẹp – xấu; hiện đại – lỗi thời; ấm cúng – không ấm cúng; phải chăng – đắt.",
         "`schön/hässlich`, `modern/altmodisch`, `gemütlich/ungemütlich`, `günstig/teuer`."),
        (43, "Nối 4 phòng ghép `-zimmer` với nghĩa tiếng Việt.",
         [("das Wohnzimmer", "phòng khách"), ("das Schlafzimmer", "phòng ngủ"), ("das Badezimmer", "phòng tắm"), ("das Esszimmer", "phòng ăn")],
         "phòng khách; phòng ngủ; phòng tắm; phòng ăn.",
         "Tất cả các phòng ghép `-zimmer` đều mang giống trung `das`: `das Wohnzimmer` ↔ **phòng khách**, `das Schlafzimmer` ↔ **phòng ngủ**, `das Badezimmer` ↔ **phòng tắm**, `das Esszimmer` ↔ **phòng ăn**."),
        (44, "Nối 4 đồ nội thất với dạng số nhiều (Plural) chuẩn.",
         [("der Schrank", "die Schränke"), ("das Bett", "die Betten"), ("das Regal", "die Regale"), ("das Sofa", "die Sofas")],
         "tủ; giường; kệ; ghế sofa.",
         "`die Schränke` (biến âm `a` → `ä` + `-e`), `die Betten`, `die Regale`, `die Sofas`."),
        (45, "Nối 4 ngôi nhân xưng với gốc Mạo từ sở hữu tương ứng.",
         [("er / es", "sein-"), ("sie (cô ấy)", "ihr-"), ("wir", "unser-"), ("ihr (các bạn)", "euer-")],
         "của anh ấy/nó; của cô ấy; của chúng tôi; của các bạn.",
         "Bảng gốc sở hữu chuẩn: `er/es` → `sein-`, `sie` → `ihr-`, `wir` → `unser-`, `ihr` → `euer-`."),
        (46, "Nối 4 danh từ với dạng Akkusativ xác định & đại từ thay thế.",
         [("der Garten", "den Garten (ihn)"), ("die Küche", "die Küche (sie)"), ("das Haus", "das Haus (es)"), ("die Möbel", "die Möbel (sie - Pl.)")],
         "khu vườn; nhà bếp; ngôi nhà; đồ nội thất.",
         "Ở Akkusativ, giống đực đổi `der` → `den Garten` và đại từ Akkusativ tương ứng là `ihn` (`den Garten (ihn)`); các giống còn lại giữ nguyên: `die Küche (sie)`, `das Haus (es)`, `die Möbel (sie - Pl.)`."),
    ]
    for qn, prm, pairs, tr, exp in noi_o_specs:
        ans = "; ".join(f"{l} ↔ {r}" for l, r in pairs)
        add_ex(qn, "noi_o", prm, None, ans, exp, {
            "noi_o_pairs": [{"left": l, "right": r} for l, r in pairs],
            "translation": tr,
        })

    # =========================================================================
    # NHÓM 6: ĐIỀN 2 CHỖ TRỐNG TẠO CÂU (dien_tao_cau — Câu 47 -> 56)
    # =========================================================================
    dt_specs = [
        (47, "Lần 1 bất định → Lần 2 xác định: \"Wir haben [1] Garten. Ich finde [2] Garten sehr schön.\"",
         "einen", "den", [],
         "Chúng tôi có một khu vườn. Tôi thấy khu vườn đó rất đẹp.",
         "Nhắc lần 1 sau `haben` dùng `einen`, nhắc lần 2 đã xác định sau `finden` dùng `den`.",
         "Wir haben einen Garten. Ich finde den Garten sehr schön."),
        (48, "Lần 1 bất định → Lần 2 xác định: \"Er kauft [1] Schrank, aber er findet [2] Schrank ein bisschen altmodisch.\"",
         "einen", "den", [],
         "Anh ấy mua một chiếc tủ, nhưng anh ấy thấy chiếc tủ đó hơi lỗi thời.",
         "`der Schrank` (giống đực, Akkusativ): lần 1 là `einen`, lần 2 là `den`.",
         "Er kauft einen Schrank, aber er findet den Schrank ein bisschen altmodisch."),
        (49, "Bẫy Nominativ + Akkusativ: \"Das ist [1] Tisch, aber ich brauche auch [2] Stuhl.\"",
         "ein", "einen", [],
         "Đó là một cái bàn, nhưng tôi còn cần một cái ghế nữa.",
         "Sau `ist` là Nominativ (`ein`), sau `brauche` là Akkusativ (`einen`).",
         "Das ist ein Tisch, aber ich brauche auch einen Stuhl."),
        (50, "Sở hữu ngôi `ich` + mạo từ bất định: \"[1] Küche ist klein, aber sie hat [2] Kühlschrank.\"",
         "Meine", "einen", [],
         "Phòng bếp của tôi nhỏ, nhưng nó có một chiếc tủ lạnh.",
         "`die Küche` (giống cái, Nom.) → `Meine`; `der Kühlschrank` (giống đực, Akk.) → `einen`.",
         "Meine Küche ist klein, aber sie hat einen Kühlschrank."),
        (51, "Mạo từ sở hữu của ngôi `ihr` (các bạn): \"Maria und Lukas, ist das [1] Haus? Ich finde [2] Garten sehr schön!\"",
         "euer", "euren", ["euer, eueren", "euer, euern", "euer / eueren", "euer / euern"],
         "Maria và Lukas, đó là nhà của hai bạn à? Mình thấy khu vườn của hai bạn rất đẹp!",
         "`das Haus` không thêm đuôi nên giữ nguyên `euer`; `der Garten` (Akk.) thêm `-en`, dạng chuẩn thường dùng lược chữ `e` → `euren`.",
         "Maria und Lukas, ist das euer Haus? Ich finde euren Garten sehr schön!"),
        (52, "Phủ định Nominativ + Akkusativ (dùng `kein-`): \"Das ist [1] Bett, und das Zimmer hat [2] Spiegel.\" (danh từ số ít)",
         "kein", "keinen", [],
         "Đó không phải là giường, và căn phòng không có gương.",
         "`das Bett` (giống trung, Nom.) → `kein`; `der Spiegel` (giống đực, số ít, Akk.) → `keinen`.",
         "Das ist kein Bett, und das Zimmer hat keinen Spiegel."),
        (53, "Mạo từ bất định + đại từ thay thế: \"Das Wohnzimmer hat [1] Fernseher. [2] ist sehr modern.\"",
         "einen", "Er", [],
         "Phòng khách có một chiếc tivi. Nó rất hiện đại.",
         "`der Fernseher` sau `hat` là `einen`; đại từ thay thế cho giống đực đầu câu là `Er`.",
         "Das Wohnzimmer hat einen Fernseher. Er ist sehr modern."),
        (54, "Sở hữu ngôi `er` (của Tom): \"Tom findet [1] Garten schön und [2] Terrasse groß.\"",
         "seinen", "seine", [],
         "Tom thấy khu vườn của anh ấy đẹp và sân hiên của anh ấy rộng.",
         "`der Garten` (Akk.) → `seinen`; `die Terrasse` (giống cái, Akk.) → `seine`.",
         "Tom findet seinen Garten schön und seine Terrasse groß."),
        (55, "Sở hữu ngôi `sie` (của Lisa): \"Lisa sucht [1] Tisch und [2] Regal.\"",
         "ihren", "ihr", [],
         "Lisa đang tìm cái bàn và cái kệ của cô ấy.",
         "`der Tisch` (giống đực, Akk.) → `ihren`; `das Regal` (giống trung, Akk.) → `ihr`.",
         "Lisa sucht ihren Tisch und ihr Regal."),
        (56, "Cặp tính từ đối lập (ồn ào / nhỏ tiếng): \"Die Straße ist sehr [1], aber die Musik im Zimmer ist [2].\"",
         "laut", "leise", [],
         "Con đường rất ồn ào, nhưng âm nhạc trong phòng thì nhỏ tiếng.",
         "Ồn ào = `laut`, nhỏ tiếng = `leise`.",
         "Die Straße ist sehr laut, aber die Musik im Zimmer ist leise."),
    ]
    for qn, prm, w1, w2, silent_alts, tr, exp, spk in dt_specs:
        ans = f"{w1}, {w2}"
        ext_dt = {
            "translation": fmt_tr_b4(tr, spk),
            "audio_text": spk,
            "multi_slot_hint_type": "b4_two_words",
            "accepted_answers": [ans, f"{w1} / {w2}"],
        }
        if silent_alts:
            ext_dt["silent_accepted_answers"] = silent_alts
        add_ex(qn, "dien_tao_cau", prm, None, ans, exp, ext_dt)

    # =========================================================================
    # NHÓM 7: NGHE (1.0x & 0.65x) (nghe_dien — Câu 57 -> 66)
    # =========================================================================
    nghe_gap_specs = [
        (57, "Nghe và điền mạo từ còn thiếu: \"Im Flur gibt es ___ Schrank.\"",
         "Im Flur gibt es ___ Schrank.", "Im Flur gibt es einen Schrank.", "einen",
         "Ở hành lang có một cái tủ.",
         "Âm thanh phát âm: `Im Flur gibt es einen Schrank.` — `es gibt` + Akkusativ; `der Schrank` → `einen`."),
        (58, "Nghe và điền danh từ: \"Das Haus hat einen Flur und eine ___.\"",
         "Das Haus hat einen Flur und eine ___.", "Das Haus hat einen Flur und eine Garage.", "Garage",
         "Ngôi nhà có một hành lang và một ga-ra.",
         "Âm thanh phát âm: `Das Haus hat einen Flur und eine Garage.` — Danh từ cần điền là `Garage` (`die Garage` = ga-ra ô tô)."),
        (59, "Nghe và điền tính từ: \"Mein Schlafzimmer ist sehr ruhig und ___.\"",
         "Mein Schlafzimmer ist sehr ruhig und ___.", "Mein Schlafzimmer ist sehr ruhig und gemütlich.", "gemütlich",
         "Phòng ngủ của tôi rất yên tĩnh và ấm cúng.",
         "Âm thanh phát âm: `Mein Schlafzimmer ist sehr ruhig und gemütlich.` — Tính từ cần điền là `gemütlich` (ấm cúng)."),
        (60, "Nghe và điền mạo từ sở hữu: \"Ich finde ___ Garten sehr schön.\"",
         "Ich finde ___ Garten sehr schön.", "Ich finde euren Garten sehr schön.", "euren",
         "Tôi thấy khu vườn của các bạn rất đẹp.",
         "Âm thanh phát âm: `Ich finde euren Garten sehr schön.` — Ngôi `ihr` ở Akkusativ giống đực có dạng chuẩn thường dùng lược chữ `e` thành `euren`."),
        (61, "Nghe và điền đồ nội thất: \"Die Küche hat eine Spüle und einen ___.\"",
         "Die Küche hat eine Spüle und einen ___.", "Die Küche hat eine Spüle und einen Kühlschrank.", "Kühlschrank",
         "Phòng bếp có một bồn rửa bát và một tủ lạnh.",
         "Âm thanh phát âm: `Die Küche hat eine Spüle und einen Kühlschrank.` — Danh từ cần điền là `Kühlschrank` (`der Kühlschrank` = tủ lạnh)."),
        (62, "Nghe và điền từ phủ định: \"Das Zimmer hat ___ Balkon.\"",
         "Das Zimmer hat ___ Balkon.", "Das Zimmer hat keinen Balkon.", "keinen",
         "Căn phòng không có ban công.",
         "Âm thanh phát âm: `Das Zimmer hat keinen Balkon.` — `der Balkon` (giống đực) ở Akkusativ phủ định bằng `keinen`."),
        (63, "Nghe và điền đại từ thay thế: \"Ich kaufe das Sofa. ___ ist günstig und modern.\"",
         "Ich kaufe das Sofa. ___ ist günstig und modern.", "Ich kaufe das Sofa. Es ist günstig und modern.", "Es",
         "Tôi mua chiếc ghế sofa đó. Nó có giá phải chăng và hiện đại.",
         "Âm thanh phát âm: `Ich kaufe das Sofa. Es ist günstig und modern.` — Đại từ thay thế cho giống trung `das Sofa` là `Es`."),
    ]
    for qn, prm, disp_s, full_s, ans, tr, exp in nghe_gap_specs:
        add_ex(qn, "nghe_dien", prm, None, ans, exp, {
            "audio_text": full_s,
            "full_sentence": full_s,
            "display_sentence": disp_s,
            "translation": tr,
            "accepted_answers": [ans],
        })

    nghe_dict_specs = [
        (64, "Das Kinderzimmer ist groß und hell.", "Phòng trẻ em rộng và sáng.",
         "Âm thanh phát âm: `Das Kinderzimmer ist groß und hell.`"),
        (65, "Wir suchen eine Wohnung in Berlin.", "Chúng tôi đang tìm một căn hộ ở Berlin.",
         "Âm thanh phát âm: `Wir suchen eine Wohnung in Berlin.`"),
        (66, "Die Wohnung hat eine Terrasse und einen Keller.", "Căn hộ có một sân hiên và một tầng hầm.",
         "Âm thanh phát âm: `Die Wohnung hat eine Terrasse und einen Keller.` — `die Terrasse` → `eine`; `der Keller` → `einen` (Akkusativ)."),
    ]
    for qn, full_s, tr, exp in nghe_dict_specs:
        add_ex(qn, "nghe_dien", "Nghe và viết lại câu hoàn chỉnh bằng tiếng Đức:", None, full_s, exp, {
            "audio_text": full_s,
            "full_sentence": full_s,
            "dictation_mode": True,
            "translation": tr,
            "accepted_answers": [full_s],
        })

    # =========================================================================
    # NHÓM 8: DỊCH CÂU: VIỆT → ĐỨC (dich_cau_vd — Câu 67 -> 74)
    # =========================================================================
    q68_alts = [
        f"Mein Wohnzimmer ist {a}. {s2} {objs}."
        for a in ("hell und modern", "modern und hell")
        for s2 in ("Es hat", "Dort gibt es", "Da gibt es")
        for objs in ("einen Fernseher und ein Bücherregal", "ein Bücherregal und einen Fernseher")
    ]
    q70_alts = [
        f"Mein {rm} ist klein, aber hell. {s2} {objs}."
        for rm in ("Arbeitszimmer", "Büro")
        for s2 in ("Es hat", "Dort gibt es", "Da gibt es")
        for t in ("Tisch", "Schreibtisch")
        for objs in (f"einen {t} und einen Stuhl", f"einen Stuhl und einen {t}")
    ]
    q71_alts = [
        f"Meine Küche ist {a}. {s2} {objs}."
        for a in ("klein und schön", "schön und klein")
        for s2 in ("Sie hat", "Dort gibt es", "Da gibt es")
        for sp in ("eine Spüle", "ein Spülbecken")
        for objs in (f"{sp} und einen Kühlschrank", f"einen Kühlschrank und {sp}")
    ] + [
        f"Meine Küche ist {a} und {v} {objs}."
        for a in ("klein und schön", "schön und klein")
        for v in ("hat", "sie hat")
        for sp in ("eine Spüle", "ein Spülbecken")
        for objs in (f"{sp} und einen Kühlschrank", f"einen Kühlschrank und {sp}")
    ]

    vd_sent_specs = [
        (67, "Dịch sang tiếng Đức: \"Tôi có một ngôi nhà. Ngôi nhà của tôi có 5 phòng.\"",
         "Ich habe ein Haus. Mein Haus hat 5 Zimmer. / Ich habe ein Haus. Mein Haus hat fünf Zimmer.",
         [
             "Ich habe ein Haus. Mein Haus hat 5 Zimmer.",
             "Ich habe ein Haus. Mein Haus hat fünf Zimmer.",
             "Ich habe ein Haus. Mein Haus hat 5 Räume.",
             "Ich habe ein Haus. Mein Haus hat fünf Räume.",
         ],
         [],
         "Tôi có một ngôi nhà. Ngôi nhà của tôi có 5 phòng.",
         "`das Haus` (giống trung) → `ein Haus`, `Mein Haus`; `5 Zimmer` (`fünf Zimmer` / `fünf Räume`) không thêm đuôi.",
         "Ich habe ein Haus. Mein Haus hat fünf Zimmer."),
        (68, "Dịch sang tiếng Đức: \"Phòng khách của tôi sáng và hiện đại. Nó có một tivi và một kệ sách.\"",
         "Mein Wohnzimmer ist hell und modern. Es hat einen Fernseher und ein Bücherregal.",
         q68_alts[:4],
         q68_alts[4:],
         "Phòng khách của tôi sáng và hiện đại. Nó có một tivi và một kệ sách.",
         "`das Wohnzimmer` → `Es`; `der Fernseher` (Akk.) → `einen Fernseher`; `das Bücherregal` → `ein Bücherregal`.",
         "Mein Wohnzimmer ist hell und modern. Es hat einen Fernseher und ein Bücherregal."),
        (69, "Dịch sang tiếng Đức: \"Phòng ngủ của tôi ấm cúng và có một chiếc giường.\"",
         "Mein Schlafzimmer ist gemütlich und hat ein Bett. / Mein Schlafzimmer ist gemütlich und es hat ein Bett.",
         [
             "Mein Schlafzimmer ist gemütlich und hat ein Bett.",
             "Mein Schlafzimmer ist gemütlich und es hat ein Bett.",
             "Mein Schlafzimmer ist gemütlich. Es hat ein Bett.",
             "Mein Schlafzimmer ist gemütlich und dort gibt es ein Bett.",
         ],
         [
             "Mein Schlafzimmer ist gemütlich. Dort gibt es ein Bett.",
             "Mein Schlafzimmer ist gemütlich und da gibt es ein Bett.",
             "Mein Schlafzimmer ist gemütlich. Da gibt es ein Bett.",
         ],
         "Phòng ngủ của tôi ấm cúng và có một chiếc giường.",
         "`das Schlafzimmer` → `Mein Schlafzimmer`; `das Bett` (giống trung, Akk.) → `ein Bett`.",
         "Mein Schlafzimmer ist gemütlich und hat ein Bett."),
        (70, "Dịch sang tiếng Đức: \"Phòng làm việc của tôi nhỏ nhưng sáng. Nó có một cái bàn và một cái ghế.\"",
         "Mein Arbeitszimmer ist klein, aber hell. Es hat einen Tisch und einen Stuhl.",
         [
             "Mein Arbeitszimmer ist klein, aber hell. Es hat einen Tisch und einen Stuhl.",
             "Mein Arbeitszimmer ist klein, aber hell. Dort gibt es einen Tisch und einen Stuhl.",
             "Mein Büro ist klein, aber hell. Es hat einen Schreibtisch und einen Stuhl.",
         ],
         q70_alts,
         "Phòng làm việc của tôi nhỏ nhưng sáng. Nó có một cái bàn và một cái ghế.",
         "Cả `der Tisch` (`der Schreibtisch`) và `der Stuhl` đều là giống đực → ở Akkusativ đổi thành `einen Tisch und einen Stuhl`.",
         "Mein Arbeitszimmer ist klein, aber hell. Es hat einen Tisch und einen Stuhl."),
        (71, "Dịch sang tiếng Đức: \"Phòng bếp của tôi nhỏ và đẹp. Nó có một bồn rửa bát và một tủ lạnh.\"",
         "Meine Küche ist klein und schön. Sie hat eine Spüle und einen Kühlschrank.",
         [
             "Meine Küche ist klein und schön. Sie hat eine Spüle und einen Kühlschrank.",
             "Meine Küche ist klein und schön. Dort gibt es eine Spüle und einen Kühlschrank.",
             "Meine Küche ist klein und schön und hat eine Spüle und einen Kühlschrank.",
         ],
         q71_alts,
         "Phòng bếp của tôi nhỏ và đẹp. Nó có một bồn rửa bát và một tủ lạnh.",
         "`die Küche` (giống cái) → `Meine Küche`, đại từ thay thế là `Sie`; `die Spüle` (`das Spülbecken`) → `eine Spüle` (`ein Spülbecken`); `der Kühlschrank` → `einen Kühlschrank`.",
         "Meine Küche ist klein und schön. Sie hat eine Spüle und einen Kühlschrank."),
        (72, "Dịch sang tiếng Đức: \"Phía trên có một ban công và phía dưới có một tầng hầm.\"",
         "Oben gibt es einen Balkon und unten gibt es einen Keller. / Oben gibt es einen Balkon und unten einen Keller.",
         [
             "Oben gibt es einen Balkon und unten gibt es einen Keller.",
             "Oben gibt es einen Balkon und unten einen Keller.",
             "Oben ist ein Balkon und unten ist ein Keller.",
             "Es gibt oben einen Balkon und unten einen Keller.",
         ],
         [
             "Oben ist ein Balkon und unten ein Keller.",
             "Es gibt oben einen Balkon und unten gibt es einen Keller.",
         ],
         "Phía trên có một ban công và phía dưới có một tầng hầm.",
         "`Oben` / `unten` + `gibt es` + Akkusativ (`einen Balkon`, `einen Keller`) hoặc `ist` + Nominativ (`ein Balkon`, `ein Keller`).",
         "Oben gibt es einen Balkon und unten gibt es einen Keller."),
        (73, "Dịch sang tiếng Đức: \"Anh ấy mua một chiếc tủ và một cây đèn.\"",
         "Er kauft einen Schrank und eine Lampe.",
         [
             "Er kauft einen Schrank und eine Lampe.",
             "Er kauft eine Lampe und einen Schrank.",
             "Er kauft sich einen Schrank und eine Lampe.",
         ],
         [
             "Er kauft sich eine Lampe und einen Schrank.",
         ],
         "Anh ấy mua một chiếc tủ và một cây đèn.",
         "`der Schrank` (Akk.) → `einen Schrank`; `die Lampe` (Akk.) → `eine Lampe`.",
         "Er kauft einen Schrank und eine Lampe."),
        (74, "Dịch sang tiếng Đức (dùng ngôi thân mật `ihr`): \"Các bạn thấy khu vườn của chúng tôi thế nào?\"",
         "Wie findet ihr unseren Garten?",
         ["Wie findet ihr unseren Garten?"],
         ["Wie findet ihr unsern Garten?", "Wie findet ihr unsren Garten?"],
         "Các bạn thấy khu vườn của chúng tôi thế nào?",
         "`finden` ngôi `ihr` là `findet`; `der Garten` (Akk.) + `wir` → `unseren Garten`.",
         "Wie findet ihr unseren Garten?"),
    ]
    for qn, prm, ans, acc, silent_acc, tr, exp, spk in vd_sent_specs:
        ext_vd = {"translation": tr, "audio_text": spk, "accepted_answers": acc}
        if silent_acc:
            ext_vd["silent_accepted_answers"] = silent_acc
        add_ex(qn, "dich_cau_vd", prm, None, ans, exp, ext_vd, xp=20)

    # =========================================================================
    # NHÓM 9: DỊCH CÂU: ĐỨC → VIỆT (dich_cau_dv — Câu 75 -> 82)
    # =========================================================================
    dv_sent_specs = [
        (75, "Dịch sang tiếng Việt: \"Wir haben auch einen Garten. Ich finde den Garten sehr schön.\"",
         "Chúng tôi cũng có một khu vườn. Tôi thấy khu vườn đó rất đẹp.",
         [
             "Chúng tôi cũng có một khu vườn. Tôi thấy khu vườn đó rất đẹp.",
             "Chúng tôi cũng có một khu vườn. Tôi thấy nó rất đẹp.",
             "Chúng mình cũng có một khu vườn. Mình thấy khu vườn đó rất đẹp.",
             "Chúng ta cũng có vườn. Tôi thấy mảnh vườn ấy rất đẹp.",
         ],
         "Chúng tôi cũng có một khu vườn. Tôi thấy khu vườn đó rất đẹp.",
         "`einen Garten` (lần 1, bất định) → `den Garten` (lần 2, đã xác định).",
         "Wir haben auch einen Garten. Ich finde den Garten sehr schön."),
        (76, "Dịch sang tiếng Việt: \"Das Wohnzimmer ist groß, aber ich finde die Küche zu klein.\"",
         "Phòng khách thì rộng, nhưng tôi thấy phòng bếp quá nhỏ.",
         [
             "Phòng khách thì rộng, nhưng tôi thấy phòng bếp quá nhỏ.",
             "Phòng khách rộng, nhưng tôi thấy nhà bếp quá nhỏ.",
             "Phòng khách thì lớn, nhưng mình cảm thấy bếp nhỏ quá.",
             "Phòng khách to mà mình thấy bếp quá chật.",
         ],
         "Phòng khách thì rộng, nhưng tôi thấy phòng bếp quá nhỏ.",
         "`aber` = nhưng; `zu klein` = quá nhỏ.",
         "Das Wohnzimmer ist groß, aber ich finde die Küche zu klein."),
        (77, "Dịch sang tiếng Việt: \"David wohnt im Studentenwohnheim. Sein Zimmer ist klein, aber ruhig.\"",
         "David sống ở ký túc xá sinh viên. Phòng của anh ấy nhỏ nhưng yên tĩnh.",
         [
             "David sống ở ký túc xá sinh viên. Phòng của anh ấy nhỏ nhưng yên tĩnh.",
             "David sống tại KTX sinh viên. Căn phòng của cậu ấy nhỏ nhưng yên tĩnh.",
             "David ở trong ký túc xá. Phòng bạn ấy nhỏ mà yên ắng.",
         ],
         "David sống ở ký túc xá sinh viên. Phòng của anh ấy nhỏ nhưng yên tĩnh.",
         "`im Studentenwohnheim` = ở ký túc xá sinh viên; `ruhig` = yên tĩnh.",
         "David wohnt im Studentenwohnheim. Sein Zimmer ist klein, aber ruhig."),
        (78, "Dịch sang tiếng Việt: \"Die Wohnung liegt im ersten Stock und hat keine Garage.\"",
         "Căn hộ nằm ở lầu 1 (miền Bắc gọi là tầng 2) và không có ga-ra.",
         [
             "Căn hộ nằm ở lầu 1 (miền Bắc gọi là tầng 2) và không có ga-ra.",
             "Căn hộ nằm ở lầu 1 và không có ga-ra.",
             "Căn hộ ở tầng 2 và không có nhà để xe.",
             "Căn hộ nằm ở tầng hai và không có nhà xe.",
             "Căn hộ nằm ở lầu một và không có gara.",
         ],
         "Căn hộ nằm ở lầu 1 (miền Bắc gọi là tầng 2) và không có ga-ra.",
         "`im ersten Stock` = ở lầu 1 (miền Bắc gọi là tầng 2); `keine Garage` = không có ga-ra.",
         "Die Wohnung liegt im ersten Stock und hat keine Garage."),
        (79, "Dịch sang tiếng Việt: \"Ich finde das Sofa ein bisschen altmodisch und zu teuer.\"",
         "Tôi thấy chiếc ghế sofa hơi lỗi thời và quá đắt.",
         [
             "Tôi thấy chiếc ghế sofa hơi lỗi thời và quá đắt.",
             "Tôi cảm thấy bộ ghế sô-pha có hơi lỗi mốt và đắt quá.",
             "Mình thấy cái sofa một chút kiểu cũ và quá mắc.",
         ],
         "Tôi thấy chiếc ghế sofa hơi lỗi thời và quá đắt.",
         "`ein bisschen altmodisch` = hơi lỗi thời; `zu teuer` = quá đắt.",
         "Ich finde das Sofa ein bisschen altmodisch und zu teuer."),
        (80, "Dịch sang tiếng Việt: \"Die Straße ist sehr laut, aber unser Haus ist ruhig und gemütlich.\"",
         "Con đường rất ồn ào, nhưng ngôi nhà của chúng tôi yên tĩnh và ấm cúng.",
         [
             "Con đường rất ồn ào, nhưng ngôi nhà của chúng tôi yên tĩnh và ấm cúng.",
             "Đường phố rất ồn, nhưng nhà của chúng tôi yên tĩnh và ấm cúng.",
             "Con phố rất ồn, mà căn nhà chúng mình thì yên ắng và ấm cúng.",
         ],
         "Con đường rất ồn ào, nhưng ngôi nhà của chúng tôi yên tĩnh và ấm cúng.",
         "`laut` = ồn ào; `ruhig und gemütlich` = yên tĩnh và ấm cúng.",
         "Die Straße ist sehr laut, aber unser Haus ist ruhig und gemütlich."),
        (81, "Dịch sang tiếng Việt: \"Die Möbel sind neu und günstig.\"",
         "Đồ nội thất thì mới và có giá phải chăng.",
         [
             "Đồ nội thất thì mới và có giá phải chăng.",
             "Đồ nội thất mới và giá phải chăng.",
             "Nội thất còn mới và giá hợp lý.",
             "Đồ đạc mới và rẻ.",
         ],
         "Đồ nội thất thì mới và có giá phải chăng.",
         "`Die Möbel` (số nhiều) đi với `sind`; `günstig` = giá phải chăng / hợp lý.",
         "Die Möbel sind neu und günstig."),
        (82, "Dịch sang tiếng Việt: \"Wir essen im Esszimmer und sitzen auf der Terrasse.\"",
         "Chúng tôi ăn trong phòng ăn và ngồi trên sân hiên.",
         [
             "Chúng tôi ăn trong phòng ăn và ngồi trên sân hiên.",
             "Chúng tôi ăn ở phòng ăn và ngồi ngoài hiên nhà.",
             "Chúng mình ăn trong phòng ăn và ngồi ở hiên.",
         ],
         "Chúng tôi ăn trong phòng ăn và ngồi trên sân hiên.",
         "`im Esszimmer` = trong phòng ăn; `auf der Terrasse` = trên sân hiên.",
         "Wir essen im Esszimmer und sitzen auf der Terrasse."),
    ]
    for qn, prm, ans, acc, tr, exp, spk in dv_sent_specs:
        add_ex(qn, "dich_cau_dv", prm, None, ans, exp, {
            "translation": tr, "audio_text": spk, "accepted_answers": acc,
        }, xp=20)

    # =========================================================================
    # NHÓM 10: SẮP XẾP TỪ THÀNH CÂU (sap_xep_cau — Câu 83 -> 90)
    # =========================================================================
    sx_specs = [
        (83, "Sắp xếp (Ở phía trên có một ban công và hai cửa sổ.): [Oben | es | gibt | Balkon | einen | und | zwei | Fenster]",
         ["Oben", "es", "gibt", "Balkon", "einen", "und", "zwei", "Fenster"],
         "Oben gibt es einen Balkon und zwei Fenster.",
         [
             "Oben gibt es einen Balkon und zwei Fenster.",
             "Oben gibt es zwei Fenster und einen Balkon.",
             "Es gibt oben einen Balkon und zwei Fenster.",
             "Es gibt oben zwei Fenster und einen Balkon.",
         ],
         "Ở phía trên có một ban công và hai cửa sổ.",
         "Đảo ngữ với `Oben` ở vị trí 1 → `gibt` vị trí 2 → `es`: `Oben gibt es einen Balkon und zwei Fenster.`"),
        (84, "Sắp xếp (Ngôi nhà có một hành lang. Nó dài và tối.): [Das Haus | einen Flur | hat | . | ist | Er | lang und dunkel]",
         ["Das Haus", "einen Flur", "hat", ".", "ist", "Er", "lang und dunkel"],
         "Das Haus hat einen Flur. Er ist lang und dunkel.",
         ["Das Haus hat einen Flur. Er ist lang und dunkel."],
         "Ngôi nhà có một hành lang. Nó dài và tối.",
         "`Das Haus hat einen Flur. Er ist lang und dunkel.` (`Er` thay cho `der Flur`)."),
        (85, "Sắp xếp (Maria và Lukas, đó có phải là các con của các bạn không?): [Sind | eure | das | Kinder, | Maria und Lukas | ?]",
         ["Sind", "eure", "das", "Kinder,", "Maria und Lukas", "?"],
         "Sind das eure Kinder, Maria und Lukas?",
         ["Sind das eure Kinder, Maria und Lukas?", "Maria und Lukas, sind das eure Kinder?"],
         "Maria và Lukas, đó có phải là các con của hai bạn không?",
         "Câu hỏi Ja/Nein đảo `Sind` lên đầu: `Sind das eure Kinder, Maria und Lukas?`"),
        (86, "Sắp xếp (Tôi thấy tấm thảm đó xấu và quá đắt.): [finde | Ich | den Teppich | hässlich | und | zu teuer]",
         ["finde", "Ich", "den Teppich", "hässlich", "und", "zu teuer"],
         "Ich finde den Teppich hässlich und zu teuer.",
         [
             "Ich finde den Teppich hässlich und zu teuer.",
             "Ich finde den Teppich zu teuer und hässlich.",
             "Den Teppich finde ich hässlich und zu teuer.",
             "Den Teppich finde ich zu teuer und hässlich.",
         ],
         "Tôi thấy tấm thảm đó xấu và quá đắt.",
         "Cấu trúc `finden` + Akkusativ + Tính từ: `Ich finde den Teppich hässlich und zu teuer.`"),
        (87, "Sắp xếp (Tom đang tìm một tấm thảm cho phòng khách của anh ấy.): [sucht | Tom | einen Teppich | für sein Wohnzimmer]",
         ["sucht", "Tom", "einen Teppich", "für sein Wohnzimmer"],
         "Tom sucht einen Teppich für sein Wohnzimmer.",
         ["Tom sucht einen Teppich für sein Wohnzimmer.", "Für sein Wohnzimmer sucht Tom einen Teppich."],
         "Tom đang tìm một tấm thảm cho phòng khách của anh ấy.",
         "Động từ `sucht` đứng ở vị trí 2; `der Teppich` đổi sang Akkusativ `einen Teppich`: `Tom sucht einen Teppich für sein Wohnzimmer.`"),
        (88, "Sắp xếp (Trong phòng tắm có một chiếc gương, nhưng không có cửa sổ.): [Im Bad | es | gibt | einen Spiegel, | aber | kein Fenster]",
         ["Im Bad", "es", "gibt", "einen Spiegel,", "aber", "kein Fenster"],
         "Im Bad gibt es einen Spiegel, aber kein Fenster.",
         ["Im Bad gibt es einen Spiegel, aber kein Fenster.", "Es gibt im Bad einen Spiegel, aber kein Fenster."],
         "Trong phòng tắm có một chiếc gương, nhưng không có cửa sổ.",
         "`Im Bad` vị trí 1 → `gibt` vị trí 2: `Im Bad gibt es einen Spiegel, aber kein Fenster.`"),
        (89, "Sắp xếp (Phòng ngủ của cô ấy rất yên tĩnh và ấm cúng.): [Ihr Schlafzimmer | sehr | ist | ruhig | und | gemütlich]",
         ["Ihr Schlafzimmer", "sehr", "ist", "ruhig", "und", "gemütlich"],
         "Ihr Schlafzimmer ist sehr ruhig und gemütlich.",
         ["Ihr Schlafzimmer ist sehr ruhig und gemütlich.", "Ihr Schlafzimmer ist sehr gemütlich und ruhig."],
         "Phòng ngủ của cô ấy rất yên tĩnh và ấm cúng.",
         "`Ihr Schlafzimmer ist sehr ruhig und gemütlich.`"),
        (90, "Sắp xếp (Họ cần một cái bàn, một cái ghế và một chiếc tủ.): [brauchen | Sie | einen Tisch, | einen Stuhl | und | einen Schrank]",
         ["brauchen", "Sie", "einen Tisch,", "einen Stuhl", "und", "einen Schrank"],
         "Sie brauchen einen Tisch, einen Stuhl und einen Schrank.",
         ["Sie brauchen einen Tisch, einen Stuhl und einen Schrank."],
         "Họ cần một cái bàn, một cái ghế và một chiếc tủ.",
         "Cả 3 danh từ đều giống đực ở Akkusativ: `Sie brauchen einen Tisch, einen Stuhl und einen Schrank.`"),
    ]
    for qn, prm, toks, ans, acc, tr, exp in sx_specs:
        add_ex(qn, "sap_xep_cau", prm, None, ans, exp, {
            "tokens": toks, "words": toks, "translation": tr, "audio_text": ans, "accepted_answers": acc,
        })

    # =========================================================================
    # NHÓM 11: PHÂN LOẠI der / die / das (phan_loai_giong — Câu 91 -> 95)
    # =========================================================================
    plg_specs = [
        (91, [
            ("Garten", "der", "khu vườn"), ("Balkon", "der", "ban công"),
            ("Wohnung", "die", "căn hộ"), ("Küche", "die", "phòng bếp"),
            ("Haus", "das", "ngôi nhà"), ("Zimmer", "das", "căn phòng"),
        ], "`der Garten`, `der Balkon`; `die Wohnung`, `die Küche`; `das Haus`, `das Zimmer`."),
        (92, [
            ("Flur", "der", "hành lang"), ("Keller", "der", "tầng hầm"),
            ("Garage", "die", "ga-ra"), ("Terrasse", "die", "sân hiên"),
            ("Fenster", "das", "cửa sổ"), ("Bad", "das", "phòng tắm"),
        ], "`der Flur`, `der Keller`; `die Garage`, `die Terrasse`; `das Fenster`, `das Bad`."),
        (93, [
            ("Stock", "der", "tầng lầu"), ("Fernseher", "der", "tivi"),
            ("Toilette", "die", "nhà vệ sinh"), ("Wohnheim", "das", "ký túc xá"),
            ("Wohnzimmer", "das", "phòng khách"), ("Schlafzimmer", "das", "phòng ngủ"),
        ], "`der Stock`, `der Fernseher`; `die Toilette`; `das Wohnheim`, `das Wohnzimmer`, `das Schlafzimmer`."),
        (94, [
            ("Schrank", "der", "tủ"), ("Kühlschrank", "der", "tủ lạnh"),
            ("Lampe", "die", "cây đèn"), ("Bett", "das", "giường"),
            ("Regal", "das", "cái kệ"), ("Sofa", "das", "ghế sofa"),
        ], "`der Schrank`, `der Kühlschrank`; `die Lampe`; `das Bett`, `das Regal`, `das Sofa`."),
        (95, [
            ("Tisch", "der", "bàn"), ("Stuhl", "der", "ghế"),
            ("Teppich", "der", "tấm thảm"), ("Spiegel", "der", "gương"),
            ("Spüle", "die", "bồn rửa bát"), ("Bücherregal", "das", "kệ sách"),
        ], "`der Tisch`, `der Stuhl`, `der Teppich`, `der Spiegel`; `die Spüle`; `das Bücherregal`."),
    ]
    for qn, six_items, exp in plg_specs:
        prm = "Xếp 6 danh từ vào đúng mạo từ: " + " | ".join(w for w, _, _ in six_items)
        ans = ", ".join(f"{a} {w}" for w, a, _ in six_items)
        tr = "; ".join(m for _, _, m in six_items) + "."
        add_ex(qn, "phan_loai_giong", prm, None, ans, exp, {
            "items": [{"word": w, "article": a, "meaning_vi": m} for w, a, m in six_items],
            "instruction_vi": "Bấm chọn mạo từ (der / die / das) tương ứng cho 6 danh từ dưới đây:",
            "translation": tr,
        })

    # =========================================================================
    # NHÓM 12: TÌM LỖI VÀ SỬA CÂU (tim_loi_sai — Câu 96 -> 103)
    # =========================================================================
    tls_specs = [
        (96, "Das ist einen Garten.", "Das ist ein Garten.",
         ["Das ist ein Garten.", "Das ist der Garten."], [],
         "Đó là một khu vườn.",
         "Sau `sein` (`ist`) luôn là Nominativ → `Das ist ein Garten.`"),
        (97, "Er braucht ein Stuhl.", "Er braucht einen Stuhl.",
         ["Er braucht einen Stuhl."], [],
         "Anh ấy cần một cái ghế.",
         "Động từ `brauchen` đi với Akkusativ; `der Stuhl` đổi `ein` → `einen`: `Er braucht einen Stuhl.`"),
        (98, "Ich finde der Schrank sehr modern.", "Ich finde den Schrank sehr modern.",
         ["Ich finde den Schrank sehr modern."], [],
         "Tôi thấy chiếc tủ đó rất hiện đại.",
         "`finden` đi với Akkusativ (`der` → `den`) → `Ich finde den Schrank sehr modern.`"),
        (99, "Maria und Lukas, ist das euer Lampe?", "Maria und Lukas, ist das eure Lampe?",
         ["Maria und Lukas, ist das eure Lampe?"], ["Maria und Lukas, ist das euere Lampe?"],
         "Maria và Lukas, đó có phải là đèn của hai bạn không?",
         "Danh từ giống cái `die Lampe` đi với mạo từ sở hữu ngôi `ihr`, dạng chuẩn thường dùng lược chữ `e` → `eure`: `Maria und Lukas, ist das eure Lampe?`"),
        (100, "Ich suche mein Lampe.", "Ich suche meine Lampe.",
         ["Ich suche meine Lampe."], [],
         "Tôi đang tìm cây đèn của tôi.",
         "Danh từ giống cái `die Lampe` ở Akkusativ đi với mạo từ sở hữu ngôi `ich` phải thêm đuôi `-e` → `meine`: `Ich suche meine Lampe.`"),
        (101, "Die Küche ist kleine.", "Die Küche ist klein.",
         ["Die Küche ist klein."], [],
         "Phòng bếp thì nhỏ.",
         "Tính từ đứng sau `sein` giữ nguyên không chia đuôi → `Die Küche ist klein.`"),
        (102, "Hier ist der Teppich. Sie ist neu.", "Hier ist der Teppich. Er ist neu.",
         ["Hier ist der Teppich. Er ist neu."], [],
         "Đây là tấm thảm. Nó mới.",
         "Danh từ `der Teppich` mang giống đực nên đại từ nhân xưng thay thế ở Nominativ là `Er`: `Hier ist der Teppich. Er ist neu.`"),
        (103, "Wir haben keinen Haus.", "Wir haben kein Haus.",
         ["Wir haben kein Haus."], [],
         "Chúng tôi không có nhà.",
         "`das Haus` là giống trung nên phủ định ở Akkusativ là `kein` → `Wir haben kein Haus.`"),
    ]
    for qn, wrong_s, right_s, acc_s, silent_s, tr, exp in tls_specs:
        ext_tls = {
            "wrong_sentence": wrong_s,
            "translation": tr,
            "audio_text": right_s,
            "accepted_answers": acc_s,
        }
        if silent_s:
            ext_tls["silent_accepted_answers"] = silent_s
        add_ex(qn, "tim_loi_sai", f"Câu sai: \"{wrong_s}\" Hãy sửa lại.", None, right_s, exp, ext_tls)

    # =========================================================================
    # NHÓM 13: ĐỌC HIỂU ĐÚNG / SAI — RICHTIG / FALSCH (dung_sai — Câu 104 -> 109)
    # =========================================================================
    pass_a_disp = (
        "Liebe Claudia,\n"
        "wir haben ein Haus. Unser Haus ist sehr alt und hat 5 Zimmer. Oben gibt es einen Balkon. "
        "Das Wohnzimmer ist groß, aber ich finde die Küche zu klein. Das Haus hat einen Flur. "
        "Er ist lang und dunkel. Wir haben auch einen Garten. Ich finde den Garten sehr schön.\n"
        "Viele Grüße\n"
        "Julia"
    )
    pass_a_spk = (
        "Liebe Claudia, wir haben ein Haus. Unser Haus ist sehr alt und hat fünf Zimmer. "
        "Oben gibt es einen Balkon. Das Wohnzimmer ist groß, aber ich finde die Küche zu klein. "
        "Das Haus hat einen Flur. Er ist lang und dunkel. Wir haben auch einen Garten. "
        "Ich finde den Garten sehr schön. Viele Grüße Julia."
    )
    pass_a_vi = (
        "Claudia thân mến, chúng mình có một ngôi nhà. Ngôi nhà của chúng mình rất cũ và có 5 phòng. "
        "Ở phía trên có một ban công. Phòng khách thì rộng, nhưng mình thấy nhà bếp quá nhỏ. "
        "Ngôi nhà có một hành lang. Nó dài và tối. Chúng mình cũng có một khu vườn. "
        "Mình thấy khu vườn đó rất đẹp. Thân ái, Julia"
    )

    pass_b_disp = (
        "Wohnung in München (im 1. Stock):\n"
        "Die Wohnung ist hell, ruhig und modern. Sie hat 3 Zimmer: ein Wohnzimmer, ein Schlafzimmer "
        "und ein Arbeitszimmer. Die Küche hat schon eine Spüle und einen Kühlschrank. "
        "Es gibt einen Balkon, aber keine Garage und keinen Keller. "
        "Die Möbel sind neu und die Wohnung ist sehr günstig!"
    )
    pass_b_spk = (
        "Wohnung in München im ersten Stock. Die Wohnung ist hell, ruhig und modern. "
        "Sie hat drei Zimmer, ein Wohnzimmer, ein Schlafzimmer und ein Arbeitszimmer. "
        "Die Küche hat schon eine Spüle und einen Kühlschrank. "
        "Es gibt einen Balkon, aber keine Garage und keinen Keller. "
        "Die Möbel sind neu und die Wohnung ist sehr günstig!"
    )
    pass_b_vi = (
        "Căn hộ tại München — ở lầu 1 (miền Bắc gọi là tầng 2): Căn hộ sáng sủa, yên tĩnh và hiện đại. "
        "Nó có 3 phòng: 1 phòng khách, 1 phòng ngủ và 1 phòng làm việc. "
        "Phòng bếp đã có sẵn bồn rửa bát và tủ lạnh. Có một ban công, nhưng không có ga-ra và không có tầng hầm. "
        "Đồ nội thất đều mới và căn hộ có giá rất phải chăng!"
    )

    ds_specs = [
        (104, "Bức thư của Julia gửi Claudia", pass_a_disp, pass_a_vi, pass_a_spk,
         "Mệnh đề: \"Das Haus von Julia ist sehr neu und modern.\"", "Falsch",
         "Ngôi nhà của Julia rất mới và hiện đại.",
         "`Falsch` — bức thư viết `Unser Haus ist sehr alt`."),
        (105, "Bức thư của Julia gửi Claudia", pass_a_disp, pass_a_vi, pass_a_spk,
         "Mệnh đề: \"Oben gibt es einen Balkon und Julia findet die Küche zu klein.\"", "Richtig",
         "Ở phía trên có một ban công và Julia thấy nhà bếp quá nhỏ.",
         "`Richtig` — khớp hoàn toàn với nội dung bức thư."),
        (106, "Bức thư của Julia gửi Claudia", pass_a_disp, pass_a_vi, pass_a_spk,
         "Mệnh đề: \"Der Flur im Haus ist kurz und hell.\"", "Falsch",
         "Hành lang trong nhà ngắn và sáng.",
         "`Falsch` — bức thư viết `Er ist lang und dunkel`."),
        (107, "Tin đăng cho thuê căn hộ (Wohnungsanzeige)", pass_b_disp, pass_b_vi, pass_b_spk,
         "Mệnh đề: \"Die Wohnung in München hat drei Zimmer und einen Balkon.\"", "Richtig",
         "Căn hộ ở München có ba phòng và một ban công.",
         "`Richtig` — tin đăng ghi `Sie hat 3 Zimmer` và `Es gibt einen Balkon`."),
        (108, "Tin đăng cho thuê căn hộ (Wohnungsanzeige)", pass_b_disp, pass_b_vi, pass_b_spk,
         "Mệnh đề: \"Die Wohnung hat eine Garage und einen Keller.\"", "Falsch",
         "Căn hộ có một ga-ra và một tầng hầm.",
         "`Falsch` — tin đăng ghi rõ `keine Garage und keinen Keller`."),
        (109, "Tin đăng cho thuê căn hộ (Wohnungsanzeige)", pass_b_disp, pass_b_vi, pass_b_spk,
         "Mệnh đề: \"In der Küche gibt es schon eine Spüle und einen Kühlschrank.\"", "Richtig",
         "Trong phòng bếp đã có sẵn một bồn rửa bát và một tủ lạnh.",
         "`Richtig` — khớp với câu `Die Küche hat schon eine Spüle und einen Kühlschrank`."),
    ]
    for qn, r_title, p_disp, p_vi, p_spk, prm, ans, tr, exp in ds_specs:
        add_ex(qn, "dung_sai", prm, ["Richtig", "Falsch"], ans, exp, {
            "reading_title": r_title,
            "reading_text": p_disp,
            "reading_vi": p_vi,
            "audio_text": p_spk,
            "translation": tr,
            "accepted_answers": [ans],
        })

    # =========================================================================
    # NHÓM 14: SẮP XẾP HỘI THOẠI (hoi_thoai_sap_xep — Câu 110 -> 113)
    # =========================================================================
    ht_specs = [
        (110, "hỏi thăm ngôi nhà của Julia", [
            ("A", "Hallo Julia! Wie ist euer Haus?", "Hallo Julia! Wie ist euer Haus?", "Chào Julia! Ngôi nhà của các bạn thế nào?"),
            ("B", "Es ist sehr alt, aber es hat 5 Zimmer und einen Garten.", "Es ist sehr alt, aber es hat fünf Zimmer und einen Garten.", "Nó rất cũ, nhưng có 5 phòng và một khu vườn."),
            ("A", "Super! Wie findest du die Küche?", "Super! Wie findest du die Küche?", "Tuyệt quá! Bạn thấy phòng bếp thế nào?"),
            ("B", "Ich finde die Küche leider zu klein.", "Ich finde die Küche leider zu klein.", "Tiếc là mình thấy phòng bếp quá nhỏ."),
        ], "Hỏi tổng quan ngôi nhà → trả lời → hỏi chi tiết phòng bếp → nhận xét."),
        (111, "đi xem căn hộ cho thuê", [
            ("A", "Guten Tag! Suchen Sie eine Wohnung hier?", "Guten Tag! Suchen Sie eine Wohnung hier?", "Xin chào! Ông/Bà đang tìm căn hộ ở đây phải không?"),
            ("B", "Ja, ich suche eine Wohnung. Hat sie einen Balkon?", "Ja, ich suche eine Wohnung. Hat sie einen Balkon?", "Vâng, tôi đang tìm căn hộ. Nó có ban công không?"),
            ("A", "Ja, oben gibt es einen Balkon. Aber die Wohnung hat keinen Keller.", "Ja, oben gibt es einen Balkon. Aber die Wohnung hat keinen Keller.", "Có, ở trên có ban công. Nhưng căn hộ không có tầng hầm."),
            ("B", "Kein Problem! Ich finde die Wohnung sehr hell und gemütlich.", "Kein Problem! Ich finde die Wohnung sehr hell und gemütlich.", "Không sao đâu! Tôi thấy căn hộ rất sáng và ấm cúng."),
        ], "Chào hỏi → hỏi ban công → trả lời kèm nhược điểm → đồng ý và khen."),
        (112, "mua sắm nội thất cho phòng làm việc", [
            ("A", "Was brauchst du für dein Arbeitszimmer, Tom?", "Was brauchst du für dein Arbeitszimmer, Tom?", "Bạn cần gì cho phòng làm việc của mình, Tom?"),
            ("B", "Ich brauche einen Tisch, einen Stuhl und ein Bücherregal.", "Ich brauche einen Tisch, einen Stuhl und ein Bücherregal.", "Mình cần một cái bàn, một cái ghế và một kệ sách."),
            ("A", "Wie findest du den Tisch hier? Er ist modern.", "Wie findest du den Tisch hier? Er ist modern.", "Bạn thấy cái bàn này thế nào? Nó hiện đại đấy."),
            ("B", "Er ist schön und sehr günstig. Ich kaufe den Tisch!", "Er ist schön und sehr günstig. Ich kaufe den Tisch!", "Nó đẹp và giá rất phải chăng. Mình mua cái bàn này!"),
        ], "Hỏi nhu cầu → liệt kê đồ cần mua → gợi ý mẫu bàn → chốt mua."),
        (113, "xác nhận chủ sở hữu đồ đạc", [
            ("A", "Ist das dein Spiegel, Anna?", "Ist das dein Spiegel, Anna?", "Đó có phải là gương của bạn không, Anna?"),
            ("B", "Nein, das ist nicht mein Spiegel. Das ist der Spiegel von Peter.", "Nein, das ist nicht mein Spiegel. Das ist der Spiegel von Peter.", "Không, đó không phải gương của mình. Đó là gương của Peter."),
            ("A", "Ach so, das ist sein Spiegel! Und ist das die Lampe von Maria und Lukas?", "Ach so, das ist sein Spiegel! Und ist das die Lampe von Maria und Lukas?", "À ra vậy, đó là gương của anh ấy! Thế kia có phải là đèn của Maria và Lukas không?"),
            ("B", "Ja, das ist ihre Lampe. Sie ist sehr schön.", "Ja, das ist ihre Lampe. Sie ist sehr schön.", "Đúng rồi, đó là đèn của họ. Nó rất đẹp."),
        ], "Hỏi gương → phủ nhận và báo chủ nhân → xác nhận `sein Spiegel` và hỏi đèn → xác nhận `ihre Lampe`."),
    ]
    for qn, sit, raw_lines, exp in ht_specs:
        lines_objs = [
            {"id": idx + 1, "speaker": sp, "text": de_disp, "de": de_disp, "speak": de_spk, "vi": vi}
            for idx, (sp, de_disp, de_spk, vi) in enumerate(raw_lines)
        ]
        ans = "1 → 2 → 3 → 4"
        tr = " | ".join(f"{sp}: {vi}" for sp, _, _, vi in raw_lines)
        full_spk = " ".join(de_spk for _, _, de_spk, _ in raw_lines)
        add_ex(
            qn,
            "hoi_thoai_sap_xep",
            f"Sắp xếp các lượt lời thành hội thoại đúng. Tình huống: {sit}.",
            None,
            ans,
            exp,
            {
                "situation": sit,
                "lines": lines_objs,
                "correct_order": [1, 2, 3, 4],
                "translation": tr,
                "audio_text": full_spk,
                "accepted_answers": [ans, "1, 2, 3, 4", "1 -> 2 -> 3 -> 4"],
            },
        )

    # =========================================================================
    # NHÓM 15: PHÂN LOẠI NOMINATIV / AKKUSATIV (phan_loai_cach — Câu 114 -> 119)
    # =========================================================================
    plc_specs = [
        (114, "Phân loại Nominativ / Akkusativ cho 4 cụm từ được gạch chân:",
         [
             ("Der Garten ist groß.", "Der Garten", "Nominativ", "Khu vườn rộng.", "`Der Garten` làm chủ ngữ đứng trước `ist` → `Nominativ`."),
             ("Ich finde den Garten schön.", "den Garten", "Akkusativ", "Tôi thấy khu vườn đẹp.", "`den Garten` là tân ngữ sau `finde` → `Akkusativ`."),
             ("Oben gibt es einen Balkon.", "einen Balkon", "Akkusativ", "Phía trên có ban công.", "Cấu trúc `es gibt` luôn đòi hỏi `Akkusativ`."),
             ("Das ist ein Balkon.", "ein Balkon", "Nominativ", "Đó là ban công.", "Đứng sau động từ `sein` (`ist`) luôn là `Nominativ`."),
         ],
         "Khu vườn rộng; Tôi thấy khu vườn đẹp; Phía trên có ban công; Đó là ban công.",
         "Chủ ngữ và sau `sein` là `Nominativ`; sau `finden` và `es gibt` là `Akkusativ`. (Đáp án: `Nominativ`, `Akkusativ`, `Akkusativ`, `Nominativ`.)"),
        (115, "Phân loại Nominativ / Akkusativ cho 4 cụm từ được gạch chân:",
         [
             ("Wir haben ein Haus.", "ein Haus", "Akkusativ", "Chúng tôi có một ngôi nhà.", "`ein Haus` là tân ngữ trực tiếp sau `haben` → `Akkusativ`."),
             ("Ich finde die Küche zu klein.", "die Küche", "Akkusativ", "Tôi thấy phòng bếp quá nhỏ.", "`die Küche` là tân ngữ trực tiếp sau `finde` → `Akkusativ`."),
             ("Unser Haus ist alt.", "Unser Haus", "Nominativ", "Nhà chúng tôi cũ.", "`Unser Haus` làm chủ ngữ đứng trước `ist` → `Nominativ`."),
             ("Die Küche ist hell.", "Die Küche", "Nominativ", "Phòng bếp sáng.", "`Die Küche` làm chủ ngữ của câu → `Nominativ`."),
         ],
         "Chúng tôi có một ngôi nhà; Tôi thấy phòng bếp quá nhỏ; Nhà chúng tôi cũ; Phòng bếp sáng.",
         "Dù `ein Haus` và `die Küche` không đổi hình thức, đứng sau `haben` / `finden` chúng vẫn là `Akkusativ`. (Đáp án: `Akkusativ`, `Akkusativ`, `Nominativ`, `Nominativ`.)"),
        (116, "Phân loại Nominativ / Akkusativ cho 4 cụm từ được gạch chân:",
         [
             ("Mein Wohnzimmer ist modern.", "Mein Wohnzimmer", "Nominativ", "Phòng khách của tôi hiện đại.", "`Mein Wohnzimmer` là chủ ngữ trước `ist` → `Nominativ`."),
             ("Das ist kein Keller.", "kein Keller", "Nominativ", "Đó không phải tầng hầm.", "Vị ngữ danh từ sau `ist` là `Nominativ`."),
             ("Es hat einen Fernseher.", "einen Fernseher", "Akkusativ", "Nó có tivi.", "`einen Fernseher` đứng sau `hat` → `Akkusativ`."),
             ("Die Wohnung hat keinen Keller.", "keinen Keller", "Akkusativ", "Căn hộ không có tầng hầm.", "`keinen Keller` đứng sau `hat` → `Akkusativ`."),
         ],
         "Phòng khách của tôi hiện đại; Đó không phải tầng hầm; Nó có tivi; Căn hộ không có tầng hầm.",
         "Sau `ist` là `Nominativ`; sau `hat` là `Akkusativ`. (Đáp án: `Nominativ`, `Nominativ`, `Akkusativ`, `Akkusativ`.)"),
        (117, "Phân loại Nominativ / Akkusativ cho 4 cụm từ được gạch chân:",
         [
             ("Wir kaufen einen Schrank.", "einen Schrank", "Akkusativ", "Chúng tôi mua tủ.", "`einen Schrank` là tân ngữ sau `kaufen` → `Akkusativ`."),
             ("Die Möbel sind neu.", "Die Möbel", "Nominativ", "Đồ nội thất mới.", "`Die Möbel` là chủ ngữ trước `sind` → `Nominativ`."),
             ("Der Flur ist lang.", "Der Flur", "Nominativ", "Hành lang dài.", "`Der Flur` là chủ ngữ trước `ist` → `Nominativ`."),
             ("Das Haus hat einen Flur.", "einen Flur", "Akkusativ", "Ngôi nhà có hành lang.", "`einen Flur` là tân ngữ sau `hat` → `Akkusativ`."),
         ],
         "Chúng tôi mua tủ; Đồ nội thất mới; Hành lang dài; Ngôi nhà có hành lang.",
         "`Die Möbel`, `Der Flur` làm chủ ngữ (`Nominativ`); sau `kaufen`, `hat` là `Akkusativ`. (Đáp án: `Akkusativ`, `Nominativ`, `Nominativ`, `Akkusativ`.)"),
        (118, "Phân loại Nominativ / Akkusativ cho 4 cụm từ được gạch chân:",
         [
             ("Seine Wohnung ist ruhig.", "Seine Wohnung", "Nominativ", "Căn hộ anh ấy yên tĩnh.", "`Seine Wohnung` là chủ ngữ của `ist` → `Nominativ`."),
             ("Ist das dein Bett?", "dein Bett", "Nominativ", "Đó là giường bạn à?", "Bổ ngữ sau `sein` (`Ist das ...`) luôn ở `Nominativ`."),
             ("Ich brauche ein Bett.", "ein Bett", "Akkusativ", "Tôi cần một cái giường.", "`ein Bett` là tân ngữ trực tiếp sau `brauche` → `Akkusativ`."),
             ("Das Bett ist gemütlich.", "Das Bett", "Nominativ", "Chiếc giường ấm cúng.", "`Das Bett` là chủ ngữ đứng trước `ist` → `Nominativ`."),
         ],
         "Căn hộ anh ấy yên tĩnh; Đó là giường bạn à?; Tôi cần một cái giường; Chiếc giường ấm cúng.",
         "Sau `ist` và chủ ngữ là `Nominativ`; sau `brauche` là `Akkusativ`. (Đáp án: `Nominativ`, `Nominativ`, `Akkusativ`, `Nominativ`.)"),
        (119, "Phân loại Nominativ / Akkusativ cho 4 cụm từ được gạch chân:",
         [
             ("Hier gibt es keine Toiletten.", "keine Toiletten", "Akkusativ", "Ở đây không có nhà vệ sinh.", "Sau `gibt es` luôn là `Akkusativ`."),
             ("Sind das eure Kinder?", "eure Kinder", "Nominativ", "Đó là con các bạn à?", "Sau `sein` (`Sind das ...`) luôn là `Nominativ`."),
             ("Ich finde euren Garten schön.", "euren Garten", "Akkusativ", "Tôi thấy vườn các bạn đẹp.", "`euren Garten` là tân ngữ sau `finde` → `Akkusativ`."),
             ("Wir kaufen einen Spiegel.", "einen Spiegel", "Akkusativ", "Chúng tôi mua một chiếc gương.", "`einen Spiegel` là tân ngữ sau `kaufen` → `Akkusativ`."),
         ],
         "Ở đây không có nhà vệ sinh; Đó là con các bạn à?; Tôi thấy vườn các bạn đẹp; Chúng tôi mua một chiếc gương.",
         "Sau `gibt es`, `finde`, `kaufen` là `Akkusativ`; sau `sind` là `Nominativ`. (Đáp án: `Akkusativ`, `Nominativ`, `Akkusativ`, `Akkusativ`.)"),
    ]
    for qn, prm, rows_c, tr, exp in plc_specs:
        ans = ", ".join(r[2] for r in rows_c)
        labeled = "; ".join(f"{'abcd'[idx]}) {r[2]}" for idx, r in enumerate(rows_c))
        add_ex(qn, "phan_loai_cach", prm, None, ans, exp, {
            "case_pair": "NomAkk",
            "items": [
                {
                    "sentence": r[0],
                    "target_phrase": r[1],
                    "case": r[2],
                    "translation_vi": r[3],
                    "reason_vi": r[4],
                }
                for r in rows_c
            ],
            "translation": tr,
            "accepted_answers": [ans, labeled],
        })

    # =========================================================================
    # NHÓM 16: VIẾT LẠI & BIẾN ĐỔI CÂU (viet_lai_cau — Câu 120 -> 125)
    # =========================================================================
    vlc_specs = [
        (120, "Viết lại câu theo yêu cầu:",
         "Das ist ein Garten.", "Chuyển sang Akkusativ (bắt đầu bằng `Wir haben ...`)",
         "Wir haben einen Garten.", ["Wir haben einen Garten."], [],
         "Chúng tôi có một khu vườn.",
         "`der Garten` sau `haben` đổi `ein` → `einen`: `Wir haben einen Garten.`",
         "Wir haben einen Garten."),
        (121, "Viết lại câu theo yêu cầu:",
         "Wir haben einen Fernseher.", "Chuyển sang dạng phủ định với `kein-`",
         "Wir haben keinen Fernseher.", ["Wir haben keinen Fernseher."], [],
         "Chúng tôi không có tivi.",
         "Phủ định của `einen` ở Akkusativ là `keinen`: `Wir haben keinen Fernseher.`",
         "Wir haben keinen Fernseher."),
        (122, "Viết lại câu theo yêu cầu:",
         "Das ist der Teppich von Lena.", "Thay cụm `von Lena` bằng mạo từ sở hữu thích hợp",
         "Das ist ihr Teppich.", ["Das ist ihr Teppich."], [],
         "Đó là tấm thảm của cô ấy.",
         "Lena (`sie` → `ihr-`) + `der Teppich` (Nominativ) → `Das ist ihr Teppich.`",
         "Das ist ihr Teppich."),
        (123, "Viết lại câu theo yêu cầu:",
         "Ich finde den Schrank von Peter modern.", "Thay cụm `von Peter` bằng mạo từ sở hữu thích hợp",
         "Ich finde seinen Schrank modern.", ["Ich finde seinen Schrank modern.", "Seinen Schrank finde ich modern."], [],
         "Tôi thấy chiếc tủ của anh ấy hiện đại.",
         "Peter (`er` → `sein-`) + `der Schrank` (Akkusativ) → `Ich finde seinen Schrank modern.`",
         "Ich finde seinen Schrank modern."),
        (124, "Viết lại câu theo yêu cầu:",
         "Wir suchen unseren Kühlschrank.", "Đổi chủ ngữ sang `ihr` (các bạn) và chia lại động từ + mạo từ sở hữu",
         "Ihr sucht euren Kühlschrank.", ["Ihr sucht euren Kühlschrank."],
         ["Ihr sucht eueren Kühlschrank.", "Ihr sucht euern Kühlschrank."],
         "Các bạn đang tìm tủ lạnh của mình.",
         "`suchen` ngôi `ihr` là `sucht`; sở hữu `ihr` ở Akkusativ giống đực có dạng chuẩn thường dùng lược chữ `e` là `euren` → `Ihr sucht euren Kühlschrank.`",
         "Ihr sucht euren Kühlschrank."),
        (125, "Viết lại câu theo yêu cầu:",
         "Das Zimmer hat einen Schrank und ein Bett.", "Đổi số lượng của cả hai đồ vật thành 2 (zwei)",
         "Das Zimmer hat zwei Schränke und zwei Betten. / Das Zimmer hat 2 Schränke und 2 Betten.",
         [
             "Das Zimmer hat zwei Schränke und zwei Betten.",
             "Das Zimmer hat 2 Schränke und 2 Betten.",
         ],
         [],
         "Căn phòng có hai chiếc tủ và hai chiếc giường.",
         "Số nhiều của `der Schrank` là `Schränke`, của `das Bett` là `Betten` → `Das Zimmer hat zwei Schränke und zwei Betten.` / `Das Zimmer hat 2 Schränke und 2 Betten.`",
         "Das Zimmer hat zwei Schränke und zwei Betten."),
    ]
    for qn, prm, src_s, ins_vi, ans, acc, silent_acc, tr, exp, spk in vlc_specs:
        ext_vlc = {
            "source_sentence": src_s,
            "instruction_vi": ins_vi,
            "translation": tr,
            "audio_text": spk,
            "accepted_answers": acc,
        }
        if silent_acc:
            ext_vlc["silent_accepted_answers"] = silent_acc
        add_ex(qn, "viet_lai_cau", prm, None, ans, exp, ext_vlc, xp=20)

    assert len(exs) == 125, f"Số lượng bài tập Bài 4 phải là 125, hiện có {len(exs)}"
    return exs


def seed_lesson_4():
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
        conn.close()
        return
    a1_id = level_a1["id"]

    cursor.execute("SELECT id, title, grammar_content FROM lessons WHERE level_id = ? AND title LIKE 'Bài 4:%' LIMIT 1;", (a1_id,))
    existing_lesson = cursor.fetchone()
    fixed_lesson_id = existing_lesson["id"] if existing_lesson else None
    lesson_id = fixed_lesson_id if fixed_lesson_id else 18

    lesson_title = 'Bài 4: "Menschen und Häuser - Nhà Ở, Cách 1 Nominativ / Cách 4 Akkusativ & Mạo Từ Sở Hữu"'
    grammar_html = build_b4_grammar_html()
    vocabularies = build_b4_vocabs(lesson_id)

    if fixed_lesson_id:
        # Bảo toàn nguyên vẹn Lý thuyết & Từ vựng Bài 4 nếu đã khớp 100% (chống dịch chuyển row ID)
        if existing_lesson["title"] != lesson_title or existing_lesson["grammar_content"] != grammar_html:
            cursor.execute(
                "UPDATE lessons SET level_id = ?, title = ?, grammar_content = ? WHERE id = ?;",
                (a1_id, lesson_title, grammar_html, fixed_lesson_id),
            )
        existing_vocabs = cursor.execute(
            "SELECT lesson_id, german_word, article, vietnamese_meaning, example_sentence FROM vocabularies WHERE lesson_id = ? ORDER BY id;",
            (fixed_lesson_id,),
        ).fetchall()
        existing_vocab_tuples = [tuple(r) for r in existing_vocabs]
        if existing_vocab_tuples != vocabularies:
            cursor.execute("DELETE FROM vocabularies WHERE lesson_id = ?;", (fixed_lesson_id,))
            cursor.executemany(
                "INSERT INTO vocabularies (lesson_id, german_word, article, vietnamese_meaning, example_sentence) VALUES (?, ?, ?, ?, ?);",
                vocabularies,
            )
    else:
        cursor.execute(
            "INSERT INTO lessons (id, level_id, title, grammar_content) VALUES (?, ?, ?, ?);",
            (lesson_id, a1_id, lesson_title, grammar_html),
        )
        cursor.executemany(
            "INSERT INTO vocabularies (lesson_id, german_word, article, vietnamese_meaning, example_sentence) VALUES (?, ?, ?, ?, ?);",
            vocabularies,
        )

    # Cập nhật TẠI CHỖ (in-place UPDATE) giữ nguyên 100% row ID của 125 câu Bài 4 nếu đã tồn tại đủ 125 dòng
    exercises = build_b4_exercises_125(lesson_id)
    existing_ex_rows = cursor.execute(
        "SELECT id FROM exercises WHERE lesson_id = ? ORDER BY id;",
        (lesson_id,),
    ).fetchall()
    if len(existing_ex_rows) == len(exercises):
        for row_obj, ex_tuple in zip(existing_ex_rows, exercises):
            _, ex_type, q_text, opts_json, c_ans, expl, exp_rw, ext_json = ex_tuple
            cursor.execute(
                """
                UPDATE exercises
                SET exercise_type = ?, question = ?, options_json = ?, correct_answer = ?, explanation = ?, exp_reward = ?, extra_data = ?
                WHERE id = ? AND lesson_id = ?;
                """,
                (ex_type, q_text, opts_json, c_ans, expl, exp_rw, ext_json, row_obj["id"], lesson_id),
            )
    else:
        cursor.execute("DELETE FROM exercises WHERE lesson_id = ?;", (lesson_id,))
        cursor.executemany(
            """
            INSERT INTO exercises (lesson_id, exercise_type, question, options_json, correct_answer, explanation, exp_reward, extra_data)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?);
            """,
            exercises,
        )

    conn.commit()
    conn.close()
    print(f"✅ Đã cập nhật hoàn chỉnh Bài 4 (id={lesson_id}): bảo toàn Lý thuyết + {len(vocabularies)} Từ vựng + ID gốc của ĐÚNG {len(exercises)} Bài tập!")


if __name__ == "__main__":
    seed_lesson_4()
