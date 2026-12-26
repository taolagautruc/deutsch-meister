import json
import os
import sys

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from database import get_connection


def build_b3_grammar_html():
    return """
    <div class="space-y-8 text-slate-700 leading-relaxed">
        <!-- BANNER TỔNG QUAN BÀI 3 DEUTSCHMEISTER -->
        <div class="p-6 sm:p-8 rounded-3xl bg-gradient-to-r from-slate-900 via-indigo-950 to-slate-900 text-white shadow-xl border border-slate-800 relative overflow-hidden">
            <div class="relative z-10 space-y-3">
                <div class="flex items-center justify-between flex-wrap gap-2">
                    <span class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-indigo-500/20 border border-indigo-400/30 text-indigo-300 text-xs font-bold">
                        🇩🇪 DeutschMeister A1 • Địa Danh, Phương Hướng & Quá Khứ Đơn Präteritum (Bài 3)
                    </span>
                    <span class="text-xs text-amber-400 font-semibold flex items-center gap-1.5">
                        ⏱️ Thời lượng ước tính: 75 phút • ⚡ 750+ EXP
                    </span>
                </div>
                <h3 class="text-xl sm:text-2xl font-black text-white tracking-tight">
                    Städte – Länder – Sprachen • Địa Danh, Phương Hướng & Thì Quá Khứ Đơn (Präteritum)
                </h3>
                <p class="text-slate-300 text-xs sm:text-sm leading-relaxed max-w-4xl">
                    <b>Mục tiêu bài học:</b> Làm chủ quy tắc mạo từ địa lý (phân biệt rõ nhóm 85% quốc gia không dùng mạo từ vs. nhóm quốc gia đặc biệt bắt buộc đi kèm mạo từ <i>die Schweiz, die Türkei, die Slowakei, der Iran, die USA</i>); ghi nhớ 7 danh lam thắng cảnh biểu tượng của Châu Âu cùng 3 mẫu câu hỏi – đáp địa danh kinh điển; định hướng bản đồ với hệ thống 8 phương hướng (danh từ <i>der Norden...</i> vs. tính từ <i>nördlich...</i>, vị trí trung tâm <i>in der Mitte</i>); làm chủ 3 cấu trúc câu cốt lõi và hệ thống 9 từ để hỏi <i>W-Fragen</i>; sử dụng thành thạo thì Quá khứ đơn (<b>Präteritum</b>) của động từ <b>sein</b> (<i>war / warst / waren / wart</i>) và <b>haben</b> (<i>hatte / hattest</i>) để tự tin kể lại trải nghiệm chuyến du lịch.
                </p>
            </div>
        </div>

        <!-- HỌC PHẦN 1: QUỐC GIA (DIE LÄNDER), NGÔN NGỮ (DIE SPRACHEN) & QUY TẮC MẠO TỪ ĐỊA LÝ -->
        <div class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-5">
            <div class="flex items-center gap-3">
                <span class="w-8 h-8 rounded-xl bg-indigo-600 text-white font-extrabold flex items-center justify-center text-sm shadow-sm">1</span>
                <div>
                    <h4 class="text-lg font-black text-slate-900 tracking-tight">Quốc Gia (Die Länder), Ngôn Ngữ (Die Sprachen) & Mạo Từ Địa Lý</h4>
                    <p class="text-xs text-slate-500">Phân biệt nhóm quốc gia không dùng mạo từ và nhóm quốc gia bắt buộc dùng mạo từ</p>
                </div>
            </div>

            <p class="text-sm text-slate-600">
                Trong tiếng Đức, các quốc gia được chia thành <b>2 nhóm ngữ pháp cực kỳ quan trọng</b>: Nhóm <b>không có mạo từ</b> (chiếm khoảng 85% các nước trên thế giới) và Nhóm <b>bắt buộc phải đi kèm mạo từ</b> (<i>die</i>, <i>der</i>, hoặc <i>die</i> số nhiều).
            </p>

            <!-- 1.1 Bảng 13 Quốc gia không mạo từ -->
            <div class="space-y-3">
                <h5 class="text-xs font-bold uppercase tracking-wider text-slate-500">1.1. Bảng 12 Quốc gia Không dùng Mạo từ & Ngôn ngữ tương ứng</h5>
                <p class="text-xs text-slate-600">
                    Khi nói <i>"đến từ"</i> dùng giới từ <b>aus</b>, khi nói <i>"ở tại"</i> dùng giới từ <b>in</b>, và khi nói <i>"đi đến"</i> dùng giới từ <b>nach</b> (không cần mạo từ ở giữa):
                </p>
                <div class="overflow-x-auto rounded-2xl border border-slate-200">
                    <table class="w-full text-left text-xs">
                        <thead class="bg-slate-100 text-slate-700 font-bold border-b border-slate-200">
                            <tr>
                                <th class="p-3">Quốc gia (Land)</th>
                                <th class="p-3">Nghĩa tiếng Việt</th>
                                <th class="p-3">Ngôn ngữ chính (Sprache)</th>
                                <th class="p-3">Nghĩa tiếng Việt</th>
                                <th class="p-3">Câu ví dụ chuẩn & Phát âm</th>
                            </tr>
                        </thead>
                        <tbody class="divide-y divide-slate-100">
                            <tr class="hover:bg-slate-50 transition">
                                <td class="p-3 font-bold text-indigo-700">Deutschland</td>
                                <td class="p-3">Nước Đức</td>
                                <td class="p-3 font-semibold text-purple-700">Deutsch</td>
                                <td class="p-3">Tiếng Đức</td>
                                <td class="p-3 flex items-center justify-between gap-2">
                                    <span class="italic text-slate-700">"Ich komme aus Deutschland und spreche Deutsch."</span>
                                    <button onclick="speakGerman('Ich komme aus Deutschland und spreche Deutsch.')" class="px-2 py-1 rounded-lg bg-indigo-50 text-indigo-700 font-bold hover:bg-indigo-100 transition cursor-pointer">🔊</button>
                                </td>
                            </tr>
                            <tr class="hover:bg-slate-50 transition">
                                <td class="p-3 font-bold text-indigo-700">Österreich</td>
                                <td class="p-3">Nước Áo</td>
                                <td class="p-3 font-semibold text-purple-700">Deutsch</td>
                                <td class="p-3">Tiếng Đức</td>
                                <td class="p-3 flex items-center justify-between gap-2">
                                    <span class="italic text-slate-700">"Wien liegt in Österreich. Man spricht dort Deutsch."</span>
                                    <button onclick="speakGerman('Wien liegt in Österreich. Man spricht dort Deutsch.')" class="px-2 py-1 rounded-lg bg-indigo-50 text-indigo-700 font-bold hover:bg-indigo-100 transition cursor-pointer">🔊</button>
                                </td>
                            </tr>
                            <tr class="hover:bg-slate-50 transition">
                                <td class="p-3 font-bold text-indigo-700">Italien</td>
                                <td class="p-3">Nước Ý</td>
                                <td class="p-3 font-semibold text-purple-700">Italienisch</td>
                                <td class="p-3">Tiếng Ý</td>
                                <td class="p-3 flex items-center justify-between gap-2">
                                    <span class="italic text-slate-700">"Pisa liegt in Italien. Man spricht dort Italienisch."</span>
                                    <button onclick="speakGerman('Pisa liegt in Italien. Man spricht dort Italienisch.')" class="px-2 py-1 rounded-lg bg-indigo-50 text-indigo-700 font-bold hover:bg-indigo-100 transition cursor-pointer">🔊</button>
                                </td>
                            </tr>
                            <tr class="hover:bg-slate-50 transition">
                                <td class="p-3 font-bold text-indigo-700">Spanien</td>
                                <td class="p-3">Tây Ban Nha</td>
                                <td class="p-3 font-semibold text-purple-700">Spanisch</td>
                                <td class="p-3">Tiếng Tây Ban Nha</td>
                                <td class="p-3 flex items-center justify-between gap-2">
                                    <span class="italic text-slate-700">"Carlos kommt aus Spanien und spricht Spanisch."</span>
                                    <button onclick="speakGerman('Carlos kommt aus Spanien und spricht Spanisch.')" class="px-2 py-1 rounded-lg bg-indigo-50 text-indigo-700 font-bold hover:bg-indigo-100 transition cursor-pointer">🔊</button>
                                </td>
                            </tr>
                            <tr class="hover:bg-slate-50 transition">
                                <td class="p-3 font-bold text-indigo-700">Griechenland</td>
                                <td class="p-3">Hy Lạp</td>
                                <td class="p-3 font-semibold text-purple-700">Griechisch</td>
                                <td class="p-3">Tiếng Hy Lạp</td>
                                <td class="p-3 flex items-center justify-between gap-2">
                                    <span class="italic text-slate-700">"Athen liegt in Griechenland. Man spricht dort Griechisch."</span>
                                    <button onclick="speakGerman('Athen liegt in Griechenland. Man spricht dort Griechisch.')" class="px-2 py-1 rounded-lg bg-indigo-50 text-indigo-700 font-bold hover:bg-indigo-100 transition cursor-pointer">🔊</button>
                                </td>
                            </tr>
                            <tr class="hover:bg-slate-50 transition">
                                <td class="p-3 font-bold text-indigo-700">Frankreich</td>
                                <td class="p-3">Nước Pháp</td>
                                <td class="p-3 font-semibold text-purple-700">Französisch</td>
                                <td class="p-3">Tiếng Pháp</td>
                                <td class="p-3 flex items-center justify-between gap-2">
                                    <span class="italic text-slate-700">"Der Eiffelturm ist in Frankreich. Wir sprechen Französisch."</span>
                                    <button onclick="speakGerman('Der Eiffelturm ist in Frankreich. Wir sprechen Französisch.')" class="px-2 py-1 rounded-lg bg-indigo-50 text-indigo-700 font-bold hover:bg-indigo-100 transition cursor-pointer">🔊</button>
                                </td>
                            </tr>
                            <tr class="hover:bg-slate-50 transition">
                                <td class="p-3 font-bold text-indigo-700">England</td>
                                <td class="p-3">Nước Anh (England) <span class="text-xs text-slate-500 block">(Vương quốc Anh = Großbritannien / das Vereinigte Königreich)</span></td>
                                <td class="p-3 font-semibold text-purple-700">Englisch</td>
                                <td class="p-3">Tiếng Anh</td>
                                <td class="p-3 flex items-center justify-between gap-2">
                                    <span class="italic text-slate-700">"Der Big Ben ist in England. Sprichst du Englisch?"</span>
                                    <button onclick="speakGerman('Der Big Ben ist in England. Sprichst du Englisch?')" class="px-2 py-1 rounded-lg bg-indigo-50 text-indigo-700 font-bold hover:bg-indigo-100 transition cursor-pointer">🔊</button>
                                </td>
                            </tr>
                            <tr class="hover:bg-slate-50 transition">
                                <td class="p-3 font-bold text-indigo-700">Polen</td>
                                <td class="p-3">Ba Lan</td>
                                <td class="p-3 font-semibold text-purple-700">Polnisch</td>
                                <td class="p-3">Tiếng Ba Lan</td>
                                <td class="p-3 flex items-center justify-between gap-2">
                                    <span class="italic text-slate-700">"Mein Freund kommt aus Polen und spricht Polnisch."</span>
                                    <button onclick="speakGerman('Mein Freund kommt aus Polen und spricht Polnisch.')" class="px-2 py-1 rounded-lg bg-indigo-50 text-indigo-700 font-bold hover:bg-indigo-100 transition cursor-pointer">🔊</button>
                                </td>
                            </tr>
                            <tr class="hover:bg-slate-50 transition">
                                <td class="p-3 font-bold text-indigo-700">Tschechien</td>
                                <td class="p-3">Cộng hòa Séc</td>
                                <td class="p-3 font-semibold text-purple-700">Tschechisch</td>
                                <td class="p-3">Tiếng Séc</td>
                                <td class="p-3 flex items-center justify-between gap-2">
                                    <span class="italic text-slate-700">"Prag liegt in Tschechien. Dort spricht man Tschechisch."</span>
                                    <button onclick="speakGerman('Prag liegt in Tschechien. Dort spricht man Tschechisch.')" class="px-2 py-1 rounded-lg bg-indigo-50 text-indigo-700 font-bold hover:bg-indigo-100 transition cursor-pointer">🔊</button>
                                </td>
                            </tr>
                            <tr class="hover:bg-slate-50 transition">
                                <td class="p-3 font-bold text-indigo-700">Russland</td>
                                <td class="p-3">Nước Nga</td>
                                <td class="p-3 font-semibold text-purple-700">Russisch</td>
                                <td class="p-3">Tiếng Nga</td>
                                <td class="p-3 flex items-center justify-between gap-2">
                                    <span class="italic text-slate-700">"Moskau ist in Russland. Anna spricht Russisch."</span>
                                    <button onclick="speakGerman('Moskau ist in Russland. Anna spricht Russisch.')" class="px-2 py-1 rounded-lg bg-indigo-50 text-indigo-700 font-bold hover:bg-indigo-100 transition cursor-pointer">🔊</button>
                                </td>
                            </tr>
                            <tr class="hover:bg-slate-50 transition">
                                <td class="p-3 font-bold text-indigo-700">China</td>
                                <td class="p-3">Trung Quốc</td>
                                <td class="p-3 font-semibold text-purple-700">Chinesisch</td>
                                <td class="p-3">Tiếng Trung Quốc</td>
                                <td class="p-3 flex items-center justify-between gap-2">
                                    <span class="italic text-slate-700">"Frau Wang kommt aus China und spricht Chinesisch."</span>
                                    <button onclick="speakGerman('Frau Wang kommt aus China und spricht Chinesisch.')" class="px-2 py-1 rounded-lg bg-indigo-50 text-indigo-700 font-bold hover:bg-indigo-100 transition cursor-pointer">🔊</button>
                                </td>
                            </tr>
                            <tr class="hover:bg-slate-50 transition">
                                <td class="p-3 font-bold text-indigo-700">Vietnam</td>
                                <td class="p-3">Việt Nam</td>
                                <td class="p-3 font-semibold text-purple-700">Vietnamesisch</td>
                                <td class="p-3">Tiếng Việt</td>
                                <td class="p-3 flex items-center justify-between gap-2">
                                    <span class="italic text-slate-700">"Ich komme aus Vietnam und spreche Vietnamesisch."</span>
                                    <button onclick="speakGerman('Ich komme aus Vietnam und spreche Vietnamesisch.')" class="px-2 py-1 rounded-lg bg-indigo-50 text-indigo-700 font-bold hover:bg-indigo-100 transition cursor-pointer">🔊</button>
                                </td>
                            </tr>
                        </tbody>
                    </table>
                </div>

                <div class="p-4 rounded-2xl bg-amber-50 border border-amber-200 text-xs text-slate-700 space-y-1.5">
                    <p class="font-bold text-amber-900">💡 Ghi chú Ngữ pháp về Tên Ngôn ngữ & Động từ sprechen:</p>
                    <p>• Hầu hết tên ngôn ngữ đều kết thúc bằng hậu tố <b>-isch</b> (đọc là <code>[ɪʃ]</code>).</p>
                    <p>• Động từ đi kèm ngôn ngữ là <b>sprechen</b> (nói) — biến âm <code>e → i</code> ở ngôi <code>du</code> và <code>er/sie/es</code>: <i>ich spreche, <b>du sprichst</b>, <b>er spricht</b>, wir sprechen, ihr sprecht, sie/Sie sprechen</i>.</p>
                </div>
            </div>

            <!-- 1.2 Nhóm Quốc gia Bắt buộc có Mạo từ -->
            <div class="space-y-3 pt-3 border-t border-slate-100">
                <h5 class="text-xs font-bold uppercase tracking-wider text-slate-500">1.2. Nhóm Quốc gia ĐẶC BIỆT Bắt buộc có Mạo từ (Länder mit Artikel)</h5>
                <p class="text-xs text-slate-600">
                    Khi đi kèm với giới từ <b>aus</b> (<i>đến từ</i>) hoặc <b>in</b> (<i>ở tại</i>), mạo từ của các nước này sẽ <b>biến đổi theo Cách 3 (Dativ)</b>:
                </p>
                <div class="overflow-x-auto rounded-2xl border border-rose-200 bg-rose-50/20">
                    <table class="w-full text-left text-xs">
                        <thead class="bg-rose-100/70 text-rose-900 font-bold border-b border-rose-200">
                            <tr>
                                <th class="p-3">Phân nhóm Giống</th>
                                <th class="p-3">Quốc gia gốc (Nominativ)</th>
                                <th class="p-3">Nghĩa tiếng Việt</th>
                                <th class="p-3">Ngôn ngữ</th>
                                <th class="p-3">Đến từ (aus + Dativ)</th>
                                <th class="p-3">Ở tại (in + Dativ)</th>
                            </tr>
                        </thead>
                        <tbody class="divide-y divide-rose-100">
                            <tr class="hover:bg-white/60 transition">
                                <td class="p-3 font-bold text-rose-700">1. Giống cái (die)</td>
                                <td class="p-3 font-black text-slate-900">die Schweiz</td>
                                <td class="p-3">Thụy Sỹ</td>
                                <td class="p-3">Deutsch, Französisch, Italienisch</td>
                                <td class="p-3 font-bold text-indigo-700">aus der Schweiz</td>
                                <td class="p-3 font-bold text-emerald-700">in der Schweiz</td>
                            </tr>
                            <tr class="hover:bg-white/60 transition">
                                <td class="p-3 font-bold text-rose-700">1. Giống cái (die)</td>
                                <td class="p-3 font-black text-slate-900">die Türkei</td>
                                <td class="p-3">Thổ Nhĩ Kỳ</td>
                                <td class="p-3">Türkisch</td>
                                <td class="p-3 font-bold text-indigo-700">aus der Türkei</td>
                                <td class="p-3 font-bold text-emerald-700">in der Türkei</td>
                            </tr>
                            <tr class="hover:bg-white/60 transition">
                                <td class="p-3 font-bold text-rose-700">1. Giống cái (die)</td>
                                <td class="p-3 font-black text-slate-900">die Slowakei</td>
                                <td class="p-3">Slovakia</td>
                                <td class="p-3">Slowakisch</td>
                                <td class="p-3 font-bold text-indigo-700">aus der Slowakei</td>
                                <td class="p-3 font-bold text-emerald-700">in der Slowakei</td>
                            </tr>
                            <tr class="hover:bg-white/60 transition">
                                <td class="p-3 font-bold text-blue-700">2. Giống đực (der)</td>
                                <td class="p-3 font-black text-slate-900">der Iran</td>
                                <td class="p-3">Iran</td>
                                <td class="p-3">Persisch (tiếng Ba Tư)</td>
                                <td class="p-3 font-bold text-indigo-700">aus dem Iran</td>
                                <td class="p-3 font-bold text-emerald-700">im (in dem) Iran</td>
                            </tr>
                            <tr class="hover:bg-white/60 transition">
                                <td class="p-3 font-bold text-purple-700">3. Số nhiều (die Pl.)</td>
                                <td class="p-3 font-black text-slate-900">die USA</td>
                                <td class="p-3">Nước Mỹ</td>
                                <td class="p-3">Englisch</td>
                                <td class="p-3 font-bold text-indigo-700">aus den USA</td>
                                <td class="p-3 font-bold text-emerald-700">in den USA</td>
                            </tr>
                            <tr class="hover:bg-white/60 transition">
                                <td class="p-3 font-bold text-purple-700">3. Số nhiều (die Pl.)</td>
                                <td class="p-3 font-black text-slate-900">die Niederlande</td>
                                <td class="p-3">Hà Lan</td>
                                <td class="p-3">Niederländisch</td>
                                <td class="p-3 font-bold text-indigo-700">aus den Niederlanden</td>
                                <td class="p-3 font-bold text-emerald-700">in den Niederlanden</td>
                            </tr>
                        </tbody>
                    </table>
                </div>

                <p class="text-xs text-slate-700 bg-rose-50/70 border border-rose-200 rounded-2xl p-3.5">
                    ✈️ Đi đến các nước này dùng <code>in</code> + Akkusativ: <code>in die Schweiz</code>, <code>in die Türkei</code>, <code>in die Slowakei</code>, <code>in den Iran</code>, <code>in die USA</code>, <code>in die Niederlande</code>.
                </p>

                <div class="p-4 rounded-2xl bg-indigo-50 border border-indigo-200 text-xs text-indigo-950 space-y-1">
                    <p class="font-bold text-indigo-900">🔥 Mẹo Vàng Ghi Nhớ:</p>
                    <p>• Mọi quốc gia tận cùng bằng hậu tố <b>-ei</b> (<i>die Türkei, die Slowakei, die Mongolei</i>) luôn luôn mang giống cái (<b>die</b>).</p>
                    <p>• Thụy Sỹ (<b>die Schweiz</b>) có 3 ngôn ngữ chính trong bài: <i>Deutsch, Französisch, Italienisch</i> (thực tế còn ngôn ngữ chính thức thứ 4 là <i>Rätoromanisch</i>).</p>
                    <p>• Với <b>der Iran</b>, ngôn ngữ chính thức là <b>Persisch</b> (tiếng Ba Tư), không phải "Iranisch".</p>
                </div>
            </div>
        </div>

        <!-- HỌC PHẦN 2: DANH LAM THẮNG CẢNH CHÂU ÂU (SEHENSWÜRDIGKEITEN) -->
        <div class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-5">
            <div class="flex items-center gap-3">
                <span class="w-8 h-8 rounded-xl bg-indigo-600 text-white font-extrabold flex items-center justify-center text-sm shadow-sm">2</span>
                <div>
                    <h4 class="text-lg font-black text-slate-900 tracking-tight">Danh Lam Thắng Cảnh Châu Âu (Sehenswürdigkeiten in Europa)</h4>
                    <p class="text-xs text-slate-500">7 Công trình kiến trúc biểu tượng & 3 mẫu câu hỏi – đáp kinh điển</p>
                </div>
            </div>

            <p class="text-sm text-slate-600">
                Danh từ <b>die Sehenswürdigkeit</b> (số nhiều: <i>die Sehenswürdigkeiten</i>) có nghĩa là <i>danh lam thắng cảnh / điểm tham quan đáng xem</i> (ghép từ <code>sehen</code> = nhìn/xem + <code>würdig</code> = xứng đáng + hậu tố <code>-keit</code> mang giống cái).
            </p>

            <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4 text-xs">
                <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 space-y-2">
                    <div class="flex items-center justify-between">
                        <span class="px-2 py-0.5 rounded-md bg-rose-100 text-rose-800 font-bold">die (Giống cái)</span>
                        <button onclick="speakGerman('die Akropolis in Athen, Griechenland')" class="text-indigo-600 font-bold hover:underline">🔊</button>
                    </div>
                    <h5 class="text-base font-black text-slate-900">die Akropolis</h5>
                    <p class="text-slate-600">Thành cổ Akropolis</p>
                    <p class="text-indigo-700 font-semibold">📍 Athen, Griechenland (Hy Lạp)</p>
                </div>

                <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 space-y-2">
                    <div class="flex items-center justify-between">
                        <span class="px-2 py-0.5 rounded-md bg-blue-100 text-blue-800 font-bold">der (Giống đực)</span>
                        <button onclick="speakGerman('der Big Ben in London, England')" class="text-indigo-600 font-bold hover:underline">🔊</button>
                    </div>
                    <h5 class="text-base font-black text-slate-900">der Big Ben</h5>
                    <p class="text-slate-600">Tháp đồng hồ Big Ben (theo <i>der Turm</i>)</p>
                    <p class="text-indigo-700 font-semibold">📍 London, England (Anh)</p>
                </div>

                <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 space-y-2">
                    <div class="flex items-center justify-between">
                        <span class="px-2 py-0.5 rounded-md bg-blue-100 text-blue-800 font-bold">der (Giống đực)</span>
                        <button onclick="speakGerman('der Eiffelturm in Paris, Frankreich')" class="text-indigo-600 font-bold hover:underline">🔊</button>
                    </div>
                    <h5 class="text-base font-black text-slate-900">der Eiffelturm</h5>
                    <p class="text-slate-600">Tháp Eiffel (ghép với <i>der Turm</i>)</p>
                    <p class="text-indigo-700 font-semibold">📍 Paris, Frankreich (Pháp)</p>
                </div>

                <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 space-y-2">
                    <div class="flex items-center justify-between">
                        <span class="px-2 py-0.5 rounded-md bg-blue-100 text-blue-800 font-bold">der (Giống đực)</span>
                        <button onclick="speakGerman('der Schiefe Turm von Pisa in Pisa, Italien')" class="text-indigo-600 font-bold hover:underline">🔊</button>
                    </div>
                    <h5 class="text-base font-black text-slate-900">der Schiefe Turm (von Pisa)</h5>
                    <p class="text-slate-600">Tháp nghiêng Pisa (<i>schief</i> = nghiêng)</p>
                    <p class="text-indigo-700 font-semibold">📍 Pisa, Italien (Ý)</p>
                </div>

                <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 space-y-2">
                    <div class="flex items-center justify-between">
                        <span class="px-2 py-0.5 rounded-md bg-blue-100 text-blue-800 font-bold">der (Giống đực)</span>
                        <button onclick="speakGerman('der Prater in Wien, Österreich')" class="text-indigo-600 font-bold hover:underline">🔊</button>
                    </div>
                    <h5 class="text-base font-black text-slate-900">der Prater</h5>
                    <p class="text-slate-600">Công viên giải trí Prater</p>
                    <p class="text-indigo-700 font-semibold">📍 Wien, Österreich (Áo)</p>
                </div>

                <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 space-y-2">
                    <div class="flex items-center justify-between">
                        <span class="px-2 py-0.5 rounded-md bg-emerald-100 text-emerald-800 font-bold">das (Giống trung)</span>
                        <button onclick="speakGerman('das Brandenburger Tor in Berlin, Deutschland')" class="text-indigo-600 font-bold hover:underline">🔊</button>
                    </div>
                    <h5 class="text-base font-black text-slate-900">das Brandenburger Tor</h5>
                    <p class="text-slate-600">Cổng Brandenburg (theo <i>das Tor</i> = cái cổng)</p>
                    <p class="text-indigo-700 font-semibold">📍 Berlin, Deutschland (Đức)</p>
                </div>

                <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 space-y-2">
                    <div class="flex items-center justify-between">
                        <span class="px-2 py-0.5 rounded-md bg-blue-100 text-blue-800 font-bold">der (Giống đực)</span>
                        <button onclick="speakGerman('der Rote Platz in Moskau, Russland')" class="text-indigo-600 font-bold hover:underline">🔊</button>
                    </div>
                    <h5 class="text-base font-black text-slate-900">der Rote Platz</h5>
                    <p class="text-slate-600">Quảng trường Đỏ (theo <i>der Platz</i>)</p>
                    <p class="text-indigo-700 font-semibold">📍 Moskau, Russland (Nga)</p>
                </div>
            </div>

            <!-- 2.2 Ba mẫu câu hỏi đáp kinh điển -->
            <div class="p-5 rounded-2xl bg-slate-900 text-white space-y-3 text-xs">
                <p class="text-amber-400 font-bold text-sm">💬 Ba Mẫu Câu Hỏi – Đáp Kinh Điển Về Địa Danh:</p>
                <div class="space-y-2 text-slate-300">
                    <div class="flex items-baseline justify-between gap-2 border-b border-slate-800 pb-2">
                        <div>
                            <b class="text-white">1. Hỏi tên công trình:</b> <i>Was ist das?</i>
                            <span class="block text-slate-400">→ Trả lời: <b>Das ist die Akropolis. / Das ist das Brandenburger Tor.</b> (giữ nguyên mạo từ ở Nominativ).</span>
                        </div>
                        <button onclick="speakGerman('Was ist das? Das ist die Akropolis. Das ist das Brandenburger Tor.')" class="text-amber-400 font-bold shrink-0 cursor-pointer">🔊</button>
                    </div>
                    <div class="flex items-baseline justify-between gap-2 border-b border-slate-800 pb-2">
                        <div>
                            <b class="text-white">2. Hỏi vị trí thành phố (kèm tiểu từ ngữ khí 'denn'):</b> <i>Wo ist denn das?</i>
                            <span class="block text-slate-400">→ Trả lời: <b>Das ist in Athen. / Das ist in Paris.</b> (Tiểu từ <i>denn</i> thể hiện sự tò mò, thân thiện: "Thế nó ở đâu vậy?").</span>
                        </div>
                        <button onclick="speakGerman('Wo ist denn das? Das ist in Athen. Das ist in Paris.')" class="text-amber-400 font-bold shrink-0 cursor-pointer">🔊</button>
                    </div>
                    <div class="flex items-baseline justify-between gap-2">
                        <div>
                            <b class="text-white">3. Hỏi quốc gia:</b> <i>In welchem Land ist das?</i>
                            <span class="block text-slate-400">→ Trả lời: <b>Athen ist in Griechenland. / Wien ist in Österreich.</b></span>
                        </div>
                        <button onclick="speakGerman('In welchem Land ist das? Athen ist in Griechenland. Wien ist in Österreich.')" class="text-amber-400 font-bold shrink-0 cursor-pointer">🔊</button>
                    </div>
                </div>
            </div>
        </div>

        <!-- HỌC PHẦN 3: ĐỊNH HƯỚNG BẢN ĐỒ & 8 PHƯƠNG HƯỚNG (HIMMELSRICHTUNGEN) -->
        <div class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-5">
            <div class="flex items-center gap-3">
                <span class="w-8 h-8 rounded-xl bg-indigo-600 text-white font-extrabold flex items-center justify-center text-sm shadow-sm">3</span>
                <div>
                    <h4 class="text-lg font-black text-slate-900 tracking-tight">Định Hướng Bản Đồ & Hệ Thống 8 Phương Hướng</h4>
                    <p class="text-xs text-slate-500">Danh từ (der) vs. Tính từ (-lich), quy tắc ghép Bắc/Nam trước Đông/Tây & 2 cách trả lời vị trí</p>
                </div>
            </div>

            <div class="p-4 rounded-2xl bg-amber-50 border border-amber-200 text-xs text-slate-700 space-y-2">
                <p class="font-bold text-amber-900">⚠️ 3 Quy Tắc Vàng Về Phương Hướng Trong Tiếng Đức:</p>
                <p>1. <b>Mọi danh từ chỉ phương hướng đều mang giống đực (der)</b>: <i>der Norden, der Süden, der Osten, der Westen</i>. Khi nói <i>"ở phía..."</i> dùng <b>im (= in dem)</b> + Danh từ phương hướng + <b>von</b>.</p>
                <p>2. <b>Khi chuyển sang Tính từ/Trạng từ chỉ hướng (-lich)</b>: Bỏ đuôi <b>-en</b>, thêm hậu tố <b>-lich</b>, viết thường và thêm <b>Umlaut (¨)</b> ở <i>Norden / Osten</i>: <i>Norden → <b>nördlich</b></i>, <i>Süden → <b>südlich</b></i>, <i>Osten → <b>östlich</b></i>, <i>Westen → <b>westlich</b></i> (không Umlaut). Khi dùng tính từ <b>tuyệt đối KHÔNG có "im"</b>!</p>
                <p>3. <b>Thứ tự ghép 4 hướng phụ (Đông Bắc, Đông Nam...)</b>: Ngược lại với tiếng Việt, <b>tiếng Đức đặt Bắc (Nord-) / Nam (Süd-) lên trước</b>, sau đó mới ghép với Đông (-osten) / Tây (-westen): <i>Đông Bắc = <b>der Nordosten / nordöstlich</b></i>.</p>
            </div>

            <!-- Bảng 8 phương hướng và vị trí trung tâm -->
            <div class="overflow-x-auto rounded-2xl border border-slate-200">
                <table class="w-full text-left text-xs">
                    <thead class="bg-slate-100 text-slate-700 font-bold border-b border-slate-200">
                        <tr>
                            <th class="p-3">Hướng</th>
                            <th class="p-3">Danh từ (der)</th>
                            <th class="p-3">Cụm Danh từ (im ... von)</th>
                            <th class="p-3">Tính từ (...lich von)</th>
                            <th class="p-3">Ví dụ mẫu chuẩn</th>
                        </tr>
                    </thead>
                    <tbody class="divide-y divide-slate-100">
                        <tr class="hover:bg-slate-50 transition">
                            <td class="p-3 font-bold text-slate-900">Bắc (North)</td>
                            <td class="p-3 font-bold text-blue-700">der Norden</td>
                            <td class="p-3 font-semibold text-indigo-700">im Norden von</td>
                            <td class="p-3 font-semibold text-purple-700">nördlich von</td>
                            <td class="p-3">Hanoi liegt <b>im Norden von</b> Vietnam (<b>nördlich von</b> Hue).</td>
                        </tr>
                        <tr class="hover:bg-slate-50 transition">
                            <td class="p-3 font-bold text-slate-900">Nam (South)</td>
                            <td class="p-3 font-bold text-blue-700">der Süden</td>
                            <td class="p-3 font-semibold text-indigo-700">im Süden von</td>
                            <td class="p-3 font-semibold text-purple-700">südlich von</td>
                            <td class="p-3">Ho-Chi-Minh-Stadt liegt <b>im Süden von</b> Vietnam. Nha Trang liegt <b>südlich von</b> Da Nang.</td>
                        </tr>
                        <tr class="hover:bg-slate-50 transition">
                            <td class="p-3 font-bold text-slate-900">Đông (East)</td>
                            <td class="p-3 font-bold text-blue-700">der Osten</td>
                            <td class="p-3 font-semibold text-indigo-700">im Osten von</td>
                            <td class="p-3 font-semibold text-purple-700">östlich von</td>
                            <td class="p-3">Berlin liegt <b>im Osten von</b> Deutschland (<b>östlich von</b> Magdeburg).</td>
                        </tr>
                        <tr class="hover:bg-slate-50 transition">
                            <td class="p-3 font-bold text-slate-900">Tây (West)</td>
                            <td class="p-3 font-bold text-blue-700">der Westen</td>
                            <td class="p-3 font-semibold text-indigo-700">im Westen von</td>
                            <td class="p-3 font-semibold text-purple-700">westlich von</td>
                            <td class="p-3">Aachen liegt <b>im Westen von</b> Deutschland (<b>westlich von</b> Köln).</td>
                        </tr>
                        <tr class="hover:bg-slate-50 transition">
                            <td class="p-3 font-bold text-slate-900">Đông Bắc (Northeast)</td>
                            <td class="p-3 font-bold text-blue-700">der Nordosten</td>
                            <td class="p-3 font-semibold text-indigo-700">im Nordosten von</td>
                            <td class="p-3 font-semibold text-purple-700">nordöstlich von</td>
                            <td class="p-3">Lang Son liegt <b>im Nordosten von</b> Vietnam (<b>nordöstlich von</b> Hanoi).</td>
                        </tr>
                        <tr class="hover:bg-slate-50 transition">
                            <td class="p-3 font-bold text-slate-900">Đông Nam (Southeast)</td>
                            <td class="p-3 font-bold text-blue-700">der Südosten</td>
                            <td class="p-3 font-semibold text-indigo-700">im Südosten von</td>
                            <td class="p-3 font-semibold text-purple-700">südöstlich von</td>
                            <td class="p-3">Passau liegt <b>im Südosten von</b> Deutschland (<b>südöstlich von</b> Nürnberg).</td>
                        </tr>
                        <tr class="hover:bg-slate-50 transition">
                            <td class="p-3 font-bold text-slate-900">Tây Bắc (Northwest)</td>
                            <td class="p-3 font-bold text-blue-700">der Nordwesten</td>
                            <td class="p-3 font-semibold text-indigo-700">im Nordwesten von</td>
                            <td class="p-3 font-semibold text-purple-700">nordwestlich von</td>
                            <td class="p-3">Lao Cai liegt <b>im Nordwesten von</b> Vietnam (<b>nordwestlich von</b> Hanoi).</td>
                        </tr>
                        <tr class="hover:bg-slate-50 transition">
                            <td class="p-3 font-bold text-slate-900">Tây Nam (Southwest)</td>
                            <td class="p-3 font-bold text-blue-700">der Südwesten</td>
                            <td class="p-3 font-semibold text-indigo-700">im Südwesten von</td>
                            <td class="p-3 font-semibold text-purple-700">südwestlich von</td>
                            <td class="p-3">Can Tho liegt <b>im Südwesten von</b> Vietnam (<b>südwestlich von</b> Ho-Chi-Minh-Stadt).</td>
                        </tr>
                        <tr class="hover:bg-rose-50/50 transition">
                            <td class="p-3 font-bold text-rose-700">Miền Trung / Ở giữa</td>
                            <td class="p-3 font-bold text-rose-700">die Mitte (Giống cái!)</td>
                            <td class="p-3 font-semibold text-rose-700">in der Mitte von</td>
                            <td class="p-3 italic text-slate-400">— (Không có dạng -lich)</td>
                            <td class="p-3 font-bold text-rose-900">Da Nang liegt <b>in der Mitte von</b> Vietnam.</td>
                        </tr>
                    </tbody>
                </table>
            </div>

            <!-- Hai cách trả lời câu hỏi Wo liegt...? -->
            <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs">
                <div class="p-4 rounded-2xl bg-indigo-50 border border-indigo-200 space-y-2">
                    <div class="inline-block px-3 py-1.5 rounded-lg bg-indigo-600 text-white font-bold leading-snug pt-1.5">Cách 1: Dùng Cụm Danh Từ (im ... von) — Nằm BÊN TRONG</div>
                    <p class="text-slate-800 font-semibold">Công thức: <code>[Địa điểm A] + liegt + im [Danh từ hướng] + von + [Địa điểm B].</code></p>
                    <p class="text-slate-700 italic">Ý nghĩa: Địa điểm A nằm <b>bên trong</b> địa điểm B, ở phía...</p>
                    <p class="text-slate-600 italic">👉 "Hamburg liegt <b>im Norden von</b> Deutschland." <span class="text-indigo-700 font-medium">(Hamburg nằm ở miền Bắc nước Đức — nằm trong nước Đức)</span></p>
                    <p class="text-slate-600 italic">👉 "Hai Phong liegt <b>im Nordosten von</b> Vietnam." <span class="text-indigo-700 font-medium">(Hải Phòng nằm ở phía Đông Bắc Việt Nam)</span></p>
                </div>

                <div class="p-4 rounded-2xl bg-purple-50 border border-purple-200 space-y-2">
                    <div class="inline-block px-3 py-1.5 rounded-lg bg-purple-600 text-white font-bold leading-snug pt-1.5">Cách 2: Dùng Tính Từ (-lich von) — Nằm BÊN NGOÀI</div>
                    <p class="text-slate-800 font-semibold">Công thức: <code>[Địa điểm A] + liegt + [Tính từ -lich] + von + [Địa điểm B].</code></p>
                    <p class="text-slate-700 italic">Ý nghĩa: Địa điểm A nằm <b>bên ngoài</b> địa điểm B, về phía...</p>
                    <p class="text-slate-600 italic">👉 "Hamburg liegt <b>nordwestlich von</b> Berlin." <span class="text-purple-700 font-medium">(Hamburg nằm về phía Tây Bắc của Berlin — nằm ngoài Berlin)</span></p>
                    <p class="text-slate-600 italic">👉 "Österreich liegt <b>südlich von</b> Deutschland." <span class="text-purple-700 font-medium">(Nước Áo nằm về phía Nam của nước Đức — nằm ngoài Đức)</span></p>
                </div>
            </div>
        </div>

        <!-- HỌC PHẦN 4: BA CẤU TRÚC CÂU TRỌNG TÂM & 9 TỪ ĐỂ HỎI (W-FRAGEN) -->
        <div class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-5">
            <div class="flex items-center gap-3">
                <span class="w-8 h-8 rounded-xl bg-indigo-600 text-white font-extrabold flex items-center justify-center text-sm shadow-sm">4</span>
                <div>
                    <h4 class="text-lg font-black text-slate-900 tracking-tight">Ba Cấu Trúc Câu Cốt Lõi & Bảng 9 Từ Để Hỏi (W-Fragen)</h4>
                    <p class="text-xs text-slate-500">Vị trí động từ chia (Position 1 vs. Position 2) và cách chuyển đổi câu trần thuật sang câu hỏi</p>
                </div>
            </div>

            <div class="grid grid-cols-1 md:grid-cols-3 gap-4 text-xs">
                <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 space-y-2">
                    <div class="inline-block px-3 py-1.5 rounded-lg bg-blue-100 text-blue-800 font-bold leading-snug pt-1.5">1. Câu Trần Thuật (Aussagesatz)</div>
                    <div>
                        <p class="font-bold text-slate-900">S + V (Pos 2) + O...</p>
                        <p class="text-[11px] text-slate-500 italic">(Hoặc Trạng ngữ (Pos 1) + V (Pos 2) + S...)</p>
                    </div>
                    <p class="text-slate-600">Động từ chia luôn đứng ở <b>Vị trí thứ 2</b>:</p>
                    <p class="italic text-indigo-700 font-semibold">"Ich (1) <b>komme</b> (2) aus Vietnam (3)."</p>
                </div>

                <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 space-y-2">
                    <div class="inline-block px-3 py-1.5 rounded-lg bg-amber-100 text-amber-800 font-bold leading-snug pt-1.5">2. Câu Hỏi W-Frage</div>
                    <p class="font-bold text-slate-900">W-Wort (1) + V (Pos 2) + S (3)...?</p>
                    <p class="text-slate-600">Từ để hỏi đứng số 1, động từ giữ <b>Vị trí thứ 2</b>:</p>
                    <p class="italic text-amber-800 font-semibold">"Woher (1) <b>kommen</b> (2) Sie (3)?"</p>
                </div>

                <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 space-y-2">
                    <div class="inline-block px-3 py-1.5 rounded-lg bg-emerald-100 text-emerald-800 font-bold leading-snug pt-1.5">3. Câu Hỏi Ja/Nein-Frage</div>
                    <p class="font-bold text-slate-900">V (Pos 1) + S (2) + O...?</p>
                    <p class="text-slate-600">Đẩy động từ chia lên thẳng <b>Vị trí số 1</b>:</p>
                    <p class="italic text-emerald-800 font-semibold">"<b>Kommen</b> (1) Sie (2) aus Vietnam?"</p>
                </div>
            </div>

            <!-- Bảng 9 từ để hỏi -->
            <div class="overflow-x-auto rounded-2xl border border-slate-200">
                <table class="w-full text-left text-xs">
                    <thead class="bg-slate-100 text-slate-700 font-bold border-b border-slate-200">
                        <tr>
                            <th class="p-3">Từ để hỏi (W-Wort)</th>
                            <th class="p-3">Nghĩa tiếng Việt</th>
                            <th class="p-3">Chức năng & Câu ví dụ chuẩn A1</th>
                        </tr>
                    </thead>
                    <tbody class="divide-y divide-slate-100">
                        <tr class="hover:bg-slate-50 transition">
                            <td class="p-3 font-black text-indigo-700">Wer</td>
                            <td class="p-3 font-semibold">Ai? (Chủ ngữ)</td>
                            <td class="p-3">Hỏi người: <i>Wer ist das? – Das ist Frau Schiller. / Wer ist sie? – Sie ist meine Kollegin.</i></td>
                        </tr>
                        <tr class="hover:bg-slate-50 transition">
                            <td class="p-3 font-black text-indigo-700">Wo</td>
                            <td class="p-3 font-semibold">Ở đâu? (Vị trí tĩnh)</td>
                            <td class="p-3">Hỏi nơi ở / vị trí: <i>Wo wohnen Sie? – Ich wohne in Hai Phong. / Wo liegt Hanoi?</i></td>
                        </tr>
                        <tr class="hover:bg-slate-50 transition">
                            <td class="p-3 font-black text-indigo-700">Woher</td>
                            <td class="p-3 font-semibold">Từ đâu đến? (Nguồn gốc)</td>
                            <td class="p-3">Hỏi quê quán (đi với <code>aus</code>): <i>Woher kommst du? – Ich komme aus Vietnam.</i></td>
                        </tr>
                        <tr class="hover:bg-slate-50 transition">
                            <td class="p-3 font-black text-indigo-700">Wohin</td>
                            <td class="p-3 font-semibold">Đến đâu? (Hướng di chuyển)</td>
                            <td class="p-3">Hỏi điểm đến (đi với <code>nach / in</code>): <i>Wohin fahren Sie? – Ich fahre nach Berlin.</i></td>
                        </tr>
                        <tr class="hover:bg-slate-50 transition">
                            <td class="p-3 font-black text-indigo-700">Was</td>
                            <td class="p-3 font-semibold">Cái gì? / Làm nghề gì?</td>
                            <td class="p-3">Hỏi sự vật: <i>Was ist das? / Was macht er? – Er macht Hausaufgaben.</i></td>
                        </tr>
                        <tr class="hover:bg-slate-50 transition">
                            <td class="p-3 font-black text-indigo-700">Wie</td>
                            <td class="p-3 font-semibold">Như thế nào? <span class="block text-[11px] font-normal text-slate-500">(ghép: Wie viel = Bao nhiêu? / Wie alt = Bao nhiêu tuổi?)</span></td>
                            <td class="p-3">Hỏi tên, sức khỏe, số điện thoại: <i>Wie heißen Sie? / Wie geht es dir? / Wie ist Ihre Telefonnummer? / Wie bitte?</i></td>
                        </tr>
                        <tr class="hover:bg-slate-50 transition">
                            <td class="p-3 font-black text-indigo-700">Wann</td>
                            <td class="p-3 font-semibold">Khi nào?</td>
                            <td class="p-3">Hỏi thời gian: <i>Wann beginnt der Kurs? – Am Montag um 8 Uhr.</i></td>
                        </tr>
                        <tr class="hover:bg-slate-50 transition">
                            <td class="p-3 font-black text-indigo-700">Warum</td>
                            <td class="p-3 font-semibold">Tại sao?</td>
                            <td class="p-3">Hỏi lý do: <i>Warum lernst du Deutsch? – Für das Studium in Deutschland.</i></td>
                        </tr>
                        <tr class="hover:bg-slate-50 transition">
                            <td class="p-3 font-black text-indigo-700">Welch- (Welche / In welchem...)</td>
                            <td class="p-3 font-semibold">... nào?</td>
                            <td class="p-3">Hỏi lựa chọn: <i>In welchem Land ist das? / Welche Sprache sprichst du?</i></td>
                        </tr>
                    </tbody>
                </table>
            </div>

            <!-- 4 bài mẫu chuyển đổi trên bảng -->
            <div class="space-y-2 text-xs">
                <p class="font-bold text-slate-800">📝 4 Tình Huống Thực Hành Chuyển Đổi Trên Bảng Viết:</p>
                <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
                    <div class="p-3 rounded-xl bg-slate-50 border border-slate-200 space-y-1">
                        <p class="font-bold text-slate-900">1. "Ich heiße Anna." (Tôi tên là Anna)</p>
                        <p class="text-indigo-700 font-medium">→ W-Frage: <b>Wie heißen Sie?</b> (hoặc <i>Wie heißt du?</i>)</p>
                        <p class="text-emerald-700 font-medium">→ Ja/Nein: <b>Heißen Sie Anna?</b> (hoặc <i>Heißt du Anna?</i>)</p>
                    </div>
                    <div class="p-3 rounded-xl bg-slate-50 border border-slate-200 space-y-1">
                        <p class="font-bold text-slate-900">2. "Ich wohne in Hai Phong." (Tôi sống ở Hải Phòng)</p>
                        <p class="text-indigo-700 font-medium">→ W-Frage: <b>Wo wohnen Sie?</b> (hoặc <i>Wo wohnst du?</i>)</p>
                        <p class="text-emerald-700 font-medium">→ Ja/Nein: <b>Wohnen Sie in Hai Phong?</b></p>
                    </div>
                    <div class="p-3 rounded-xl bg-slate-50 border border-slate-200 space-y-1">
                        <p class="font-bold text-slate-900">3. "Er macht Hausaufgaben." (Anh ấy làm bài tập)</p>
                        <p class="text-indigo-700 font-medium">→ W-Frage: <b>Was macht er?</b></p>
                        <p class="text-emerald-700 font-medium">→ Ja/Nein: <b>Macht er Hausaufgaben?</b></p>
                    </div>
                    <div class="p-3 rounded-xl bg-slate-50 border border-slate-200 space-y-1">
                        <p class="font-bold text-slate-900">4. "Sie ist Lehrerin." (Cô ấy là giáo viên)</p>
                        <p class="text-indigo-700 font-medium">→ W-Frage: <b>Was ist sie von Beruf?</b> (hoặc <i>Was macht sie beruflich?</i>)</p>
                        <p class="text-emerald-700 font-medium">→ Ja/Nein: <b>Ist sie Lehrerin?</b></p>
                    </div>
                </div>
            </div>
        </div>

        <!-- HỌC PHẦN 5: THÌ QUÁ KHỨ ĐƠN (PRÄTERITUM) CỦA SEIN VÀ HABEN -->
        <div class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-5">
            <div class="flex items-center gap-3">
                <span class="w-8 h-8 rounded-xl bg-indigo-600 text-white font-extrabold flex items-center justify-center text-sm shadow-sm">5</span>
                <div>
                    <h4 class="text-lg font-black text-slate-900 tracking-tight">Thì Quá Khứ Đơn (Präteritum) Của Động Từ "sein" & "haben"</h4>
                    <p class="text-xs text-slate-500">Quy tắc chia gốc war- và hatt-, trạng từ thời gian quá khứ & mẫu hội thoại hỏi trải nghiệm</p>
                </div>
            </div>

            <p class="text-sm text-slate-600">
                Trong tiếng Đức, khi nói về quá khứ, riêng động từ <b>sein</b> (thì, là, ở) và <b>haben</b> (có) thì người Đức <b>luôn luôn ưu tiên dùng thì Quá khứ đơn (Präteritum)</b> trong cả văn nói giao tiếp hàng ngày lẫn văn viết vì câu văn ngắn gọn, thanh thoát và tự nhiên hơn rất nhiều.
            </p>

            <div class="overflow-x-auto rounded-2xl border border-slate-200">
                <table class="w-full text-left text-xs">
                    <thead class="bg-slate-100 text-slate-700 font-bold border-b border-slate-200">
                        <tr>
                            <th class="p-3">Ngôi nhân xưng</th>
                            <th class="p-3">sein ở Hiện tại (Präsens)</th>
                            <th class="p-3 bg-amber-100/60 text-amber-900 font-black">sein ở Quá khứ đơn (Präteritum)</th>
                            <th class="p-3">haben ở Hiện tại (Präsens)</th>
                            <th class="p-3 bg-indigo-100/60 text-indigo-900 font-black">haben ở Quá khứ đơn (Präteritum)</th>
                            <th class="p-3">Phát âm Präteritum</th>
                        </tr>
                    </thead>
                    <tbody class="divide-y divide-slate-100">
                        <tr class="hover:bg-slate-50 transition">
                            <td class="p-3 font-bold text-slate-900">ich (tôi)</td>
                            <td class="p-3">bin</td>
                            <td class="p-3 font-black text-amber-900 bg-amber-50/50">war</td>
                            <td class="p-3">habe</td>
                            <td class="p-3 font-black text-indigo-900 bg-indigo-50/50">hatte</td>
                            <td class="p-3"><button onclick="speakGerman('ich war, ich hatte')" class="px-2 py-1 rounded bg-slate-100 text-indigo-600 font-bold hover:bg-indigo-600 hover:text-white transition cursor-pointer">🔊</button></td>
                        </tr>
                        <tr class="hover:bg-slate-50 transition">
                            <td class="p-3 font-bold text-slate-900">du (bạn)</td>
                            <td class="p-3">bist</td>
                            <td class="p-3 font-black text-amber-900 bg-amber-50/50">warst</td>
                            <td class="p-3">hast</td>
                            <td class="p-3 font-black text-indigo-900 bg-indigo-50/50">hattest</td>
                            <td class="p-3"><button onclick="speakGerman('du warst, du hattest')" class="px-2 py-1 rounded bg-slate-100 text-indigo-600 font-bold hover:bg-indigo-600 hover:text-white transition cursor-pointer">🔊</button></td>
                        </tr>
                        <tr class="hover:bg-amber-100/30 transition">
                            <td class="p-3 font-bold text-slate-900">er / sie / es (anh/cô ấy/nó)</td>
                            <td class="p-3">ist</td>
                            <td class="p-3 font-black text-amber-900 bg-amber-100/60">war <span class="text-[10px] text-amber-700 font-semibold">(giống hệt ich!)</span></td>
                            <td class="p-3">hat</td>
                            <td class="p-3 font-black text-indigo-900 bg-indigo-100/60">hatte <span class="text-[10px] text-indigo-700 font-semibold">(giống hệt ich!)</span></td>
                            <td class="p-3"><button onclick="speakGerman('er war, er hatte')" class="px-2 py-1 rounded bg-slate-100 text-indigo-600 font-bold hover:bg-indigo-600 hover:text-white transition cursor-pointer">🔊</button></td>
                        </tr>
                        <tr class="hover:bg-slate-50 transition">
                            <td class="p-3 font-bold text-slate-900">wir (chúng tôi)</td>
                            <td class="p-3">sind</td>
                            <td class="p-3 font-black text-amber-900 bg-amber-50/50">waren</td>
                            <td class="p-3">haben</td>
                            <td class="p-3 font-black text-indigo-900 bg-indigo-50/50">hatten</td>
                            <td class="p-3"><button onclick="speakGerman('wir waren, wir hatten')" class="px-2 py-1 rounded bg-slate-100 text-indigo-600 font-bold hover:bg-indigo-600 hover:text-white transition cursor-pointer">🔊</button></td>
                        </tr>
                        <tr class="hover:bg-slate-50 transition">
                            <td class="p-3 font-bold text-slate-900">ihr (các bạn)</td>
                            <td class="p-3">seid</td>
                            <td class="p-3 font-black text-amber-900 bg-amber-50/50">wart</td>
                            <td class="p-3">habt</td>
                            <td class="p-3 font-black text-indigo-900 bg-indigo-50/50">hattet</td>
                            <td class="p-3"><button onclick="speakGerman('ihr wart, ihr hattet')" class="px-2 py-1 rounded bg-slate-100 text-indigo-600 font-bold hover:bg-indigo-600 hover:text-white transition cursor-pointer">🔊</button></td>
                        </tr>
                        <tr class="hover:bg-slate-50 transition">
                            <td class="p-3 font-bold text-slate-900">sie / Sie (họ / Ngài)</td>
                            <td class="p-3">sind</td>
                            <td class="p-3 font-black text-amber-900 bg-amber-50/50">waren</td>
                            <td class="p-3">haben</td>
                            <td class="p-3 font-black text-indigo-900 bg-indigo-50/50">hatten</td>
                            <td class="p-3"><button onclick="speakGerman('sie waren, sie hatten')" class="px-2 py-1 rounded bg-slate-100 text-indigo-600 font-bold hover:bg-indigo-600 hover:text-white transition cursor-pointer">🔊</button></td>
                        </tr>
                    </tbody>
                </table>
            </div>

            <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs">
                <div class="p-4 rounded-2xl bg-amber-50 border border-amber-200 space-y-1.5">
                    <p class="font-bold text-amber-900">⏰ Từ chỉ thời gian quá khứ (hay đi với war / hatte):</p>
                    <p>• <b>gestern</b>: hôm qua (<i>Gestern waren wir in Hai Phong.</i>)</p>
                    <p>• <b>vorgestern</b>: hôm kia</p>
                    <p>• <b>früher</b>: trước đây, ngày xưa</p>
                    <p>• <b>letzte Woche / letztes Jahr</b>: tuần trước / năm ngoái</p>
                    <p>• <b>schon (mal)</b> (đi với <i>sein</i> ở Präteritum: <i>war/warst/waren/wart</i>): đã từng (hỏi trải nghiệm quá khứ: <i>Warst du schon [mal] in Hanoi?</i>)</p>
                    <p class="pt-1 text-amber-900/90 italic">💡 Với đa số động từ khác, văn nói thường dùng thì Perfekt (sẽ học sau).</p>
                </div>

                <div class="p-4 rounded-2xl bg-indigo-50 border border-indigo-200 space-y-1.5">
                    <p class="font-bold text-indigo-900">✈️ Mẫu Hội Thoại Hỏi Trải Nghiệm Du Lịch:</p>
                    <p class="italic">A: <b>"Warst du schon in Hanoi?"</b> (Bạn đã từng đến Hà Nội chưa?)</p>
                    <p class="italic text-emerald-800">• Nếu ĐÃ đi (B): <b>"Ja, ich war schon in Hanoi."</b> (Rồi, mình đã từng ở Hà Nội.)</p>
                    <p class="italic text-rose-800">• Nếu CHƯA đi (B): <b>"Nein, wo ist denn das?"</b> (Chưa, thế nó nằm ở đâu vậy?)</p>
                    <p class="italic text-indigo-800">A: <b>"Hanoi liegt im Norden von Vietnam."</b> (Hà Nội nằm ở miền Bắc Việt Nam.)</p>
                </div>
            </div>
        </div>

        <!-- HỌC PHẦN 6: PHÂN TÍCH HỘI THOẠI ĐIỀN TỪ & BƯU THIẾP DU LỊCH HẢI PHÒNG -->
        <div class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-5">
            <div class="flex items-center gap-3">
                <span class="w-8 h-8 rounded-xl bg-indigo-600 text-white font-extrabold flex items-center justify-center text-sm shadow-sm">6</span>
                <div>
                    <h4 class="text-lg font-black text-slate-900 tracking-tight">Phân Tích Hội Thoại Carlos & Bưu Thiếp Du Lịch Hải Phòng</h4>
                    <p class="text-xs text-slate-500">Phân tích văn bản gốc bưu thiếp của Paula & Peter, đảo ngữ khi trạng từ đứng đầu và 4 cụm giới từ Dativ</p>
                </div>
            </div>

            <!-- Đoạn hội thoại Carlos -->
            <div class="p-5 rounded-2xl bg-slate-50 border border-slate-200 text-xs space-y-2">
                <div class="flex items-center justify-between">
                    <h5 class="font-bold text-slate-900">💬 Đoạn Hội Thoại Carlos & Người Bạn (Athen / Wien):</h5>
                    <button onclick="speakGerman('Carlos, woher kommst du? Ich komme aus Wien. Das ist in Österreich. Und du, woher kommst du? Ich komme aus Athen. Warst du schon in Athen? Nein, wo ist denn das? Das ist in Griechenland.')" class="px-2 py-1 rounded bg-indigo-50 text-indigo-700 font-bold hover:bg-indigo-100 transition cursor-pointer">🔊 Nghe hội thoại</button>
                </div>
                <div class="space-y-1 text-slate-700 leading-relaxed">
                    <p><b>A:</b> Carlos, woher <b>kommst</b> du? <span class="text-slate-500 font-sans italic">(Carlos, bạn đến từ đâu?)</span></p>
                    <p><b>Carlos:</b> Ich <b>komme</b> aus Wien. Das <b>ist</b> in Österreich. Und du, woher <b>kommst</b> du? <span class="text-slate-500 font-sans italic">(Mình đến từ Viên. Nó nằm ở nước Áo. Còn bạn, bạn đến từ đâu?)</span></p>
                    <p><b>A:</b> Ich <b>komme</b> aus Athen. <b>Warst</b> du schon in Athen? <span class="text-slate-500 font-sans italic">(Mình đến từ Athen. Bạn đã từng đến Athen chưa?)</span></p>
                    <p><b>Carlos:</b> Nein, wo <b>ist</b> denn das? <span class="text-slate-500 font-sans italic">(Chưa, thế nó nằm ở đâu vậy?)</span></p>
                    <p><b>A:</b> Das <b>ist</b> in Griechenland. <span class="text-slate-500 font-sans italic">(Nó nằm ở Hy Lạp.)</span></p>
                </div>
            </div>

            <!-- Bưu thiếp Hải Phòng -->
            <div class="p-6 rounded-3xl bg-gradient-to-br from-amber-50 to-orange-50 border border-amber-200 text-slate-800 space-y-3 relative shadow-xs">
                <div class="flex items-center justify-between flex-wrap gap-2">
                    <span class="inline-block leading-snug px-3 py-1 rounded-full bg-amber-200 text-amber-900 font-bold text-xs">✉️ Bưu Thiếp Du Lịch Hải Phòng Gửi Anna & Marc</span>
                    <button onclick="speakGerman('Liebe Anna, lieber Marc, gestern waren Paula und ich in Hai Phong. Ich war im Big-C-Supermarkt und Paula war im Theater. Wart ihr schon auf dem Cat-Bi-Markt? Der Cat-Bi-Markt war sehr interessant. Hier sind ein paar Fotos. Es war super! Heute sind wir in Do Son am Meer. Viele Grüße, Paula und Peter')" class="px-3 py-1.5 rounded-xl bg-amber-600 text-white font-bold text-xs hover:bg-amber-700 transition flex items-center gap-1.5 cursor-pointer">
                        🔊 Nghe toàn bộ bức thư
                    </button>
                </div>

                <div class="p-5 rounded-2xl bg-white/90 border border-amber-200/80 font-serif text-xs leading-relaxed space-y-2 text-slate-900">
                    <p class="font-bold text-amber-950 text-sm">Liebe Anna, lieber Marc,</p>
                    <p>
                        gestern waren Paula und ich in Hai Phong. Ich war im Big-C-Supermarkt und Paula war im Theater. Wart ihr schon auf dem Cat-Bi-Markt? Der Cat-Bi-Markt war sehr interessant. Hier sind ein paar Fotos. Es war super! Heute sind wir in Do Son am Meer.
                    </p>
                    <p class="pt-2">Viele Grüße<br>Paula und Peter</p>
                    <p class="text-xs text-amber-900/80 italic pt-2 border-t border-amber-200/80 font-sans">
                        (Dịch nghĩa: Anna và Marc thân mến, hôm qua Paula và mình đã ở Hải Phòng. Mình đã ở siêu thị Big C còn Paula đã ở trong nhà hát. Các bạn đã từng đến chợ Cát Bi chưa? Chợ Cát Bi rất thú vị. Đây là một vài bức ảnh. Tuyệt vời lắm! Hôm nay chúng mình đang ở biển tại Đồ Sơn. Nhiều lời chào thân ái, Paula và Peter.)
                    </p>
                </div>

                <div class="text-xs text-slate-700 space-y-1.5 pt-2">
                    <p class="font-bold text-amber-950">🔍 Phân tích Ngữ pháp Đắt giá:</p>
                    <p>1. <b>gestern waren Paula und ich...</b>: Khi trạng ngữ thời gian <code>gestern</code> đứng Vị trí 1, động từ chia ở quá khứ <b>waren</b> giữ vững ở Vị trí 2, chủ ngữ <b>Paula und ich</b> (= <i>wir</i>) lùi về Vị trí 3!</p>
                    <p>2. <b>4 Cụm Giới từ Chỉ Địa Điểm (Cách 3 - Dativ) cần thuộc lòng:</b></p>
                    <div class="grid grid-cols-2 sm:grid-cols-4 gap-2 pt-1 font-mono text-[11px]">
                        <span class="p-2 rounded-lg bg-white border border-amber-200 text-slate-800"><b>im Supermarkt</b><br><span class="text-slate-500 font-sans">(in + dem: ở siêu thị)</span></span>
                        <span class="p-2 rounded-lg bg-white border border-amber-200 text-slate-800"><b>im Theater</b><br><span class="text-slate-500 font-sans">(in + dem: ở nhà hát)</span></span>
                        <span class="p-2 rounded-lg bg-white border border-amber-200 text-slate-800"><b>auf dem Markt</b><br><span class="text-slate-500 font-sans">(auf + dem: ở chợ)</span></span>
                        <span class="p-2 rounded-lg bg-white border border-amber-200 text-slate-800"><b>am Meer</b><br><span class="text-slate-500 font-sans">(an + dem: ở biển)</span></span>
                    </div>
                </div>
            </div>
        </div>

        <!-- HỌC PHẦN 7: TỔNG KẾT NGỮ PHÁP VÀ MẪU CÂU CỐT LÕI BÀI 3 -->
        <div class="p-6 rounded-3xl bg-indigo-950 text-white shadow-xl border border-indigo-900 space-y-4">
            <h4 class="text-lg font-black tracking-tight text-white flex items-center gap-2">
                <span>🎯</span> Tổng Kết Ngữ Pháp Cốt Lõi Bài 3 (A1 Checklist)
            </h4>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs">
                <div class="p-4 rounded-2xl bg-white/10 border border-white/10 space-y-2">
                    <p class="text-amber-400 font-bold">1. Địa danh & Phương hướng:</p>
                    <p>• Quốc gia có mạo từ: <i>aus/in der Schweiz, aus/in der Türkei, aus dem / im Iran, aus/in den USA</i>.</p>
                    <p>• 7 Danh thắng: <i>die Akropolis, der Big Ben, der Eiffelturm, der Schiefe Turm (von Pisa), der Prater, das Brandenburger Tor, der Rote Platz</i>.</p>
                    <p>• 2 cách diễn đạt vị trí: <i>liegt im Norden von...</i> (nằm trong, ở phía Bắc của...) vs. <i>liegt nördlich von...</i> (nằm ngoài, ở phía Bắc của...).</p>
                </div>
                <div class="p-4 rounded-2xl bg-white/10 border border-white/10 space-y-2">
                    <p class="text-emerald-400 font-bold">2. Quá khứ Präteritum & Cấu trúc câu:</p>
                    <p>• Động từ <b>sein</b> ở Quá khứ: <i>ich war, du warst, er/sie/es war, wir waren, ihr wart, sie/Sie waren</i>.</p>
                    <p>• Động từ <b>haben</b> ở Quá khứ: <i>ich hatte, du hattest, er/sie/es hatte, wir hatten, ihr hattet, sie/Sie hatten</i>.</p>
                    <p>• Đảo ngữ: <i>Gestern waren wir in Hai Phong.</i> (Động từ luôn đứng vị trí 2 trong câu trần thuật).</p>
                </div>
            </div>
        </div>
    </div>
    """


def build_b3_vocabs(lesson_id):
    return [
        (lesson_id, "Deutschland", "-", "nước Đức (không dùng mạo từ)", "Ich komme aus Deutschland und spreche Deutsch. (Tôi đến từ nước Đức và nói tiếng Đức.)"),
        (lesson_id, "Österreich", "-", "nước Áo (không dùng mạo từ)", "Wien liegt in Österreich. Man spricht dort Deutsch. (Viên nằm ở nước Áo. Người ta nói tiếng Đức ở đó.)"),
        (lesson_id, "Italien", "-", "nước Ý (không dùng mạo từ)", "Pisa liegt in Italien. Man spricht dort Italienisch. (Pisa nằm ở nước Ý. Người ta nói tiếng Ý ở đó.)"),
        (lesson_id, "Spanien", "-", "Tây Ban Nha (không dùng mạo từ)", "Carlos kommt aus Spanien und spricht Spanisch. (Carlos đến từ Tây Ban Nha và nói tiếng Tây Ban Nha.)"),
        (lesson_id, "Griechenland", "-", "Hy Lạp (không dùng mạo từ)", "Athen liegt in Griechenland. Man spricht dort Griechisch. (Athen nằm ở Hy Lạp. Người ta nói tiếng Hy Lạp ở đó.)"),
        (lesson_id, "Frankreich", "-", "nước Pháp (không dùng mạo từ)", "Der Eiffelturm ist in Frankreich. Wir sprechen Französisch. (Tháp Eiffel ở nước Pháp. Chúng tôi nói tiếng Pháp.)"),
        (lesson_id, "England", "-", "nước Anh (England, không dùng mạo từ) — Ghi chú: Vương quốc Anh = Großbritannien / das Vereinigte Königreich", "Der Big Ben ist in England. Sprichst du Englisch? (Tháp Big Ben ở nước Anh. Bạn có nói tiếng Anh không?)"),
        (lesson_id, "Polen", "-", "Ba Lan (không dùng mạo từ)", "Mein Freund kommt aus Polen und spricht Polnisch. (Bạn tôi đến từ Ba Lan và nói tiếng Ba Lan.)"),
        (lesson_id, "Tschechien", "-", "Cộng hòa Séc (không dùng mạo từ)", "Prag liegt in Tschechien. Dort spricht man Tschechisch. (Praha nằm ở Cộng hòa Séc. Ở đó người ta nói tiếng Séc.)"),
        (lesson_id, "Russland", "-", "nước Nga (không dùng mạo từ)", "Moskau ist in Russland. Anna spricht Russisch. (Moskva ở nước Nga. Anna nói tiếng Nga.)"),
        (lesson_id, "China", "-", "Trung Quốc (không dùng mạo từ)", "Frau Wang kommt aus China und spricht Chinesisch. (Bà Wang đến từ Trung Quốc và nói tiếng Trung.)"),
        (lesson_id, "Vietnam", "-", "Việt Nam (không dùng mạo từ)", "Ich komme aus Vietnam und spreche Vietnamesisch. (Tôi đến từ Việt Nam và nói tiếng Việt.)"),
        (lesson_id, "Schweiz", "die", "Thụy Sỹ (aus der / in der Schweiz) (Pl: kein Plural)", "Meine Tante wohnt in der Schweiz. Dort spricht man Deutsch, Französisch und Italienisch. (Dì tôi sống ở Thụy Sỹ. Ở đó người ta nói tiếng Đức, tiếng Pháp và tiếng Ý.)"),
        (lesson_id, "Türkei", "die", "Thổ Nhĩ Kỳ (aus der / in der Türkei) (Pl: kein Plural)", "Er kommt aus der Türkei und spricht Türkisch. (Anh ấy đến từ Thổ Nhĩ Kỳ và nói tiếng Thổ Nhĩ Kỳ.)"),
        (lesson_id, "Slowakei", "die", "Slovakia (aus der / in der Slowakei) (Pl: kein Plural)", "Bratislava liegt in der Slowakei. Man spricht dort Slowakisch. (Bratislava nằm ở Slovakia. Người ta nói tiếng Slovak ở đó.)"),
        (lesson_id, "Iran", "der", "Iran (aus dem / im Iran) (Pl: kein Plural)", "Mein Kollege kommt aus dem Iran. Er spricht Persisch. (Đồng nghiệp của tôi đến từ Iran. Anh ấy nói tiếng Ba Tư.)"),
        (lesson_id, "USA", "die (Pl.)", "Hợp chủng quốc Hoa Kỳ - Mỹ (aus den / in den USA) (Pl: nur Plural (chỉ có số nhiều, vd: die USA sind...))", "Die Lehrerin kommt aus den USA. (Cô giáo đến từ nước Mỹ.)"),
        (lesson_id, "Niederlande", "die (Pl.)", "Hà Lan (aus den / in den Niederlanden) (Pl: nur Plural (chỉ có số nhiều, vd: die Niederlande sind...))", "Amsterdam ist in den Niederlanden. (Amsterdam nằm ở Hà Lan.)"),
        (lesson_id, "Sehenswürdigkeit", "die", "danh lam thắng cảnh, điểm tham quan (Pl: die Sehenswürdigkeiten)", "Der Eiffelturm ist eine berühmte Sehenswürdigkeit in Europa. (Tháp Eiffel là một danh lam thắng cảnh nổi tiếng ở châu Âu.)"),
        (lesson_id, "Akropolis", "die", "Thành cổ Akropolis (ở Athen, Griechenland) (Pl: kein Plural)", "Was ist das? – Das ist die Akropolis. Sie liegt in Athen. (Đây là gì? – Đó là thành cổ Akropolis. Nó nằm ở Athen.)"),
        (lesson_id, "Big Ben", "der", "Tháp đồng hồ Big Ben (ở London, England) (Pl: kein Plural)", "Wo ist der Big Ben? – Er ist in London, England. (Tháp Big Ben ở đâu? – Nó ở Luân Đôn, nước Anh.)"),
        (lesson_id, "Eiffelturm", "der", "Tháp Eiffel (ở Paris, Frankreich) (Pl: kein Plural)", "Der Eiffelturm steht in Paris. Paris liegt in Frankreich. (Tháp Eiffel tọa lạc ở Paris. Paris nằm ở nước Pháp.)"),
        (lesson_id, "Schiefe Turm (von Pisa)", "der", "Tháp nghiêng Pisa (ở Pisa, Italien) (Pl: kein Plural)", "Wo ist der Schiefe Turm von Pisa? – Er ist in Pisa, Italien. (Tháp nghiêng Pisa ở đâu? – Nó ở Pisa, nước Ý.)"),
        (lesson_id, "Prater", "der", "Công viên giải trí Prater (ở Wien, Österreich) (Pl: kein Plural)", "Der Prater ist in Wien. Wien liegt im Osten von Österreich. (Công viên Prater ở Viên. Viên nằm ở phía Đông của nước Áo.)"),
        (lesson_id, "Brandenburger Tor", "das", "Cổng Brandenburg (ở Berlin, Deutschland) (Pl: kein Plural)", "Das Brandenburger Tor ist in Berlin, Deutschland. (Cổng Brandenburg nằm ở Berlin, nước Đức.)"),
        (lesson_id, "Rote Platz", "der", "Quảng trường Đỏ (ở Moskau, Russland) (Pl: kein Plural)", "Der Rote Platz ist in Moskau. Moskau liegt in Russland. (Quảng trường Đỏ nằm ở Moskva. Moskva nằm ở nước Nga.)"),
        (lesson_id, "Norden", "der", "phía Bắc, miền Bắc (im Norden von + (nằm trong) / nördlich von + (nằm ngoài, phía bắc của)) (Pl: kein Plural)", "Hanoi liegt im Norden von Vietnam. (Hà Nội nằm ở miền Bắc Việt Nam.)"),
        (lesson_id, "Süden", "der", "phía Nam, miền Nam (im Süden von + (nằm trong) / südlich von + (nằm ngoài, phía nam của)) (Pl: kein Plural)", "Ho-Chi-Minh-Stadt liegt im Süden von Vietnam. (Thành phố Hồ Chí Minh nằm ở miền Nam Việt Nam.)"),
        (lesson_id, "Osten", "der", "phía Đông, miền Đông (im Osten von + (nằm trong) / östlich von + (nằm ngoài, phía đông của)) (Pl: kein Plural)", "Berlin liegt im Osten von Deutschland. (Berlin nằm ở phía Đông nước Đức.)"),
        (lesson_id, "Westen", "der", "phía Tây, miền Tây (im Westen von + (nằm trong) / westlich von + (nằm ngoài, phía tây của)) (Pl: kein Plural)", "Aachen liegt im Westen von Deutschland. (Aachen nằm ở phía Tây nước Đức.)"),
        (lesson_id, "Nordosten", "der", "phía Đông Bắc (im Nordosten von + (nằm trong) / nordöstlich von + (nằm ngoài, phía đông bắc của)) (Pl: kein Plural)", "Hai Phong liegt im Nordosten von Vietnam. (Hải Phòng nằm ở phía Đông Bắc Việt Nam.)"),
        (lesson_id, "Mitte", "die", "miền Trung, trung tâm (in der Mitte von) (Pl: kein Plural (rất hiếm dùng số nhiều))", "Da Nang liegt in der Mitte von Vietnam. (Đà Nẵng nằm ở miền Trung Việt Nam.)"),
        (lesson_id, "Landkarte", "die", "bản đồ địa lý (Pl: die Landkarten)", "Wir sehen die Städte auf der Landkarte. (Chúng tôi thấy các thành phố trên bản đồ.)"),
        (lesson_id, "Supermarkt", "der", "siêu thị (im Supermarkt) (Pl: die Supermärkte)", "Ich war gestern im Big-C-Supermarkt. (Hôm qua tôi đã ở siêu thị Big C.)"),
        (lesson_id, "Theater", "das", "nhà hát (im Theater) (Pl: die Theater)", "Paula war im Theater in Hai Phong. (Paula đã ở nhà hát tại Hải Phòng.)"),
        (lesson_id, "Markt", "der", "chợ (auf dem Markt) (Pl: die Märkte)", "Wart ihr schon auf dem Cat-Bi-Markt? (Các bạn đã từng đi chợ Cát Bi chưa?)"),
        (lesson_id, "Meer", "das", "biển (am Meer) (Pl: die Meere)", "Heute sind wir in Do Son am Meer. (Hôm nay chúng tôi đang ở biển tại Đồ Sơn.)"),
        (lesson_id, "Hausaufgabe", "die", "bài tập về nhà (Pl: die Hausaufgaben)", "Er macht Hausaufgaben. (Anh ấy đang làm bài tập về nhà.)"),
        (lesson_id, "sprechen", "Động từ", "nói (ngôn ngữ)", "Ich spreche Vietnamesisch und ein bisschen Deutsch. (Tôi nói tiếng Việt và một chút tiếng Đức.)"),
        (lesson_id, "liegen", "Động từ", "nằm ở, tọa lạc ở", "Hanoi liegt im Norden von Vietnam. (Hà Nội nằm ở miền Bắc Việt Nam.)"),
        (lesson_id, "sein", "Động từ", "thì, là, ở (quá khứ: war / waren)", "Gestern waren wir in Hai Phong. (Hôm qua chúng tôi đã ở Hải Phòng.)"),
        (lesson_id, "haben", "Động từ", "có (quá khứ: hatte / hatten)", "Wir hatten viel Spaß in Berlin. (Chúng tôi đã có rất nhiều niềm vui ở Berlin.)")
    ]


def seed_lesson_3():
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

    cursor.execute("SELECT id FROM lessons WHERE level_id = ? AND title LIKE 'Bài 3%';", (a1_id,))
    existing_lesson = cursor.fetchone()
    fixed_lesson_id = existing_lesson["id"] if existing_lesson else None
    lesson_id = fixed_lesson_id if fixed_lesson_id else 17

    lesson_title = 'Bài 3: "Städte – Länder – Sprachen: Địa Danh, Phương Hướng & Thì Quá Khứ Đơn (Präteritum)"'
    grammar_html = build_b3_grammar_html()

    if fixed_lesson_id:
        cursor.execute("DELETE FROM vocabularies WHERE lesson_id = ?;", (fixed_lesson_id,))
        cursor.execute("DELETE FROM exercises WHERE lesson_id = ?;", (fixed_lesson_id,))
        cursor.execute(
            "UPDATE lessons SET level_id = ?, title = ?, grammar_content = ? WHERE id = ?;",
            (a1_id, lesson_title, grammar_html, fixed_lesson_id),
        )
    else:
        cursor.execute("""
            INSERT INTO lessons (id, level_id, title, grammar_content)
            VALUES (?, ?, ?, ?);
        """, (lesson_id, a1_id, lesson_title, grammar_html))

    # =========================================================================
    # NẠP TỪ VỰNG BÀI 3 (42 TỪ VỰNG CHUẨN ĐẶC TẢ)
    # =========================================================================
    vocabularies = build_b3_vocabs(lesson_id)

    cursor.executemany("""
        INSERT INTO vocabularies (lesson_id, german_word, article, vietnamese_meaning, example_sentence)
        VALUES (?, ?, ?, ?, ?);
    """, vocabularies)

    # =========================================================================
    # NẠP KHO 50 CÂU HỎI BÀI 3 (ĐỦ 7 DẠNG KỸ NĂNG: 10 + 10 + 8 + 6 + 5 + 4 + 7)
    # =========================================================================
    passage_b3_postcard = (
        "Bưu thiếp gửi từ Hải Phòng (Postkarte aus Hai Phong):\n"
        "Liebe Anna,\n"
        "viele Grüße aus Hai Phong! Gestern war das Wetter super.\n"
        "Ich war im Big-C-Supermarkt und Paula war im Theater.\n"
        "Der Cat-Bi-Markt war sehr interessant.\n"
        "Heute sind wir in Do Son am Meer.\n"
        "Herzliche Grüße\n"
        "Peter und Paula"
    )


    EXERCISE_TRANSLATIONS = {
    "1": "Thụy Sỹ là quốc gia đi với mạo từ giống cái: die Schweiz.",
    "2": "Bà Müller đến từ Thụy Sỹ. (Frau Müller kommt aus der Schweiz.)",
    "3": "Hôm qua các bạn đã ở nhà hát, đúng không? (Gestern wart ihr im Theater, oder?)",
    "4": "ở Thổ Nhĩ Kỳ (in der Türkei)",
    "5": "Ngài sống ở Hải Phòng phải không? (Wohnen Sie in Hai Phong?)",
    "6": "phía Đông Bắc (der Nordosten)",
    "7": "Hôm qua Paula và tôi đã ở Hải Phòng. (Gestern waren Paula und ich in Hai Phong.)",
    "8": "anh ấy / cô ấy / nó đã có... (er / sie / es hatte)",
    "9": "Köln nằm ở phía Tây của nước Đức. (Köln liegt im Westen von Deutschland.)",
    "10": "Thành cổ Akropolis nằm ở Athen, Hy Lạp. (Die Akropolis liegt in Athen, Griechenland.)",
    "11": "Hà Nội nằm ở miền Bắc của Việt Nam. (Hanoi liegt im Norden von Vietnam.)",
    "12": "Nước Áo nằm về phía Nam của nước Đức. (Österreich liegt südlich von Deutschland.)",
    "13": "Đà Nẵng nằm ở miền Trung của Việt Nam. (Da Nang liegt in der Mitte von Vietnam.)",
    "14": "Bạn đã từng đến Athen chưa? (Warst du schon in Athen?)",
    "15": "Hôm qua tôi đã ở siêu thị Big C. (Gestern war ich im Big-C-Supermarkt.)",
    "16": "Hôm qua chúng tôi đã có rất nhiều niềm vui ở Berlin. (Gestern hatten wir viel Spaß in Berlin.)",
    "17": "Bạn có nói tiếng Đức không? – Có, tôi nói một chút tiếng Đức. (Sprichst du Deutsch? – Ja, ich spreche ein bisschen Deutsch.)",
    "18": "Đồng nghiệp của tôi đến từ Iran. (Mein Kollege kommt aus dem Iran.)",
    "19": "New York nằm ở nước Mỹ. (New York liegt in den USA.)",
    "20": "Hôm qua bạn có thời gian không? (Hattest du gestern Zeit?)",
    "21": "Hải Phòng nằm ở phía Đông Bắc của Việt Nam. (Hai Phong liegt im Nordosten von Vietnam.)",
    "22": "Đà Nẵng nằm ở miền Trung của Việt Nam. (Da Nang liegt in der Mitte von Vietnam.)",
    "23": "Amsterdam nằm ở Hà Lan. Ở đó người ta nói tiếng Hà Lan.",
    "24": "Bạn đã từng đến Hà Nội chưa? (Warst du schon in Hanoi?)",
    "25": "Hôm qua Paula và tôi đã ở Hải Phòng. (Gestern waren Paula und ich in Hai Phong.)",
    "26": "Anh ấy đến từ Thụy Sỹ và nói tiếng Đức. (Er kommt aus der Schweiz und spricht Deutsch.)",
    "27": "Ở Thụy Sỹ người ta nói tiếng Đức, tiếng Pháp và tiếng Ý. (In der Schweiz spricht man Deutsch, Französisch und Italienisch.)",
    "28": "Hôm qua chúng tôi đã có rất nhiều niềm vui ở biển tại Đồ Sơn.",
    "29": "Cổng Brandenburg ở Berlin. (Das Brandenburger Tor ist in Berlin.)",
    "30": "Hôm qua chúng tôi đã ở Hải Phòng. Thật tuyệt vời! (Gestern waren wir in Hai Phong. Es war super!)",
    "31": "Athen nằm ở Hy Lạp. (Athen ist in Griechenland.)",
    "32": "Chợ Cát Bi đã rất thú vị. (Der Cat-Bi-Markt war sehr interessant.)",
    "33": "Anh ấy đến từ Thổ Nhĩ Kỳ và nói tiếng Thổ Nhĩ Kỳ. (Er kommt aus der Türkei und spricht Türkisch.)",
    "34": "Viên nằm ở Áo. Người ta nói tiếng Đức ở đó. (Wien liegt in Österreich. Man spricht dort Deutsch.)",
    "35": "Tháp Eiffel là một danh lam thắng cảnh nổi tiếng ở Paris. (Der Eiffelturm ist eine berühmte Sehenswürdigkeit in Paris.)",
    "36": "Hôm qua tôi không có thời gian. (Gestern hatte ich keine Zeit.)",
    "37": "Bạn đã từng đến Athen chưa? – Chưa, nơi đó ở đâu vậy? (Warst du schon in Athen? – Nein, wo ist denn das?)",
    "38": "Tháp nghiêng Pisa nằm ở quốc gia nào? (In welchem Land ist der Schiefe Turm von Pisa?)",
    "39": "Ở Iran người ta nói tiếng Ba Tư. (Im Iran spricht man Persisch.)",
    "40": "Bưu thiếp gửi từ Hải Phòng:\nAnna thân mến,\nNhiều lời chào từ Hải Phòng! Hôm qua thời tiết thật tuyệt vời.\nMình đã ở siêu thị Big C và Paula đã ở nhà hát.\nChợ Cát Bi đã rất thú vị.\nHôm nay chúng mình đang ở bãi biển tại Đồ Sơn.\nNhiều lời chào thân ái,\nPeter và Paula",
    "41": "Bưu thiếp gửi từ Hải Phòng:\nAnna thân mến,\nNhiều lời chào từ Hải Phòng! Hôm qua thời tiết thật tuyệt vời.\nMình đã ở siêu thị Big C và Paula đã ở nhà hát.\nChợ Cát Bi đã rất thú vị.\nHôm nay chúng mình đang ở bãi biển tại Đồ Sơn.\nNhiều lời chào thân ái,\nPeter và Paula",
    "42": "Bưu thiếp gửi từ Hải Phòng:\nAnna thân mến,\nNhiều lời chào từ Hải Phòng! Hôm qua thời tiết thật tuyệt vời.\nMình đã ở siêu thị Big C và Paula đã ở nhà hát.\nChợ Cát Bi đã rất thú vị.\nHôm nay chúng mình đang ở bãi biển tại Đồ Sơn.\nNhiều lời chào thân ái,\nPeter và Paula",
    "43": "Bưu thiếp gửi từ Hải Phòng:\nAnna thân mến,\nNhiều lời chào từ Hải Phòng! Hôm qua thời tiết thật tuyệt vời.\nMình đã ở siêu thị Big C và Paula đã ở nhà hát.\nChợ Cát Bi đã rất thú vị.\nHôm nay chúng mình đang ở bãi biển tại Đồ Sơn.\nNhiều lời chào thân ái,\nPeter và Paula",
    "44": "Ngài tên là gì? (hoặc: Bạn tên là gì?) (Wie heißen Sie? / Wie heißt du?)",
    "45": "Anh ấy sống ở Berlin phải không? (Wohnt er in Berlin?)",
    "46": "Anh ấy đang làm gì? (Was macht er?)",
    "47": "Cô ấy là giáo viên phải không? (Ist sie Lehrerin?)",
    "48": "Carlos đến từ đâu? (Woher kommt Carlos?)",
    "49": "Hamburg nằm về phía Tây Bắc của Berlin. (Hamburg liegt nordwestlich von Berlin.)",
    "50": "Thành cổ Akropolis nằm ở đâu? (Wo ist die Akropolis?)"
}

    import itertools
    swiss_lang_perms = list(itertools.permutations(["Deutsch", "Französisch", "Italienisch"]))
    q27_silent = []
    for l1, l2, l3 in swiss_lang_perms:
        q27_silent.extend([
            f"In der Schweiz spricht man {l1}, {l2} und {l3}.",
            f"Man spricht in der Schweiz {l1}, {l2} und {l3}.",
            f"Man spricht {l1}, {l2} und {l3} in der Schweiz.",
            f"In der Schweiz spricht man {l1}, {l2}, {l3}.",
            f"Man spricht in der Schweiz {l1}, {l2}, {l3}."
        ])
    q27_silent = [x for x in q27_silent if x != "In der Schweiz spricht man Deutsch, Französisch und Italienisch."]

    exercises = [
        # --- DẠNG 1: TRẮC NGHIỆM (10 CÂU) ---
        (
            lesson_id, "trac_nghiem",
            "Câu 1: Quốc gia nào dưới đây bắt buộc phải đi kèm mạo từ 'die' ở Nominativ?",
            json.dumps(["Schweiz", "Österreich", "Spanien", "Deutschland"]),
            "Schweiz",
            "`die Schweiz` (Thụy Sỹ) là quốc gia mang giống cái, bắt buộc đi kèm mạo từ `die` (khác với đa số tên nước không dùng mạo từ như `Deutschland`, `Österreich`, `Spanien`).",
            15, None
        ),
        (
            lesson_id, "trac_nghiem",
            "Câu 2: Chọn mạo từ thích hợp đi với giới từ 'aus' vào chỗ trống: \"Frau Müller kommt aus ___ Schweiz.\"",
            json.dumps(["der", "die", "den", "dem"]),
            "der",
            "`die Schweiz` là quốc gia có mạo từ giống cái, sau giới từ `aus` (Dativ) mạo từ `die` đổi thành `der` → `aus der Schweiz`.",
            15, None
        ),
        (
            lesson_id, "trac_nghiem",
            "Câu 3: Điền dạng quá khứ Präteritum của 'sein' cho ngôi 'ihr': \"Gestern ___ ihr im Theater, oder?\"",
            json.dumps(["wart", "warst", "waren", "war"]),
            "wart",
            "Ngôi `ihr` đi với thì quá khứ đơn (Präteritum) của động từ `sein` được chia là `wart`.",
            15, None
        ),
        (
            lesson_id, "trac_nghiem",
            "Câu 4: Cụm giới từ nào diễn đạt đúng quy tắc ngữ pháp khi nói 'ở Thổ Nhĩ Kỳ'?",
            json.dumps(["in der Türkei", "in die Türkei", "im Türkei", "in Türkei"]),
            "in der Türkei",
            "`die Türkei` là quốc gia giống cái, khi kết hợp với giới từ chỉ vị trí `in` (Dativ) mạo từ đổi thành `in der Türkei`.",
            15, None
        ),
        (
            lesson_id, "trac_nghiem",
            "Câu 5: Đâu là câu hỏi Có/Không (Ja/Nein-Frage) có trật tự từ đúng ngữ pháp (động từ đứng ở vị trí 1)?",
            json.dumps(["Wohnen Sie in Hai Phong?", "Sie wohnen in Hai Phong?", "Wo wohnen Sie in Hai Phong?", "In Hai Phong wohnen Sie?"]),
            "Wohnen Sie in Hai Phong?",
            "Trong câu hỏi Có/Không (`Ja/Nein-Frage`), động từ bắt buộc phải đảo lên vị trí đầu tiên (vị trí 1) trong câu.",
            15, None
        ),
        (
            lesson_id, "trac_nghiem",
            "Câu 6: Theo quy tắc phương hướng tiếng Đức, phía 'Đông Bắc' được ghép như thế nào?",
            json.dumps(["der Nordosten", "die Nordosten", "der Ostnord", "der Ostennorden"], ensure_ascii=False),
            "der Nordosten",
            "Tiếng Đức đặt Bắc (`Nord-`) trước Đông (`-osten`) và danh từ chỉ hướng luôn mang giống đực `der` → `der Nordosten`.",
            15, None
        ),
        (
            lesson_id, "trac_nghiem",
            "Câu 7: Điền dạng quá khứ Präteritum của 'sein': 'Gestern ___ Paula und ich in Hai Phong.'",
            json.dumps(["waren", "war", "warst", "wart"]),
            "waren",
            "Chủ ngữ `Paula und ich` tương đương với ngôi `wir` (chúng tôi) → chia là `waren`.",
            15, None
        ),
        (
            lesson_id, "trac_nghiem",
            "Câu 8: Ở thì Quá khứ đơn (Präteritum) của động từ 'haben', ngôi 'er/sie/es' được chia như thế nào?",
            json.dumps(["hatte", "hattest", "hatten", "hattet"]),
            "hatte",
            "Giống như `sein`, ngôi `ich` và `er/sie/es` của `haben` ở thì Präteritum chia giống hệt nhau: `hatte`.",
            15, None
        ),
        (
            lesson_id, "trac_nghiem",
            "Câu 9: Chọn cụm từ đúng khi miêu tả vị trí: \"Köln liegt ___ von Deutschland.\"",
            json.dumps(["im Westen", "westlich", "im westlich", "am westlich"]),
            "im Westen",
            "Vì Köln nằm BÊN TRONG nước Đức, ta bắt buộc dùng cụm danh từ `im Westen von Deutschland` (không dùng `westlich von` vì tính từ `-lich` chỉ vị trí nằm BÊN NGOÀI).",
            15, None
        ),
        (
            lesson_id, "trac_nghiem",
            "Câu 10 [Danh thắng Châu Âu]: Công trình 'die Akropolis' (Thành cổ Akropolis) nằm ở thành phố và quốc gia nào?",
            json.dumps(["Athen, Griechenland", "Rom, Italien", "Wien, Österreich", "Paris, Frankreich"]),
            "Athen, Griechenland",
            "`die Akropolis` (Thành cổ Akropolis) nằm ở thủ đô `Athen`, Hy Lạp (`Griechenland`).",
            15,
            json.dumps({"dynamic_landmark_quiz": True, "has_curated_default": True}, ensure_ascii=False)
        ),

        # --- DẠNG 2: ĐIỀN KHUYẾT (10 CÂU) ---
        (
            lesson_id, "dien_khuyet",
            "Câu 11: Điền dạng rút gọn của giới từ và mạo từ: 'Hanoi liegt ___ Norden von Vietnam.'",
            None,
            "im",
            "Vì Hà Nội nằm BÊN TRONG Việt Nam và `der Norden` mang giống đực, giới từ `in + dem` rút gọn thành `im`: `im Norden von Vietnam`.",
            15, None
        ),
        (
            lesson_id, "dien_khuyet",
            "Câu 12: Điền tính từ phương hướng (-lich) chỉ vị trí nằm BÊN NGOÀI: 'Österreich liegt ___ von Deutschland.' (phía Nam)",
            None,
            "südlich",
            "Vì Áo nằm BÊN NGOÀI nước Đức, ta dùng tính từ chỉ hướng `südlich` + `von` (không có `im`).",
            15, None
        ),
        (
            lesson_id, "dien_khuyet",
            "Câu 13: Điền cụm từ chỉ miền Trung: 'Da Nang liegt ___ Mitte von Vietnam.'",
            None,
            "in der",
            "Vì `die Mitte` mang giống cái nên ở Dativ phải dùng `in der Mitte von Vietnam`.",
            15, None
        ),
        (
            lesson_id, "dien_khuyet",
            "Câu 14: Điền dạng quá khứ của 'sein' cho ngôi 'du': '___ du schon in Athen?'",
            None,
            "Warst",
            "Câu hỏi quá khứ với chủ ngữ `du` đảo `Warst` lên đầu câu.",
            15, None
        ),
        (
            lesson_id, "dien_khuyet",
            "Câu 15: Điền dạng quá khứ của 'sein' cho ngôi 'ich': 'Gestern ___ ich im Big-C-Supermarkt.'",
            None,
            "war",
            "Chủ ngữ `ich` đi với thì Präteritum của `sein` là `war`.",
            15, None
        ),
        (
            lesson_id, "dien_khuyet",
            "Câu 16: Điền dạng quá khứ Präteritum của 'haben' cho ngôi 'wir': 'Gestern ___ wir viel Spaß in Berlin.'",
            None,
            "hatten",
            "Chủ ngữ `wir` đi với thì quá khứ đơn (Präteritum) của động từ `haben` chia là `hatten`.",
            15, None
        ),
        (
            lesson_id, "dien_khuyet",
            "Câu 17: Điền 2 dạng chia của động từ 'sprechen': '___ du Deutsch? – Ja, ich ___ ein bisschen Deutsch.'",
            None,
            "Sprichst, spreche",
            "Động từ `sprechen` biến âm `e` → `i` ở ngôi `du` (`sprichst`, đứng đầu câu viết hoa `Sprichst`), còn ngôi `ich` giữ nguyên gốc `e` (`spreche`).",
            15,
            json.dumps({"multi_slot_hint_type": "verb_pair"}, ensure_ascii=False)
        ),
        (
            lesson_id, "dien_khuyet",
            "Câu 18: Điền mạo từ thích hợp vào chỗ trống: 'Mein Kollege kommt aus ___ Iran.'",
            None,
            "dem",
            "`der Iran` là quốc gia mang giống đực, đi với giới từ `aus` (Dativ) mạo từ `der` đổi thành `dem` → `aus dem Iran`.",
            15, None
        ),
        (
            lesson_id, "dien_khuyet",
            "Câu 19: Điền mạo từ thích hợp vào chỗ trống: 'New York liegt in ___ USA.'",
            None,
            "den",
            "`die USA` là danh từ số nhiều, sau giới từ `in` (Dativ số nhiều) mạo từ đổi thành `den` → `in den USA`.",
            15, None
        ),
        (
            lesson_id, "dien_khuyet",
            "Câu 20 [Präteritum (sein / haben)]: Điền dạng quá khứ Präteritum của động từ trong ngoặc: '___ du gestern Zeit? (haben)'",
            None,
            "Hattest",
            "Động từ `haben` ở thì Präteritum cho ngôi `du` chia là `hattest` (đứng đầu câu hỏi Ja/Nein nên viết hoa `Hattest`).",
            15,
            json.dumps({"dynamic_praeteritum_quiz": True, "has_curated_default": True}, ensure_ascii=False)
        ),

        # --- DẠNG 3: DỊCH 2 CHIỀU VIỆT ⇄ ĐỨC (8 CÂU) ---
        (
            lesson_id, "dich",
            "Câu 21: Dịch câu sau sang tiếng Đức (dùng cụm danh từ 'im ... von'): 'Hải Phòng nằm ở phía Đông Bắc của Việt Nam.'",
            None,
            "Hai Phong liegt im Nordosten von Vietnam.",
            "Vì Hải Phòng nằm BÊN TRONG Việt Nam, ta dùng cụm danh từ phương hướng: `Hai Phong liegt im Nordosten von Vietnam.`",
            20,
            json.dumps({
                "silent_accepted_answers": [
                    "Hai Phong liegt im Nordosten von Viet Nam.",
                    "Haiphong liegt im Nordosten von Vietnam.",
                    "Haiphong liegt im Nordosten von Viet Nam.",
                    "Hai Phong ist im Nordosten von Vietnam.",
                    "Hai Phong ist im Nordosten von Viet Nam.",
                    "Haiphong ist im Nordosten von Vietnam.",
                    "Haiphong ist im Nordosten von Viet Nam."
                ]
            }, ensure_ascii=False)
        ),
        (
            lesson_id, "dich",
            "Câu 22: Dịch câu sau sang tiếng Đức: 'Đà Nẵng nằm ở miền Trung của Việt Nam.'",
            None,
            "Da Nang liegt in der Mitte von Vietnam.",
            "Miền Trung dùng cụm cố định: `Da Nang liegt in der Mitte von Vietnam.`",
            20,
            json.dumps({
                "silent_accepted_answers": [
                    "Da Nang liegt in der Mitte von Viet Nam.",
                    "Danang liegt in der Mitte von Vietnam.",
                    "Danang liegt in der Mitte von Viet Nam.",
                    "Da Nang ist in der Mitte von Vietnam.",
                    "Da Nang ist in der Mitte von Viet Nam.",
                    "Danang ist in der Mitte von Vietnam.",
                    "Danang ist in der Mitte von Viet Nam."
                ]
            }, ensure_ascii=False)
        ),
        (
            lesson_id, "dich",
            "Câu 23 [Dịch Đức → Việt]: Dịch câu sau sang tiếng Việt: 'Amsterdam liegt in den Niederlanden. Dort spricht man Niederländisch.'",
            None,
            "Amsterdam nằm ở Hà Lan. Ở đó người ta nói tiếng Hà Lan.",
            "`die Niederlande` là quốc gia số nhiều → sau `in` (Dativ) biến đổi thành `in den Niederlanden`; `Niederländisch` = tiếng Hà Lan.",
            20, None
        ),
        (
            lesson_id, "dich",
            "Câu 24: Dịch câu sau sang tiếng Đức (câu hỏi trải nghiệm quá khứ thân mật 'du'): 'Bạn đã từng đến Hà Nội chưa?'",
            None,
            "Warst du schon in Hanoi? / Warst du schon mal in Hanoi?",
            "Câu hỏi trải nghiệm quá khứ với ngôi thân mật `du` và `schon (mal)`: `Warst du schon in Hanoi?` (hoặc `Warst du schon mal in Hanoi?`).",
            20,
            json.dumps({
                "silent_accepted_answers": [
                    "Warst du schon einmal in Hanoi?",
                    "Warst du schon in Ha Noi?",
                    "Warst du schon mal in Ha Noi?",
                    "Warst du schon einmal in Ha Noi?"
                ]
            }, ensure_ascii=False)
        ),
        (
            lesson_id, "dich",
            "Câu 25: Dịch câu sau sang tiếng Đức: 'Hôm qua Paula và tôi đã ở Hải Phòng.'",
            None,
            "Gestern waren Paula und ich in Hai Phong. / Paula und ich waren gestern in Hai Phong.",
            "Đưa trạng từ `gestern` lên đầu hoặc đặt sau động từ: `Gestern waren Paula und ich in Hai Phong.` / `Paula und ich waren gestern in Hai Phong.`",
            20,
            json.dumps({
                "silent_accepted_answers": [
                    "Gestern waren ich und Paula in Hai Phong.",
                    "Ich und Paula waren gestern in Hai Phong.",
                    "Gestern waren Paula und ich in Haiphong.",
                    "Paula und ich waren gestern in Haiphong.",
                    "Gestern waren ich und Paula in Haiphong.",
                    "Ich und Paula waren gestern in Haiphong."
                ]
            }, ensure_ascii=False)
        ),
        (
            lesson_id, "dich",
            "Câu 26: Dịch câu sau sang tiếng Đức: 'Anh ấy đến từ Thụy Sỹ và nói tiếng Đức.'",
            None,
            "Er kommt aus der Schweiz und spricht Deutsch.",
            "`die Schweiz` đi với `aus` (Dativ) thành `aus der Schweiz`; động từ `sprechen` chia cho ngôi `er` là `spricht`.",
            20,
            json.dumps({
                "silent_accepted_answers": [
                    "Er kommt aus der Schweiz und er spricht Deutsch."
                ]
            }, ensure_ascii=False)
        ),
        (
            lesson_id, "dich",
            "Câu 27: Dịch câu sau sang tiếng Đức: 'Ở Thụy Sỹ người ta nói tiếng Đức, tiếng Pháp và tiếng Ý.'",
            None,
            "In der Schweiz spricht man Deutsch, Französisch und Italienisch.",
            "Ở Thụy Sỹ (`in der Schweiz`) + động từ chia `spricht` ở vị trí 2 + chủ ngữ phiếm chỉ `man`: `In der Schweiz spricht man Deutsch, Französisch und Italienisch.`",
            20,
            json.dumps({
                "accepted_answers": [
                    "Man spricht in der Schweiz Deutsch, Französisch und Italienisch."
                ],
                "silent_accepted_answers": q27_silent
            }, ensure_ascii=False)
        ),
        (
            lesson_id, "dich",
            "Câu 28 [Dịch Đức → Việt]: Dịch câu sau sang tiếng Việt: 'Gestern hatten wir viel Spaß in Do Son am Meer.'",
            None,
            "Hôm qua chúng tôi đã có rất nhiều niềm vui ở biển tại Đồ Sơn.",
            "`hatten` là quá khứ Präteritum của `haben` (ngôi `wir`); `am Meer` = ở biển.",
            20, None
        ),

        # --- DẠNG 4: LUYỆN NGHE (6 CÂU) ---
        (
            lesson_id, "nghe",
            "Câu 29: Nghe âm thanh chuẩn 1.0x / 0.65x và nhập lại câu nói tiếng Đức:",
            None,
            "Das Brandenburger Tor ist in Berlin.",
            "Âm thanh phát âm: `Das Brandenburger Tor ist in Berlin.` (Cổng Brandenburg ở Berlin).",
            20,
            json.dumps({"audio_text": "Das Brandenburger Tor ist in Berlin.", "translation": "Cổng Brandenburg ở Berlin."}, ensure_ascii=False)
        ),
        (
            lesson_id, "nghe",
            "Câu 30: Nghe âm thanh chuẩn 1.0x / 0.65x và nhập lại câu nói tiếng Đức:",
            None,
            "Gestern waren wir in Hai Phong. Es war super!",
            "Âm thanh phát âm: `Gestern waren wir in Hai Phong. Es war super!` (Hôm qua chúng tôi đã ở Hải Phòng. Thật tuyệt vời!)",
            20,
            json.dumps({
                "audio_text": "Gestern waren wir in Hai Phong. Es war super!",
                "translation": "Hôm qua chúng tôi đã ở Hải Phòng. Thật tuyệt vời!",
                "silent_accepted_answers": ["Gestern waren wir in Haiphong. Es war super!"]
            }, ensure_ascii=False)
        ),
        (
            lesson_id, "nghe",
            "Câu 31: Nghe âm thanh chuẩn 1.0x / 0.65x và nhập lại câu nói tiếng Đức:",
            None,
            "Athen ist in Griechenland.",
            "Âm thanh phát âm: `Athen ist in Griechenland.` (Athen nằm ở Hy Lạp).",
            20,
            json.dumps({"audio_text": "Athen ist in Griechenland.", "translation": "Athen nằm ở Hy Lạp."}, ensure_ascii=False)
        ),
        (
            lesson_id, "nghe",
            "Câu 32: Nghe âm thanh chuẩn 1.0x / 0.65x và nhập lại câu nói tiếng Đức:",
            None,
            "Der Cat-Bi-Markt war sehr interessant.",
            "Âm thanh phát âm: `Der Cat-Bi-Markt war sehr interessant.` (Chợ Cát Bi đã rất thú vị.)",
            20,
            json.dumps({"audio_text": "Der Cat-Bi-Markt war sehr interessant.", "translation": "Chợ Cát Bi đã rất thú vị."}, ensure_ascii=False)
        ),
        (
            lesson_id, "nghe",
            "Câu 33: Nghe âm thanh chuẩn 1.0x / 0.65x và nhập lại câu nói tiếng Đức:",
            None,
            "Er kommt aus der Türkei und spricht Türkisch.",
            "Âm thanh phát âm: `Er kommt aus der Türkei und spricht Türkisch.` (Anh ấy đến từ Thổ Nhĩ Kỳ và nói tiếng Thổ Nhĩ Kỳ.)",
            20,
            json.dumps({"audio_text": "Er kommt aus der Türkei und spricht Türkisch.", "translation": "Anh ấy đến từ Thổ Nhĩ Kỳ và nói tiếng Thổ Nhĩ Kỳ."}, ensure_ascii=False)
        ),
        (
            lesson_id, "nghe",
            "Câu 34: Nghe âm thanh chuẩn 1.0x / 0.65x và nhập lại câu nói tiếng Đức:",
            None,
            "Wien liegt in Österreich. Man spricht dort Deutsch.",
            "Âm thanh phát âm: `Wien liegt in Österreich. Man spricht dort Deutsch.` (Viên nằm ở Áo. Người ta nói tiếng Đức ở đó.)",
            20,
            json.dumps({"audio_text": "Wien liegt in Österreich. Man spricht dort Deutsch.", "translation": "Viên nằm ở Áo. Người ta nói tiếng Đức ở đó."}, ensure_ascii=False)
        ),

        # --- DẠNG 5: SẮP XẾP TỪ THÀNH CÂU (sap_xep) - ĐÚNG 5 CÂU (Câu 35 -> 39) ---
        (
            lesson_id, "sap_xep",
            "Câu 35 [Sắp xếp từ thành câu]: Sắp xếp các từ sau thành câu có nghĩa 'Tháp Eiffel là một danh lam thắng cảnh nổi tiếng ở Paris.': [eine / ist / Der Eiffelturm / berühmte / in / Sehenswürdigkeit / Paris / .]",
            None,
            "Der Eiffelturm ist eine berühmte Sehenswürdigkeit in Paris.",
            "Chủ ngữ `Der Eiffelturm` (vị trí 1) + động từ `ist` (vị trí 2) + cụm danh từ `eine berühmte Sehenswürdigkeit in Paris`.",
            20,
            json.dumps({
                "audio_text": "Der Eiffelturm ist eine berühmte Sehenswürdigkeit in Paris.",
                "translation": "Tháp Eiffel là một danh lam thắng cảnh nổi tiếng ở Paris."
            }, ensure_ascii=False)
        ),
        (
            lesson_id, "sap_xep",
            "Câu 36 [Sắp xếp từ thành câu]: Sắp xếp các từ sau thành câu có nghĩa 'Hôm qua tôi không có thời gian.' (đưa 'Gestern' lên đầu câu): [hatte / Gestern / keine / ich / Zeit / .]",
            None,
            "Gestern hatte ich keine Zeit.",
            "Đưa trạng từ `Gestern` lên vị trí 1 → động từ quá khứ `hatte` giữ vững vị trí 2 → chủ ngữ `ich` đứng vị trí 3.",
            20,
            json.dumps({
                "audio_text": "Gestern hatte ich keine Zeit.",
                "translation": "Hôm qua tôi không có thời gian.",
                "silent_accepted_answers": ["Ich hatte gestern keine Zeit."]
            }, ensure_ascii=False)
        ),
        (
            lesson_id, "sap_xep",
            "Câu 37 [Sắp xếp câu hội thoại]: Sắp xếp câu hỏi trải nghiệm quá khứ và phản hồi: [in Athen / schon / Warst / ? / du / – / denn / wo / Nein, / das / ist / ?]",
            None,
            "Warst du schon in Athen? – Nein, wo ist denn das?",
            "Câu hỏi quá khứ Präteritum của `sein`: `Warst du schon in Athen?` và câu hỏi lại: `Nein, wo ist denn das?`",
            20,
            json.dumps({
                "audio_text": "Warst du schon in Athen? – Nein, wo ist denn das?",
                "translation": "Bạn đã từng đến Athen chưa? – Chưa, nơi đó ở đâu vậy?",
                "silent_accepted_answers": [
                    "Warst du schon in Athen? - Nein, wo ist denn das?",
                    "Warst du schon in Athen? Nein, wo ist denn das?",
                    "Warst du schon in Athen? – Nein, wo ist das denn?",
                    "Warst du schon in Athen? Nein, wo ist das denn?"
                ]
            }, ensure_ascii=False)
        ),
        (
            lesson_id, "sap_xep",
            "Câu 38 [Sắp xếp từ thành câu]: Sắp xếp các từ sau thành câu hỏi 'Tháp nghiêng Pisa nằm ở quốc gia nào?': [ist / In / der Schiefe Turm / Land / welchem / von Pisa / ?]",
            None,
            "In welchem Land ist der Schiefe Turm von Pisa?",
            "Cụm từ để hỏi `In welchem Land` (Ở quốc gia nào) đứng vị trí 1 + động từ `ist` vị trí 2 + chủ ngữ `der Schiefe Turm von Pisa`.",
            20,
            json.dumps({
                "audio_text": "In welchem Land ist der Schiefe Turm von Pisa?",
                "translation": "Tháp nghiêng Pisa nằm ở quốc gia nào?"
            }, ensure_ascii=False)
        ),
        (
            lesson_id, "sap_xep",
            "Câu 39 [Sắp xếp từ thành câu]: Sắp xếp các từ sau thành câu có nghĩa 'Ở Iran người ta nói tiếng Ba Tư.': [spricht / Im Iran / Persisch / man / .]",
            None,
            "Im Iran spricht man Persisch.",
            "Trạng ngữ địa điểm `Im Iran` (`in dem Iran`) đứng đầu → động từ `spricht` vị trí 2 → chủ ngữ phiếm chỉ `man` → `Persisch`.",
            20,
            json.dumps({
                "audio_text": "Im Iran spricht man Persisch.",
                "translation": "Ở Iran người ta nói tiếng Ba Tư.",
                "silent_accepted_answers": ["Man spricht Persisch im Iran."]
            }, ensure_ascii=False)
        ),

        # --- DẠNG 6: ĐỌC HIỂU BƯU THIẾP HẢI PHÒNG (4 CÂU) ---

        (
            lesson_id, "doc",
            "Câu 40 [Đọc hiểu Bưu thiếp]: Dựa vào bưu thiếp của Peter và Paula, ai là người nhận?",
            json.dumps(["Anna", "Paula", "Peter", "Carlos"]),
            "Anna",
            "Bức thư mở đầu bằng `Liebe Anna,` → Người nhận thư là `Anna`.",
            20, json.dumps({"passage": passage_b3_postcard}, ensure_ascii=False)
        ),
        (
            lesson_id, "doc",
            "Câu 41 [Đọc hiểu Bưu thiếp]: Ngày hôm qua ('gestern'), Paula đã ở địa điểm nào?",
            json.dumps(["im Big-C-Supermarkt", "im Theater", "in Do Son am Meer", "in Hanoi"]),
            "im Theater",
            "Bức thư nêu rõ: `Ich war im Big-C-Supermarkt und Paula war im Theater.` → Paula đã ở trong nhà hát.",
            20, json.dumps({"passage": passage_b3_postcard}, ensure_ascii=False)
        ),
        (
            lesson_id, "doc",
            "Câu 42 [Đọc hiểu Bưu thiếp]: Chợ Cát Bi ('der Cat-Bi-Markt') được nhận xét như thế nào?",
            json.dumps(["sehr groß", "sehr interessant", "sehr teuer", "nicht schön"]),
            "sehr interessant",
            "Bức thư viết: `Der Cat-Bi-Markt war sehr interessant.` (Chợ Cát Bi rất thú vị).",
            20, json.dumps({"passage": passage_b3_postcard}, ensure_ascii=False)
        ),
        (
            lesson_id, "doc",
            "Câu 43 [Đọc hiểu Bưu thiếp]: Ngày hôm nay ('heute'), Paula và Peter đang ở địa điểm nào?",
            json.dumps(["im Supermarkt", "im Theater", "auf dem Markt", "in Do Son am Meer"]),
            "in Do Son am Meer",
            "Bức thư viết: `Heute sind wir in Do Son am Meer.` (Hôm nay chúng mình đang ở biển tại Đồ Sơn).",
            20, json.dumps({"passage": passage_b3_postcard}, ensure_ascii=False)
        ),

        # --- DẠNG 7: VIẾT CÂU & CHUYỂN ĐỔI CÂU HỎI (7 CÂU) ---
        (
            lesson_id, "viet",
            "Câu 44: Hãy chuyển câu trần thuật 'Ich heiße Anna.' sang câu hỏi có từ để hỏi (W-Frage - hỏi tên với động từ 'heißen'):",
            None,
            "Wie heißen Sie? / Wie heißt du?",
            "Khi hỏi tên với động từ `heißen`, dùng từ để hỏi `Wie`: `Wie heißen Sie?` (hoặc `Wie heißt du?`).",
            25,
            json.dumps({
                "silent_accepted_answers": ["Wie ist Ihr Name?", "Wie ist dein Name?"]
            }, ensure_ascii=False)
        ),
        (
            lesson_id, "viet",
            "Câu 45: Hãy chuyển câu trần thuật 'Er wohnt in Berlin.' sang câu hỏi Có/Không (Ja/Nein-Frage):",
            None,
            "Wohnt er in Berlin?",
            "Đẩy động từ `wohnt` lên đầu câu (vị trí 1) để tạo câu hỏi Có/Không: `Wohnt er in Berlin?`.",
            25, None
        ),
        (
            lesson_id, "viet",
            "Câu 46: Hãy chuyển câu trần thuật 'Er macht Hausaufgaben.' sang câu hỏi có từ để hỏi (W-Frage - hỏi về hành động anh ấy đang làm):",
            None,
            "Was macht er?",
            "Hỏi về hành động dùng từ để hỏi `Was`: `Was macht er?` (Anh ấy đang làm gì?).",
            25,
            json.dumps({
                "silent_accepted_answers": ["Was tut er?", "Was macht er gerade?"]
            }, ensure_ascii=False)
        ),
        (
            lesson_id, "viet",
            "Câu 47: Hãy chuyển câu trần thuật 'Sie ist Lehrerin.' sang câu hỏi Có/Không (Ja/Nein-Frage):",
            None,
            "Ist sie Lehrerin?",
            "Đảo động từ `ist` lên đầu câu và không dùng mạo từ `eine` trước danh từ chỉ nghề nghiệp sau `sein`: `Ist sie Lehrerin?`.",
            25, None
        ),
        (
            lesson_id, "viet",
            "Câu 48: Hãy chuyển câu trần thuật 'Carlos kommt aus Wien.' sang câu hỏi có từ để hỏi (W-Frage - hỏi về quê quán / xuất xứ):",
            None,
            "Woher kommt Carlos?",
            "Hỏi quê quán, nguồn gốc dùng từ để hỏi `Woher`: `Woher kommt Carlos?`.",
            25,
            json.dumps({
                "silent_accepted_answers": ["Woher kommt er?", "Aus welcher Stadt kommt Carlos?"]
            }, ensure_ascii=False)
        ),
        (
            lesson_id, "viet",
            "Câu 49 [Viết câu phương hướng (-lich von)]: Hãy viết câu tiếng Đức có nghĩa 'Hamburg nằm về phía Tây Bắc của Berlin' (nằm BÊN NGOÀI Berlin, dùng tính từ phương hướng -lich):",
            None,
            "Hamburg liegt nordwestlich von Berlin.",
            "`Hamburg` nằm BÊN NGOÀI `Berlin` nên ta dùng tính từ phương hướng `nordwestlich von` (không có `im`).",
            25,
            json.dumps({
                "silent_accepted_answers": ["Hamburg ist nordwestlich von Berlin."]
            }, ensure_ascii=False)
        ),
        (
            lesson_id, "viet",
            "Câu 50 [Chuyển đổi Câu]: Hãy chuyển câu trần thuật 'Die Akropolis ist in Athen.' sang câu hỏi W-Frage (hỏi vị trí địa điểm):",
            None,
            "Wo ist die Akropolis?",
            "Đặt từ để hỏi địa điểm `Wo` ở vị trí 1, động từ `ist` (hoặc `liegt`) ở vị trí 2, chủ ngữ `die Akropolis` ở vị trí 3.",
            25,
            json.dumps({
                "dynamic_question_transform": True,
                "has_curated_default": True,
                "accepted_answers": [
                    "Wo liegt die Akropolis?"
                ],
                "silent_accepted_answers": [
                    "Wo ist denn die Akropolis?",
                    "Wo liegt die Akropolis?",
                    "Wo liegt denn die Akropolis?"
                ]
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
    print("✅ Đã khởi tạo thành công Bài 3: 'Städte – Länder – Sprachen' với đầy đủ 7 Học phần Lý thuyết (Không link YouTube) + 42 Từ vựng + ĐÚNG 50 Bài tập (10+10+8+6+5+4+7)!")

if __name__ == "__main__":
    seed_lesson_3()

