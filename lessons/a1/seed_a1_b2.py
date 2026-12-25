import json
import os
import sys

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from database import get_connection

def build_b2_grammar_html():
    # =========================================================================
    # NỘI DUNG LÝ THUYẾT CHI TIẾT (6 HỌC PHẦN CHUẨN ĐẶC TẢ - KHÔNG LINK YOUTUBE)
    # =========================================================================
    return """
    <div class="space-y-8 text-slate-700 leading-relaxed">
        <!-- BANNER TỔNG QUAN BÀI 2 DEUTSCHMEISTER -->
        <div class="p-6 sm:p-8 rounded-3xl bg-gradient-to-r from-slate-900 via-indigo-950 to-slate-900 text-white shadow-xl border border-slate-800 relative overflow-hidden">
            <div class="relative z-10 space-y-3">
                <div class="flex items-center justify-between flex-wrap gap-2">
                    <span class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-indigo-500/20 border border-indigo-400/30 text-indigo-300 text-xs font-bold">
                        🇩🇪 DeutschMeister A1 • Bài Học Giống Danh Từ & Giao Tiếp Lớp Học (Bài 2)
                    </span>
                    <span class="text-xs text-amber-400 font-semibold flex items-center gap-1.5">
                        ⏱️ Thời lượng ước tính: 60 phút • ⚡ 650+ EXP
                    </span>
                </div>
                <h3 class="text-xl sm:text-2xl font-black text-white tracking-tight">
                    Sprache im Kurs • Động Từ Lớp Học, Giống Danh Từ (der / die / das) & Mạo Từ
                </h3>
                <p class="text-slate-300 text-xs sm:text-sm leading-relaxed max-w-4xl">
                    <b>Mục tiêu bài học:</b> Làm chủ khái niệm giống của danh từ tiếng Đức; nắm vững bảng quy tắc vàng nhận biết giống đực (<i>der</i>), giống cái (<i>die</i>), giống trung (<i>das</i>) theo hậu tố và nhóm nghĩa; ghi nhớ 18 danh từ đồ dùng lớp học cùng quy tắc tạo số nhiều; sử dụng thành thạo 3 cột mạo từ (Xác định <i>der/die/das</i>, Bất định <i>ein/eine</i>, Phủ định <i>kein/keine</i>); tự tin dùng 6 mẫu câu giao tiếp lớp học (<i>Wie heißt das auf Deutsch?, Können Sie das bitte wiederholen/buchstabieren/anschreiben?</i>).
                </p>
            </div>
        </div>

        <!-- HỌC PHẦN 1: KHÁI NIỆM MẠO TỪ, GIỐNG CỦA DANH TỪ & 4 CÁCH -->
        <div class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-5">
            <div class="flex items-center gap-3">
                <span class="flex items-center justify-center w-8 h-8 rounded-xl bg-indigo-100 text-indigo-700 font-black text-sm">1</span>
                <h4 class="text-lg font-black text-slate-900">Khái niệm Mạo từ (Artikel), Giống của Danh từ & 4 Cách trong tiếng Đức</h4>
            </div>

            <div class="p-4 rounded-2xl bg-indigo-50/70 border border-indigo-100 text-xs sm:text-sm text-indigo-950 space-y-2">
                <p class="font-bold text-indigo-900">📌 2 Nguyên tắc bất di bất dịch của Danh từ tiếng Đức (Nomen / Substantive):</p>
                <ol class="list-decimal list-inside space-y-1 text-slate-700 ml-1">
                    <li><b>Luôn luôn viết hoa chữ cái đầu tiên</b> dù đứng ở bất kỳ vị trí nào trong câu (ví dụ: <i>der Tisch, die Brille, das Buch</i>).</li>
                    <li>Mỗi danh từ đều mang một <b>giống ngữ pháp (Genus)</b> cố định, được thể hiện thông qua <b>Mạo từ (Artikel)</b> đứng trước nó.</li>
                </ol>
            </div>

            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 pt-1">
                <div class="p-4 rounded-2xl bg-blue-50/80 border border-blue-200 space-y-2">
                    <span class="px-2.5 py-1 rounded-lg bg-blue-600 text-white font-black text-xs">der (m)</span>
                    <h5 class="font-bold text-blue-950 text-sm">Maskulinum • Giống Đực</h5>
                    <p class="text-xs text-slate-600">Mạo từ xác định số ít: <b>der</b></p>
                    <p class="text-xs text-blue-800 font-semibold">Ví dụ: <i>der Tisch</i> (cái bàn), <i>der Kuli</i> (bút bi)</p>
                </div>
                <div class="p-4 rounded-2xl bg-rose-50/80 border border-rose-200 space-y-2">
                    <span class="px-2.5 py-1 rounded-lg bg-rose-600 text-white font-black text-xs">die (f)</span>
                    <h5 class="font-bold text-rose-950 text-sm">Femininum • Giống Cái</h5>
                    <p class="text-xs text-slate-600">Mạo từ xác định số ít: <b>die</b></p>
                    <p class="text-xs text-rose-800 font-semibold">Ví dụ: <i>die Brille</i> (kính mắt), <i>die Tasche</i> (túi)</p>
                </div>
                <div class="p-4 rounded-2xl bg-emerald-50/80 border border-emerald-200 space-y-2">
                    <span class="px-2.5 py-1 rounded-lg bg-emerald-600 text-white font-black text-xs">das (n)</span>
                    <h5 class="font-bold text-emerald-950 text-sm">Neutrum • Giống Trung</h5>
                    <p class="text-xs text-slate-600">Mạo từ xác định số ít: <b>das</b></p>
                    <p class="text-xs text-emerald-800 font-semibold">Ví dụ: <i>das Buch</i> (quyển sách), <i>das Handy</i> (điện thoại)</p>
                </div>
                <div class="p-4 rounded-2xl bg-amber-50/80 border border-amber-200 space-y-2">
                    <span class="px-2.5 py-1 rounded-lg bg-amber-600 text-white font-black text-xs">die (Pl.)</span>
                    <h5 class="font-bold text-amber-950 text-sm">Plural • Số Nhiều Chung</h5>
                    <p class="text-xs text-slate-600">Tất cả danh từ khi sang số nhiều (Cách 1) đều dùng chung mạo từ <b>die</b>.</p>
                    <p class="text-xs text-amber-800 font-semibold">Ví dụ: <i>die Tische, die Brillen, die Bücher</i></p>
                </div>
            </div>

            <!-- TỔNG QUAN 4 CÁCH -->
            <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 space-y-3">
                <h5 class="font-bold text-slate-800 text-sm flex items-center gap-2">
                    <span>🧭</span> Tổng quan 4 Cách (Kasus) trong tiếng Đức
                </h5>
                <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 text-xs">
                    <div class="p-3 rounded-xl bg-white border border-slate-200">
                        <span class="font-extrabold text-indigo-600">1. Nominativ (Cách 1 - Trọng tâm bài học):</span>
                        <p class="text-slate-600 mt-1">Chủ ngữ của câu hoặc danh từ đứng sau động từ <i>sein (Das ist...)</i>, <i>heißen</i>.</p>
                    </div>
                    <div class="p-3 rounded-xl bg-white border border-slate-200">
                        <span class="font-extrabold text-indigo-600">2. Genitiv (Cách 2 - Sở hữu cách):</span>
                        <p class="text-slate-600 mt-1">Chỉ sự sở hữu (ví dụ: <i>Annas Kuli</i>; ở trình độ A1 thường thay thế bằng cấu trúc giới từ <b>von + Tên riêng</b> ở Cách 3, ví dụ: <i>der Kuli von Anna</i>).</p>
                    </div>
                    <div class="p-3 rounded-xl bg-white border border-slate-200">
                        <span class="font-extrabold text-indigo-600">3. Dativ (Cách 3 - Tân ngữ gián tiếp):</span>
                        <p class="text-slate-600 mt-1">Chỉ đối tượng tiếp nhận hành động hoặc trạng thái vị trí tĩnh.</p>
                    </div>
                    <div class="p-3 rounded-xl bg-white border border-slate-200">
                        <span class="font-extrabold text-indigo-600">4. Akkusativ (Cách 4 - Tân ngữ trực tiếp):</span>
                        <p class="text-slate-600 mt-1">Chỉ đối tượng trực tiếp chịu tác động của ngoại động từ (ví dụ: <i>Ich habe einen Kuli</i>).</p>
                    </div>
                </div>
            </div>
        </div>

        <!-- HỌC PHẦN 2: BÍ QUYẾT NHẬN DIỆN GIỐNG THEO ĐUÔI HẬU TỐ & NHÓM NGHĨA -->
        <div class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-5">
            <div class="flex items-center gap-3">
                <span class="flex items-center justify-center w-8 h-8 rounded-xl bg-indigo-100 text-indigo-700 font-black text-sm">2</span>
                <h4 class="text-lg font-black text-slate-900">Bí quyết Nhận diện Giống của Danh từ (der / die / das) theo Hậu tố & Nhóm nghĩa</h4>
            </div>
            <p class="text-xs sm:text-sm text-slate-600">
                Đây là bảng quy tắc vàng giúp bạn nhận diện chính xác giống của hàng nghìn danh từ mà không cần học vẹt:
            </p>

            <div class="grid grid-cols-1 md:grid-cols-3 gap-5">
                <!-- DER -->
                <div class="p-5 rounded-2xl bg-blue-50/50 border border-blue-200 space-y-3">
                    <div class="flex items-center justify-between">
                        <span class="px-3 py-1 rounded-lg bg-blue-600 text-white font-black text-xs">der (Maskulinum)</span>
                    </div>
                    <div class="space-y-2 text-xs">
                        <p class="font-bold text-blue-900">🔹 Hậu tố thường mang giống đực:</p>
                        <ul class="list-disc list-inside text-slate-700 space-y-1">
                            <li><b>-ant</b> (thường chỉ người/vật nam): <i>der Praktikant</i> (thực tập sinh) <span class="text-rose-700 font-bold">(⚠️ Ngoại lệ: <i>das Restaurant</i>)</span></li>
                            <li><b>-ent</b> (chỉ người nam giới; phân biệt với đuôi <i>-ment</i> giống trung): <i>der Student</i> (nam sinh viên)</li>
                            <li><b>-ich</b>: <i>der Teppich</i> (tấm thảm)</li>
                            <li><b>-ismus (100%)</b>: <i>der Tourismus, der Optimismus</i></li>
                            <li><b>-ist</b> (chỉ nghề nghiệp/người nam giới): <i>der Polizist, der Journalist</i></li>
                            <li><b>-ast</b>: <i>der Kontrast, der Palast</i></li>
                            <li><b>-ling</b>: <i>der Zwilling, der Schmetterling</i></li>
                        </ul>
                        <p class="font-bold text-blue-900 pt-2">🔹 Nhóm ý nghĩa thường mang giống đực:</p>
                        <ul class="list-disc list-inside text-slate-700 space-y-1">
                            <li>12 Tháng trong năm (<i>der Januar, der Juni...</i>)</li>
                            <li>7 Thứ trong tuần (<i>der Montag, der Sonntag...</i>)</li>
                            <li>4 Mùa (<i>der Sommer, der Winter, der Frühling, der Herbst</i>)</li>
                            <li>4 Hướng (<i>der Norden, der Süden, der Osten, der Westen</i>)</li>
                            <li>Đa số hiện tượng thời tiết: mưa, gió, sương, bão (<i>der Wind, der Regen, der Schnee, der Nebel, der Sturm</i>)</li>
                            <li>Nghề nghiệp nam giới (<i>der Koch, der Lehrer, der Arzt</i>)</li>
                        </ul>
                    </div>
                </div>

                <!-- DIE -->
                <div class="p-5 rounded-2xl bg-rose-50/50 border border-rose-200 space-y-3">
                    <div class="flex items-center justify-between">
                        <span class="px-3 py-1 rounded-lg bg-rose-600 text-white font-black text-xs">die (Femininum)</span>
                    </div>
                    <div class="space-y-2 text-xs">
                        <p class="font-bold text-rose-900">🔸 Hậu tố đặc trưng giống cái:</p>
                        <ul class="list-disc list-inside text-slate-700 space-y-1">
                            <li><b>-heit (100%)</b>: <i>die Krankheit, die Freiheit</i></li>
                            <li><b>-keit (100%)</b>: <i>die Möglichkeit, die Pünktlichkeit</i></li>
                            <li><b>-schaft (100%)</b>: <i>die Freundschaft, die Mannschaft</i></li>
                            <li><b>-ung (100%)</b>: <i>die Kleidung, die Wohnung, die Übung</i></li>
                            <li><b>-ie</b>: <i>die Allergie, die Energie</i> <span class="text-rose-700 font-bold">(⚠️ Ngoại lệ: <i>das Knie</i>)</span></li>
                            <li><b>-anz / -enz</b>: <i>die Distanz, die Konferenz</i></li>
                            <li><b>-in</b> (chỉ nghề nghiệp/người nữ giới): <i>die Sekretärin, die Lehrerin, die Studentin</i></li>
                        </ul>
                        <p class="font-bold text-rose-900 pt-2">🔸 Nhóm ý nghĩa thường mang giống cái:</p>
                        <ul class="list-disc list-inside text-slate-700 space-y-1">
                            <li>Đa số loài cây (<i>die Tanne, die Eiche</i>)</li>
                            <li>Đa số loài hoa (<i>die Rose, die Tulpe, die Orchidee</i>)</li>
                        </ul>
                    </div>
                </div>

                <!-- DAS -->
                <div class="p-5 rounded-2xl bg-emerald-50/50 border border-emerald-200 space-y-3">
                    <div class="flex items-center justify-between">
                        <span class="px-3 py-1 rounded-lg bg-emerald-600 text-white font-black text-xs">das (Neutrum)</span>
                    </div>
                    <div class="space-y-2 text-xs">
                        <p class="font-bold text-emerald-900">🟢 Hậu tố thường mang giống trung:</p>
                        <ul class="list-disc list-inside text-slate-700 space-y-1">
                            <li><b>-ment</b>: <i>das Dokument, das Medikament</i> <span class="text-rose-700 font-bold">(⚠️ Ngoại lệ: <i>der Moment</i>)</span></li>
                            <li><b>-um</b>: <i>das Studium, das Museum, das Zentrum, das Präteritum</i></li>
                            <li><b>-tum</b>: <i>das Eigentum, das Wachstum</i> <span class="text-rose-700 font-bold">(⚠️ Ngoại lệ: <i>der Reichtum, der Irrtum</i>)</span></li>
                            <li><b>-chen / -lein</b> (thu nhỏ 100%): <i>das Mäppchen, das Brötchen, das Mädchen</i></li>
                            <li><b>-ma / -em</b>: <i>das Thema, das Klima, das System, das Problem</i> <span class="text-rose-700 font-bold">(⚠️ Ngoại lệ: <i>die Firma</i>)</span></li>
                            <li><b>-nis</b>: <i>das Ergebnis, das Zeugnis</i> <span class="text-rose-700 font-bold">(đa số giống trung, nhưng có nhiều ngoại lệ giống cái như <i>die Erlaubnis, die Kenntnis</i>)</span></li>
                        </ul>
                        <p class="font-bold text-emerald-900 pt-2">🟢 Nhóm cấu tạo &amp; ý nghĩa thường mang giống trung:</p>
                        <ul class="list-disc list-inside text-slate-700 space-y-1">
                            <li>Động từ nguyên mẫu viết hoa (<i>das Essen, das Lesen</i>)</li>
                            <li>Tính từ hóa danh từ chỉ khái niệm trừu tượng (<i>das Gute, das Neue</i>)</li>
                            <li>Đa số kim loại (<i>das Gold, das Silber, das Eisen</i>; ngoại lệ: <i>der Stahl</i>)</li>
                        </ul>
                    </div>
                </div>
            </div>
        </div>

        <!-- HỌC PHẦN 3: BẢNG 18 TỪ VỰNG ĐỒ DÙNG LỚP HỌC & SỐ NHIỀU -->
        <div class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-5">
            <div class="flex items-center gap-3">
                <span class="flex items-center justify-center w-8 h-8 rounded-xl bg-indigo-100 text-indigo-700 font-black text-sm">3</span>
                <h4 class="text-lg font-black text-slate-900">18 Từ vựng Đồ dùng Lớp học & Quy tắc Số nhiều (Plural)</h4>
            </div>

            <div class="overflow-x-auto">
                <table class="w-full text-left text-xs sm:text-sm border-collapse">
                    <thead>
                        <tr class="bg-slate-100 text-slate-700 border-b border-slate-200 font-bold">
                            <th class="p-3 whitespace-nowrap">Giống</th>
                            <th class="p-3 min-w-[145px] whitespace-nowrap">Số ít (Singular)</th>
                            <th class="p-3 min-w-[155px] whitespace-nowrap">Số nhiều (Plural)</th>
                            <th class="p-3 min-w-[125px]">Nghĩa tiếng Việt</th>
                            <th class="p-3">Quy tắc biến đổi số nhiều</th>
                        </tr>
                    </thead>
                    <tbody class="divide-y divide-slate-100">
                        <tr class="hover:bg-slate-50"><td class="p-3 font-bold text-blue-600 whitespace-nowrap">der</td><td class="p-3 font-bold min-w-[145px]"><button onclick="speakGerman('der Tisch')" class="inline-flex items-start gap-1.5 text-left whitespace-nowrap text-indigo-600 hover:underline"><span class="shrink-0 mt-0.5">🔊</span><span>der Tisch</span></button></td><td class="p-3 text-indigo-600 font-semibold min-w-[155px]"><button onclick="speakGerman('die Tische')" class="inline-flex items-start gap-1.5 text-left whitespace-nowrap hover:underline"><span class="shrink-0 mt-0.5">🔊</span><span>die Tische</span></button></td><td class="p-3 min-w-[125px]">cái bàn</td><td class="p-3 text-slate-500">Thêm đuôi -e</td></tr>
                        <tr class="hover:bg-slate-50"><td class="p-3 font-bold text-blue-600 whitespace-nowrap">der</td><td class="p-3 font-bold min-w-[145px]"><button onclick="speakGerman('der Stuhl')" class="inline-flex items-start gap-1.5 text-left whitespace-nowrap text-indigo-600 hover:underline"><span class="shrink-0 mt-0.5">🔊</span><span>der Stuhl</span></button></td><td class="p-3 text-indigo-600 font-semibold min-w-[155px]"><button onclick="speakGerman('die Stühle')" class="inline-flex items-start gap-1.5 text-left whitespace-nowrap hover:underline"><span class="shrink-0 mt-0.5">🔊</span><span>die Stühle</span></button></td><td class="p-3 min-w-[125px]">cái ghế</td><td class="p-3 text-slate-500">Biến âm u → ü + đuôi -e</td></tr>
                        <tr class="hover:bg-slate-50"><td class="p-3 font-bold text-blue-600 whitespace-nowrap">der</td><td class="p-3 font-bold min-w-[145px]"><button onclick="speakGerman('der Füller')" class="inline-flex items-start gap-1.5 text-left whitespace-nowrap text-indigo-600 hover:underline"><span class="shrink-0 mt-0.5">🔊</span><span>der Füller</span></button></td><td class="p-3 text-indigo-600 font-semibold min-w-[155px]"><button onclick="speakGerman('die Füller')" class="inline-flex items-start gap-1.5 text-left whitespace-nowrap hover:underline"><span class="shrink-0 mt-0.5">🔊</span><span>die Füller</span></button></td><td class="p-3 min-w-[125px]">bút máy / bút mực</td><td class="p-3 text-slate-500">Đuôi -er giữ nguyên dạng</td></tr>
                        <tr class="hover:bg-slate-50"><td class="p-3 font-bold text-blue-600 whitespace-nowrap">der</td><td class="p-3 font-bold min-w-[145px]"><button onclick="speakGerman('der Kuli')" class="inline-flex items-start gap-1.5 text-left whitespace-nowrap text-indigo-600 hover:underline"><span class="shrink-0 mt-0.5">🔊</span><span>der Kuli</span></button></td><td class="p-3 text-indigo-600 font-semibold min-w-[155px]"><button onclick="speakGerman('die Kulis')" class="inline-flex items-start gap-1.5 text-left whitespace-nowrap hover:underline"><span class="shrink-0 mt-0.5">🔊</span><span>die Kulis</span></button></td><td class="p-3 min-w-[125px]">bút bi</td><td class="p-3 text-slate-500">Thêm đuôi -s</td></tr>
                        <tr class="hover:bg-slate-50"><td class="p-3 font-bold text-blue-600 whitespace-nowrap">der</td><td class="p-3 font-bold min-w-[145px]"><button onclick="speakGerman('der Bleistift')" class="inline-flex items-start gap-1.5 text-left whitespace-nowrap text-indigo-600 hover:underline"><span class="shrink-0 mt-0.5">🔊</span><span>der Bleistift</span></button></td><td class="p-3 text-indigo-600 font-semibold min-w-[155px]"><button onclick="speakGerman('die Bleistifte')" class="inline-flex items-start gap-1.5 text-left whitespace-nowrap hover:underline"><span class="shrink-0 mt-0.5">🔊</span><span>die Bleistifte</span></button></td><td class="p-3 min-w-[125px]">bút chì</td><td class="p-3 text-slate-500">Thêm đuôi -e</td></tr>
                        <tr class="hover:bg-slate-50"><td class="p-3 font-bold text-blue-600 whitespace-nowrap">der</td><td class="p-3 font-bold min-w-[145px]"><button onclick="speakGerman('der Radiergummi')" class="inline-flex items-start gap-1.5 text-left whitespace-nowrap text-indigo-600 hover:underline"><span class="shrink-0 mt-0.5">🔊</span><span>der Radiergummi</span></button></td><td class="p-3 text-indigo-600 font-semibold min-w-[155px]"><button onclick="speakGerman('die Radiergummis')" class="inline-flex items-start gap-1.5 text-left whitespace-nowrap hover:underline"><span class="shrink-0 mt-0.5">🔊</span><span>die Radiergummis</span></button></td><td class="p-3 min-w-[125px]">cục tẩy / gôm</td><td class="p-3 text-slate-500">Thêm đuôi -s</td></tr>
                        <tr class="hover:bg-slate-50"><td class="p-3 font-bold text-blue-600 whitespace-nowrap">der</td><td class="p-3 font-bold min-w-[145px]"><button onclick="speakGerman('der Becher')" class="inline-flex items-start gap-1.5 text-left whitespace-nowrap text-indigo-600 hover:underline"><span class="shrink-0 mt-0.5">🔊</span><span>der Becher</span></button></td><td class="p-3 text-indigo-600 font-semibold min-w-[155px]"><button onclick="speakGerman('die Becher')" class="inline-flex items-start gap-1.5 text-left whitespace-nowrap hover:underline"><span class="shrink-0 mt-0.5">🔊</span><span>die Becher</span></button></td><td class="p-3 min-w-[125px]">cái cốc / ly</td><td class="p-3 text-slate-500">Đuôi -er giữ nguyên dạng</td></tr>
                        <tr class="hover:bg-slate-50"><td class="p-3 font-bold text-rose-600 whitespace-nowrap">die</td><td class="p-3 font-bold min-w-[145px]"><button onclick="speakGerman('die Tafel')" class="inline-flex items-start gap-1.5 text-left whitespace-nowrap text-indigo-600 hover:underline"><span class="shrink-0 mt-0.5">🔊</span><span>die Tafel</span></button></td><td class="p-3 text-indigo-600 font-semibold min-w-[155px]"><button onclick="speakGerman('die Tafeln')" class="inline-flex items-start gap-1.5 text-left whitespace-nowrap hover:underline"><span class="shrink-0 mt-0.5">🔊</span><span>die Tafeln</span></button></td><td class="p-3 min-w-[125px]">cái bảng đen</td><td class="p-3 text-slate-500">Đuôi -el thêm -n</td></tr>
                        <tr class="hover:bg-slate-50"><td class="p-3 font-bold text-rose-600 whitespace-nowrap">die</td><td class="p-3 font-bold min-w-[145px]"><button onclick="speakGerman('die Brille')" class="inline-flex items-start gap-1.5 text-left whitespace-nowrap text-indigo-600 hover:underline"><span class="shrink-0 mt-0.5">🔊</span><span>die Brille</span></button></td><td class="p-3 text-indigo-600 font-semibold min-w-[155px]"><button onclick="speakGerman('die Brillen')" class="inline-flex items-start gap-1.5 text-left whitespace-nowrap hover:underline"><span class="shrink-0 mt-0.5">🔊</span><span>die Brillen</span></button></td><td class="p-3 min-w-[125px]">cái kính mắt</td><td class="p-3 text-slate-500">Đuôi -e thêm -n</td></tr>
                        <tr class="hover:bg-slate-50"><td class="p-3 font-bold text-rose-600 whitespace-nowrap">die</td><td class="p-3 font-bold min-w-[145px]"><button onclick="speakGerman('die Tasche')" class="inline-flex items-start gap-1.5 text-left whitespace-nowrap text-indigo-600 hover:underline"><span class="shrink-0 mt-0.5">🔊</span><span>die Tasche</span></button></td><td class="p-3 text-indigo-600 font-semibold min-w-[155px]"><button onclick="speakGerman('die Taschen')" class="inline-flex items-start gap-1.5 text-left whitespace-nowrap hover:underline"><span class="shrink-0 mt-0.5">🔊</span><span>die Taschen</span></button></td><td class="p-3 min-w-[125px]">túi xách / cặp sách</td><td class="p-3 text-slate-500">Đuôi -e thêm -n</td></tr>
                        <tr class="hover:bg-slate-50"><td class="p-3 font-bold text-rose-600 whitespace-nowrap">die</td><td class="p-3 font-bold min-w-[145px]"><button onclick="speakGerman('die Landkarte')" class="inline-flex items-start gap-1.5 text-left whitespace-nowrap text-indigo-600 hover:underline"><span class="shrink-0 mt-0.5">🔊</span><span>die Landkarte</span></button></td><td class="p-3 text-indigo-600 font-semibold min-w-[155px]"><button onclick="speakGerman('die Landkarten')" class="inline-flex items-start gap-1.5 text-left whitespace-nowrap hover:underline"><span class="shrink-0 mt-0.5">🔊</span><span>die Landkarten</span></button></td><td class="p-3 min-w-[125px]">bản đồ</td><td class="p-3 text-slate-500">Lấy giống theo die Karte, thêm -n</td></tr>
                        <tr class="hover:bg-slate-50"><td class="p-3 font-bold text-emerald-600 whitespace-nowrap">das</td><td class="p-3 font-bold min-w-[145px]"><button onclick="speakGerman('das Papier')" class="inline-flex items-start gap-1.5 text-left whitespace-nowrap text-indigo-600 hover:underline"><span class="shrink-0 mt-0.5">🔊</span><span>das Papier</span></button></td><td class="p-3 text-slate-500 font-semibold min-w-[155px]">kein Plural<br><span class="text-xs text-slate-400 font-normal">(die Papiere = giấy tờ, hồ sơ)</span></td><td class="p-3 min-w-[125px]">giấy (chất liệu)</td><td class="p-3 text-slate-500">Danh từ chất liệu (không đếm được; một tờ giấy: ein Blatt Papier / các tờ giấy: die Blätter; die Papiere = giấy tờ, hồ sơ)</td></tr>
                        <tr class="hover:bg-slate-50"><td class="p-3 font-bold text-emerald-600 whitespace-nowrap">das</td><td class="p-3 font-bold min-w-[145px]"><button onclick="speakGerman('das Heft')" class="inline-flex items-start gap-1.5 text-left whitespace-nowrap text-indigo-600 hover:underline"><span class="shrink-0 mt-0.5">🔊</span><span>das Heft</span></button></td><td class="p-3 text-indigo-600 font-semibold min-w-[155px]"><button onclick="speakGerman('die Hefte')" class="inline-flex items-start gap-1.5 text-left whitespace-nowrap hover:underline"><span class="shrink-0 mt-0.5">🔊</span><span>die Hefte</span></button></td><td class="p-3 min-w-[125px]">quyển vở</td><td class="p-3 text-slate-500">Thêm đuôi -e</td></tr>
                        <tr class="hover:bg-slate-50"><td class="p-3 font-bold text-emerald-600 whitespace-nowrap">das</td><td class="p-3 font-bold min-w-[145px]"><button onclick="speakGerman('das Buch')" class="inline-flex items-start gap-1.5 text-left whitespace-nowrap text-indigo-600 hover:underline"><span class="shrink-0 mt-0.5">🔊</span><span>das Buch</span></button></td><td class="p-3 text-indigo-600 font-semibold min-w-[155px]"><button onclick="speakGerman('die Bücher')" class="inline-flex items-start gap-1.5 text-left whitespace-nowrap hover:underline"><span class="shrink-0 mt-0.5">🔊</span><span>die Bücher</span></button></td><td class="p-3 min-w-[125px]">quyển sách</td><td class="p-3 text-slate-500">Biến âm u → ü + đuôi -er</td></tr>
                        <tr class="hover:bg-slate-50"><td class="p-3 font-bold text-emerald-600 whitespace-nowrap">das</td><td class="p-3 font-bold min-w-[145px]"><button onclick="speakGerman('das Wörterbuch')" class="inline-flex items-start gap-1.5 text-left whitespace-nowrap text-indigo-600 hover:underline"><span class="shrink-0 mt-0.5">🔊</span><span>das Wörterbuch</span></button></td><td class="p-3 text-indigo-600 font-semibold min-w-[155px]"><button onclick="speakGerman('die Wörterbücher')" class="inline-flex items-start gap-1.5 text-left whitespace-nowrap hover:underline"><span class="shrink-0 mt-0.5">🔊</span><span>die Wörterbücher</span></button></td><td class="p-3 min-w-[125px]">quyển từ điển</td><td class="p-3 text-slate-500">Ghép (Wörter + Buch) → số nhiều theo Buch</td></tr>
                        <tr class="hover:bg-slate-50"><td class="p-3 font-bold text-emerald-600 whitespace-nowrap">das</td><td class="p-3 font-bold min-w-[145px]"><button onclick="speakGerman('das Handy')" class="inline-flex items-start gap-1.5 text-left whitespace-nowrap text-indigo-600 hover:underline"><span class="shrink-0 mt-0.5">🔊</span><span>das Handy</span></button></td><td class="p-3 text-indigo-600 font-semibold min-w-[155px]"><button onclick="speakGerman('die Handys')" class="inline-flex items-start gap-1.5 text-left whitespace-nowrap hover:underline"><span class="shrink-0 mt-0.5">🔊</span><span>die Handys</span></button></td><td class="p-3 min-w-[125px]">điện thoại di động</td><td class="p-3 text-slate-500">Từ mượn thêm đuôi -s</td></tr>
                        <tr class="hover:bg-slate-50"><td class="p-3 font-bold text-emerald-600 whitespace-nowrap">das</td><td class="p-3 font-bold min-w-[145px]"><button onclick="speakGerman('das Whiteboard')" class="inline-flex items-start gap-1.5 text-left whitespace-nowrap text-indigo-600 hover:underline"><span class="shrink-0 mt-0.5">🔊</span><span>das Whiteboard</span></button></td><td class="p-3 text-indigo-600 font-semibold min-w-[155px]"><button onclick="speakGerman('die Whiteboards')" class="inline-flex items-start gap-1.5 text-left whitespace-nowrap hover:underline"><span class="shrink-0 mt-0.5">🔊</span><span>die Whiteboards</span></button></td><td class="p-3 min-w-[125px]">bảng trắng</td><td class="p-3 text-slate-500">Từ mượn thêm đuôi -s</td></tr>
                        <tr class="hover:bg-slate-50"><td class="p-3 font-bold text-emerald-600 whitespace-nowrap">das</td><td class="p-3 font-bold min-w-[145px]"><button onclick="speakGerman('das Mäppchen')" class="inline-flex items-start gap-1.5 text-left whitespace-nowrap text-indigo-600 hover:underline"><span class="shrink-0 mt-0.5">🔊</span><span>das Mäppchen</span></button></td><td class="p-3 text-indigo-600 font-semibold min-w-[155px]"><button onclick="speakGerman('die Mäppchen')" class="inline-flex items-start gap-1.5 text-left whitespace-nowrap hover:underline"><span class="shrink-0 mt-0.5">🔊</span><span>die Mäppchen</span></button></td><td class="p-3 min-w-[125px]">hộp bút / túi đựng bút</td><td class="p-3 text-slate-500">Đuôi -chen luôn giống das, số nhiều giữ nguyên dạng</td></tr>
                    </tbody>
                </table>
            </div>
        </div>

        <!-- HỌC PHẦN 4: ĐỘNG TỪ & MẪU CÂU GIAO TIẾP LỚP HỌC -->
        <div class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-5">
            <div class="flex items-center gap-3">
                <span class="flex items-center justify-center w-8 h-8 rounded-xl bg-indigo-100 text-indigo-700 font-black text-sm">4</span>
                <h4 class="text-lg font-black text-slate-900">Động từ & 6 Mẫu câu Giao tiếp trong Lớp học (Sprache im Kurs)</h4>
            </div>

            <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
                <div class="p-4 rounded-2xl bg-indigo-50 border border-indigo-100 space-y-2">
                    <h5 class="font-bold text-indigo-950 text-sm">🔹 Các Động từ lớp học cốt lõi:</h5>
                    <ul class="text-xs text-slate-700 space-y-2">
                        <li><b>heißen</b> (gọi là / tên là): <button onclick="speakGerman('Wie heißt das auf Deutsch?')" class="text-indigo-600 hover:underline">🔊 <i>Wie heißt das auf Deutsch?</i></button></li>
                        <li><b>verstehen</b> (hiểu): <button onclick="speakGerman('Das verstehe ich nicht.')" class="text-indigo-600 hover:underline">🔊 <i>Das verstehe ich nicht.</i></button> (Đảo tân ngữ lên đầu, động từ ở vị trí 2).</li>
                        <li><b>können</b> (khuyết thiếu - có thể): <button onclick="speakGerman('Können Sie das bitte wiederholen?')" class="text-indigo-600 hover:underline">🔊 <i>Können Sie das bitte wiederholen?</i></button> (Đẩy động từ chính về cuối câu ở dạng nguyên mẫu).</li>
                        <li><b>erklären</b> (giải thích): <button onclick="speakGerman('Können Sie das bitte erklären?')" class="text-indigo-600 hover:underline">🔊 <i>Können Sie das bitte erklären?</i></button></li>
                        <li><b>wiederholen</b> (nhắc lại): <button onclick="speakGerman('Können Sie das bitte wiederholen?')" class="text-indigo-600 hover:underline">🔊 <i>Können Sie das bitte wiederholen?</i></button></li>
                        <li><b>buchstabieren</b> (đánh vần): <button onclick="speakGerman('Können Sie das bitte buchstabieren?')" class="text-indigo-600 hover:underline">🔊 <i>Können Sie das bitte buchstabieren?</i></button></li>
                        <li><b>anschreiben</b> (viết lên bảng): <button onclick="speakGerman('Können Sie das bitte anschreiben?')" class="text-indigo-600 hover:underline">🔊 <i>Können Sie das bitte anschreiben?</i></button></li>
                    </ul>
                </div>

                <div class="p-4 rounded-2xl bg-amber-50 border border-amber-200 space-y-2">
                    <h5 class="font-bold text-amber-950 text-sm">🔹 6 Mẫu câu giao tiếp chuẩn:</h5>
                    <div class="text-xs text-slate-700 space-y-2 font-medium">
                        <div class="flex items-start gap-2">
                            <span class="font-bold text-amber-900 shrink-0">1.</span>
                            <div class="flex-1 text-left"><button onclick="speakGerman('Wie heißt das auf Deutsch?')" class="inline text-left text-indigo-600 font-bold hover:underline">🔊 <b>Wie heißt das auf Deutsch?</b></button> → Cái này tiếng Đức gọi là gì?</div>
                        </div>
                        <div class="flex items-start gap-2">
                            <span class="font-bold text-amber-900 shrink-0">2.</span>
                            <div class="flex-1 text-left"><button onclick="speakGerman('Was ist das auf Deutsch?')" class="inline text-left text-indigo-600 font-bold hover:underline">🔊 <b>Was ist das auf Deutsch?</b></button> → Cái này trong tiếng Đức là gì?</div>
                        </div>
                        <div class="flex items-start gap-2">
                            <span class="font-bold text-amber-900 shrink-0">3.</span>
                            <div class="flex-1 text-left"><button onclick="speakGerman('Entschuldigung, wie bitte?')" class="inline text-left text-indigo-600 font-bold hover:underline">🔊 <b>Entschuldigung, wie bitte?</b></button> → Xin lỗi, Ngài nói sao cơ ạ?</div>
                        </div>
                        <div class="flex items-start gap-2">
                            <span class="font-bold text-amber-900 shrink-0">4.</span>
                            <div class="flex-1 text-left"><button onclick="speakGerman('Das verstehe ich nicht. Können Sie das bitte wiederholen?')" class="inline text-left text-indigo-600 font-bold hover:underline">🔊 <b>Das verstehe ich nicht. Können Sie das bitte wiederholen?</b></button> → Tôi không hiểu. Ngài lặp lại được không?</div>
                        </div>
                        <div class="flex items-start gap-2">
                            <span class="font-bold text-amber-900 shrink-0">5.</span>
                            <div class="flex-1 text-left"><button onclick="speakGerman('Das verstehe ich nicht. Können Sie das bitte buchstabieren?')" class="inline text-left text-indigo-600 font-bold hover:underline">🔊 <b>Das verstehe ich nicht. Können Sie das bitte buchstabieren?</b></button> → Tôi không hiểu. Ngài đánh vần giúp tôi được không?</div>
                        </div>
                        <div class="flex items-start gap-2">
                            <span class="font-bold text-amber-900 shrink-0">6.</span>
                            <div class="flex-1 text-left"><button onclick="speakGerman('Das verstehe ich nicht. Können Sie das bitte anschreiben?')" class="inline text-left text-indigo-600 font-bold hover:underline">🔊 <b>Das verstehe ich nicht. Können Sie das bitte anschreiben?</b></button> → Tôi không hiểu. Ngài viết lên bảng giúp tôi được không?</div>
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <!-- HỌC PHẦN 5: BẢNG 3 CỘT MẠO TỪ Ở CÁCH 1 (NOMINATIV) -->
        <div class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-5">
            <div class="flex items-center gap-3">
                <span class="flex items-center justify-center w-8 h-8 rounded-xl bg-indigo-100 text-indigo-700 font-black text-sm">5</span>
                <h4 class="text-lg font-black text-slate-900">Bảng 3 Cột Mạo từ ở Cách 1 (Nominativ): Xác định, Bất định & Phủ định với "kein/keine"</h4>
            </div>

            <div class="overflow-x-auto">
                <table class="w-full text-left text-xs sm:text-sm border-collapse">
                    <thead>
                        <tr class="bg-indigo-900 text-white font-bold">
                            <th class="p-3">Giống</th>
                            <th class="p-3">Mạo từ Xác định (đã biết rõ)</th>
                            <th class="p-3">Mạo từ Bất định (một cái bất kỳ)</th>
                            <th class="p-3">Mạo từ Phủ định (không phải là...)</th>
                        </tr>
                    </thead>
                    <tbody class="divide-y divide-slate-100">
                        <tr class="bg-blue-50/30">
                            <td class="p-3 font-bold text-blue-700">Maskulinum (m)</td>
                            <td class="p-3 font-bold"><b>der</b> Kuli</td>
                            <td class="p-3 font-bold text-emerald-700"><b>ein</b> Kuli</td>
                            <td class="p-3 font-bold text-rose-700"><b>kein</b> Kuli</td>
                        </tr>
                        <tr class="bg-rose-50/30">
                            <td class="p-3 font-bold text-rose-700">Femininum (f)</td>
                            <td class="p-3 font-bold"><b>die</b> Brille</td>
                            <td class="p-3 font-bold text-emerald-700"><b>eine</b> Brille</td>
                            <td class="p-3 font-bold text-rose-700"><b>keine</b> Brille</td>
                        </tr>
                        <tr class="bg-emerald-50/30">
                            <td class="p-3 font-bold text-emerald-700">Neutrum (n)</td>
                            <td class="p-3 font-bold"><b>das</b> Handy</td>
                            <td class="p-3 font-bold text-emerald-700"><b>ein</b> Handy</td>
                            <td class="p-3 font-bold text-rose-700"><b>kein</b> Handy</td>
                        </tr>
                        <tr class="bg-amber-50/30">
                            <td class="p-3 font-bold text-amber-700">Plural (Số nhiều)</td>
                            <td class="p-3 font-bold"><b>die</b> Bücher</td>
                            <td class="p-3 font-bold text-slate-400">— (Không có)</td>
                            <td class="p-3 font-bold text-rose-700"><b>keine</b> Bücher</td>
                        </tr>
                    </tbody>
                </table>
            </div>

            <div class="p-4 rounded-2xl bg-amber-50/80 border border-amber-200 text-xs sm:text-sm text-slate-700 space-y-1.5">
                <p class="font-bold text-amber-900">💡 Mẹo ghi nhớ siêu nhanh:</p>
                <p>1. Ở Cách 1 (Nominativ), giống đực (<i>der</i>) và giống trung (<i>das</i>) dùng chung mạo từ bất định: <b>ein</b>, phủ định: <b>kein</b>.</p>
                <p>2. Giống cái (<i>die</i>) và số nhiều (<i>Plural</i>) dùng chung đuôi <b>-e</b>: <b>eine / keine</b> (Lưu ý: Số nhiều không có <i>eine</i>, chỉ có <i>keine</i>!).</p>
                <p>3. Khi có cụm sở hữu <b>von + Tên riêng</b> (ví dụ: <i>von Anna, von David</i>), đồ vật đã được xác định cụ thể nên ta dùng lại mạo từ xác định <b>der/die/das</b>!</p>
            </div>
        </div>

        <!-- HỌC PHẦN 6: THỰC HÀNH HỎI ĐÁP ĐỒ VẬT & SỞ HỮU -->
        <div class="p-6 rounded-3xl bg-white border border-slate-200 shadow-sm space-y-4">
            <div class="flex items-center gap-3">
                <span class="flex items-center justify-center w-8 h-8 rounded-xl bg-indigo-100 text-indigo-700 font-black text-sm">6</span>
                <h4 class="text-lg font-black text-slate-900">Thực hành Hỏi - Đáp Đồ vật & Sở hữu (Ist das ein/eine ...?)</h4>
            </div>

            <div class="space-y-3 text-xs sm:text-sm">
                <div class="p-3 rounded-xl bg-slate-50 border border-slate-200">
                    <p class="font-bold text-indigo-900">1. Hỏi bút bi (der Kuli):</p>
                    <p class="text-slate-700">Hỏi: <i>Ist das <b>ein</b> Kuli?</i> (Đây có phải là cây bút bi không?)</p>
                    <p class="text-emerald-800">Đáp khẳng định: <i>Ja, das ist <b>der</b> Kuli <b>von Anna</b>.</i> (Đúng, đó là cây bút bi của Anna.)</p>
                </div>
                <div class="p-3 rounded-xl bg-slate-50 border border-slate-200">
                    <p class="font-bold text-indigo-900">2. Hỏi điện thoại (das Handy):</p>
                    <p class="text-slate-700">Hỏi: <i>Ist das <b>ein</b> Handy?</i> (Đây có phải là điện thoại không?)</p>
                    <p class="text-emerald-800">Đáp: <i>Ja, das ist <b>das</b> Handy <b>von David</b>.</i> (Đúng, đó là điện thoại của David.)</p>
                </div>
                <div class="p-3 rounded-xl bg-slate-50 border border-slate-200">
                    <p class="font-bold text-indigo-900">3. Hỏi kính mắt và phủ định (die Brille):</p>
                    <p class="text-slate-700">Hỏi: <i>Ist das <b>eine</b> Brille?</i> (Đây có phải là kính mắt không?)</p>
                    <p class="text-rose-800">Đáp phủ định + đính chính: <i>Nein, das ist <b>keine</b> Brille. Das ist <b>eine</b> Landkarte.</i> (Không, đó không phải là kính mắt. Đó là một tấm bản đồ.)</p>
                </div>
                <div class="p-3 rounded-xl bg-slate-50 border border-slate-200">
                    <p class="font-bold text-indigo-900">4. Hỏi cái cốc và quyển vở (der Becher & das Heft):</p>
                    <p class="text-slate-700">Hỏi: <i>Ist das <b>ein</b> Becher?</i> (Đây có phải là cái cốc không?)</p>
                    <p class="text-rose-800">Đáp: <i>Nein, das ist <b>kein</b> Becher. Das ist <b>ein</b> Heft.</i> (Không, đó không phải là cái cốc. Đó là một quyển vở.)</p>
                </div>
            </div>
        </div>
    </div>
    """

def build_b2_vocabs(lesson_id):
    return [
        (lesson_id, "Tisch", "der", "cái bàn (Pl: die Tische)", "Ist das ein Tisch? – Ja, das ist der Tisch im Kursraum. (Đây có phải là cái bàn không? – Vâng, đó là cái bàn trong phòng học.)"),
        (lesson_id, "Stuhl", "der", "cái ghế (Pl: die Stühle)", "Das ist kein Tisch, das ist ein Stuhl. (Đó không phải là cái bàn, đó là một cái ghế.)"),
        (lesson_id, "Füller", "der", "bút mực / bút máy (Pl: die Füller)", "Ist das ein Füller? – Ja, das ist der Füller von Marc. (Đây có phải bút mực không? – Vâng, đó là bút mực của Marc.)"),
        (lesson_id, "Kuli", "der", "bút bi (Kugelschreiber) (Pl: die Kulis)", "Ist das ein Kuli? – Ja, das ist der Kuli von Anna. (Đây có phải bút bi không? – Vâng, đó là bút bi của Anna.)"),
        (lesson_id, "Bleistift", "der", "bút chì (Pl: die Bleistifte)", "Ich habe keinen Kuli, aber ich habe einen Bleistift. (Tôi không có bút bi, nhưng tôi có một cây bút chì.)"),
        (lesson_id, "Radiergummi", "der", "cục tẩy / gôm (Pl: die Radiergummis)", "Wie heißt das auf Deutsch? – Das ist ein Radiergummi. (Cái này tiếng Đức gọi là gì? – Đó là một cục tẩy.)"),
        (lesson_id, "Becher", "der", "cái cốc / cái ly (không quai) (Pl: die Becher)", "Ist das ein Becher? – Nein, das ist kein Becher. (Đây có phải là cái cốc không? – Không, đó không phải là cái cốc.)"),
        (lesson_id, "Tafel", "die", "cái bảng đen (Pl: die Tafeln)", "Die Lehrerin schreibt an die Tafel. (Cô giáo viết lên bảng.)"),
        (lesson_id, "Brille", "die", "cái kính mắt (Pl: die Brillen)", "Ist das eine Brille? – Nein, das ist keine Brille. (Đây có phải là chiếc kính mắt không? – Không, đó không phải là kính mắt.)"),
        (lesson_id, "Tasche", "die", "túi xách / cặp sách (Pl: die Taschen)", "Ist das eine Tasche? – Ja, das ist die Tasche von Anna. (Đây có phải là chiếc túi xách không? – Vâng, đó là chiếc túi xách của Anna.)"),
        (lesson_id, "Landkarte", "die", "bản đồ (Pl: die Landkarten)", "Das ist keine Brille, das ist eine Landkarte. (Đó không phải là kính mắt, đó là một tấm bản đồ.)"),
        (lesson_id, "Papier", "das", "giấy / tờ giấy (ein Blatt Papier) (Pl: kein Plural; ghi chú: die Papiere = giấy tờ, hồ sơ; die Blätter = các tờ giấy)", "Brauchst du Papier? – Ja, ich brauche ein Blatt Papier. (Bạn có cần giấy không? – Vâng, tôi cần một tờ giấy.)"),
        (lesson_id, "Heft", "das", "quyển vở (Pl: die Hefte)", "Können Sie 'Heft' bitte buchstabieren? – H - E - F - T. (Ngài có thể vui lòng đánh vần từ 'Heft' được không? – H - E - F - T.)"),
        (lesson_id, "Buch", "das", "quyển sách (Pl: die Bücher)", "Ist das ein Buch? – Ja, das ist das Buch von Frau Schiller. (Đây có phải là quyển sách không? – Vâng, đó là cuốn sách của cô Schiller.)"),
        (lesson_id, "Wörterbuch", "das", "quyển từ điển (Pl: die Wörterbücher)", "Das ist kein Heft, das ist ein Wörterbuch. (Đó không phải quyển vở, đó là một cuốn từ điển.)"),
        (lesson_id, "Handy", "das", "điện thoại di động (Pl: die Handys)", "Ist das ein Handy? – Ja, das ist das Handy von David. (Đây có phải là điện thoại không? – Vâng, đó là điện thoại của David.)"),
        (lesson_id, "Whiteboard", "das", "bảng trắng (Pl: die Whiteboards)", "Im Deutschkurs haben wir eine Tafel und ein Whiteboard. (Trong lớp học tiếng Đức, chúng tôi có một bảng đen và một bảng trắng.)"),
        (lesson_id, "Mäppchen", "das", "hộp bút / túi đựng bút (-chen) (Pl: die Mäppchen)", "Ist das dein Mäppchen? – Ja, im Mäppchen sind ein Kuli und ein Bleistift. (Đây là hộp bút của bạn à? – Vâng, trong hộp bút có một cây bút bi và một cây bút chì.)"),
        (lesson_id, "verstehen", "Động từ", "hiểu, nắm bắt được", "Das verstehe ich nicht. Können Sie das bitte erklären? (Tôi không hiểu điều đó. Ngài có thể vui lòng giải thích được không?)"),
        (lesson_id, "erklären", "Động từ", "giải thích", "Können Sie das bitte erklären? (Ngài có thể vui lòng giải thích điều đó được không?)"),
        (lesson_id, "wiederholen", "Động từ", "lặp lại, nhắc lại", "Das verstehe ich nicht. Können Sie das bitte wiederholen? (Tôi không hiểu điều đó. Ngài có thể vui lòng nhắc lại được không?)"),
        (lesson_id, "buchstabieren", "Động từ", "đánh vần", "Das verstehe ich nicht. Können Sie das bitte buchstabieren? (Tôi không hiểu điều đó. Ngài có thể vui lòng đánh vần từ đó được không?)"),
        (lesson_id, "anschreiben", "Động từ", "viết lên bảng", "Das verstehe ich nicht. Können Sie das bitte anschreiben? (Tôi không hiểu điều đó. Ngài có thể vui lòng viết lên bảng được không?)"),
        (lesson_id, "können", "Động từ", "có thể (nhờ vả / khả năng)", "Können Sie das bitte langsam wiederholen? (Ngài có thể vui lòng nhắc lại chậm một chút được không?)"),
        (lesson_id, "heißen", "Động từ", "tên là, gọi là", "Wie heißt das auf Deutsch? (Cái này tiếng Đức gọi là gì?)"),
        (lesson_id, "Praktikant", "der", "nam thực tập sinh (-ant) (Pl: die Praktikanten)", "Er ist Praktikant bei der Post. (Anh ấy là thực tập sinh ở bưu điện.)"),
        (lesson_id, "Student", "der", "nam sinh viên (-ent) (Pl: die Studenten)", "David ist Student aus den USA. (David là sinh viên đến từ Mỹ.)"),
        (lesson_id, "Teppich", "der", "tấm thảm (-ich) (Pl: die Teppiche)", "Ist das ein Teppich? – Ja, der Teppich ist sehr schön. (Đây có phải tấm thảm không? – Vâng, tấm thảm rất đẹp.)"),
        (lesson_id, "Polizist", "der", "nam cảnh sát (-ist) (Pl: die Polizisten)", "Mein Freund arbeitet als Polizist in Berlin. (Bạn tôi làm cảnh sát ở Berlin.)"),
        (lesson_id, "Krankheit", "die", "căn bệnh (-heit) (Pl: die Krankheiten)", "Das ist keine schlimme Krankheit. (Đó không phải là một căn bệnh nghiêm trọng.)"),
        (lesson_id, "Möglichkeit", "die", "khả năng / cơ hội (-keit) (Pl: die Möglichkeiten)", "Das ist eine gute Möglichkeit für uns. (Đó là một cơ hội tốt cho chúng tôi.)"),
        (lesson_id, "Freundschaft", "die", "tình bạn (-schaft) (Pl: die Freundschaften)", "Die Freundschaft zwischen Anna und Sophie ist toll. (Tình bạn giữa Anna và Sophie thật tuyệt vời.)"),
        (lesson_id, "Kleidung", "die", "quần áo, trang phục (-ung) (Pl: kein Plural; ghi chú: die Kleidungsstücke = các món quần áo)", "Die Kleidung aus Italien ist sehr modern. (Quần áo từ nước Ý rất hiện đại.)"),
        (lesson_id, "Dokument", "das", "tài liệu (-ment) (Pl: die Dokumente)", "Ist das ein Dokument? – Ja, das ist das Dokument von Herrn Nguyen. (Đây có phải tài liệu không? – Vâng, đó là tài liệu của ông Nguyễn.)"),
        (lesson_id, "Moment", "der", "khoảnh khắc, giây lát (NGOẠI LỆ -ment) (Pl: die Momente)", "Einen Moment, bitte! Ich schreibe das Wort an. (Làm ơn đợi một lát! Tôi đang viết từ đó lên bảng.)"),
        (lesson_id, "Ergebnis", "das", "kết quả (-nis) (Pl: die Ergebnisse)", "Das Ergebnis im Deutschkurs ist super. (Kết quả trong khóa học tiếng Đức rất tuyệt vời.)"),
        (lesson_id, "Erlaubnis", "die", "sự cho phép (NGOẠI LỆ -nis) (Pl: die Erlaubnisse (hiếm dùng))", "Hast du die Erlaubnis von der Lehrerin? (Bạn đã có sự cho phép của cô giáo chưa?)")
    ]


def seed_lesson_2():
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

    cursor.execute("SELECT id FROM lessons WHERE level_id = ? AND title LIKE 'Bài 2%';", (a1_id,))
    existing_lesson = cursor.fetchone()
    fixed_lesson_id = existing_lesson["id"] if existing_lesson else None
    lesson_id = fixed_lesson_id if fixed_lesson_id else 16

    lesson_title = 'Bài 2: "Sprache im Kurs - Động Từ và Giống (der, die, das & Mạo Từ)"'
    grammar_html = build_b2_grammar_html()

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
    # NẠP TỪ VỰNG BÀI 2 (37 TỪ CHUẨN ĐỒ DÙNG LỚP HỌC, ĐỘNG TỪ & HẬU TỐ)
    # =========================================================================
    vocabularies = build_b2_vocabs(lesson_id)

    cursor.executemany("""
        INSERT INTO vocabularies (lesson_id, german_word, article, vietnamese_meaning, example_sentence)
        VALUES (?, ?, ?, ?, ?);
    """, vocabularies)

    # =========================================================================
    # NẠP KHO 50 CÂU HỎI BÀI 2 (ĐỦ 7 DẠNG KỸ NĂNG: 10 + 10 + 8 + 6 + 5 + 4 + 7)
    # =========================================================================
    passage_doc = (
        "Frau Schiller: Guten Morgen zusammen! Was ist das auf Deutsch, Marc?\n"
        "Marc: Das ist ein Kuli.\n"
        "Frau Schiller: Sehr gut! Das ist der Kuli von Anna. Und Anna, ist das ein Heft?\n"
        "Anna: Nein, Frau Schiller, das ist kein Heft. Das ist ein Wörterbuch.\n"
        "David: Entschuldigung, wie bitte? Das verstehe ich nicht. Können Sie das bitte anschreiben?\n"
        "Frau Schiller: Ja, natürlich. Ich schreibe es an: das Wörterbuch. "
        "Im Kursraum haben wir auch eine Landkarte und drei Stühle."
    )


    EXERCISE_TRANSLATIONS = {
    "1": "Mọi danh từ tạo thành bằng hậu tố '-ung' đều mang giống cái (die).",
    "2": "Các danh từ có đuôi '-heit', '-keit', '-schaft' luôn mang giống cái (die).",
    "3": "Ngoại lệ đuôi '-ment': der Moment (giống đực, nghĩa là khoảnh khắc).",
    "4": "Ngoại lệ đuôi '-nis': die Erlaubnis (giống cái).",
    "5": "Hậu tố giảm nhẹ '-chen', '-lein' luôn mang giống trung (das).",
    "6": "Tên các tháng trong năm (Januar, Mai...) và các mùa (Sommer, Winter...) luôn mang giống đực (der).",
    "7": "Giống của danh từ ghép (das Wörterbuch) được quyết định bởi từ đứng cuối cùng (das Buch).",
    "8": "Ở dạng số nhiều, không có mạo từ bất định (Nullartikel).",
    "9": "'Cái này tiếng Đức gọi là gì?' = 'Wie heißt das auf Deutsch?'.",
    "10": "Để phủ định danh từ số nhiều, ta dùng 'keine'.",
    "11": "Đây có phải là một chiếc kính mắt không? – Vâng, đó là chiếc kính mắt của Anna. (Ist das eine Brille? – Ja, das ist die Brille von Anna.)",
    "12": "Đây có phải là một cây bút bi không? – Vâng, đó là cây bút bi của Marc. (Ist das ein Kuli? – Ja, das ist der Kuli von Marc.)",
    "13": "Đó không phải là một chiếc bàn, đó là một chiếc ghế. (Das ist kein Tisch, das ist ein Stuhl.)",
    "14": "Đó có phải là một tấm bản đồ không? – Không, đó không phải là bản đồ. (Ist das eine Landkarte? – Nein, das ist keine Landkarte.)",
    "15": "Tôi không hiểu điều đó. Ngài có thể vui lòng nhắc lại được không? (Das verstehe ich nicht. Können Sie das bitte wiederholen?)",
    "16": "Ngài có thể vui lòng đánh vần từ đó được không? (Können Sie das Wort bitte buchstabieren?)",
    "17": "Ngài có thể vui lòng viết từ đó lên bảng được không? (Können Sie das Wort bitte anschreiben?)",
    "18": "Trong phòng học có một chiếc bàn và bốn chiếc ghế. (Im Kursraum gibt es einen Tisch und vier Stühle.)",
    "19": "Trên bàn có nhiều quyển sách. (Auf dem Tisch liegen viele Bücher.)",
    "20": "Tôi không hiểu điều đó. Ngài có thể vui lòng giải thích được không? (Das verstehe ich nicht. Können Sie das bitte erklären?)",
    "21": "Cái này tiếng Đức gọi là gì? (Wie heißt das auf Deutsch?)",
    "22": "Tôi không hiểu điều đó. Ngài có thể vui lòng nhắc lại được không? (Das verstehe ich nicht. Können Sie das bitte wiederholen?)",
    "23": "Đó không phải là quyển vở, đó là một cuốn từ điển. (Das ist kein Heft, das ist ein Wörterbuch.)",
    "24": "Đây có phải là điện thoại không? – Vâng, đó là điện thoại của David. (Ist das ein Handy? – Ja, das ist das Handy von David.)",
    "25": "Xin lỗi, Ngài nói sao cơ ạ? (Entschuldigung, wie bitte?)",
    "26": "Ngài có thể vui lòng đánh vần từ đó được không? (Können Sie das Wort bitte buchstabieren?)",
    "27": "Ngài có thể vui lòng viết từ đó lên bảng được không? (Können Sie das Wort bitte anschreiben?)",
    "28": "Không, đó không phải là kính mắt. Đó là một tấm bản đồ. (Nein, das ist keine Brille. Das ist eine Landkarte.)",
    "29": "Đó là chiếc bút bi của Anna. (Das ist der Kuli von Anna.)",
    "30": "Không, đó không phải là bút bi. Đó là một cây bút mực. (Nein, das ist kein Kuli. Das ist ein Füller.)",
    "31": "Cái này tiếng Đức gọi là gì? (Wie heißt das auf Deutsch?)",
    "32": "Ngài có thể vui lòng nhắc lại được không? (Können Sie das bitte wiederholen?)",
    "33": "Trong phòng học có nhiều bàn và ghế. (Im Kursraum gibt es viele Tische und Stühle.)",
    "34": "Đó là cuốn từ điển của cô Schiller. (Das ist das Wörterbuch von Frau Schiller.)",
    "35": "Trong lớp học tiếng Đức chúng tôi có một bảng đen và một bảng trắng. (Im Deutschkurs haben wir eine Tafel und ein Whiteboard.)",
    "36": "Tôi không hiểu điều đó. Ngài có thể vui lòng nhắc lại được không? (Das verstehe ich nicht. Können Sie das bitte wiederholen?)",
    "37": "Ngài có thể vui lòng đánh vần từ đó được không? (Können Sie das bitte buchstabieren?)",
    "38": "Không, đó không phải là kính mắt. Đó là một tấm bản đồ. (Nein, das ist keine Brille. Das ist eine Landkarte.)",
    "39": "Vâng, đó là chiếc túi xách của Anna. (Ja, das ist die Tasche von Anna.)",
    "40": "Hội thoại lớp học:\nCô Schiller: Chào buổi sáng cả lớp! Cái này trong tiếng Đức gọi là gì, Marc?\nMarc: Đó là một cây bút bi ạ.\nCô Schiller: Rất tốt! Đó là cây bút bi của Anna. Và Anna, đó có phải là một quyển vở không?\nAnna: Thưa cô Schiller, không phải, đó không phải là quyển vở. Đó là một cuốn từ điển ạ.\nDavid: Xin lỗi cô, cô nói sao cơ ạ? Em không hiểu ạ. Cô có thể viết từ đó lên bảng được không ạ?\nCô Schiller: Được chứ, tất nhiên rồi. Cô viết từ đó lên bảng đây: das Wörterbuch (cuốn từ điển). Trong phòng học chúng ta cũng có một tấm bản đồ và ba chiếc ghế.",
    "41": "Hội thoại lớp học:\nCô Schiller: Chào buổi sáng cả lớp! Cái này trong tiếng Đức gọi là gì, Marc?\nMarc: Đó là một cây bút bi ạ.\nCô Schiller: Rất tốt! Đó là cây bút bi của Anna. Và Anna, đó có phải là một quyển vở không?\nAnna: Thưa cô Schiller, không phải, đó không phải là quyển vở. Đó là một cuốn từ điển ạ.\nDavid: Xin lỗi cô, cô nói sao cơ ạ? Em không hiểu ạ. Cô có thể viết từ đó lên bảng được không ạ?\nCô Schiller: Được chứ, tất nhiên rồi. Cô viết từ đó lên bảng đây: das Wörterbuch (cuốn từ điển). Trong phòng học chúng ta cũng có một tấm bản đồ và ba chiếc ghế.",
    "42": "Hội thoại lớp học:\nCô Schiller: Chào buổi sáng cả lớp! Cái này trong tiếng Đức gọi là gì, Marc?\nMarc: Đó là một cây bút bi ạ.\nCô Schiller: Rất tốt! Đó là cây bút bi của Anna. Và Anna, đó có phải là một quyển vở không?\nAnna: Thưa cô Schiller, không phải, đó không phải là quyển vở. Đó là một cuốn từ điển ạ.\nDavid: Xin lỗi cô, cô nói sao cơ ạ? Em không hiểu ạ. Cô có thể viết từ đó lên bảng được không ạ?\nCô Schiller: Được chứ, tất nhiên rồi. Cô viết từ đó lên bảng đây: das Wörterbuch (cuốn từ điển). Trong phòng học chúng ta cũng có một tấm bản đồ và ba chiếc ghế.",
    "43": "Hội thoại lớp học:\nCô Schiller: Chào buổi sáng cả lớp! Cái này trong tiếng Đức gọi là gì, Marc?\nMarc: Đó là một cây bút bi ạ.\nCô Schiller: Rất tốt! Đó là cây bút bi của Anna. Và Anna, đó có phải là một quyển vở không?\nAnna: Thưa cô Schiller, không phải, đó không phải là quyển vở. Đó là một cuốn từ điển ạ.\nDavid: Xin lỗi cô, cô nói sao cơ ạ? Em không hiểu ạ. Cô có thể viết từ đó lên bảng được không ạ?\nCô Schiller: Được chứ, tất nhiên rồi. Cô viết từ đó lên bảng đây: das Wörterbuch (cuốn từ điển). Trong phòng học chúng ta cũng có một tấm bản đồ và ba chiếc ghế.",
    "44": "Cái này trong tiếng Đức là gì? (Was ist das auf Deutsch?)",
    "45": "Ngài có thể vui lòng nhắc lại chậm một chút được không? (Können Sie das bitte langsam wiederholen?)",
    "46": "Những cuốn từ điển: die Wörterbücher.",
    "47": "Những tấm bảng đen: die Tafeln.",
    "48": "Đây có phải là bút mực không? – Vâng, đó là cây bút mực của Marc. (Ist das ein Füller? – Ja, das ist der Füller von Marc.)",
    "49": "Những chiếc điện thoại di động: die Handys.",
    "50": "Đây có phải là cái cốc không? – Không, đó không phải là cái cốc. Đó là một quyển vở. (Ist das ein Becher? – Nein, das ist kein Becher. Das ist ein Heft.)"
}

    exercises = [
        # ---------------------------------------------------------------------
        # DẠNG 1: TRẮC NGHIỆM (trac_nghiem) - ĐÚNG 10 CÂU (Câu 1 -> 10)
        # ---------------------------------------------------------------------
        (
            lesson_id, "trac_nghiem",
            "Câu 1 [Quy tắc hậu tố]: Mọi danh từ có hậu tố '-ung' (như Kleidung, Wohnung, Übung) luôn mang giống gì?",
            json.dumps(["die (Femininum)", "der (Maskulinum)", "das (Neutrum)", "Tùy thuộc vào ngữ cảnh"]),
            "die (Femininum)",
            "Tất cả danh từ tạo thành bằng hậu tố `-ung` đều mang giống cái (`die`) 100%.", 10, None
        ),
        (
            lesson_id, "trac_nghiem",
            "Câu 2 [Quy tắc hậu tố]: Các danh từ có đuôi '-heit', '-keit', '-schaft' (như Krankheit, Möglichkeit, Freundschaft) mang giống nào?",
            json.dumps(["die (Femininum)", "der (Maskulinum)", "das (Neutrum)", "Có thể là der hoặc das"]),
            "die (Femininum)",
            "Các đuôi `-heit`, `-keit`, `-schaft` luôn là dấu hiệu nhận biết 100% của giống cái (`die`).", 10, None
        ),
        (
            lesson_id, "trac_nghiem",
            "Câu 3 [Bẫy Ngoại Lệ Cực Kỳ Quan Trọng]: Đa số danh từ đuôi '-ment' mang giống trung (das), nhưng từ 'Moment' (khoảnh khắc) mang giống gì?",
            json.dumps(["der Moment (Giống đực)", "das Moment (Giống trung)", "die Moment (Giống cái)", "Không có mạo từ"]),
            "der Moment (Giống đực)",
            "⚠️ Bẫy ngoại lệ kinh điển: `der Moment` là giống đực, dù kết thúc bằng `-ment`!", 15, None
        ),
        (
            lesson_id, "trac_nghiem",
            "Câu 4 [Bẫy Ngoại Lệ Cực Kỳ Quan Trọng]: Đa số danh từ đuôi '-nis' mang giống trung (das Ergebnis), nhưng 'Erlaubnis' (sự cho phép) mang giống gì?",
            json.dumps(["die Erlaubnis (Giống cái)", "das Erlaubnis (Giống trung)", "der Erlaubnis (Giống đực)", "Cả der và das đều đúng"]),
            "die Erlaubnis (Giống cái)",
            "⚠️ Bẫy ngoại lệ kinh điển: `die Erlaubnis` là giống cái, dù kết thúc bằng `-nis`!", 15, None
        ),
        (
            lesson_id, "trac_nghiem",
            "Câu 5 [Hậu tố giảm nhẹ]: Danh từ có đuôi thu nhỏ / giảm nhẹ '-chen' (như Brötchen, Mädchen) luôn mang giống gì?",
            json.dumps(["das (Neutrum)", "die (Femininum)", "der (Maskulinum)", "Thay đổi theo giới tính"]),
            "das (Neutrum)",
            "Các danh từ có hậu tố giảm nhẹ `-chen` hoặc `-lein` luôn mang giống trung (`das`) 100%.", 10, None
        ),
        (
            lesson_id, "trac_nghiem",
            "Câu 6 [Nhóm ý nghĩa]: Tên các tháng trong năm (Januar, Mai, Juni) và các mùa (Sommer, Winter) mang giống nào?",
            json.dumps(["der (Maskulinum)", "die (Femininum)", "das (Neutrum)", "Không có mạo từ"]),
            "der (Maskulinum)",
            "Tháng, thứ trong tuần, các mùa và bốn phương (`Norden`, `Süden`, `Osten`, `Westen`) luôn mang giống đực (`der`).", 10, None
        ),
        (
            lesson_id, "trac_nghiem",
            "Câu 7 [Danh từ ghép]: Danh từ ghép 'das Wörterbuch' (quyển từ điển) lấy giống theo thành phần nào?",
            json.dumps(["Từ đứng cuối cùng (das Buch)", "Từ đứng đầu tiên (die Wörter)", "Từ có số lượng âm tiết nhiều hơn", "Mặc định luôn là giống đực der"]),
            "Từ đứng cuối cùng (das Buch)",
            "Nguyên tắc danh từ ghép tiếng Đức: Giống và dạng số nhiều luôn được xác định bởi từ đứng cuối cùng (`das Buch` -> `das Wörterbuch`).", 10, None
        ),
        (
            lesson_id, "trac_nghiem",
            "Câu 8 [Ngữ pháp Mạo từ]: Mạo từ bất định (ein / eine) ở dạng số nhiều (Plural) là gì?",
            json.dumps(["Không có mạo từ bất định (Nullartikel)", "Dùng mạo từ 'eine'", "Dùng mạo từ 'einen'", "Dùng mạo từ 'einer'"]),
            "Không có mạo từ bất định (Nullartikel)",
            "Số nhiều không có mạo từ bất định! Chỉ nói `Das sind Bücher`, không bao giờ có `eine Bücher`.", 15, None
        ),
        (
            lesson_id, "trac_nghiem",
            "Câu 9 [Giao tiếp lớp học]: Khi bạn không biết tên một đồ vật bằng tiếng Đức, bạn hỏi câu nào?",
            json.dumps(["Wie heißt das auf Deutsch?", "Wer bist du?", "Woher kommen Sie?", "Wie alt sind Sie?"]),
            "Wie heißt das auf Deutsch?",
            "`Wie heißt das auf Deutsch?` nghĩa là 'Cái này tiếng Đức gọi là gì?'.", 10, None
        ),
        (
            lesson_id, "trac_nghiem",
            "Câu 10 [Mạo từ phủ định]: Để phủ định danh từ số nhiều (ví dụ: 'Das sind ___ Bücher'), ta dùng từ nào?",
            json.dumps(["keine", "kein", "nicht", "keinen"]),
            "keine",
            "Phủ định danh từ số nhiều ở Nominativ dùng `keine` (`Das sind keine Bücher`).", 10, None
        ),

        # ---------------------------------------------------------------------
        # DẠNG 2: ĐIỀN KHUYẾT MẠO TỪ & ĐỘNG TỪ (dien_khuyet) - ĐÚNG 10 CÂU (Câu 11 -> 20)
        # ---------------------------------------------------------------------
        (
            lesson_id, "dien_khuyet",
            "Câu 11: Điền mạo từ bất định thích hợp: 'Ist das ___ Brille? – Ja, das ist die Brille von Anna.'",
            None, "eine",
            "`die Brille` là giống cái nên mạo từ bất định là `eine` (vế sau xác định chủ sở hữu `von Anna` nên dùng `die Brille`).", 10, None
        ),
        (
            lesson_id, "dien_khuyet",
            "Câu 12: Điền mạo từ bất định thích hợp: 'Ist das ___ Kuli? – Ja, das ist der Kuli von Marc.'",
            None, "ein",
            "`der Kuli` là giống đực nên mạo từ bất định là `ein` (vế sau xác định chủ sở hữu `von Marc` nên dùng `der Kuli`).", 10, None
        ),
        (
            lesson_id, "dien_khuyet",
            "Câu 13: Điền mạo từ bất định thích hợp: 'Das ist kein Tisch, das ist ___ Stuhl.'",
            None, "ein",
            "`der Stuhl` là giống đực nên mạo từ bất định dùng `ein` (`ein Stuhl`).", 10, None
        ),
        (
            lesson_id, "dien_khuyet",
            "Câu 14: Điền mạo từ phủ định thích hợp: 'Ist das eine Landkarte? – Nein, das ist ___ Landkarte.'",
            None, "keine",
            "`die Landkarte` là giống cái nên mạo từ phủ định ở Nominativ là `keine`.", 10, None
        ),
        (
            lesson_id, "dien_khuyet",
            "Câu 15: Điền dạng chia của động từ 'verstehen': 'Das ___ ich nicht. Können Sie das bitte wiederholen?'",
            None, "verstehe",
            "Chủ ngữ là `ich` nên động từ chia là `verstehe`.", 15, None
        ),
        (
            lesson_id, "dien_khuyet",
            "Câu 16: Điền động từ thích hợp: 'Können Sie das Wort bitte ___? – H - E - F - T.'",
            None, "buchstabieren",
            "Khi đánh vần từng chữ cái, ta dùng động từ `buchstabieren` ở dạng nguyên mẫu cuối câu.", 15, None
        ),
        (
            lesson_id, "dien_khuyet",
            "Câu 17: Điền động từ thích hợp: 'Können Sie das Wort bitte ___?' (viết lên bảng)",
            None, "anschreiben",
            "Động từ `anschreiben` bản thân đã mang nghĩa 'viết lên bảng' và đứng ở cuối câu ở dạng nguyên mẫu sau `Können Sie...`.", 15, None
        ),
        (
            lesson_id, "dien_khuyet",
            "Câu 18: Điền dạng số nhiều của 'der Stuhl': 'Im Kursraum gibt es einen Tisch und vier ___.'",
            None, "Stühle",
            "Số nhiều của `der Stuhl` là `die Stühle` (biến âm `u` → `ü` và thêm `-e`).", 15,
            json.dumps({"strict_umlaut": True}, ensure_ascii=False)
        ),
        (
            lesson_id, "dien_khuyet",
            "Câu 19: Điền dạng số nhiều của 'das Buch': 'Auf dem Tisch liegen viele ___.'",
            None, "Bücher",
            "Số nhiều của `das Buch` là `die Bücher` (biến âm `u` → `ü` và thêm `-er`).", 15,
            json.dumps({"strict_umlaut": True}, ensure_ascii=False)
        ),
        (
            lesson_id, "dien_khuyet",
            "Câu 20 [Điền động từ lớp học]: Điền động từ thích hợp (giải thích): 'Das verstehe ich nicht. Können Sie das bitte ___?'",
            None, "erklären",
            "Động từ `erklären` (giải thích) đứng ở cuối câu ở dạng nguyên mẫu sau động từ khuyết thiếu `Können`.", 20,
            json.dumps({"strict_umlaut": True}, ensure_ascii=False)
        ),

        # ---------------------------------------------------------------------
        # DẠNG 3: DỊCH 2 CHIỀU VIỆT ⇄ ĐỨC (dich) - ĐÚNG 8 CÂU (Câu 21 -> 28)
        # ---------------------------------------------------------------------
        (
            lesson_id, "dich",
            "Câu 21 [Dịch Đức → Việt]: Hãy dịch câu giao tiếp sau sang tiếng Việt: 'Wie heißt das auf Deutsch?'",
            None, "Cái này tiếng Đức gọi là gì?",
            "`Wie heißt das auf Deutsch?` = Cái này tiếng Đức gọi là gì? (hoặc Cái này trong tiếng Đức là gì?).", 15, None
        ),
        (
            lesson_id, "dich",
            "Câu 22 [Dịch Đức → Việt]: Hãy dịch câu giao tiếp sau sang tiếng Việt: 'Das verstehe ich nicht. Können Sie das bitte wiederholen?'",
            None, "Tôi không hiểu điều đó. Ngài có thể vui lòng nhắc lại được không?",
            "`Das verstehe ich nicht.` = Tôi không hiểu điều đó; `Können Sie das bitte wiederholen?` = Ngài có thể vui lòng nhắc lại được không?", 20, None
        ),
        (
            lesson_id, "dich",
            "Câu 23 [Dịch Đức → Việt]: Hãy dịch câu sau sang tiếng Việt: 'Das ist kein Heft, das ist ein Wörterbuch.'",
            None, "Đó không phải là quyển vở, đó là một cuốn từ điển.",
            "`kein Heft` = không phải là quyển vở; `ein Wörterbuch` = một cuốn từ điển.", 15, None
        ),
        (
            lesson_id, "dich",
            "Câu 24 [Dịch Đức → Việt]: Hãy dịch câu sau sang tiếng Việt: 'Ist das ein Handy? – Ja, das ist das Handy von David.'",
            None, "Đây có phải là điện thoại không? – Vâng, đó là điện thoại của David.",
            "`Ist das ein Handy?` = Đây có phải là điện thoại không?; `das Handy von David` = điện thoại của David.", 15, None
        ),
        (
            lesson_id, "dich",
            "Câu 25 [Dịch Việt → Đức]: Dịch câu lịch sự khi nghe không rõ sang tiếng Đức: 'Xin lỗi, Ngài nói sao cơ ạ?'",
            None, "Entschuldigung, wie bitte?",
            "`Entschuldigung, wie bitte?` (hoặc `Entschuldigen Sie, wie bitte?`) là câu hỏi lịch sự khi chưa nghe rõ lời đối phương.", 15,
            json.dumps({
                "silent_accepted_answers": [
                    "Entschuldigen Sie, wie bitte?",
                    "Wie bitte?",
                    "Verzeihung, wie bitte?",
                    "Entschuldigung, was haben Sie gesagt?",
                    "Verzeihung, was haben Sie gesagt?"
                ]
            }, ensure_ascii=False)
        ),
        (
            lesson_id, "dich",
            "Câu 26 [Dịch Việt → Đức]: Dịch câu sau sang tiếng Đức: 'Ngài có thể vui lòng đánh vần từ đó được không?'",
            None, "Können Sie das Wort bitte buchstabieren? / Können Sie das bitte buchstabieren?",
            "Cấu trúc nhờ vả lịch sự ngôi `Sie`: `Können Sie das Wort bitte buchstabieren?` (hoặc `Können Sie das bitte buchstabieren?`).", 20,
            json.dumps({
                "silent_accepted_answers": [
                    "Können Sie bitte das Wort buchstabieren?",
                    "Können Sie bitte das buchstabieren?",
                    "Können Sie das Wort buchstabieren, bitte?",
                    "Können Sie das buchstabieren, bitte?",
                    "Könnten Sie das Wort bitte buchstabieren?",
                    "Könnten Sie das bitte buchstabieren?",
                    "Könnten Sie bitte das Wort buchstabieren?",
                    "Könnten Sie bitte das buchstabieren?",
                    "Könnten Sie das Wort buchstabieren, bitte?",
                    "Könnten Sie das buchstabieren, bitte?"
                ]
            }, ensure_ascii=False)
        ),
        (
            lesson_id, "dich",
            "Câu 27 [Dịch Việt → Đức]: Dịch câu sau sang tiếng Đức: 'Ngài có thể vui lòng viết từ đó lên bảng được không?'",
            None, "Können Sie das Wort bitte anschreiben? / Können Sie das bitte an die Tafel schreiben?",
            "`anschreiben` (hoặc `an die Tafel schreiben`) = viết lên bảng. Câu hỏi lịch sự ngôi `Sie`: `Können Sie das Wort bitte anschreiben?`.", 20,
            json.dumps({
                "accepted_answers": [
                    "Können Sie das Wort bitte an die Tafel schreiben?"
                ],
                "silent_accepted_answers": [
                    "Können Sie das bitte anschreiben?",
                    "Können Sie bitte das Wort anschreiben?",
                    "Können Sie bitte das anschreiben?",
                    "Können Sie das Wort anschreiben, bitte?",
                    "Können Sie das anschreiben, bitte?",
                    "Können Sie das Wort bitte an die Tafel schreiben?",
                    "Können Sie bitte das Wort an die Tafel schreiben?",
                    "Können Sie bitte das an die Tafel schreiben?",
                    "Können Sie das Wort an die Tafel schreiben, bitte?",
                    "Können Sie das an die Tafel schreiben, bitte?",
                    "Könnten Sie das Wort bitte anschreiben?",
                    "Könnten Sie das bitte anschreiben?",
                    "Könnten Sie bitte das Wort anschreiben?",
                    "Könnten Sie bitte das anschreiben?",
                    "Könnten Sie das Wort anschreiben, bitte?",
                    "Könnten Sie das anschreiben, bitte?",
                    "Könnten Sie das Wort bitte an die Tafel schreiben?",
                    "Könnten Sie das bitte an die Tafel schreiben?",
                    "Könnten Sie bitte das Wort an die Tafel schreiben?",
                    "Könnten Sie bitte das an die Tafel schreiben?",
                    "Könnten Sie das Wort an die Tafel schreiben, bitte?",
                    "Könnten Sie das an die Tafel schreiben, bitte?"
                ]
            }, ensure_ascii=False)
        ),
        (
            lesson_id, "dich",
            "Câu 28 [Dịch Việt → Đức]: Dịch câu sau sang tiếng Đức: 'Không, đó không phải là kính mắt. Đó là một tấm bản đồ.'",
            None, "Nein, das ist keine Brille. Das ist eine Landkarte.",
            "`keine Brille` (phủ định giống cái `die`) và `eine Landkarte` (mạo từ bất định giống cái `die`).", 20,
            json.dumps({
                "silent_accepted_answers": [
                    "Nein, das ist keine Brille, das ist eine Landkarte.",
                    "Nein, das ist keine Brille, sondern eine Landkarte.",
                    "Nein, es ist keine Brille. Es ist eine Landkarte.",
                    "Nein, das ist keine Brille. Es ist eine Landkarte.",
                    "Nein, es ist keine Brille. Das ist eine Landkarte.",
                    "Nein, es ist keine Brille, sondern eine Landkarte.",
                    "Nein, das ist keine Brille. Das ist eine Karte.",
                    "Nein, das ist keine Brille, das ist eine Karte.",
                    "Nein, das ist keine Brille, sondern eine Karte.",
                    "Nein, es ist keine Brille. Es ist eine Karte.",
                    "Nein, das ist keine Brille. Es ist eine Karte."
                ]
            }, ensure_ascii=False)
        ),

        # ---------------------------------------------------------------------
        # DẠNG 4: LUYỆN NGHE (nghe) - ĐÚNG 6 CÂU (Câu 29 -> 34)
        # ---------------------------------------------------------------------
        (
            lesson_id, "nghe",
            "Câu 29 [Luyện Nghe]: Nghe câu sau và điền cụm từ nghe được: 'Das ist ___ von Anna.'",
            None, "der Kuli",
            "Âm thanh phát: `Das ist der Kuli von Anna.` (Đó là bút bi của Anna.) → Cụm từ cần điền là `der Kuli`.", 15,
            json.dumps({"audio_text": "Das ist der Kuli von Anna.", "translation": "Đó là bút bi của Anna."}, ensure_ascii=False)
        ),
        (
            lesson_id, "nghe",
            "Câu 30 [Luyện Nghe]: Nghe câu phủ định và điền cụm mạo từ + danh từ: 'Nein, das ist ___. Das ist ein Füller.'",
            None, "kein Kuli",
            "Âm thanh phát: `Nein, das ist kein Kuli. Das ist ein Füller.` (Không, đó không phải là bút bi. Đó là một cây bút mực.) → Cần điền `kein Kuli`.", 15,
            json.dumps({"audio_text": "Nein, das ist kein Kuli. Das ist ein Füller.", "translation": "Không, đó không phải là bút bi. Đó là một cây bút mực."}, ensure_ascii=False)
        ),
        (
            lesson_id, "nghe",
            "Câu 31 [Luyện Nghe]: Nghe câu hỏi lớp học và chép lại hoàn chỉnh bằng tiếng Đức:",
            None, "Wie heißt das auf Deutsch?",
            "Âm thanh phát câu hỏi: `Wie heißt das auf Deutsch?` (Cái này tiếng Đức gọi là gì?)", 20,
            json.dumps({"audio_text": "Wie heißt das auf Deutsch?", "translation": "Cái này tiếng Đức gọi là gì?"}, ensure_ascii=False)
        ),
        (
            lesson_id, "nghe",
            "Câu 32 [Luyện Nghe]: Nghe câu nhờ vả và điền động từ ở cuối câu: 'Können Sie das bitte ___?'",
            None, "wiederholen",
            "Âm thanh phát: `Können Sie das bitte wiederholen?` (Ngài có thể vui lòng nhắc lại được không?) → Động từ là `wiederholen`.", 15,
            json.dumps({
                "audio_text": "Können Sie das bitte wiederholen?",
                "translation": "Ngài có thể vui lòng nhắc lại được không?",
                "silent_accepted_answers": ["bitte wiederholen"]
            }, ensure_ascii=False)
        ),
        (
            lesson_id, "nghe",
            "Câu 33 [Luyện Nghe số nhiều]: Nghe câu miêu tả phòng học và điền 2 danh từ số nhiều: 'Im Kursraum gibt es viele ___ und ___.'",
            None, "Tische, Stühle",
            "Âm thanh phát: `Im Kursraum gibt es viele Tische und Stühle.` (Trong phòng học có nhiều bàn và ghế.) → Điền đúng thứ tự nghe được: `Tische, Stühle`.", 20,
            json.dumps({
                "audio_text": "Im Kursraum gibt es viele Tische und Stühle.",
                "translation": "Trong phòng học có nhiều bàn và ghế.",
                "multi_slot_hint_type": "plural_pair",
                "strict_umlaut": True
            }, ensure_ascii=False)
        ),
        (
            lesson_id, "nghe",
            "Câu 34 [Luyện Nghe sở hữu]: Nghe câu sau và điền cụm từ: 'Das ist ___ von Frau Schiller.'",
            None, "das Wörterbuch",
            "Âm thanh phát: `Das ist das Wörterbuch von Frau Schiller.` (Đó là cuốn từ điển của cô Schiller.) → Điền `das Wörterbuch`.", 15,
            json.dumps({
                "audio_text": "Das ist das Wörterbuch von Frau Schiller.",
                "translation": "Đó là cuốn từ điển của cô Schiller.",
                "strict_umlaut": True
            }, ensure_ascii=False)
        ),

        # ---------------------------------------------------------------------
        # DẠNG 5: SẮP XẾP TỪ THÀNH CÂU (sap_xep) - ĐÚNG 5 CÂU (Câu 35 -> 39)
        # ---------------------------------------------------------------------
        (
            lesson_id, "sap_xep",
            "Câu 35 [Sắp xếp từ thành câu]: Sắp xếp các từ sau thành câu có nghĩa 'Trong lớp học tiếng Đức chúng tôi có một bảng đen và một bảng trắng.': [eine Tafel / haben / Im Deutschkurs / wir / und / ein Whiteboard / .]",
            None, "Im Deutschkurs haben wir eine Tafel und ein Whiteboard.",
            "Trạng ngữ nơi chốn `Im Deutschkurs` đứng đầu câu → động từ `haben` đứng vị trí số 2 → chủ ngữ `wir` đứng ngay sau động từ.", 20,
            json.dumps({
                "audio_text": "Im Deutschkurs haben wir eine Tafel und ein Whiteboard.",
                "translation": "Trong lớp học tiếng Đức chúng tôi có một bảng đen và một bảng trắng.",
                "accepted_answers": [
                    "Wir haben im Deutschkurs eine Tafel und ein Whiteboard."
                ],
                "silent_accepted_answers": [
                    "Im Deutschkurs haben wir ein Whiteboard und eine Tafel.",
                    "Wir haben im Deutschkurs ein Whiteboard und eine Tafel."
                ]
            }, ensure_ascii=False)
        ),
        (
            lesson_id, "sap_xep",
            "Câu 36 [Sắp xếp từ thành câu]: Sắp xếp câu giao tiếp: 'Tôi không hiểu điều đó. Ngài nhắc lại được không?': [verstehe / Das / ich / nicht / . / bitte / Können / wiederholen / das / Sie / ?]",
            None, "Das verstehe ich nicht. Können Sie das bitte wiederholen?",
            "Mệnh đề 1: `Das verstehe ich nicht.` Mệnh đề 2: Động từ khuyết thiếu `Können` đảo lên đầu câu hỏi Ja/Nein: `Können Sie das bitte wiederholen?`", 20,
            json.dumps({
                "audio_text": "Das verstehe ich nicht. Können Sie das bitte wiederholen?",
                "translation": "Tôi không hiểu điều đó. Ngài có thể vui lòng nhắc lại được không?",
                "silent_accepted_answers": [
                    "Das verstehe ich nicht. Können Sie bitte das wiederholen?",
                    "Das verstehe ich nicht. Können Sie das wiederholen, bitte?"
                ]
            }, ensure_ascii=False)
        ),
        (
            lesson_id, "sap_xep",
            "Câu 37 [Sắp xếp từ thành câu]: Sắp xếp câu nhờ giáo viên đánh vần từ vựng: [Sie / buchstabieren / bitte / Können / das / ?]",
            None, "Können Sie das bitte buchstabieren?",
            "Câu hỏi lịch sự dùng động từ khuyết thiếu `können`: `Können` đứng vị trí 1, chủ ngữ `Sie` vị trí 2, `bitte` ở giữa, động từ `buchstabieren` nguyên thể ở cuối.", 20,
            json.dumps({
                "audio_text": "Können Sie das bitte buchstabieren?",
                "translation": "Ngài có thể vui lòng đánh vần từ đó được không?",
                "silent_accepted_answers": [
                    "Können Sie bitte das buchstabieren?",
                    "Können Sie das buchstabieren, bitte?"
                ]
            }, ensure_ascii=False)
        ),
        (
            lesson_id, "sap_xep",
            "Câu 38 [Sắp xếp từ thành câu]: Sắp xếp các từ sau thành câu có nghĩa 'Không, đó không phải là kính mắt. Đó là một tấm bản đồ.': [keine / Brille / Nein, / das / ist / . / eine / Das / Landkarte / ist / .]",
            None, "Nein, das ist keine Brille. Das ist eine Landkarte.",
            "`Nein, das ist keine Brille` (`die Brille` dùng `keine`). `Das ist eine Landkarte` (`die Landkarte` dùng `eine`).", 20,
            json.dumps({
                "audio_text": "Nein, das ist keine Brille. Das ist eine Landkarte.",
                "translation": "Không, đó không phải là kính mắt. Đó là một tấm bản đồ."
            }, ensure_ascii=False)
        ),
        (
            lesson_id, "sap_xep",
            "Câu 39 [Sắp xếp từ thành câu]: Sắp xếp các từ sau thành câu có nghĩa 'Vâng, đó là chiếc túi xách của Anna.': [Ja, / ist / von / die Tasche / das / Anna / .]",
            None, "Ja, das ist die Tasche von Anna.",
            "`die Tasche` mang giống cái (`die`); khi có cụm sở hữu `von Anna` ta dùng mạo từ xác định `die`: `Ja, das ist die Tasche von Anna.`", 20,
            json.dumps({
                "audio_text": "Ja, das ist die Tasche von Anna.",
                "translation": "Vâng, đó là chiếc túi xách của Anna."
            }, ensure_ascii=False)
        ),

        # ---------------------------------------------------------------------
        # DẠNG 6: ĐỌC HIỂU TÌNH HUỐNG LỚP HỌC (doc) - ĐÚNG 4 CÂU (Câu 40 -> 43)
        # ---------------------------------------------------------------------
        (
            lesson_id, "doc",
            "Câu 40 [Đọc hiểu 1]: Dựa vào đoạn hội thoại lớp học, cây bút bi (Kuli) là của ai?",
            json.dumps([
                "Của bạn Anna",
                "Của cô giáo Schiller",
                "Của bạn Marc",
                "Của bạn David"
            ], ensure_ascii=False),
            "Của bạn Anna",
            "Cô giáo Schiller xác nhận: `Sehr gut! Das ist der Kuli von Anna.`", 20,
            json.dumps({"passage": passage_doc}, ensure_ascii=False)
        ),
        (
            lesson_id, "doc",
            "Câu 41 [Đọc hiểu 2]: Đồ vật mà cô giáo chỉ vào khi hỏi Anna thực chất là gì?",
            json.dumps([
                "Một quyển từ điển",
                "Một quyển vở",
                "Một chiếc kính mắt",
                "Một tờ giấy"
            ], ensure_ascii=False),
            "Một quyển từ điển",
            "Anna trả lời: `Nein, Frau Schiller, das ist kein Heft. Das ist ein Wörterbuch.`", 20,
            json.dumps({"passage": passage_doc}, ensure_ascii=False)
        ),
        (
            lesson_id, "doc",
            "Câu 42 [Đọc hiểu 3]: Bạn David đã nhờ cô giáo làm điều gì khi không hiểu từ mới?",
            json.dumps([
                "Viết từ đó lên bảng",
                "Nói lại thật nhanh",
                "Cho bạn ấy mượn từ điển",
                "Đọc dịch sang tiếng Anh"
            ], ensure_ascii=False),
            "Viết từ đó lên bảng",
            "David nói: `Das verstehe ich nicht. Können Sie das bitte anschreiben?`", 20,
            json.dumps({"passage": passage_doc}, ensure_ascii=False)
        ),
        (
            lesson_id, "doc",
            "Câu 43 [Đọc hiểu 4]: Theo câu cuối của cô Schiller, trong phòng học còn có những đồ vật gì nữa?",
            json.dumps([
                "Một tấm bản đồ và ba cái ghế",
                "Một chiếc điện thoại và hai quyển vở",
                "Bốn chiếc cốc và một cái bánh mì",
                "Không có thêm đồ vật nào"
            ], ensure_ascii=False),
            "Một tấm bản đồ và ba cái ghế",
            "Cô giáo Schiller nói: `Im Kursraum haben wir auch eine Landkarte und drei Stühle.`", 20,
            json.dumps({"passage": passage_doc}, ensure_ascii=False)
        ),

        # ---------------------------------------------------------------------
        # DẠNG 7: VIẾT CÂU & SỐ NHIỀU (viet) - ĐÚNG 7 CÂU (Câu 44 -> 50)
        # ---------------------------------------------------------------------
        (
            lesson_id, "viet",
            "Câu 44 [Viết câu giao tiếp lớp học]: Hãy viết câu hỏi bằng tiếng Đức: 'Cái này trong tiếng Đức là gì?' (dùng 'Was ist ...')",
            None, "Was ist das auf Deutsch?",
            "Mẫu câu hỏi nghĩa từ vựng tiếng Đức: `Was ist das auf Deutsch?` (tương đương `Wie heißt das auf Deutsch?`).", 25,
            json.dumps({
                "silent_accepted_answers": ["Wie heißt das auf Deutsch?"]
            }, ensure_ascii=False)
        ),
        (
            lesson_id, "viet",
            "Câu 45 [Viết câu khung Satzklammer]: Hãy viết câu nhờ vả lịch sự bằng tiếng Đức: 'Ngài có thể vui lòng nhắc lại chậm một chút được không?' (gợi ý: chậm = langsam)",
            None, "Können Sie das bitte langsam wiederholen?",
            "Khung câu hỏi với động từ khuyết thiếu `Können`: `Können` (vị trí 1) + `Sie` + `das bitte langsam` + `wiederholen` (nguyên mẫu ở cuối câu).", 25,
            json.dumps({
                "accepted_answers": [
                    "Können Sie das bitte langsamer wiederholen?"
                ],
                "silent_accepted_answers": [
                    "Können Sie bitte das langsam wiederholen?",
                    "Können Sie das langsam wiederholen, bitte?",
                    "Können Sie das bitte etwas langsamer wiederholen?",
                    "Können Sie bitte etwas langsamer wiederholen?",
                    "Können Sie das bitte langsamer wiederholen?",
                    "Könnten Sie das bitte langsam wiederholen?",
                    "Könnten Sie bitte das langsam wiederholen?",
                    "Könnten Sie das langsam wiederholen, bitte?",
                    "Könnten Sie das bitte etwas langsamer wiederholen?"
                ]
            }, ensure_ascii=False)
        ),
        (
            lesson_id, "viet",
            "Câu 46 [Chuyển đổi số nhiều]: Hãy viết dạng số nhiều (kèm mạo từ 'die') của danh từ 'das Wörterbuch':",
            None, "die Wörterbücher",
            "`das Wörterbuch` chuyển sang số nhiều theo từ gốc `das Buch` → `die Wörterbücher` (biến âm `u` → `ü` và thêm `-er`).", 25,
            json.dumps({"strict_umlaut": True}, ensure_ascii=False)
        ),
        (
            lesson_id, "viet",
            "Câu 47 [Chuyển đổi số nhiều]: Hãy viết dạng số nhiều (kèm mạo từ 'die') của danh từ 'die Tafel':",
            None, "die Tafeln",
            "`die Tafel` kết thúc bằng đuôi `-el` (giống cái) nên khi chuyển sang số nhiều thêm đuôi `-n`: `die Tafeln`.", 25, None
        ),
        (
            lesson_id, "viet",
            "Câu 48 [Mạo từ Xác Định & Sở Hữu (Random)]: Hoàn thành câu xác nhận đồ vật của Marc: \"Ist das ___ Füller?\" → \"Ja, das ist ___ Füller von Marc.\" (Điền 2 mạo từ: chỗ 1 là mạo từ bất định, chỗ 2 là mạo từ xác định):",
            None, "ein, der",
            "`Füller` mang giống `der` → Mạo từ bất định là `ein`, và khi có cụm sở hữu `von` + Tên riêng ta dùng mạo từ xác định `der` (`der Füller von Marc`).", 25,
            json.dumps({"dynamic_possessive_article": True, "multi_slot_hint_type": "article_pair"}, ensure_ascii=False)
        ),
        (
            lesson_id, "viet",
            "Câu 49 [Số Nhiều Danh Từ (Random)]: Hãy viết dạng số nhiều (kèm mạo từ 'die') của danh từ 'das Handy':",
            None, "die Handys",
            "`das Handy` là từ mượn nên khi chuyển sang số nhiều thêm đuôi `-s`: `die Handys`.", 25,
            json.dumps({"dynamic_plural_quiz": True}, ensure_ascii=False)
        ),
        (
            lesson_id, "viet",
            "Câu 50 [Mạo từ & Phủ định (Random)]: Hoàn thành câu trả lời phủ định: \"Ist das ein Becher?\" → \"Nein, das ist ___ Becher. Das ist ___ Heft.\" (Điền 2 mạo từ: chỗ 1 là mạo từ phủ định, chỗ 2 là mạo từ bất định):",
            None, "kein, ein",
            "`Becher` mang giống `der` nên phủ định dùng `kein`; `Heft` mang giống `das` nên dùng mạo từ bất định `ein`.", 30,
            json.dumps({"dynamic_article_quiz": True, "multi_slot_hint_type": "article_pair"}, ensure_ascii=False)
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
    print("✅ Đã khởi tạo thành công Bài 2: 'Sprache im Kurs - Động Từ và Giống (der, die, das & Mạo Từ)' với đầy đủ 6 Học phần Lý thuyết (Không link YouTube) + 36 Từ vựng + ĐÚNG 50 Bài tập (10+10+8+6+5+4+7) có Random Đổi đề!")

if __name__ == "__main__":
    seed_lesson_2()
