# ĐẶC TẢ KỸ THUẬT VÀ NỘI DUNG: BÀI 16 — "ÔN TẬP A1" (§8 + §9)
## Wegbeschreibung · Modalverben (wollen, müssen, können) · Perfekt (haben / sein & Partizip II)
### 150 bài tập · 18 dạng · QA Zero-Bug

**Gửi Antigravity IDE,**
Đây là tài liệu đặc tả **duy nhất và đầy đủ** để xây dựng **Bài 16** (lý thuyết, từ vựng, 150 bài tập cố định, bộ sinh đề ngẫu nhiên và bộ kiểm thử tự động). **Hãy đọc kỹ từng mục và tuân thủ tuyệt đối.** Toàn bộ lý thuyết, 150 câu hỏi, lựa chọn, đáp án, bản dịch tiếng Việt và giải thích đã được soạn sẵn ở Phần 1–3; **Antigravity IDE chỉ thực hiện phần code**, không tự ý rút gọn lý thuyết, không tự đổi nghĩa, không tự bỏ câu hay thêm câu ngoài đặc tả (trừ bộ sinh ngẫu nhiên tuân thủ chặt chẽ Phần 4).

---

## CHỈ THỊ TỐI CAO (ĐỌC TRƯỚC KHI LÀM BẤT CỨ ĐIỀU GÌ)

### 0.1. Cô lập dữ liệu — TUYỆT ĐỐI KHÔNG ĐỘNG VÀO BÀI CŨ
1. **Tuyệt đối không sửa, không xóa, không ghi đè** bất kỳ bài học nào đã có trên web (từ Bài 1 đến Bài 15: nội dung, câu hỏi, từ vựng, động từ, tiến độ người dùng, EXP, huy hiệu, bộ lọc, Đấu trường).
2. Chỉ **tạo mới** các file / dữ liệu của Bài 16 và **chỉ thêm dòng** (additive) vào `verbs_db.js`, `lexikon_db.js`, `arena_generator.py`. Cấm xóa dòng, cấm đổi tên khóa cũ.
3. Nếu cần bổ sung component cho 4 dạng bài mới của Bài 16, chỉ thêm mới theo kiểu mở rộng, không làm thay đổi hành vi của các dạng bài đang dùng ở các bài cũ.

### 0.2. Chốt số thứ tự bài trước khi code
1. Liệt kê toàn bộ bài hiện có và `lesson_order` của chúng.
2. Nếu đã tồn tại bài mang tên "Bài 16" với nội dung khác → **DỪNG, không ghi đè**, báo cho người dùng chờ quyết định.
3. Nếu chưa có → tạo Bài 16 với `lesson_order` = **số kế tiếp sau bài cuối cùng hiện có**.
   - File seed: `lessons/a1/seed_a1_b16.py`
   - File sơ đồ SVG: `static/js/on_tap_a1_b16_svg.js` (V1–V5)
   - Tiêu đề hiển thị: **`Bài 16: Ôn tập A1 — Wegbeschreibung, Modalverben (wollen, müssen, können) & Perfekt (haben / sein)`**
   - Tiêu đề ở danh mục trái phải **tự xuống dòng gọn gàng**, không bị huy hiệu "Đã xong" hoặc "150 câu" che khuất.

### 0.3. Quy tắc bắt buộc chống lặp lại lỗi cũ (ZERO-BUG)
1. **Không chèn link hay iframe YouTube** vào web.
2. **Dịch nghĩa chuẩn & đầy đủ 100%:** Mọi câu tiếng Đức (trong bảng lý thuyết, ví dụ từ vựng, đoạn đọc hiểu, 150 câu bài tập) đều phải có **bản dịch tiếng Việt chính xác, sát ngữ cảnh**, không để trống, không dịch đáp án lạc đề.
3. **Voice `de-DE` sạch 100%:** Mọi nút 🔊 phải có `speak_text` là **chuỗi tiếng Đức hoàn chỉnh, sạch** (không chứa `___`, `[1]`, `→`, `↔`, `:`, `/`, emoji, tiếng Việt). Với câu điền khuyết, nút 🔊 sau khi làm bài phải đọc **câu đã điền đầy đủ đáp án**.
4. **Ví dụ khớp thẻ từ vựng:** Ví dụ của thẻ danh từ phải chứa **chính danh từ đó** (hoặc số nhiều của nó). Ví dụ của thẻ động từ phải chứa **một dạng chia đúng** (Präsens hoặc Perfekt) của chính động từ đó.
5. **Giải thích khớp đáp án:** Phần giải thích **luôn chứa đáp án đúng**, không mâu thuẫn với đáp án.
6. **UI bộ lọc & tab:** 18 chip bộ lọc sắp **tăng dần theo STT bảng 3.1**, số lượng trong ngoặc khớp dữ liệu thật; nhãn tab bài tập tính động (**`Đủ 18 Dạng`**).
7. Bắt buộc chạy `verify_lesson16_qa.py` (Phần 5) và **dán báo cáo kết quả** trước khi báo hoàn thành.

### 0.4. Chuẩn hóa nội dung bảng giảng (ghi chú rõ trong lý thuyết)
| # | Trên bảng giảng | Chuẩn dùng trong web | Ghi chú |
| :-: | :--- | :--- | :--- |
| 1 | *„zur Kreuzung rechts“* | **„an der Kreuzung rechts“** (hoặc *„bis zur Kreuzung, dann rechts“*) | Trong tiếng Đức chuẩn, "ở ngã tư rẽ phải" dùng `an der Kreuzung rechts`. Ghi chú cả cách nói ngắn *bis zur Kreuzung*. |
| 2 | *„Jan und Jeny“* | **„Jan und Jenny“** | Chuẩn hóa chính tả tên riêng. |
| 3 | *„fotografieren → fotografiert“* | Nhấn mạnh quy tắc đuôi **`-ieren` KHÔNG thêm `ge-`** | Rất dễ sai thành *gefotografiert*. |
| 4 | *„arbeiten → gearbeitet“* | Nhấn mạnh quy tắc gốc tận cùng **`-t / -d` thêm `-et`** | Tránh viết sai thành *gearbeitt*. |
| 5 | *„müssen“* ngôi `ihr`: **`müsst`** | Phân biệt `du musst` (không Umlaut) và `ihr müsst` (có Umlaut `ü`) | Nhắc rõ trong bảng chia Modalverben. |

---

## PHẦN 1: DỮ LIỆU TỪ VỰNG (`verbs_db.js`, `lexikon_db.js`) — CHỈ THÊM, KHÔNG SỬA

> Nếu một thẻ **đã tồn tại** ở bài trước: **bỏ qua**, không tạo thẻ trùng, không sửa thẻ cũ (ghi vào báo cáo QA: *"bỏ qua vì trùng"*).

### 1.1. 20 thẻ động từ trọng tâm (`verbs_db`)
Cột "Chia (Präsens)" liệt kê 6 ngôi: **ich / du / er·sie·es / wir / ihr / sie·Sie**.
| STT | Động từ | Nhóm | Nghĩa | Chia (Präsens) | Perfekt (Trợ ĐT + PII) | Ví dụ (🔊) | Dịch ví dụ |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | **wollen** | Modal | muốn | will / willst / will / wollen / wollt / wollen | hat gewollt | „Mein Bruder will in Berlin studieren.“ | Anh trai tôi muốn học đại học ở Berlin. |
| 2 | **müssen** | Modal | phải | muss / musst / muss / müssen / müsst / müssen | hat gemusst | „Wir müssen heute früh aufstehen.“ | Hôm nay chúng tôi phải dậy sớm. |
| 3 | **können** | Modal | có thể | kann / kannst / kann / können / könnt / können | hat gekonnt | „Kannst du mir bitte helfen?“ | Bạn có thể giúp tôi không? |
| 4 | **machen** | Quy tắc | làm | mache / machst / macht / machen / macht / machen | hat gemacht | „Julia hat eine Prüfung gemacht.“ | Julia đã làm một bài kiểm tra. |
| 5 | **arbeiten** | Quy tắc (-t) | làm việc | arbeite / arbeitest / arbeitet / arbeiten / arbeitet / arbeiten | hat gearbeitet | „Ich habe bei einer Bank gearbeitet.“ | Tôi đã làm việc tại một ngân hàng. |
| 6 | **lernen** | Quy tắc | học | lerne / lernst / lernt / lernen / lernt / lernen | hat gelernt | „Hannes hat gestern Englisch gelernt.“ | Hôm qua Hannes đã học tiếng Anh. |
| 7 | **hören** | Quy tắc | nghe | höre / hörst / hört / hören / hört / hören | hat gehört | „Hast du heute Musik gehört?“ | Hôm nay bạn có nghe nhạc không? |
| 8 | **fotografieren** | Đuôi -ieren | chụp ảnh | fotografiere / fotografierst / fotografiert / fotografieren / fotografiert / fotografieren | hat fotografiert | „Frau Müller hat die Blumen fotografiert.“ | Bà Müller đã chụp ảnh những bông hoa. |
| 9 | **studieren** | Đuôi -ieren | học đại học | studiere / studierst / studiert / studieren / studiert / studieren | hat studiert | „Meine Schwester hat in München studiert.“ | Chị gái tôi đã học đại học ở München. |
| 10 | **wiederholen** | Không tách | nhắc lại | wiederhole / wiederholst / wiederholt / wiederholen / wiederholt / wiederholen | hat wiederholt | „Können Sie das bitte wiederholen?“ | Ngài có thể nhắc lại điều đó không? |
| 11 | **gehen** | BQT (sein) | đi (bộ) | gehe / gehst / geht / gehen / geht / gehen | ist gegangen | „Ich bin gestern ins Kino gegangen.“ | Hôm qua tôi đã đi xem phim. |
| 12 | **fahren** | BQT (sein) | đi (xe), lái xe | fahre / fährst / fährt / fahren / fahrt / fahren | ist gefahren | „Wir sind nach Hamburg gefahren.“ | Chúng tôi đã đi đến Hamburg. |
| 13 | **laufen** | BQT (sein) | chạy, đi bộ | laufe / läufst / läuft / laufen / lauft / laufen | ist gelaufen | „Die Kinder sind zur Schule gelaufen.“ | Bọn trẻ đã chạy đến trường. |
| 14 | **kommen** | BQT (sein) | đến | komme / kommst / kommt / kommen / kommt / kommen | ist gekommen | „Wann bist du nach Deutschland gekommen?“ | Bạn đã đến Đức khi nào? |
| 15 | **essen** | BQT (haben) | ăn | esse / isst / isst / essen / esst / essen | hat gegessen | „Herr Meier hat einen Kuchen gegessen.“ | Ông Meier đã ăn một chiếc bánh ngọt. |
| 16 | **finden** | BQT (haben) | tìm thấy | finde / findest / findet / finden / findet / finden | hat gefunden | „Sie hat ihre Brille gefunden.“ | Cô ấy đã tìm thấy chiếc kính của mình. |
| 17 | **sprechen** | BQT (haben) | nói chuyện | spreche / sprichst / spricht / sprechen / sprecht / sprechen | hat gesprochen | „Wir haben mit Julia gesprochen.“ | Chúng tôi đã nói chuyện với Julia. |
| 18 | **lesen** | BQT (haben) | đọc | lese / liest / liest / lesen / lest / lesen | hat gelesen | „Das Mädchen hat das Buch gelesen.“ | Cô bé đã đọc quyển sách. |
| 19 | **schlafen** | BQT (haben) | ngủ | schlafe / schläfst / schläft / schlafen / schlaft / schlafen | hat geschlafen | „Haben Sie gut geschlafen?“ | Ngài có ngủ ngon không? |
| 20 | **geben** | BQT (haben) | đưa, cho | gebe / gibst / gibt / geben / gebt / geben | hat gegeben | „Hast du dem Lehrer den Test gegeben?“ | Bạn đã nộp bài kiểm tra cho thầy giáo chưa? |

### 1.2. 40 thẻ danh từ (`lexikon_db`) — 2 chủ đề, mỗi chủ đề 20 thẻ

#### Chủ đề A: Chỉ đường & Địa điểm trong thành phố (20 thẻ)
| STT | Mạo từ + Danh từ | Số nhiều | Nghĩa | Ví dụ (🔊) | Dịch ví dụ |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 1 | **die Kreuzung** | die Kreuzungen | ngã tư | „An der Kreuzung gehen Sie rechts.“ | Ở ngã tư ngài rẽ phải. |
| 2 | **die Brücke** | die Brücken | cây cầu | „Gehen Sie geradeaus über die Brücke.“ | Ngài đi thẳng qua cây cầu. |
| 3 | **die Straße** | die Straßen | con đường | „Nehmen Sie die zweite Straße rechts.“ | Ngài rẽ vào con đường thứ hai bên phải. |
| 4 | **die Ampel** | die Ampeln | đèn giao thông | „An der Ampel gehen Sie links.“ | Ở đèn giao thông ngài rẽ trái. |
| 5 | **der Bahnhof** | die Bahnhöfe | nhà ga | „Entschuldigung, wo ist der Bahnhof?“ | Xin lỗi, nhà ga ở đâu ạ? |
| 6 | **der Park** | die Parks | công viên | „Da vorne ist der Park.“ | Phía trước là công viên. |
| 7 | **das Kino** | die Kinos | rạp chiếu phim | „Wir sind gestern ins Kino gegangen.“ | Hôm qua chúng tôi đã đi rạp chiếu phim. |
| 8 | **das Hotel** | die Hotels | khách sạn | „Ich suche das Hotel Zentral.“ | Tôi đang tìm khách sạn Zentral. |
| 9 | **der Fischmarkt** | die Fischmärkte | chợ cá | „Der Fischmarkt ist gleich hier links.“ | Chợ cá ở ngay bên trái đây. |
| 10 | **die Bank** | die Banken | ngân hàng | „Mein Vater arbeitet bei einer Bank.“ | Bố tôi làm việc ở một ngân hàng. |
| 11 | **die Apotheke** | die Apotheken | hiệu thuốc | „Die Apotheke ist neben dem Park.“ | Hiệu thuốc nằm cạnh công viên. |
| 12 | **die Post** | nur Sg. | bưu điện | „Gehen Sie geradeaus bis zur Post.“ | Ngài đi thẳng đến bưu điện. |
| 13 | **der Supermarkt** | die Supermärkte | siêu thị | „Der Supermarkt ist sehr groß.“ | Siêu thị rất lớn. |
| 14 | **das Restaurant** | die Restaurants | nhà hàng | „Das Restaurant liegt rechts.“ | Nhà hàng nằm ở bên phải. |
| 15 | **die Kirche** | die Kirchen | nhà thờ | „Hinter der Kirche ist das Museum.“ | Phía sau nhà thờ là bảo tàng. |
| 16 | **das Krankenhaus** | die Krankenhäuser | bệnh viện | „Das Krankenhaus ist nicht weit.“ | Bệnh viện không xa đâu. |
| 17 | **der Flughafen** | die Flughäfen | sân bay | „Wir fahren zum Flughafen.“ | Chúng tôi đi ra sân bay. |
| 18 | **die Haltestelle** | die Haltestellen | trạm dừng (xe buýt) | „Die Haltestelle ist an der Ecke.“ | Trạm dừng ở ngay góc đường. |
| 19 | **der Platz** | die Plätze | quảng trường; chỗ | „Der Platz ist im Zentrum.“ | Quảng trường nằm ở trung tâm. |
| 20 | **der Weg** | die Wege | con đường, lối đi | „Der Weg zum Bahnhof ist einfach.“ | Đường đến nhà ga rất đơn giản. |

#### Chủ đề B: Học tập, Đời sống & Đồ vật trong Perfekt / Modalverben (20 thẻ)
| STT | Mạo từ + Danh từ | Số nhiều | Nghĩa | Ví dụ (🔊) | Dịch ví dụ |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 21 | **die Prüfung** | die Prüfungen | kỳ thi, bài thi | „Morgen habe ich eine Prüfung.“ | Ngày mai tôi có một kỳ thi. |
| 22 | **der Test** | die Tests | bài kiểm tra | „Hast du den Test schon geschrieben?“ | Bạn đã làm bài kiểm tra chưa? |
| 23 | **der Lehrer** | die Lehrer | thầy giáo | „Der Lehrer erklärt die Grammatik.“ | Thầy giáo giải thích ngữ pháp. |
| 24 | **das Ticket** | die Tickets | vé | „Ein Ticket kostet 90 Euro.“ | Một chiếc vé giá 90 euro. |
| 25 | **das Konzert** | die Konzerte | buổi hòa nhạc | „Tam will das Konzert sehen.“ | Tâm muốn xem buổi hòa nhạc. |
| 26 | **die Blume** | die Blumen | bông hoa | „Sie hat die Blumen fotografiert.“ | Cô ấy đã chụp ảnh những bông hoa. |
| 27 | **die Brille** | die Brillen | cặp kính | „Er hat seine Brille gefunden.“ | Anh ấy đã tìm thấy kính của mình. |
| 28 | **der Reis** | nur Sg. | cơm, gạo | „Ich muss heute Reis kochen.“ | Hôm nay tôi phải nấu cơm. |
| 29 | **das Auto** | die Autos | ô tô | „Mein Auto ist leider kaputt.“ | Ô tô của tôi tiếc là bị hỏng rồi. |
| 30 | **die Musik** | nur Sg. | âm nhạc | „Wir haben zusammen Musik gehört.“ | Chúng tôi đã cùng nhau nghe nhạc. |
| 31 | **der Kuchen** | die Kuchen | bánh ngọt | „Herr Meier hat Kuchen gegessen.“ | Ông Meier đã ăn bánh ngọt. |
| 32 | **das Buch** | die Bücher | quyển sách | „Das Mädchen hat ein Buch gelesen.“ | Cô bé đã đọc một quyển sách. |
| 33 | **die Schule** | die Schulen | trường học | „Die Kinder sind zur Schule gelaufen.“ | Bọn trẻ đã chạy đến trường. |
| 34 | **der Abend** | die Abende | buổi tối | „Kannst du mich heute Abend abholen?“ | Tối nay bạn đón tôi được không? |
| 35 | **die Schwester** | die Schwestern | chị / em gái | „Meine Schwester will Deutsch lernen.“ | Em gái tôi muốn học tiếng Đức. |
| 36 | **die Mutter** | die Mütter | mẹ | „Meine Mutter ist heute krank.“ | Hôm nay mẹ tôi bị ốm. |
| 37 | **das Land** | die Länder | đất nước | „Deutschland ist ein schönes Land.“ | Đức là một đất nước xinh đẹp. |
| 38 | **die Sprache** | die Sprachen | ngôn ngữ | „Deutsch ist eine interessante Sprache.“ | Tiếng Đức là một ngôn ngữ thú vị. |
| 39 | **der Urlaub** | nur Sg. | kỳ nghỉ | „Im Urlaub sind wir nach Italien gefahren.“ | Trong kỳ nghỉ chúng tôi đã đi Ý. |
| 40 | **die Hilfe** | nur Sg. | sự giúp đỡ | „Ich brauche deine Hilfe.“ | Tôi cần sự giúp đỡ của bạn. |

---

## PHẦN 2: LÝ THUYẾT (TRANG "LÝ THUYẾT & NGỮ PHÁP") — CHI TIẾT, ĐẦY ĐỦ, CÓ ÂM THANH

### 2.0. Bố cục trang
1. **Đầu trang:** huy hiệu `ÔN TẬP A1 · WEGBESCHREIBUNG · MODALVERBEN · PERFEKT (BÀI 16)`; tiêu đề lớn; đoạn mô tả ngắn; 3 pill chủ điểm (`🗺️ Wegbeschreibung`, `⚡ Modalverben`, `⏳ Perfekt`).
2. **6 thẻ học phần** đánh số từ 1 đến 6, mỗi thẻ có bảng lý thuyết, ví dụ có 🔊 và dịch tiếng Việt, ô cảnh báo lỗi sai.
3. **5 sơ đồ SVG tương tác** `V1–V5` (đặc tả ở Học phần 6).
4. **Lưới thẻ từ vựng** (40 thẻ, bộ lọc `Tất cả / der / die / das / nur Sg.`), mỗi thẻ có mạo từ, nghĩa, số nhiều (🔊), ví dụ (🔊) và dòng dịch ví dụ.
5. **Thẻ cuối trang:** *"Nắm vững toàn bộ lý thuyết bài học?"* + nút **"Đã học xong lý thuyết • Tiếp theo ➡️"**.

---

### HỌC PHẦN 1: CHỈ ĐƯỜNG (`WEGBESCHREIBUNG`)

#### 1.1. Hỏi đường lịch sự
| Câu hỏi (🔊) | Dịch | Ghi chú |
| :--- | :--- | :--- |
| *„Entschuldigung, wo ist der Bahnhof?“* | Xin lỗi, nhà ga ở đâu ạ? | Dùng `wo ist` + Nominativ (`der/die/das`). |
| *„Hallo, ich suche das Hotel Zentral.“* | Chào bạn, tôi đang tìm khách sạn Zentral. | Dùng `suchen` + Akkusativ. |
| *„Wie komme ich zum Kino?“* | Tôi đi đến rạp chiếu phim bằng cách nào? | `zu + dem = zum` (m/n); `zu + der = zur` (f). |

#### 1.2. Từ vựng phương hướng & từ nối trình tự
* **3 hướng cơ bản:** **`links`** (bên trái), **`rechts`** (bên phải), **`geradeaus`** (đi thẳng).
* **Từ nối trình tự (rất quan trọng khi mô tả nhiều bước):**
  - **`Zuerst`** (Đầu tiên) → *„Zuerst gehen Sie geradeaus.“*
  - **`Dann`** (Sau đó) → *„Dann gehen Sie über die Brücke.“*
  - **`Danach`** (Tiếp theo / Sau đó nữa) → *„Danach gehen Sie die zweite Straße rechts.“*
  - **`gleich wieder`** (ngay lập tức lại...) → *„... und dann gleich wieder rechts.“*
* **Cụm từ chỉ mốc địa lý hay dùng:**
  - *an der Kreuzung rechts / links* (ở ngã tư rẽ phải / trái) — *(Bảng giảng ghi ngắn là „zur Kreuzung rechts“, chuẩn giao tiếp là „an der Kreuzung rechts“ hoặc „bis zur Kreuzung, dann rechts“).*
  - *über die Brücke* (đi qua cây cầu — `über` + Akkusativ).
  - *die erste / zweite / dritte Straße rechts / links* (con đường thứ nhất / thứ hai / thứ ba bên phải / trái).
  - *Da ist der Park. / Da sehen Sie das Kino. / Sie sind da.* (Kia là công viên / Ngài sẽ thấy rạp phim / Ngài đến nơi rồi).

#### 1.3. Phân tích 4 đoạn chỉ đường trên bảng giảng
| # | Đích đến | Nội dung chỉ đường (🔊) | Dịch tiếng Việt |
| :-: | :--- | :--- | :--- |
| 1 | **das Kino** | *„Zuerst gehen Sie geradeaus, an der Kreuzung rechts. Dann gehen Sie über die Brücke. Gehen Sie geradeaus. Da ist der Park. Da gehen Sie links. Danach gehen Sie die zweite Straße rechts. Da sehen Sie das Kino.“* | Đầu tiên ngài đi thẳng, đến ngã tư rẽ phải. Sau đó ngài đi qua cầu. Ngài đi thẳng tiếp. Kia là công viên. Ở đó ngài rẽ trái. Tiếp theo ngài rẽ vào con đường thứ hai bên phải. Ngài sẽ thấy rạp chiếu phim. |
| 2 | **der Bahnhof** | *„Gehen Sie rechts und dann links. Da ist der Bahnhof.“* | Ngài rẽ phải rồi rẽ trái. Kia là nhà ga. |
| 3 | **das Hotel „Zentral“** | *„Das ist ganz einfach. Gehen Sie hier geradeaus. Da ist der Park. Da gehen Sie links und dann gleich wieder rechts.“* | Rất đơn giản. Ngài đi thẳng ở đây. Kia là công viên. Ở đó ngài rẽ trái rồi ngay lập tức rẽ phải lại. |
| 4 | **der Fischmarkt** | *„Der Fischmarkt? Hier gleich links und dann die Straße geradeaus. Dann rechts und wieder geradeaus, dann rechts und Sie sind da.“* | Chợ cá à? Ngay đây rẽ trái rồi đi thẳng con đường. Sau đó rẽ phải và đi thẳng tiếp, rồi rẽ phải nữa là ngài đến nơi. |

#### 1.4. 6 lỗi hay gặp khi chỉ đường
| # | Sai ❌ | Đúng ✅ | Lý do |
| :-: | :--- | :--- | :--- |
| 1 | *Gehen Sie in die Brücke.* | *Gehen Sie **über** die Brücke.* | Đi qua cầu dùng `über` + Akkusativ. |
| 2 | *Wo ist den Bahnhof?* | *Wo ist **der** Bahnhof?* | Sau `sein` dùng Nominativ (`der`). |
| 3 | *Ich suche der Park.* | *Ich suche **den** Park.* | Sau `suchen` dùng Akkusativ (`den`). |
| 4 | *Gehen Sie die zwei Straße rechts.* | *Gehen Sie die **zweite** Straße rechts.* | Phải dùng số thứ tự `zweite` (thứ hai). |
| 5 | *Zuerst Sie gehen geradeaus.* | *Zuerst **gehen Sie** geradeaus.* | Động từ luôn đứng ở **vị trí số 2**. |
| 6 | *Gehen Sie rechts zu die Kreuzung.* | *Gehen Sie **an der Kreuzung** rechts.* | Tại ngã tư dùng `an der Kreuzung`. |

---

### HỌC PHẦN 2: ĐỘNG TỪ KHUYẾT THIẾU (`MODALVERBEN: wollen, müssen, können`)

#### 2.1. Ý nghĩa và cách phân biệt
| Động từ | Nghĩa | Sắc thái / Ngữ cảnh sử dụng | Ví dụ (🔊) | Dịch |
| :--- | :--- | :--- | :--- | :--- |
| **wollen** | muốn | Ý định, kế hoạch, mong muốn rõ ràng của bản thân. | *„Sie **will** in Deutschland studieren.“* | Cô ấy muốn học đại học ở Đức. |
| **müssen** | phải | Nghĩa vụ, sự bắt buộc (do hoàn cảnh, lịch thi, công việc). | *„Morgen habe ich einen Test. Ich **muss** jetzt lernen.“* | Ngày mai tôi có bài kiểm tra. Bây giờ tôi phải học. |
| **können** | có thể | Khả năng, kỹ năng, hoặc dùng để **nhờ vả lịch sự**. | *„**Kannst** du mir helfen?“* | Bạn có thể giúp tôi không? |

#### 2.2. Bảng chia 6 ngôi (Präsens)
| Ngôi | **wollen** (muốn) | **können** (có thể) | **müssen** (phải) |
| :--- | :--- | :--- | :--- |
| **ich** | **will** | **kann** | **muss** |
| **du** | **willst** | **kannst** | **musst** |
| **er / sie / es** | **will** | **kann** | **muss** |
| **wir** | wollen | können | müssen |
| **ihr** | wollt | könnt | **müsst** |
| **sie / Sie** | wollen | können | müssen |

* 🔑 **Quy tắc vàng:**
  1. Ngôi **`ich`** và **`er/sie/es`** chia **giống hệt nhau** và **không có đuôi `-e` hay `-t`** (`will, kann, muss`).
  2. Số ít (`ich, du, er/sie/es`) đổi nguyên âm (`o→i`, `ö→a`, `ü→u`); số nhiều (`wir, ihr, sie/Sie`) giữ nguyên nguyên âm gốc (`wollen/wollt`, `können/könnt`, `müssen/müsst`).

#### 2.3. Cấu trúc câu khung (`Satzklammer`)
* **Câu khẳng định:** `Chủ ngữ + Modalverb (chia, vị trí 2) + ... + Động từ chính (nguyên mẫu, cuối câu)`
  - *„Ich **muss** heute Reis **kochen**.“* (Hôm nay tôi phải nấu cơm.)
* **Câu hỏi Ja/Nein:** `Modalverb (vị trí 1) + Chủ ngữ + ... + Động từ chính (nguyên mẫu, cuối câu)?`
  - *„**Können** Sie das bitte **wiederholen**?“* (Ngài có thể nhắc lại điều đó không?)
* **Câu hỏi W-Frage:** `W-từ + Modalverb (vị trí 2) + Chủ ngữ + ... + Động từ chính (cuối câu)?`
  - *„Wann **willst** du nach Berlin **fahren**?“* (Khi nào bạn muốn đi Berlin?)

#### 2.4. Phân tích 7 câu trên bảng giảng
| # | Câu Đức (🔊) | Dịch | Giải thích chọn Modalverb |
| :-: | :--- | :--- | :--- |
| 1 | *„Morgen habe ich einen Test. Ich **muss** jetzt lernen.“* | Ngày mai tôi có bài kiểm tra. Giờ tôi phải học. | Có bài kiểm tra → nghĩa vụ → **muss**. |
| 2 | *„**Kannst** du mich bitte heute Abend abholen? Mein Auto ist kaputt.“* | Tối nay bạn đón tôi được không? Xe tôi hỏng rồi. | Nhờ vả lịch sự (`du`) → **Kannst**. |
| 3 | *„Tam **will** das Konzert von My Tam sehen, aber ein Ticket kostet 90 Euro. Das ist leider zu teuer für sie.“* | Tâm muốn xem hòa nhạc của Mỹ Tâm, nhưng vé tận 90 euro. Tiếc là quá đắt với cô ấy. | Mong muốn của Tâm (`sie`) → **will**. |
| 4 | *„Ich verstehe das nicht. **Können** Sie das bitte wiederholen?“* | Tôi không hiểu. Ngài có thể nhắc lại không? | Nhờ vả lịch sự (`Sie`) → **Können**. |
| 5 | *„Meine Schwester **will / muss** Deutsch lernen. Sie **will** in Deutschland studieren.“* | Em gái tôi muốn/phải học tiếng Đức. Nó muốn du học Đức. | Học tiếng Đức vừa là ý muốn vừa là điều kiện bắt buộc để du học. |
| 6 | *„Ich schaffe das nicht allein. **Kannst** du mir helfen?“* | Tôi không làm nổi một mình. Bạn giúp tôi được không? | Hỏi khả năng / nhờ giúp (`du`) → **Kannst**. |
| 7 | *„Ich **muss** heute Reis kochen. Meine Mutter ist krank.“* | Hôm nay tôi phải nấu cơm. Mẹ tôi bị ốm. | Mẹ ốm nên bắt buộc phải nấu → **muss**. |

#### 2.5. 6 lỗi hay gặp với Modalverben
| # | Sai ❌ | Đúng ✅ | Lý do |
| :-: | :--- | :--- | :--- |
| 1 | *Er willt Deutsch lernen.* | *Er **will** Deutsch lernen.* | `er/sie/es` không thêm `-t`. |
| 2 | *Ich muss lerne jetzt.* | *Ich muss jetzt **lernen**.* | Động từ chính đứng **cuối câu** ở dạng **nguyên mẫu**. |
| 3 | *Ihr musst heute arbeiten.* | *Ihr **müsst** heute arbeiten.* | Ngôi `ihr` giữ Umlaut `ü`. |
| 4 | *Kannst du mich abholst?* | *Kannst du mich **abholen**?* | Có Modalverb thì động từ tách viết liền ở nguyên mẫu cuối câu. |
| 5 | *Wir können gut kocht.* | *Wir können gut **kochen**.* | Động từ cuối câu không chia. |
| 6 | *Ich kanne schwimmen.* | *Ich **kann** schwimmen.* | Ngôi `ich` không thêm `-e`. |

---

### HỌC PHẦN 3: THÌ QUÁ KHỨ HOÀN THÀNH (`PERFEKT`) — CHỌN `haben` HAY `sein`

#### 3.1. Công thức chung
* **Perfekt** là thì quá khứ phổ biến nhất trong **văn nói** tiếng Đức.
* **Công thức:** `Chủ ngữ (S) + haben / sein (chia ở Präsens, vị trí 2) + ... + Partizip II (cuối câu)`
* **Câu hỏi Ja/Nein:** `Haben / Sein (vị trí 1) + S + ... + Partizip II?`
  - *„**Hast** du Musik **gehört**?“* · *„**Seid** ihr nach Italien **gefahren**?“*

#### 3.2. Bảng chia trợ động từ `haben` và `sein` (ở Präsens)
| Ngôi | **haben** | **sein** |
| :--- | :--- | :--- |
| ich | habe | bin |
| du | hast | bist |
| er / sie / es | hat | ist |
| wir | haben | sind |
| ihr | habt | seid |
| sie / Sie | haben | sind |

#### 3.3. Khi nào dùng `sein`? Khi nào dùng `haben`?
* **Dùng `sein`** cho 3 nhóm động từ sau:
  1. **Chuyển động thay đổi vị trí** (từ điểm A sang điểm B): `gehen` (đi), `fahren` (đi xe), `laufen` (chạy), `kommen` (đến), `fliegen` (bay), `reisen` (du lịch).
  2. **Thay đổi trạng thái**: `aufstehen` (thức dậy), `einschlafen` (ngủ thiếp đi), `wachsen` (lớn lên).
  3. **Ngoại lệ bắt buộc**: `sein` (*ist gewesen*), `bleiben` (*ist geblieben*), `passieren` (*ist passiert*).
* **Dùng `haben`** cho **tất cả các động từ còn lại** (chiếm ~85% động từ tiếng Đức, đặc biệt là mọi động từ có tân ngữ Akkusativ): `machen, essen, hören, finden, sprechen, lesen, schlafen, geben, arbeiten, lernen, fotografieren, kaufen, schreiben...`

#### 3.4. Phân tích 10 câu `Haben oder Sein?` trên bảng giảng
| # | Câu Đức (🔊) | Nguyên mẫu | Trợ ĐT | Lý do |
| :-: | :--- | :--- | :---: | :--- |
| 1 | *„Ich **bin** ins Kino gegangen.“* | gehen | **sein** | Chuyển động (đi tới rạp). |
| 2 | *„Herr Meier **hat** Kuchen gegessen.“* | essen | **haben** | Có tân ngữ (Kuchen), không chuyển động. |
| 3 | *„**Hast** du Musik gehört?“* | hören | **haben** | Không chuyển động. |
| 4 | *„Sie **hat** die Brille gefunden.“* | finden | **haben** | Có tân ngữ (die Brille). |
| 5 | *„Wir **haben** mit Julia gesprochen.“* | sprechen | **haben** | Không chuyển động. |
| 6 | *„**Seid** ihr nach Italien gefahren?“* | fahren | **sein** | Chuyển động (đi sang Ý). |
| 7 | *„Das Mädchen **hat** das Buch gelesen.“* | lesen | **haben** | Có tân ngữ (das Buch). |
| 8 | *„**Haben** Sie gut geschlafen?“* | schlafen | **haben** | Trạng thái tĩnh (đang ngủ, không đổi trạng thái). |
| 9 | *„Jan und Jenny **sind** zur Schule gelaufen.“* | laufen | **sein** | Chuyển động (chạy tới trường). |
| 10 | *„**Hast** du dem Lehrer den Test gegeben?“* | geben | **haben** | Không chuyển động. |

---

### HỌC PHẦN 4: CÁCH THÀNH LẬP `PARTIZIP II` (`PII`)

#### 4.1. 4 nhóm quy tắc thành lập Partizip II
| Nhóm | Công thức | Ví dụ (Nguyên mẫu → PII) | Ghi chú |
| :--- | :--- | :--- | :--- |
| **1. Quy tắc (yếu)** | **`ge` + gốc ĐT + `t`** | `machen → gemacht`, `lernen → gelernt`, `hören → gehört`, `kaufen → gekauft` | Nếu gốc tận cùng là **`-t, -d`** thì thêm **`-et`**: `arbeiten → gearbeitet`, `antworten → geantwortet`. |
| **2. Bất quy tắc (mạnh)** | **`ge` + gốc (thường đổi nguyên âm) + `en`** | `fahren → gefahren`, `kommen → gekommen`, `lesen → gelesen`, `schlafen → geschlafen`, `geben → gegeben`, `gehen → gegangen`, `essen → gegessen`, `finden → gefunden`, `sprechen → gesprochen`, `laufen → gelaufen` | Phải học thuộc lòng; luôn kết thúc bằng **`-en`**. |
| **3. Đuôi `-ieren`** | **KHÔNG có `ge-`**, gốc + **`t`** | `fotografieren → fotografiert`, `studieren → studiert`, `telefonieren → telefoniert` | Nhấn âm vào `-ier-` nên không thêm `ge-`. |
| **4. ⭐ Tách & Không tách** | Tách: `tiền tố + ge + gốc + t/en`<br>Không tách (`be-, ver-, er-`): **không `ge-`** | `einkaufen → eingekauft`, `abholen → abgeholt`<br>`besuchen → besucht`, `verstehen → verstanden` | Mở rộng liên kết với Bài 14. |

#### 4.2. Phân tích 6 câu chia Partizip II trên bảng giảng
| # | Câu Đức (🔊) | Động từ gốc | Partizip II | Quy tắc áp dụng |
| :-: | :--- | :--- | :--- | :--- |
| 1 | *„Julia hat eine Prüfung **gemacht**.“* | machen | **gemacht** | Quy tắc: `ge + mach + t`. |
| 2 | *„Ich habe bei einer Bank **gearbeitet**.“* | arbeiten | **gearbeitet** | Gốc `arbeit-` tận cùng `-t` → thêm `-et`. |
| 3 | *„Frau Müller, haben Sie schon die Blumen **fotografiert**?“* | fotografieren | **fotografiert** | Đuôi `-ieren` → **không** thêm `ge-`. |
| 4 | *„Wir sind nach Hamburg **gefahren**.“* | fahren | **gefahren** | Bất quy tắc (đuôi `-en`), đi với `sein`. |
| 5 | *„Hannes hat Englisch **gelernt**.“* | lernen | **gelernt** | Quy tắc: `ge + lern + t`. |
| 6 | *„Wann bist du nach Deutschland **gekommen**?“* | kommen | **gekommen** | Bất quy tắc (đuôi `-en`), đi với `sein`. |

---

### HỌC PHẦN 5: ĐỌC HIỂU TỔNG HỢP (3 CHỦ ĐIỂM TRONG NGỮ CẢNH THỰC TẾ)

#### 5.1. Đoạn văn: *„Ein Wochenende in Hamburg“* (🔊)
> *„Am Samstag sind meine Schwester und ich nach Hamburg gefahren. Zuerst haben wir das Hotel gesucht. Ein Mann hat uns geholfen: ‚Gehen Sie hier geradeaus und über die Brücke. An der Kreuzung gehen Sie links. Da ist das Hotel.‘ Am Nachmittag haben wir den Fischmarkt besucht und viele Fotos gemacht. Meine Schwester hat die Blumen im Park fotografiert. Am Abend wollten wir ins Kino gehen, aber wir waren sehr müde. Wir mussten früh schlafen.“*
>
> **Dịch:** *„Thứ Bảy chị gái tôi và tôi đã đi đến Hamburg. Đầu tiên chúng tôi tìm khách sạn. Một người đàn ông đã giúp chúng tôi: ‚Các bạn đi thẳng ở đây và qua cây cầu. Ở ngã tư các bạn rẽ trái. Kia là khách sạn.‘ Buổi chiều chúng tôi đã thăm chợ cá và chụp nhiều ảnh. Chị gái tôi đã chụp ảnh những bông hoa trong công viên. Buổi tối chúng tôi muốn đi xem phim, nhưng chúng tôi rất mệt. Chúng tôi đã phải đi ngủ sớm.“*

#### 5.2. Hội thoại: *„Nach der Prüfung“* (🔊)
| Lượt | Câu Đức (🔊) | Dịch tiếng Việt |
| :-: | :--- | :--- |
| 1 | **Minh:** *„Hallo Lisa! Hast du heute die Deutschprüfung gemacht?“* | Chào Lisa! Hôm nay bạn đã thi tiếng Đức chưa? |
| 2 | **Lisa:** *„Ja, ich habe die ganze Woche gelernt. Es war gut!“* | Rồi, mình đã học suốt cả tuần. Bài thi ổn lắm! |
| 3 | **Minh:** *„Super! Willst du heute Abend ins Kino gehen?“* | Tuyệt quá! Tối nay bạn có muốn đi xem phim không? |
| 4 | **Lisa:** *„Gern! Aber wo ist das Kino? Kannst du mir den Weg erklären?“* | Rất sẵn lòng! Nhưng rạp phim ở đâu? Bạn chỉ đường cho mình được không? |
| 5 | **Minh:** *„Ganz einfach: Geh geradeaus bis zum Park, dann links. Ich kann dich aber auch um 19 Uhr abholen.“* | Dễ lắm: đi thẳng đến công viên rồi rẽ trái. Nhưng mình cũng có thể đón bạn lúc 19 giờ. |
| 6 | **Lisa:** *„Perfekt, danke Minh!“* | Tuyệt vời, cảm ơn Minh! |

---

### HỌC PHẦN 6: BẢNG TỔNG HỢP & ĐẶC TẢ 5 SƠ ĐỒ SVG (`static/js/on_tap_a1_b16_svg.js`)

| Mã | Đặt ở học phần | Tên sơ đồ | Hành vi tương tác bắt buộc |
| :-: | :-: | :--- | :--- |
| **V1** | 1 | **Bản đồ chỉ đường tương tác** | Bản đồ SVG gồm: Người đứng, Ngã tư (`Kreuzung`), Cây cầu (`Brücke`), Công viên (`Park`), Rạp phim (`Kino`), Nhà ga (`Bahnhof`), Khách sạn (`Hotel`), Chợ cá (`Fischmarkt`). Người học bấm chọn 1 trong 4 đích đến → vẽ đường mũi tên sáng dần từng bước + hiện câu chỉ đường tiếng Đức + dịch + nút 🔊. |
| **V2** | 2 | **Khung câu Modalverben (`Satzklammer`)** | Chọn ngôi (6 ngôi) + Modalverb (`wollen / müssen / können`) + hành động (`Deutsch lernen, Reis kochen, das Konzert sehen, mir helfen`). Tự động chia đúng Modalverb ở vị trí 2 và đẩy nguyên mẫu xuống cuối câu + dịch + 🔊. |
| **V3** | 3 | **Bộ lọc `haben` hay `sein`** | Thẻ động từ trượt vào 2 rổ: Rổ `sein` (chuyển động / đổi trạng thái: `gehen, fahren, laufen, kommen`) và Rổ `haben` (còn lại: `essen, hören, lesen, arbeiten, fotografieren`). Bấm vào từng động từ để xem câu Perfekt mẫu + 🔊. |
| **V4** | 4 | **Nhà máy lắp ghép `Partizip II`** | Chọn 1 động từ → hiển thị trực quan quá trình lắp ghép: `ge-` + `mach` + `-t` (quy tắc); `ge-` + `arbeit` + `-et` (gốc `-t`); `fotografier` + `-t` (gạch chéo `ge-` vì đuôi `-ieren`); `ge-` + `gang` + `-en` (bất quy tắc). |
| **V5** | 5 | **Bảng tổng kết 3 chủ điểm (§8 + §9)** | Cheat Sheet trực quan 3 cột (Wegbeschreibung / Modalverben / Perfekt), hỗ trợ Dark/Light mode và nút 🔊 cho từng câu mẫu. |

---

## PHẦN 3: KHO 150 BÀI TẬP ĐỘC NHẤT CỦA BÀI 16 (`lessons/a1/seed_a1_b16.py`) — 18 DẠNG BÀI

Toàn bộ **150 câu** dưới đây đã được soạn mới hoàn toàn, đa dạng hóa ngôi (`ich, du, er, sie, es, wir, ihr, sie, Sie`), tên riêng, địa điểm và ngữ cảnh; **đã rà soát 100% không trùng lặp**.

### 3.1. Bảng phân bổ 150 câu theo 18 dạng
| STT | Mã dạng (`type`) | Tên dạng bài hiển thị | Số lượng | Mã câu | Trọng tâm |
| :-: | :--- | :--- | :-: | :-: | :--- |
| 1 | `trac_nghiem` | Trắc nghiệm | **16** | 1–16 | Wegbeschreibung, Modalverben, Perfekt |
| 2 | `dien_khuyet` | Điền khuyết | **16** | 17–32 | Chia Modalverben, trợ ĐT `haben/sein`, Partizip II |
| 3 | `dich_nghia_vd` | Dịch từ: Việt → Đức | **6** | 33–38 | Địa điểm & từ vựng chỉ đường (kèm mạo từ) |
| 4 | `dich_nghia_dv` | Dịch từ / câu ngắn: Đức → Việt | **6** | 39–44 | Động từ, cụm chỉ đường, Partizip II |
| 5 | `noi_o` | Nối ô (Matching) | **8** | 45–52 | Nguyên mẫu ↔ PII, Ngôi ↔ Modalverb, Hỏi ↔ Đáp |
| 6 | `dien_tao_cau` | Điền 2 chỗ trống tạo câu | **10** | 53–62 | Khung câu Perfekt & Modalverben |
| 7 | `nghe_dien` | Nghe `de-DE` và điền từ | **10** | 63–72 | Nghe chỉ đường, Modalverben, Perfekt |
| 8 | `dich_cau_vd` | Dịch câu: Việt → Đức | **8** | 73–80 | Câu hoàn chỉnh 3 chủ điểm |
| 9 | `dich_cau_dv` | Dịch câu: Đức → Việt | **8** | 81–88 | Câu hoàn chỉnh 3 chủ điểm |
| 10 | `sap_xep_cau` | Sắp xếp từ thành câu | **10** | 89–98 | Trật tự Satzklammer (Modalverb & Perfekt) |
| 11 | `phan_loai_giong` | Phân loại `der / die / das` | **4** | 99–102 | Danh từ thành phố & đời sống |
| 12 | `tim_loi_sai` | Tìm lỗi và sửa câu | **10** | 103–112 | Lỗi `haben/sein`, PII, `-ieren`, Modalverb |
| 13 | `dung_sai` | Đọc hiểu Đúng / Sai | **6** | 113–118 | 2 đoạn văn × 3 mệnh đề |
| 14 | `hoi_thoai_sap_xep` | Sắp xếp hội thoại | **4** | 119–122 | Hỏi đường, rủ đi chơi, kể chuyện cuối tuần |
| 15 | `chon_haben_sein` 🆕 | **Phân loại `haben` / `sein`** | **8** | 123–130 | Chọn nhanh trợ động từ cho 4 câu/động từ |
| 16 | `chia_partizip_ii` 🆕 | **Thành lập Partizip II** | **8** | 131–138 | Gõ đúng Partizip II từ động từ nguyên mẫu |
| 17 | `ban_do_chi_duong` 🆕 | **Nhìn bản đồ chỉ đường** | **6** | 139–144 | Bản đồ SVG mini → chọn hướng đi chính xác |
| 18 | `chuyen_doi_modal_perfekt` 🆕 | **Chuyển đổi câu (Modal / Perfekt)** | **6** | 145–150 | Viết lại câu Präsens sang Modalverb hoặc Perfekt |
| | | **TỔNG CỘNG BÀI 16** | **150** | 1–150 | **100% độc nhất + QA Zero-Bug** |

### 3.2. Đặc tả giao diện cho 4 dạng bài MỚI (🆕)
| Dạng | Giao diện người học | Dữ liệu (`question object`) | Quy tắc chấm điểm |
| :--- | :--- | :--- | :--- |
| `chon_haben_sein` | Bảng 4 hàng; mỗi hàng 1 câu Perfekt khuyết trợ động từ, 2 nút **`haben`** / **`sein`** (hoặc dạng chia sẵn) | `items` = 4 × {`sentence`, `verb`, `aux` (`haben`/`sein`), `reason_vi`, `translation_vi`} | Đúng khi cả 4 hàng đúng; hàng sai tô đỏ và hiện lý do (chuyển động / có tân ngữ). |
| `chia_partizip_ii` | Hiển thị câu khuyết PII + động từ nguyên mẫu trong ngoặc; ô nhập chữ | `sentence`, `infinitive`, `accepted_answers`, `translation_vi`, `explanation` | Không phân biệt hoa thường; chấp nhận `ae/oe/ue/ss`. |
| `ban_do_chi_duong` | Bản đồ SVG mini có điểm xuất phát (người), mũi tên đi tới đích; 4 lựa chọn mô tả hướng đi | `map_id`, `target`, `options`, `correct_option_id`, `translation_vi`, `explanation` | Trắc nghiệm 1 đáp án; voice đọc câu chỉ đường đúng. |
| `chuyen_doi_modal_perfekt` | Hiển thị câu gốc ở Präsens + yêu cầu (ví dụ: *Chuyển sang Perfekt* hoặc *Thêm `müssen`*); ô nhập cả câu | `source_sentence`, `instruction`, `accepted_answers`, `translation_vi`, `explanation` | Không phân biệt hoa thường, bỏ dấu chấm cuối; chấp nhận các trật tự hợp lệ đã liệt kê. |

---

### 3.3. Danh sách chi tiết 150 câu hỏi

#### NHÓM 1: TRẮC NGHIỆM (`trac_nghiem` — Câu 1 → 16)

**Câu 1** · `trac_nghiem`
- Đề: Chọn từ đúng: „Gehen Sie geradeaus ___ die Brücke.“
- Lựa chọn: A. in | B. über | C. auf | D. unter
- Đáp án: B. über
- Dịch: Ngài hãy đi thẳng qua cây cầu.
- Giải thích: Đi băng qua cây cầu dùng giới từ **über** + Akkusativ (*über die Brücke*).

**Câu 2** · `trac_nghiem`
- Đề: Chọn câu hỏi đường đúng:
- Lựa chọn: A. Entschuldigung, wo ist den Bahnhof? | B. Entschuldigung, wo ist der Bahnhof? | C. Entschuldigung, wo sind der Bahnhof? | D. Entschuldigung, wo liegt dem Bahnhof?
- Đáp án: B. Entschuldigung, wo ist der Bahnhof?
- Dịch: Xin lỗi, nhà ga ở đâu ạ?
- Giải thích: Sau `sein` dùng Nominativ (`der Bahnhof`, số ít) → **Entschuldigung, wo ist der Bahnhof?**

**Câu 3** · `trac_nghiem`
- Đề: Chọn từ đúng: „Nehmen Sie die ___ Straße links.“ (con đường thứ hai)
- Lựa chọn: A. zwei | B. zweite | C. zweiten | D. zweiter
- Đáp án: B. zweite
- Dịch: Ngài hãy rẽ vào con đường thứ hai bên trái.
- Giải thích: Số thứ tự đi với `die Straße` (Akkusativ giống cái) là **zweite** (*die zweite Straße*).

**Câu 4** · `trac_nghiem`
- Đề: Chọn dạng chia đúng của `wollen`: „Mein Sohn ___ Pilot werden.“
- Lựa chọn: A. wollen | B. willt | C. will | D. willst
- Đáp án: C. will
- Dịch: Con trai tôi muốn trở thành phi công.
- Giải thích: Ngôi `er` (`Mein Sohn`) của `wollen` là **will** (không thêm `-t`).

**Câu 5** · `trac_nghiem`
- Đề: Chọn dạng chia đúng của `müssen`: „Kinder, ihr ___ jetzt eure Hausaufgaben machen.“
- Lựa chọn: A. musst | B. müsst | C. müssen | D. muss
- Đáp án: B. müsst
- Dịch: Các con ơi, bây giờ các con phải làm bài tập về nhà.
- Giải thích: Ngôi `ihr` của `müssen` giữ Umlaut `ü` → **müsst**.

**Câu 6** · `trac_nghiem`
- Đề: Chọn Modalverb phù hợp ngữ cảnh: „Ich verstehe das Wort nicht. ___ Sie es bitte buchstabieren?“
- Lựa chọn: A. Müssen | B. Wollen | C. Können | D. Kannst
- Đáp án: C. Können
- Dịch: Tôi không hiểu từ này. Ngài có thể đánh vần nó giúp tôi không?
- Giải thích: Nhờ vả lịch sự với ngôi `Sie` dùng **Können**.

**Câu 7** · `trac_nghiem`
- Đề: Chọn Modalverb phù hợp ngữ cảnh: „Mein Fahrrad ist kaputt. Ich ___ heute mit dem Bus fahren.“
- Lựa chọn: A. muss | B. will | C. kann | D. musst
- Đáp án: A. muss
- Dịch: Xe đạp của tôi bị hỏng. Hôm nay tôi phải đi bằng xe buýt.
- Giải thích: Hoàn cảnh bắt buộc (xe hỏng) với ngôi `ich` → **muss**.

**Câu 8** · `trac_nghiem`
- Đề: Chọn câu có trật tự từ đúng:
- Lựa chọn: A. Wir wollen im Sommer nach Spanien fahren. | B. Wir wollen fahren im Sommer nach Spanien. | C. Wir fahren wollen im Sommer nach Spanien. | D. Wir wollen im Sommer fahren nach Spanien.
- Đáp án: A. Wir wollen im Sommer nach Spanien fahren.
- Dịch: Mùa hè này chúng tôi muốn đi Tây Ban Nha.
- Giải thích: Modalverb **wollen** ở vị trí 2, động từ nguyên mẫu **fahren** ở cuối câu → **Wir wollen im Sommer nach Spanien fahren.**

**Câu 9** · `trac_nghiem`
- Đề: Chọn trợ động từ đúng: „Am Sonntag ___ wir nach München gefahren.“
- Lựa chọn: A. haben | B. sind | C. seid | D. waren
- Đáp án: B. sind
- Dịch: Chủ nhật chúng tôi đã đi đến München.
- Giải thích: `fahren` là động từ chuyển động → dùng `sein`; ngôi `wir` là **sind**.

**Câu 10** · `trac_nghiem`
- Đề: Chọn trợ động từ đúng: „___ du gestern das neue Buch gelesen?“
- Lựa chọn: A. Bist | B. Hast | C. Hat | D. Warst
- Đáp án: B. Hast
- Dịch: Hôm qua bạn đã đọc quyển sách mới chưa?
- Giải thích: `lesen` có tân ngữ Akkusativ → dùng `haben`; ngôi `du` là **Hast**.

**Câu 11** · `trac_nghiem`
- Đề: Chọn Partizip II đúng của `fotografieren`: „Die Touristen haben das Schloss ___.“
- Lựa chọn: A. gefotografiert | B. fotografieren | C. fotografiert | D. fotografierte
- Đáp án: C. fotografiert
- Dịch: Các du khách đã chụp ảnh tòa lâu đài.
- Giải thích: Động từ đuôi `-ieren` **không** thêm `ge-` → **fotografiert**.

**Câu 12** · `trac_nghiem`
- Đề: Chọn Partizip II đúng của `arbeiten`: „Mein Onkel hat zehn Jahre bei Siemens ___.“
- Lựa chọn: A. gearbeitt | B. gearbeitet | C. arbeitetet | D. arbeiten
- Đáp án: B. gearbeitet
- Dịch: Chú tôi đã làm việc mười năm ở Siemens.
- Giải thích: Gốc `arbeit-` kết thúc bằng `-t` nên thêm `-et` → **gearbeitet**.

**Câu 13** · `trac_nghiem`
- Đề: Chọn Partizip II đúng của `gehen`: „Wann seid ihr nach Hause ___?“
- Lựa chọn: A. gegeht | B. gegangen | C. gehen | D. ging
- Đáp án: B. gegangen
- Dịch: Các bạn đã về nhà lúc nào?
- Giải thích: `gehen` là động từ bất quy tắc → Partizip II là **gegangen**.

**Câu 14** · `trac_nghiem`
- Đề: Chọn Partizip II đúng của `essen`: „Zum Mittag habe ich eine Suppe ___.“
- Lựa chọn: A. geessen | B. geesst | C. gegessen | D. gessen
- Đáp án: C. gegessen
- Dịch: Bữa trưa tôi đã ăn một món súp.
- Giải thích: `essen` bất quy tắc có thêm `g` ở giữa → **gegessen**.

**Câu 15** · `trac_nghiem`
- Đề: Chọn trợ động từ đúng: „Frau Klein, ___ Sie gut geschlafen?“
- Lựa chọn: A. sind | B. haben | C. habt | D. seid
- Đáp án: B. haben
- Dịch: Bà Klein, bà có ngủ ngon không?
- Giải thích: `schlafen` là trạng thái tĩnh, đi với `haben`; ngôi `Sie` là **haben**.

**Câu 16** · `trac_nghiem`
- Đề: Chọn Partizip II đúng của `sprechen`: „Der Chef hat lange mit den Kunden ___.“
- Lựa chọn: A. gesprecht | B. gesprochen | C. gesprachen | D. sprechen
- Đáp án: B. gesprochen
- Dịch: Sếp đã nói chuyện rất lâu với khách hàng.
- Giải thích: `sprechen` bất quy tắc đổi nguyên âm `e → o` → **gesprochen**.

---

#### NHÓM 2: ĐIỀN KHUYẾT (`dien_khuyet` — Câu 17 → 32)

**Câu 17** · `dien_khuyet`
- Đề: Điền hướng đi (đi thẳng): „Gehen Sie hier ___ bis zum Park.“
- Đáp án: geradeaus
- Dịch: Ngài hãy đi thẳng ở đây cho đến công viên.
- Giải thích: "Đi thẳng" trong tiếng Đức là **geradeaus**.

**Câu 18** · `dien_khuyet`
- Đề: Điền từ nối (Đầu tiên): „___ gehen Sie links, dann rechts.“
- Đáp án: Zuerst
- Dịch: Đầu tiên ngài rẽ trái, sau đó rẽ phải.
- Giải thích: "Đầu tiên" là **Zuerst** (viết hoa đầu câu).

**Câu 19** · `dien_khuyet`
- Đề: Chia `wollen`: „___ du heute Abend mit uns ins Restaurant gehen?“
- Đáp án: Willst
- Dịch: Tối nay bạn có muốn đi nhà hàng với chúng tôi không?
- Giải thích: `wollen` ngôi `du` chia là **Willst**.

**Câu 20** · `dien_khuyet`
- Đề: Chia `können`: „Meine kleine Schwester ___ schon gut schwimmen.“
- Đáp án: kann
- Dịch: Em gái nhỏ của tôi đã có thể bơi rất giỏi.
- Giải thích: `können` ngôi `sie` (`Meine kleine Schwester`) chia là **kann**.

**Câu 21** · `dien_khuyet`
- Đề: Chia `müssen`: „Wir ___ morgen um sechs Uhr zum Flughafen fahren.“
- Đáp án: müssen
- Dịch: Ngày mai lúc sáu giờ chúng tôi phải đi ra sân bay.
- Giải thích: `müssen` ngôi `wir` chia là **müssen**.

**Câu 22** · `dien_khuyet`
- Đề: Chia `wollen`: „Ihr ___ doch im August Urlaub in Italien machen, oder?“
- Đáp án: wollt
- Dịch: Các bạn muốn đi nghỉ ở Ý vào tháng Tám đúng không?
- Giải thích: `wollen` ngôi `ihr` chia là **wollt**.

**Câu 23** · `dien_khuyet`
- Đề: Chia `können`: „___ ihr mir bitte beim Umzug helfen?“
- Đáp án: Könnt
- Dịch: Các bạn có thể giúp tôi chuyển nhà được không?
- Giải thích: `können` ngôi `ihr` chia là **Könnt**.

**Câu 24** · `dien_khuyet`
- Đề: Điền trợ động từ (`haben` hoặc `sein`): „Mein Vater ___ gestern spät nach Hause gekommen.“
- Đáp án: ist
- Dịch: Hôm qua bố tôi đã về nhà muộn.
- Giải thích: `kommen` là động từ chuyển động → dùng `sein`; ngôi `er` là **ist**.

**Câu 25** · `dien_khuyet`
- Đề: Điền trợ động từ (`haben` hoặc `sein`): „Die Kinder ___ schnell zur Bushaltestelle gelaufen.“
- Đáp án: sind
- Dịch: Bọn trẻ đã chạy nhanh ra trạm xe buýt.
- Giải thích: `laufen` là động từ chuyển động → dùng `sein`; `Die Kinder` (số nhiều) là **sind**.

**Câu 26** · `dien_khuyet`
- Đề: Điền trợ động từ (`haben` hoặc `sein`): „___ ihr gestern den neuen Film gesehen?“
- Đáp án: Habt
- Dịch: Hôm qua các bạn đã xem bộ phim mới chưa?
- Giải thích: `sehen` có tân ngữ Akkusativ → dùng `haben`; ngôi `ihr` là **Habt**.

**Câu 27** · `dien_khuyet`
- Đề: Điền trợ động từ (`haben` hoặc `sein`): „Wann ___ du nach Wien gefahren?“
- Đáp án: bist
- Dịch: Bạn đã đi đến Viên khi nào?
- Giải thích: `fahren` chỉ chuyển động → dùng `sein`; ngôi `du` là **bist**.

**Câu 28** · `dien_khuyet`
- Đề: Điền Partizip II của `finden`: „Ich habe endlich meinen Schlüssel ___.“
- Đáp án: gefunden
- Dịch: Cuối cùng tôi đã tìm thấy chìa khóa của mình.
- Giải thích: `finden` bất quy tắc → **gefunden**.

**Câu 29** · `dien_khuyet`
- Đề: Điền Partizip II của `geben`: „Hast du deiner Mutter das Geschenk ___?“
- Đáp án: gegeben
- Dịch: Bạn đã tặng món quà cho mẹ chưa?
- Giải thích: `geben` bất quy tắc → **gegeben**.

**Câu 30** · `dien_khuyet`
- Đề: Điền Partizip II của `studieren`: „Frau Weber hat fünf Jahre Medizin ___.“
- Đáp án: studiert
- Dịch: Bà Weber đã học ngành Y năm năm.
- Giải thích: `studieren` có đuôi `-ieren` nên không thêm `ge-` → **studiert**.

**Câu 31** · `dien_khuyet`
- Đề: Điền Partizip II của `lernen`: „Wir haben heute zwanzig neue Wörter ___.“
- Đáp án: gelernt
- Dịch: Hôm nay chúng tôi đã học hai mươi từ mới.
- Giải thích: `lernen` có quy tắc: `ge + lern + t` → **gelernt**.

**Câu 32** · `dien_khuyet`
- Đề: Điền Partizip II của `hören`: „Mein Opa hat am Morgen Radio ___.“
- Đáp án: gehört
- Dịch: Buổi sáng ông tôi đã nghe đài phát thanh.
- Giải thích: `hören` có quy tắc: `ge + hör + t` → **gehört**.

---

#### NHÓM 3: DỊCH TỪ VIỆT → ĐỨC (`dich_nghia_vd` — Câu 33 → 38)

**Câu 33** · `dich_nghia_vd`
- Đề: Dịch sang tiếng Đức (kèm mạo từ): „ngã tư“
- Đáp án: die Kreuzung / Kreuzung
- Dịch: ngã tư = die Kreuzung
- Giải thích: Ngã tư là **die Kreuzung** (đuôi `-ung` luôn là giống cái `die`).

**Câu 34** · `dich_nghia_vd`
- Đề: Dịch sang tiếng Đức (kèm mạo từ): „cây cầu“
- Đáp án: die Brücke / Brücke
- Dịch: cây cầu = die Brücke
- Giải thích: Cây cầu là **die Brücke** (số nhiều: `die Brücken`).

**Câu 35** · `dich_nghia_vd`
- Đề: Dịch sang tiếng Đức (kèm mạo từ): „nhà ga“
- Đáp án: der Bahnhof / Bahnhof
- Dịch: nhà ga = der Bahnhof
- Giải thích: Nhà ga là **der Bahnhof** (số nhiều: `die Bahnhöfe`).

**Câu 36** · `dich_nghia_vd`
- Đề: Dịch sang tiếng Đức (kèm mạo từ): „kỳ thi / bài thi“
- Đáp án: die Prüfung / Prüfung
- Dịch: kỳ thi = die Prüfung
- Giải thích: Kỳ thi là **die Prüfung** (số nhiều: `die Prüfungen`).

**Câu 37** · `dich_nghia_vd`
- Đề: Dịch sang tiếng Đức (kèm mạo từ): „cặp kính“
- Đáp án: die Brille / Brille
- Dịch: cặp kính = die Brille
- Giải thích: Cặp kính là **die Brille** (số nhiều: `die Brillen`).

**Câu 38** · `dich_nghia_vd`
- Đề: Dịch sang tiếng Đức (kèm mạo từ): „chợ cá“
- Đáp án: der Fischmarkt / Fischmarkt
- Dịch: chợ cá = der Fischmarkt
- Giải thích: Chợ cá là **der Fischmarkt** (ghép từ `Fisch` + `der Markt`).

---

#### NHÓM 4: DỊCH TỪ / CÂU NGẮN ĐỨC → VIỆT (`dich_nghia_dv` — Câu 39 → 44)

**Câu 39** · `dich_nghia_dv`
- Đề: Dịch sang tiếng Việt: „die Ampel“
- Đáp án: đèn giao thông / cột đèn giao thông
- Dịch: die Ampel = đèn giao thông
- Giải thích: **die Ampel** nghĩa là đèn giao thông (ví dụ: *An der Ampel gehen Sie links.*).

**Câu 40** · `dich_nghia_dv`
- Đề: Dịch sang tiếng Việt: „wiederholen“
- Đáp án: nhắc lại / lặp lại / ôn lại
- Dịch: wiederholen = nhắc lại, lặp lại
- Giải thích: **wiederholen** nghĩa là nhắc lại hoặc ôn tập lại (*Können Sie das bitte wiederholen?*).

**Câu 41** · `dich_nghia_dv`
- Đề: Dịch sang tiếng Việt: „Das ist ganz einfach.“
- Đáp án: Điều đó rất đơn giản. / Rất đơn giản. / Việc đó hoàn toàn dễ dàng.
- Dịch: Điều đó rất đơn giản.
- Giải thích: **ganz einfach** = rất đơn giản, dễ dàng (thường dùng trước khi chỉ đường).

**Câu 42** · `dich_nghia_dv`
- Đề: Dịch sang tiếng Việt: „Ich schaffe das nicht allein.“
- Đáp án: Tôi không làm nổi việc đó một mình. / Tôi không tự xoay xở được một mình.
- Dịch: Tôi không làm nổi việc đó một mình.
- Giải thích: `schaffen` = hoàn thành / làm nổi; `allein` = một mình → **Tôi không làm nổi việc đó một mình.**

**Câu 43** · `dich_nghia_dv`
- Đề: Dịch sang tiếng Việt: „über die Brücke gehen“
- Đáp án: đi qua cầu / đi qua cây cầu
- Dịch: đi qua cây cầu
- Giải thích: **über die Brücke gehen** nghĩa là đi bộ băng qua cây cầu.

**Câu 44** · `dich_nghia_dv`
- Đề: Dịch sang tiếng Việt: „gefunden“
- Đáp án: đã tìm thấy / tìm thấy
- Dịch: gefunden = đã tìm thấy (Partizip II của `finden`)
- Giải thích: **gefunden** là phân từ II của động từ `finden` (tìm thấy).

---

#### NHÓM 5: NỐI Ô (`noi_o` — Câu 45 → 52, mỗi bài 4 cặp)

**Câu 45** · `noi_o`
- Đề: Nối động từ nguyên mẫu với Partizip II đúng. Cột trái: gehen | essen | sprechen | finden. Cột phải: gefunden | gesprochen | gegangen | gegessen.
- Đáp án: gehen ↔ gegangen; essen ↔ gegessen; sprechen ↔ gesprochen; finden ↔ gefunden
- Dịch: đi – đã đi; ăn – đã ăn; nói – đã nói; tìm thấy – đã tìm thấy.
- Giải thích: 4 động từ bất quy tắc: **gegangen, gegessen, gesprochen, gefunden**.

**Câu 46** · `noi_o`
- Đề: Nối động từ nguyên mẫu với Partizip II đúng. Cột trái: arbeiten | fotografieren | kommen | lesen. Cột phải: gelesen | gekommen | gearbeitet | fotografiert.
- Đáp án: arbeiten ↔ gearbeitet; fotografieren ↔ fotografiert; kommen ↔ gekommen; lesen ↔ gelesen
- Dịch: làm việc; chụp ảnh; đến; đọc.
- Giải thích: **gearbeitet** (-et), **fotografiert** (không `ge-`), **gekommen**, **gelesen**.

**Câu 47** · `noi_o`
- Đề: Nối ngôi với dạng chia đúng của `wollen`. Cột trái: ich | du | wir | ihr. Cột phải: wollt | will | willst | wollen.
- Đáp án: ich ↔ will; du ↔ willst; wir ↔ wollen; ihr ↔ wollt
- Dịch: tôi muốn; bạn muốn; chúng tôi muốn; các bạn muốn.
- Giải thích: Bảng chia `wollen`: ich **will**, du **willst**, wir **wollen**, ihr **wollt**.

**Câu 48** · `noi_o`
- Đề: Nối ngôi với dạng chia đúng của `müssen`. Cột trái: er | du | ihr | Sie. Cột phải: müssen | musst | müsst | muss.
- Đáp án: er ↔ muss; du ↔ musst; ihr ↔ müsst; Sie ↔ müssen
- Dịch: anh ấy phải; bạn phải; các bạn phải; ngài phải.
- Giải thích: er **muss**, du **musst**, ihr **müsst** (có Umlaut), Sie **müssen**.

**Câu 49** · `noi_o`
- Đề: Nối cụm chỉ đường với nghĩa tiếng Việt. Cột trái: geradeaus | an der Kreuzung | über die Brücke | gleich links. Cột phải: ngay bên trái | đi thẳng | ở ngã tư | qua cây cầu.
- Đáp án: geradeaus ↔ đi thẳng; an der Kreuzung ↔ ở ngã tư; über die Brücke ↔ qua cây cầu; gleich links ↔ ngay bên trái
- Dịch: đi thẳng; ở ngã tư; qua cây cầu; ngay bên trái.
- Giải thích: **geradeaus** = đi thẳng, **an der Kreuzung** = ở ngã tư, **über die Brücke** = qua cầu, **gleich links** = ngay bên trái.

**Câu 50** · `noi_o`
- Đề: Nối động từ với trợ động từ Perfekt đúng. Cột trái: laufen | schlafen | fahren | geben. Cột phải: hat geschlafen | ist gelaufen | hat gegeben | ist gefahren.
- Đáp án: laufen ↔ ist gelaufen; schlafen ↔ hat geschlafen; fahren ↔ ist gefahren; geben ↔ hat gegeben
- Dịch: đã chạy; đã ngủ; đã đi xe; đã đưa.
- Giải thích: `laufen, fahren` chỉ chuyển động → **ist gelaufen, ist gefahren**; `schlafen, geben` → **hat geschlafen, hat gegeben**.

**Câu 51** · `noi_o`
- Đề: Nối tình huống với câu phản hồi phù hợp. Cột trái: Mein Auto ist kaputt. | Ich verstehe das nicht. | Morgen habe ich einen Test. | Ich schaffe das nicht allein. Cột phải: Ich muss jetzt lernen. | Kannst du mir helfen? | Kannst du mich abholen? | Können Sie das wiederholen?
- Đáp án: Mein Auto ist kaputt. ↔ Kannst du mich abholen?; Ich verstehe das nicht. ↔ Können Sie das wiederholen?; Morgen habe ich einen Test. ↔ Ich muss jetzt lernen.; Ich schaffe das nicht allein. ↔ Kannst du mir helfen?
- Dịch: Xe hỏng – Đón tôi nhé?; Không hiểu – Nhắc lại nhé?; Mai thi – Phải học; Không làm nổi – Giúp tôi nhé?
- Giải thích: Ghép đúng nguyên nhân và câu đề nghị/nghĩa vụ tương ứng với **muss / kannst / können**.

**Câu 52** · `noi_o`
- Đề: Nối câu hỏi Perfekt với câu trả lời khớp nghĩa. Cột trái: Wo warst du? | Was hast du gegessen? | Mit wem hast du gesprochen? | Wann bist du gekommen? Cột phải: Mit Julia. | Um 18 Uhr. | Eine Pizza. | Ich bin ins Kino gegangen.
- Đáp án: Wo warst du? ↔ Ich bin ins Kino gegangen.; Was hast du gegessen? ↔ Eine Pizza.; Mit wem hast du gesprochen? ↔ Mit Julia.; Wann bist du gekommen? ↔ Um 18 Uhr.
- Dịch: Bạn ở đâu? – Đi xem phim; Ăn gì? – Pizza; Nói với ai? – Với Julia; Đến khi nào? – Lúc 18 giờ.
- Giải thích: Khớp từ hỏi `Wo / Was / Mit wem / Wann` với thông tin tương ứng.

---

#### NHÓM 6: ĐIỀN 2 CHỖ TRỐNG TẠO CÂU (`dien_tao_cau` — Câu 53 → 62)

**Câu 53** · `dien_tao_cau`
- Đề: Điền 2 từ (Perfekt của `machen`): `Gestern [1] wir einen Ausflug [2].`
- Đáp án: [1] haben; [2] gemacht
- Dịch: Hôm qua chúng tôi đã đi dã ngoại.
- Giải thích: `machen` dùng `haben` (ngôi `wir` → **haben**) + PII **gemacht**.

**Câu 54** · `dien_tao_cau`
- Đề: Điền 2 từ (Perfekt của `fahren`): `Am Wochenende [1] meine Eltern nach Dresden [2].`
- Đáp án: [1] sind; [2] gefahren
- Dịch: Cuối tuần bố mẹ tôi đã đi Dresden.
- Giải thích: `fahren` dùng `sein` (`meine Eltern` → **sind**) + PII **gefahren**.

**Câu 55** · `dien_tao_cau`
- Đề: Điền 2 từ (Perfekt của `fotografieren`): `[1] du schon die Kirche [2]?`
- Đáp án: [1] Hast; [2] fotografiert
- Dịch: Bạn đã chụp ảnh nhà thờ chưa?
- Giải thích: Ngôi `du` + `haben` → **Hast**; `fotografieren` không thêm `ge-` → **fotografiert**.

**Câu 56** · `dien_tao_cau`
- Đề: Điền 2 từ (Perfekt của `kommen`): `Wann [1] ihr gestern nach Hause [2]?`
- Đáp án: [1] seid; [2] gekommen
- Dịch: Hôm qua các bạn đã về nhà lúc mấy giờ?
- Giải thích: `kommen` dùng `sein` (ngôi `ihr` → **seid**) + PII **gekommen**.

**Câu 57** · `dien_tao_cau`
- Đề: Điền 2 từ (Perfekt của `lesen`): `Mein Bruder [1] am Abend die Zeitung [2].`
- Đáp án: [1] hat; [2] gelesen
- Dịch: Buổi tối anh trai tôi đã đọc báo.
- Giải thích: `lesen` dùng `haben` (ngôi `er` → **hat**) + PII **gelesen**.

**Câu 58** · `dien_tao_cau`
- Đề: Điền 2 từ (`wollen` + `studieren`): `Lukas [1] nächstes Jahr in Wien [2].`
- Đáp án: [1] will; [2] studieren
- Dịch: Năm tới Lukas muốn học đại học ở Viên.
- Giải thích: `wollen` ngôi `er` → **will**; động từ cuối câu giữ nguyên mẫu **studieren**.

**Câu 59** · `dien_tao_cau`
- Đề: Điền 2 từ (`müssen` + `kochen`): `Ich [1] heute Abend für meine Familie [2].`
- Đáp án: [1] muss; [2] kochen
- Dịch: Tối nay tôi phải nấu ăn cho gia đình mình.
- Giải thích: `müssen` ngôi `ich` → **muss**; động từ cuối câu giữ nguyên mẫu **kochen**.

**Câu 60** · `dien_tao_cau`
- Đề: Điền 2 từ (`können` + `abholen`): `[1] du mich bitte vom Bahnhof [2]?`
- Đáp án: [1] Kannst; [2] abholen
- Dịch: Bạn có thể đón tôi ở nhà ga được không?
- Giải thích: Câu hỏi Ja/Nein: `können` ngôi `du` → **Kannst**; động từ tách viết liền nguyên mẫu cuối câu → **abholen**.

**Câu 61** · `dien_tao_cau`
- Đề: Điền 2 từ (chỉ đường): `Gehen Sie [1] und an der Kreuzung [2].` (đi thẳng / rẽ phải)
- Đáp án: [1] geradeaus; [2] rechts
- Dịch: Ngài đi thẳng và đến ngã tư thì rẽ phải.
- Giải thích: Đi thẳng = **geradeaus**, rẽ phải = **rechts**.

**Câu 62** · `dien_tao_cau`
- Đề: Điền 2 từ (Perfekt của `arbeiten`): `Früher [1] Frau Nguyen in einer Apotheke [2].`
- Đáp án: [1] hat; [2] gearbeitet
- Dịch: Trước đây bà Nguyễn đã làm việc ở một hiệu thuốc.
- Giải thích: `arbeiten` dùng `haben` (ngôi `sie` → **hat**) + PII **gearbeitet**.

---

#### NHÓM 7: NGHE `de-DE` VÀ ĐIỀN TỪ (`nghe_dien` — Câu 63 → 72)

**Câu 63** · `nghe_dien`
- Audio: Gehen Sie geradeaus über die Brücke.
- Đề: Gehen Sie geradeaus über die ___.
- Đáp án: Brücke
- Dịch: Ngài hãy đi thẳng qua cây cầu.
- Giải thích: Từ cần điền là **Brücke** (*die Brücke* = cây cầu).

**Câu 64** · `nghe_dien`
- Audio: An der Ampel gehen Sie bitte links.
- Đề: An der ___ gehen Sie bitte links.
- Đáp án: Ampel
- Dịch: Ở đèn giao thông xin ngài rẽ trái.
- Giải thích: Từ cần điền là **Ampel** (*die Ampel* = đèn giao thông).

**Câu 65** · `nghe_dien`
- Audio: Ich muss heute leider bis zwanzig Uhr arbeiten.
- Đề: Ich ___ heute leider bis zwanzig Uhr arbeiten.
- Đáp án: muss
- Dịch: Tiếc là hôm nay tôi phải làm việc đến 20 giờ.
- Giải thích: Ngôi `ich` của `müssen` là **muss**.

**Câu 66** · `nghe_dien`
- Audio: Wollt ihr am Samstag ein Konzert besuchen?
- Đề: ___ ihr am Samstag ein Konzert besuchen?
- Đáp án: Wollt
- Dịch: Thứ Bảy các bạn có muốn đi xem một buổi hòa nhạc không?
- Giải thích: Ngôi `ihr` của `wollen` là **Wollt**.

**Câu 67** · `nghe_dien`
- Audio: Kannst du mir bitte kurz helfen?
- Đề: ___ du mir bitte kurz helfen?
- Đáp án: Kannst
- Dịch: Bạn có thể giúp tôi một chút được không?
- Giải thích: Ngôi `du` của `können` là **Kannst**.

**Câu 68** · `nghe_dien`
- Audio: Gestern sind wir zu Fuß zur Schule gelaufen.
- Đề: Gestern sind wir zu Fuß zur Schule ___.
- Đáp án: gelaufen
- Dịch: Hôm qua chúng tôi đã chạy/đi bộ đến trường.
- Giải thích: Partizip II của `laufen` là **gelaufen**.

**Câu 69** · `nghe_dien`
- Audio: Hast du schon mit dem Lehrer gesprochen?
- Đề: Hast du schon mit dem Lehrer ___?
- Đáp án: gesprochen
- Dịch: Bạn đã nói chuyện với thầy giáo chưa?
- Giải thích: Partizip II của `sprechen` là **gesprochen**.

**Câu 70** · `nghe_dien`
- Audio: Meine Tante hat einen leckeren Kuchen gegessen.
- Đề: Meine Tante hat einen leckeren Kuchen ___.
- Đáp án: gegessen
- Dịch: Cô của tôi đã ăn một chiếc bánh ngọt rất ngon.
- Giải thích: Partizip II của `essen` là **gegessen**.

**Câu 71** · `nghe_dien`
- Audio: Wir sind letztes Jahr nach Österreich gefahren.
- Đề: Wir ___ letztes Jahr nach Österreich gefahren.
- Đáp án: sind
- Dịch: Năm ngoái chúng tôi đã đi sang Áo.
- Giải thích: `fahren` đi với `sein`, ngôi `wir` là **sind**.

**Câu 72** · `nghe_dien`
- Audio: Die Studenten haben im Park viele Blumen fotografiert.
- Đề: Die Studenten haben im Park viele Blumen ___.
- Đáp án: fotografiert
- Dịch: Các sinh viên đã chụp ảnh rất nhiều hoa trong công viên.
- Giải thích: Partizip II của `fotografieren` (không có `ge-`) là **fotografiert**.

---

#### NHÓM 8: DỊCH CÂU VIỆT → ĐỨC (`dich_cau_vd` — Câu 73 → 80)

**Câu 73** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „Xin lỗi, khách sạn ở đâu ạ?“
- Đáp án: Entschuldigung, wo ist das Hotel?
- Dịch: Xin lỗi, khách sạn ở đâu ạ?
- Giải thích: `das Hotel` (giống trung, Nominativ) → **Entschuldigung, wo ist das Hotel?**

**Câu 74** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „Ngài hãy đi thẳng rồi rẽ trái.“ (dùng `Sie`)
- Đáp án: Gehen Sie geradeaus und dann links. / Gehen Sie geradeaus, dann links.
- Dịch: Ngài hãy đi thẳng rồi rẽ trái.
- Giải thích: Mệnh lệnh lịch sự `Gehen Sie` + `geradeaus` + `dann links` → **Gehen Sie geradeaus und dann links.**

**Câu 75** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „Tôi muốn học tiếng Đức.“
- Đáp án: Ich will Deutsch lernen.
- Dịch: Tôi muốn học tiếng Đức.
- Giải thích: `ich will` ở vị trí 2, nguyên mẫu `lernen` ở cuối câu → **Ich will Deutsch lernen.**

**Câu 76** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „Anh ấy phải làm việc hôm nay.“
- Đáp án: Er muss heute arbeiten. / Heute muss er arbeiten.
- Dịch: Anh ấy phải làm việc hôm nay.
- Giải thích: `er muss` + `heute` + `arbeiten` → **Er muss heute arbeiten.**

**Câu 77** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „Bạn có thể giúp tôi không?“ (dùng `du`)
- Đáp án: Kannst du mir helfen?
- Dịch: Bạn có thể giúp tôi không?
- Giải thích: `helfen` đi với Dativ (`mir`); câu hỏi đảo `Kannst` lên đầu → **Kannst du mir helfen?**

**Câu 78** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „Hôm qua tôi đã đi xem phim.“ (ins Kino)
- Đáp án: Gestern bin ich ins Kino gegangen. / Ich bin gestern ins Kino gegangen.
- Dịch: Hôm qua tôi đã đi xem phim.
- Giải thích: `gehen` dùng `sein` (`ich bin`) + `gegangen` cuối câu → **Gestern bin ich ins Kino gegangen.**

**Câu 79** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „Chúng tôi đã ăn bánh ngọt.“ (Kuchen)
- Đáp án: Wir haben Kuchen gegessen.
- Dịch: Chúng tôi đã ăn bánh ngọt.
- Giải thích: `essen` dùng `haben` (`wir haben`) + `gegessen` → **Wir haben Kuchen gegessen.**

**Câu 80** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „Cô ấy đã chụp ảnh những bông hoa.“ (die Blumen)
- Đáp án: Sie hat die Blumen fotografiert.
- Dịch: Cô ấy đã chụp ảnh những bông hoa.
- Giải thích: `fotografieren` → **fotografiert** (không `ge-`) → **Sie hat die Blumen fotografiert.**

---

#### NHÓM 9: DỊCH CÂU ĐỨC → VIỆT (`dich_cau_dv` — Câu 81 → 88)

**Câu 81** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Nehmen Sie die erste Straße rechts, da ist die Post.“
- Đáp án: Ngài hãy rẽ vào con đường thứ nhất bên phải, kia là bưu điện. / Đi vào con đường đầu tiên bên phải, bưu điện ở đó.
- Dịch: Ngài hãy rẽ vào con đường thứ nhất bên phải, kia là bưu điện.
- Giải thích: `die erste Straße rechts` = con đường thứ nhất bên phải; `die Post` = bưu điện.

**Câu 82** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Mein Auto ist kaputt. Kannst du mich bitte abholen?“
- Đáp án: Xe ô tô của tôi bị hỏng. Bạn có thể đón tôi được không? / Xe tôi hỏng rồi. Bạn đón tôi nhé?
- Dịch: Xe ô tô của tôi bị hỏng. Bạn có thể đón tôi được không?
- Giải thích: `kaputt` = hỏng; `abholen` = đón → **Xe ô tô của tôi bị hỏng. Bạn có thể đón tôi được không?**

**Câu 83** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Das Ticket kostet 80 Euro. Das ist leider zu teuer für mich.“
- Đáp án: Chiếc vé giá 80 euro. Tiếc là quá đắt đối với tôi. / Vé giá 80 euro. Thật tiếc là nó quá đắt với tôi.
- Dịch: Chiếc vé giá 80 euro. Tiếc là quá đắt đối với tôi.
- Giải thích: `leider` = tiếc là; `zu teuer für mich` = quá đắt với tôi.

**Câu 84** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Wir müssen heute früh schlafen, weil wir morgen eine Prüfung haben.“
- Đáp án: Hôm nay chúng tôi phải ngủ sớm vì ngày mai chúng tôi có một kỳ thi.
- Dịch: Hôm nay chúng tôi phải ngủ sớm vì ngày mai chúng tôi có một kỳ thi.
- Giải thích: `müssen ... schlafen` = phải ngủ; `eine Prüfung` = một kỳ thi.

**Câu 85** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Seid ihr am Wochenende nach Berlin gefahren?“
- Đáp án: Cuối tuần các bạn đã đi Berlin phải không? / Cuối tuần các bạn có đi đến Berlin không?
- Dịch: Cuối tuần các bạn đã đi Berlin phải không?
- Giải thích: Perfekt của `fahren` với ngôi `ihr` (**Seid ihr ... gefahren?**).

**Câu 86** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Meine Oma hat ihre Brille im Wohnzimmer gefunden.“
- Đáp án: Bà tôi đã tìm thấy cặp kính của bà trong phòng khách.
- Dịch: Bà tôi đã tìm thấy cặp kính của bà trong phòng khách.
- Giải thích: `hat ... gefunden` = đã tìm thấy; `die Brille` = cặp kính.

**Câu 87** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Haben Sie letzte Nacht gut geschlafen?“
- Đáp án: Đêm qua ngài có ngủ ngon không? / Tối qua ông/bà ngủ có ngon không?
- Dịch: Đêm qua ngài có ngủ ngon không?
- Giải thích: `letzte Nacht` = đêm qua; `haben ... geschlafen` = đã ngủ.

**Câu 88** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Wann bist du nach Deutschland gekommen?“
- Đáp án: Bạn đã đến Đức khi nào? / Khi nào bạn sang Đức?
- Dịch: Bạn đã đến Đức khi nào?
- Giải thích: `Wann` = khi nào; `bist ... gekommen` = đã đến (Perfekt của `kommen`).

---

#### NHÓM 10: SẮP XẾP TỪ THÀNH CÂU (`sap_xep_cau` — Câu 89 → 98)

**Câu 89** · `sap_xep_cau`
- Đề: Sắp xếp: [Sie | über | Gehen | die Brücke | geradeaus]
- Đáp án: Gehen Sie geradeaus über die Brücke.
- Dịch: Ngài hãy đi thẳng qua cây cầu.
- Giải thích: Mệnh lệnh lịch sự đưa `Gehen Sie` lên đầu: **Gehen Sie geradeaus über die Brücke.**

**Câu 90** · `sap_xep_cau`
- Đề: Sắp xếp: [will | in München | Mein Bruder | studieren]
- Đáp án: Mein Bruder will in München studieren.
- Dịch: Anh trai tôi muốn học đại học ở München.
- Giải thích: `will` ở vị trí 2, `studieren` ở cuối câu: **Mein Bruder will in München studieren.**

**Câu 91** · `sap_xep_cau`
- Đề: Sắp xếp: [muss | Reis | heute | Ich | kochen]
- Đáp án: Ich muss heute Reis kochen. / Heute muss ich Reis kochen.
- Dịch: Hôm nay tôi phải nấu cơm.
- Giải thích: **Ich muss heute Reis kochen.** (`muss` vị trí 2, `kochen` cuối câu).

**Câu 92** · `sap_xep_cau`
- Đề: Sắp xếp: [Sie | bitte | Können | wiederholen | das]
- Đáp án: Können Sie das bitte wiederholen?
- Dịch: Ngài có thể vui lòng nhắc lại điều đó không?
- Giải thích: Câu hỏi Ja/Nein: **Können Sie das bitte wiederholen?**

**Câu 93** · `sap_xep_cau`
- Đề: Sắp xếp: [hat | eine Prüfung | Julia | gemacht | heute]
- Đáp án: Julia hat heute eine Prüfung gemacht. / Heute hat Julia eine Prüfung gemacht.
- Dịch: Hôm nay Julia đã làm một bài thi.
- Giải thích: `hat` ở vị trí 2, `gemacht` ở cuối câu: **Julia hat heute eine Prüfung gemacht.**

**Câu 94** · `sap_xep_cau`
- Đề: Sắp xếp: [sind | nach Italien | Wir | gefahren | im Sommer]
- Đáp án: Wir sind im Sommer nach Italien gefahren. / Im Sommer sind wir nach Italien gefahren.
- Dịch: Mùa hè chúng tôi đã đi Ý.
- Giải thích: `sind` ở vị trí 2, `gefahren` ở cuối câu: **Wir sind im Sommer nach Italien gefahren.**

**Câu 95** · `sap_xep_cau`
- Đề: Sắp xếp: [hat | bei einer Bank | Mein Vater | gearbeitet]
- Đáp án: Mein Vater hat bei einer Bank gearbeitet.
- Dịch: Bố tôi đã làm việc tại một ngân hàng.
- Giải thích: **Mein Vater hat bei einer Bank gearbeitet.** (`gearbeitet` cuối câu).

**Câu 96** · `sap_xep_cau`
- Đề: Sắp xếp: [du | den Test | Hast | dem Lehrer | gegeben]
- Đáp án: Hast du dem Lehrer den Test gegeben?
- Dịch: Bạn đã nộp bài kiểm tra cho thầy giáo chưa?
- Giải thích: Câu hỏi Ja/Nein: **Hast du dem Lehrer den Test gegeben?**

**Câu 97** · `sap_xep_cau`
- Đề: Sắp xếp: [haben | Wir | gesprochen | mit Anna | lange]
- Đáp án: Wir haben lange mit Anna gesprochen.
- Dịch: Chúng tôi đã nói chuyện rất lâu với Anna.
- Giải thích: **Wir haben lange mit Anna gesprochen.** (`gesprochen` cuối câu).

**Câu 98** · `sap_xep_cau`
- Đề: Sắp xếp: [ist | ins Kino | gestern | gegangen | Tom]
- Đáp án: Tom ist gestern ins Kino gegangen. / Gestern ist Tom ins Kino gegangen.
- Dịch: Hôm qua Tom đã đi xem phim.
- Giải thích: **Tom ist gestern ins Kino gegangen.** (`ist` vị trí 2, `gegangen` cuối câu).

---

#### NHÓM 11: PHÂN LOẠI `der / die / das` (`phan_loai_giong` — Câu 99 → 102)

**Câu 99** · `phan_loai_giong`
- Đề: Xếp 4 danh từ vào đúng mạo từ: Bahnhof | Kreuzung | Kino | Park
- Đáp án: Bahnhof = der; Kreuzung = die; Kino = das; Park = der
- Dịch: nhà ga; ngã tư; rạp chiếu phim; công viên.
- Giải thích: **der Bahnhof**, **die Kreuzung** (`-ung` → giống cái), **das Kino**, **der Park**.

**Câu 100** · `phan_loai_giong`
- Đề: Xếp 4 danh từ vào đúng mạo từ: Brücke | Hotel | Fischmarkt | Ampel
- Đáp án: Brücke = die; Hotel = das; Fischmarkt = der; Ampel = die
- Dịch: cây cầu; khách sạn; chợ cá; đèn giao thông.
- Giải thích: **die Brücke**, **das Hotel**, **der Fischmarkt**, **die Ampel**.

**Câu 101** · `phan_loai_giong`
- Đề: Xếp 4 danh từ vào đúng mạo từ: Prüfung | Test | Ticket | Brille
- Đáp án: Prüfung = die; Test = der; Ticket = das; Brille = die
- Dịch: kỳ thi; bài kiểm tra; vé; cặp kính.
- Giải thích: **die Prüfung**, **der Test**, **das Ticket**, **die Brille**.

**Câu 102** · `phan_loai_giong`
- Đề: Xếp 4 danh từ vào đúng mạo từ: Krankenhaus | Apotheke | Flughafen | Straße
- Đáp án: Krankenhaus = das; Apotheke = die; Flughafen = der; Straße = die
- Dịch: bệnh viện; hiệu thuốc; sân bay; con đường.
- Giải thích: **das Krankenhaus** (`das Haus`), **die Apotheke**, **der Flughafen**, **die Straße**.

---

#### NHÓM 12: TÌM LỖI VÀ SỬA CÂU (`tim_loi_sai` — Câu 103 → 112)

**Câu 103** · `tim_loi_sai`
- Đề: Câu sai: „Ich habe gestern ins Kino gegangen.“ Hãy sửa lại.
- Đáp án: Ich bin gestern ins Kino gegangen.
- Dịch: Hôm qua tôi đã đi xem phim.
- Giải thích: `gehen` là động từ chuyển động → phải dùng `sein` (**bin**), không dùng `habe`. Câu đúng: **Ich bin gestern ins Kino gegangen.**

**Câu 104** · `tim_loi_sai`
- Đề: Câu sai: „Sie hat die Blumen gefotografiert.“ Hãy sửa lại.
- Đáp án: Sie hat die Blumen fotografiert.
- Dịch: Cô ấy đã chụp ảnh những bông hoa.
- Giải thích: Động từ đuôi `-ieren` không thêm `ge-` → **fotografiert**. Câu đúng: **Sie hat die Blumen fotografiert.**

**Câu 105** · `tim_loi_sai`
- Đề: Câu sai: „Er willt nach Deutschland fliegen.“ Hãy sửa lại.
- Đáp án: Er will nach Deutschland fliegen.
- Dịch: Anh ấy muốn bay sang Đức.
- Giải thích: Ngôi `er` của `wollen` là **will** (không có `-t`). Câu đúng: **Er will nach Deutschland fliegen.**

**Câu 106** · `tim_loi_sai`
- Đề: Câu sai: „Wir haben nach Hamburg gefahren.“ Hãy sửa lại.
- Đáp án: Wir sind nach Hamburg gefahren.
- Dịch: Chúng tôi đã đi đến Hamburg.
- Giải thích: `fahren` chỉ chuyển động → dùng `sein` (**sind**). Câu đúng: **Wir sind nach Hamburg gefahren.**

**Câu 107** · `tim_loi_sai`
- Đề: Câu sai: „Ich muss heute lerne Deutsch.“ Hãy sửa lại.
- Đáp án: Ich muss heute Deutsch lernen.
- Dịch: Hôm nay tôi phải học tiếng Đức.
- Giải thích: Có Modalverb `muss` thì động từ chính đứng cuối câu ở dạng nguyên mẫu (**lernen**). Câu đúng: **Ich muss heute Deutsch lernen.**

**Câu 108** · `tim_loi_sai`
- Đề: Câu sai: „Ihr musst jetzt nach Hause gehen.“ Hãy sửa lại.
- Đáp án: Ihr müsst jetzt nach Hause gehen.
- Dịch: Bây giờ các bạn phải về nhà.
- Giải thích: Ngôi `ihr` của `müssen` có Umlaut → **müsst**. Câu đúng: **Ihr müsst jetzt nach Hause gehen.**

**Câu 109** · `tim_loi_sai`
- Đề: Câu sai: „Herr Meier hat Kuchen geessen.“ Hãy sửa lại.
- Đáp án: Herr Meier hat Kuchen gegessen.
- Dịch: Ông Meier đã ăn bánh ngọt.
- Giải thích: Partizip II của `essen` là **gegessen** (có chữ `g` ở giữa). Câu đúng: **Herr Meier hat Kuchen gegessen.**

**Câu 110** · `tim_loi_sai`
- Đề: Câu sai: „Ich habe bei einer Bank gearbeitt.“ Hãy sửa lại.
- Đáp án: Ich habe bei einer Bank gearbeitet.
- Dịch: Tôi đã làm việc tại một ngân hàng.
- Giải thích: Gốc `arbeit-` tận cùng `-t` phải thêm `-et` → **gearbeitet**. Câu đúng: **Ich habe bei einer Bank gearbeitet.**

**Câu 111** · `tim_loi_sai`
- Đề: Câu sai: „Sind Sie gut geschlafen?“ Hãy sửa lại.
- Đáp án: Haben Sie gut geschlafen?
- Dịch: Ngài có ngủ ngon không?
- Giải thích: `schlafen` dùng trợ động từ `haben` (**Haben**). Câu đúng: **Haben Sie gut geschlafen?**

**Câu 112** · `tim_loi_sai`
- Đề: Câu sai: „Gehen Sie geradeaus, dann die zwei Straße links.“ Hãy sửa lại.
- Đáp án: Gehen Sie geradeaus, dann die zweite Straße links.
- Dịch: Ngài đi thẳng, sau đó rẽ vào con đường thứ hai bên trái.
- Giải thích: Phải dùng số thứ tự **zweite** (*die zweite Straße*). Câu đúng: **Gehen Sie geradeaus, dann die zweite Straße links.**

---

#### NHÓM 13: ĐỌC HIỂU ĐÚNG / SAI — RICHTIG / FALSCH (`dung_sai` — Câu 113 → 118)

**Đoạn văn A** (hiển thị phía trên Câu 113–115):
> *„Am Samstag will Lukas das Konzert in der Stadt sehen. Ein Ticket kostet 75 Euro, aber er hat genug Geld. Leider ist sein Auto kaputt. Deshalb muss er mit dem Bus zum Bahnhof fahren. Vom Bahnhof geht er geradeaus über die Brücke und an der Kreuzung links. Da ist die Konzerthalle.“*
> **Dịch:** *„Thứ Bảy Lukas muốn xem buổi hòa nhạc trong thành phố. Một chiếc vé giá 75 euro, nhưng cậu ấy có đủ tiền. Tiếc là xe ô tô của cậu ấy bị hỏng. Vì vậy cậu ấy phải đi xe buýt ra nhà ga. Từ nhà ga cậu ấy đi thẳng qua cầu và ở ngã tư rẽ trái. Kia là nhà hát hòa nhạc.“*

**Câu 113** · `dung_sai`
- Đề: Mệnh đề: „Das Ticket ist zu teuer für Lukas.“
- Đáp án: Falsch
- Dịch: Chiếc vé quá đắt đối với Lukas.
- Giải thích: **Falsch** — đoạn văn nói *er hat genug Geld* (cậu ấy có đủ tiền).

**Câu 114** · `dung_sai`
- Đề: Mệnh đề: „Lukas fährt mit dem Auto zum Bahnhof.“
- Đáp án: Falsch
- Dịch: Lukas lái ô tô ra nhà ga.
- Giải thích: **Falsch** — xe ô tô của cậu ấy bị hỏng (*sein Auto ist kaputt*), nên cậu ấy phải đi bằng xe buýt (*mit dem Bus*).

**Câu 115** · `dung_sai`
- Đề: Mệnh đề: „Vom Bahnhof muss Lukas über die Brücke gehen.“
- Đáp án: Richtig
- Dịch: Từ nhà ga Lukas phải đi qua cây cầu.
- Giải thích: **Richtig** — đoạn văn ghi rõ *Vom Bahnhof geht er geradeaus über die Brücke*.

**Đoạn văn B** (hiển thị phía trên Câu 116–118):
> *„Letzte Woche ist Anna nach Wien gefahren. Sie hat dort ihre Freundin Maria besucht. Zusammen haben sie ein Museum besucht und viele alte Häuser fotografiert. Am Abend sind sie in ein Restaurant gegangen und haben Suppe und Kuchen gegessen. Anna hat sehr gut geschlafen.“*
> **Dịch:** *„Tuần trước Anna đã đi Viên. Cô ấy đã thăm bạn gái Maria ở đó. Họ đã cùng nhau thăm một bảo tàng và chụp ảnh nhiều ngôi nhà cổ. Buổi tối họ đã đi vào một nhà hàng và ăn súp cùng bánh ngọt. Anna đã ngủ rất ngon.“*

**Câu 116** · `dung_sai`
- Đề: Mệnh đề: „Anna ist letzte Woche nach Berlin gefahren.“
- Đáp án: Falsch
- Dịch: Tuần trước Anna đã đi Berlin.
- Giải thích: **Falsch** — đoạn văn nói Anna đã đi **Wien** (*nach Wien gefahren*), không phải Berlin.

**Câu 117** · `dung_sai`
- Đề: Mệnh đề: „Anna und Maria haben alte Häuser fotografiert.“
- Đáp án: Richtig
- Dịch: Anna và Maria đã chụp ảnh những ngôi nhà cổ.
- Giải thích: **Richtig** — đoạn văn ghi rõ *viele alte Häuser fotografiert*.

**Câu 118** · `dung_sai`
- Đề: Mệnh đề: „Am Abend haben sie im Restaurant gegessen.“
- Đáp án: Richtig
- Dịch: Buổi tối họ đã ăn ở nhà hàng.
- Giải thích: **Richtig** — *Am Abend sind sie in ein Restaurant gegangen und haben Suppe und Kuchen gegessen.*

---

#### NHÓM 14: SẮP XẾP HỘI THOẠI (`hoi_thoai_sap_xep` — Câu 119 → 122)

**Câu 119** · `hoi_thoai_sap_xep`
- Đề: Sắp xếp các lượt lời thành hội thoại đúng. Tình huống: hỏi đường đến hiệu thuốc.
- Thứ tự đúng:
  1. A: „Entschuldigung, ich suche eine Apotheke.“ — Xin lỗi, tôi đang tìm một hiệu thuốc.
  2. B: „Das ist ganz einfach. Gehen Sie hier geradeaus.“ — Rất đơn giản. Ngài đi thẳng ở đây.
  3. A: „Und dann?“ — Và sau đó?
  4. B: „An der Ampel gehen Sie rechts. Da sehen Sie die Apotheke.“ — Ở đèn giao thông ngài rẽ phải. Ngài sẽ thấy hiệu thuốc.
  5. A: „Vielen Dank!“ — Cảm ơn rất nhiều!
- Đáp án: 1 → 2 → 3 → 4 → 5
- Dịch: (như từng lượt trên)
- Giải thích: Hỏi đường → chỉ bước 1 → hỏi tiếp → chỉ bước 2 → cảm ơn. Thứ tự 1 → 2 → 3 → 4 → 5.

**Câu 120** · `hoi_thoai_sap_xep`
- Đề: Sắp xếp các lượt lời thành hội thoại đúng. Tình huống: nhờ bạn đón.
- Thứ tự đúng:
  1. Lan: „Hallo Tom, kannst du mich heute Abend abholen?“ — Chào Tom, tối nay bạn đón mình được không?
  2. Tom: „Warum? Wo ist dein Auto?“ — Sao vậy? Xe của bạn đâu?
  3. Lan: „Mein Auto ist leider kaputt.“ — Xe mình tiếc là bị hỏng rồi.
  4. Tom: „Kein Problem! Um wie viel Uhr soll ich kommen?“ — Không vấn đề gì! Mấy giờ mình nên đến?
  5. Lan: „Um 19 Uhr am Bahnhof. Danke dir!“ — Lúc 19 giờ ở nhà ga. Cảm ơn bạn!
- Đáp án: 1 → 2 → 3 → 4 → 5
- Dịch: (như từng lượt trên)
- Giải thích: Nhờ đón → hỏi lý do → giải thích xe hỏng → đồng ý và hỏi giờ → báo giờ và cảm ơn. Thứ tự 1 → 2 → 3 → 4 → 5.

**Câu 121** · `hoi_thoai_sap_xep`
- Đề: Sắp xếp các lượt lời thành hội thoại đúng. Tình huống: hỏi thăm cuối tuần.
- Thứ tự đúng:
  1. A: „Hallo Paul! Was hast du am Wochenende gemacht?“ — Chào Paul! Cuối tuần bạn đã làm gì?
  2. B: „Ich bin mit meiner Familie nach Hamburg gefahren.“ — Mình đã đi Hamburg cùng gia đình.
  3. A: „Cool! Habt ihr den Fischmarkt besucht?“ — Tuyệt quá! Các bạn có thăm chợ cá không?
  4. B: „Ja, wir haben dort Fisch gegessen und viele Fotos gemacht.“ — Có, bọn mình đã ăn cá ở đó và chụp nhiều ảnh.
  5. A: „Das klingt super!“ — Nghe tuyệt thật đấy!
- Đáp án: 1 → 2 → 3 → 4 → 5
- Dịch: (như từng lượt trên)
- Giải thích: Hỏi cuối tuần → trả lời đi Hamburg → hỏi chi tiết → kể hoạt động → khen ngợi. Thứ tự 1 → 2 → 3 → 4 → 5.

**Câu 122** · `hoi_thoai_sap_xep`
- Đề: Sắp xếp các lượt lời thành hội thoại đúng. Tình huống: rủ đi học bài.
- Thứ tự đúng:
  1. A: „Willst du heute Nachmittag ins Kino gehen?“ — Chiều nay bạn có muốn đi xem phim không?
  2. B: „Ich will gern, aber ich kann leider nicht.“ — Mình rất muốn, nhưng tiếc là mình không thể.
  3. A: „Warum kannst du nicht?“ — Tại sao bạn không thể?
  4. B: „Morgen habe ich eine Deutschprüfung. Ich muss lernen.“ — Ngày mai mình có kỳ thi tiếng Đức. Mình phải học bài.
  5. A: „Ach so! Dann viel Erfolg morgen!“ — À ra vậy! Vậy chúc bạn ngày mai thi tốt nhé!
- Đáp án: 1 → 2 → 3 → 4 → 5
- Dịch: (như từng lượt trên)
- Giải thích: Rủ đi chơi → từ chối lịch sự → hỏi lý do → giải thích phải ôn thi → chúc thi tốt. Thứ tự 1 → 2 → 3 → 4 → 5.

---

#### NHÓM 15: 🆕 PHÂN LOẠI `haben` / `sein` (`chon_haben_sein` — Câu 123 → 130)
Mỗi câu gồm **4 hàng**; chọn trợ động từ đúng (`haben` hay `sein`) cho từng động từ/câu.

**Câu 123** · `chon_haben_sein`
- Đề: a) `gehen` (đi bộ) · b) `essen` (ăn) · c) `fahren` (đi xe) · d) `hören` (nghe)
- Đáp án: a) sein; b) haben; c) sein; d) haben
- Dịch: đi bộ; ăn; đi xe; nghe.
- Giải thích: `gehen, fahren` chỉ chuyển động → **sein**; `essen, hören` → **haben**.

**Câu 124** · `chon_haben_sein`
- Đề: a) `laufen` (chạy) · b) `finden` (tìm thấy) · c) `kommen` (đến) · d) `sprechen` (nói chuyện)
- Đáp án: a) sein; b) haben; c) sein; d) haben
- Dịch: chạy; tìm thấy; đến; nói chuyện.
- Giải thích: `laufen, kommen` chỉ chuyển động → **sein**; `finden, sprechen` → **haben**.

**Câu 125** · `chon_haben_sein`
- Đề: a) `schlafen` (ngủ) · b) `lesen` (đọc) · c) `fliegen` (bay) · d) `geben` (đưa)
- Đáp án: a) haben; b) haben; c) sein; d) haben
- Dịch: ngủ; đọc; bay; đưa.
- Giải thích: Chỉ `fliegen` chỉ chuyển động → **sein**; `schlafen, lesen, geben` → **haben**.

**Câu 126** · `chon_haben_sein`
- Đề: a) `arbeiten` (làm việc) · b) `fotografieren` (chụp ảnh) · c) `bleiben` (ở lại) · d) `lernen` (học)
- Đáp án: a) haben; b) haben; c) sein; d) haben
- Dịch: làm việc; chụp ảnh; ở lại; học.
- Giải thích: `bleiben` là ngoại lệ bắt buộc dùng **sein**; 3 động từ còn lại dùng **haben**.

**Câu 127** · `chon_haben_sein`
- Đề: a) „Ich ___ ins Kino gegangen.“ · b) „Er ___ ein Buch gelesen.“ · c) „Wir ___ Musik gehört.“ · d) „Sie ___ nach Bonn gefahren.“
- Đáp án: a) sein (bin); b) haben (hat); c) haben (haben); d) sein (sind)
- Dịch: Tôi đã đi xem phim; Anh ấy đã đọc sách; Chúng tôi đã nghe nhạc; Họ đã đi Bonn.
- Giải thích: `gegangen, gefahren` → **sein**; `gelesen, gehört` → **haben**.

**Câu 128** · `chon_haben_sein`
- Đề: a) „Ihr ___ zur Schule gelaufen.“ · b) „Du ___ gut geschlafen.“ · c) „Anna ___ die Brille gefunden.“ · d) „Wann ___ du gekommen?“
- Đáp án: a) sein (seid); b) haben (hast); c) haben (hat); d) sein (bist)
- Dịch: Các bạn đã chạy đến trường; Bạn đã ngủ ngon; Anna đã tìm thấy kính; Bạn đến khi nào?
- Giải thích: `gelaufen, gekommen` → **sein**; `geschlafen, gefunden` → **haben**.

**Câu 129** · `chon_haben_sein`
- Đề: a) „Wir ___ mit dem Lehrer gesprochen.“ · b) „Ich ___ bei einer Bank gearbeitet.“ · c) „Der Bus ___ um acht abgefahren.“ · d) „Er ___ Kuchen gegessen.“
- Đáp án: a) haben (haben); b) haben (habe); c) sein (ist); d) haben (hat)
- Dịch: Chúng tôi đã nói chuyện với thầy; Tôi đã làm việc ở ngân hàng; Xe buýt đã khởi hành lúc 8 giờ; Anh ấy đã ăn bánh.
- Giải thích: `abgefahren` (`abfahren`) chỉ chuyển động → **sein**; còn lại dùng **haben**.

**Câu 130** · `chon_haben_sein`
- Đề: a) „Meine Schwester ___ in Berlin studiert.“ · b) „Wir ___ im Park spazieren gegangen.“ · c) „Hast/Bist du die Prüfung gemacht?“ · d) „Die Kinder ___ früh aufgestanden.“
- Đáp án: a) haben (hat); b) sein (sind); c) haben (Hast); d) sein (sind)
- Dịch: Chị tôi đã học đại học ở Berlin; Chúng tôi đã đi dạo ở công viên; Bạn đã thi chưa?; Bọn trẻ đã dậy sớm.
- Giải thích: `gegangen` (chuyển động), `aufgestanden` (đổi trạng thái) → **sein**; `studiert, gemacht` → **haben**.

---

#### NHÓM 16: 🆕 THÀNH LẬP PARTIZIP II (`chia_partizip_ii` — Câu 131 → 138)

**Câu 131** · `chia_partizip_ii`
- Đề: Viết Partizip II của **`machen`**: „Was hast du gestern ___?“
- Đáp án: gemacht
- Dịch: Hôm qua bạn đã làm gì?
- Giải thích: Quy tắc: `ge + mach + t` → **gemacht**.

**Câu 132** · `chia_partizip_ii`
- Đề: Viết Partizip II của **`arbeiten`**: „Mein Vater hat am Samstag ___.“
- Đáp án: gearbeitet
- Dịch: Thứ Bảy bố tôi đã làm việc.
- Giải thích: Gốc tận cùng `-t` → `ge + arbeit + et` → **gearbeitet**.

**Câu 133** · `chia_partizip_ii`
- Đề: Viết Partizip II của **`fotografieren`**: „Wir haben den Bahnhof ___.“
- Đáp án: fotografiert
- Dịch: Chúng tôi đã chụp ảnh nhà ga.
- Giải thích: Đuôi `-ieren` không có `ge-` → **fotografiert**.

**Câu 134** · `chia_partizip_ii`
- Đề: Viết Partizip II của **`fahren`**: „Seid ihr mit dem Zug ___?“
- Đáp án: gefahren
- Dịch: Các bạn đã đi bằng tàu hỏa phải không?
- Giải thích: Bất quy tắc → **gefahren**.

**Câu 135** · `chia_partizip_ii`
- Đề: Viết Partizip II của **`kommen`**: „Der Bus ist pünktlich ___.“
- Đáp án: gekommen
- Dịch: Xe buýt đã đến đúng giờ.
- Giải thích: Bất quy tắc → **gekommen**.

**Câu 136** · `chia_partizip_ii`
- Đề: Viết Partizip II của **`essen`**: „Habt ihr schon zu Abend ___?“
- Đáp án: gegessen
- Dịch: Các bạn đã ăn tối chưa?
- Giải thích: Bất quy tắc (có `g` ở giữa) → **gegessen**.

**Câu 137** · `chia_partizip_ii`
- Đề: Viết Partizip II của **`sprechen`**: „Ich habe gestern mit meiner Oma ___.“
- Đáp án: gesprochen
- Dịch: Hôm qua tôi đã nói chuyện với bà của tôi.
- Giải thích: Bất quy tắc (`e → o`) → **gesprochen**.

**Câu 138** · `chia_partizip_ii`
- Đề: Viết Partizip II của **`gehen`**: „Meine Freunde sind ins Restaurant ___.“
- Đáp án: gegangen
- Dịch: Bạn bè của tôi đã đi vào nhà hàng.
- Giải thích: Bất quy tắc → **gegangen**.

---

#### NHÓM 17: 🆕 NHÌN BẢN ĐỒ CHỈ ĐƯỜNG (`ban_do_chi_duong` — Câu 139 → 144)
Hiển thị bản đồ SVG mini có mũi tên chỉ lộ trình từ điểm xuất phát đến đích.

**Câu 139** · `ban_do_chi_duong`
- Đề: Bản đồ: Đi thẳng, qua cây cầu, thấy công viên rồi rẽ trái. Đích đến là **das Kino**. Chọn câu mô tả đúng:
- Lựa chọn: A. Gehen Sie geradeaus über die Brücke und am Park links. | B. Gehen Sie links über die Brücke und am Park rechts. | C. Gehen Sie rechts über die Brücke und geradeaus. | D. Gehen Sie zurück zum Park.
- Đáp án: A. Gehen Sie geradeaus über die Brücke und am Park links.
- Dịch: Ngài đi thẳng qua cây cầu và ở công viên thì rẽ trái.
- Giải thích: Mũi tên đi thẳng (`geradeaus`), qua cầu (`über die Brücke`), rồi rẽ trái ở công viên (`am Park links`).

**Câu 140** · `ban_do_chi_duong`
- Đề: Bản đồ: Rẽ phải ngay đầu đường, sau đó rẽ trái là tới **der Bahnhof**. Chọn câu đúng:
- Lựa chọn: A. Gehen Sie links und dann rechts. | B. Gehen Sie rechts und dann links. | C. Gehen Sie immer geradeaus. | D. Gehen Sie rechts und wieder rechts.
- Đáp án: B. Gehen Sie rechts und dann links.
- Dịch: Ngài rẽ phải rồi sau đó rẽ trái.
- Giải thích: Mũi tên rẽ phải trước (`rechts`), sau đó rẽ trái (`dann links`) → **Gehen Sie rechts und dann links.**

**Câu 141** · `ban_do_chi_duong`
- Đề: Bản đồ: Đi thẳng gặp công viên, rẽ trái rồi ngay lập tức rẽ phải lại là tới **das Hotel**. Chọn câu đúng:
- Lựa chọn: A. Gehen Sie geradeaus, dann links und gleich wieder rechts. | B. Gehen Sie geradeaus, dann rechts und gleich wieder links. | C. Gehen Sie links, dann geradeaus. | D. Gehen Sie rechts, dann geradeaus.
- Đáp án: A. Gehen Sie geradeaus, dann links und gleich wieder rechts.
- Dịch: Ngài đi thẳng, sau đó rẽ trái rồi ngay lập tức rẽ phải lại.
- Giải thích: Khớp chính xác 3 bước trên bản đồ: **geradeaus → links → gleich wieder rechts**.

**Câu 142** · `ban_do_chi_duong`
- Đề: Bản đồ: Ở ngã tư rẽ phải, đi qua ngã tư thứ nhất, rẽ vào con đường thứ hai bên phải để tới **die Post**. Chọn câu đúng:
- Lựa chọn: A. An der Kreuzung rechts, dann die erste Straße rechts. | B. An der Kreuzung links, dann die zweite Straße links. | C. An der Kreuzung rechts, dann die zweite Straße rechts. | D. Immer geradeaus bis zur Post.
- Đáp án: C. An der Kreuzung rechts, dann die zweite Straße rechts.
- Dịch: Ở ngã tư rẽ phải, sau đó rẽ vào con đường thứ hai bên phải.
- Giải thích: Con đường thứ hai bên phải là **die zweite Straße rechts**.

**Câu 143** · `ban_do_chi_duong`
- Đề: Bản đồ: Ngay đây rẽ trái, đi thẳng dọc con đường, rồi rẽ phải là tới **der Fischmarkt**. Chọn câu đúng:
- Lựa chọn: A. Hier gleich rechts, dann geradeaus, dann links. | B. Hier gleich links, dann geradeaus, dann rechts. | C. Hier geradeaus, dann links. | D. Hier gleich links, dann wieder links.
- Đáp án: B. Hier gleich links, dann geradeaus, dann rechts.
- Dịch: Ngay đây rẽ trái, sau đó đi thẳng, rồi rẽ phải.
- Giải thích: Khớp lộ trình: **gleich links → geradeaus → rechts**.

**Câu 144** · `ban_do_chi_duong`
- Đề: Bản đồ: Đi thẳng đến đèn giao thông (`Ampel`), sau đó rẽ trái là thấy **die Apotheke**. Chọn câu đúng:
- Lựa chọn: A. Gehen Sie geradeaus bis zur Ampel, dann links. | B. Gehen Sie links bis zur Ampel, dann rechts. | C. Gehen Sie über die Brücke, dann rechts. | D. Gehen Sie geradeaus bis zur Ampel, dann rechts.
- Đáp án: A. Gehen Sie geradeaus bis zur Ampel, dann links.
- Dịch: Ngài đi thẳng đến đèn giao thông, sau đó rẽ trái.
- Giải thích: Đi thẳng đến đèn giao thông (`bis zur Ampel`) rồi rẽ trái (`dann links`).

---

#### NHÓM 18: 🆕 CHUYỂN ĐỔI CÂU SANG MODALVERB HOẶC PERFEKT (`chuyen_doi_modal_perfekt` — Câu 145 → 150)

**Câu 145** · `chuyen_doi_modal_perfekt`
- Đề: Thêm động từ khuyết **`wollen`**: „Ich lerne Deutsch.“
- Đáp án: Ich will Deutsch lernen.
- Dịch: Tôi muốn học tiếng Đức.
- Giải thích: Chia `wollen` ngôi `ich` (**will**) ở vị trí 2, đưa `lernen` về nguyên mẫu cuối câu → **Ich will Deutsch lernen.**

**Câu 146** · `chuyen_doi_modal_perfekt`
- Đề: Thêm động từ khuyết **`müssen`**: „Er kocht heute Reis.“
- Đáp án: Er muss heute Reis kochen. / Heute muss er Reis kochen.
- Dịch: Hôm nay anh ấy phải nấu cơm.
- Giải thích: Chia `müssen` ngôi `er` (**muss**) ở vị trí 2, đưa `kochen` về cuối câu → **Er muss heute Reis kochen.**

**Câu 147** · `chuyen_doi_modal_perfekt`
- Đề: Thêm động từ khuyết **`können`**: „Du holst mich heute Abend ab.“
- Đáp án: Du kannst mich heute Abend abholen.
- Dịch: Tối nay bạn có thể đón tôi.
- Giải thích: `können` ngôi `du` (**kannst**); động từ tách `abholen` viết liền nguyên mẫu ở cuối câu → **Du kannst mich heute Abend abholen.**

**Câu 148** · `chuyen_doi_modal_perfekt`
- Đề: Chuyển sang thì **Perfekt**: „Wir fahren nach Hamburg.“
- Đáp án: Wir sind nach Hamburg gefahren.
- Dịch: Chúng tôi đã đi đến Hamburg.
- Giải thích: `fahren` dùng `sein` (**sind**) + Partizip II **gefahren** → **Wir sind nach Hamburg gefahren.**

**Câu 149** · `chuyen_doi_modal_perfekt`
- Đề: Chuyển sang thì **Perfekt**: „Julia macht eine Prüfung.“
- Đáp án: Julia hat eine Prüfung gemacht.
- Dịch: Julia đã làm một bài thi.
- Giải thích: `machen` dùng `haben` (**hat**) + Partizip II **gemacht** → **Julia hat eine Prüfung gemacht.**

**Câu 150** · `chuyen_doi_modal_perfekt`
- Đề: Chuyển sang thì **Perfekt**: „Sie fotografiert die Blumen.“
- Đáp án: Sie hat die Blumen fotografiert.
- Dịch: Cô ấy đã chụp ảnh những bông hoa.
- Giải thích: `fotografieren` dùng `haben` (**hat**) + Partizip II **fotografiert** (không `ge-`) → **Sie hat die Blumen fotografiert.**

---

## PHẦN 4: BỘ SINH ĐỀ NGẪU NHIÊN VÔ HẠN & DỮ LIỆU NGUỒN CHUẨN (`SINGLE SOURCE OF TRUTH`)

### 4.1. Nguyên tắc bắt buộc
1. Màn hình bài tập có nút **"Đổi bộ đề ngẫu nhiên mới"** sinh 150 câu theo đúng phân bổ 18 dạng (bảng 3.1).
2. Mọi đề, đáp án, dịch nghĩa, giải thích và voice đều sinh từ **một đối tượng duy nhất** (`question object`), lấy dữ liệu từ bảng chuẩn 4.2.
3. **Không trùng lặp:** không trùng trong cùng bộ 150 câu, không trùng 150 câu cố định và không trùng bài cũ.

### 4.2. Dữ liệu nguồn chuẩn (Python)
```python
MODAL_CONJ = {
    "wollen":  {"ich": "will",  "du": "willst", "er": "will",  "wir": "wollen",  "ihr": "wollt",  "sie": "wollen"},
    "können":  {"ich": "kann",  "du": "kannst", "er": "kann",  "wir": "können",  "ihr": "könnt",  "sie": "können"},
    "müssen":  {"ich": "muss",  "du": "musst",  "er": "muss",  "wir": "müssen",  "ihr": "müsst",  "sie": "müssen"},
}

HABEN_PRES = {"ich": "habe", "du": "hast", "er": "hat", "wir": "haben", "ihr": "habt", "sie": "haben"}
SEIN_PRES  = {"ich": "bin",  "du": "bist", "er": "ist", "wir": "sind",  "ihr": "seid", "sie": "sind"}

PERF_VERBS = {
    # inf: (aux, partizip_ii, rule_type, meaning_vi)
    "machen":        ("haben", "gemacht",      "reg",   "làm"),
    "arbeiten":      ("haben", "gearbeitet",   "reg_t", "làm việc"),
    "lernen":        ("haben", "gelernt",      "reg",   "học"),
    "hören":         ("haben", "gehört",       "reg",   "nghe"),
    "fotografieren": ("haben", "fotografiert", "ieren", "chụp ảnh"),
    "studieren":     ("haben", "studiert",     "ieren", "học đại học"),
    "essen":         ("haben", "gegessen",     "irreg", "ăn"),
    "finden":        ("haben", "gefunden",     "irreg", "tìm thấy"),
    "sprechen":      ("haben", "gesprochen",   "irreg", "nói chuyện"),
    "lesen":         ("haben", "gelesen",      "irreg", "đọc"),
    "schlafen":      ("haben", "geschlafen",   "irreg", "ngủ"),
    "geben":         ("haben", "gegeben",      "irreg", "đưa"),
    "gehen":         ("sein",  "gegangen",     "irreg", "đi bộ"),
    "fahren":        ("sein",  "gefahren",     "irreg", "đi xe"),
    "laufen":        ("sein",  "gelaufen",     "irreg", "chạy"),
    "kommen":        ("sein",  "gekommen",     "irreg", "đến"),
    "fliegen":       ("sein",  "geflogen",     "irreg", "bay"),
    "bleiben":       ("sein",  "geblieben",    "irreg", "ở lại"),
}
```

### 4.3. Các Engine sinh đề ngẫu nhiên
- **E1 (Wegbeschreibung Engine):** Ghép đích đến (`Bahnhof, Kino, Hotel, Post, Apotheke, Fischmarkt, Park`) với các chuỗi bước hợp lệ (`geradeaus, über die Brücke, an der Kreuzung/Ampel links/rechts, die erste/zweite Straße links/rechts`) và vẽ bản đồ SVG tương ứng cho `ban_do_chi_duong`.
- **E2 (Modalverb Engine):** Xoay đều 6 ngôi × 3 Modalverben × các cụm hành động hợp nghĩa (`Deutsch lernen, Reis kochen, das Konzert sehen, nach Berlin fahren, mir helfen, das wiederholen`). Sinh câu khẳng định, câu hỏi Ja/Nein, `tim_loi_sai` (tạo lỗi cố ý như `er willt`, `ihr musst`, quên nguyên mẫu cuối câu).
- **E3 (Perfekt Engine):** Xoay đều 6 ngôi × `PERF_VERBS` × bối cảnh hợp nghĩa (`ins Kino`, `nach Hamburg`, `eine Prüfung`, `die Blumen`, `Kuchen`, `ein Buch`). Tự động chọn đúng `HABEN_PRES` hoặc `SEIN_PRES` theo cột `aux`.
- **E4 (Arena Extension):** Chỉ **thêm** 20 câu hỗn hợp Bài 16 (6 Wegbeschreibung, 7 Modalverben, 7 Perfekt) vào `arena_generator.py`, không sửa hay xóa câu cũ.

---

## PHẦN 5: KIỂM THỬ TOÀN DIỆN & QA ZERO-BUG (`verify_lesson16_qa.py`)

> **Bắt buộc:** Sau khi code xong, Antigravity IDE phải chạy `verify_lesson16_qa.py`, sửa hết 100% lỗi rồi dán báo cáo theo mẫu mục 5.3.

### 5.1. Kiểm tra không phá bài cũ (`Zero-Regression Check`)
1. Lưu SHA-256 của toàn bộ file bài cũ (`lessons/a1/seed_a1_b*.py`, `verbs_db.js`, `lexikon_db.js`, `arena_generator.py`) trước khi code.
2. Sau khi code: các file `seed_a1_b*.py` cũ **không thay đổi 1 byte nào**; các file `*_db.js` và `arena_generator.py` có số dòng xóa = 0 (`git diff --numstat`).

### 5.2. Danh sách test tự động bắt buộc
- `test_150_questions_and_18_types`: Đủ 150 câu, mã 1–150 liên tục, phân bổ đúng `16,16,6,6,8,10,10,8,8,10,4,10,6,4,8,8,6,6`.
- `test_zero_duplicates`: 0 câu trùng sau chuẩn hóa; không trùng các bài cũ.
- `test_translations_and_explanations`: 100% câu có `Dịch` và `Giải thích` không rỗng; `Giải thích` chứa đáp án.
- `test_tts_clean`: 100% nút 🔊 có `speak_text` sạch (không chứa `___`, `[1]`, emoji, tiếng Việt).
- `test_vocab_examples_match`: 100% thẻ danh từ (40) và động từ (20) có ví dụ chứa chính từ đó / dạng chia của từ đó.
- `test_modal_and_perfekt_accuracy`: Kiểm tra chéo 100% đáp án Modalverb và Perfekt với `MODAL_CONJ` và `PERF_VERBS` (không có `gefotografiert`, `gearbeitt`, `er willt`, `ihr musst`, `ich habe gegangen`).
- `test_random_engine`: Chạy 100 bộ ngẫu nhiên × 150 câu, 0 trùng lặp, 100% pass bộ kiểm tra ngữ pháp.
- `test_ui_chips_and_layout`: 18 chip tăng dần theo STT, nhãn `Đủ 18 Dạng` tính động, tiêu đề danh mục không bị che ở 360px và 1280px.

### 5.3. Mẫu báo cáo QA bắt buộc
```
BÁO CÁO QA BÀI 16
- Số câu hỏi: 150 / 150 (18 dạng: 16,16,6,6,8,10,10,8,8,10,4,10,6,4,8,8,6,6)   [ĐẠT/KHÔNG ĐẠT]
- Câu trùng nhau: 0                                                          [ĐẠT/KHÔNG ĐẠT]
- Thẻ danh từ thêm mới / bỏ qua vì trùng: X / Y
- Thẻ động từ thêm mới / bỏ qua vì trùng: X / Y
- test_modal_and_perfekt_accuracy (haben/sein, PII, -ieren, Modalverben)     [ĐẠT/KHÔNG ĐẠT]
- test_translations_and_explanations / test_vocab_examples_match             [ĐẠT/KHÔNG ĐẠT]
- Test TTS sạch (100% nút 🔊)                                                [ĐẠT/KHÔNG ĐẠT]
- Chip bộ lọc tăng dần theo STT, nhãn "Đủ 18 Dạng" tính động                 [ĐẠT/KHÔNG ĐẠT]
- Bộ sinh ngẫu nhiên: 100 bộ không trùng, 100% đúng ngữ pháp                 [ĐẠT/KHÔNG ĐẠT]
- Zero-Regression (băm bài cũ, git diff không xóa dòng nào, lesson_order)    [ĐẠT/KHÔNG ĐẠT]
- Các lỗi đã phát hiện và đã sửa: (liệt kê)
```