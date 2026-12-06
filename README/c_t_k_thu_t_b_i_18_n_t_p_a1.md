# ĐẶC TẢ KỸ THUẬT VÀ NỘI DUNG: BÀI 18 — "ÔN TẬP A1" (§12)

## Modalverben (`dürfen`, `nicht dürfen` & `müssen`) · Imperativ (`du`, `ihr`, `Sie`)

### 150 bài tập · 18 dạng · QA Zero-Bug

**Gửi Antigravity IDE,**
Đây là tài liệu đặc tả **duy nhất và đầy đủ** để xây dựng **Bài 18** (lý thuyết, từ vựng, 150 bài tập cố định, bộ sinh đề ngẫu nhiên không giới hạn và kiểm thử tự động QA Zero-Bug) cho hệ thống **DeutschMeister**. **Hãy đọc kỹ từng mục và tuân thủ tuyệt đối.** Toàn bộ lý thuyết, ví dụ, từ vựng, 150 câu hỏi, đáp án, bản dịch tiếng Việt và giải thích chi tiết đã được soạn sẵn trong tài liệu này — Antigravity IDE **không tự chế lại nội dung cố định**, không tự bỏ câu, không rút gọn lý thuyết, chỉ thực thi phần code, tích hợp UI, bộ sinh ngẫu nhiên theo Phần 4 và chạy kiểm thử Phần 5.

## CHỈ THỊ TỐI CAO (ĐỌC TRƯỚC KHI LÀM BẤT CỨ ĐIỀU GÌ)

### 0.1. Cô lập dữ liệu — TUYỆT ĐỐI KHÔNG ĐỘNG VÀO BÀI CŨ

1. **Không sửa, không xóa, không ghi đè** bất kỳ bài học nào đã có trên web (toàn bộ các bài từ Bài 1 đến Bài 17: nội dung lý thuyết, 150 câu hỏi, từ vựng, động từ, sơ đồ SVG cũ, tiến độ người dùng, EXP, huy hiệu, bộ lọc, câu hỏi Đấu trường cũ).
2. Chỉ **tạo mới** các file của Bài 18 và **chỉ thêm dòng (additive)** vào `verbs_db.js`, `lexikon_db.js`, `arena_generator.py` (hoặc file tương đương trong repo). **Cấm xóa dòng, cấm sửa khóa cũ.**
3. Nếu phải cập nhật router / registry để đăng ký thêm 4 dạng bài mới (`phan_loai_modal_ngu_canh`, `chuyen_doi_imperativ`, `nhin_bien_bao_chon_cau`, `viet_lai_cau_modal_imperativ`), phải đảm bảo các component dạng bài cũ không bị thay đổi hành vi.

### 0.2. Chốt số thứ tự bài và tên file trước khi code

1. Liệt kê toàn bộ các bài hiện có trong DB/seed và kiểm tra `lesson_order` lớn nhất (hiện tại sau Bài 17: *Komparativ & Superlativ, dies-/welch- & Adjektive im Akkusativ*).
2. Nếu đã có bài mang số 18 với nội dung **khác** → **DỪNG, không ghi đè**, báo người dùng quyết định.
3. Nếu chưa có → tạo **Bài 18** với `lesson_order` = **số kế tiếp sau bài cuối cùng hiện có**.
   * File seed bài học: `lessons/a1/seed_a1_b18.py`
   * File sơ đồ SVG tương tác: `static/js/on_tap_a1_b18_svg.js` (6 sơ đồ `V1–V6`)
   * File kiểm thử QA: `verify_lesson18_qa.py`
4. **Tiêu đề hiển thị:**
   * Huy hiệu đầu trang: `ÔN TẬP A1 · DÜRFEN · NICHT DÜRFEN · MÜSSEN · IMPERATIV (BÀI 18)`
   * Tiêu đề chính: **`Bài 18: Ôn tập A1 — Modalverben (dürfen, nicht dürfen & müssen) & Imperativ`**
   * 4 pill chủ điểm: `✅ dürfen (Cho phép)` · `🚫 nicht dürfen (Cấm)` · `⚡ müssen (Bắt buộc)` · `📢 Imperativ (Mệnh lệnh)`
   * Tiêu đề ở danh mục bên trái phải **tự xuống dòng gọn gàng**, không bị huy hiệu `Đã xong` hoặc `150 câu` che khuất trên cả mobile (`360px`) và desktop (`1280px`).

### 0.3. Quy tắc bắt buộc chống lặp lại lỗi cũ (QA Zero-Bug)

1. **Không chèn link hay iframe YouTube** vào web.
2. **Không bao giờ thiếu hoặc sai bản dịch tiếng Việt:** mọi câu tiếng Đức ở lý thuyết, bảng ví dụ, thẻ từ vựng, thẻ động từ, đoạn văn, hội thoại và 150 bài tập đều phải có bản dịch tiếng Việt khớp 100% ngữ cảnh và đáp án.
3. **Voice `de-DE` chuẩn và sạch 100%:**
   * Mọi nút 🔊 có `speak_text` là chuỗi tiếng Đức sạch, hoàn chỉnh.
   * **Cấm** đưa vào `speak_text`: `___`, `[1]`, `[2]`, `→`, `↔`, `/`, `:`, emoji, chữ tiếng Việt có dấu, hoặc ký hiệu ghi chú như `(du)`, `(ihr)`, `(Sie)`.
   * Với câu điền khuyết / chọn đáp án, sau khi người học trả lời xong, nút `Nghe câu tiếng Đức chuẩn` phải đọc **câu tiếng Đức hoàn chỉnh đã điền đáp án đúng**.
   * Các số trong câu đọc (ví dụ `Linie 3`, `18 Jahre`, `22 Uhr`) phải được chuyển thành chữ Đức trong `speak_text` (`Linie drei`, `achtzehn Jahre`, `zweiundzwanzig Uhr`).
4. **Ví dụ khớp 100% với thẻ từ vựng / động từ:**
   * Thẻ danh từ: câu ví dụ bắt buộc chứa chính danh từ đó (số ít hoặc số nhiều chuẩn).
   * Thẻ động từ: câu ví dụ bắt buộc chứa một dạng chia chuẩn (Präsens hoặc Imperativ) của chính động từ đó.
5. **Giải thích khớp tuyệt đối với đáp án:** mỗi phần `Giải thích` luôn chứa đúng chuỗi đáp án đã chuẩn hóa và nêu rõ quy tắc ngữ pháp.
6. **Chip bộ lọc & nhãn tab bài tập tính động:** 18 chip bộ lọc sắp tăng dần theo STT trong Bảng 3.1; nhãn tab tự tính là **`Đủ 18 Dạng`** (không hardcode).
7. **Bắt buộc chạy `verify_lesson18_qa.py`** và dán đầy đủ báo cáo Phần 5.2 trước khi báo hoàn thành.

### 0.4. Chuẩn hóa nội dung bảng giảng §12 (hiển thị ô ghi chú rõ ràng trong Lý thuyết)

| \# | Ghi chép trên bảng giảng | Chuẩn tiếng Đức đúng dùng trên web | Ghi chú giải thích hiển thị cho người học |
| :-: | :--- | :--- | :--- |
| 1 | *„Markus freut sich, er darf Computer spielen.“* | Giữ nguyên hoặc tách 2 câu: *„Markus freut sich. Er darf Computer spielen.“* | Lưu ý `er darf` là sự cho phép (được phép chơi máy tính). |
| 2 | Câu 5 Imperativ: *„___ mit dem Hund spazieren.“* (chấm cuối câu `.`) | **„Geht mit dem Hund spazieren!“** | Câu mệnh lệnh (Imperativ) chuẩn dùng dấu chấm than `!` ở cuối câu (hoặc dấu `.` nếu chỉ là lời khuyên nhẹ nhàng). |
| 3 | Phân biệt `nicht dürfen` vs `nicht müssen` | Làm rõ trong Học phần 2: **`nicht dürfen` = cấm / không được phép** ↔ **`nicht müssen` = không cần phải** | Lỗi kinh điển của người học tiếng Đức là dịch *"không được phép"* thành `nicht müssen`. |
| 4 | Imperativ ngôi `du` với `waschen` / `fahren` / `schlafen` | Làm rõ: **KHÔNG giữ Umlaut `ä`** ở Imperativ ngôi `du` (`du wäschst → Wasch!`, `du fährst → Fahr!`), nhưng **GIỮ đổi nguyên âm `e → i/ie`** (`du gibst → Gib!`, `du nimmst → Nimm!`, `du liest → Lies!`). | Quy tắc vàng giúp chia đúng 100% Imperativ ngôi `du`. |

---

## PHẦN 1: DỮ LIỆU TỪ VỰNG (`verbs_db.js`, `lexikon_db.js`) — CHỈ THÊM, KHÔNG SỬA

> 🔒 Nếu một thẻ **đã tồn tại** ở Bài 1–17: **bỏ qua**, tuyệt đối không tạo thẻ trùng và không sửa thẻ cũ. Ghi số lượng thêm mới / bỏ qua vào báo cáo QA mục 5.2.

### 1.1. 20 thẻ động từ trọng tâm §12 (`verbs_db.js`)

Cột "Chia" liệt kê 6 ngôi theo thứ tự **ich / du / er·sie·es / wir / ihr / sie·Sie**.

| STT | Động từ | Nghĩa | Chia (6 ngôi) | Imperativ (`du / ihr / Sie`) | Ví dụ (🔊) | Dịch ví dụ |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | **dürfen** | được phép | darf / darfst / darf / dürfen / dürft / dürfen | *(không dùng)* | „Die Kinder dürfen im Garten spielen.“ | Bọn trẻ được phép chơi trong vườn. |
| 2 | **müssen** | phải, bắt buộc | muss / musst / muss / müssen / müsst / müssen | *(không dùng)* | „Ich bin krank und muss Medikamente einnehmen.“ | Tôi bị ốm và phải uống thuốc. |
| 3 | **einnehmen** | uống (thuốc) | nehme … ein / nimmst … ein / nimmt … ein / nehmen … ein / nehmt … ein / nehmen … ein | Nimm … ein! / Nehmt … ein! / Nehmen Sie … ein! | „Nehmen Sie die Tabletten nach dem Essen ein!“ | Ngài hãy uống thuốc sau bữa ăn nhé! |
| 4 | **rauchen** | hút thuốc | rauche / rauchst / raucht / rauchen / raucht / rauchen | Rauch! / Raucht! / Rauchen Sie! | „In der U-Bahn darf man nicht rauchen.“ | Trong tàu điện ngầm người ta không được phép hút thuốc. |
| 5 | **telefonieren** | gọi điện thoại | telefoniere / telefonierst / telefoniert / telefonieren / telefoniert / telefonieren | Telefonier! / Telefoniert! / Telefonieren Sie! | „Frau Meier, Sie dürfen hier nicht telefonieren.“ | Bà Meier, bà không được phép gọi điện ở đây. |
| 6 | **parken** | đỗ xe, đậu xe | parke / parkst / parkt / parken / parkt / parken | Park! / Parkt! / Parken Sie! | „Hier darf man nicht parken.“ | Ở đây người ta không được phép đỗ xe. |
| 7 | **fotografieren** | chụp ảnh | fotografiere / fotografierst / fotografiert / fotografieren / fotografiert / fotografieren | Fotografier! / Fotografiert! / Fotografieren Sie! | „Im Museum darf man oft nicht fotografieren.“ | Trong bảo tàng người ta thường không được phép chụp ảnh. |
| 8 | **aussteigen** | xuống xe / tàu | steige … aus / steigst … aus / steigt … aus / steigen … aus / steigt … aus / steigen … aus | Steig … aus! / Steigt … aus! / Steigen Sie … aus! | „Steigen Sie am Hauptbahnhof aus!“ | Ngài hãy xuống ở nhà ga trung tâm! |
| 9 | **einsteigen** | lên xe / tàu | steige … ein / steigst … ein / steigt … ein / steigen … ein / steigt … ein / steigen … ein | Steig … ein! / Steigt … ein! / Steigen Sie … ein! | „Steigt bitte schnell in den Bus ein!“ | Các bạn hãy nhanh chóng lên xe buýt đi! |
| 10 | **waschen** | rửa, giặt | wasche / wäschst / wäscht / waschen / wascht / waschen | Wasch! / Wascht! / Waschen Sie! | „Wascht euch die Hände vor dem Essen!“ | Các em hãy rửa tay trước khi ăn! |
| 11 | **geben** | đưa, cho | gebe / gibst / gibt / geben / gebt / geben | Gib! / Gebt! / Geben Sie! | „Gib mir bitte die Butter!“ | Làm ơn đưa cho tôi bơ với! |
| 12 | **spazieren gehen** | đi dạo | gehe … spazieren / gehst … spazieren / geht … spazieren / gehen … spazieren / geht … spazieren / gehen … spazieren | Geh … spazieren! / Geht … spazieren! / Gehen Sie … spazieren! | „Geht mit dem Hund spazieren!“ | Các bạn hãy dắt chó đi dạo đi! |
| 13 | **fragen** | hỏi | frage / fragst / fragt / fragen / fragt / fragen | Frag! / Fragt! / Fragen Sie! | „Fragen Sie den Lehrer!“ | Ngài hãy hỏi thầy giáo! |
| 14 | **helfen** | giúp đỡ | helfe / hilfst / hilft / helfen / helft / helfen | Hilf! / Helft! / Helfen Sie! | „Hilf mir bitte bei den Hausaufgaben!“ | Làm ơn giúp mình làm bài tập về nhà với! |
| 15 | **aufräumen** | dọn dẹp | räume … auf / räumst … auf / räumt … auf / räumen … auf / räumt … auf / räumen … auf | Räum … auf! / Räumt … auf! / Räumen Sie … auf! | „Räum bitte dein Zimmer auf!“ | Làm ơn dọn dẹp phòng của con đi! |
| 16 | **warten** | chờ đợi | warte / wartest / wartet / warten / wartet / warten | Warte! / Wartet! / Warten Sie! | „Warte bitte fünf Minuten auf mich!“ | Làm ơn đợi mình năm phút nhé! |
| 17 | **öffnen** | mở ra | öffne / öffnest / öffnet / öffnen / öffnet / öffnen | Öffne! / Öffnet! / Öffnen Sie! | „Öffne bitte das Fenster!“ | Làm ơn mở cửa sổ ra nhé! |
| 18 | **schließen** | đóng lại | schließe / schließt / schließt / schließen / schließt / schließen | Schließ! / Schließt! / Schließen Sie! | „Schließen Sie bitte die Tür!“ | Ngài làm ơn đóng cửa lại! |
| 19 | **bleiben** | ở lại | bleibe / bleibst / bleibt / bleiben / bleibt / bleiben | Bleib! / Bleibt! / Bleiben Sie! | „Du hast Fieber. Bleib heute im Bett!“ | Con bị sốt rồi. Hôm nay hãy ở trên giường nghỉ nhé! |
| 20 | **vergessen** | quên | vergesse / vergisst / vergisst / vergessen / vergesst / vergessen | Vergiss! / Vergesst! / Vergessen Sie! | „Vergiss deinen Regenschirm nicht!“ | Đừng quên chiếc ô của bạn nhé! |

### 1.2. 50 thẻ danh từ trọng tâm (`lexikon_db.js`) — 2 chủ đề × 25 thẻ

#### Chủ đề A: Nội quy, giao thông & nơi công cộng (25 thẻ)

| STT | Mạo từ + Danh từ | Số nhiều | Nghĩa | Ví dụ (🔊) | Dịch ví dụ |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 1 | **die U-Bahn** | die U-Bahnen | tàu điện ngầm | „Nehmt die U-Bahn Linie drei!“ | Các bạn hãy đi tàu điện ngầm tuyến số 3! |
| 2 | **die Linie** | die Linien | tuyến (xe buýt, tàu) | „Die Linie drei fährt zum Zentrum.“ | Tuyến số 3 chạy đến trung tâm. |
| 3 | **der Hauptbahnhof** | die Hauptbahnhöfe | nhà ga trung tâm | „Steigen Sie am Hauptbahnhof aus!“ | Ngài hãy xuống ở nhà ga trung tâm! |
| 4 | **das Verbot** | die Verbote | lệnh cấm | „Hier gilt ein Rauchverbot.“ | Ở đây áp dụng lệnh cấm hút thuốc. |
| 5 | **die Erlaubnis** | die Erlaubnisse | sự cho phép | „Hast du die Erlaubnis deiner Eltern?“ | Bạn có sự cho phép của bố mẹ không? |
| 6 | **die Regel** | die Regeln | quy tắc, nội quy | „Alle müssen diese Regel beachten.“ | Mọi người đều phải tuân thủ quy tắc này. |
| 7 | **das Schild** | die Schilder | biển báo | „Siehst du das Schild dort?“ | Bạn có thấy tấm biển báo ở kia không? |
| 8 | **der Parkplatz** | die Parkplätze | bãi đỗ xe | „Wir müssen einen Parkplatz suchen.“ | Chúng tôi phải tìm một bãi đỗ xe. |
| 9 | **der Ausweis** | die Ausweise | thẻ căn cước, giấy tờ tùy thân | „Zeigen Sie bitte Ihren Ausweis!“ | Ngài vui lòng xuất trình giấy tờ tùy thân! |
| 10 | **die Fahrkarte** | die Fahrkarten | vé tàu / xe | „Man muss eine Fahrkarte kaufen.“ | Người ta phải mua một chiếc vé tàu. |
| 11 | **der Führerschein** | die Führerscheine | bằng lái xe | „Ohne Führerschein darf man nicht Auto fahren.“ | Không có bằng lái xe người ta không được phép lái ô tô. |
| 12 | **die Bibliothek** | die Bibliotheken | thư viện | „In der Bibliothek darf man nicht laut sprechen.“ | Trong thư viện người ta không được phép nói to. |
| 13 | **das Krankenhaus** | die Krankenhäuser | bệnh viện | „Im Krankenhaus darf man nicht rauchen.“ | Trong bệnh viện người ta không được phép hút thuốc. |
| 14 | **das Kino** | die Kinos | rạp chiếu phim | „Dürft ihr heute ins Kino gehen?“ | Hôm nay các bạn có được phép đi rạp chiếu phim không? |
| 15 | **der Garten** | die Gärten | khu vườn | „Die Kinder dürfen im Garten spielen.“ | Bọn trẻ được phép chơi trong vườn. |
| 16 | **die Straße** | die Straßen | con đường | „Geh vorsichtig über die Straße!“ | Hãy đi qua đường cẩn thận nhé! |
| 17 | **die Ampel** | die Ampeln | đèn giao thông | „Bei Rot muss man an der Ampel warten.“ | Khi đèn đỏ người ta phải dừng chờ ở đèn giao thông. |
| 18 | **der Eingang** | die Eingänge | lối vào | „Wartet bitte am Eingang auf uns!“ | Các bạn làm ơn đợi chúng tôi ở lối vào nhé! |
| 19 | **der Ausgang** | die Ausgänge | lối ra | „Gehen Sie geradeaus zum Ausgang!“ | Ngài hãy đi thẳng đến lối ra! |
| 20 | **das Handy** | die Handys | điện thoại di động | „Im Unterricht darf man das Handy nicht benutzen.“ | Trong giờ học không được phép dùng điện thoại. |
| 21 | **die Kamera** | die Kameras | máy ảnh | „Vergiss deine Kamera nicht!“ | Đừng quên máy ảnh của bạn nhé! |
| 22 | **der Müll** | nur Sg. | rác thải | „Bring bitte den Müll raus!“ | Làm ơn mang rác ra ngoài đổ nhé! |
| 23 | **die Ruhe** | nur Sg. | sự yên tĩnh | „Bleib bitte ruhig!“ | Làm ơn hãy giữ bình tĩnh! |
| 24 | **die Hilfe** | nur Sg. | sự giúp đỡ | „Wir brauchen deine Hilfe.“ | Chúng tôi cần sự giúp đỡ của bạn. |
| 25 | **der Lehrer** | die Lehrer | thầy giáo | „Fragen Sie den Lehrer!“ | Ngài hãy hỏi thầy giáo! |

#### Chủ đề B: Sức khỏe, sinh hoạt gia đình & đồ dùng hằng ngày (25 thẻ)

| STT | Mạo từ + Danh từ | Số nhiều | Nghĩa | Ví dụ (🔊) | Dịch ví dụ |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 26 | **das Medikament** | die Medikamente | thuốc (y tế) | „Ich muss Medikamente einnehmen.“ | Tôi phải uống thuốc. |
| 27 | **die Tablette** | die Tabletten | viên thuốc | „Nimm diese Tablette mit Wasser ein!“ | Hãy uống viên thuốc này với nước! |
| 28 | **der Arzt** | die Ärzte | bác sĩ | „Du bist krank, geh zum Arzt!“ | Bạn bị ốm rồi, hãy đi khám bác sĩ đi! |
| 29 | **die Gesundheit** | nur Sg. | sức khỏe | „Achten Sie auf Ihre Gesundheit!“ | Ngài hãy chú ý đến sức khỏe của mình! |
| 30 | **die Hand** | die Hände | bàn tay | „Wascht euch die Hände!“ | Các em hãy rửa tay đi! |
| 31 | **das Fieber** | nur Sg. | cơn sốt | „Er hat Fieber und muss im Bett bleiben.“ | Anh ấy bị sốt và phải ở trên giường nghỉ. |
| 32 | **die Hausaufgabe** | die Hausaufgaben | bài tập về nhà | „Musst du heute Hausaufgaben machen?“ | Hôm nay bạn có phải làm bài tập về nhà không? |
| 33 | **die Prüfung** | die Prüfungen | kỳ thi | „Lern fleißig für die Prüfung!“ | Hãy học chăm chỉ cho kỳ thi nhé! |
| 34 | **der Computer** | die Computer | máy tính | „Markus darf Computer spielen.“ | Markus được phép chơi máy tính. |
| 35 | **der Kühlschrank** | die Kühlschränke | tủ lạnh | „Wir müssen einkaufen, der Kühlschrank ist leer.“ | Chúng ta phải đi mua sắm, tủ lạnh trống rỗng rồi. |
| 36 | **die Butter** | nur Sg. | bơ | „Gib mir bitte die Butter!“ | Làm ơn đưa cho tôi bơ với! |
| 37 | **das Brot** | die Brote | bánh mì | „Kauf bitte Brot!“ | Làm ơn mua bánh mì nhé! |
| 38 | **das Salz** | nur Sg. | muối | „Gib mir bitte das Salz!“ | Làm ơn đưa cho tôi muối với! |
| 39 | **das Wasser** | nur Sg. | nước | „Trink jeden Tag viel Wasser!“ | Hãy uống nhiều nước mỗi ngày! |
| 40 | **das Abendessen** | die Abendessen | bữa tối | „Müssen wir das Abendessen kochen?“ | Chúng ta có phải nấu bữa tối không? |
| 41 | **das Fenster** | die Fenster | cửa sổ | „Mach bitte das Fenster auf!“ | Làm ơn mở cửa sổ ra nhé! |
| 42 | **die Tür** | die Türen | cánh cửa | „Mach die Tür zu!“ | Hãy đóng cửa lại! |
| 43 | **das Licht** | die Lichter | ánh đèn | „Mach bitte das Licht aus!“ | Làm ơn tắt đèn đi nhé! |
| 44 | **der Hund** | die Hunde | con chó | „Geht mit dem Hund spazieren!“ | Các bạn hãy dắt chó đi dạo đi! |
| 45 | **das Bett** | die Betten | cái giường | „Geh jetzt ins Bett!“ | Hãy đi ngủ ngay bây giờ đi! |
| 46 | **das Zimmer** | die Zimmer | căn phòng | „Räumt euer Zimmer auf!“ | Các con hãy dọn phòng của mình đi! |
| 47 | **die Zeit** | nur Sg. | thời gian | „Sei pünktlich, wir haben keine Zeit!“ | Hãy đúng giờ nhé, chúng ta không có thời gian đâu! |
| 48 | **die Mutter** | die Mütter | người mẹ | „Ruf deine Mutter an!“ | Hãy gọi điện cho mẹ của bạn đi! |
| 49 | **der Schlüssel** | die Schlüssel | chìa khóa | „Vergiss deinen Schlüssel nicht!“ | Đừng quên chìa khóa của bạn nhé! |
| 50 | **die Musik** | nur Sg. | âm nhạc | „Ab zweiundzwanzig Uhr darf man keine laute Musik hören.“ | Từ 22 giờ trở đi không được phép nghe nhạc to. |

---

## PHẦN 2: LÝ THUYẾT (TRANG "LÝ THUYẾT & NGỮ PHÁP") — CHUYÊN SÂU §12

> **Nguyên tắc hiển thị:** Giữ nguyên layout của Bài 14, 16, 17 (Dark/Light mode, đầu trang có huy hiệu + tiêu đề + 4 pill chủ điểm, 8 học phần đánh số, 6 sơ đồ SVG tương tác `V1–V6`, lưới 50 thẻ từ vựng có bộ lọc `Tất cả / der / die / das / nur Sg.`, thẻ hoàn thành lý thuyết ở cuối trang). Mọi câu tiếng Đức đều có nút 🔊 và dòng dịch tiếng Việt chính xác.

### HỌC PHẦN 1: ĐỘNG TỪ KHUYẾT THIẾU `dürfen` & `nicht dürfen`

#### 1.1. Ý nghĩa và cách dùng
* **`dürfen`** (*được phép*): diễn tả **sự cho phép** hoặc dùng trong câu hỏi **xin phép lịch sự**.
  * *„Die Kinder **dürfen** im Garten **spielen**.“* (Bọn trẻ được phép chơi trong vườn.)
  * *„**Darf** ich hier **sitzen**?“* (Tôi có được phép ngồi ở đây không?)
* **`nicht dürfen`** (*không được phép / bị cấm*): diễn tả **lệnh cấm, nội quy**.
  * *„In der U-Bahn **darf** man **nicht rauchen**.“* (Trong tàu điện ngầm người ta không được phép hút thuốc.)
  * *„Frau Meier, Sie **dürfen** hier **nicht telefonieren**.“* (Bà Meier, bà không được phép gọi điện ở đây.)

#### 1.2. Bảng chia `dürfen` và `müssen` (so sánh trực tiếp như bảng giảng §12)

| Ngôi | **dürfen** (được phép) | **müssen** (phải) | Quy tắc ghi nhớ |
| :--- | :--- | :--- | :--- |
| **ich** | **darf** | **muss** | Ngôi `ich` và `er/sie/es` **giống hệt nhau**, KHÔNG có đuôi `-e / -t`! |
| **du** | **darfst** | **musst** | Đổi nguyên âm (`ü → a` ở `dürfen`, `ü → u` ở `müssen`) + `-st` |
| **er / sie / es / man** | **darf** | **muss** | Giống ngôi `ich` |
| **wir** | **dürfen** | **müssen** | Giữ nguyên mẫu (có Umlaut `ü`) |
| **ihr** | **dürft** | **müsst** | Giữ Umlaut `ü` + `-t` |
| **sie / Sie** | **dürfen** | **müssen** | Giữ nguyên mẫu (có Umlaut `ü`) |

#### 1.3. Cấu trúc khung câu (`Satzklammer`) với động từ khuyết thiếu
* Khi có Modalverb (`dürfen / müssen`), **Modalverb chia đứng ở vị trí 2**, còn **động từ chính ở dạng nguyên mẫu (`Infinitiv`) bị đẩy xuống cuối câu**:
  * Câu thường: `Die Kinder spielen im Garten.`
  * Thêm `dürfen`: `Die Kinder` **`dürfen`** *(Vị trí 2)* `im Garten` **`spielen`** *(Cuối câu)*.
* **Câu hỏi Ja/Nein:** Modalverb đứng **vị trí 1**, nguyên mẫu vẫn ở **cuối câu**:
  * *„**Dürft** ihr ins Kino **gehen**?“* (Các bạn có được phép đi xem phim không?)
  * *„**Musst** du heute Hausaufgaben **machen**?“* (Hôm nay bạn có phải làm bài tập về nhà không?)
* **Với động từ tách (`einkaufen, einnehmen`):** Khi đi với Modalverb, động từ tách **KHÔNG tách**, đứng nguyên mẫu liền nhau ở cuối câu:
  * *„Ich **muss** Medikamente **einnehmen**.“* (không tách thành *nehmen … ein*)
  * *„Wir **müssen einkaufen**.“*

---

### HỌC PHẦN 2: PHÂN BIỆT `dürfen` / `nicht dürfen` / `müssen` / `nicht müssen`

#### 2.1. Bảng đối chiếu 4 sắc thái nghĩa (cực kỳ dễ nhầm!)

| Cấu trúc | Nghĩa tiếng Việt | Khi nào dùng? | Ví dụ (🔊) | Dịch |
| :--- | :--- | :--- | :--- | :--- |
| **`dürfen`** | được phép | Có sự cho phép, xin phép | „Markus **darf** Computer **spielen**.“ | Markus được phép chơi máy tính. |
| **`nicht dürfen`** | **không được phép (CẤM)** | Nội quy, biển báo cấm | „Hier **darf** man **nicht parken**.“ | Ở đây không được phép đỗ xe. |
| **`müssen`** | **phải (BẮT BUỘC)** | Nghĩa vụ, sự cần thiết | „Wir **müssen einkaufen**. Der Kühlschrank ist leer.“ | Chúng ta phải đi mua sắm. Tủ lạnh trống rồi. |
| **`nicht müssen`** ⭐ | **không cần phải** | Không bắt buộc (làm hay không tùy ý) | „Am Sonntag **muss** ich **nicht arbeiten**.“ | Chủ nhật tôi không cần phải làm việc. |

> ⚠️ **CẢNH BÁO ĐỎ:** Khi thấy biển báo cấm (cấm hút thuốc, cấm đỗ xe, cấm chụp ảnh, cấm gọi điện), **LUÔN dùng `nicht dürfen`**, tuyệt đối KHÔNG dùng `nicht müssen`!

#### 2.2. Phân tích 8 câu bài tập trên bảng giảng §12

| \# | Câu Đức chuẩn (🔊) | Dịch | Lý do chọn Modalverb |
| :-: | :--- | :--- | :--- |
| 1 | „Ich bin krank. Ich **muss** Medikamente einnehmen.“ | Tôi bị ốm. Tôi phải uống thuốc. | Bị ốm → bắt buộc uống thuốc (`müssen`). |
| 2 | „Markus freut sich, er **darf** Computer spielen.“ | Markus rất vui, cậu ấy được phép chơi máy tính. | Vui mừng vì được cho phép (`dürfen`). |
| 3 | „In der U-Bahn **darf** man **nicht** rauchen.“ | Trong tàu điện ngầm người ta không được phép hút thuốc. | Lệnh cấm nơi công cộng (`nicht dürfen`). |
| 4 | „**Musst** du heute Hausaufgaben machen?“ | Hôm nay bạn có phải làm bài tập về nhà không? | Hỏi về nghĩa vụ học tập (`müssen`). |
| 5 | „Wir **müssen** einkaufen. Der Kühlschrank ist leer.“ | Chúng ta phải đi mua sắm. Tủ lạnh trống rỗng rồi. | Tủ lạnh hết đồ → bắt buộc đi mua (`müssen`). |
| 6 | „Frau Meier, Sie **dürfen** hier **nicht** telefonieren.“ | Bà Meier, bà không được phép gọi điện ở đây. | Nội quy cấm gọi điện (`nicht dürfen`). |
| 7 | „**Dürft** ihr ins Kino gehen?“ | Các bạn có được phép đi rạp chiếu phim không? | Hỏi về sự cho phép (`dürfen`). |
| 8 | „**Müssen** wir am Abend kochen?“ | Buổi tối chúng ta có phải nấu ăn không? | Hỏi về việc cần làm (`müssen`). |

---

### HỌC PHẦN 3: CÂU MỆNH LỆNH (`IMPERATIV`) — NGÔI `Sie` VÀ `ihr`

#### 3.1. Imperativ là gì?
* **Imperativ** (Thức mệnh lệnh) dùng để **ra lệnh, yêu cầu, hướng dẫn, khuyên nhủ hoặc nhờ vả** (*cầu xin, xin xỏ*). Thêm từ **`bitte`** (*làm ơn*) để câu nói lịch sự, mềm mại hơn.
* Tiếng Đức chỉ có Imperativ cho **3 ngôi đối thoại**: **`Sie`** (ngài / quý vị — lịch sự), **`ihr`** (các bạn — số nhiều thân mật), và **`du`** (bạn — số ít thân mật).

#### 3.2. Cách lập Imperativ ngôi `Sie` (Dễ nhất!)
* **Công thức:** **`Động từ nguyên mẫu + Sie + ... !`** (đảo `Sie` ra sau động từ, giữ nguyên chữ `Sie`).
* **Ví dụ:**
  * `gehen` → *„**Gehen Sie** links!“* (Ngài hãy rẽ trái!)
  * `fragen` → *„**Fragen Sie** den Lehrer!“* (Ngài hãy hỏi thầy giáo!)
  * `aussteigen` (động từ tách) → *„**Steigen Sie** am Hauptbahnhof **aus**!“* (Ngài hãy xuống ở nhà ga trung tâm!)
* **Ngoại lệ duy nhất:** `sein` → **`Seien Sie`** (*„Seien Sie bitte pünktlich!“* — Ngài vui lòng đúng giờ!).

#### 3.3. Cách lập Imperativ ngôi `ihr` (Rất dễ!)
* **Công thức:** Lấy dạng chia Präsens ngôi `ihr` và **BỎ đại từ `ihr`**.
* **Ví dụ:**
  * `ihr nehmt` → *„**Nehmt** die U-Bahn Linie drei!“* (Các bạn hãy đi tàu điện ngầm tuyến số 3!)
  * `ihr geht` → *„**Geht** mit dem Hund spazieren!“* (Các bạn hãy dắt chó đi dạo!)
  * `ihr wascht` → *„**Wascht** euch die Hände!“* (Các em hãy rửa tay đi!)
* **Ngoại lệ duy nhất:** `sein` → **`Seid`** (*„Seid bitte leise!“* — Các em hãy giữ trật tự!).

---

### HỌC PHẦN 4: CÂU MỆNH LỆNH (`IMPERATIV`) — NGÔI `du` (TRỌNG TÂM DỄ SAI)

#### 4.1. Quy tắc chung (như bảng giảng §12: gạch bỏ `du` và `-st`)
* Lấy dạng chia ngôi `du` ở hiện tại → **BỎ `du`** và **BỎ đuôi `-st`**.
  * `du kaufst` → **`Kauf`** *bitte Brot!*
  * `du machst` → **`Mach`** *die Hausaufgaben!*
  * `du rufst … an` → **`Ruf`** *deine Mutter **an**!* (động từ tách vẫn đẩy tiền tố xuống cuối câu!)

#### 4.2. Bốn quy tắc đặc biệt của Imperativ ngôi `du`
1. **Động từ đổi nguyên âm `e → i / ie` ở ngôi `du`:** **GIỮ NGUYÊN** sự đổi nguyên âm đó (không thêm `-e`):
   * `geben` (`du gibst`) → **`Gib`** *mir bitte die Butter!*
   * `nehmen` (`du nimmst`) → **`Nimm`** *die Tablette!*
   * `helfen` (`du hilfst`) → **`Hilf`** *mir bitte!*
   * `lesen` (`du liest`) → **`Lies`** *den Text laut!*
   * `essen` (`du isst`) → **`Iss`** *mehr Gemüse!*
   * `vergessen` (`du vergisst`) → **`Vergiss`** *den Schlüssel nicht!*
2. **Động từ đổi nguyên âm `a → ä` ở ngôi `du`:** **BỎ Umlaut `ä`**, quay về `a`!
   * `fahren` (`du fährst`) → **`Fahr`** *langsam!* (KHÔNG viết *Fähr!*)
   * `schlafen` (`du schläfst`) → **`Schlaf`** *gut!*
   * `waschen` (`du wäschst`) → **`Wasch`** *dir die Hände!*
3. **Động từ có gốc kết thúc bằng `-d, -t, -ig, -m/-n` (khó đọc):** **THÊM đuôi `-e`**:
   * `warten` → **`Warte`** *bitte auf mich!*
   * `arbeiten` → **`Arbeite`** *nicht zu viel!*
   * `öffnen` → **`Öffne`** *bitte das Fenster!*
   * `antworten` → **`Antworte`** *mir bitte!*
4. **Ngoại lệ `sein`:** `du bist` → **`Sei`** (*„Sei bitte pünktlich!“* — Hãy đúng giờ nhé!).

#### 4.3. Tổng hợp 10 câu Imperativ trên bảng giảng §12 (đã hoàn thiện đáp án đầy đủ)

| \# | Ngôi + Động từ | Câu Đức hoàn chỉnh (🔊) | Dịch tiếng Việt |
| :-: | :--- | :--- | :--- |
| 1 | Sie, gehen | „**Gehen** Sie links!“ | Ngài hãy đi về bên trái! |
| 2 | ihr, nehmen | „**Nehmt** die U-Bahn Linie drei!“ | Các bạn hãy đi tàu điện ngầm tuyến số 3! |
| 3 | du, kaufen | „**Kauf** bitte Brot!“ | Làm ơn mua bánh mì nhé! |
| 4 | du, machen | „**Mach** die Hausaufgaben!“ | Hãy làm bài tập về nhà đi! |
| 5 | ihr, gehen | „**Geht** mit dem Hund spazieren!“ | Các bạn hãy dắt chó đi dạo đi! |
| 6 | Sie, aussteigen | „**Steigen** Sie am Hauptbahnhof **aus**!“ | Ngài hãy xuống ở nhà ga trung tâm! |
| 7 | ihr, waschen | „**Wascht** euch die Hände!“ | Các em hãy rửa tay đi! |
| 8 | Sie, fragen | „**Fragen** Sie den Lehrer!“ | Ngài hãy hỏi thầy giáo! |
| 9 | du, anrufen | „**Ruf** deine Mutter **an**!“ | Hãy gọi điện cho mẹ của bạn đi! |
| 10 | du, geben | „**Gib** mir bitte die Butter!“ | Làm ơn đưa cho tôi bơ với! |

---

### HỌC PHẦN 5: BÀI ĐỌC TỔNG HỢP — *„Regeln im Ferienhaus“* (🔊)

> *„Familie Tran macht Urlaub in einem Ferienhaus. An der Tür hängen die Hausregeln: ‚Liebe Gäste, im Haus darf man nicht rauchen. Ab zweiundzwanzig Uhr darf man keine laute Musik hören. Bitte schließen Sie abends alle Fenster und Türen!‘ Die Kinder fragen: ‚Mama, dürfen wir im Garten spielen?‘ Die Mutter antwortet: ‚Ja, ihr dürft draußen spielen, aber räumt zuerst euer Zimmer auf und wascht euch danach die Hände! Papa und ich müssen noch im Supermarkt einkaufen.‘“*
>
> **Dịch:** *„Gia đình Trần đi nghỉ ở một ngôi nhà nghỉ dưỡng. Trên cửa treo nội quy nhà: ‚Kính thưa quý khách, trong nhà không được phép hút thuốc. Từ hai mươi hai giờ trở đi không được phép nghe nhạc to. Quý khách vui lòng đóng tất cả cửa sổ và cửa ra vào vào buổi tối!‘ Bọn trẻ hỏi: ‚Mẹ ơi, chúng con có được phép chơi trong vườn không?‘ Người mẹ trả lời: ‚Có, các con được phép chơi ngoài trời, nhưng trước tiên hãy dọn phòng của các con và sau đó rửa tay nhé! Bố và mẹ còn phải đi mua sắm ở siêu thị.‘“*

---

### HỌC PHẦN 6: HỘI THOẠI TỔNG HỢP — *„Beim Arzt“* (🔊)

| Lượt | Câu tiếng Đức | Dịch tiếng Việt |
| :-: | :--- | :--- |
| 1 | **Arzt:** „Guten Tag, Herr Nam! Sie haben Fieber.“ | Chào anh Nam! Anh bị sốt rồi. |
| 2 | **Nam:** „Muss ich Medikamente einnehmen?“ | Tôi có phải uống thuốc không ạ? |
| 3 | **Arzt:** „Ja, nehmen Sie diese Tabletten zweimal am Tag ein! Und trinken Sie viel Wasser!“ | Có, anh hãy uống những viên thuốc này hai lần một ngày! Và hãy uống nhiều nước nhé! |
| 4 | **Nam:** „Darf ich morgen zur Arbeit gehen?“ | Ngày mai tôi có được phép đi làm không ạ? |
| 5 | **Arzt:** „Nein, Sie dürfen diese Woche nicht arbeiten. Bleiben Sie bitte im Bett!“ | Không, tuần này anh không được phép đi làm. Anh hãy ở trên giường nghỉ ngơi nhé! |

---

### HỌC PHẦN 7: ĐỌC HIỂU BỔ SUNG — *„Im Museum und in der U-Bahn“* (🔊)

> *„Heute machen wir einen Ausflug mit unserer Klasse. Der Lehrer sagt: ‚Kinder, nehmt die U-Bahn Linie drei und steigt am Hauptbahnhof aus! In der U-Bahn darf man nicht rauchen und nicht laut telefonieren.‘ Im Museum gibt es auch Regeln: ‚Hier darf man leider nicht fotografieren. Aber ihr dürft im Museumsshop Postkarten kaufen. Wenn ihr Fragen habt, fragt mich einfach!‘“*
>
> **Dịch:** *„Hôm nay chúng tôi đi dã ngoại cùng lớp. Thầy giáo nói: ‚Các em ơi, hãy đi tàu điện ngầm tuyến số 3 và xuống ở nhà ga trung tâm nhé! Trong tàu điện ngầm không được phép hút thuốc và không được gọi điện nói to.‘ Trong bảo tàng cũng có nội quy: ‚Ở đây rất tiếc là không được phép chụp ảnh. Nhưng các em được phép mua bưu thiếp ở cửa hàng bảo tàng. Nếu các em có câu hỏi, cứ hỏi thầy nhé!‘“*

---

### HỌC PHẦN 8: BẢNG TỔNG HỢP (CHEAT SHEET) & ĐẶC TẢ 6 SƠ ĐỒ SVG (`static/js/on_tap_a1_b18_svg.js`)

#### 8.1. Bảng tóm tắt nhanh (in được 1 trang)

| Chủ điểm | Quy tắc cốt lõi |
| :--- | :--- |
| **`dürfen`** | `ich/er/sie/es darf`, `du darfst`, `wir/sie/Sie dürfen`, `ihr dürft`. Nghĩa: **được phép / xin phép**. |
| **`nicht dürfen`** | **Không được phép / bị cấm** (nội quy, biển báo). Khác hẳn `nicht müssen` (*không cần phải*). |
| **`müssen`** | `ich/er/sie/es muss`, `du musst`, `wir/sie/Sie müssen`, `ihr müsst`. Nghĩa: **phải, bắt buộc**. |
| **Khung câu Modalverb** | `S + Modalverb (Vị trí 2) + ... + Infinitiv (Cuối câu)`. Động từ tách **không tách** khi đi với Modalverb. |
| **Imperativ `Sie`** | `Infinitiv + Sie + ... !` (`Gehen Sie!`, `Steigen Sie aus!`). Ngoại lệ: `Seien Sie!`. |
| **Imperativ `ihr`** | Dạng chia `ihr`, **bỏ `ihr`** (`Geht!`, `Nehmt!`, `Wascht!`). Ngoại lệ: `Seid!`. |
| **Imperativ `du`** | Bỏ `du` và `-st` (`Kauf!`, `Mach!`). Giữ `e→i/ie` (`Gib!`, `Nimm!`, `Hilf!`), **bỏ `ä`** (`Fahr!`, `Wasch!`), gốc `-d/-t/-n` thêm `-e` (`Warte!`, `Öffne!`). Ngoại lệ: `Sei!`. |

#### 8.2. Đặc tả 6 sơ đồ SVG tương tác (`V1–V6`)

| Mã | Đặt ở học phần | Tên sơ đồ | Hành vi tương tác bắt buộc |
| :-: | :-: | :--- | :--- |
| **V1** | 1 | **Khung câu `Satzklammer` với `dürfen / müssen`** | Chọn câu gốc (`Die Kinder spielen im Garten.`) → bấm nút thêm `dürfen` hoặc `müssen` → hoạt ảnh mũi tên đẩy `spielen` xuống cuối câu và đưa `dürfen/müssen` vào vị trí 2 + 🔊. |
| **V2** | 2 | **4 đèn tín hiệu: `dürfen` / `nicht dürfen` / `müssen` / `nicht müssen`** | 4 thẻ màu (Xanh lá / Đỏ / Vàng / Xám) kèm tình huống thực tế (chơi game, hút thuốc trên tàu, uống thuốc khi ốm, Chủ nhật nghỉ làm) + câu mẫu + 🔊. |
| **V3** | 3 | **Máy tạo Imperativ 3 ngôi (`du` / `ihr` / `Sie`)** | Chọn 1 trong 12 động từ (`gehen, nehmen, kaufen, machen, aussteigen, waschen, fragen, anrufen, geben, warten, helfen, sein`) → hiển thị đồng thời 3 thẻ Imperativ cho `du`, `ihr`, `Sie` + tô màu phần biến đổi + 🔊. |
| **V4** | 4 | **Cây quyết định Imperativ ngôi `du`** | Sơ đồ luồng 4 nhánh: Thường (`Mach!`) · Đổi `e→i/ie` (`Gib!`) · Bỏ Umlaut `ä` (`Fahr!`) · Gốc `-d/-t` thêm `-e` (`Warte!`) + nút thử ví dụ + 🔊. |
| **V5** | 5 | **Bảng biển báo công cộng tương tác** | 6 biển báo SVG (Cấm hút thuốc, Cấm đỗ xe, Cấm chụp ảnh, Cấm gọi điện, Đèn đỏ phải dừng, Được phép chơi) → bấm mỗi biển báo hiện câu `Hier darf man... / muss man...` + 🔊. |
| **V6** | 6 | **Phòng khám bác sĩ (Tổng hợp Modalverb + Imperativ)** | 4 tình huống sức khỏe (Sốt, Đau đầu, Ho, Mệt) → hiển thị lời khuyên của bác sĩ gồm cả `Sie müssen...`, `Sie dürfen nicht...` và câu Imperativ + 🔊. |

---

## PHẦN 3: KHO 150 BÀI TẬP ĐỘC NHẤT CỦA BÀI 18 (`lessons/a1/seed_a1_b18.py`) — 18 DẠNG BÀI

Toàn bộ **150 câu** dưới đây đã được biên soạn mới, phân bổ đều giữa **`dürfen / nicht dürfen`**, **`müssen`**, và **`Imperativ (du / ihr / Sie)`**, xoay đều các ngôi, đa dạng ngữ cảnh (giao thông, bệnh viện, nhà hàng, trường học, gia đình, nội quy). Đã kiểm thử **0 câu trùng lặp**.

### 3.1. Bảng phân bổ 150 câu theo 18 dạng

| STT | Mã dạng (`type`) | Tên dạng bài hiển thị | Số lượng | Mã câu | Trọng tâm |
| :-: | :--- | :--- | :-: | :-: | :--- |
| 1 | `trac_nghiem` | Trắc nghiệm | **16** | 1–16 | 8 câu Modalverb (`dürfen/nicht dürfen/müssen`), 8 câu Imperativ |
| 2 | `dien_khuyet` | Điền khuyết | **16** | 17–32 | Chia `dürfen/müssen` và điền động từ Imperativ |
| 3 | `dich_nghia_vd` | Dịch từ: Việt → Đức | **6** | 33–38 | Từ vựng nội quy, sức khỏe, giao thông §12 |
| 4 | `dich_nghia_dv` | Dịch cụm ngắn: Đức → Việt | **6** | 39–44 | Cụm Modalverb và câu mệnh lệnh ngắn |
| 5 | `noi_o` | Nối ô (Matching) | **8** | 45–52 | Chia `dürfen/müssen`, tình huống ↔ câu, Imperativ 3 ngôi |
| 6 | `dien_tao_cau` | Điền 2 chỗ trống tạo câu | **10** | 53–62 | `darf ... nicht`, `muss ... Infinitiv`, Imperativ động từ tách |
| 7 | `nghe_dien` | Nghe `de-DE` và điền từ | **10** | 63–72 | Nghe phân biệt `darf/muss` và động từ Imperativ |
| 8 | `dich_cau_vd` | Dịch câu: Việt → Đức | **8** | 73–80 | 4 câu Modalverb, 4 câu Imperativ |
| 9 | `dich_cau_dv` | Dịch câu: Đức → Việt | **8** | 81–88 | 4 câu Modalverb, 4 câu Imperativ |
| 10 | `sap_xep_cau` | Sắp xếp từ thành câu | **10** | 89–98 | Khung câu Modalverb và trật tự câu Imperativ |
| 11 | `phan_loai_giong` | Phân loại `der / die / das` | **4** | 99–102 | Danh từ trọng tâm §12 |
| 12 | `tim_loi_sai` | Tìm lỗi và sửa câu | **10** | 103–112 | Lỗi chia `dürfen/müssen`, nhầm `nicht müssen`, lỗi Imperativ |
| 13 | `dung_sai` | Đọc hiểu Đúng / Sai | **6** | 113–118 | 2 đoạn văn × 3 mệnh đề |
| 14 | `hoi_thoai_sap_xep` | Sắp xếp hội thoại | **4** | 119–122 | Xin phép, khám bệnh, chỉ đường bằng Imperativ, nội quy |
| 15 | `phan_loai_modal_ngu_canh` 🆕 | **Phân loại `dürfen` / `nicht dürfen` / `müssen`** | **6** | 123–128 | Chọn đúng sắc thái cho 4 tình huống/câu mỗi bài |
| 16 | `chuyen_doi_imperativ` 🆕 | **Chia Imperativ 3 ngôi (`du / ihr / Sie`)** | **8** | 129–136 | Cho động từ nguyên mẫu → điền dạng `du`, `ihr`, `Sie` |
| 17 | `nhin_bien_bao_chon_cau` 🆕 | **Nhìn biển báo SVG chọn câu đúng** | **6** | 137–142 | Biển báo trực quan → chọn câu `darf/darf nicht/muss` |
| 18 | `viet_lai_cau_modal_imperativ` 🆕 | **Viết lại câu (Modalverb & Imperativ)** | **8** | 143–150 | Thêm `dürfen/müssen` hoặc chuyển câu thường sang Imperativ |
| | | **TỔNG CỘNG BÀI 18** | **150** | 1–150 | **100% độc nhất · QA Zero-Bug** |

### 3.2. Đặc tả giao diện và chấm điểm cho 4 dạng bài MỚI (🆕)

| Dạng | Giao diện người học | Dữ liệu (`question object`) | Quy tắc chấm điểm |
| :--- | :--- | :--- | :--- |
| `phan_loai_modal_ngu_canh` | Bảng 4 hàng tình huống/câu khuyết; mỗi hàng có 3 nút: **`dürfen`** / **`nicht dürfen`** / **`müssen`** | `items` = 4 × {`sentence`, `correct_modal`, `reason_vi`, `translation_vi`} | Đúng khi cả 4 hàng đúng; hàng sai tô đỏ và hiện `reason_vi`. |
| `chuyen_doi_imperativ` | Hiển thị động từ nguyên mẫu + nghĩa; 3 ô nhập: `[1] du`, `[2] ihr`, `[3] Sie` | `infinitive`, `meaning_vi`, `du_accepted`, `ihr_accepted`, `sie_accepted`, `translation_vi` | Không phân biệt hoa thường, bỏ dấu `!`, chấp nhận `ae/oe/ue/ss`. |
| `nhin_bien_bao_chon_cau` | Khung **SVG biển báo** (cấm hút thuốc, cấm đỗ xe, cấm chụp ảnh, đèn đỏ, lối ra, cho phép) + 4 lựa chọn | `sign_type`, `options`, `correct_option_id`, `translation_vi`, `explanation` | Trắc nghiệm 1 đáp án; voice đọc câu đúng đầy đủ. |
| `viet_lai_cau_modal_imperativ` | Câu gốc + yêu cầu chuyển đổi + ô gõ câu hoàn chỉnh | `source_sentence`, `instruction_vi`, `accepted_answers`, `translation_vi`, `explanation` | Không phân biệt hoa thường, bỏ dấu câu cuối, chấp nhận mọi đáp án trong `accepted_answers`. |

### 3.3. Danh sách chi tiết 150 câu hỏi

#### NHÓM 1: TRẮC NGHIỆM (`trac_nghiem` — Câu 1 → 16)

**Câu 1** · `trac_nghiem`
* Đề: Chọn dạng đúng: „Im Krankenhaus ___ man nicht rauchen.“
* Lựa chọn: A. muss | B. darf | C. dürfen | D. darfst
* Đáp án: B. darf
* Dịch: Trong bệnh viện người ta không được phép hút thuốc.
* Giải thích: Lệnh cấm dùng `nicht dürfen`; chủ ngữ `man` chia như `er/sie/es` → **darf**.

**Câu 2** · `trac_nghiem`
* Đề: Chọn dạng đúng: „Der Kühlschrank ist leer. Wir ___ heute einkaufen.“
* Lựa chọn: A. dürfen | B. müssen | C. musst | D. darf
* Đáp án: B. müssen
* Dịch: Tủ lạnh trống rỗng rồi. Hôm nay chúng ta phải đi mua sắm.
* Giải thích: Sự cần thiết/bắt buộc với ngôi `wir` → **müssen**.

**Câu 3** · `trac_nghiem`
* Đề: Chọn dạng đúng: „Mama, ___ ich heute Abend ins Kino gehen?“
* Lựa chọn: A. darf | B. darfst | C. muss | D. dürfen
* Đáp án: A. darf
* Dịch: Mẹ ơi, tối nay con có được phép đi rạp chiếu phim không?
* Giải thích: Xin phép ngôi `ich` → **darf**.

**Câu 4** · `trac_nghiem`
* Đề: Chọn dạng đúng: „Kinder, ___ ihr hier Fußball spielen?“
* Lựa chọn: A. darf | B. dürfen | C. dürft | D. müsst
* Đáp án: C. dürft
* Dịch: Các em ơi, các em có được phép chơi bóng đá ở đây không?
* Giải thích: Ngôi `ihr` của `dürfen` là **dürft**.

**Câu 5** · `trac_nghiem`
* Đề: Chọn dạng đúng: „Du hast Fieber. Du ___ im Bett bleiben.“
* Lựa chọn: A. musst | B. muss | C. darfst | D. müsst
* Đáp án: A. musst
* Dịch: Bạn bị sốt rồi. Bạn phải ở trên giường nghỉ ngơi.
* Giải thích: Ngôi `du` của `müssen` là **musst**.

**Câu 6** · `trac_nghiem`
* Đề: Chọn dạng đúng: „Ohne Führerschein ___ man kein Auto fahren.“
* Lựa chọn: A. muss | B. darf | C. darfst | D. dürfen
* Đáp án: B. darf
* Dịch: Không có bằng lái xe người ta không được phép lái ô tô.
* Giải thích: Cấm lái xe khi không có bằng (`darf ... kein`) với `man` → **darf**.

**Câu 7** · `trac_nghiem`
* Đề: Chọn dạng đúng: „Morgen schreiben wir eine Prüfung. Wir ___ viel lernen.“
* Lựa chọn: A. dürfen | B. müssen | C. müsst | D. muss
* Đáp án: B. müssen
* Dịch: Ngày mai chúng tôi có bài kiểm tra. Chúng tôi phải học nhiều.
* Giải thích: Ngôi `wir` + nghĩa vụ → **müssen**.

**Câu 8** · `trac_nghiem`
* Đề: Chọn câu đúng với `dürfen`:
* Lựa chọn: A. Die Kinder dürfen spielen im Garten. | B. Die Kinder dürfen im Garten spielen. | C. Die Kinder im Garten dürfen spielen. | D. Die Kinder spielen dürfen im Garten.
* Đáp án: B. Die Kinder dürfen im Garten spielen.
* Dịch: Bọn trẻ được phép chơi trong vườn.
* Giải thích: Khung câu Modalverb: `dürfen` ở vị trí 2, nguyên mẫu `spielen` ở cuối câu → **Die Kinder dürfen im Garten spielen.**

**Câu 9** · `trac_nghiem`
* Đề: Chọn Imperativ đúng (ngôi `Sie`, `gehen`): „___ Sie geradeaus!“
* Lựa chọn: A. Geh | B. Geht | C. Gehen | D. Gehst
* Đáp án: C. Gehen
* Dịch: Ngài hãy đi thẳng!
* Giải thích: Imperativ ngôi `Sie` dùng nguyên mẫu + `Sie` → **Gehen** Sie.

**Câu 10** · `trac_nghiem`
* Đề: Chọn Imperativ đúng (ngôi `du`, `geben`): „___ mir bitte das Salz!“
* Lựa chọn: A. Geb | B. Gebe | C. Gib | D. Gibst
* Đáp án: C. Gib
* Dịch: Làm ơn đưa cho tôi muối với!
* Giải thích: `geben` đổi nguyên âm `e → i` ở ngôi `du`, bỏ `-st` → **Gib**.

**Câu 11** · `trac_nghiem`
* Đề: Chọn Imperativ đúng (ngôi `ihr`, `nehmen`): „___ die U-Bahn Linie drei!“
* Lựa chọn: A. Nimmt | B. Nehmt | C. Nimm | D. Nehmen
* Đáp án: B. Nehmt
* Dịch: Các bạn hãy đi tàu điện ngầm tuyến số 3!
* Giải thích: Imperativ ngôi `ihr` lấy dạng chia ngôi `ihr` (`ihr nehmt`) bỏ `ihr` → **Nehmt**.

**Câu 12** · `trac_nghiem`
* Đề: Chọn Imperativ đúng (ngôi `du`, `fahren`): „___ bitte langsam!“
* Lựa chọn: A. Fähr | B. Fahr | C. Fährst | D. Fahrt
* Đáp án: B. Fahr
* Dịch: Làm ơn lái xe chậm thôi nhé!
* Giải thích: Imperativ ngôi `du` của động từ đổi `a → ä` bỏ Umlaut → **Fahr**.

**Câu 13** · `trac_nghiem`
* Đề: Chọn Imperativ đúng (ngôi `du`, `warten`): „___ bitte fünf Minuten auf mich!“
* Lựa chọn: A. Wart | B. Warte | C. Wartest | D. Wartet
* Đáp án: B. Warte
* Dịch: Làm ơn đợi mình năm phút nhé!
* Giải thích: Gốc `wart-` tận cùng `-t` nên Imperativ ngôi `du` thêm `-e` → **Warte**.

**Câu 14** · `trac_nghiem`
* Đề: Chọn Imperativ đúng (ngôi `du`, `sein`): „___ bitte pünktlich!“
* Lựa chọn: A. Bist | B. Seid | C. Sei | D. Seien
* Đáp án: C. Sei
* Dịch: Làm ơn hãy đúng giờ nhé!
* Giải thích: Ngoại lệ của `sein` ở Imperativ ngôi `du` là **Sei**.

**Câu 15** · `trac_nghiem`
* Đề: Chọn Imperativ đúng (ngôi `ihr`, `waschen`): „___ euch die Hände!“
* Lựa chọn: A. Wäscht | B. Wascht | C. Wasch | D. Waschen
* Đáp án: B. Wascht
* Dịch: Các em hãy rửa tay đi!
* Giải thích: Ngôi `ihr` không đổi Umlaut → **Wascht**.

**Câu 16** · `trac_nghiem`
* Đề: Chọn Imperativ đúng (ngôi `du`, `helfen`): „___ mir bitte bei der Arbeit!“
* Lựa chọn: A. Helf | B. Helfe | C. Hilf | D. Hilfst
* Đáp án: C. Hilf
* Dịch: Làm ơn giúp tôi làm việc với!
* Giải thích: `helfen` đổi `e → i` ở ngôi `du`, bỏ `-st` → **Hilf**.

#### NHÓM 2: ĐIỀN KHUYẾT (`dien_khuyet` — Câu 17 → 32)

**Câu 17** · `dien_khuyet`
* Đề: Điền dạng đúng của `dürfen`: „Frau Kim, ___ ich das Fenster öffnen?“
* Đáp án: darf
* Dịch: Bà Kim, tôi có được phép mở cửa sổ không?
* Giải thích: Ngôi `ich` của `dürfen` là **darf**.

**Câu 18** · `dien_khuyet`
* Đề: Điền dạng đúng của `müssen`: „Ihr ___ morgen früh aufstehen.“
* Đáp án: müsst
* Dịch: Ngày mai các bạn phải dậy sớm.
* Giải thích: Ngôi `ihr` của `müssen` là **müsst**.

**Câu 19** · `dien_khuyet`
* Đề: Điền dạng đúng của `dürfen`: „Mein kleiner Bruder ___ abends nur eine Stunde fernsehen.“
* Đáp án: darf
* Dịch: Em trai nhỏ của tôi buổi tối chỉ được phép xem tivi một tiếng.
* Giải thích: Ngôi `er` của `dürfen` là **darf**.

**Câu 20** · `dien_khuyet`
* Đề: Điền dạng đúng của `müssen`: „___ du am Samstag auch arbeiten?“
* Đáp án: Musst
* Dịch: Thứ Bảy bạn cũng phải đi làm à?
* Giải thích: Câu hỏi ngôi `du` của `müssen` là **Musst**.

**Câu 21** · `dien_khuyet`
* Đề: Điền dạng đúng của `dürfen`: „In der Bibliothek ___ wir nicht laut sprechen.“
* Đáp án: dürfen
* Dịch: Trong thư viện chúng tôi không được phép nói to.
* Giải thích: Ngôi `wir` của `dürfen` là **dürfen**.

**Câu 22** · `dien_khuyet`
* Đề: Điền dạng đúng của `müssen`: „Sie sind krank. Sie ___ Medikamente einnehmen.“
* Đáp án: müssen
* Dịch: Ngài bị ốm rồi. Ngài phải uống thuốc.
* Giải thích: Ngôi `Sie` của `müssen` là **müssen**.

**Câu 23** · `dien_khuyet`
* Đề: Điền dạng đúng của `dürfen`: „___ du heute mit deinen Freunden ausgehen?“
* Đáp án: Darfst
* Dịch: Hôm nay bạn có được phép đi chơi với bạn bè không?
* Giải thích: Ngôi `du` của `dürfen` là **Darfst**.

**Câu 24** · `dien_khuyet`
* Đề: Điền động từ nguyên mẫu (`kochen`): „Müssen wir am Abend ___?“
* Đáp án: kochen
* Dịch: Buổi tối chúng ta có phải nấu ăn không?
* Giải thích: Sau Modalverb `müssen`, động từ chính ở cuối câu luôn là nguyên mẫu **kochen**.

**Câu 25** · `dien_khuyet`
* Đề: Điền Imperativ ngôi `du` (`kaufen`): „___ bitte frisches Brot!“
* Đáp án: Kauf / Kaufe
* Dịch: Làm ơn mua bánh mì tươi nhé!
* Giải thích: `du kaufst` bỏ `du` và `-st` → **Kauf**.

**Câu 26** · `dien_khuyet`
* Đề: Điền Imperativ ngôi `du` (`machen`): „___ bitte deine Hausaufgaben!“
* Đáp án: Mach / Mache
* Dịch: Làm ơn làm bài tập về nhà của con đi!
* Giải thích: `du machst` bỏ `du` và `-st` → **Mach**.

**Câu 27** · `dien_khuyet`
* Đề: Điền Imperativ ngôi `ihr` (`gehen`): „___ mit dem Hund spazieren!“
* Đáp án: Geht
* Dịch: Các bạn hãy dắt chó đi dạo đi!
* Giải thích: Ngôi `ihr` của `gehen` là **Geht**.

**Câu 28** · `dien_khuyet`
* Đề: Điền Imperativ ngôi `Sie` (`fragen`): „___ Sie bitte den Lehrer!“
* Đáp án: Fragen
* Dịch: Ngài vui lòng hỏi thầy giáo!
* Giải thích: Imperativ ngôi `Sie` dùng nguyên mẫu **Fragen**.

**Câu 29** · `dien_khuyet`
* Đề: Điền Imperativ ngôi `du` (`lesen`): „___ bitte diesen Text laut!“
* Đáp án: Lies
* Dịch: Làm ơn đọc to đoạn văn này lên!
* Giải thích: `lesen` đổi `e → ie` ở ngôi `du` (`du liest`), bỏ `-t` → **Lies**.

**Câu 30** · `dien_khuyet`
* Đề: Điền Imperativ ngôi `du` (`öffnen`): „___ bitte die Tür!“
* Đáp án: Öffne
* Dịch: Làm ơn mở cửa ra nhé!
* Giải thích: Gốc `öffn-` thêm `-e` ở Imperativ ngôi `du` → **Öffne**.

**Câu 31** · `dien_khuyet`
* Đề: Điền Imperativ ngôi `ihr` (`sein`): „Kinder, ___ bitte leise!“
* Đáp án: seid
* Dịch: Các em ơi, hãy giữ trật tự nhé!
* Giải thích: Ngoại lệ của `sein` ở Imperativ ngôi `ihr` là **seid**.

**Câu 32** · `dien_khuyet`
* Đề: Điền Imperativ ngôi `du` (`vergessen`): „___ deinen Ausweis nicht!“
* Đáp án: Vergiss
* Dịch: Đừng quên giấy tờ tùy thân của bạn nhé!
* Giải thích: `vergessen` đổi `e → i` (`du vergisst`) → **Vergiss**.

#### NHÓM 3: DỊCH TỪ VIỆT → ĐỨC (`dich_nghia_vd` — Câu 33 → 38)

**Câu 33** · `dich_nghia_vd`
* Đề: Dịch sang tiếng Đức (kèm mạo từ): „tàu điện ngầm“
* Đáp án: die U-Bahn / U-Bahn
* Dịch: tàu điện ngầm = die U-Bahn
* Giải thích: Tàu điện ngầm là **die U-Bahn** (số nhiều: `die U-Bahnen`).

**Câu 34** · `dich_nghia_vd`
* Đề: Dịch sang tiếng Đức (kèm mạo từ): „thuốc (y tế, số ít)“
* Đáp án: das Medikament / Medikament
* Dịch: thuốc = das Medikament
* Giải thích: Thuốc là **das Medikament** (số nhiều: `die Medikamente`).

**Câu 35** · `dich_nghia_vd`
* Đề: Dịch sang tiếng Đức (kèm mạo từ): „bài tập về nhà (số nhiều)“
* Đáp án: die Hausaufgaben / Hausaufgaben
* Dịch: bài tập về nhà = die Hausaufgaben
* Giải thích: Bài tập về nhà (số nhiều) là **die Hausaufgaben**.

**Câu 36** · `dich_nghia_vd`
* Đề: Dịch sang tiếng Đức (kèm mạo từ): „nhà ga trung tâm“
* Đáp án: der Hauptbahnhof / Hauptbahnhof
* Dịch: nhà ga trung tâm = der Hauptbahnhof
* Giải thích: Nhà ga trung tâm là **der Hauptbahnhof**.

**Câu 37** · `dich_nghia_vd`
* Đề: Dịch sang tiếng Đức (kèm mạo từ): „bơ“
* Đáp án: die Butter / Butter
* Dịch: bơ = die Butter
* Giải thích: Bơ là **die Butter** (chỉ dùng số ít).

**Câu 38** · `dich_nghia_vd`
* Đề: Dịch sang tiếng Đức (kèm mạo từ): „bằng lái xe“
* Đáp án: der Führerschein / Führerschein
* Dịch: bằng lái xe = der Führerschein
* Giải thích: Bằng lái xe là **der Führerschein**.

#### NHÓM 4: DỊCH CỤM NGẮN ĐỨC → VIỆT (`dich_nghia_dv` — Câu 39 → 44)

**Câu 39** · `dich_nghia_dv`
* Đề: Dịch sang tiếng Việt: „nicht rauchen dürfen“
* Đáp án: không được phép hút thuốc / cấm hút thuốc
* Dịch: nicht rauchen dürfen = không được phép hút thuốc
* Giải thích: **nicht dürfen** mang nghĩa cấm đoán / không được phép.

**Câu 40** · `dich_nghia_dv`
* Đề: Dịch sang tiếng Việt: „Medikamente einnehmen“
* Đáp án: uống thuốc / dùng thuốc
* Dịch: Medikamente einnehmen = uống thuốc
* Giải thích: `einnehmen` dùng riêng cho việc uống thuốc (**Medikamente einnehmen**).

**Câu 41** · `dich_nghia_dv`
* Đề: Dịch sang tiếng Việt: „Steigen Sie aus!“
* Đáp án: Ngài hãy xuống xe! / Ngài hãy xuống tàu!
* Dịch: Steigen Sie aus! = Ngài hãy xuống xe / tàu!
* Giải thích: Imperativ ngôi `Sie` của động từ tách `aussteigen` (**Steigen Sie aus!**).

**Câu 42** · `dich_nghia_dv`
* Đề: Dịch sang tiếng Việt: „Wascht euch die Hände!“
* Đáp án: Các em hãy rửa tay đi! / Các bạn hãy rửa tay đi!
* Dịch: Wascht euch die Hände! = Các bạn hãy rửa tay đi!
* Giải thích: Imperativ ngôi `ihr` của `sich die Hände waschen` (**Wascht euch die Hände!**).

**Câu 43** · `dich_nghia_dv`
* Đề: Dịch sang tiếng Việt: „Gib mir bitte die Butter!“
* Đáp án: Làm ơn đưa cho tôi bơ với! / Cho mình xin bơ với!
* Dịch: Gib mir bitte die Butter! = Làm ơn đưa cho tôi bơ với!
* Giải thích: Imperativ ngôi `du` của `geben` là **Gib**.

**Câu 44** · `dich_nghia_dv`
* Đề: Dịch sang tiếng Việt: „Sei pünktlich!“
* Đáp án: Hãy đúng giờ nhé! / Đúng giờ nhé!
* Dịch: Sei pünktlich! = Hãy đúng giờ nhé!
* Giải thích: **Sei** là dạng Imperativ ngôi `du` của `sein`.

#### NHÓM 5: NỐI Ô (`noi_o` — Câu 45 → 52, mỗi bài 4 cặp)

**Câu 45** · `noi_o`
* Đề: Nối ngôi với dạng chia đúng của `dürfen`. Cột trái: ich | du | wir | ihr. Cột phải: dürft | darf | dürfen | darfst.
* Đáp án: ich ↔ darf; du ↔ darfst; wir ↔ dürfen; ihr ↔ dürft
* Dịch: tôi được phép; bạn được phép; chúng tôi được phép; các bạn được phép.
* Giải thích: ich **darf**, du **darfst**, wir **dürfen**, ihr **dürft**.

**Câu 46** · `noi_o`
* Đề: Nối ngôi với dạng chia đúng của `müssen`. Cột trái: ich | du | er | ihr. Cột phải: musst | muss (ich) | müsst | muss (er).
* Đáp án: ich ↔ muss (ich); du ↔ musst; er ↔ muss (er); ihr ↔ müsst
* Dịch: tôi phải; bạn phải; anh ấy phải; các bạn phải.
* Giải thích: ich/er **muss**, du **musst**, ihr **müsst**.

**Câu 47** · `noi_o`
* Đề: Nối tình huống với câu phù hợp. Cột trái: Tôi bị ốm | Tủ lạnh trống rỗng | Trong tàu điện ngầm | Trẻ em rất vui. Cột phải: In der U-Bahn darf man nicht rauchen. | Ich muss Medikamente einnehmen. | Sie dürfen im Garten spielen. | Wir müssen einkaufen.
* Đáp án: Tôi bị ốm ↔ Ich muss Medikamente einnehmen.; Tủ lạnh trống rỗng ↔ Wir müssen einkaufen.; Trong tàu điện ngầm ↔ In der U-Bahn darf man nicht rauchen.; Trẻ em rất vui ↔ Sie dürfen im Garten spielen.
* Dịch: (4 cặp tình huống khớp nghĩa).
* Giải thích: Ốm → **muss** uống thuốc; tủ lạnh trống → **müssen** đi mua; tàu điện ngầm → **darf nicht** hút thuốc; trẻ vui → **dürfen** chơi.

**Câu 48** · `noi_o`
* Đề: Nối động từ nguyên mẫu với Imperativ ngôi `du`. Cột trái: geben | nehmen | helfen | sein. Cột phải: Hilf! | Sei! | Gib! | Nimm!.
* Đáp án: geben ↔ Gib!; nehmen ↔ Nimm!; helfen ↔ Hilf!; sein ↔ Sei!
* Dịch: Hãy đưa!; Hãy lấy!; Hãy giúp!; Hãy là!
* Giải thích: Imperativ `du`: geben → **Gib!**, nehmen → **Nimm!**, helfen → **Hilf!**, sein → **Sei!**.

**Câu 49** · `noi_o`
* Đề: Nối động từ nguyên mẫu với Imperativ ngôi `du` (nhóm bỏ Umlaut / thêm `-e`). Cột trái: fahren | schlafen | warten | öffnen. Cột phải: Warte! | Öffne! | Fahr! | Schlaf!.
* Đáp án: fahren ↔ Fahr!; schlafen ↔ Schlaf!; warten ↔ Warte!; öffnen ↔ Öffne!
* Dịch: Hãy lái xe!; Hãy ngủ!; Hãy đợi!; Hãy mở!
* Giải thích: `fahren/schlafen` bỏ Umlaut (**Fahr!, Schlaf!**); `warten/öffnen` thêm `-e` (**Warte!, Öffne!**).

**Câu 50** · `noi_o`
* Đề: Nối câu Imperativ với ngôi tương ứng. Cột trái: Gehen Sie links! | Geht spazieren! | Ruf deine Mutter an! | Seid leise!. Cột phải: Sie | ihr (gehen) | du | ihr (sein).
* Đáp án: Gehen Sie links! ↔ Sie; Geht spazieren! ↔ ihr (gehen); Ruf deine Mutter an! ↔ du; Seid leise! ↔ ihr (sein)
* Dịch: Ngài đi trái; Các bạn đi dạo; Bạn gọi cho mẹ; Các em giữ trật tự.
* Giải thích: **Gehen Sie** (Sie), **Geht / Seid** (ihr), **Ruf ... an** (du).

**Câu 51** · `noi_o`
* Đề: Nối động từ tách với Imperativ ngôi `du`. Cột trái: anrufen | aussteigen | aufräumen | einnehmen. Cột phải: Steig … aus! | Nimm … ein! | Ruf … an! | Räum … auf!.
* Đáp án: anrufen ↔ Ruf … an!; aussteigen ↔ Steig … aus!; aufräumen ↔ Räum … auf!; einnehmen ↔ Nimm … ein!
* Dịch: Hãy gọi điện!; Hãy xuống xe!; Hãy dọn dẹp!; Hãy uống thuốc!
* Giải thích: Tiền tố luôn đứng cuối câu: **Ruf … an!**, **Steig … aus!**, **Räum … auf!**, **Nimm … ein!**.

**Câu 52** · `noi_o`
* Đề: Nối nơi chốn với nội quy đúng. Cột trái: Im Museum | In der Bibliothek | Bei Rot an der Ampel | Im Flugzeug. Cột phải: Man muss warten. | Man darf nicht fotografieren. | Man darf nicht laut sprechen. | Man darf nicht rauchen.
* Đáp án: Im Museum ↔ Man darf nicht fotografieren.; In der Bibliothek ↔ Man darf nicht laut sprechen.; Bei Rot an der Ampel ↔ Man muss warten.; Im Flugzeug ↔ Man darf nicht rauchen.
* Dịch: Bảo tàng – cấm chụp ảnh; Thư viện – cấm nói to; Đèn đỏ – phải chờ; Máy bay – cấm hút thuốc.
* Giải thích: Phân biệt lệnh cấm (**darf nicht**) và nghĩa vụ (**muss**).

#### NHÓM 6: ĐIỀN 2 CHỖ TRỐNG TẠO CÂU (`dien_tao_cau` — Câu 53 → 62)

**Câu 53** · `dien_tao_cau`
* Đề: Điền 2 từ: `In der U-Bahn [1] man [2] rauchen.` (`nicht dürfen`)
* Đáp án: [1] darf; [2] nicht
* Dịch: Trong tàu điện ngầm người ta không được phép hút thuốc.
* Giải thích: `man` + **darf** + **nicht** + `rauchen`.

**Câu 54** · `dien_tao_cau`
* Đề: Điền 2 từ: `Frau Meier, Sie [1] hier [2] telefonieren.` (`nicht dürfen`)
* Đáp án: [1] dürfen; [2] nicht
* Dịch: Bà Meier, bà không được phép gọi điện ở đây.
* Giải thích: Ngôi `Sie` → **dürfen** ... **nicht**.

**Câu 55** · `dien_tao_cau`
* Đề: Điền 2 từ: `Ich bin krank. Ich [1] Medikamente [2].` (`müssen`, `einnehmen`)
* Đáp án: [1] muss; [2] einnehmen
* Dịch: Tôi bị ốm. Tôi phải uống thuốc.
* Giải thích: `ich` → **muss**; động từ tách không tách khi đi với Modalverb → **einnehmen** ở cuối câu.

**Câu 56** · `dien_tao_cau`
* Đề: Điền 2 từ: `[1] ihr am Wochenende ins Kino [2]?` (`dürfen`, `gehen`)
* Đáp án: [1] Dürft; [2] gehen
* Dịch: Cuối tuần các bạn có được phép đi rạp chiếu phim không?
* Giải thích: Ngôi `ihr` → **Dürft**, nguyên mẫu **gehen** ở cuối câu.

**Câu 57** · `dien_tao_cau`
* Đề: Điền 2 từ: `[1] Sie am Hauptbahnhof [2]!` (Imperativ `Sie`, `aussteigen`)
* Đáp án: [1] Steigen; [2] aus
* Dịch: Ngài hãy xuống ở nhà ga trung tâm!
* Giải thích: Imperativ `Sie` của động từ tách `aussteigen`: **Steigen** Sie ... **aus**!

**Câu 58** · `dien_tao_cau`
* Đề: Điền 2 từ: `[1] deine Mutter [2]!` (Imperativ `du`, `anrufen`)
* Đáp án: [1] Ruf; [2] an
* Dịch: Hãy gọi điện cho mẹ của bạn đi!
* Giải thích: Imperativ `du` của `anrufen`: **Ruf** ... **an**!

**Câu 59** · `dien_tao_cau`
* Đề: Điền 2 từ: `[1] bitte dein Zimmer [2]!` (Imperativ `du`, `aufräumen`)
* Đáp án: [1] Räum; [2] auf
* Dịch: Làm ơn dọn dẹp phòng của con đi!
* Giải thích: Imperativ `du` của `aufräumen`: **Räum** ... **auf**!

**Câu 60** · `dien_tao_cau`
* Đề: Điền 2 từ: `[1] bitte schnell in den Bus [2]!` (Imperativ `ihr`, `einsteigen`)
* Đáp án: [1] Steigt; [2] ein
* Dịch: Các bạn hãy nhanh chóng lên xe buýt đi!
* Giải thích: Imperativ `ihr` của `einsteigen`: **Steigt** ... **ein**!

**Câu 61** · `dien_tao_cau`
* Đề: Điền 2 từ: `Am Sonntag [1] wir [2] arbeiten.` (`nicht müssen` — không cần phải)
* Đáp án: [1] müssen; [2] nicht
* Dịch: Chủ nhật chúng tôi không cần phải làm việc.
* Giải thích: Không bắt buộc dùng **müssen** ... **nicht**.

**Câu 62** · `dien_tao_cau`
* Đề: Điền 2 từ: `[1] bitte das Fenster [2]!` (Imperativ `du`, `aufmachen`)
* Đáp án: [1] Mach; [2] auf
* Dịch: Làm ơn mở cửa sổ ra nhé!
* Giải thích: Imperativ `du` của `aufmachen`: **Mach** ... **auf**!

#### NHÓM 7: NGHE `de-DE` VÀ ĐIỀN TỪ (`nghe_dien` — Câu 63 → 72)

**Câu 63** · `nghe_dien`
* Audio: Markus freut sich, er darf Computer spielen.
* Đề: Markus freut sich, er ___ Computer spielen.
* Đáp án: darf
* Dịch: Markus rất vui, cậu ấy được phép chơi máy tính.
* Giải thích: Ngôi `er` của `dürfen` là **darf**.

**Câu 64** · `nghe_dien`
* Audio: Musst du heute Hausaufgaben machen?
* Đề: ___ du heute Hausaufgaben machen?
* Đáp án: Musst
* Dịch: Hôm nay bạn có phải làm bài tập về nhà không?
* Giải thích: Ngôi `du` của `müssen` là **Musst**.

**Câu 65** · `nghe_dien`
* Audio: Hier darf man nicht parken.
* Đề: Hier ___ man nicht parken.
* Đáp án: darf
* Dịch: Ở đây người ta không được phép đỗ xe.
* Giải thích: Lệnh cấm với `man` → **darf** nicht.

**Câu 66** · `nghe_dien`
* Audio: Wir müssen einkaufen, der Kühlschrank ist leer.
* Đề: Wir ___ einkaufen, der Kühlschrank ist leer.
* Đáp án: müssen
* Dịch: Chúng ta phải đi mua sắm, tủ lạnh trống rỗng rồi.
* Giải thích: Ngôi `wir` của `müssen` là **müssen**.

**Câu 67** · `nghe_dien`
* Audio: Gehen Sie links!
* Đề: ___ Sie links!
* Đáp án: Gehen
* Dịch: Ngài hãy đi về bên trái!
* Giải thích: Imperativ ngôi `Sie` là **Gehen** Sie.

**Câu 68** · `nghe_dien`
* Audio: Nehmt die U-Bahn Linie drei!
* Đề: ___ die U-Bahn Linie drei!
* Đáp án: Nehmt
* Dịch: Các bạn hãy đi tàu điện ngầm tuyến số 3!
* Giải thích: Imperativ ngôi `ihr` của `nehmen` là **Nehmt**.

**Câu 69** · `nghe_dien`
* Audio: Gib mir bitte die Butter!
* Đề: ___ mir bitte die Butter!
* Đáp án: Gib
* Dịch: Làm ơn đưa cho tôi bơ với!
* Giải thích: Imperativ ngôi `du` của `geben` là **Gib**.

**Câu 70** · `nghe_dien`
* Audio: Wascht euch die Hände!
* Đề: ___ euch die Hände!
* Đáp án: Wascht
* Dịch: Các em hãy rửa tay đi!
* Giải thích: Imperativ ngôi `ihr` của `waschen` là **Wascht**.

**Câu 71** · `nghe_dien`
* Audio: Ruf deine Mutter an!
* Đề: ___ deine Mutter an!
* Đáp án: Ruf
* Dịch: Hãy gọi điện cho mẹ của bạn đi!
* Giải thích: Imperativ ngôi `du` của `anrufen` là **Ruf** … an.

**Câu 72** · `nghe_dien`
* Audio: Warte bitte auf mich!
* Đề: ___ bitte auf mich!
* Đáp án: Warte
* Dịch: Làm ơn đợi mình nhé!
* Giải thích: Imperativ ngôi `du` của `warten` thêm `-e` → **Warte**.

#### NHÓM 8: DỊCH CÂU VIỆT → ĐỨC (`dich_cau_vd` — Câu 73 → 80)

**Câu 73** · `dich_cau_vd`
* Đề: Dịch sang tiếng Đức: „Ở đây người ta không được phép hút thuốc.“
* Đáp án: Hier darf man nicht rauchen. / Man darf hier nicht rauchen.
* Dịch: Ở đây người ta không được phép hút thuốc.
* Giải thích: Lệnh cấm dùng `nicht dürfen` → **Hier darf man nicht rauchen.**

**Câu 74** · `dich_cau_vd`
* Đề: Dịch sang tiếng Đức: „Tôi có được phép ngồi ở đây không?“
* Đáp án: Darf ich hier sitzen?
* Dịch: Tôi có được phép ngồi ở đây không?
* Giải thích: Câu hỏi xin phép ngôi `ich` → **Darf ich hier sitzen?**

**Câu 75** · `dich_cau_vd`
* Đề: Dịch sang tiếng Đức: „Chúng tôi phải làm bài tập về nhà hôm nay.“
* Đáp án: Wir müssen heute Hausaufgaben machen. / Heute müssen wir Hausaufgaben machen.
* Dịch: Chúng tôi phải làm bài tập về nhà hôm nay.
* Giải thích: `wir müssen` + nguyên mẫu `machen` ở cuối câu → **Wir müssen heute Hausaufgaben machen.**

**Câu 76** · `dich_cau_vd`
* Đề: Dịch sang tiếng Đức: „Bọn trẻ được phép chơi trong vườn.“
* Đáp án: Die Kinder dürfen im Garten spielen.
* Dịch: Bọn trẻ được phép chơi trong vườn.
* Giải thích: `Die Kinder` (số nhiều) + `dürfen` + `spielen` cuối câu → **Die Kinder dürfen im Garten spielen.**

**Câu 77** · `dich_cau_vd`
* Đề: Dịch sang tiếng Đức (ngôi `du`): „Làm ơn mua bánh mì nhé!“
* Đáp án: Kauf bitte Brot! / Kaufe bitte Brot!
* Dịch: Làm ơn mua bánh mì nhé!
* Giải thích: Imperativ ngôi `du` của `kaufen` → **Kauf bitte Brot!**

**Câu 78** · `dich_cau_vd`
* Đề: Dịch sang tiếng Đức (ngôi `du`): „Làm ơn giúp mình với!“
* Đáp án: Hilf mir bitte!
* Dịch: Làm ơn giúp mình với!
* Giải thích: Imperativ ngôi `du` của `helfen` (`e → i`) → **Hilf mir bitte!**

**Câu 79** · `dich_cau_vd`
* Đề: Dịch sang tiếng Đức (ngôi `Sie`): „Ngài hãy hỏi thầy giáo!“
* Đáp án: Fragen Sie den Lehrer!
* Dịch: Ngài hãy hỏi thầy giáo!
* Giải thích: Imperativ ngôi `Sie` → **Fragen Sie den Lehrer!**

**Câu 80** · `dich_cau_vd`
* Đề: Dịch sang tiếng Đức (ngôi `ihr`): „Các bạn hãy dắt chó đi dạo đi!“
* Đáp án: Geht mit dem Hund spazieren!
* Dịch: Các bạn hãy dắt chó đi dạo đi!
* Giải thích: Imperativ ngôi `ihr` của `spazieren gehen` → **Geht mit dem Hund spazieren!**

#### NHÓM 9: DỊCH CÂU ĐỨC → VIỆT (`dich_cau_dv` — Câu 81 → 88)

**Câu 81** · `dich_cau_dv`
* Đề: Dịch sang tiếng Việt: „Im Museum darf man nicht fotografieren.“
* Đáp án: Trong bảo tàng người ta không được phép chụp ảnh. / Ở bảo tàng không được phép chụp ảnh.
* Dịch: Trong bảo tàng người ta không được phép chụp ảnh.
* Giải thích: **darf ... nicht fotografieren** = không được phép chụp ảnh.

**Câu 82** · `dich_cau_dv`
* Đề: Dịch sang tiếng Việt: „Ich bin krank und muss Medikamente einnehmen.“
* Đáp án: Tôi bị ốm và phải uống thuốc. / Mình bị ốm và phải uống thuốc.
* Dịch: Tôi bị ốm và phải uống thuốc.
* Giải thích: **muss Medikamente einnehmen** = phải uống thuốc.

**Câu 83** · `dich_cau_dv`
* Đề: Dịch sang tiếng Việt: „Dürft ihr heute Abend fernsehen?“
* Đáp án: Tối nay các bạn có được phép xem tivi không? / Tối nay các em có được phép xem tivi không?
* Dịch: Tối nay các bạn có được phép xem tivi không?
* Giải thích: **Dürft ihr** = các bạn có được phép không; `fernsehen` = xem tivi.

**Câu 84** · `dich_cau_dv`
* Đề: Dịch sang tiếng Việt: „Am Sonntag muss ich nicht früh aufstehen.“
* Đáp án: Chủ nhật tôi không cần phải dậy sớm. / Vào Chủ nhật tôi không phải dậy sớm.
* Dịch: Chủ nhật tôi không cần phải dậy sớm.
* Giải thích: **nicht müssen** = không cần phải (không bắt buộc).

**Câu 85** · `dich_cau_dv`
* Đề: Dịch sang tiếng Việt: „Steigen Sie am Hauptbahnhof aus!“
* Đáp án: Ngài hãy xuống ở nhà ga trung tâm! / Quý khách hãy xuống ở ga trung tâm!
* Dịch: Ngài hãy xuống ở nhà ga trung tâm!
* Giải thích: Imperativ `Sie` của `aussteigen` → **Steigen Sie ... aus!**.

**Câu 86** · `dich_cau_dv`
* Đề: Dịch sang tiếng Việt: „Mach bitte das Licht aus!“
* Đáp án: Làm ơn tắt đèn đi nhé! / Hãy tắt đèn đi nhé!
* Dịch: Làm ơn tắt đèn đi nhé!
* Giải thích: Imperativ `du` của `ausmachen` → **Mach ... aus!**.

**Câu 87** · `dich_cau_dv`
* Đề: Dịch sang tiếng Việt: „Vergiss deinen Schlüssel nicht!“
* Đáp án: Đừng quên chìa khóa của bạn nhé! / Bạn đừng quên chìa khóa nhé!
* Dịch: Đừng quên chìa khóa của bạn nhé!
* Giải thích: Imperativ `du` của `vergessen` → **Vergiss**.

**Câu 88** · `dich_cau_dv`
* Đề: Dịch sang tiếng Việt: „Seien Sie bitte pünktlich!“
* Đáp án: Ngài vui lòng đúng giờ! / Ngài làm ơn hãy đúng giờ!
* Dịch: Ngài vui lòng đúng giờ!
* Giải thích: Imperativ `Sie` của `sein` là **Seien Sie**.

#### NHÓM 10: SẮP XẾP TỪ THÀNH CÂU (`sap_xep_cau` — Câu 89 → 98)

**Câu 89** · `sap_xep_cau`
* Đề: Sắp xếp: [darf | In der U-Bahn | nicht | man | rauchen]
* Đáp án: In der U-Bahn darf man nicht rauchen. / Man darf in der U-Bahn nicht rauchen.
* Dịch: Trong tàu điện ngầm người ta không được phép hút thuốc.
* Giải thích: Modalverb `darf` ở vị trí 2, `rauchen` cuối câu: **In der U-Bahn darf man nicht rauchen.**

**Câu 90** · `sap_xep_cau`
* Đề: Sắp xếp: [muss | Medikamente | Ich | einnehmen]
* Đáp án: Ich muss Medikamente einnehmen.
* Dịch: Tôi phải uống thuốc.
* Giải thích: `muss` ở vị trí 2, `einnehmen` cuối câu: **Ich muss Medikamente einnehmen.**

**Câu 91** · `sap_xep_cau`
* Đề: Sắp xếp: [dürfen | hier | Sie | telefonieren | nicht]
* Đáp án: Sie dürfen hier nicht telefonieren.
* Dịch: Ngài không được phép gọi điện ở đây.
* Giải thích: **Sie dürfen hier nicht telefonieren.**

**Câu 92** · `sap_xep_cau`
* Đề: Sắp xếp: [du | Musst | heute | machen | Hausaufgaben]
* Đáp án: Musst du heute Hausaufgaben machen?
* Dịch: Hôm nay bạn có phải làm bài tập về nhà không?
* Giải thích: Câu hỏi Ja/Nein: **Musst du heute Hausaufgaben machen?**

**Câu 93** · `sap_xep_cau`
* Đề: Sắp xếp: [Dürft | ins Kino | ihr | gehen]
* Đáp án: Dürft ihr ins Kino gehen?
* Dịch: Các bạn có được phép đi rạp chiếu phim không?
* Giải thích: **Dürft ihr ins Kino gehen?**

**Câu 94** · `sap_xep_cau`
* Đề: Sắp xếp: [die U-Bahn | Nehmt | Linie drei]
* Đáp án: Nehmt die U-Bahn Linie drei!
* Dịch: Các bạn hãy đi tàu điện ngầm tuyến số 3!
* Giải thích: Imperativ `ihr` đứng đầu câu: **Nehmt die U-Bahn Linie drei!**

**Câu 95** · `sap_xep_cau`
* Đề: Sắp xếp: [Sie | am Hauptbahnhof | Steigen | aus]
* Đáp án: Steigen Sie am Hauptbahnhof aus!
* Dịch: Ngài hãy xuống ở nhà ga trung tâm!
* Giải thích: Imperativ `Sie` động từ tách: **Steigen Sie am Hauptbahnhof aus!**

**Câu 96** · `sap_xep_cau`
* Đề: Sắp xếp: [deine Mutter | Ruf | an]
* Đáp án: Ruf deine Mutter an!
* Dịch: Hãy gọi điện cho mẹ của bạn đi!
* Giải thích: Imperativ `du` động từ tách: **Ruf deine Mutter an!**

**Câu 97** · `sap_xep_cau`
* Đề: Sắp xếp: [mir | Gib | die Butter | bitte]
* Đáp án: Gib mir bitte die Butter! / Bitte gib mir die Butter!
* Dịch: Làm ơn đưa cho tôi bơ với!
* Giải thích: **Gib mir bitte die Butter!**

**Câu 98** · `sap_xep_cau`
* Đề: Sắp xếp: [euch | Wascht | die Hände]
* Đáp án: Wascht euch die Hände!
* Dịch: Các em hãy rửa tay đi!
* Giải thích: **Wascht euch die Hände!**

#### NHÓM 11: PHÂN LOẠI `der / die / das` (`phan_loai_giong` — Câu 99 → 102)

**Câu 99** · `phan_loai_giong`
* Đề: Xếp 4 danh từ vào đúng mạo từ: Hauptbahnhof | U-Bahn | Medikament | Führerschein
* Đáp án: Hauptbahnhof = der; U-Bahn = die; Medikament = das; Führerschein = der
* Dịch: nhà ga trung tâm; tàu điện ngầm; thuốc; bằng lái xe.
* Giải thích: **der Hauptbahnhof**, **die U-Bahn**, **das Medikament**, **der Führerschein**.

**Câu 100** · `phan_loai_giong`
* Đề: Xếp 4 danh từ vào đúng mạo từ: Butter | Schild | Parkplatz | Bibliothek
* Đáp án: Butter = die; Schild = das; Parkplatz = der; Bibliothek = die
* Dịch: bơ; biển báo; bãi đỗ xe; thư viện.
* Giải thích: **die Butter**, **das Schild**, **der Parkplatz**, **die Bibliothek**.

**Câu 101** · `phan_loai_giong`
* Đề: Xếp 4 danh từ vào đúng mạo từ: Ausweis | Tablette | Krankenhaus | Ampel
* Đáp án: Ausweis = der; Tablette = die; Krankenhaus = das; Ampel = die
* Dịch: giấy tờ tùy thân; viên thuốc; bệnh viện; đèn giao thông.
* Giải thích: **der Ausweis**, **die Tablette**, **das Krankenhaus**, **die Ampel**.

**Câu 102** · `phan_loai_giong`
* Đề: Xếp 4 danh từ vào đúng mạo từ: Schlüssel | Regel | Verbot | Eingang
* Đáp án: Schlüssel = der; Regel = die; Verbot = das; Eingang = der
* Dịch: chìa khóa; quy tắc; lệnh cấm; lối vào.
* Giải thích: **der Schlüssel**, **die Regel**, **das Verbot**, **der Eingang**.

#### NHÓM 12: TÌM LỖI VÀ SỬA CÂU (`tim_loi_sai` — Câu 103 → 112)

**Câu 103** · `tim_loi_sai`
* Đề: Câu sai: „Ich darfe heute ins Kino gehen.“ Hãy sửa lại.
* Đáp án: Ich darf heute ins Kino gehen.
* Dịch: Hôm nay tôi được phép đi rạp chiếu phim.
* Giải thích: Ngôi `ich` của `dürfen` là **darf** (không thêm `-e`). Câu đúng: **Ich darf heute ins Kino gehen.**

**Câu 104** · `tim_loi_sai`
* Đề: Câu sai: „In der U-Bahn muss man nicht rauchen.“ (ý muốn nói: Cấm hút thuốc). Hãy sửa lại.
* Đáp án: In der U-Bahn darf man nicht rauchen.
* Dịch: Trong tàu điện ngầm người ta không được phép hút thuốc.
* Giải thích: Cấm đoán dùng **darf ... nicht**, không dùng `muss ... nicht`. Câu đúng: **In der U-Bahn darf man nicht rauchen.**

**Câu 105** · `tim_loi_sai`
* Đề: Câu sai: „Er musst heute viel arbeiten.“ Hãy sửa lại.
* Đáp án: Er muss heute viel arbeiten.
* Dịch: Hôm nay anh ấy phải làm việc nhiều.
* Giải thích: Ngôi `er` của `müssen` là **muss** (không có `-t`). Câu đúng: **Er muss heute viel arbeiten.**

**Câu 106** · `tim_loi_sai`
* Đề: Câu sai: „Ich muss nehme Medikamente ein.“ Hãy sửa lại.
* Đáp án: Ich muss Medikamente einnehmen.
* Dịch: Tôi phải uống thuốc.
* Giải thích: Đi với Modalverb, động từ tách không tách và đứng cuối câu dạng nguyên mẫu → **Ich muss Medikamente einnehmen.**

**Câu 107** · `tim_loi_sai`
* Đề: Câu sai: „Geb mir bitte die Butter!“ Hãy sửa lại.
* Đáp án: Gib mir bitte die Butter!
* Dịch: Làm ơn đưa cho tôi bơ với!
* Giải thích: `geben` đổi nguyên âm `e → i` ở Imperativ ngôi `du` → **Gib mir bitte die Butter!**

**Câu 108** · `tim_loi_sai`
* Đề: Câu sai: „Fähr bitte langsam!“ Hãy sửa lại.
* Đáp án: Fahr bitte langsam!
* Dịch: Làm ơn lái xe chậm thôi!
* Giải thích: Imperativ ngôi `du` bỏ Umlaut `ä` → **Fahr bitte langsam!**

**Câu 109** · `tim_loi_sai`
* Đề: Câu sai: „Machst deine Hausaufgaben!“ Hãy sửa lại.
* Đáp án: Mach deine Hausaufgaben!
* Dịch: Hãy làm bài tập về nhà đi!
* Giải thích: Imperativ ngôi `du` phải bỏ đuôi `-st` → **Mach deine Hausaufgaben!**

**Câu 110** · `tim_loi_sai`
* Đề: Câu sai: „Wart bitte auf mich!“ Hãy sửa lại.
* Đáp án: Warte bitte auf mich!
* Dịch: Làm ơn đợi mình nhé!
* Giải thích: Gốc `wart-` tận cùng `-t` phải thêm `-e` → **Warte bitte auf mich!**

**Câu 111** · `tim_loi_sai`
* Đề: Câu sai: „Bist bitte pünktlich!“ Hãy sửa lại.
* Đáp án: Sei bitte pünktlich!
* Dịch: Làm ơn hãy đúng giờ nhé!
* Giải thích: Ngoại lệ `sein` ở Imperativ ngôi `du` là **Sei** → **Sei bitte pünktlich!**

**Câu 112** · `tim_loi_sai`
* Đề: Câu sai: „Aussteigen Sie am Hauptbahnhof!“ Hãy sửa lại.
* Đáp án: Steigen Sie am Hauptbahnhof aus!
* Dịch: Ngài hãy xuống ở nhà ga trung tâm!
* Giải thích: Động từ tách ở Imperativ phải tách tiền tố `aus` xuống cuối câu → **Steigen Sie am Hauptbahnhof aus!**

#### NHÓM 13: ĐỌC HIỂU ĐÚNG / SAI — RICHTIG / FALSCH (`dung_sai` — Câu 113 → 118)

**Đoạn văn A** (hiển thị phía trên Câu 113–115):
> *„Am Samstag hat Jonas frei. Er muss nicht zur Schule gehen. Aber seine Mutter sagt: ‚Jonas, räum zuerst dein Zimmer auf und kauf bitte Brot beim Bäcker! Danach darfst du zwei Stunden Computer spielen.‘ Jonas macht alles schnell. Am Abend darf er auch mit seinen Freunden ins Kino gehen.“*
> **Dịch:** *„Thứ Bảy Jonas được nghỉ. Cậu ấy không cần phải đi học. Nhưng mẹ cậu nói: ‚Jonas, trước tiên con hãy dọn phòng và làm ơn mua bánh mì ở tiệm bánh nhé! Sau đó con được phép chơi máy tính hai tiếng.‘ Jonas làm mọi thứ thật nhanh. Buổi tối cậu ấy cũng được phép đi xem phim với bạn bè.“*

**Câu 113** · `dung_sai`
* Đề: Mệnh đề: „Jonas muss am Samstag zur Schule gehen.“
* Đáp án: Falsch
* Dịch: Thứ Bảy Jonas phải đi học.
* Giải thích: **Falsch** — đoạn văn viết *Er muss nicht zur Schule gehen*.

**Câu 114** · `dung_sai`
* Đề: Mệnh đề: „Jonas muss zuerst sein Zimmer aufräumen und Brot kaufen.“
* Đáp án: Richtig
* Dịch: Trước tiên Jonas phải dọn phòng và mua bánh mì.
* Giải thích: **Richtig** — mẹ cậu yêu cầu *räum zuerst dein Zimmer auf und kauf bitte Brot*.

**Câu 115** · `dung_sai`
* Đề: Mệnh đề: „Am Abend darf Jonas nicht ins Kino gehen.“
* Đáp án: Falsch
* Dịch: Buổi tối Jonas không được phép đi rạp chiếu phim.
* Giải thích: **Falsch** — câu cuối viết *Am Abend darf er auch mit seinen Freunden ins Kino gehen*.

**Đoạn văn B** (hiển thị phía trên Câu 116–118):
> *„Im Stadtkrankenhaus gibt es klare Regeln. Im ganzen Haus darf man nicht rauchen. In den Patientenzimmern darf man nicht laut telefonieren. Besucher müssen vor 20 Uhr das Krankenhaus verlassen. Die Ärzte sagen den Patienten: ‚Nehmen Sie Ihre Medikamente regelmäßig ein und bleiben Sie im Bett!‘“*
> **Dịch:** *„Trong bệnh viện thành phố có những nội quy rõ ràng. Trong toàn bộ tòa nhà không được phép hút thuốc. Trong phòng bệnh nhân không được phép gọi điện nói to. Khách thăm phải rời bệnh viện trước 20 giờ. Các bác sĩ dặn bệnh nhân: ‚Quý vị hãy uống thuốc đều đặn và ở trên giường nghỉ ngơi!‘“*

**Câu 116** · `dung_sai`
* Đề: Mệnh đề: „Im Krankenhaus darf man rauchen.“
* Đáp án: Falsch
* Dịch: Trong bệnh viện người ta được phép hút thuốc.
* Giải thích: **Falsch** — đoạn văn viết *Im ganzen Haus darf man nicht rauchen*.

**Câu 117** · `dung_sai`
* Đề: Mệnh đề: „Besucher müssen vor 20 Uhr gehen.“
* Đáp án: Richtig
* Dịch: Khách thăm phải rời đi trước 20 giờ.
* Giải thích: **Richtig** — trùng khớp với *Besucher müssen vor 20 Uhr das Krankenhaus verlassen*.

**Câu 118** · `dung_sai`
* Đề: Mệnh đề: „Die Patienten sollen ihre Medikamente regelmäßig einnehmen.“
* Đáp án: Richtig
* Dịch: Các bệnh nhân nên uống thuốc đều đặn.
* Giải thích: **Richtig** — bác sĩ yêu cầu *Nehmen Sie Ihre Medikamente regelmäßig ein!*.

#### NHÓM 14: SẮP XẾP HỘI THOẠI (`hoi_thoai_sap_xep` — Câu 119 → 122)

**Câu 119** · `hoi_thoai_sap_xep`
* Đề: Sắp xếp hội thoại. Tình huống: Xin phép chơi máy tính.
* Thứ tự đúng:
  1. Markus: „Mama, darf ich jetzt Computer spielen?“ — Mẹ ơi, bây giờ con có được chơi máy tính không?
  2. Mutter: „Hast du schon deine Hausaufgaben gemacht?“ — Con đã làm bài tập về nhà chưa?
  3. Markus: „Noch nicht, ich muss noch Mathe machen.“ — Vẫn chưa ạ, con còn phải làm môn Toán.
  4. Mutter: „Dann mach zuerst deine Hausaufgaben! Danach darfst du spielen.“ — Vậy trước tiên hãy làm bài tập đi! Sau đó con được phép chơi.
* Đáp án: 1 → 2 → 3 → 4
* Dịch: (như trên)
* Giải thích: Xin phép → mẹ hỏi bài tập → thừa nhận phải làm Toán → mẹ ra lệnh (`mach!`) rồi mới cho phép (`darfst`). Thứ tự 1 → 2 → 3 → 4.

**Câu 120** · `hoi_thoai_sap_xep`
* Đề: Sắp xếp hội thoại. Tình huống: Hỏi đường đi tàu điện ngầm.
* Thứ tự đúng:
  1. Tourist: „Entschuldigung, wie komme ich zum Hauptbahnhof?“ — Xin lỗi, tôi đi đến nhà ga trung tâm bằng cách nào ạ?
  2. Passant: „Nehmen Sie die U-Bahn Linie drei!“ — Ngài hãy đi tàu điện ngầm tuyến số 3!
  3. Tourist: „Und wo muss ich aussteigen?“ — Và tôi phải xuống ở đâu ạ?
  4. Passant: „Steigen Sie nach vier Stationen am Hauptbahnhof aus!“ — Ngài hãy xuống sau bốn trạm ở nhà ga trung tâm!
* Đáp án: 1 → 2 → 3 → 4
* Dịch: (như trên)
* Giải thích: Hỏi đường → chỉ tuyến tàu (`Nehmen Sie`) → hỏi trạm xuống (`muss ich`) → hướng dẫn xuống (`Steigen Sie ... aus`). Thứ tự 1 → 2 → 3 → 4.

**Câu 121** · `hoi_thoai_sap_xep`
* Đề: Sắp xếp hội thoại. Tình huống: Nội quy trong thư viện.
* Thứ tự đúng:
  1. Mitarbeiterin: „Entschuldigung, Frau Meier! Sie dürfen hier nicht telefonieren.“ — Xin lỗi bà Meier! Bà không được phép gọi điện ở đây.
  2. Frau Meier: „Oh, tut mir leid! Darf ich draußen telefonieren?“ — Ồ, tôi xin lỗi! Tôi có được phép gọi điện ở bên ngoài không?
  3. Mitarbeiterin: „Ja, vor der Tür dürfen Sie telefonieren.“ — Vâng, ở trước cửa bà được phép gọi điện.
  4. Frau Meier: „Danke, ich gehe sofort nach draußen.“ — Cảm ơn, tôi đi ra ngoài ngay đây.
* Đáp án: 1 → 2 → 3 → 4
* Dịch: (như trên)
* Giải thích: Nhắc nội quy (`dürfen nicht`) → xin lỗi và xin phép (`Darf ich`) → đồng ý → cảm ơn. Thứ tự 1 → 2 → 3 → 4.

**Câu 122** · `hoi_thoai_sap_xep`
* Đề: Sắp xếp hội thoại. Tình huống: Chuẩn bị bữa tối.
* Thứ tự đúng:
  1. Vater: „Kinder, wascht euch bitte die Hände! Das Essen ist fertig.“ — Các con ơi, làm ơn rửa tay đi! Bữa ăn xong rồi.
  2. Kinder: „Wir kommen sofort! Müssen wir noch den Tisch decken?“ — Chúng con ra ngay! Chúng con có phải dọn bàn nữa không?
  3. Vater: „Nein, der Tisch ist schon fertig. Aber gib mir bitte die Butter, Tim!“ — Không, bàn đã xong rồi. Nhưng làm ơn đưa cho bố bơ với, Tim!
  4. Tim: „Hier, bitte, Papa!“ — Của bố đây ạ!
* Đáp án: 1 → 2 → 3 → 4
* Dịch: (như trên)
* Giải thích: Gọi rửa tay (`wascht euch`) → hỏi có phải dọn bàn không → trả lời và nhờ lấy bơ (`gib mir`) → đưa bơ. Thứ tự 1 → 2 → 3 → 4.

#### NHÓM 15: 🆕 PHÂN LOẠI `dürfen` / `nicht dürfen` / `müssen` (`phan_loai_modal_ngu_canh` — Câu 123 → 128)

**Câu 123** · `phan_loai_modal_ngu_canh`
* Đề: Chọn đúng sắc thái cho 4 tình huống: a) Bị ốm → uống thuốc · b) Trong tàu điện ngầm → hút thuốc · c) Trẻ làm xong bài → chơi game · d) Tủ lạnh trống → đi mua sắm.
* Đáp án: a) müssen; b) nicht dürfen; c) dürfen; d) müssen
* Dịch: a) phải uống thuốc; b) cấm hút thuốc; c) được phép chơi game; d) phải đi mua sắm.
* Giải thích: a, d là bắt buộc (**müssen**); b là lệnh cấm (**nicht dürfen**); c là cho phép (**dürfen**).

**Câu 124** · `phan_loai_modal_ngu_canh`
* Đề: Chọn đúng sắc thái: a) Ở bệnh viện → nói chuyện điện thoại to · b) Đèn giao thông màu đỏ → dừng lại · c) Có bằng lái xe → lái ô tô · d) Ngày mai thi → ôn bài.
* Đáp án: a) nicht dürfen; b) müssen; c) dürfen; d) müssen
* Dịch: a) không được gọi điện to; b) phải dừng; c) được phép lái ô tô; d) phải ôn bài.
* Giải thích: a là cấm (**nicht dürfen**); b, d là bắt buộc (**müssen**); c là được phép (**dürfen**).

**Câu 125** · `phan_loai_modal_ngu_canh`
* Đề: Chọn đúng sắc thái: a) Trong bảo tàng (có biển cấm máy ảnh) → chụp ảnh · b) Đi tàu điện → mua vé · c) Xin phép mở cửa sổ · d) Trên đường có biển cấm đỗ xe → đỗ xe.
* Đáp án: a) nicht dürfen; b) müssen; c) dürfen; d) nicht dürfen
* Dịch: a) cấm chụp ảnh; b) phải mua vé; c) xin phép mở cửa; d) cấm đỗ xe.
* Giải thích: a, d là cấm (**nicht dürfen**); b là nghĩa vụ (**müssen**); c là xin phép (**dürfen**).

**Câu 126** · `phan_loai_modal_ngu_canh`
* Đề: Chọn đúng sắc thái: a) Học sinh trong giờ kiểm tra → dùng điện thoại · b) Bị sốt cao → ở nhà nghỉ · c) Đủ 18 tuổi → tự quyết định · d) 22 giờ đêm ở chung cư → mở nhạc to.
* Đáp án: a) nicht dürfen; b) müssen; c) dürfen; d) nicht dürfen
* Dịch: a) cấm dùng điện thoại; b) phải ở nhà; c) được phép; d) cấm mở nhạc to.
* Giải thích: a, d là cấm (**nicht dürfen**); b là cần thiết (**müssen**); c là được phép (**dürfen**).

**Câu 127** · `phan_loai_modal_ngu_canh`
* Đề: Chọn đúng sắc thái: a) Muốn qua biên giới → mang hộ chiếu · b) Xin phép ngồi vào ghế trống · c) Chưa có bằng lái → lái xe · d) Trong thư viện → ăn uống.
* Đáp án: a) müssen; b) dürfen; c) nicht dürfen; d) nicht dürfen
* Dịch: a) phải mang hộ chiếu; b) xin phép ngồi; c) cấm lái xe; d) cấm ăn uống.
* Giải thích: a là bắt buộc (**müssen**); b là xin phép (**dürfen**); c, d là cấm (**nicht dürfen**).

**Câu 128** · `phan_loai_modal_ngu_canh`
* Đề: Chọn đúng sắc thái: a) Phòng bừa bộn → dọn phòng · b) Cuối tuần được bố mẹ cho đi xem phim · c) Ở trạm xăng → hút thuốc · d) Hết tiền mặt → đi rút tiền.
* Đáp án: a) müssen; b) dürfen; c) nicht dürfen; d) müssen
* Dịch: a) phải dọn phòng; b) được phép đi xem phim; c) cấm hút thuốc; d) phải đi rút tiền.
* Giải thích: a, d là bắt buộc (**müssen**); b là cho phép (**dürfen**); c là cấm (**nicht dürfen**).

#### NHÓM 16: 🆕 CHIA IMPERATIV 3 NGÔI (`chuyen_doi_imperativ` — Câu 129 → 136)

**Câu 129** · `chuyen_doi_imperativ`
* Đề: Chia Imperativ của **gehen** (đi) cho `[1] du`, `[2] ihr`, `[3] Sie`.
* Đáp án: [1] Geh; [2] Geht; [3] Gehen Sie
* Dịch: Hãy đi! (`du / ihr / Sie`).
* Giải thích: `gehen`: `du` → **Geh**, `ihr` → **Geht**, `Sie` → **Gehen Sie**.

**Câu 130** · `chuyen_doi_imperativ`
* Đề: Chia Imperativ của **nehmen** (lấy, đi phương tiện) cho `[1] du`, `[2] ihr`, `[3] Sie`.
* Đáp án: [1] Nimm; [2] Nehmt; [3] Nehmen Sie
* Dịch: Hãy lấy / đi! (`du / ihr / Sie`).
* Giải thích: `nehmen` đổi `e → i` ở `du` → **Nimm**; `ihr` → **Nehmt**; `Sie` → **Nehmen Sie**.

**Câu 131** · `chuyen_doi_imperativ`
* Đề: Chia Imperativ của **geben** (đưa, cho) cho `[1] du`, `[2] ihr`, `[3] Sie`.
* Đáp án: [1] Gib; [2] Gebt; [3] Geben Sie
* Dịch: Hãy đưa! (`du / ihr / Sie`).
* Giải thích: `geben` đổi `e → i` ở `du` → **Gib**; `ihr` → **Gebt**; `Sie` → **Geben Sie**.

**Câu 132** · `chuyen_doi_imperativ`
* Đề: Chia Imperativ của **waschen** (rửa) cho `[1] du`, `[2] ihr`, `[3] Sie`.
* Đáp án: [1] Wasch; [2] Wascht; [3] Waschen Sie
* Dịch: Hãy rửa! (`du / ihr / Sie`).
* Giải thích: `waschen` bỏ Umlaut ở `du` → **Wasch**; `ihr` → **Wascht**; `Sie` → **Waschen Sie**.

**Câu 133** · `chuyen_doi_imperativ`
* Đề: Chia Imperativ của **warten** (đợi) cho `[1] du`, `[2] ihr`, `[3] Sie`.
* Đáp án: [1] Warte; [2] Wartet; [3] Warten Sie
* Dịch: Hãy đợi! (`du / ihr / Sie`).
* Giải thích: Gốc `wart-` thêm `-e` ở `du` → **Warte**; `ihr` → **Wartet**; `Sie` → **Warten Sie**.

**Câu 134** · `chuyen_doi_imperativ`
* Đề: Chia Imperativ của **helfen** (giúp đỡ) cho `[1] du`, `[2] ihr`, `[3] Sie`.
* Đáp án: [1] Hilf; [2] Helft; [3] Helfen Sie
* Dịch: Hãy giúp! (`du / ihr / Sie`).
* Giải thích: `helfen` đổi `e → i` ở `du` → **Hilf**; `ihr` → **Helft**; `Sie` → **Helfen Sie**.

**Câu 135** · `chuyen_doi_imperativ`
* Đề: Chia Imperativ của **sein** (hãy là) cho `[1] du`, `[2] ihr`, `[3] Sie`.
* Đáp án: [1] Sei; [2] Seid; [3] Seien Sie
* Dịch: Hãy là! (`du / ihr / Sie`).
* Giải thích: Ngoại lệ `sein`: `du` → **Sei**, `ihr` → **Seid**, `Sie` → **Seien Sie**.

**Câu 136** · `chuyen_doi_imperativ`
* Đề: Chia Imperativ của **fahren** (lái xe, đi xe) cho `[1] du`, `[2] ihr`, `[3] Sie`.
* Đáp án: [1] Fahr; [2] Fahrt; [3] Fahren Sie
* Dịch: Hãy lái xe / đi xe! (`du / ihr / Sie`).
* Giải thích: `fahren` bỏ Umlaut ở `du` → **Fahr**; `ihr` → **Fahrt**; `Sie` → **Fahren Sie**.

#### NHÓM 17: 🆕 NHÌN BIỂN BÁO SVG CHỌN CÂU ĐÚNG (`nhin_bien_bao_chon_cau` — Câu 137 → 142)

**Câu 137** · `nhin_bien_bao_chon_cau`
* Đề: Biển báo SVG: Điếu thuốc bị gạch chéo đỏ. Chọn câu đúng:
* Lựa chọn: A. Hier muss man rauchen. | B. Hier darf man nicht rauchen. | C. Hier muss man nicht rauchen. | D. Hier darf man rauchen.
* Đáp án: B. Hier darf man nicht rauchen.
* Dịch: Ở đây người ta không được phép hút thuốc.
* Giải thích: Biển cấm hút thuốc → **Hier darf man nicht rauchen.**

**Câu 138** · `nhin_bien_bao_chon_cau`
* Đề: Biển báo SVG: Chiếc máy ảnh bị gạch chéo đỏ. Chọn câu đúng:
* Lựa chọn: A. Hier darf man nicht fotografieren. | B. Hier muss man fotografieren. | C. Hier darf man fotografieren. | D. Hier muss man nicht fotografieren.
* Đáp án: A. Hier darf man nicht fotografieren.
* Dịch: Ở đây người ta không được phép chụp ảnh.
* Giải thích: Biển cấm chụp ảnh → **Hier darf man nicht fotografieren.**

**Câu 139** · `nhin_bien_bao_chon_cau`
* Đề: Biển báo SVG: Chiếc điện thoại bị gạch chéo đỏ. Chọn câu đúng:
* Lựa chọn: A. Hier darf man telefonieren. | B. Hier muss man telefonieren. | C. Hier darf man nicht telefonieren. | D. Hier muss man nicht telefonieren.
* Đáp án: C. Hier darf man nicht telefonieren.
* Dịch: Ở đây người ta không được phép gọi điện thoại.
* Giải thích: Biển cấm gọi điện → **Hier darf man nicht telefonieren.**

**Câu 140** · `nhin_bien_bao_chon_cau`
* Đề: Biển báo SVG: Chữ `P` bị gạch chéo đỏ (cấm đỗ xe). Chọn câu đúng:
* Lựa chọn: A. Hier darf man parken. | B. Hier muss man parken. | C. Hier muss man nicht parken. | D. Hier darf man nicht parken.
* Đáp án: D. Hier darf man nicht parken.
* Dịch: Ở đây người ta không được phép đỗ xe.
* Giải thích: Biển cấm đỗ xe → **Hier darf man nicht parken.**

**Câu 141** · `nhin_bien_bao_chon_cau`
* Đề: Biển báo SVG: Đèn giao thông đang bật màu đỏ. Chọn câu đúng:
* Lựa chọn: A. Bei Rot darf man gehen. | B. Bei Rot muss man warten. | C. Bei Rot muss man nicht warten. | D. Bei Rot darf man nicht warten.
* Đáp án: B. Bei Rot muss man warten.
* Dịch: Khi đèn đỏ người ta phải dừng chờ.
* Giải thích: Đèn đỏ bắt buộc dừng chờ → **Bei Rot muss man warten.**

**Câu 142** · `nhin_bien_bao_chon_cau`
* Đề: Biển báo SVG: Biển màu xanh lá hình trẻ em chơi bóng (khu vực được phép chơi). Chọn câu đúng:
* Lựa chọn: A. Hier dürfen die Kinder nicht spielen. | B. Hier müssen die Kinder nicht spielen. | C. Hier dürfen die Kinder spielen. | D. Hier darf man nicht spielen.
* Đáp án: C. Hier dürfen die Kinder spielen.
* Dịch: Ở đây bọn trẻ được phép chơi.
* Giải thích: Biển cho phép → **Hier dürfen die Kinder spielen.**

#### NHÓM 18: 🆕 VIẾT LẠI CÂU TỔNG HỢP (`viet_lai_cau_modal_imperativ` — Câu 143 → 150)

**Câu 143** · `viet_lai_cau_modal_imperativ`
* Đề: Thêm Modalverb `dürfen` vào câu: „Die Kinder spielen im Garten.“
* Đáp án: Die Kinder dürfen im Garten spielen.
* Dịch: Bọn trẻ được phép chơi trong vườn.
* Giải thích: `dürfen` ở vị trí 2, `spielen` nguyên mẫu cuối câu → **Die Kinder dürfen im Garten spielen.**

**Câu 144** · `viet_lai_cau_modal_imperativ`
* Đề: Thêm Modalverb `müssen` vào câu: „Ich nehme Medikamente ein.“
* Đáp án: Ich muss Medikamente einnehmen.
* Dịch: Tôi phải uống thuốc.
* Giải thích: `muss` ở vị trí 2, `einnehmen` viết liền cuối câu → **Ich muss Medikamente einnehmen.**

**Câu 145** · `viet_lai_cau_modal_imperativ`
* Đề: Chuyển sang câu Imperativ ngôi `du`: „Du kaufst bitte Brot.“
* Đáp án: Kauf bitte Brot! / Kaufe bitte Brot!
* Dịch: Làm ơn mua bánh mì nhé!
* Giải thích: Bỏ `du` và `-st` → **Kauf bitte Brot!**

**Câu 146** · `viet_lai_cau_modal_imperativ`
* Đề: Chuyển sang câu Imperativ ngôi `du`: „Du rufst deine Mutter an.“
* Đáp án: Ruf deine Mutter an!
* Dịch: Hãy gọi điện cho mẹ của bạn đi!
* Giải thích: Bỏ `du` và `-st`, giữ tiền tố `an` cuối câu → **Ruf deine Mutter an!**

**Câu 147** · `viet_lai_cau_modal_imperativ`
* Đề: Chuyển sang câu Imperativ ngôi `du`: „Du gibst mir bitte die Butter.“
* Đáp án: Gib mir bitte die Butter!
* Dịch: Làm ơn đưa cho tôi bơ với!
* Giải thích: `gibst` bỏ `du` và `-st` (giữ `i`) → **Gib mir bitte die Butter!**

**Câu 148** · `viet_lai_cau_modal_imperativ`
* Đề: Chuyển sang câu Imperativ ngôi `ihr`: „Ihr nehmt die U-Bahn Linie drei.“
* Đáp án: Nehmt die U-Bahn Linie drei!
* Dịch: Các bạn hãy đi tàu điện ngầm tuyến số 3!
* Giải thích: Bỏ `ihr` → **Nehmt die U-Bahn Linie drei!**

**Câu 149** · `viet_lai_cau_modal_imperativ`
* Đề: Chuyển sang câu Imperativ ngôi `Sie`: „Sie steigen am Hauptbahnhof aus.“
* Đáp án: Steigen Sie am Hauptbahnhof aus!
* Dịch: Ngài hãy xuống ở nhà ga trung tâm!
* Giải thích: Đảo `Steigen Sie` lên đầu, giữ `aus` cuối câu → **Steigen Sie am Hauptbahnhof aus!**

**Câu 150** · `viet_lai_cau_modal_imperativ`
* Đề: Chuyển sang câu cấm dùng `nicht dürfen`: „Man raucht hier.“
* Đáp án: Man darf hier nicht rauchen. / Hier darf man nicht rauchen.
* Dịch: Ở đây người ta không được phép hút thuốc.
* Giải thích: Cấm đoán dùng `darf ... nicht` → **Man darf hier nicht rauchen.**

---

## PHẦN 4: BỘ SINH ĐỀ NGẪU NHIÊN KHÔNG GIỚI HẠN (`SINGLE SOURCE OF TRUTH`)

### 4.1. Nguyên tắc sinh đề
1. Mỗi lần bấm **"Đổi bộ đề ngẫu nhiên mới"**, hệ thống sinh đủ **150 câu** theo đúng phân bổ 18 dạng của Bảng 3.1.
2. **Không trùng lặp** trong cùng 1 bộ đề, **không trùng 150 câu cố định**, và **không trùng câu của Bài 1–17**.
3. Mọi câu hỏi, đáp án, bản dịch, giải thích và `speak_text` phải sinh từ **cùng một đối tượng dữ liệu** qua các hàm lõi dưới đây.

### 4.2. Các hàm lõi chuẩn hóa (`Single Source of Truth`)

```python
# 1. Bảng chia Modalverben dürfen / müssen
MODAL_TABLE = {
    "dürfen": {"ich": "darf", "du": "darfst", "er": "darf", "wir": "dürfen", "ihr": "dürft", "sie": "dürfen", "Sie": "dürfen"},
    "müssen": {"ich": "muss", "du": "musst", "er": "muss", "wir": "müssen", "ihr": "müsst", "sie": "müssen", "Sie": "müssen"},
}

# 2. Bảng Imperativ chuẩn (du, ihr, Sie)
IMPERATIV_TABLE = {
    "gehen": ("Geh", "Geht", "Gehen Sie"),
    "nehmen": ("Nimm", "Nehmt", "Nehmen Sie"),
    "kaufen": ("Kauf", "Kauft", "Kaufen Sie"),
    "machen": ("Mach", "Macht", "Machen Sie"),
    "fragen": ("Frag", "Fragt", "Fragen Sie"),
    "waschen": ("Wasch", "Wascht", "Waschen Sie"),
    "geben": ("Gib", "Gebt", "Geben Sie"),
    "helfen": ("Hilf", "Helft", "Helfen Sie"),
    "warten": ("Warte", "Wartet", "Warten Sie"),
    "öffnen": ("Öffne", "Öffnet", "Öffnen Sie"),
    "fahren": ("Fahr", "Fahrt", "Fahren Sie"),
    "schlafen": ("Schlaf", "Schlaft", "Schlafen Sie"),
    "lesen": ("Lies", "Lest", "Lesen Sie"),
    "vergessen": ("Vergiss", "Vergesst", "Vergessen Sie"),
    "sein": ("Sei", "Seid", "Seien Sie"),
}
```

### 4.3. Các Engine sinh đề Bài 18

| Mã | Tên Engine | Dạng bài sinh ra | Ràng buộc bắt buộc |
| :-: | :--- | :--- | :--- |
| **E1** | **Modalverb Engine** | `trac_nghiem`, `dien_khuyet`, `dien_tao_cau`, `phan_loai_modal_ngu_canh`, `nhin_bien_bao_chon_cau`, `tim_loi_sai` | Dùng `MODAL_TABLE`; tách rõ ngữ cảnh cấm (`nicht dürfen`) vs không bắt buộc (`nicht müssen`); động từ chính luôn ở cuối câu dạng nguyên mẫu. |
| **E2** | **Imperativ Engine** | `trac_nghiem`, `dien_khuyet`, `dien_tao_cau`, `chuyen_doi_imperativ`, `viet_lai_cau_modal_imperativ`, `sap_xep_cau`, `tim_loi_sai` | Dùng `IMPERATIV_TABLE`; tự động tách tiền tố với động từ tách (`anrufen`, `aussteigen`, `aufräumen`, `einsteigen`, `aufmachen`). |
| **E3** | **Arena Extension** | Đấu trường | **Chỉ thêm** 20 câu hỗn hợp Bài 18 (7 `dürfen/nicht dürfen`, 6 `müssen`, 7 `Imperativ`) vào kho Đấu trường, giữ nguyên toàn bộ câu cũ. |

---

## PHẦN 5: KIỂM THỬ TOÀN DIỆN & QA ZERO-BUG (`verify_lesson18_qa.py`)

> **Yêu cầu bắt buộc:** Sau khi code xong, Antigravity IDE phải viết và chạy `verify_lesson18_qa.py`, sửa toàn bộ lỗi cho đến khi 100% test đạt, rồi dán báo cáo theo mẫu Mục 5.2.

### 5.1. Danh sách test tự động bắt buộc
1. `test_zero_regression`: Lưu băm SHA-256 toàn bộ `seed_a1_b*.py` cũ (Bài 1–17) trước khi code; sau khi code 100% file cũ không đổi; `git diff --numstat` trên `verbs_db.js`, `lexikon_db.js`, `arena_generator.py` có số dòng xóa = 0.
2. `test_150_unique_questions`: Đúng 150 câu (mã 1–150), phân bổ đúng `16,16,6,6,8,10,10,8,8,10,4,10,6,4,6,8,6,8`, **0 câu trùng lặp** sau chuẩn hóa.
3. `test_translation_and_explanation`: 100% câu hỏi, thẻ từ vựng, thẻ động từ, đoạn văn có bản dịch tiếng Việt không rỗng; mỗi `Giải thích` chứa đúng chuỗi đáp án.
4. `test_tts_clean`: 100% `speak_text` không rỗng, không chứa `___`, `[1]`, `→`, `↔`, chữ số, emoji, hay chữ tiếng Việt có dấu.
5. `test_grammar_helpers`: Kiểm tra 100% hàm `MODAL_TABLE`, `IMPERATIV_TABLE` và đối chiếu chéo với 150 câu cố định + 5.000 câu sinh ngẫu nhiên.
6. `test_ui_18_chips_and_layout`: 18 chip bộ lọc tăng dần theo STT, nhãn `Đủ 18 Dạng` tính động, tiêu đề danh mục trái không bị che ở 360px và 1280px, không có iframe/link YouTube.

### 5.2. Mẫu báo cáo QA bắt buộc dán vào phản hồi sau khi hoàn thành

```
BÁO CÁO QA BÀI 18
- Số câu hỏi: 150 / 150 (18 dạng: 16,16,6,6,8,10,10,8,8,10,4,10,6,4,6,8,6,8)   [ĐẠT/KHÔNG ĐẠT]
- Câu trùng nhau: 0                                                          [ĐẠT/KHÔNG ĐẠT]
- Thẻ danh từ thêm mới / bỏ qua vì trùng: X / Y
- Thẻ động từ thêm mới / bỏ qua vì trùng: X / Y
- test_grammar_helpers (dürfen, nicht dürfen, müssen, Imperativ 3 ngôi)      [ĐẠT/KHÔNG ĐẠT]
- Test TTS sạch 100% nút 🔊 (không ký tự thừa, không đọc chữ số)             [ĐẠT/KHÔNG ĐẠT]
- Chip bộ lọc tăng dần theo STT, nhãn "Đủ 18 Dạng" tính động                 [ĐẠT/KHÔNG ĐẠT]
- Tiêu đề danh mục không bị che (360px và 1280px)                            [ĐẠT/KHÔNG ĐẠT]
- Bộ sinh ngẫu nhiên: 200 bộ không trùng, 5.000 câu đúng                     [ĐẠT/KHÔNG ĐẠT]
- Zero-Regression (băm bài cũ 1–17, git diff không xóa dòng, lesson_order)   [ĐẠT/KHÔNG ĐẠT]
- Giao diện các bài cũ (Bài 1–17) vẫn chạy đúng                              [ĐẠT/KHÔNG ĐẠT]
- Các lỗi đã phát hiện và đã sửa: (liệt kê)
```