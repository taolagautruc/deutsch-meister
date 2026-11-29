# ĐẶC TẢ KỸ THUẬT VÀ NỘI DUNG: BÀI 14 — "ÔN TẬP A1" (§4 + §5)
## Akkusativ · Possessivartikel im Nominativ · Trennbare Verben · Präteritum (haben / sein) · Uhrzeit
### 150 bài tập · 18 dạng · QA Zero-Bug

**Gửi Antigravity IDE,**
Đây là tài liệu đặc tả **duy nhất và đầy đủ** để xây dựng **Bài 14** (lý thuyết, từ vựng, 150 bài tập, bộ sinh đề ngẫu nhiên và kiểm thử). Tài liệu này **thay thế** bản readme Bài 14 ngắn trước đó (bản đó chỉ nêu hướng dẫn chung, không có bảng phân bổ dạng bài, không có đề, không có dữ liệu nguồn). **Hãy đọc kỹ từng mục và tuân thủ tuyệt đối.** Mọi câu hỏi, đáp án, bản dịch và giải thích đã được soạn sẵn ở Phần 3; không tự đổi nghĩa, không tự bỏ câu, không tự thêm câu ngoài đặc tả (trừ bộ sinh ngẫu nhiên ở Phần 4).

---

## CHỈ THỊ TỐI CAO (ĐỌC TRƯỚC KHI LÀM BẤT CỨ ĐIỀU GÌ)

### 0.1. Cô lập dữ liệu — KHÔNG ĐỘNG VÀO BÀI CŨ
1. **Tuyệt đối không sửa, không xóa, không ghi đè** bất kỳ bài học nào đã có trên web (mọi bài **trước** Bài 14: nội dung, câu hỏi, từ vựng, động từ, tiến độ người dùng, EXP, huy hiệu, bộ lọc, Đấu trường).
2. Chỉ **tạo mới** các file / dữ liệu của Bài 14 và **chỉ thêm dòng** (additive) vào `verbs_db.js`, `lexikon_db.js`, `arena_generator.py`. Cấm xóa dòng, cấm đổi tên khóa cũ.
3. Nếu cần sửa lỗi hiển thị chung (ví dụ thứ tự chip bộ lọc), chỉ được sửa theo cách **không làm đổi nội dung** bài cũ và phải báo cáo riêng.

### 0.2. Chốt số thứ tự bài trước khi code (tránh ghi đè)
Trên web có thể **đã tồn tại** một bài mang tên "Bài 14: Ôn tập A1 (Tiếp theo)" với nội dung khác (Mạo từ, sein, Quốc gia, Phương hướng). Vì vậy:
1. Trước tiên **liệt kê** toàn bộ bài hiện có và `lesson_order` của chúng.
2. Nếu đã có bài tên "Bài 14" với nội dung **khác** nội dung dưới đây → **DỪNG, không ghi đè**, báo cho người dùng và chờ quyết định (đổi thành Bài 15, hoặc thay thế có xác nhận).
3. Nếu chưa có → tạo Bài 14 như bên dưới. `lesson_order` = **số kế tiếp sau bài cuối cùng hiện có** (không đoán số). Tên file: `lessons/a1/seed_a1_b14.py`; sơ đồ: `static/js/on_tap_a1_svg.js` (V1–V6).
4. Tiêu đề hiển thị: **`Bài 14: Ôn tập A1 — Akkusativ, Possessivartikel, Trennbare Verben, Präteritum (haben/sein) & Uhrzeit`**. Tiêu đề ở danh mục trái phải **tự xuống dòng**, không bị huy hiệu "Đã xong" hoặc "150 câu" che.

### 0.3. Quy tắc bắt buộc cho mọi nội dung
1. **Không chèn link hay iframe YouTube** vào web.
2. **Mọi câu tiếng Đức** hiển thị đều có **bản dịch tiếng Việt đúng**, và có nút **voice `de-DE`** đọc **đúng chuỗi tiếng Đức sạch** (không đọc ký hiệu `___`, `[1]`, `→`, `↔`, `:`, emoji; không đọc tiếng Việt).
3. **Giờ phải đọc bằng chữ**: `07:45` → *„Viertel vor acht“* hoặc *„sieben Uhr fünfundvierzig“* (xem hàm `time_to_german()` ở Phần 4). Không bao giờ đọc chữ số.
4. **Ví dụ phải khớp thẻ từ vựng**: ví dụ của thẻ chứa **chính từ đó** (hoặc số nhiều của nó). Thẻ động từ: ví dụ chứa **một dạng chia** của động từ.
5. **Giải thích phải chứa đáp án** và không mâu thuẫn với đáp án.
6. Dạng chip bộ lọc bài tập **sắp tăng dần theo STT trong bảng 3.1**, số trên chip khớp STT; nhãn tab bài tập **tính động từ dữ liệu** (phải hiện **`Đủ 18 Dạng`** cho bài này, không gõ cứng).
7. Chạy kiểm thử Phần 5 và **dán báo cáo** trước khi báo hoàn thành.

### 0.4. Chuẩn hóa nội dung bảng giảng (phát hiện khi đối chiếu — phải sửa đúng, nhưng ghi chú rõ trong phần lý thuyết)
| # | Trên bảng giảng | Chuẩn đúng dùng trong web | Ghi chú hiển thị |
| :-: | :--- | :--- | :--- |
| 1 | *„eins Uhr dreißig“* (1:30) | **„ein Uhr dreißig“** | Trước chữ `Uhr` dùng **`ein`**, không dùng `eins`. `eins` chỉ dùng khi đứng một mình (*Es ist eins.*, *halb zwei*, *fünf nach eins*). |
| 2 | *„Meine beide Kinder waren krank“* | **„Meine beiden Kinder waren krank“** | Sau mạo từ sở hữu dùng `beiden` (hoặc nói *Beide Kinder waren krank*). |
| 3 | Ghi "5h kém 5", "4h kém 15" | **4:55** và **3:45** | `kém` = thiếu. Ghi chú rõ: *5h kém 5 = 4:55*, *4h kém 15 = 3:45*. |
| 4 | *„Sie → ihr“* (một dòng duy nhất) | Phân biệt **3 nghĩa của `ihr/Ihr`** (cô ấy / họ / ngài) | Xem Học phần 2.4. |
| 5 | Ví dụ bảng giảng có *„das Kleid → es“* | Dùng để nhắc: **chủ sở hữu quyết định từ gốc, danh từ bị sở hữu quyết định đuôi** | Xem Học phần 2.3. |
| 6 | Mạo từ sở hữu chỉ ở **Nominativ** | Bài tập **không dùng** mạo từ sở hữu ở Akkusativ **giống đực** (`meinen, deinen…`) | Chỉ nhắc ở mục ⭐ mở rộng. Với giống cái, giống trung, số nhiều thì Akkusativ = Nominativ nên được dùng thoải mái. |

---

## PHẦN 1: DỮ LIỆU TỪ VỰNG (`verbs_db.js`, `lexikon_db.js`) — CHỈ THÊM, KHÔNG SỬA

> Nếu một thẻ **đã tồn tại** ở bài trước: **bỏ qua**, không tạo thẻ trùng, không sửa thẻ cũ (ghi vào báo cáo: *"bỏ qua vì trùng"*).

### 1.1. 20 thẻ động từ tách (`verbs_db`)
Cột "Chia" liệt kê 6 ngôi theo thứ tự **ich / du / er·sie·es / wir / ihr / sie·Sie**. Tiền tố luôn đứng **cuối câu**.
| STT | Động từ | Tiền tố + gốc | Nghĩa | Chia (6 ngôi) | Perfekt | Ví dụ (🔊) | Dịch ví dụ |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | **anrufen** | an + rufen | gọi điện | rufe … an / rufst … an / ruft … an / rufen … an / ruft … an / rufen … an | hat angerufen | „Lan ruft ihre Oma jeden Abend an.“ | Lan gọi điện cho bà mỗi tối. |
| 2 | **abholen** | ab + holen | đón (ai) | hole … ab / holst … ab / holt … ab / holen … ab / holt … ab / holen … ab | hat abgeholt | „Der Vater holt seine Tochter um vier Uhr ab.“ | Người bố đón con gái lúc bốn giờ. |
| 3 | **einkaufen** | ein + kaufen | mua sắm | kaufe … ein / kaufst … ein / kauft … ein / kaufen … ein / kauft … ein / kaufen … ein | hat eingekauft | „Wir kaufen am Samstag im Supermarkt ein.“ | Thứ Bảy chúng tôi đi mua sắm ở siêu thị. |
| 4 | **mitbringen** | mit + bringen | mang theo | bringe … mit / bringst … mit / bringt … mit / bringen … mit / bringt … mit / bringen … mit | hat mitgebracht | „Bringst du einen Kuchen mit?“ | Bạn có mang theo một chiếc bánh không? |
| 5 | **anfangen** | an + fangen | bắt đầu | fange … an / fängst … an / fängt … an / fangen … an / fangt … an / fangen … an | hat angefangen | „Der Film fängt um acht Uhr an.“ | Bộ phim bắt đầu lúc tám giờ. |
| 6 | **aufhören** | auf + hören | dừng, kết thúc | höre … auf / hörst … auf / hört … auf / hören … auf / hört … auf / hören … auf | hat aufgehört | „Das Konzert hört um elf Uhr auf.“ | Buổi hòa nhạc kết thúc lúc mười một giờ. |
| 7 | **aufmachen** | auf + machen | mở | mache … auf / machst … auf / macht … auf / machen … auf / macht … auf / machen … auf | hat aufgemacht | „Herr Weber macht das Fenster auf.“ | Ông Weber mở cửa sổ. |
| 8 | **zumachen** | zu + machen | đóng | mache … zu / machst … zu / macht … zu / machen … zu / macht … zu / machen … zu | hat zugemacht | „Ich mache die Tür zu.“ | Tôi đóng cửa lại. |
| 9 | **anmachen** | an + machen | bật (đèn, máy) | mache … an / machst … an / macht … an / machen … an / macht … an / machen … an | hat angemacht | „Sie macht die Lampe an.“ | Cô ấy bật đèn lên. |
| 10 | **ausmachen** | aus + machen | tắt (đèn, máy) | mache … aus / machst … aus / macht … aus / machen … aus / macht … aus / machen … aus | hat ausgemacht | „Er macht den Computer aus.“ | Anh ấy tắt máy tính. |
| 11 | **ankommen** | an + kommen | đến nơi | komme … an / kommst … an / kommt … an / kommen … an / kommt … an / kommen … an | ist angekommen | „Der Zug kommt um 9:15 Uhr an.“ | Tàu đến lúc 9:15. |
| 12 | **abfahren** | ab + fahren | khởi hành | fahre … ab / fährst … ab / fährt … ab / fahren … ab / fahrt … ab / fahren … ab | ist abgefahren | „Der Bus fährt um halb acht ab.“ | Xe buýt khởi hành lúc bảy giờ rưỡi. |
| 13 | **fernsehen** | fern + sehen | xem tivi | sehe … fern / siehst … fern / sieht … fern / sehen … fern / seht … fern / sehen … fern | hat ferngesehen | „Die Kinder sehen am Abend fern.“ | Bọn trẻ xem tivi vào buổi tối. |
| 14 | **mitkommen** | mit + kommen | đi cùng | komme … mit / kommst … mit / kommt … mit / kommen … mit / kommt … mit / kommen … mit | ist mitgekommen | „Kommst du morgen mit?“ | Ngày mai bạn có đi cùng không? |
| 15 | **einladen** | ein + laden | mời | lade … ein / lädst … ein / lädt … ein / laden … ein / ladet … ein / laden … ein | hat eingeladen | „Wir laden unsere Freunde zur Party ein.“ | Chúng tôi mời bạn bè đến bữa tiệc. |
| 16 | **vorlesen** | vor + lesen | đọc to cho ai nghe | lese … vor / liest … vor / liest … vor / lesen … vor / lest … vor / lesen … vor | hat vorgelesen | „Die Mutter liest ein Buch vor.“ | Người mẹ đọc sách cho con nghe. |
| 17 | **aufräumen** | auf + räumen | dọn dẹp | räume … auf / räumst … auf / räumt … auf / räumen … auf / räumt … auf / räumen … auf | hat aufgeräumt | „Ihr räumt euer Zimmer auf.“ | Các bạn dọn phòng của mình. |
| 18 | **zurückkommen** | zurück + kommen | quay lại | komme … zurück / kommst … zurück / kommt … zurück / kommen … zurück / kommt … zurück / kommen … zurück | ist zurückgekommen | „Mein Chef kommt um fünf Uhr zurück.“ | Sếp tôi quay lại lúc năm giờ. |
| 19 | **umsteigen** | um + steigen | đổi tàu / xe | steige … um / steigst … um / steigt … um / steigen … um / steigt … um / steigen … um | ist umgestiegen | „Ich steige in Köln um.“ | Tôi đổi tàu ở Köln. |
| 20 | **aufstehen** | auf + stehen | thức dậy, đứng dậy | stehe … auf / stehst … auf / steht … auf / stehen … auf / steht … auf / stehen … auf | ist aufgestanden | „Du stehst jeden Morgen um sechs Uhr auf.“ | Bạn dậy lúc sáu giờ mỗi sáng. |

> 🔒 Bài này **không** tạo lại thẻ `haben` và `sein` (đã có từ các bài trước); phần Präteritum của hai động từ này nằm ở Học phần 2.4 và Phụ lục A5.

### 1.2. 50 thẻ danh từ (`lexikon_db`) — 2 chủ đề, mỗi chủ đề 25 thẻ
#### Chủ đề A: Nhà ở, đồ vật, học tập (25 thẻ)
| STT | Mạo từ + Danh từ | Số nhiều | Nghĩa | Ví dụ (🔊) | Dịch ví dụ |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 1 | **der Garten** | die Gärten | vườn | „Unser Garten ist sehr groß.“ | Khu vườn của chúng tôi rất rộng. |
| 2 | **die Wohnung** | die Wohnungen | căn hộ | „Ihre Wohnung hat drei Zimmer.“ | Căn hộ của họ có ba phòng. |
| 3 | **das Haus** | die Häuser | ngôi nhà | „Mein Haus hat einen Garten.“ | Nhà tôi có một khu vườn. |
| 4 | **das Zimmer** | die Zimmer | căn phòng | „Dein Zimmer ist sehr hell.“ | Phòng của bạn rất sáng. |
| 5 | **das Schlafzimmer** | die Schlafzimmer | phòng ngủ | „Unser Schlafzimmer ist klein.“ | Phòng ngủ của chúng tôi nhỏ. |
| 6 | **die Küche** | die Küchen | nhà bếp | „Meine Küche ist modern.“ | Nhà bếp của tôi hiện đại. |
| 7 | **das Bett** | die Betten | giường | „Das Bett ist neu.“ | Chiếc giường còn mới. |
| 8 | **der Schrank** | die Schränke | tủ | „Er braucht einen Schrank.“ | Anh ấy cần một cái tủ. |
| 9 | **der Tisch** | die Tische | cái bàn | „Wir kaufen einen Tisch.“ | Chúng tôi mua một cái bàn. |
| 10 | **der Stuhl** | die Stühle | cái ghế | „Ich suche einen Stuhl.“ | Tôi tìm một cái ghế. |
| 11 | **die Lampe** | die Lampen | cái đèn | „Sie macht die Lampe an.“ | Cô ấy bật đèn lên. |
| 12 | **das Bild** | die Bilder | bức tranh | „Ich suche ein Bild.“ | Tôi tìm một bức tranh. |
| 13 | **der Computer** | die Computer | máy tính | „Er hat einen Computer.“ | Anh ấy có một chiếc máy tính. |
| 14 | **der Kuli** | die Kulis | bút bi | „Dein Kuli ist neu.“ | Cây bút bi của bạn còn mới. |
| 15 | **das Heft** | die Hefte | quyển vở | „Ich brauche ein Heft.“ | Tôi cần một quyển vở. |
| 16 | **das Buch** | die Bücher | quyển sách | „Ich lese ein Buch.“ | Tôi đọc một quyển sách. |
| 17 | **der Brief** | die Briefe | bức thư | „Sie schreibt einen Brief.“ | Cô ấy viết một bức thư. |
| 18 | **der Regenschirm** | die Regenschirme | cái ô | „Du brauchst einen Regenschirm.“ | Bạn cần một cái ô. |
| 19 | **die Tasche** | die Taschen | cái túi | „Brauchst du eine Tasche?“ | Bạn có cần một cái túi không? |
| 20 | **der Rucksack** | die Rucksäcke | ba lô | „Er kauft einen Rucksack.“ | Anh ấy mua một chiếc ba lô. |
| 21 | **das Fahrrad** | die Fahrräder | xe đạp | „Wir haben ein Fahrrad.“ | Chúng tôi có một chiếc xe đạp. |
| 22 | **das Auto** | die Autos | ô tô | „Sie haben kein Auto.“ | Họ không có ô tô. |
| 23 | **das Foto** | die Fotos | bức ảnh | „Ich mache ein Foto.“ | Tôi chụp một bức ảnh. |
| 24 | **die Zeitung** | die Zeitungen | tờ báo | „Er liest eine Zeitung.“ | Anh ấy đọc một tờ báo. |
| 25 | **das Museum** | die Museen | bảo tàng | „Ihr besucht ein Museum.“ | Các bạn tham quan một bảo tàng. |

#### Chủ đề B: Thời gian, công việc, sự kiện, đồ ăn, gia đình (25 thẻ)
| STT | Mạo từ + Danh từ | Số nhiều | Nghĩa | Ví dụ (🔊) | Dịch ví dụ |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 26 | **die Uhr** | die Uhren | đồng hồ; giờ | „Meine Uhr ist neu.“ | Đồng hồ của tôi còn mới. |
| 27 | **die Stunde** | die Stunden | giờ (khoảng thời gian) | „Der Film dauert zwei Stunden.“ | Bộ phim kéo dài hai tiếng. |
| 28 | **die Minute** | die Minuten | phút | „Ich brauche zehn Minuten.“ | Tôi cần mười phút. |
| 29 | **der Morgen** | die Morgen | buổi sáng | „Am Morgen trinke ich Kaffee.“ | Buổi sáng tôi uống cà phê. |
| 30 | **der Mittag** | die Mittage | buổi trưa | „Am Mittag essen wir Suppe.“ | Buổi trưa chúng tôi ăn súp. |
| 31 | **der Nachmittag** | die Nachmittage | buổi chiều | „Am Nachmittag habe ich Unterricht.“ | Buổi chiều tôi có giờ học. |
| 32 | **der Abend** | die Abende | buổi tối | „Am Abend sehen wir einen Film.“ | Buổi tối chúng tôi xem phim. |
| 33 | **die Nacht** | die Nächte | ban đêm | „In der Nacht schlafe ich.“ | Ban đêm tôi ngủ. |
| 34 | **der Film** | die Filme | bộ phim | „Der Film fängt um acht Uhr an.“ | Bộ phim bắt đầu lúc tám giờ. |
| 35 | **das Konzert** | die Konzerte | buổi hòa nhạc | „Das Konzert ist am Samstag.“ | Buổi hòa nhạc diễn ra vào thứ Bảy. |
| 36 | **die Party** | die Partys | bữa tiệc | „Die Party fängt am Samstag an.“ | Bữa tiệc bắt đầu vào thứ Bảy. |
| 37 | **das Fest** | die Feste | lễ hội | „Das Fest ist am Sonntag.“ | Lễ hội diễn ra vào Chủ nhật. |
| 38 | **der Termin** | die Termine | cuộc hẹn | „Ich habe heute einen Termin.“ | Hôm nay tôi có một cuộc hẹn. |
| 39 | **der Urlaub** | nur Sg. | kỳ nghỉ phép | „Mein Chef hat im Mai Urlaub.“ | Sếp tôi nghỉ phép vào tháng Năm. |
| 40 | **die Arbeit** | nur Sg. | công việc | „Meine Arbeit fängt um acht Uhr an.“ | Công việc của tôi bắt đầu lúc tám giờ. |
| 41 | **das Büro** | die Büros | văn phòng | „Mein Chef war im Büro.“ | Sếp tôi đã ở văn phòng. |
| 42 | **der Chef** | die Chefs | ông / bà chủ, sếp | „Unser Chef ist nett.“ | Sếp của chúng tôi tốt bụng. |
| 43 | **der Stress** | nur Sg. | căng thẳng | „Wir hatten keinen Stress.“ | Chúng tôi đã không bị căng thẳng. |
| 44 | **der Käse** | nur Sg. | phô mai | „Kaufst du den Käse ein?“ | Bạn có mua phô mai không? |
| 45 | **der Kuchen** | die Kuchen | bánh ngọt | „Sie bringt einen Kuchen mit.“ | Cô ấy mang theo một chiếc bánh. |
| 46 | **der Apfel** | die Äpfel | quả táo | „Sie isst einen Apfel.“ | Cô ấy ăn một quả táo. |
| 47 | **die Suppe** | die Suppen | món súp | „Wir nehmen eine Suppe.“ | Chúng tôi gọi một món súp. |
| 48 | **das Mädchen** | die Mädchen | cô bé | „Das Mädchen ist fünf Jahre alt.“ | Cô bé năm tuổi. |
| 49 | **die Eltern** | nur Pl. | bố mẹ | „Meine Eltern wohnen in Hue.“ | Bố mẹ tôi sống ở Huế. |
| 50 | **die Tochter** | die Töchter | con gái | „Ihre Tochter heißt Maria.“ | Con gái của họ tên là Maria. |

---

## PHẦN 2: LÝ THUYẾT (TRANG "LÝ THUYẾT & NGỮ PHÁP") — DÀI, ĐẦY ĐỦ, CÓ ÂM THANH

> **Nguyên tắc:** bám sát bảng giảng và video, rồi **mở rộng** trong phạm vi A1. **Không rút gọn**, không bỏ ví dụ. Mọi câu tiếng Đức có dịch + nút 🔊. Mọi mục ⭐ là mở rộng (hiển thị nhãn "⭐ Mở rộng").

### 2.0. Bố cục trang (giữ như các bài gần nhất)
1. **Đầu trang:** huy hiệu `ÔN TẬP A1 · AKKUSATIV · POSSESSIV · TRENNBARE VERBEN · PRÄTERITUM · UHRZEIT (BÀI 14)`; tiêu đề lớn; đoạn mô tả; 5 pill chủ điểm.
2. **8 thẻ đánh số** (Học phần 1–8) bên dưới, mỗi thẻ có tiêu đề, bảng, ví dụ, ô cảnh báo.
3. **6 sơ đồ SVG tương tác** `V1–V6` (đặc tả ở Học phần 8).
4. **Lưới thẻ từ vựng** (50 thẻ, bộ lọc `Tất cả / der / die / das / nur Sg. / nur Pl.`), mỗi thẻ: mạo từ, nghĩa, số nhiều (🔊), ví dụ (🔊) và **dòng dịch ví dụ**. Bộ lọc nào không có thẻ thì **ẩn** nút.
5. **Thẻ cuối trang:** *"Nắm vững toàn bộ lý thuyết bài học?"* + nút **"Đã học xong lý thuyết • Tiếp theo ➡️"**. Huy hiệu trạng thái không xuống dòng chen vào tiêu đề.
6. Bảng có cột "Ví dụ" **không** dùng font monospace hẹp; cột đủ rộng để câu không rớt dấu ngoặc kép „…“ xuống dòng riêng.

---

### HỌC PHẦN 1: AKKUSATIV (CÁCH 4) — TÂN NGỮ TRỰC TIẾP

#### 1.1. Akkusativ là gì?
* **Akkusativ (C4)** là cách của **tân ngữ trực tiếp** — người hoặc vật **chịu tác động trực tiếp** của động từ. Câu hỏi: **`Wen?`** (ai?) / **`Was?`** (cái gì?).
* **Nominativ (C1)** là cách của **chủ ngữ** — người / vật **thực hiện** hành động. Câu hỏi: **`Wer?`** / **`Was?`**.
* Cách tìm nhanh: *Tìm động từ → hỏi `Wer/Was` + động từ → ra chủ ngữ (Nominativ); hỏi `Wen/Was` + chủ ngữ + động từ → ra tân ngữ (Akkusativ).*

| Câu | Chủ ngữ (Nom) | Tân ngữ (Akk) | Dịch |
| :--- | :--- | :--- | :--- |
| *„Ich lese **ein Buch**.“* | **Ich** | ein Buch (`das Buch`, n) | Tôi đọc một quyển sách. |
| *„Wir sehen **einen Film**.“* | **Wir** | einen Film (`der Film`, m) | Chúng tôi xem một bộ phim. |
| *„Er kauft **ein Haus**.“* | **Er** | ein Haus (`das Haus`, n) | Anh ấy mua một ngôi nhà. |
| *„Sie schreibt **einen Brief**.“* | **Sie** | einen Brief (`der Brief`, m) | Cô ấy viết một bức thư. |
| *„Du brauchst **einen Regenschirm**.“* | **Du** | einen Regenschirm (`der Regenschirm`, m) | Bạn cần một cái ô. |

#### 1.2. Bảng mạo từ Nominativ ↔ Akkusativ
| Giống / số | Xác định Nom | Xác định **Akk** | Bất định Nom | Bất định **Akk** | Phủ định Nom | Phủ định **Akk** |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **m** (đực) | der | **den** | ein | **einen** | kein | **keinen** |
| **f** (cái) | die | die | eine | eine | keine | keine |
| **n** (trung) | das | das | ein | ein | kein | kein |
| **PL** (số nhiều) | die | die | — | — | keine | keine |

* 🔑 **Chỉ giống ĐỰC đổi** khi sang Akkusativ: `der → den`, `ein → einen`, `kein → keinen`. Giống cái, giống trung, số nhiều **giữ nguyên**.
* **Mẹo nhớ:** *"Đực đổi `-en`, còn lại giữ nguyên."*
* Ví dụ đối chiếu (đực): *„**Der** Apfel ist rot.“* (Nom) ↔ *„Sie isst **einen** Apfel.“* (Akk).
* Ví dụ giống cái: *„Sie nehmen **eine** Suppe.“* (`die Suppe`: không đổi). Giống trung: *„Ich suche **ein** Bild.“*

#### 1.3. Các động từ thường đi với Akkusativ (ôn tập)
| Động từ | Nghĩa | Ví dụ (🔊) | Dịch |
| :--- | :--- | :--- | :--- |
| lesen | đọc | „Ich lese ein Buch.“ | Tôi đọc một quyển sách. |
| sehen | nhìn, xem | „Wir sehen einen Film.“ | Chúng tôi xem một bộ phim. |
| kaufen | mua | „Er kauft ein Haus.“ | Anh ấy mua một ngôi nhà. |
| schreiben | viết | „Sie schreibt einen Brief.“ | Cô ấy viết một bức thư. |
| brauchen | cần | „Du brauchst einen Regenschirm.“ | Bạn cần một cái ô. |
| besuchen | thăm, tham quan | „Ihr besucht ein Museum.“ | Các bạn tham quan một bảo tàng. |
| suchen | tìm | „Ich suche ein Bild.“ | Tôi tìm một bức tranh. |
| haben | có | „Er hat einen Computer.“ | Anh ấy có một chiếc máy tính. |
| essen | ăn | „Sie isst einen Apfel.“ | Cô ấy ăn một quả táo. |
| nehmen | lấy, gọi (món) | „Sie nehmen eine Suppe.“ | Họ gọi một món súp. |
| trinken ⭐ | uống | „Wir trinken einen Kaffee.“ | Chúng tôi uống một ly cà phê. |
| machen ⭐ | làm | „Ich mache ein Foto.“ | Tôi chụp một bức ảnh. |
| hören ⭐ | nghe | „Karin hört Musik.“ | Karin nghe nhạc. |
| anrufen / abholen / einladen ⭐ | gọi điện / đón / mời | „Wir rufen unsere Oma an.“ | Chúng tôi gọi điện cho bà. |

#### 1.4. ⭐ Giới từ đi với Akkusativ (bảng giảng nói: "đi kèm giới từ đi với C4")
| Giới từ | Nghĩa | Ví dụ (🔊) | Dịch |
| :--- | :--- | :--- | :--- |
| **für** | cho, vì | „Das ist ein Geschenk für einen Freund.“ | Đây là món quà cho một người bạn. |
| **ohne** | không có | „Ich gehe ohne Regenschirm.“ | Tôi đi mà không mang ô. |
| **durch** | xuyên qua | „Der Bus fährt durch den Park.“ | Xe buýt chạy xuyên qua công viên. |
| **gegen** | chống lại, ngược lại | „Wir sind gegen den Plan.“ | Chúng tôi phản đối kế hoạch. |
| **um** | quanh; vào lúc (giờ) | „Die Kinder sitzen um den Tisch.“ | Bọn trẻ ngồi quanh bàn. |

* *Mẹo nhớ nhóm này:* **FUDGO** = **F**ür, **U**m, **D**urch, **G**egen, **O**hne (+ `bis`). Sau các giới từ này danh từ giống đực đổi `den/einen`.
* Giới từ `in`, `an`, `auf`… có thể đi với Akk (**Wohin?**) hoặc Dativ (**Wo?**) — đã học ở Bài 12 và các bài trước.

#### 1.5. Quy trình 4 bước xác định Nom / Akk
1. Tìm **động từ chia** (vị trí 2).
2. Hỏi *"`Wer/Was` + động từ?"* → **chủ ngữ = Nominativ**.
3. Hỏi *"`Wen/Was` + chủ ngữ + động từ?"* → **tân ngữ = Akkusativ**.
4. Kiểm tra **giống** của tân ngữ: giống đực → `den/einen/keinen`; còn lại giữ nguyên.

#### 1.6. ⭐ Đại từ nhân xưng ở Akkusativ (ôn lại Bài 12) và `kein` + Akk
| Nom | ich | du | er | sie | es | wir | ihr | sie (họ) | Sie |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Akk** | mich | dich | ihn | sie | es | uns | euch | sie | Sie |
* *„Holst du **mich** ab?“* · *„Wir besuchen **sie**.“* · *„Er hat **keinen** Hund.“* · *„Sie haben **kein** Auto.“*
* Đại từ thay danh từ: `der Film → ihn`, `die Suppe → sie`, `das Buch → es`, `die Freunde → sie`.

#### 1.7. Phân tích 10 câu trên bảng giảng (đối chiếu Việt – Đức)
| # | Tiếng Việt | Câu Đức (🔊) | Chủ ngữ | Tân ngữ (Akk) |
| :-: | :--- | :--- | :--- | :--- |
| 1 | Tôi đọc một cuốn sách. | *„Ich lese ein Buch.“* | Ich | ein Buch (n) |
| 2 | Chúng tôi xem một bộ phim. | *„Wir sehen einen Film.“* | Wir | einen Film (m) |
| 3 | Anh ấy mua một ngôi nhà. | *„Er kauft ein Haus.“* | Er | ein Haus (n) |
| 4 | Cô ấy viết một bức thư. | *„Sie schreibt einen Brief.“* | Sie | einen Brief (m) |
| 5 | Bạn cần một chiếc ô. | *„Du brauchst einen Regenschirm.“* | Du | einen Regenschirm (m) |
| 6 | Các bạn tham quan một bảo tàng. | *„Ihr besucht ein Museum.“* | Ihr | ein Museum (n) |
| 7 | Tôi tìm một bức tranh. | *„Ich suche ein Bild.“* | Ich | ein Bild (n) |
| 8 | Anh ấy có một chiếc máy tính. | *„Er hat einen Computer.“* | Er | einen Computer (m) |
| 9 | Cô ấy ăn một quả táo. | *„Sie isst einen Apfel.“* | Sie | einen Apfel (m) |
| 10 | Họ gọi một món súp. | *„Sie nehmen eine Suppe.“* | Sie (họ) | eine Suppe (f) |

#### 1.8. 10 lỗi hay gặp (hiển thị dạng "Sai ❌ → Đúng ✅")
| # | Sai ❌ | Đúng ✅ | Lý do |
| :-: | :--- | :--- | :--- |
| 1 | *Ich lese ein**en** Buch.* | *Ich lese ein Buch.* | `das Buch` là giống trung, không đổi. |
| 2 | *Wir sehen ein Film.* | *Wir sehen **einen** Film.* | `der Film` giống đực → `einen`. |
| 3 | *Sie isst ein Apfel.* | *Sie isst **einen** Apfel.* | `der Apfel` giống đực. |
| 4 | *Er hat kein Hund.* | *Er hat **keinen** Hund.* | `der Hund` giống đực → `keinen`. |
| 5 | *Du brauchst eine Regenschirm.* | *Du brauchst **einen** Regenschirm.* | `der Regenschirm` giống đực. |
| 6 | *Sie nehmen einen Suppe.* | *Sie nehmen **eine** Suppe.* | `die Suppe` giống cái. |
| 7 | *Ich suche den Bild.* | *Ich suche **das** Bild.* | `das Bild` giống trung. |
| 8 | *Wir kaufen ein Tisch.* | *Wir kaufen **einen** Tisch.* | `der Tisch` giống đực. |
| 9 | *Das ist ein Geschenk für ein Freund.* | *… für **einen** Freund.* | Sau `für` là Akk, `der Freund` → `einen`. |
| 10 | *Ihr besucht ein Museen.* | *Ihr besucht ein Museum.* | Số ít `ein Museum` (số nhiều: `die Museen`). |

---

### HỌC PHẦN 2: MẠO TỪ SỞ HỮU Ở NOMINATIV (`POSSESSIVARTIKEL`)

#### 2.1. Bảng chủ sở hữu → mạo từ gốc
| Chủ sở hữu | Mạo từ gốc | Nghĩa | Ví dụ (🔊) | Dịch |
| :--- | :--- | :--- | :--- | :--- |
| **ich** | **mein** | của tôi | „Mein Haus hat einen Garten.“ | Nhà của tôi có một khu vườn. |
| **du** | **dein** | của bạn | „Dein Kuli ist sehr schön und neu.“ | Cây bút bi của bạn rất đẹp và mới. |
| **er** | **sein** | của anh ấy | „Seine Wohnung ist groß.“ | Căn hộ của anh ấy rộng. |
| **sie** (cô ấy) | **ihr** | của cô ấy | „Ihr Zimmer ist gemütlich und hell.“ | Căn phòng của cô ấy ấm cúng và sáng. |
| **es** | **sein** | của nó | „Das Kind hat einen Hund. Sein Hund ist klein.“ ⭐ | Đứa trẻ có một con chó. Con chó của nó nhỏ. |
| **wir** | **unser** | của chúng tôi | „Unser Schlafzimmer hat ein Bett und einen Schrank.“ | Phòng ngủ của chúng tôi có một cái giường và một cái tủ. |
| **ihr** | **euer** | của các bạn | „Euer Haus ist neu.“ | Nhà của các bạn mới. |
| **sie** (họ) | **ihr** | của họ | „Ihre Tochter heißt Maria.“ | Con gái của họ tên là Maria. |
| **Sie** (ngài) | **Ihr** | của ngài | „Ist das Ihr Auto?“ | Đây có phải xe của ngài không? |

#### 2.2. Quy tắc thêm "e" (bảng giảng: *mạo từ + danh từ Femininum / Plural ⇒ thêm "e"*)
Mạo từ sở hữu chia **giống `ein`** ở Nominativ:
| Danh từ bị sở hữu | Thêm | Ví dụ (🔊) |
| :--- | :--- | :--- |
| **giống đực** (der) | không thêm | *mein Garten, dein Tisch* |
| **giống trung** (das) | không thêm | *mein Haus, dein Zimmer* |
| **giống cái** (die) | **+ e** | *meine Wohnung, deine Küche* |
| **số nhiều** (die) | **+ e** | *meine Kinder, deine Schuhe* |

* Công thức: **mạo từ sở hữu + danh từ Femininum/Plural → thêm `e`** (*die Wohnung → mein**e** Wohnung*).

#### 2.3. Bảng đầy đủ 9 chủ sở hữu × 4 loại danh từ
| Chủ sở hữu | m (Garten) | f (Wohnung) | n (Zimmer) | PL (Kinder) |
| :--- | :--- | :--- | :--- | :--- |
| ich | mein Garten | meine Wohnung | mein Zimmer | meine Kinder |
| du | dein Garten | deine Wohnung | dein Zimmer | deine Kinder |
| er / es | sein Garten | seine Wohnung | sein Zimmer | seine Kinder |
| sie (cô ấy) | ihr Garten | ihre Wohnung | ihr Zimmer | ihre Kinder |
| wir | unser Garten | unsere Wohnung | unser Zimmer | unsere Kinder |
| ihr | euer Garten | **eure** Wohnung | euer Zimmer | **eure** Kinder |
| sie (họ) | ihr Garten | ihre Wohnung | ihr Zimmer | ihre Kinder |
| Sie | Ihr Garten | Ihre Wohnung | Ihr Zimmer | Ihre Kinder |

* ⚠️ **`euer` → `eure`** (bỏ `e` ở giữa khi thêm `-e`). `unser → unsere` (viết `unsre` là cách nói tắt, không dùng trong bài).
* 🔑 **Chủ sở hữu quyết định từ gốc; danh từ bị sở hữu quyết định đuôi.** Ví dụ: Maria + `der Hund` → *ihr Hund*; Maria + `die Katze` → *ihre Katze*; Maria + `das Kleid` → *ihr Kleid* (bảng giảng: *das Kleid → es*, giống trung nên không thêm `e`).
* Mạo từ sở hữu luôn đứng **trước danh từ**, **thay cho** `der/die/das`: *die Wohnung* → *meine Wohnung* (không nói *die meine Wohnung*).

#### 2.4. Ba nghĩa của `ihr / Ihr` (bảng giảng gom nhiều dòng `ihr`, cần tách rõ)
| Dạng | Chủ sở hữu | Ví dụ (🔊) | Dịch |
| :--- | :--- | :--- | :--- |
| **ihr / ihre** (viết thường) | **sie** (cô ấy) | „Anna hat eine Katze. Ihre Katze ist klein.“ | Anna có một con mèo. Con mèo của cô ấy nhỏ. |
| **ihr / ihre** (viết thường) | **sie** (họ) | „Tom und Lan haben ein Haus. Ihr Haus ist neu.“ | Tom và Lan có một ngôi nhà. Nhà của họ mới. |
| **Ihr / Ihre** (viết hoa) | **Sie** (ngài, lịch sự) | „Herr Weber, ist das Ihre Tasche?“ | Ông Weber, đây có phải túi của ông không? |
* **Đừng nhầm** mạo từ sở hữu `ihr` (của cô ấy / của họ) với đại từ `ihr` (các bạn) và `euer` (của các bạn).

#### 2.5. Cấu trúc câu thường gặp (đúng như các câu trên bảng giảng)
* **Sở hữu + `haben` + Akk:** *„Mein Haus hat einen Garten.“* · *„Unser Schlafzimmer hat ein Bett und einen Schrank.“*
* **Sở hữu + `sein` + tính từ** (tiếng Việt dùng *"thì"*): *„Seine Wohnung ist groß.“* · *„Deine Küche ist zu dunkel und klein.“* · *„Ihr Kleid ist sehr schön, aber zu teuer.“*
* **Sở hữu + `heißen` + tên:** *„Ihre Tochter heißt Maria.“*
* Tính từ vị ngữ (đứng sau `sein`) **không chia đuôi**: *„Dein Kuli ist neu.“* (không viết *neuer*).

#### 2.6. Phân tích 8 câu trên bảng giảng
| # | Tiếng Việt | Câu Đức (🔊) | Chủ sở hữu | Danh từ (giống) | Dạng |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 1 | Ngôi nhà của tôi có một khu vườn. | *„Mein Haus hat einen Garten.“* | ich | das Haus (n) | mein |
| 2 | Căn hộ của anh ấy thì rộng. | *„Seine Wohnung ist groß.“* | er | die Wohnung (f) | seine |
| 3 | Căn phòng của cô ấy thì ấm cúng và sáng. | *„Ihr Zimmer ist gemütlich und hell.“* | sie | das Zimmer (n) | ihr |
| 4 | Chiếc bút bi của bạn thì rất đẹp và mới. | *„Dein Kuli ist sehr schön und neu.“* | du | der Kuli (m) | dein |
| 5 | Con gái của họ tên là Maria. | *„Ihre Tochter heißt Maria.“* | sie (họ) | die Tochter (f) | ihre |
| 6 | Phòng ngủ của chúng tôi có 1 giường và 1 tủ. | *„Unser Schlafzimmer hat ein Bett und einen Schrank.“* | wir | das Schlafzimmer (n) | unser |
| 7 | Nhà bếp của bạn thì quá tối và nhỏ. | *„Deine Küche ist zu dunkel und klein.“* | du | die Küche (f) | deine |
| 8 | Chiếc đầm của cô ấy thì rất đẹp nhưng quá đắt. | *„Ihr Kleid ist sehr schön, aber zu teuer.“* | sie | das Kleid (n) | ihr |

#### 2.7. ⭐ Mở rộng: Họ hàng và gia đình (dùng nhiều với mạo từ sở hữu)
| Từ | Số nhiều | Nghĩa | Ví dụ (🔊) |
| :--- | :--- | :--- | :--- |
| der Vater | die Väter | bố | „Mein Vater arbeitet im Büro.“ |
| die Mutter | die Mütter | mẹ | „Meine Mutter kocht gern.“ |
| der Bruder | die Brüder | anh / em trai | „Dein Bruder ist sehr nett.“ |
| die Schwester | die Schwestern | chị / em gái | „Seine Schwester wohnt in Köln.“ |
| der Sohn | die Söhne | con trai | „Ihr Sohn ist zehn Jahre alt.“ |
| die Tochter | die Töchter | con gái | „Ihre Tochter heißt Maria.“ |
| die Eltern | nur Pl. | bố mẹ | „Unsere Eltern kommen heute.“ |
| die Kinder | (pl. của das Kind) | những đứa trẻ | „Eure Kinder sind im Garten.“ |

#### 2.8. ⭐ Xem trước: mạo từ sở hữu ở Akkusativ (chỉ để đọc hiểu, KHÔNG có trong bài tập)
Với **giống cái, giống trung, số nhiều**: Akkusativ **giống hệt** Nominativ (*Ich rufe **meine** Eltern an.*). Chỉ **giống đực** đổi: `mein → meinen`, `dein → deinen`, `sein → seinen`, `ihr → ihren`, `unser → unseren`, `euer → euren`, `Ihr → Ihren` (*Ich besuche **meinen** Bruder.*).

#### 2.9. 10 lỗi hay gặp
| # | Sai ❌ | Đúng ✅ | Lý do |
| :-: | :--- | :--- | :--- |
| 1 | *Mein Wohnung ist klein.* | *Mein**e** Wohnung ist klein.* | `die Wohnung` giống cái → thêm `e`. |
| 2 | *Meine Haus ist groß.* | *Mein Haus ist groß.* | `das Haus` giống trung → không thêm `e`. |
| 3 | *Seine Tochter* (nói về Anna) | *Ihre Tochter* | Chủ sở hữu là nữ → `ihr`. |
| 4 | *Ihr Katze* (Anna) | *Ihr**e** Katze* | `die Katze` giống cái. |
| 5 | *Euer Wohnung ist hell.* | *Eur**e** Wohnung ist hell.* | `euer` + `e` → `eure`. |
| 6 | *Unser Kinder* | *Unser**e** Kinder* | Số nhiều → thêm `e`. |
| 7 | *Das ist ihr Tasche.* | *Das ist ihr**e** Tasche.* | `die Tasche` giống cái. |
| 8 | *Die mein Küche ist alt.* | *Mein**e** Küche ist alt.* | Mạo từ sở hữu **thay** mạo từ xác định. |
| 9 | *Ihre Zimmer ist hell.* | *Ihr Zimmer ist hell.* | `das Zimmer` giống trung. |
| 10 | *Deine Kuli ist neu.* | *Dein Kuli ist neu.* | `der Kuli` giống đực. |

---

### HỌC PHẦN 3: ĐỘNG TỪ TÁCH (`TRENNBARE VERBEN`)

#### 3.1. Cấu trúc
* Động từ tách = **tiền tố (tách được)** + **động từ gốc**. Khi chia ở câu chính, **động từ gốc** đứng **vị trí 2** (chia theo chủ ngữ) còn **tiền tố** bị đẩy xuống **cuối câu**.
* **Công thức (bảng giảng):** **`S + V(gốc, chia) + …… + Tiền tố`**
* *anrufen* → *Ich **rufe** meine Eltern **an**.* · *abholen* → *Die Freunde **holen** das Mädchen **ab**.*
* Nguyên mẫu (khi chưa chia) luôn **viết liền**: *anrufen, abholen, einkaufen*.

#### 3.2. Các tiền tố tách được thường gặp
| Tiền tố | Ý nghĩa gần đúng | Ví dụ |
| :--- | :--- | :--- |
| **an-** | hướng tới, bật | *anrufen, anfangen, ankommen, anmachen* |
| **ab-** | rời đi, tách ra | *abholen, abfahren* |
| **auf-** | lên, mở | *aufstehen, aufmachen, aufhören, aufräumen* |
| **aus-** | ra ngoài, tắt | *ausmachen* |
| **ein-** | vào trong | *einkaufen, einladen* |
| **mit-** | cùng, theo | *mitbringen, mitkommen* |
| **zu-** | đóng | *zumachen* |
| **vor-** | trước, đọc to | *vorlesen* |
| **fern-** | xa | *fernsehen* |
| **zurück-** | quay lại | *zurückkommen* |
| **um-** | đổi | *umsteigen* |
* **Bảng giảng:** `machen` + `auf / zu / an / aus` → *aufmachen* (mở), *zumachen* (đóng), *anmachen* (bật), *ausmachen* (tắt). Một động từ gốc + tiền tố khác nhau → **nghĩa khác nhau**.

#### 3.3. Phân tích 6 câu trên bảng giảng
| # | Câu Đức (🔊) | Dịch | Chia (gốc) | Tiền tố cuối câu |
| :-: | :--- | :--- | :--- | :--- |
| 1 | *„Ich rufe meine Eltern an.“* | Tôi gọi điện cho bố mẹ. | rufe | an |
| 2 | *„Die Freunde holen das Mädchen ab.“* | Những người bạn đón cô bé. | holen | ab |
| 3 | *„Kaufst du den Käse ein?“* | Bạn có mua phô mai không? | Kaufst | ein |
| 4 | *„Julia bringt einen Kuchen mit.“* | Julia mang theo một chiếc bánh. | bringt | mit |
| 5 | *„Die Party fängt um 8 Uhr an.“* | Bữa tiệc bắt đầu lúc 8 giờ. | fängt | an |
| 6 | *„Das Konzert hört um 23 Uhr auf.“* | Buổi hòa nhạc kết thúc lúc 23 giờ. | hört | auf |

#### 3.4. Các kiểu câu
| Kiểu câu | Công thức | Ví dụ (🔊) | Dịch |
| :--- | :--- | :--- | :--- |
| Câu khẳng định | S + V + … + Tiền tố | „Wir holen die Kinder um drei Uhr ab.“ | Chúng tôi đón bọn trẻ lúc ba giờ. |
| Có trạng ngữ đứng đầu | Trạng ngữ + V + S + … + Tiền tố | „Um acht Uhr fängt der Film an.“ | Lúc tám giờ bộ phim bắt đầu. |
| Câu hỏi Ja/Nein | V + S + … + Tiền tố? | „Kaufst du den Käse ein?“ | Bạn có mua phô mai không? |
| Câu hỏi W-Frage | W-từ + V + S + … + Tiền tố? | „Wann fängt die Party an?“ | Khi nào bữa tiệc bắt đầu? |
| Phủ định | … nicht … + Tiền tố | „Er ruft heute nicht an.“ | Hôm nay anh ấy không gọi. |
| Có động từ khuyết ⭐ | S + modal + … + **nguyên mẫu liền** | „Ich muss meine Oma anrufen.“ | Tôi phải gọi điện cho bà. |
| Mệnh lệnh ⭐ | V! + Tiền tố | „Ruf mich an!“ | Gọi điện cho tôi nhé! |
| Perfekt ⭐ | haben/sein + … + **tiền tố + ge + gốc** | „Ich habe meine Oma angerufen.“ | Tôi đã gọi điện cho bà. |

#### 3.5. Động từ tách có đổi nguyên âm (nhắc lại quy tắc ngôi `du`, `er/sie/es`)
| Động từ | du | er/sie/es | Ví dụ (🔊) |
| :--- | :--- | :--- | :--- |
| anfangen | fängst … an | fängt … an | „Der Film fängt um acht Uhr an.“ |
| abfahren | fährst … ab | fährt … ab | „Der Bus fährt um halb acht ab.“ |
| fernsehen | siehst … fern | sieht … fern | „Er sieht am Abend fern.“ |
| vorlesen | liest … vor | liest … vor | „Die Mutter liest ein Buch vor.“ |
| einladen | lädst … ein | lädt … ein | „Sie lädt ihre Freunde ein.“ |
* Ngôi `ihr` **không** đổi nguyên âm: *ihr fangt an, ihr fahrt ab, ihr seht fern*.

#### 3.6. ⭐ Tách hay không tách? (`be-, ver-, ent-, er-, ge-, zer-, miss-` KHÔNG tách)
| Không tách | Ví dụ | Tách được | Ví dụ |
| :--- | :--- | :--- | :--- |
| **be-** | *Ich besuche meine Oma.* (không phải *suche … be*) | **an-** | *Ich rufe meine Oma an.* |
| **ver-** | *Sie verkauft ein Auto.* | **ab-** | *Wir holen Lan ab.* |
| **ent-** | *Das Kind entdeckt einen Hund.* | **mit-** | *Du bringst Brot mit.* |
* Mẹo: nếu tiền tố là `be-`, `ver-`, `ent-`, `er-`, `ge-`, `zer-` → **không tách** (trọng âm rơi vào gốc). Nếu tiền tố là giới từ / trạng từ như `an, ab, auf, aus, ein, mit, zu, vor` → thường **tách**.

#### 3.7. 10 lỗi hay gặp
| # | Sai ❌ | Đúng ✅ | Lý do |
| :-: | :--- | :--- | :--- |
| 1 | *Ich anrufe meine Mutter.* | *Ich rufe meine Mutter an.* | Tiền tố xuống cuối câu. |
| 2 | *Ich rufe an meine Mutter.* | *Ich rufe meine Mutter an.* | Tiền tố ở **cuối** câu, sau tân ngữ. |
| 3 | *Der Film anfängt um acht Uhr.* | *Der Film fängt um acht Uhr an.* | Tách tiền tố. |
| 4 | *Der Film fangt um acht Uhr an.* | *Der Film fängt um acht Uhr an.* | `er/sie/es`: `a → ä`. |
| 5 | *Ihr fängt um acht Uhr an.* | *Ihr fangt um acht Uhr an.* | `ihr`: không đổi nguyên âm. |
| 6 | *Kaufst du ein den Käse?* | *Kaufst du den Käse ein?* | `ein` ở cuối. |
| 7 | *Wann an fängt die Party?* | *Wann fängt die Party an?* | Động từ gốc ở vị trí 2. |
| 8 | *Er holt das Mädchen.* (thiếu `ab`) | *Er holt das Mädchen ab.* | Thiếu tiền tố làm đổi nghĩa. |
| 9 | *Ich muss anrufen meine Oma.* | *Ich muss meine Oma anrufen.* | Với modal, nguyên mẫu liền ở cuối. |
| 10 | *Sie bringt mit einen Kuchen.* | *Sie bringt einen Kuchen mit.* | `mit` ở cuối câu. |

---

### HỌC PHẦN 4: QUÁ KHỨ PRÄTERITUM CỦA `haben` VÀ `sein`

#### 4.1. Khi nào dùng?
* **Präteritum** là thì quá khứ đơn. Ở A1 chỉ cần nắm **`haben` (có)** và **`sein` (thì, là, ở)**: trong cả văn nói lẫn văn viết, người Đức dùng **`war / hatte`** thay vì Perfekt cho hai động từ này.
* Dấu hiệu thời gian: **`gestern`** (hôm qua), **`vorgestern`** (hôm kia), **`letzte Woche`** (tuần trước), **`letzten Monat`** (tháng trước), **`letztes Jahr`** (năm ngoái), **`früher`** (trước đây), **`am Montag`** (vào thứ Hai — đã qua), **`vor zwei Tagen`** (cách đây hai ngày).
* So sánh: *Heute **bin** ich müde.* (Präsens) ↔ *Gestern **war** ich müde.* (Präteritum).

#### 4.2. Bảng chia (đối chiếu bảng giảng)
| Ngôi | **haben** (Präsens) | **haben (Präteritum)** | **sein** (Präsens) | **sein (Präteritum)** |
| :--- | :--- | :--- | :--- | :--- |
| ich | habe | **hatte** | bin | **war** |
| du | hast | **hattest** | bist | **warst** |
| er / sie / es | hat | **hatte** | ist | **war** |
| wir | haben | **hatten** | sind | **waren** |
| ihr | habt | **hattet** | seid | **wart** |
| sie / Sie | haben | **hatten** | sind | **waren** |
* 🔑 **`ich` và `er/sie/es` giống nhau** (`hatte`, `war`); **`wir` và `sie/Sie` giống nhau** (`hatten`, `waren`). Chỉ ngôi **`du`** (`-st`) và **`ihr`** (`-t`) thêm đuôi.
* Câu hỏi: động từ đứng đầu (*Hattest du Urlaub?*) hoặc sau W-từ (*Wo warst du denn am Freitag?*). Phủ định: *Ich hatte nicht so viel Arbeit.* · *Wir hatten keinen Stress.* (`kein` + Akk: `der Stress` → `keinen`).

#### 4.3. Phân tích hội thoại trên bảng giảng (Anna – Marion)
| Lượt | Câu (🔊) | Dịch | Ghi chú |
| :-: | :--- | :--- | :--- |
| 1 | Anna: *„Hallo, Marion. Wo **warst** du denn am Freitag? **Hattest** du Urlaub?“* | Chào Marion. Thứ Sáu bạn ở đâu vậy? Bạn có đi nghỉ phép không? | `du warst`, `du hattest` |
| 2 | Marion: *„Nein, ich **war** zu Hause. Meine beiden Kinder **waren** krank. Sie **hatten** Fieber.“* | Không, tôi ở nhà. Hai đứa con tôi bị ốm. Chúng bị sốt. | ⚠️ Bảng giảng viết *„Meine beide Kinder“* — chuẩn là **`beiden`**. |
| 3 | Anna: *„**Wart** ihr beim Arzt?“* | Các bạn có đi khám bác sĩ không? | `ihr wart` |
| 4 | Marion: *„Ja, wir **waren** beim Arzt. Und du? **Hattest** du viel Arbeit im Büro?“* | Có, chúng tôi đã đi khám. Còn bạn? Bạn có nhiều việc ở văn phòng không? | `wir waren` |
| 5 | Anna: *„Nein, ich **hatte** nicht so viel Arbeit. Mein Chef **war** nicht da. Wir **hatten** keinen Stress.“* | Không, tôi không có nhiều việc. Sếp tôi không có mặt. Chúng tôi không bị căng thẳng. | `ich hatte`, `er war`, `wir hatten` |

#### 4.4. Câu mẫu theo từng ngôi
| Ngôi | Câu (🔊) | Dịch |
| :--- | :--- | :--- |
| ich | „Gestern war ich im Kino.“ | Hôm qua tôi ở rạp phim. |
| du | „Hattest du letzte Woche Urlaub?“ | Tuần trước bạn có nghỉ phép không? |
| er | „Er war am Montag krank.“ | Thứ Hai anh ấy bị ốm. |
| sie | „Sie hatte früher einen Hund.“ | Trước đây cô ấy có một con chó. |
| es | „Das Wetter war schlecht.“ | Thời tiết đã xấu. |
| wir | „Wir hatten viel Spaß.“ | Chúng tôi đã rất vui. |
| ihr | „Wo wart ihr gestern?“ | Hôm qua các bạn ở đâu? |
| sie (họ) | „Die Kinder waren zu Hause.“ | Bọn trẻ ở nhà. |
| Sie | „Hatten Sie schon einmal einen Termin hier?“ | Ngài đã từng có cuộc hẹn ở đây chưa? |

#### 4.5. ⭐ Ngày trong tuần, các buổi trong ngày
| Thứ | Nghĩa | Buổi | Nghĩa |
| :--- | :--- | :--- | :--- |
| Montag | thứ Hai | am Morgen / morgens | buổi sáng |
| Dienstag | thứ Ba | am Vormittag / vormittags | trước trưa |
| Mittwoch | thứ Tư | am Mittag / mittags | buổi trưa |
| Donnerstag | thứ Năm | am Nachmittag / nachmittags | buổi chiều |
| Freitag | thứ Sáu | am Abend / abends | buổi tối |
| Samstag | thứ Bảy | in der Nacht / nachts | ban đêm |
| Sonntag | Chủ nhật | | |
* *„Am Freitag war ich zu Hause.“* · *„Am Abend hatten wir Besuch.“* (`am` + thứ / buổi).

#### 4.6. ⭐ Präteritum hay Perfekt?
* Với **`haben` và `sein`** → dùng **Präteritum** (*Ich war müde.*, *Wir hatten Zeit.*).
* Với **các động từ khác** ở A1 → thường dùng **Perfekt** (Bài 9): *Ich **habe** gestern Brot **gekauft**.*
* Hình thức **`ich habe gehabt` / `ich bin gewesen`** hiếm dùng → hãy nói `ich hatte` / `ich war`.

#### 4.7. 10 lỗi hay gặp
| # | Sai ❌ | Đúng ✅ | Lý do |
| :-: | :--- | :--- | :--- |
| 1 | *Gestern bin ich müde.* | *Gestern **war** ich müde.* | `gestern` → Präteritum. |
| 2 | *Wir waren keinen Stress.* | *Wir **hatten** keinen Stress.* | "Có stress" = `haben`. |
| 3 | *Ich war Fieber.* | *Ich **hatte** Fieber.* | Bị sốt = `Fieber haben`. |
| 4 | *Du hatte Urlaub?* | *Du **hattest** Urlaub?* | `du` + `-st`. |
| 5 | *Ihr waren zu Hause.* | *Ihr **wart** zu Hause.* | `ihr wart`. |
| 6 | *Wir war im Kino.* | *Wir **waren** im Kino.* | `wir waren`. |
| 7 | *Er warst krank.* | *Er **war** krank.* | `er war` (không `-st`). |
| 8 | *Sie hattet Fieber.* (họ) | *Sie **hatten** Fieber.* | `sie` (họ) → `hatten`. |
| 9 | *Hattest ihr Zeit?* | *Hattet ihr Zeit?* | `ihr hattet`. |
| 10 | *Ich habe gewesen zu Hause.* | *Ich war zu Hause.* | Dùng `war`. |

---

### HỌC PHẦN 5: THỜI GIAN (`UHRZEIT`)

#### 5.1. Hỏi giờ và nói giờ
| Câu hỏi | Nghĩa | Trả lời mẫu |
| :--- | :--- | :--- |
| **Wie spät ist es?** | Mấy giờ rồi? | *Es ist halb acht.* |
| **Wie viel Uhr ist es?** | Mấy giờ rồi? | *Es ist sieben Uhr dreißig.* |
| **Um wie viel Uhr fängt der Film an?** | Bộ phim bắt đầu lúc mấy giờ? | *Um acht Uhr.* |
| **Wann …?** | Khi nào? | *Um Viertel nach drei.* |
* **`um` + giờ** = *vào lúc*. *Von … bis …* = *từ … đến …*. *Gegen …* = *khoảng …*.

#### 5.2. Cách 1: chính thức (`formell`, 24 giờ) — đọc **số giờ + `Uhr` + số phút**
| Giờ | Cách đọc (🔊) |
| :--- | :--- |
| 01:30 | **ein** Uhr dreißig |
| 04:55 | vier Uhr fünfundfünfzig |
| 06:10 | sechs Uhr zehn |
| 09:20 | neun Uhr zwanzig |
| 12:00 | zwölf Uhr |
| 13:15 | dreizehn Uhr fünfzehn |
| 15:45 | fünfzehn Uhr fünfundvierzig |
| 18:50 | achtzehn Uhr fünfzig |
| 20:05 | zwanzig Uhr fünf |
| 23:35 | dreiundzwanzig Uhr fünfunddreißig |
| 00:15 | null Uhr fünfzehn |
* ⚠️ **`ein Uhr`, không phải `eins Uhr`** (sửa lỗi trên bảng giảng *„eins Uhr dreißig“*). `eins` chỉ dùng khi đứng một mình: *Es ist eins.*, *halb zwei*, *fünf nach eins*.
* Đã học cách đọc số: `5 → fünf`, `15 → fünfzehn`, `55 → fünfundfünfzig`.

#### 5.3. Cách 2: thông dụng (`informell`, 12 giờ) — dùng `nach`, `vor`, `halb`, `Viertel`
| Phút | Cách nói (giờ hiện tại = *h*, giờ kế tiếp = *h+1*) | Ví dụ 4:xx |
| :--- | :--- | :--- |
| :00 | *h* Uhr | vier Uhr |
| :05 | fünf **nach** *h* | fünf nach vier |
| :10 | zehn **nach** *h* | zehn nach vier |
| :15 | **Viertel nach** *h* | Viertel nach vier |
| :20 | zwanzig **nach** *h* **hoặc** zehn **vor halb** *h+1* | zwanzig nach vier / zehn vor halb fünf |
| :25 | fünf **vor halb** *h+1* **hoặc** fünfundzwanzig nach *h* | fünf vor halb fünf / fünfundzwanzig nach vier |
| :30 | **halb** *h+1* | halb fünf |
| :35 | fünf **nach halb** *h+1* **hoặc** fünfundzwanzig vor *h+1* | fünf nach halb fünf / fünfundzwanzig vor fünf |
| :40 | zwanzig **vor** *h+1* **hoặc** zehn nach halb *h+1* | zwanzig vor fünf / zehn nach halb fünf |
| :45 | **Viertel vor** *h+1* | Viertel vor fünf |
| :50 | zehn **vor** *h+1* | zehn vor fünf |
| :55 | fünf **vor** *h+1* | fünf vor fünf |
* 🔑 **`halb` + giờ kế tiếp**: *halb acht* = **7:30** (nửa tiếng **trước** 8 giờ), **không** phải 8:30.
* Viết hoa `Viertel` là chuẩn; `viertel` viết thường vẫn được chấp nhận trong bài tập.
* Với `ein` ở giờ: *ein Uhr* (đứng trước `Uhr`) nhưng *halb eins*, *fünf nach eins*, *Viertel vor eins* (đứng một mình dùng `eins`).

#### 5.4. 7 ví dụ trên bảng giảng (đã sửa lỗi `eins → ein`)
| Giờ | Chính thức | Thông dụng |
| :--- | :--- | :--- |
| **1:30** | ein Uhr dreißig | halb zwei |
| **4:55** (bảng giảng: *5h kém 5*) | vier Uhr fünfundfünfzig | fünf vor fünf |
| **6:10** | sechs Uhr zehn | zehn nach sechs |
| **9:20** | neun Uhr zwanzig | zwanzig nach neun / zehn vor halb zehn |
| **3:45** (bảng giảng: *4h kém 15*) | drei Uhr fünfundvierzig | Viertel vor vier |
| **7:25** | sieben Uhr fünfundzwanzig | fünfundzwanzig nach sieben / fünf vor halb acht |
| **8:35** | acht Uhr fünfunddreißig | fünfundzwanzig vor neun / fünf nach halb neun |

#### 5.5. ⭐ Mẹo nhớ và những lưu ý
* **Chính thức** (nhà ga, lịch chiếu phim, giờ làm việc) → 24 giờ, đọc số. **Thông dụng** (nói chuyện hằng ngày) → 12 giờ, dùng `nach/vor/halb/Viertel`.
* Từ phút 25 trở đi trong cách thông dụng thường **nhìn về giờ kế tiếp** (`halb`, `vor`).
* Vùng miền: phía nam Đức nói *dreiviertel acht* (7:45); bài này dùng `Viertel vor acht`.
* **`Mitternacht`** = 0:00, **`Mittag`** = 12:00: *„Um Mitternacht fängt das Feuerwerk an.“* ⭐
* Giờ + buổi: *um sieben Uhr morgens*, *um acht Uhr abends* (nếu đọc 12 giờ, thêm buổi để rõ nghĩa).

#### 5.6. 10 lỗi hay gặp
| # | Sai ❌ | Đúng ✅ | Lý do |
| :-: | :--- | :--- | :--- |
| 1 | *eins Uhr dreißig* | *ein Uhr dreißig* | Trước `Uhr` dùng `ein`. |
| 2 | *7:30 = halb sieben* | *7:30 = halb acht* | `halb` + giờ **kế tiếp**. |
| 3 | *3:45 = Viertel nach vier* | *3:45 = Viertel vor vier* | 45 phút → `vor` giờ sau. |
| 4 | *9:20 = zwanzig vor neun* | *9:20 = zwanzig nach neun* | 20 phút **sau** 9 giờ. |
| 5 | *4:55 = fünf nach vier* | *4:55 = fünf vor fünf* | 55 phút → 5 phút **trước** 5 giờ. |
| 6 | *Es ist fünfzehn Viertel.* | *Es ist Viertel nach …* | `Viertel` đứng thay cho 15. |
| 7 | *Um wie viel Uhr ist es?* | *Wie viel Uhr ist es?* / *Um wie viel Uhr fängt … an?* | `um` dùng cho thời điểm của một sự kiện. |
| 8 | *Der Film fängt in acht Uhr an.* | *Der Film fängt um acht Uhr an.* | Giờ dùng `um`. |
| 9 | *halb vier = 4:30* | *halb vier = 3:30* | `halb vier` là nửa tiếng trước 4. |
| 10 | *13:00 = dreizehn Uhr null* | *13:00 = dreizehn Uhr* | Giờ chẵn không đọc `null`. |

---

### HỌC PHẦN 6: TỔNG HỢP 5 CHỦ ĐIỂM TRONG MỘT NGÀY (BÀI ĐỌC TỔNG HỢP)

#### 6.1. Đoạn văn: *„Ein Tag bei Familie Nguyen“*
* **Đoạn văn (🔊):**
  > *„Familie Nguyen wohnt in Köln. Ihre Wohnung hat drei Zimmer und eine Küche. Herr Nguyen steht um halb sieben auf. Er macht das Licht an und kocht Kaffee. Seine Frau ruft ihre Mutter an. Um Viertel vor acht holt er seine Tochter ab. Das Mädchen hat um acht Uhr Unterricht. Gestern war Herr Nguyen im Büro. Er hatte viel Arbeit, aber keinen Stress. Am Abend sieht die Familie fern.“*
* **Dịch:**
  > *„Gia đình Nguyễn sống ở Köln. Căn hộ của họ có ba phòng và một nhà bếp. Ông Nguyễn dậy lúc sáu giờ rưỡi. Ông bật đèn và pha cà phê. Vợ ông gọi điện cho mẹ của bà. Lúc tám giờ kém mười lăm ông đón con gái. Cô bé có giờ học lúc tám giờ. Hôm qua ông Nguyễn ở văn phòng. Ông có nhiều việc nhưng không bị căng thẳng. Buổi tối cả gia đình xem tivi.“*
* **Bảng phân tích:**
| Cụm trong đoạn | Chủ điểm | Giải thích |
| :--- | :--- | :--- |
| *Ihre Wohnung hat drei Zimmer* | Possessiv + Akk | `die Wohnung` f → `ihre` (họ); `drei Zimmer` là tân ngữ Akk số nhiều. |
| *steht um halb sieben auf* | Trennbar + Uhrzeit | `aufstehen`; `halb sieben` = 6:30. |
| *macht das Licht an* | Trennbar + Akk | `anmachen`; `das Licht` (n) Akk. |
| *Seine Frau ruft ihre Mutter an* | Possessiv + Trennbar | `seine Frau` (f); `ihre Mutter` (f, của bà); `anrufen`. |
| *Um Viertel vor acht holt er seine Tochter ab* | Uhrzeit + Trennbar | 7:45; `abholen`; `seine Tochter` (f, Akk = Nom). |
| *Gestern war Herr Nguyen im Büro* | Präteritum | `er war`. |
| *Er hatte viel Arbeit, aber keinen Stress* | Präteritum + Akk | `er hatte`; `keinen Stress` (m, Akk). |
| *Die Familie sieht fern* | Trennbar | `fernsehen` → `sieht … fern`. |

#### 6.2. Hội thoại tổng hợp: *„Am Telefon“* (🔊)
| Lượt | Câu | Dịch |
| :-: | :--- | :--- |
| 1 | **Tom:** *„Hallo Mai, wo warst du gestern? Ich habe dich angerufen.“* | Chào Mai, hôm qua bạn ở đâu? Mình đã gọi cho bạn. |
| 2 | **Mai:** *„Ich war im Büro. Meine Chefin hatte einen Termin und ich hatte viel Arbeit.“* | Mình ở văn phòng. Sếp của mình có cuộc hẹn và mình có nhiều việc. |
| 3 | **Tom:** *„Kommst du heute zur Party mit?“* | Hôm nay bạn có đi dự tiệc cùng không? |
| 4 | **Mai:** *„Ja. Wann fängt sie an?“* | Có. Khi nào nó bắt đầu? |
| 5 | **Tom:** *„Um halb neun. Ich hole dich um Viertel nach acht ab.“* | Lúc tám giờ rưỡi. Mình đón bạn lúc tám giờ mười lăm. |
| 6 | **Mai:** *„Super! Ich bringe einen Salat mit.“* | Tuyệt! Mình mang theo một món salad. |

---

### HỌC PHẦN 7: ĐỌC HIỂU BỔ SUNG (CÓ DỊCH + AUDIO)

#### 7.1. Văn bản: *„Unser Samstag“* (Possessiv + Präteritum)
> *„Gestern war Samstag. Meine Eltern waren zu Hause. Mein Vater hatte Urlaub, und meine Mutter hatte frei. Unsere Wohnung ist nicht groß, aber unser Garten ist schön. Am Nachmittag besuchen uns unsere Freunde. Sie bringen einen Kuchen mit. Eure Kinder sind auch da.“*
> **Dịch:** *„Hôm qua là thứ Bảy. Bố mẹ tôi ở nhà. Bố tôi được nghỉ phép, mẹ tôi được nghỉ làm. Căn hộ của chúng tôi không rộng nhưng khu vườn của chúng tôi đẹp. Buổi chiều bạn bè đến thăm chúng tôi. Họ mang theo một chiếc bánh. Con cái của các bạn cũng ở đó.“*
* Ghi chú: *„besuchen uns“* là đại từ Akk `uns` (Bài 12), **không** tách (`be-`).

#### 7.2. Văn bản: *„Der Zug nach Berlin“* (Trennbar + Uhrzeit)
> *„Der Zug nach Berlin fährt um 7:45 Uhr in Köln ab. Er kommt um 12:15 Uhr in Berlin an. Mein Bruder holt mich vom Bahnhof ab. Wir steigen in Hannover nicht um. Um 11:30 Uhr sehen wir schon die Stadt.“*
> **Dịch:** *„Chuyến tàu đi Berlin khởi hành lúc 7:45 ở Köln. Nó đến Berlin lúc 12:15. Anh trai tôi đón tôi ở nhà ga. Chúng tôi không đổi tàu ở Hannover. Lúc 11:30 chúng tôi đã nhìn thấy thành phố.“*
* Đọc giờ (🔊): *sieben Uhr fünfundvierzig · zwölf Uhr fünfzehn · elf Uhr dreißig*.

---

### HỌC PHẦN 8: BẢNG TỔNG HỢP & ĐẶC TẢ 6 SƠ ĐỒ SVG (`static/js/on_tap_a1_svg.js`)

#### 8.1. Bảng tổng hợp (Cheat Sheet — in được 1 trang)
| Chủ điểm | Ghi nhớ nhanh |
| :--- | :--- |
| **Akkusativ** | Tân ngữ trực tiếp (`Wen/Was?`). Chỉ **giống đực** đổi: `der→den`, `ein→einen`, `kein→keinen`. |
| **FUDGO** | `für, um, durch, gegen, ohne` + Akk. |
| **Possessiv** | `mein, dein, sein, ihr, unser, euer, ihr, Ihr`. Danh từ **f/PL** → thêm **`e`**; `euer → eure`. |
| **Chủ sở hữu quyết định từ gốc** | Đuôi do giống của **vật bị sở hữu** quyết định. |
| **Trennbare Verben** | `S + V(chia) + … + Tiền tố`. Câu hỏi: `V + S + … + Tiền tố?` |
| **Tiền tố hay gặp** | `an, ab, auf, aus, ein, mit, zu, vor, fern, zurück, um`. Không tách: `be-, ver-, ent-, er-, ge-`. |
| **Präteritum** | `hatte, hattest, hatte, hatten, hattet, hatten` · `war, warst, war, waren, wart, waren`. |
| **Uhrzeit formell** | 24 giờ: `ein Uhr dreißig`, `dreizehn Uhr fünfzehn`. |
| **Uhrzeit informell** | `nach / vor / halb / Viertel`; `halb` = nửa tiếng **trước** giờ kế tiếp. |

#### 8.2. Đặc tả 6 sơ đồ SVG
Mỗi sơ đồ có tiêu đề `Sơ đồ V#: …` (tiếng Việt), nhãn tiếng Đức, hoạt động đúng ở Dark/Light, nút `◀ n / N ▶` đổi ví dụ, và mọi câu Đức có nút 🔊.
| Mã | Đặt ở học phần | Tên sơ đồ | Hành vi bắt buộc |
| :-: | :-: | :--- | :--- |
| **V1** | 1 | **Máy lắp câu Akkusativ** | Chọn **động từ** (lesen, sehen, kaufen, schreiben, brauchen, besuchen, suchen, haben, essen, nehmen) + **danh từ** (từ lexikon Chủ đề A). Hiển thị bảng Nom → Akk, tô sáng ô đổi (chỉ giống đực), tạo câu *„Ich lese ein Buch.“* + dịch + 🔊. Chủ ngữ xoay đủ 9 ngôi, động từ chia đúng. |
| **V2** | 2 | **Bánh xe sở hữu** | Hai vòng chọn: **chủ sở hữu** (9) và **danh từ** (m/f/n/PL). Kết quả: *„unsere Wohnung“*, đuôi `e` tô màu; nhắc "chủ sở hữu quyết định từ gốc, danh từ quyết định đuôi". Có chế độ `ihr/Ihr` 3 nghĩa. |
| **V3** | 3 | **Khung câu của động từ tách (`Satzklammer`)** | Chọn động từ trong 20 thẻ + ngôi + trạng ngữ. Hoạt ảnh: câu nguyên mẫu `anrufen` tách thành `rufe` (vị trí 2) và `an` (cuối câu). Có chế độ câu hỏi `Kaufst du … ein?`. |
| **V4** | 4 | **Dòng thời gian Präsens ↔ Präteritum** | Đường thời gian `gestern | heute`, chọn ngôi → hiển thị `bin/war`, `habe/hatte` + câu mẫu có `gestern`; đổi bảng chia 6 ngôi theo thì. |
| **V5** | 5 | **Đồng hồ tương tác** | Đồng hồ kim có thể kéo (hoặc chọn giờ, phút theo bước 5). Hiển thị **hai cách đọc** (`formell` và `informell` kèm biến thể) bằng chữ + 🔊. Phải đọc đúng: 7:30 → *halb acht*; 3:45 → *Viertel vor vier*; 9:20 → *zwanzig nach neun / zehn vor halb zehn*; 1:30 → *ein Uhr dreißig / halb zwei*. Dữ liệu từ hàm `time_to_german()` (Phần 4). |
| **V6** | 6 | **Một ngày của gia đình Nguyen** | Dòng thời gian 6 mốc giờ (đoạn văn 6.1). Bấm mốc giờ → câu tiếng Đức, dịch, giờ đọc cả 2 cách, 🔊. Có nút "Nghe cả ngày". |

---

## PHẦN 3: KHO 150 BÀI TẬP ĐỘC NHẤT CỦA BÀI 14 (`lessons/a1/seed_a1_b14.py`) — 18 DẠNG BÀI

Toàn bộ **150 câu** dưới đây là câu **mới sáng tác** (chỉ lấy ý tưởng từ bảng giảng, **không bê nguyên**). Chủ ngữ **xoay đủ 9 ngôi** (`ich, du, er, sie, es, wir, ihr, sie (họ), Sie`) cùng tên riêng (Lan, Mai, Tom, Minh, Anna, Herr Weber, Frau Kim…), nhiều bối cảnh (nhà, văn phòng, nhà ga, siêu thị, bữa tiệc). **Giờ giấc, ngôi và danh từ đã được đổi liên tục** để người học không học vẹt.

> 🔒 **Ràng buộc nội dung:** Mạo từ sở hữu trong bài tập chỉ dùng ở **Nominativ**, hoặc ở **Akkusativ với danh từ giống cái / trung / số nhiều** (khi đó Akk = Nom). **Không dùng** `meinen / deinen / seinen / ihren / unseren / euren` (giống đực Akk) trong bài tập.

### 3.1. Bảng phân bổ 150 câu theo 18 dạng
| STT | Mã dạng (`type`) | Tên dạng bài hiển thị | Số lượng | Mã câu | Trọng tâm |
| :-: | :--- | :--- | :-: | :-: | :--- |
| 1 | `trac_nghiem` | Trắc nghiệm | **16** | 1–16 | Mạo từ Akk, sở hữu, động từ tách, Präteritum, đọc giờ |
| 2 | `dien_khuyet` | Điền khuyết | **16** | 17–32 | Mạo từ, mạo từ sở hữu, tiền tố tách, chia `haben/sein` |
| 3 | `dich_nghia_vd` | Dịch từ: Việt → Đức | **6** | 33–38 | Danh từ (kèm mạo từ) |
| 4 | `dich_nghia_dv` | Dịch từ / câu ngắn: Đức → Việt | **6** | 39–44 | Động từ tách, giờ, câu quá khứ |
| 5 | `noi_o` | Nối ô (Matching) | **8** | 45–52 | Sở hữu, Akk, tách động từ, giờ, Präteritum |
| 6 | `dien_tao_cau` | Điền 2 chỗ trống tạo câu | **10** | 53–62 | Tách tiền tố, sở hữu + Akk, Präteritum, giờ |
| 7 | `nghe_dien` | Nghe `de-DE` và điền từ | **10** | 63–72 | Nghe và điền: Akk, sở hữu, tiền tố, giờ |
| 8 | `dich_cau_vd` | Dịch câu: Việt → Đức | **8** | 73–80 | Câu hoàn chỉnh theo 5 chủ điểm |
| 9 | `dich_cau_dv` | Dịch câu: Đức → Việt | **8** | 81–88 | Câu / đoạn ngắn |
| 10 | `sap_xep_cau` | Sắp xếp từ thành câu | **10** | 89–98 | Vị trí động từ, tiền tố cuối câu |
| 11 | `phan_loai_giong` | Phân loại `der / die / das` | **4** | 99–102 | Danh từ nhà ở, đồ vật, sự kiện |
| 12 | `tim_loi_sai` | Tìm lỗi và sửa câu | **10** | 103–112 | Lỗi Akk, sở hữu, tách động từ, quá khứ, giờ |
| 13 | `dung_sai` | Đọc hiểu Đúng / Sai | **6** | 113–118 | 2 đoạn văn × 3 mệnh đề |
| 14 | `hoi_thoai_sap_xep` | Sắp xếp hội thoại | **4** | 119–122 | Hội thoại hằng ngày |
| 15 | `phan_loai_cach` 🆕 | **Phân loại Nominativ / Akkusativ** | **6** | 123–128 | Cụm in đậm là chủ ngữ hay tân ngữ |
| 16 | `viet_lai_dong_tu_tach` 🆕 | **Viết lại câu với động từ tách** | **8** | 129–136 | Nguyên mẫu + gợi ý → câu hoàn chỉnh |
| 17 | `dong_ho_chon_gio` 🆕 | **Nhìn đồng hồ chọn cách đọc** | **6** | 137–142 | Đồng hồ kim + đồng hồ số → chọn cách đọc |
| 18 | `viet_gio_bang_chu` 🆕 | **Viết giờ bằng chữ** | **8** | 143–150 | Gõ cách đọc giờ (formell / informell) |
| | | **TỔNG CỘNG BÀI 14** | **150** | 1–150 | **100% độc nhất + QA Zero-Bug** |

### 3.2. Đặc tả giao diện và chấm điểm cho 4 dạng bài MỚI (🆕) — dùng lại component cũ cho các dạng còn lại
| Dạng | Giao diện người học | Dữ liệu (`question object`) | Quy tắc chấm điểm |
| :--- | :--- | :--- | :--- |
| `phan_loai_cach` | Bảng 4 hàng; mỗi hàng 1 câu tiếng Đức, **cụm cần xét in đậm**, 2 nút **`Nominativ`** / **`Akkusativ`** | `items` = 4 × {`sentence`, `target_phrase`, `case` (`Nom`/`Akk`), `reason_vi`, `translation_vi`} | Đúng khi **cả 4 hàng** đúng; hàng sai tô đỏ và hiện `reason_vi` (nêu động từ và câu hỏi `Wer/Wen`). |
| `viet_lai_dong_tu_tach` | Hiển thị **động từ nguyên mẫu** + gợi ý (chủ ngữ / tân ngữ / trạng ngữ); người học **gõ cả câu** | `infinitive`, `hints` (chuỗi), `accepted_answers`, `translation_vi` | So khớp không phân biệt hoa thường, bỏ dấu câu cuối; chấp nhận mọi trật tự hợp lệ đã liệt kê. |
| `dong_ho_chon_gio` | **Đồng hồ kim (SVG) + đồng hồ số** hiện giờ cần đọc; 4 lựa chọn là cách đọc tiếng Đức | `hour`, `minute`, `mode` (`formell`/`informell`), `options`, `correct_option_id`, `translation_vi`, `explanation` | Trắc nghiệm một đáp án; voice đọc **cách đọc đúng**; không đọc số. |
| `viet_gio_bang_chu` | Đồng hồ số hiện giờ; yêu cầu `formell` hoặc `informell`; ô nhập chữ | `hour`, `minute`, `mode`, `accepted_answers`, `translation_vi` | So khớp không phân biệt hoa thường; chấp nhận `viertel` hoặc `Viertel`; chấp nhận `ä/ö/ü/ß` gõ thành `ae/oe/ue/ss`. Chấp nhận **mọi biến thể hợp lệ** của hàm `time_to_german()`. |

> 🔊 **Voice:** sau khi trả lời, nút `🔊` đọc **câu tiếng Đức đúng đầy đủ**. Không đọc `___`, `[1]`, `→`, `↔`, `:`, emoji. **Giờ phải đọc bằng chữ.**
> 🈯 **Quy tắc `Dịch` theo dạng:** `dich_nghia_vd` = nghĩa tiếng Việt của đề kèm đáp án Đức; `dich_nghia_dv`, `dich_cau_dv` = **đáp án tiếng Việt**; `dien_tao_cau`, `dich_cau_vd`, `viet_lai_dong_tu_tach` = **nghĩa tiếng Việt của câu đáp án**; `nghe_dien` = bản dịch câu nghe; `noi_o`, `phan_loai_*` = dịch từng cặp / hàng; `hoi_thoai_sap_xep` = dịch từng lượt. **Không được để trống phần dịch.**
> 🔠 So khớp **không phân biệt hoa thường**; chấp nhận `ä/ö/ü/ß` gõ thành `ae/oe/ue/ss`.

### 3.3. Danh sách chi tiết 150 câu hỏi
> **Quy ước định dạng:** `Đề` — nội dung câu hỏi; `Lựa chọn` — chỉ có ở trắc nghiệm / chọn giờ; `Đáp án` — các đáp án chấp nhận cách nhau bởi ` / ` (ô trống: `[1] …; [2] …`); `Dịch` — bản dịch tiếng Việt; `Giải thích` — **luôn chứa đáp án**.

#### NHÓM 1: TRẮC NGHIỆM (`trac_nghiem` — Câu 1 → 16)

**Câu 1** · `trac_nghiem`
- Đề: Chọn mạo từ đúng: „Mein Bruder kauft ___ Fahrrad.“
- Lựa chọn: A. einen | B. eine | C. ein | D. einer
- Đáp án: C. ein
- Dịch: Anh trai tôi mua một chiếc xe đạp.
- Giải thích: `das Fahrrad` là giống trung; ở Akkusativ giống trung không đổi → **ein** Fahrrad.

**Câu 2** · `trac_nghiem`
- Đề: Chọn mạo từ đúng: „Mai und Lan sehen heute ___ Film im Kino.“
- Lựa chọn: A. ein | B. einen | C. eine | D. einem
- Đáp án: B. einen
- Dịch: Hôm nay Mai và Lan xem một bộ phim ở rạp.
- Giải thích: `der Film` là giống đực, làm tân ngữ của `sehen` → Akkusativ → **einen** Film.

**Câu 3** · `trac_nghiem`
- Đề: Chọn mạo từ đúng: „Brauchst du ___ Tasche für die Schule?“
- Lựa chọn: A. einen | B. eine | C. ein | D. keinen
- Đáp án: B. eine
- Dịch: Bạn có cần một chiếc túi để đi học không?
- Giải thích: `die Tasche` là giống cái, Akkusativ không đổi → **eine** Tasche.

**Câu 4** · `trac_nghiem`
- Đề: Chọn từ đúng: „Das ist Anna. ___ Tochter heißt Lisa.“
- Lựa chọn: A. Ihr | B. Ihre | C. Sein | D. Seine
- Đáp án: B. Ihre
- Dịch: Đây là Anna. Con gái của cô ấy tên là Lisa.
- Giải thích: Chủ sở hữu là Anna (sie → `ihr`); `die Tochter` giống cái → thêm `e` → **Ihre** Tochter.

**Câu 5** · `trac_nghiem`
- Đề: Chọn từ đúng: „Tom hat einen Hund. ___ Hund ist sehr groß.“
- Lựa chọn: A. Ihr | B. Sein | C. Seine | D. Mein
- Đáp án: B. Sein
- Dịch: Tom có một con chó. Con chó của anh ấy rất to.
- Giải thích: Chủ sở hữu là Tom (er → `sein`); `der Hund` giống đực → không thêm `e` → **Sein** Hund.

**Câu 6** · `trac_nghiem`
- Đề: Chọn từ đúng: „Wir wohnen in Hanoi. ___ Wohnung ist klein.“
- Lựa chọn: A. Unser | B. Unsere | C. Euer | D. Eure
- Đáp án: B. Unsere
- Dịch: Chúng tôi sống ở Hà Nội. Căn hộ của chúng tôi nhỏ.
- Giải thích: Chủ sở hữu là `wir` → `unser`; `die Wohnung` giống cái → **Unsere** Wohnung.

**Câu 7** · `trac_nghiem`
- Đề: Chọn từ đúng: „Kinder, wo ist ___ Lehrerin?“
- Lựa chọn: A. euer | B. eure | C. euren | D. eures
- Đáp án: B. eure
- Dịch: Các em ơi, cô giáo của các em đâu rồi?
- Giải thích: Chủ sở hữu là `ihr` → `euer`; `die Lehrerin` giống cái → thêm `e` và bỏ `e` giữa → **eure** Lehrerin.

**Câu 8** · `trac_nghiem`
- Đề: Chọn câu đúng (động từ `anrufen`):
- Lựa chọn: A. Ich anrufe meine Mutter. | B. Ich rufe meine Mutter an. | C. Ich rufe an meine Mutter. | D. Ich an rufe meine Mutter.
- Đáp án: B. Ich rufe meine Mutter an.
- Dịch: Tôi gọi điện cho mẹ tôi.
- Giải thích: Động từ gốc `rufe` ở vị trí 2, tiền tố `an` xuống cuối câu → **Ich rufe meine Mutter an.**

**Câu 9** · `trac_nghiem`
- Đề: Chọn câu đúng (động từ `einkaufen`):
- Lựa chọn: A. Wir kaufen heute im Supermarkt ein. | B. Wir einkaufen heute im Supermarkt. | C. Wir kaufen ein heute im Supermarkt. | D. Wir ein kaufen heute im Supermarkt.
- Đáp án: A. Wir kaufen heute im Supermarkt ein.
- Dịch: Hôm nay chúng tôi đi mua sắm ở siêu thị.
- Giải thích: Tiền tố `ein` phải đứng **cuối câu** → **Wir kaufen heute im Supermarkt ein.**

**Câu 10** · `trac_nghiem`
- Đề: Chọn dạng đúng: „Gestern ___ ich sehr müde.“
- Lựa chọn: A. bin | B. war | C. hatte | D. warst
- Đáp án: B. war
- Dịch: Hôm qua tôi rất mệt.
- Giải thích: `gestern` → quá khứ; `sein` ngôi `ich` ở Präteritum là **war**.

**Câu 11** · `trac_nghiem`
- Đề: Chọn dạng đúng: „Letzte Woche ___ wir keinen Unterricht.“
- Lựa chọn: A. haben | B. hatte | C. hatten | D. hattet
- Đáp án: C. hatten
- Dịch: Tuần trước chúng tôi không có giờ học.
- Giải thích: `letzte Woche` → quá khứ; `haben` ngôi `wir` ở Präteritum là **hatten**.

**Câu 12** · `trac_nghiem`
- Đề: Chọn dạng đúng: „Wo ___ ihr gestern Abend?“
- Lựa chọn: A. waren | B. wart | C. warst | D. seid
- Đáp án: B. wart
- Dịch: Tối qua các bạn đã ở đâu?
- Giải thích: `sein` ngôi `ihr` ở Präteritum là **wart**.

**Câu 13** · `trac_nghiem`
- Đề: Đọc giờ **07:30** theo cách thông dụng (informell):
- Lựa chọn: A. halb sieben | B. halb acht | C. Viertel nach sieben | D. halb sechs
- Đáp án: B. halb acht
- Dịch: Bảy giờ ba mươi (bảy giờ rưỡi).
- Giải thích: `halb` + giờ **kế tiếp**: 7:30 là nửa tiếng trước 8 giờ → **halb acht**.

**Câu 14** · `trac_nghiem`
- Đề: Đọc giờ **15:45** theo cách thông dụng (informell):
- Lựa chọn: A. Viertel nach drei | B. Viertel vor drei | C. Viertel vor vier | D. halb vier
- Đáp án: C. Viertel vor vier
- Dịch: Ba giờ bốn mươi lăm (bốn giờ kém mười lăm).
- Giải thích: 15:45 = 3:45 chiều → còn 15 phút nữa đến 4 giờ → **Viertel vor vier**.

**Câu 15** · `trac_nghiem`
- Đề: Đọc giờ **17:20** theo cách chính thức (formell):
- Lựa chọn: A. siebzehn Uhr zwanzig | B. zwanzig vor sechs | C. halb sechs | D. siebzehn Uhr zwölf
- Đáp án: A. siebzehn Uhr zwanzig
- Dịch: Mười bảy giờ hai mươi.
- Giải thích: Cách chính thức đọc **số giờ + `Uhr` + số phút** → **siebzehn Uhr zwanzig**.

**Câu 16** · `trac_nghiem`
- Đề: Chọn từ đúng: „Lan hat zwei Brüder. ___ Brüder sind Studenten.“
- Lựa chọn: A. Ihr | B. Ihre | C. Sein | D. Seine
- Đáp án: B. Ihre
- Dịch: Lan có hai người anh trai. Các anh trai của cô ấy là sinh viên.
- Giải thích: Lan là nữ → `ihr`; `die Brüder` là số nhiều → thêm `e` → **Ihre** Brüder.

---

#### NHÓM 2: ĐIỀN KHUYẾT (`dien_khuyet` — Câu 17 → 32)

**Câu 17** · `dien_khuyet`
- Đề: Điền mạo từ bất định: „Ich lese ___ Zeitung.“
- Đáp án: eine
- Dịch: Tôi đọc một tờ báo.
- Giải thích: `die Zeitung` giống cái, Akkusativ không đổi → **eine** Zeitung.

**Câu 18** · `dien_khuyet`
- Đề: Điền mạo từ bất định: „Mein Opa isst jeden Morgen ___ Apfel.“
- Đáp án: einen
- Dịch: Ông tôi ăn một quả táo mỗi sáng.
- Giải thích: `der Apfel` giống đực, tân ngữ của `essen` → Akkusativ → **einen** Apfel.

**Câu 19** · `dien_khuyet`
- Đề: Điền mạo từ phủ định: „Wir haben ___ Auto.“ (không có xe)
- Đáp án: kein
- Dịch: Chúng tôi không có ô tô.
- Giải thích: `das Auto` giống trung → Akkusativ của `kein` không đổi → **kein** Auto.

**Câu 20** · `dien_khuyet`
- Đề: Điền mạo từ phủ định: „Sie brauchen ___ Tisch.“ (họ không cần cái bàn)
- Đáp án: keinen
- Dịch: Họ không cần cái bàn nào.
- Giải thích: `der Tisch` giống đực, Akkusativ → `kein` → **keinen** Tisch.

**Câu 21** · `dien_khuyet`
- Đề: Điền mạo từ bất định: „Ich suche ___ Lampe für mein Zimmer.“
- Đáp án: eine
- Dịch: Tôi tìm một chiếc đèn cho phòng của tôi.
- Giải thích: `die Lampe` giống cái → **eine** Lampe.

**Câu 22** · `dien_khuyet`
- Đề: Điền mạo từ sở hữu: „Du hast ein Fahrrad. ___ Fahrrad ist neu.“
- Đáp án: Dein
- Dịch: Bạn có một chiếc xe đạp. Chiếc xe đạp của bạn còn mới.
- Giải thích: Chủ sở hữu là `du` → `dein`; `das Fahrrad` giống trung → không thêm `e` → **Dein** Fahrrad.

**Câu 23** · `dien_khuyet`
- Đề: Điền mạo từ sở hữu: „Maria und Tom haben ein Haus. ___ Haus ist groß.“
- Đáp án: Ihr
- Dịch: Maria và Tom có một ngôi nhà. Ngôi nhà của họ rộng.
- Giải thích: Chủ sở hữu là `sie` (họ) → `ihr`; `das Haus` giống trung → **Ihr** Haus.

**Câu 24** · `dien_khuyet`
- Đề: Điền mạo từ sở hữu: „Ich habe zwei Schwestern. ___ Schwestern wohnen in Berlin.“
- Đáp án: Meine
- Dịch: Tôi có hai chị em gái. Các chị em gái của tôi sống ở Berlin.
- Giải thích: Chủ sở hữu là `ich` → `mein`; `die Schwestern` số nhiều → thêm `e` → **Meine** Schwestern.

**Câu 25** · `dien_khuyet`
- Đề: Điền mạo từ sở hữu: „Herr Weber, ist das ___ Tasche?“
- Đáp án: Ihre
- Dịch: Ông Weber, đây có phải túi của ông không?
- Giải thích: Gọi lịch sự `Sie` → `Ihr` (viết hoa); `die Tasche` giống cái → **Ihre** Tasche.

**Câu 26** · `dien_khuyet`
- Đề: Điền mạo từ sở hữu: „Wir haben einen Garten. ___ Garten ist schön.“
- Đáp án: Unser
- Dịch: Chúng tôi có một khu vườn. Khu vườn của chúng tôi đẹp.
- Giải thích: Chủ sở hữu là `wir` → `unser`; `der Garten` giống đực → **Unser** Garten.

**Câu 27** · `dien_khuyet`
- Đề: Điền tiền tố tách: „Wir rufen unsere Oma jeden Sonntag ___.“ (`anrufen`)
- Đáp án: an
- Dịch: Chủ nhật nào chúng tôi cũng gọi điện cho bà.
- Giải thích: `anrufen` tách thành `rufen … an`; tiền tố **an** đứng cuối câu.

**Câu 28** · `dien_khuyet`
- Đề: Chia động từ `abfahren`: „Der Bus ___ um 7:40 Uhr ab.“
- Đáp án: fährt
- Dịch: Xe buýt khởi hành lúc 7:40.
- Giải thích: Ngôi `er/sie/es` của `fahren` đổi `a → ä` → **fährt** … ab.

**Câu 29** · `dien_khuyet`
- Đề: Chia động từ `mitbringen`: „Du ___ heute Abend den Kuchen mit.“
- Đáp án: bringst
- Dịch: Tối nay bạn mang chiếc bánh theo nhé.
- Giải thích: Ngôi `du` → gốc `bring` + `-st` → **bringst** … mit.

**Câu 30** · `dien_khuyet`
- Đề: Chia `haben` ở Präteritum: „Mein Opa ___ früher einen Hund.“
- Đáp án: hatte
- Dịch: Trước đây ông tôi có một con chó.
- Giải thích: `früher` → quá khứ; `haben` ngôi `er` ở Präteritum là **hatte**.

**Câu 31** · `dien_khuyet`
- Đề: Chia `sein` ở Präteritum: „Ihr ___ gestern nicht in der Schule.“
- Đáp án: wart
- Dịch: Hôm qua các bạn không ở trường.
- Giải thích: `sein` ngôi `ihr` ở Präteritum là **wart**.

**Câu 32** · `dien_khuyet`
- Đề: Chia `haben` ở Präteritum: „Die Kinder ___ am Montag Fieber.“
- Đáp án: hatten
- Dịch: Thứ Hai bọn trẻ bị sốt.
- Giải thích: `die Kinder` = `sie` (họ) → Präteritum của `haben` là **hatten**.

---

#### NHÓM 3: DỊCH TỪ VIỆT → ĐỨC (`dich_nghia_vd` — Câu 33 → 38)

**Câu 33** · `dich_nghia_vd`
- Đề: Dịch sang tiếng Đức (kèm mạo từ): „bảo tàng“
- Đáp án: das Museum / Museum
- Dịch: bảo tàng = das Museum
- Giải thích: Bảo tàng là **das Museum** (số nhiều: `die Museen`).

**Câu 34** · `dich_nghia_vd`
- Đề: Dịch sang tiếng Đức (kèm mạo từ): „bức thư“
- Đáp án: der Brief / Brief
- Dịch: bức thư = der Brief
- Giải thích: Bức thư là **der Brief** (số nhiều: `die Briefe`).

**Câu 35** · `dich_nghia_vd`
- Đề: Dịch sang tiếng Đức (kèm mạo từ): „cái ô“
- Đáp án: der Regenschirm / Regenschirm
- Dịch: cái ô = der Regenschirm
- Giải thích: Cái ô là **der Regenschirm** (số nhiều: `die Regenschirme`).

**Câu 36** · `dich_nghia_vd`
- Đề: Dịch sang tiếng Đức (kèm mạo từ): „phòng ngủ“
- Đáp án: das Schlafzimmer / Schlafzimmer
- Dịch: phòng ngủ = das Schlafzimmer
- Giải thích: Phòng ngủ là **das Schlafzimmer** (số nhiều: `die Schlafzimmer`).

**Câu 37** · `dich_nghia_vd`
- Đề: Dịch sang tiếng Đức (kèm mạo từ): „cái tủ“
- Đáp án: der Schrank / Schrank
- Dịch: cái tủ = der Schrank
- Giải thích: Cái tủ là **der Schrank** (số nhiều: `die Schränke`).

**Câu 38** · `dich_nghia_vd`
- Đề: Dịch sang tiếng Đức (kèm mạo từ): „căn hộ“
- Đáp án: die Wohnung / Wohnung
- Dịch: căn hộ = die Wohnung
- Giải thích: Căn hộ là **die Wohnung** (số nhiều: `die Wohnungen`).

---

#### NHÓM 4: DỊCH TỪ / CÂU NGẮN ĐỨC → VIỆT (`dich_nghia_dv` — Câu 39 → 44)

**Câu 39** · `dich_nghia_dv`
- Đề: Dịch sang tiếng Việt: „abholen“
- Đáp án: đón / đón ai đó / đi đón
- Dịch: abholen = đón (ai đó)
- Giải thích: `abholen` = `ab` + `holen`, nghĩa là đón; ví dụ *Wir holen die Kinder ab.*

**Câu 40** · `dich_nghia_dv`
- Đề: Dịch sang tiếng Việt: „anfangen“
- Đáp án: bắt đầu
- Dịch: anfangen = bắt đầu
- Giải thích: `anfangen` (`fängt … an`) nghĩa là bắt đầu; ví dụ *Der Kurs fängt um neun Uhr an.*

**Câu 41** · `dich_nghia_dv`
- Đề: Dịch sang tiếng Việt: „aufhören“
- Đáp án: dừng / kết thúc / ngừng / dừng lại
- Dịch: aufhören = dừng lại, kết thúc
- Giải thích: `aufhören` (`hört … auf`) nghĩa là dừng, kết thúc; ví dụ *Das Fest hört um elf Uhr auf.*

**Câu 42** · `dich_nghia_dv`
- Đề: Dịch sang tiếng Việt: „mitbringen“
- Đáp án: mang theo / mang đến / mang theo cùng
- Dịch: mitbringen = mang theo
- Giải thích: `mitbringen` = `mit` + `bringen`, nghĩa là mang theo; ví dụ *Tom bringt Brot mit.*

**Câu 43** · `dich_nghia_dv`
- Đề: Dịch sang tiếng Việt: „halb drei“
- Đáp án: hai giờ rưỡi / 2 giờ rưỡi / 2:30 / hai giờ ba mươi / 2 giờ 30
- Dịch: halb drei = hai giờ rưỡi (2:30)
- Giải thích: `halb` + giờ kế tiếp: **halb drei** là nửa tiếng trước 3 giờ, tức 2:30.

**Câu 44** · `dich_nghia_dv`
- Đề: Dịch sang tiếng Việt: „Wo warst du gestern?“
- Đáp án: Hôm qua bạn đã ở đâu? / Hôm qua bạn ở đâu? / Bạn đã ở đâu hôm qua?
- Dịch: Hôm qua bạn đã ở đâu?
- Giải thích: `Wo warst du gestern?` dùng `sein` ngôi `du` ở Präteritum (**warst**) với `gestern`.

---

#### NHÓM 5: NỐI Ô (`noi_o` — Câu 45 → 52, mỗi bài 4 cặp)

**Câu 45** · `noi_o`
- Đề: Nối chủ ngữ với mạo từ sở hữu gốc. Cột trái: ich | du | wir | ihr. Cột phải: euer | mein | unser | dein.
- Đáp án: ich ↔ mein; du ↔ dein; wir ↔ unser; ihr ↔ euer
- Dịch: tôi – của tôi; bạn – của bạn; chúng tôi – của chúng tôi; các bạn – của các bạn.
- Giải thích: ich → **mein**, du → **dein**, wir → **unser**, ihr → **euer**.

**Câu 46** · `noi_o`
- Đề: Nối chủ sở hữu + danh từ với cụm đúng. Cột trái: ich + die Tochter | du + der Bruder | wir + die Kinder | ihr + das Haus.
- Đáp án: ich + die Tochter ↔ meine Tochter; du + der Bruder ↔ dein Bruder; wir + die Kinder ↔ unsere Kinder; ihr + das Haus ↔ euer Haus
- Dịch: con gái của tôi; anh trai của bạn; những đứa con của chúng tôi; ngôi nhà của các bạn.
- Giải thích: Giống cái và số nhiều thêm `e` (**meine** Tochter, **unsere** Kinder); giống đực và giống trung không thêm (**dein** Bruder, **euer** Haus).

**Câu 47** · `noi_o`
- Đề: Nối dạng Nominativ với dạng Akkusativ. Cột trái: ein Apfel | eine Suppe | ein Bild | ein Computer.
- Đáp án: ein Apfel ↔ einen Apfel; eine Suppe ↔ eine Suppe; ein Bild ↔ ein Bild; ein Computer ↔ einen Computer
- Dịch: một quả táo; một món súp; một bức tranh; một chiếc máy tính (ở Akkusativ).
- Giải thích: Chỉ giống đực đổi (`ein → einen`): **einen** Apfel, **einen** Computer; giống cái và giống trung giữ nguyên.

**Câu 48** · `noi_o`
- Đề: Nối động từ + ngôi với dạng chia (kèm tiền tố). Cột trái: anrufen + ich | abholen + du | mitbringen + er | einkaufen + wir.
- Đáp án: anrufen + ich ↔ rufe … an; abholen + du ↔ holst … ab; mitbringen + er ↔ bringt … mit; einkaufen + wir ↔ kaufen … ein
- Dịch: tôi gọi điện; bạn đón; anh ấy mang theo; chúng tôi mua sắm.
- Giải thích: Động từ gốc chia theo ngôi (**rufe, holst, bringt, kaufen**) và tiền tố (an, ab, mit, ein) đứng cuối câu.

**Câu 49** · `noi_o`
- Đề: Nối động từ tách với nghĩa tiếng Việt. Cột trái: anfangen | aufhören | abholen | einkaufen.
- Đáp án: anfangen ↔ bắt đầu; aufhören ↔ kết thúc; abholen ↔ đón; einkaufen ↔ mua sắm
- Dịch: bắt đầu; kết thúc; đón; mua sắm.
- Giải thích: **anfangen** = bắt đầu, **aufhören** = kết thúc, **abholen** = đón, **einkaufen** = mua sắm.

**Câu 50** · `noi_o`
- Đề: Nối giờ với cách đọc thông dụng (informell). Cột trái: 8:15 | 8:30 | 8:45 | 8:50.
- Đáp án: 8:15 ↔ Viertel nach acht; 8:30 ↔ halb neun; 8:45 ↔ Viertel vor neun; 8:50 ↔ zehn vor neun
- Dịch: tám giờ mười lăm; tám giờ rưỡi; tám giờ bốn mươi lăm; tám giờ năm mươi.
- Giải thích: 8:30 = **halb neun**; 8:45 = **Viertel vor neun**; 8:50 = **zehn vor neun**; 8:15 = **Viertel nach acht**.

**Câu 51** · `noi_o`
- Đề: Nối giờ với cách đọc chính thức (formell). Cột trái: 10:05 | 14:30 | 18:45 | 23:10.
- Đáp án: 10:05 ↔ zehn Uhr fünf; 14:30 ↔ vierzehn Uhr dreißig; 18:45 ↔ achtzehn Uhr fünfundvierzig; 23:10 ↔ dreiundzwanzig Uhr zehn
- Dịch: mười giờ năm phút; mười bốn giờ ba mươi; mười tám giờ bốn mươi lăm; hai mươi ba giờ mười.
- Giải thích: Cách chính thức đọc **số giờ 24h + Uhr + số phút**: **vierzehn Uhr dreißig**, **achtzehn Uhr fünfundvierzig**…

**Câu 52** · `noi_o`
- Đề: Nối ngôi với dạng Präteritum đúng. Cột trái: du (haben) | ihr (sein) | wir (sein) | ich (haben).
- Đáp án: du (haben) ↔ hattest; ihr (sein) ↔ wart; wir (sein) ↔ waren; ich (haben) ↔ hatte
- Dịch: bạn có (quá khứ); các bạn đã ở; chúng tôi đã ở; tôi có (quá khứ).
- Giải thích: du + haben → **hattest**; ihr + sein → **wart**; wir + sein → **waren**; ich + haben → **hatte**.

---

#### NHÓM 6: ĐIỀN 2 CHỖ TRỐNG TẠO CÂU (`dien_tao_cau` — Câu 53 → 62)

**Câu 53** · `dien_tao_cau`
- Đề: Điền 2 từ: `Mein Bruder [1] seine Freundin am Bahnhof [2].` (`abholen`)
- Đáp án: [1] holt; [2] ab
- Dịch: Anh trai tôi đón bạn gái của anh ấy ở nhà ga.
- Giải thích: `abholen` tách: động từ gốc **holt** (ngôi `er`, vị trí 2) và tiền tố **ab** ở cuối câu → *holt … ab*.

**Câu 54** · `dien_tao_cau`
- Đề: Điền 2 từ: `Der Kurs [1] um 9 Uhr [2].` (`anfangen`)
- Đáp án: [1] fängt; [2] an
- Dịch: Khóa học bắt đầu lúc 9 giờ.
- Giải thích: `anfangen`: ngôi `er/sie/es` đổi `a → ä` → **fängt**; tiền tố **an** đứng cuối câu.

**Câu 55** · `dien_tao_cau`
- Đề: Điền 2 từ: `[1] du morgen Brot [2]?` (`einkaufen`)
- Đáp án: [1] Kaufst; [2] ein
- Dịch: Ngày mai bạn có đi mua bánh mì không?
- Giải thích: Câu hỏi Ja/Nein: động từ đứng đầu, ngôi `du` → **Kaufst**; tiền tố **ein** ở cuối câu.

**Câu 56** · `dien_tao_cau`
- Đề: Điền 2 từ: `Ihr [1] heute Abend Getränke [2].` (`mitbringen`)
- Đáp án: [1] bringt; [2] mit
- Dịch: Tối nay các bạn mang đồ uống theo nhé.
- Giải thích: Ngôi `ihr` → gốc `bring` + `-t` = **bringt**; tiền tố **mit** ở cuối câu.

**Câu 57** · `dien_tao_cau`
- Đề: Điền 2 từ: `Lan hat [1] Bruder, und [2] Bruder wohnt in Köln.`
- Đáp án: [1] einen; [2] ihr
- Dịch: Lan có một người anh trai, và anh trai của cô ấy sống ở Köln.
- Giải thích: `der Bruder` giống đực, Akkusativ → **einen**; chủ sở hữu là Lan (cô ấy → `ihr`), `der Bruder` giống đực → **ihr** Bruder.

**Câu 58** · `dien_tao_cau`
- Đề: Điền 2 từ: `Wir haben [1] Garten. [2] Garten ist klein.`
- Đáp án: [1] einen; [2] Unser
- Dịch: Chúng tôi có một khu vườn. Khu vườn của chúng tôi nhỏ.
- Giải thích: `der Garten` giống đực, tân ngữ của `haben` → **einen**; chủ sở hữu `wir` → **Unser** Garten.

**Câu 59** · `dien_tao_cau`
- Đề: Điền 2 từ: `Gestern [1] ich zu Hause, aber meine Eltern [2] im Urlaub.`
- Đáp án: [1] war; [2] waren
- Dịch: Hôm qua tôi ở nhà, nhưng bố mẹ tôi đi nghỉ.
- Giải thích: `ich` → **war**; `meine Eltern` (số nhiều) → **waren**.

**Câu 60** · `dien_tao_cau`
- Đề: Điền 2 từ: `Am Samstag [1] wir viel Arbeit, und [2] ihr frei?`
- Đáp án: [1] hatten; [2] hattet
- Dịch: Thứ Bảy chúng tôi có nhiều việc, còn các bạn có được nghỉ không?
- Giải thích: `wir` → **hatten**; `ihr` → **hattet** (haben ở Präteritum).

**Câu 61** · `dien_tao_cau`
- Đề: Điền 2 từ: `Der Zug fährt um 16:30 Uhr, also um [1] [2].` (cách nói thông dụng)
- Đáp án: [1] halb; [2] fünf
- Dịch: Tàu chạy lúc 16:30, tức là lúc bốn rưỡi chiều.
- Giải thích: 16:30 = 4:30 chiều → nửa tiếng trước 5 giờ → **halb fünf**.

**Câu 62** · `dien_tao_cau`
- Đề: Điền 2 từ: `Es ist 9:45. Es ist [1] [2] zehn.` (cách nói thông dụng)
- Đáp án: [1] Viertel / viertel; [2] vor
- Dịch: Bây giờ là 9:45, tức là mười giờ kém mười lăm.
- Giải thích: 9:45 còn 15 phút nữa đến 10 giờ → **Viertel vor** zehn.

---

#### NHÓM 7: NGHE `de-DE` VÀ ĐIỀN TỪ (`nghe_dien` — Câu 63 → 72)

**Câu 63** · `nghe_dien`
- Audio: Meine Tochter schreibt einen Brief.
- Đề: Meine Tochter schreibt ___ Brief.
- Đáp án: einen
- Dịch: Con gái tôi viết một bức thư.
- Giải thích: `der Brief` giống đực, tân ngữ của `schreiben` → Akkusativ → **einen** Brief.

**Câu 64** · `nghe_dien`
- Audio: Wir besuchen morgen ein Museum in Berlin.
- Đề: Wir besuchen morgen ___ Museum in Berlin.
- Đáp án: ein
- Dịch: Ngày mai chúng tôi tham quan một bảo tàng ở Berlin.
- Giải thích: `das Museum` giống trung → Akkusativ không đổi → **ein** Museum.

**Câu 65** · `nghe_dien`
- Audio: Unsere Küche ist modern und sauber.
- Đề: ___ Küche ist modern und sauber.
- Đáp án: Unsere
- Dịch: Nhà bếp của chúng tôi hiện đại và sạch sẽ.
- Giải thích: Chủ sở hữu `wir` → `unser`; `die Küche` giống cái → thêm `e` → **Unsere** Küche.

**Câu 66** · `nghe_dien`
- Audio: Euer Hund ist sehr lieb.
- Đề: ___ Hund ist sehr lieb.
- Đáp án: Euer
- Dịch: Con chó của các bạn rất ngoan.
- Giải thích: Chủ sở hữu `ihr` → `euer`; `der Hund` giống đực → không thêm `e` → **Euer** Hund.

**Câu 67** · `nghe_dien`
- Audio: Der Unterricht fängt um Viertel nach neun an.
- Đề: Der Unterricht fängt um Viertel nach neun ___.
- Đáp án: an
- Dịch: Giờ học bắt đầu lúc chín giờ mười lăm.
- Giải thích: `anfangen` tách; tiền tố **an** đứng cuối câu.

**Câu 68** · `nghe_dien`
- Audio: Holst du mich um halb sieben ab?
- Đề: Holst du mich um halb sieben ___?
- Đáp án: ab
- Dịch: Bạn đón tôi lúc sáu giờ rưỡi nhé?
- Giải thích: `abholen` tách: **Holst** du mich … **ab**; `halb sieben` = 6:30.

**Câu 69** · `nghe_dien`
- Audio: Gestern waren wir im Kino.
- Đề: Gestern ___ wir im Kino.
- Đáp án: waren
- Dịch: Hôm qua chúng tôi đã ở rạp chiếu phim.
- Giải thích: `gestern` → Präteritum; `wir` + `sein` → **waren**.

**Câu 70** · `nghe_dien`
- Audio: Hattest du am Montag Unterricht?
- Đề: ___ du am Montag Unterricht?
- Đáp án: Hattest
- Dịch: Thứ Hai bạn có giờ học không?
- Giải thích: Câu hỏi Ja/Nein: động từ đứng đầu; `du` + `haben` Präteritum → **Hattest**.

**Câu 71** · `nghe_dien`
- Audio: Es ist Viertel vor zwölf.
- Đề: Es ist ___ vor zwölf.
- Đáp án: Viertel / viertel
- Dịch: Bây giờ là mười hai giờ kém mười lăm (11:45).
- Giải thích: **Viertel vor** zwölf = còn 15 phút nữa đến 12 giờ, tức 11:45.

**Câu 72** · `nghe_dien`
- Audio: Das Konzert endet um dreiundzwanzig Uhr dreißig.
- Đề: Das Konzert endet um ___ Uhr dreißig.
- Đáp án: dreiundzwanzig
- Dịch: Buổi hòa nhạc kết thúc lúc 23:30.
- Giải thích: 23 giờ đọc là **dreiundzwanzig** (đơn vị trước, hàng chục sau).

---

#### NHÓM 8: DỊCH CÂU VIỆT → ĐỨC (`dich_cau_vd` — Câu 73 → 80)

**Câu 73** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „Anh ấy mua một cái bàn.“
- Đáp án: Er kauft einen Tisch.
- Dịch: Anh ấy mua một cái bàn.
- Giải thích: `der Tisch` giống đực, tân ngữ Akkusativ → **Er kauft einen Tisch.**

**Câu 74** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „Tối nay chúng tôi xem một bộ phim.“
- Đáp án: Heute Abend sehen wir einen Film. / Wir sehen heute Abend einen Film.
- Dịch: Tối nay chúng tôi xem một bộ phim.
- Giải thích: `der Film` giống đực → **einen Film**; nếu `heute Abend` đứng đầu thì động từ `sehen` vẫn ở vị trí 2. Câu đúng: **Heute Abend sehen wir einen Film.**

**Câu 75** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „Bạn gái của tôi có một con mèo.“
- Đáp án: Meine Freundin hat eine Katze.
- Dịch: Bạn gái của tôi có một con mèo.
- Giải thích: `die Freundin` giống cái → **meine** Freundin; `die Katze` giống cái → **eine Katze**. Câu đúng: **Meine Freundin hat eine Katze.**

**Câu 76** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „Căn phòng của các bạn rất sáng.“ (các bạn = ihr)
- Đáp án: Euer Zimmer ist sehr hell.
- Dịch: Căn phòng của các bạn rất sáng.
- Giải thích: Chủ sở hữu `ihr` → `euer`; `das Zimmer` giống trung → không thêm `e` → **Euer Zimmer ist sehr hell.**

**Câu 77** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „Mỗi tối tôi gọi điện cho bà của tôi.“
- Đáp án: Ich rufe meine Oma jeden Abend an. / Jeden Abend rufe ich meine Oma an.
- Dịch: Mỗi tối tôi gọi điện cho bà của tôi.
- Giải thích: `anrufen` tách → **rufe … an**; `die Oma` giống cái → **meine Oma**. Câu đúng: **Ich rufe meine Oma jeden Abend an.**

**Câu 78** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „Buổi hòa nhạc bắt đầu lúc tám giờ.“
- Đáp án: Das Konzert fängt um acht Uhr an. / Um acht Uhr fängt das Konzert an.
- Dịch: Buổi hòa nhạc bắt đầu lúc tám giờ.
- Giải thích: `anfangen` → **fängt … an**; giờ dùng `um`: **um acht Uhr**. Câu đúng: **Das Konzert fängt um acht Uhr an.**

**Câu 79** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „Hôm qua bạn có thời gian không?“ (bạn = du)
- Đáp án: Hattest du gestern Zeit?
- Dịch: Hôm qua bạn có thời gian không?
- Giải thích: `gestern` → Präteritum; `du` + `haben` → **Hattest du gestern Zeit?**

**Câu 80** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „Hôm qua các bạn ở trường.“ (các bạn = ihr)
- Đáp án: Gestern wart ihr in der Schule. / Ihr wart gestern in der Schule.
- Dịch: Hôm qua các bạn ở trường.
- Giải thích: `ihr` + `sein` ở Präteritum → **wart**; nếu `gestern` đứng đầu thì `wart` ở vị trí 2. Câu đúng: **Gestern wart ihr in der Schule.**

---

#### NHÓM 9: DỊCH CÂU ĐỨC → VIỆT (`dich_cau_dv` — Câu 81 → 88)

**Câu 81** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Ich brauche einen Kuli und ein Buch.“
- Đáp án: Tôi cần một cây bút bi và một quyển sách. / Tôi cần một chiếc bút bi và một cuốn sách.
- Dịch: Tôi cần một cây bút bi và một quyển sách.
- Giải thích: `brauchen` + Akkusativ: **einen Kuli** (`der Kuli`, m) và **ein Buch** (`das Buch`, n).

**Câu 82** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Sein Haus hat keinen Garten.“
- Đáp án: Nhà của anh ấy không có vườn. / Ngôi nhà của anh ấy không có khu vườn nào.
- Dịch: Nhà của anh ấy không có vườn.
- Giải thích: **Sein** Haus = nhà của anh ấy; **keinen Garten** = không có vườn (`der Garten`, Akk).

**Câu 83** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Unsere Eltern holen die Kinder um 17 Uhr ab.“
- Đáp án: Bố mẹ chúng tôi đón bọn trẻ lúc 17 giờ. / Bố mẹ chúng tôi đón bọn trẻ lúc năm giờ chiều.
- Dịch: Bố mẹ chúng tôi đón bọn trẻ lúc 17 giờ.
- Giải thích: `abholen` tách (**holen … ab**); **Unsere** Eltern = bố mẹ của chúng tôi.

**Câu 84** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Wann fängt der Deutschkurs an? — Um Viertel nach acht.“
- Đáp án: Khi nào khóa học tiếng Đức bắt đầu? — Lúc tám giờ mười lăm. / Khi nào lớp tiếng Đức bắt đầu? — Lúc tám giờ mười lăm.
- Dịch: Khi nào khóa học tiếng Đức bắt đầu? — Lúc tám giờ mười lăm.
- Giải thích: `anfangen` (**fängt … an**); **Viertel nach acht** = 8:15.

**Câu 85** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Am Sonntag waren wir im Park. Die Kinder hatten viel Spaß.“
- Đáp án: Chủ nhật chúng tôi ở công viên. Bọn trẻ đã rất vui. / Vào Chủ nhật chúng tôi đã ở công viên. Bọn trẻ rất vui.
- Dịch: Chủ nhật chúng tôi ở công viên. Bọn trẻ đã rất vui.
- Giải thích: **waren** (`wir` + `sein`, quá khứ) và **hatten** (`die Kinder` + `haben`, quá khứ); `viel Spaß haben` = rất vui.

**Câu 86** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Ihr Mann arbeitet im Büro. Er kommt um halb sieben nach Hause.“
- Đáp án: Chồng của cô ấy làm việc ở văn phòng. Anh ấy về nhà lúc sáu giờ rưỡi. / Chồng của bà ấy làm việc ở văn phòng. Anh ấy về nhà lúc sáu giờ rưỡi.
- Dịch: Chồng của cô ấy làm việc ở văn phòng. Anh ấy về nhà lúc sáu giờ rưỡi.
- Giải thích: **Ihr** Mann = chồng của cô ấy (`der Mann` giống đực); **halb sieben** = 6:30.

**Câu 87** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Deine Schwester hat einen Computer, aber sie braucht noch eine Tasche.“
- Đáp án: Em gái của bạn có một chiếc máy tính nhưng cô ấy vẫn cần một cái túi. / Chị gái của bạn có một chiếc máy tính nhưng cô ấy vẫn cần một cái túi.
- Dịch: Em gái của bạn có một chiếc máy tính nhưng cô ấy vẫn cần một cái túi.
- Giải thích: **Deine** Schwester (`die Schwester` giống cái → thêm `e`); **einen Computer** (m, Akk) và **eine Tasche** (f).

**Câu 88** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Wo wart ihr am Samstag? Hattet ihr frei?“
- Đáp án: Thứ Bảy các bạn đã ở đâu? Các bạn có được nghỉ không? / Vào thứ Bảy các bạn ở đâu? Các bạn có được nghỉ không?
- Dịch: Thứ Bảy các bạn đã ở đâu? Các bạn có được nghỉ không?
- Giải thích: **wart** (`ihr` + `sein`) và **Hattet** (`ihr` + `haben`) ở Präteritum; `frei haben` = được nghỉ.

---

#### NHÓM 10: SẮP XẾP TỪ THÀNH CÂU (`sap_xep_cau` — Câu 89 → 98)

**Câu 89** · `sap_xep_cau`
- Đề: Sắp xếp: [ruft | Meine Mutter | ihre Schwester | an]
- Đáp án: Meine Mutter ruft ihre Schwester an.
- Dịch: Mẹ tôi gọi điện cho chị / em gái của bà.
- Giải thích: Công thức `S + V + … + Tiền tố`: **Meine Mutter ruft ihre Schwester an.**

**Câu 90** · `sap_xep_cau`
- Đề: Sắp xếp: [holen | Wir | die Kinder | von der Schule | ab]
- Đáp án: Wir holen die Kinder von der Schule ab.
- Dịch: Chúng tôi đón bọn trẻ từ trường.
- Giải thích: Tiền tố `ab` ở cuối: **Wir holen die Kinder von der Schule ab.**

**Câu 91** · `sap_xep_cau`
- Đề: Sắp xếp: [Kauft | ihr | heute | Obst | ein]
- Đáp án: Kauft ihr heute Obst ein?
- Dịch: Hôm nay các bạn có đi mua trái cây không?
- Giải thích: Câu hỏi Ja/Nein: động từ đứng đầu, tiền tố `ein` ở cuối: **Kauft ihr heute Obst ein?**

**Câu 92** · `sap_xep_cau`
- Đề: Sắp xếp: [bringt | Anna | einen Salat | mit]
- Đáp án: Anna bringt einen Salat mit.
- Dịch: Anna mang theo một món salad.
- Giải thích: **Anna bringt einen Salat mit.** (`mit` ở cuối câu; `einen Salat`: `der Salat` giống đực, Akk).

**Câu 93** · `sap_xep_cau`
- Đề: Sắp xếp: [hört | um 22 Uhr | Das Fest | auf]
- Đáp án: Das Fest hört um 22 Uhr auf. / Um 22 Uhr hört das Fest auf.
- Dịch: Lễ hội kết thúc lúc 22 giờ.
- Giải thích: **Das Fest hört um 22 Uhr auf.** Nếu trạng ngữ giờ đứng đầu, `hört` vẫn ở vị trí 2.

**Câu 94** · `sap_xep_cau`
- Đề: Sắp xếp: [hat | Euer Haus | keinen Garten]
- Đáp án: Euer Haus hat keinen Garten.
- Dịch: Nhà của các bạn không có vườn.
- Giải thích: **Euer** Haus (giống trung, không thêm `e`) + `hat` + **keinen Garten** (`der Garten`, Akk). Câu đúng: **Euer Haus hat keinen Garten.**

**Câu 95** · `sap_xep_cau`
- Đề: Sắp xếp: [ist | Eure Wohnung | groß und hell]
- Đáp án: Eure Wohnung ist groß und hell.
- Dịch: Căn hộ của các bạn rộng và sáng.
- Giải thích: `die Wohnung` giống cái → **Eure** Wohnung; `ist` ở vị trí 2. Câu đúng: **Eure Wohnung ist groß und hell.**

**Câu 96** · `sap_xep_cau`
- Đề: Sắp xếp: [waren | Wir | gestern | in der Stadt]
- Đáp án: Wir waren gestern in der Stadt. / Gestern waren wir in der Stadt.
- Dịch: Hôm qua chúng tôi ở trong thành phố.
- Giải thích: **Wir waren gestern in der Stadt.** Với `gestern` đứng đầu: *Gestern waren wir …*

**Câu 97** · `sap_xep_cau`
- Đề: Sắp xếp: [hatte | Der Chef | am Dienstag | viel Stress]
- Đáp án: Der Chef hatte am Dienstag viel Stress. / Am Dienstag hatte der Chef viel Stress.
- Dịch: Thứ Ba sếp bị rất căng thẳng.
- Giải thích: **Der Chef hatte am Dienstag viel Stress.** `hatte` ở vị trí 2.

**Câu 98** · `sap_xep_cau`
- Đề: Sắp xếp: [fängt | um halb neun | Der Film | an]
- Đáp án: Der Film fängt um halb neun an. / Um halb neun fängt der Film an.
- Dịch: Bộ phim bắt đầu lúc tám giờ rưỡi.
- Giải thích: **Der Film fängt um halb neun an.** (`halb neun` = 8:30; `an` cuối câu).

---

#### NHÓM 11: PHÂN LOẠI `der / die / das` (`phan_loai_giong` — Câu 99 → 102)

**Câu 99** · `phan_loai_giong`
- Đề: Xếp 4 danh từ vào đúng mạo từ: Film | Wohnung | Haus | Schrank
- Đáp án: Film = der; Wohnung = die; Haus = das; Schrank = der
- Dịch: bộ phim; căn hộ; ngôi nhà; cái tủ.
- Giải thích: **der Film**, **die Wohnung** (đuôi `-ung` → giống cái), **das Haus**, **der Schrank**.

**Câu 100** · `phan_loai_giong`
- Đề: Xếp 4 danh từ vào đúng mạo từ: Brief | Suppe | Bett | Kuli
- Đáp án: Brief = der; Suppe = die; Bett = das; Kuli = der
- Dịch: bức thư; món súp; cái giường; bút bi.
- Giải thích: **der Brief**, **die Suppe** (đuôi `-e` thường giống cái), **das Bett**, **der Kuli**.

**Câu 101** · `phan_loai_giong`
- Đề: Xếp 4 danh từ vào đúng mạo từ: Küche | Museum | Apfel | Tochter
- Đáp án: Küche = die; Museum = das; Apfel = der; Tochter = die
- Dịch: nhà bếp; bảo tàng; quả táo; con gái.
- Giải thích: **die Küche**, **das Museum** (đuôi `-um` → giống trung), **der Apfel**, **die Tochter**.

**Câu 102** · `phan_loai_giong`
- Đề: Xếp 4 danh từ vào đúng mạo từ: Party | Konzert | Computer | Zimmer
- Đáp án: Party = die; Konzert = das; Computer = der; Zimmer = das
- Dịch: bữa tiệc; buổi hòa nhạc; máy tính; căn phòng.
- Giải thích: **die Party**, **das Konzert**, **der Computer**, **das Zimmer**.

---

#### NHÓM 12: TÌM LỖI VÀ SỬA CÂU (`tim_loi_sai` — Câu 103 → 112)

**Câu 103** · `tim_loi_sai`
- Đề: Câu sai: „Er kauft ein Hund.“ Hãy sửa lại.
- Đáp án: Er kauft einen Hund.
- Dịch: Anh ấy mua một con chó.
- Giải thích: Lỗi **mạo từ Akkusativ**: `der Hund` giống đực → **einen Hund**. Câu đúng: **Er kauft einen Hund.**

**Câu 104** · `tim_loi_sai`
- Đề: Câu sai: „Ich rufe an meine Oma.“ Hãy sửa lại.
- Đáp án: Ich rufe meine Oma an.
- Dịch: Tôi gọi điện cho bà của tôi.
- Giải thích: Lỗi **vị trí tiền tố**: `an` phải ở cuối câu → **Ich rufe meine Oma an.**

**Câu 105** · `tim_loi_sai`
- Đề: Câu sai: „Meine Wohnung sind sehr groß.“ Hãy sửa lại.
- Đáp án: Meine Wohnung ist sehr groß.
- Dịch: Căn hộ của tôi rất rộng.
- Giải thích: Lỗi **chia động từ**: `die Wohnung` là số ít → **ist** (không phải `sind`). Câu đúng: **Meine Wohnung ist sehr groß.**

**Câu 106** · `tim_loi_sai`
- Đề: Câu sai: „Das ist Maria. Sein Tochter ist fünf.“ Hãy sửa lại.
- Đáp án: Das ist Maria. Ihre Tochter ist fünf.
- Dịch: Đây là Maria. Con gái của cô ấy năm tuổi.
- Giải thích: Lỗi **mạo từ sở hữu**: chủ sở hữu là nữ → `ihr`, và `die Tochter` giống cái → **Ihre** Tochter. Câu đúng: **Das ist Maria. Ihre Tochter ist fünf.**

**Câu 107** · `tim_loi_sai`
- Đề: Câu sai: „Ich lese eine Buch.“ Hãy sửa lại.
- Đáp án: Ich lese ein Buch.
- Dịch: Tôi đọc một quyển sách.
- Giải thích: Lỗi **giống**: `das Buch` giống trung → **ein Buch**. Câu đúng: **Ich lese ein Buch.**

**Câu 108** · `tim_loi_sai`
- Đề: Câu sai: „Wo sind euer Kinder?“ Hãy sửa lại.
- Đáp án: Wo sind eure Kinder?
- Dịch: Con cái của các bạn đâu?
- Giải thích: Lỗi **đuôi sở hữu**: `die Kinder` là số nhiều → thêm `e` và bỏ `e` giữa → **eure** Kinder. Câu đúng: **Wo sind eure Kinder?**

**Câu 109** · `tim_loi_sai`
- Đề: Câu sai: „Am Montag warst du Fieber.“ Hãy sửa lại.
- Đáp án: Am Montag hattest du Fieber.
- Dịch: Thứ Hai bạn bị sốt.
- Giải thích: Lỗi **chọn động từ**: "bị sốt" = `Fieber haben` → **hattest** (không dùng `warst`). Câu đúng: **Am Montag hattest du Fieber.**

**Câu 110** · `tim_loi_sai`
- Đề: Câu sai: „Ihr hattet gestern krank.“ Hãy sửa lại.
- Đáp án: Ihr wart gestern krank.
- Dịch: Hôm qua các bạn bị ốm.
- Giải thích: Lỗi **chọn động từ**: "bị ốm" = `krank sein` → **wart** (không dùng `hattet`). Câu đúng: **Ihr wart gestern krank.**

**Câu 111** · `tim_loi_sai`
- Đề: Câu sai: „Der Kurs fängt um neun Uhr.“ Hãy sửa lại.
- Đáp án: Der Kurs fängt um neun Uhr an.
- Dịch: Khóa học bắt đầu lúc chín giờ.
- Giải thích: Lỗi **thiếu tiền tố**: `anfangen` cần tiền tố **an** ở cuối câu → **Der Kurs fängt um neun Uhr an.**

**Câu 112** · `tim_loi_sai`
- Đề: Câu sai: „Es ist 8:30 Uhr, also halb acht.“ Hãy sửa lại.
- Đáp án: Es ist 8:30 Uhr, also halb neun.
- Dịch: Bây giờ là 8:30, tức là tám giờ rưỡi.
- Giải thích: Lỗi **đọc giờ**: `halb` + giờ **kế tiếp** → 8:30 = **halb neun**. Câu đúng: **Es ist 8:30 Uhr, also halb neun.**

---

#### NHÓM 13: ĐỌC HIỂU ĐÚNG / SAI — RICHTIG / FALSCH (`dung_sai` — Câu 113 → 118)

**Đoạn văn A** (hiển thị phía trên Câu 113–115):
> *„Lan und ihr Bruder Minh wohnen in Köln. Ihre Wohnung hat zwei Zimmer und eine Küche. Sein Zimmer ist hell, aber ihr Zimmer ist dunkel. Jeden Morgen um Viertel nach sieben ruft Lan ihre Mutter an. Danach kauft sie Brot ein.“*
> **Dịch:** *„Lan và anh trai Minh của cô sống ở Köln. Căn hộ của họ có hai phòng và một nhà bếp. Phòng của anh ấy thì sáng, nhưng phòng của cô ấy thì tối. Mỗi sáng lúc bảy giờ mười lăm Lan gọi điện cho mẹ. Sau đó cô ấy đi mua bánh mì.“*

**Câu 113** · `dung_sai`
- Đề: Mệnh đề: „Lan und Minh haben ein Haus.“
- Đáp án: Falsch
- Dịch: Lan và Minh có một ngôi nhà.
- Giải thích: **Falsch** — đoạn văn nói họ có một **Wohnung** (căn hộ) với hai phòng, không phải một ngôi nhà.

**Câu 114** · `dung_sai`
- Đề: Mệnh đề: „Lan ruft ihre Mutter um 7:15 Uhr an.“
- Đáp án: Richtig
- Dịch: Lan gọi điện cho mẹ lúc 7:15.
- Giải thích: **Richtig** — *Viertel nach sieben* = 7:15, và Lan **ruft** ihre Mutter **an**.

**Câu 115** · `dung_sai`
- Đề: Mệnh đề: „Lans Zimmer ist hell.“
- Đáp án: Falsch
- Dịch: Phòng của Lan sáng.
- Giải thích: **Falsch** — *Sein Zimmer ist hell* (phòng của Minh sáng), còn *ihr Zimmer ist dunkel* (phòng của Lan tối).

**Đoạn văn B** (hiển thị phía trên Câu 116–118):
> *„Gestern war Samstag. Wir waren den ganzen Tag zu Hause. Mein Vater hatte keine Arbeit, und meine Schwester hatte Besuch. Um halb vier war ihre Freundin da. Wir hatten viel Spaß.“*
> **Dịch:** *„Hôm qua là thứ Bảy. Cả ngày chúng tôi ở nhà. Bố tôi không phải đi làm, và chị tôi có khách. Lúc ba giờ rưỡi bạn của chị ấy đến. Chúng tôi đã rất vui.“*

**Câu 116** · `dung_sai`
- Đề: Mệnh đề: „Der Vater hatte gestern Arbeit.“
- Đáp án: Falsch
- Dịch: Hôm qua người bố có việc làm.
- Giải thích: **Falsch** — đoạn văn viết *Mein Vater hatte keine Arbeit*: bố **không** có việc (không phải đi làm).

**Câu 117** · `dung_sai`
- Đề: Mệnh đề: „Die Freundin war um 3:30 Uhr da.“
- Đáp án: Richtig
- Dịch: Người bạn có mặt lúc 3:30.
- Giải thích: **Richtig** — *Um halb vier war ihre Freundin da*; `halb vier` = 3:30.

**Câu 118** · `dung_sai`
- Đề: Mệnh đề: „Die Familie war gestern im Kino.“
- Đáp án: Falsch
- Dịch: Hôm qua cả gia đình ở rạp phim.
- Giải thích: **Falsch** — *Wir waren den ganzen Tag zu Hause*: cả gia đình ở **nhà**.

---

#### NHÓM 14: SẮP XẾP HỘI THOẠI (`hoi_thoai_sap_xep` — Câu 119 → 122)

**Câu 119** · `hoi_thoai_sap_xep`
- Đề: Sắp xếp các lượt lời thành hội thoại đúng (web xáo trộn khi hiển thị). Tình huống: hỏi thăm hôm qua.
- Thứ tự đúng:
  1. A: „Hallo Tim, wo warst du gestern?“ — Chào Tim, hôm qua bạn ở đâu?
  2. B: „Ich war bei meinem Opa. Er war krank.“ — Mình ở nhà ông mình. Ông bị ốm.
  3. A: „Oh, hatte er Fieber?“ — Ồ, ông có bị sốt không?
  4. B: „Ja, aber heute ist er wieder gesund.“ — Có, nhưng hôm nay ông đã khỏe lại.
  5. A: „Das freut mich!“ — Mình mừng quá!
- Đáp án: 1 → 2 → 3 → 4 → 5
- Dịch: (dịch từng lượt như trên)
- Giải thích: Hỏi (**wo warst du**) → trả lời (**war**) → hỏi tiếp (**hatte er Fieber**) → trả lời → phản hồi. Thứ tự 1 → 2 → 3 → 4 → 5.

**Câu 120** · `hoi_thoai_sap_xep`
- Đề: Sắp xếp các lượt lời thành hội thoại đúng. Tình huống: chuẩn bị bữa tiệc.
- Thứ tự đúng:
  1. Mai: „Hallo Jan, die Party fängt um acht Uhr an.“ — Chào Jan, bữa tiệc bắt đầu lúc tám giờ.
  2. Jan: „Wer holt Oma ab?“ — Ai đón bà?
  3. Mai: „Mein Bruder holt sie um halb acht ab.“ — Anh trai mình đón bà lúc bảy giờ rưỡi.
  4. Jan: „Gut. Ich kaufe noch Getränke ein.“ — Tốt. Mình đi mua thêm đồ uống.
  5. Mai: „Und bringst du einen Kuchen mit?“ — Và bạn có mang bánh theo không?
  6. Jan: „Na klar!“ — Dĩ nhiên rồi!
- Đáp án: 1 → 2 → 3 → 4 → 5 → 6
- Dịch: (dịch từng lượt như trên)
- Giải thích: Thông báo giờ tiệc → hỏi ai đón bà → trả lời → phân công mua đồ → hỏi mang bánh → đồng ý. Thứ tự 1 → 2 → 3 → 4 → 5 → 6.

**Câu 121** · `hoi_thoai_sap_xep`
- Đề: Sắp xếp các lượt lời thành hội thoại đúng. Tình huống: hỏi giờ.
- Thứ tự đúng:
  1. A: „Entschuldigung, wie spät ist es?“ — Xin lỗi, mấy giờ rồi ạ?
  2. B: „Es ist zwanzig nach drei.“ — Ba giờ hai mươi.
  3. A: „Danke! Um wie viel Uhr fängt der Film an?“ — Cảm ơn! Bộ phim bắt đầu lúc mấy giờ?
  4. B: „Um halb vier.“ — Lúc ba giờ rưỡi.
  5. A: „Dann habe ich noch zehn Minuten. Danke!“ — Vậy tôi còn mười phút. Cảm ơn!
- Đáp án: 1 → 2 → 3 → 4 → 5
- Dịch: (dịch từng lượt như trên)
- Giải thích: Hỏi giờ → trả lời (3:20) → hỏi giờ chiếu → trả lời (3:30) → tính còn 10 phút. Thứ tự 1 → 2 → 3 → 4 → 5.

**Câu 122** · `hoi_thoai_sap_xep`
- Đề: Sắp xếp các lượt lời thành hội thoại đúng. Tình huống: mua ba lô.
- Thứ tự đúng:
  1. Verkäufer: „Guten Tag! Kann ich Ihnen helfen?“ — Chào ngài! Tôi có thể giúp gì ạ?
  2. Frau Kim: „Ja, ich suche einen Rucksack für meine Tochter.“ — Vâng, tôi tìm một chiếc ba lô cho con gái tôi.
  3. Verkäufer: „Hier haben wir einen Rucksack. Er kostet vierzig Euro.“ — Ở đây chúng tôi có một chiếc ba lô. Nó giá bốn mươi euro.
  4. Frau Kim: „Gut. Ich nehme ihn. Meine Tochter braucht ihn heute.“ — Tốt. Tôi lấy nó. Con gái tôi cần nó hôm nay.
  5. Verkäufer: „Das macht vierzig Euro, bitte.“ — Tổng cộng bốn mươi euro ạ.
  6. Frau Kim: „Hier, bitte.“ — Của ngài đây.
- Đáp án: 1 → 2 → 3 → 4 → 5 → 6
- Dịch: (dịch từng lượt như trên)
- Giải thích: Chào hỏi → nêu nhu cầu → giới thiệu và báo giá → quyết định mua → báo tổng tiền → đưa tiền. Thứ tự 1 → 2 → 3 → 4 → 5 → 6.

---

#### NHÓM 15: 🆕 PHÂN LOẠI NOMINATIV / AKKUSATIV (`phan_loai_cach` — Câu 123 → 128)
Mỗi câu gồm **4 hàng**; xác định cụm **in đậm** là **Nominativ** (chủ ngữ) hay **Akkusativ** (tân ngữ). Đúng khi cả 4 hàng đúng.

**Câu 123** · `phan_loai_cach`
- Đề: a) „**Der Lehrer** liest ein Buch.“ · b) „Der Lehrer liest **ein Buch**.“ · c) „Wir sehen **einen Film**.“ · d) „**Meine Schwester** schreibt einen Brief.“
- Đáp án: a) Nominativ; b) Akkusativ; c) Akkusativ; d) Nominativ
- Dịch: a) Thầy giáo đọc một quyển sách. b) (như a) c) Chúng tôi xem một bộ phim. d) Chị gái tôi viết một bức thư.
- Giải thích: a) `Wer liest?` → Der Lehrer = **Nominativ**. b) `Was liest er?` → ein Buch = **Akkusativ**. c) `Was sehen wir?` → einen Film = **Akkusativ**. d) `Wer schreibt?` → Meine Schwester = **Nominativ**.

**Câu 124** · `phan_loai_cach`
- Đề: a) „Du brauchst **eine Jacke**.“ · b) „**Das Kind** isst einen Apfel.“ · c) „Das Kind isst **einen Apfel**.“ · d) „**Unsere Eltern** besuchen ein Museum.“
- Đáp án: a) Akkusativ; b) Nominativ; c) Akkusativ; d) Nominativ
- Dịch: a) Bạn cần một chiếc áo khoác. b) Đứa trẻ ăn một quả táo. c) (như b) d) Bố mẹ chúng tôi tham quan một bảo tàng.
- Giải thích: a) `Was brauchst du?` → eine Jacke = **Akkusativ**. b) `Wer isst?` → Das Kind = **Nominativ**. c) `Was isst das Kind?` → einen Apfel = **Akkusativ**. d) `Wer besucht?` → Unsere Eltern = **Nominativ**.

**Câu 125** · `phan_loai_cach`
- Đề: a) „**Der Hund** ist sehr groß.“ · b) „Ich habe **einen Hund**.“ · c) „**Ihr Haus** hat einen Garten.“ · d) „Sie hat **keinen Garten**.“
- Đáp án: a) Nominativ; b) Akkusativ; c) Nominativ; d) Akkusativ
- Dịch: a) Con chó rất to. b) Tôi có một con chó. c) Nhà của họ có một khu vườn. d) Cô ấy không có vườn.
- Giải thích: a) chủ ngữ của `ist` → **Nominativ**. b) tân ngữ của `haben` → **Akkusativ**. c) `Wer hat einen Garten?` → Ihr Haus = **Nominativ**. d) `Was hat sie nicht?` → keinen Garten = **Akkusativ**.

**Câu 126** · `phan_loai_cach`
- Đề: a) „Heute kauft **Tom** einen Computer.“ · b) „Heute kauft Tom **einen Computer**.“ · c) „**Der Computer** ist neu.“ · d) „Er braucht **kein Handy**.“
- Đáp án: a) Nominativ; b) Akkusativ; c) Nominativ; d) Akkusativ
- Dịch: a) Hôm nay Tom mua một chiếc máy tính. b) (như a) c) Chiếc máy tính còn mới. d) Anh ấy không cần điện thoại.
- Giải thích: a) `Wer kauft?` → Tom = **Nominativ**. b) `Was kauft Tom?` → einen Computer = **Akkusativ**. c) chủ ngữ của `ist` → **Nominativ**. d) `kein Handy` là tân ngữ của `braucht` → **Akkusativ** (giống trung nên hình thức không đổi, nhưng chức năng vẫn là Akkusativ).

**Câu 127** · `phan_loai_cach`
- Đề: a) „**Euer Zimmer** ist hell.“ · b) „Ihr habt **ein Zimmer**.“ · c) „**Wir** besuchen unsere Oma.“ · d) „Wir besuchen **unsere Oma**.“
- Đáp án: a) Nominativ; b) Akkusativ; c) Nominativ; d) Akkusativ
- Dịch: a) Phòng của các bạn sáng. b) Các bạn có một căn phòng. c) Chúng tôi thăm bà của chúng tôi. d) (như c)
- Giải thích: a) chủ ngữ → **Nominativ**. b) tân ngữ của `haben` → **Akkusativ**. c) `Wer besucht?` → Wir = **Nominativ**. d) `Wen besuchen wir?` → unsere Oma = **Akkusativ** (giống cái nên hình thức giống Nominativ).

**Câu 128** · `phan_loai_cach`
- Đề: a) „**Die Party** fängt um acht Uhr an.“ · b) „Die Freunde holen **Lan** ab.“ · c) „**Die Freunde** holen Lan ab.“ · d) „Tom bringt **eine Pizza** mit.“
- Đáp án: a) Nominativ; b) Akkusativ; c) Nominativ; d) Akkusativ
- Dịch: a) Bữa tiệc bắt đầu lúc tám giờ. b) Những người bạn đón Lan. c) (như b) d) Tom mang theo một chiếc pizza.
- Giải thích: a) `Wer fängt an?` → Die Party = **Nominativ**. b) `Wen holen die Freunde ab?` → Lan = **Akkusativ**. c) `Wer holt ab?` → Die Freunde = **Nominativ**. d) `Was bringt Tom mit?` → eine Pizza = **Akkusativ**.

---

#### NHÓM 16: 🆕 VIẾT LẠI CÂU VỚI ĐỘNG TỪ TÁCH (`viet_lai_dong_tu_tach` — Câu 129 → 136)

**Câu 129** · `viet_lai_dong_tu_tach`
- Đề: Viết thành câu hoàn chỉnh: `anrufen` — du / deine Oma / heute
- Đáp án: Du rufst deine Oma heute an. / Heute rufst du deine Oma an.
- Dịch: Hôm nay bạn gọi điện cho bà của bạn.
- Giải thích: Ngôi `du` → **rufst**; tiền tố **an** xuống cuối câu: *Du rufst deine Oma heute an.*

**Câu 130** · `viet_lai_dong_tu_tach`
- Đề: Viết thành câu hoàn chỉnh: `abholen` — wir / die Kinder / um 15 Uhr
- Đáp án: Wir holen die Kinder um 15 Uhr ab. / Um 15 Uhr holen wir die Kinder ab.
- Dịch: Chúng tôi đón bọn trẻ lúc 15 giờ.
- Giải thích: Ngôi `wir` → **holen**; tiền tố **ab** ở cuối: *Wir holen die Kinder um 15 Uhr ab.*

**Câu 131** · `viet_lai_dong_tu_tach`
- Đề: Viết thành câu hoàn chỉnh: `einkaufen` — ihr / am Samstag / im Supermarkt
- Đáp án: Ihr kauft am Samstag im Supermarkt ein. / Am Samstag kauft ihr im Supermarkt ein.
- Dịch: Thứ Bảy các bạn đi mua sắm ở siêu thị.
- Giải thích: Ngôi `ihr` → **kauft**; tiền tố **ein** ở cuối: *Ihr kauft am Samstag im Supermarkt ein.*

**Câu 132** · `viet_lai_dong_tu_tach`
- Đề: Viết thành câu hoàn chỉnh: `mitbringen` — er / seine Gitarre
- Đáp án: Er bringt seine Gitarre mit.
- Dịch: Anh ấy mang theo cây đàn guitar của anh ấy.
- Giải thích: Ngôi `er` → **bringt**; `die Gitarre` giống cái → **seine** Gitarre; tiền tố **mit** ở cuối: *Er bringt seine Gitarre mit.*

**Câu 133** · `viet_lai_dong_tu_tach`
- Đề: Viết thành câu hoàn chỉnh: `anfangen` — die Party / am Freitag / um zehn Uhr
- Đáp án: Die Party fängt am Freitag um zehn Uhr an. / Am Freitag fängt die Party um zehn Uhr an.
- Dịch: Bữa tiệc bắt đầu vào thứ Sáu lúc mười giờ.
- Giải thích: Ngôi `sie` (số ít, die Party) → **fängt** (`a → ä`); tiền tố **an** ở cuối: *Die Party fängt am Freitag um zehn Uhr an.*

**Câu 134** · `viet_lai_dong_tu_tach`
- Đề: Viết thành câu hoàn chỉnh: `aufhören` — der Regen / am Abend
- Đáp án: Der Regen hört am Abend auf. / Am Abend hört der Regen auf.
- Dịch: Mưa tạnh vào buổi tối.
- Giải thích: Ngôi `er` (der Regen) → **hört**; tiền tố **auf** ở cuối: *Der Regen hört am Abend auf.*

**Câu 135** · `viet_lai_dong_tu_tach`
- Đề: Viết thành câu hoàn chỉnh: `aufmachen` — Frau Kim / die Tür
- Đáp án: Frau Kim macht die Tür auf.
- Dịch: Bà Kim mở cửa.
- Giải thích: Ngôi `sie` (Frau Kim) → **macht**; tiền tố **auf** ở cuối: *Frau Kim macht die Tür auf.*

**Câu 136** · `viet_lai_dong_tu_tach`
- Đề: Viết thành câu hoàn chỉnh: `zumachen` — ich / das Fenster
- Đáp án: Ich mache das Fenster zu.
- Dịch: Tôi đóng cửa sổ.
- Giải thích: Ngôi `ich` → **mache**; tiền tố **zu** ở cuối: *Ich mache das Fenster zu.*

---

#### NHÓM 17: 🆕 NHÌN ĐỒNG HỒ CHỌN CÁCH ĐỌC (`dong_ho_chon_gio` — Câu 137 → 142)
Hiển thị **đồng hồ kim (SVG)** và **đồng hồ số**; 4 lựa chọn là cách đọc tiếng Đức.

**Câu 137** · `dong_ho_chon_gio`
- Đề: Đồng hồ hiện **09:20**. Chọn cách đọc thông dụng (informell).
- Lựa chọn: A. zwanzig nach neun | B. zwanzig vor neun | C. halb zehn | D. Viertel nach neun
- Đáp án: A. zwanzig nach neun
- Dịch: Chín giờ hai mươi.
- Giải thích: 20 phút **sau** 9 giờ → **zwanzig nach neun** (cũng có thể nói *zehn vor halb zehn*).

**Câu 138** · `dong_ho_chon_gio`
- Đề: Đồng hồ hiện **14:45**. Chọn cách đọc thông dụng (informell).
- Lựa chọn: A. Viertel nach zwei | B. Viertel vor zwei | C. Viertel vor drei | D. halb drei
- Đáp án: C. Viertel vor drei
- Dịch: Hai giờ bốn mươi lăm chiều (ba giờ kém mười lăm).
- Giải thích: 14:45 = 2:45 → còn 15 phút nữa đến 3 giờ → **Viertel vor drei**.

**Câu 139** · `dong_ho_chon_gio`
- Đề: Đồng hồ hiện **06:35**. Chọn cách đọc thông dụng (informell).
- Lựa chọn: A. fünf nach halb sieben | B. fünf vor halb sieben | C. fünfundzwanzig nach sechs | D. halb sechs
- Đáp án: A. fünf nach halb sieben
- Dịch: Sáu giờ ba mươi lăm.
- Giải thích: 6:30 là *halb sieben*, thêm 5 phút → **fünf nach halb sieben** (cũng có thể nói *fünfundzwanzig vor sieben*).

**Câu 140** · `dong_ho_chon_gio`
- Đề: Đồng hồ hiện **18:50**. Chọn cách đọc chính thức (formell).
- Lựa chọn: A. achtzehn Uhr fünfzig | B. achtzehn Uhr fünfzehn | C. fünf Uhr achtzehn | D. zwanzig nach sechs
- Đáp án: A. achtzehn Uhr fünfzig
- Dịch: Mười tám giờ năm mươi.
- Giải thích: Cách chính thức đọc 24 giờ + phút: **achtzehn Uhr fünfzig**.

**Câu 141** · `dong_ho_chon_gio`
- Đề: Đồng hồ hiện **12:30**. Chọn cách đọc thông dụng (informell).
- Lựa chọn: A. halb eins | B. halb zwölf | C. zwölf Uhr drei | D. halb zwei
- Đáp án: A. halb eins
- Dịch: Mười hai giờ rưỡi.
- Giải thích: `halb` + giờ kế tiếp: sau 12 giờ là 1 giờ → **halb eins** (đứng một mình dùng `eins`).

**Câu 142** · `dong_ho_chon_gio`
- Đề: Đồng hồ hiện **22:05**. Chọn cách đọc thông dụng (informell).
- Lựa chọn: A. fünf nach zehn | B. fünf vor zehn | C. zehn nach fünf | D. zweiundzwanzig Uhr fünfzig
- Đáp án: A. fünf nach zehn
- Dịch: Hai mươi hai giờ năm phút (mười giờ năm phút tối).
- Giải thích: 22:05 = 10:05 tối → 5 phút **sau** 10 giờ → **fünf nach zehn**.

---

#### NHÓM 18: 🆕 VIẾT GIỜ BẰNG CHỮ (`viet_gio_bang_chu` — Câu 143 → 150)
Đồng hồ số hiện giờ cần đọc; người học gõ cách đọc bằng chữ theo yêu cầu (`informell` hoặc `formell`).

**Câu 143** · `viet_gio_bang_chu`
- Đề: Đồng hồ hiện **07:45**. Viết cách đọc thông dụng (informell).
- Đáp án: Viertel vor acht / viertel vor acht
- Dịch: Bảy giờ bốn mươi lăm (tám giờ kém mười lăm).
- Giải thích: 7:45 còn 15 phút nữa đến 8 giờ → **Viertel vor acht**.

**Câu 144** · `viet_gio_bang_chu`
- Đề: Đồng hồ hiện **11:30**. Viết cách đọc thông dụng (informell).
- Đáp án: halb zwölf
- Dịch: Mười một giờ rưỡi.
- Giải thích: `halb` + giờ kế tiếp (12) → **halb zwölf**.

**Câu 145** · `viet_gio_bang_chu`
- Đề: Đồng hồ hiện **15:10**. Viết cách đọc thông dụng (informell).
- Đáp án: zehn nach drei
- Dịch: Ba giờ mười phút chiều.
- Giải thích: 15:10 = 3:10 chiều → **zehn nach drei**.

**Câu 146** · `viet_gio_bang_chu`
- Đề: Đồng hồ hiện **08:25**. Viết cách đọc thông dụng (informell).
- Đáp án: fünf vor halb neun / fünfundzwanzig nach acht
- Dịch: Tám giờ hai mươi lăm.
- Giải thích: 8:25 là 5 phút trước 8:30 → **fünf vor halb neun**; hoặc 25 phút sau 8 giờ → **fünfundzwanzig nach acht**.

**Câu 147** · `viet_gio_bang_chu`
- Đề: Đồng hồ hiện **13:00**. Viết cách đọc chính thức (formell).
- Đáp án: dreizehn Uhr
- Dịch: Mười ba giờ (một giờ chiều).
- Giải thích: Giờ chẵn chính thức: số giờ 24h + `Uhr` → **dreizehn Uhr**.

**Câu 148** · `viet_gio_bang_chu`
- Đề: Đồng hồ hiện **19:35**. Viết cách đọc chính thức (formell).
- Đáp án: neunzehn Uhr fünfunddreißig
- Dịch: Mười chín giờ ba mươi lăm.
- Giải thích: **neunzehn** (19) + **Uhr** + **fünfunddreißig** (35). Câu đúng: **neunzehn Uhr fünfunddreißig**

**Câu 149** · `viet_gio_bang_chu`
- Đề: Đồng hồ hiện **21:15**. Viết cách đọc chính thức (formell).
- Đáp án: einundzwanzig Uhr fünfzehn
- Dịch: Hai mươi mốt giờ mười lăm.
- Giải thích: **einundzwanzig** (21) + **Uhr** + **fünfzehn** (15). Câu đúng: **einundzwanzig Uhr fünfzehn**

**Câu 150** · `viet_gio_bang_chu`
- Đề: Đồng hồ hiện **01:30**. Viết cách đọc chính thức (formell).
- Đáp án: ein Uhr dreißig
- Dịch: Một giờ ba mươi (một giờ rưỡi).
- Giải thích: Trước `Uhr` dùng **ein** (không phải `eins`) → **ein Uhr dreißig**.

---

## PHẦN 4: BỘ SINH ĐỀ NGẪU NHIÊN VÔ HẠN & DỮ LIỆU NGUỒN CHUẨN (`SINGLE SOURCE OF TRUTH`)

### 4.1. Mục tiêu và nguyên tắc
Màn hình bài tập có khu vực **"Luyện Phản Xạ Ngẫu Nhiên Không Giới Hạn"** với nút **"Đổi bộ đề ngẫu nhiên mới"** (giữ nguyên cơ chế, cách tính EXP và bộ lọc dạng bài như các bài trước). Nội dung ngẫu nhiên của Bài 14 do các Engine dưới đây sinh ra, theo các nguyên tắc:
1. **Một nguồn dữ liệu duy nhất:** mọi câu lấy từ các bảng ở mục 4.2 và các bảng ở Phần 1. **Cấm** sinh dạng từ bằng cách suy diễn ngoài các hàm đã đặc tả.
2. **Đề, đáp án, dịch nghĩa, giải thích và voice cùng sinh ra từ MỘT đối tượng** (`question object`).
3. **Mỗi bộ đề ngẫu nhiên** gồm 150 câu theo **đúng phân bổ 18 dạng** của bảng 3.1; **không có hai câu trùng nhau** (so khớp sau khi chuẩn hóa chữ hoa/thường, dấu câu, khoảng trắng); **không trùng với 150 câu cố định** và **không trùng câu của các bài trước**. Trùng thì bốc lại tối đa 20 lần, vẫn trùng thì đổi mẫu câu.
4. **Hạt giống (`seed`)** được lưu cùng bộ đề để tái hiện lỗi.
5. **Không sinh câu mơ hồ:** câu có nhiều đáp án đúng phải liệt kê **đủ** vào `accepted_answers` (đặc biệt giờ có nhiều cách đọc, và câu có trạng ngữ đứng đầu).
6. **Không sinh câu vô nghĩa** (ví dụ *„Ich esse einen Computer.“*): chỉ ghép động từ với danh từ theo bảng ghép cặp `VERB_NOUN_PAIRS` (A7).
7. Mạo từ sở hữu chỉ ở Nominativ, hoặc Akkusativ của danh từ f/n/PL. **Cấm** sinh `meinen/deinen/seinen/ihren/unseren/euren`.

### 4.2. DỮ LIỆU NGUỒN CHUẨN (Phụ lục A)
#### A1. `NOUN_POOL` — giống và số nhiều
Lấy từ bảng lexikon ở Phần 1.2 (50 danh từ) cộng thêm: `der Hund (die Hunde)`, `die Katze (die Katzen)`, `die Freundin (die Freundinnen)`, `der Freund (die Freunde)`, `der Bruder (die Brüder)`, `die Schwester (die Schwestern)`, `die Oma (die Omas)`, `der Opa (die Opas)`, `die Mutter (die Mütter)`, `der Vater (die Väter)`, `die Gitarre (die Gitarren)`, `der Salat (die Salate)`, `die Pizza (die Pizzen)`, `das Handy (die Handys)`, `das Licht (die Lichter)`, `die Tür (die Türen)`, `das Fenster (die Fenster)`, `das Brot (die Brote)`, `das Obst (nur Sg.)`, `der Unterricht (nur Sg.)`, `der Kurs (die Kurse)`, `der Zug (die Züge)`, `der Bus (die Busse)`. Mỗi từ có trường `gender ∈ {m, f, n, pl}`.

#### A2. `POSSESSIVE` — mạo từ sở hữu (Nominativ)
```python
POSS_BASE = {"ich": "mein", "du": "dein", "er": "sein", "sie_f": "ihr", "es": "sein",
             "wir": "unser", "ihr": "euer", "sie_pl": "ihr", "Sie": "Ihr"}

def possessive(owner, gender):          # Nominativ (và Akkusativ của f / n / pl)
    base = POSS_BASE[owner]
    if gender in ("f", "pl"):
        return "eure" if base == "euer" else base + "e"
    return base                           # m, n: không thêm đuôi
# possessive("ich","f") -> "meine"; possessive("ihr","f") -> "eure"; possessive("wir","pl") -> "unsere"
# possessive("sie_f","m") -> "ihr"; possessive("Sie","f") -> "Ihre"
```

#### A3. `ARTICLES` — Nominativ ↔ Akkusativ
```python
AKK_DEF   = {"m": "den",   "f": "die",   "n": "das",  "pl": "die"}
AKK_INDEF = {"m": "einen", "f": "eine",  "n": "ein"}
AKK_NEG   = {"m": "keinen","f": "keine", "n": "kein", "pl": "keine"}
```
Quy tắc: chỉ `m` đổi so với Nominativ (`der→den`, `ein→einen`, `kein→keinen`).

#### A4. `SEPARABLE` — 20 động từ tách (Phần 1.1) và hàm chia
```python
IRREG = {   # đổi nguyên âm ở du / er-sie-es (ihr KHÔNG đổi): (gốc du, gốc er)
    "fangen": ("fäng", "fäng"), "fahren": ("fähr", "fähr"), "sehen": ("sieh", "sieh"),
    "lesen": ("lies", "lies"),  "laden": ("läd", "läd"),
}
def _du_regular(stem):                       # ngôi du với gốc thường
    if stem.endswith(("s", "ß", "z", "x")): return stem + "t"     # gốc kết thúc s/ß/z/x: chỉ thêm -t
    if stem.endswith(("d", "t")):           return stem + "est"   # arbeit -> arbeitest
    return stem + "st"
def _t_form(stem):                           # er/sie/es và ihr với gốc thường
    return stem + ("et" if stem.endswith(("d", "t")) else "t")

def conj_separable(prefix, base, person):   # person: ich, du, er, wir, ihr, sie
    stem = base[:-2] if base.endswith("en") else base[:-1]
    if person == "ich":   v = stem + "e"
    elif person == "wir" or person == "sie": v = base
    elif person == "ihr": v = _t_form(stem)                          # ihr KHÔNG đổi nguyên âm
    elif base in IRREG:
        gd, ge = IRREG[base]
        v = (gd + "t" if gd.endswith(("s", "ß", "z", "x")) else gd + "st") if person == "du" else ge + "t"
    else:
        v = _du_regular(stem) if person == "du" else _t_form(stem)
    return v, prefix                                                  # (động từ chia, tiền tố cuối câu)
```
> Kiểm tra bắt buộc: `conj_separable("an","rufen","du") == ("rufst","an")`; `("an","fangen","er") == ("fängt","an")`; `("ein","laden","du") == ("lädst","ein")`; `("ein","laden","ihr") == ("ladet","ein")`; `("fern","sehen","er") == ("sieht","fern")`; `("ab","fahren","ihr") == ("fahrt","ab")`; `("vor","lesen","du") == ("liest","vor")`; `("vor","lesen","ihr") == ("lest","vor")`.

#### A5. `PRAETERITUM` (haben / sein)
```python
HABEN_PRAET = {"ich":"hatte","du":"hattest","er":"hatte","wir":"hatten","ihr":"hattet","sie":"hatten"}
SEIN_PRAET  = {"ich":"war","du":"warst","er":"war","wir":"waren","ihr":"wart","sie":"waren"}
```
Câu mẫu: `haben` đi với `{Fieber, Urlaub, Zeit, Arbeit, Unterricht, Spaß, Stress, Besuch, frei}`; `sein` đi với `{krank, müde, zu Hause, im Büro, im Kino, in der Schule, im Park, in der Stadt}`. Luôn kèm dấu hiệu quá khứ (`gestern, letzte Woche, am Montag, früher, am Abend…`). **Không dùng** `gestern` với Präsens.

#### A6. `TIME` — hàm đọc giờ (dùng cho đề, đáp án, 🔊 và kiểm thử)
```python
ONES = ["null","ein","zwei","drei","vier","fünf","sechs","sieben","acht","neun","zehn","elf","zwölf",
        "dreizehn","vierzehn","fünfzehn","sechzehn","siebzehn","achtzehn","neunzehn"]
TENS = {20:"zwanzig",30:"dreißig",40:"vierzig",50:"fünfzig"}

def num_words(n):                         # 0 <= n <= 59 ; 1 -> "ein"
    if n < 20: return ONES[n]
    t, u = (n // 10) * 10, n % 10
    return TENS[t] if u == 0 else ONES[u] + "und" + TENS[t]

def hour_word(h, standalone):             # 1 -> "ein" trước Uhr, "eins" khi đứng một mình
    return ("eins" if standalone else "ein") if h == 1 else num_words(h)

def time_formell(h, m):                   # h: 0..23, m: bội số của 5 (0..55)
    hh = "null" if h == 0 else hour_word(h, False)
    return f"{hh} Uhr" if m == 0 else f"{hh} Uhr {num_words(m)}"

def time_informell_variants(h, m):        # trả về LIST: biến thể đầu tiên là chuẩn
    h12, n12 = (h % 12) or 12, ((h + 1) % 12) or 12
    cur, nxt = hour_word(h12, True), hour_word(n12, True)
    full = hour_word(h12, False) + " Uhr"
    return {0: [full], 5: [f"fünf nach {cur}"], 10: [f"zehn nach {cur}"], 15: [f"Viertel nach {cur}"],
            20: [f"zwanzig nach {cur}", f"zehn vor halb {nxt}"],
            25: [f"fünf vor halb {nxt}", f"fünfundzwanzig nach {cur}"],
            30: [f"halb {nxt}"],
            35: [f"fünf nach halb {nxt}", f"fünfundzwanzig vor {nxt}"],
            40: [f"zwanzig vor {nxt}", f"zehn nach halb {nxt}"],
            45: [f"Viertel vor {nxt}"], 50: [f"zehn vor {nxt}"], 55: [f"fünf vor {nxt}"]}[m]
```
**Bảng kiểm bắt buộc (phải khớp tuyệt đối):**
| Giờ | `time_formell` | `time_informell_variants` |
| :-: | :--- | :--- |
| 01:30 | ein Uhr dreißig | halb zwei |
| 04:55 | vier Uhr fünfundfünfzig | fünf vor fünf |
| 06:10 | sechs Uhr zehn | zehn nach sechs |
| 09:20 | neun Uhr zwanzig | zwanzig nach neun / zehn vor halb zehn |
| 03:45 | drei Uhr fünfundvierzig | Viertel vor vier |
| 07:25 | sieben Uhr fünfundzwanzig | fünf vor halb acht / fünfundzwanzig nach sieben |
| 08:35 | acht Uhr fünfunddreißig | fünf nach halb neun / fünfundzwanzig vor neun |
| 12:30 | zwölf Uhr dreißig | halb eins |
| 00:15 | null Uhr fünfzehn | Viertel nach zwölf |
| 13:00 | dreizehn Uhr | ein Uhr |

> 🔊 Voice đọc giờ: lấy **biến thể đầu tiên** (`[0]`) hoặc `time_formell`. Tuyệt đối không đọc chữ số.

#### A7. `VERB_NOUN_PAIRS` — ghép động từ Akkusativ với danh từ hợp nghĩa
| Động từ | Danh từ hợp lệ |
| :--- | :--- |
| lesen | Buch, Zeitung, Brief, Heft |
| sehen | Film, Foto, Bild |
| kaufen | Haus, Fahrrad, Auto, Tisch, Stuhl, Lampe, Rucksack, Tasche, Computer, Käse, Brot, Kuchen, Apfel |
| schreiben | Brief |
| brauchen | Regenschirm, Heft, Kuli, Tasche, Schrank, Bett, Computer, Stuhl, Lampe |
| besuchen | Museum, Oma, Opa, Freund, Freundin |
| suchen | Bild, Lampe, Stuhl, Tasche, Rucksack, Kuli, Heft |
| haben | Garten, Auto, Fahrrad, Computer, Hund, Katze, Bruder, Schwester, Termin |
| essen | Apfel, Suppe, Kuchen, Käse, Brot |
| nehmen | Suppe, Kuchen, Apfel, Tasche |
| machen | Foto, Salat |

### 4.3. CÁC ENGINE SINH ĐỀ
| Mã | Tên | Sinh ra dạng bài | Đặc tả và ràng buộc (BẮT BUỘC) |
| :-: | :--- | :--- | :--- |
| **E1** | **Akkusativ Builder** | `trac_nghiem`, `dien_khuyet`, `dien_tao_cau`, `nghe_dien`, `dich_cau_vd`, `dich_cau_dv`, `sap_xep_cau`, `tim_loi_sai` | Chọn chủ ngữ (9 ngôi, xoay đều) + động từ + danh từ theo **A7**; chia động từ **đúng ngôi** (lưu ý bất quy tắc `lesen/sehen/essen/nehmen/haben`); mạo từ theo **A3** (`ein/kein/der-die-das`). Chỉ giống đực đổi. Cấm câu vô nghĩa. |
| **E2** | **Possessiv Builder** | `trac_nghiem`, `dien_khuyet`, `noi_o`, `nghe_dien`, `dich_cau_*`, `sap_xep_cau`, `tim_loi_sai` | Chủ sở hữu (9, phân biệt `sie_f / sie_pl / Sie`) × danh từ (m/f/n/PL) → cụm theo **`possessive()`**. Khung: `{Poss N} + haben + Akk`, `{Poss N} + ist/sind + tính từ vị ngữ` (`groß, klein, neu, alt, hell, dunkel, schön, teuer, modern, sauber, gemütlich`). `sein/sind` chia theo **danh từ bị sở hữu**. Cấm Akkusativ giống đực. |
| **E3** | **Trennbar Builder** | `dien_khuyet`, `dien_tao_cau`, `nghe_dien`, `viet_lai_dong_tu_tach`, `sap_xep_cau`, `tim_loi_sai`, `dich_cau_*` | 20 động từ ở Phần 1.1 + hàm **`conj_separable`**. Khung: khẳng định, trạng ngữ đứng đầu, câu hỏi Ja/Nein, câu hỏi W-Frage. Tiền tố **luôn cuối câu**. `accepted_answers` phải gồm **mọi trật tự hợp lệ** (trạng ngữ đảo đầu). |
| **E4** | **Präteritum Builder** | `trac_nghiem`, `dien_khuyet`, `dien_tao_cau`, `nghe_dien`, `dich_cau_*`, `tim_loi_sai`, `noi_o` | Ngôi × (`haben` / `sein`) × cụm từ ở **A5**, luôn kèm dấu hiệu quá khứ. Câu `sie` (họ) → `hatten/waren`. Đảm bảo `Fieber haben` / `krank sein` đúng động từ. |
| **E5** | **Uhrzeit Builder** | `trac_nghiem` (đọc giờ), `dien_tao_cau` (giờ), `nghe_dien` (giờ), `dong_ho_chon_gio`, `viet_gio_bang_chu`, `noi_o` | `h ∈ [0,23]`, `m ∈ {0,5,…,55}`, chế độ `formell`/`informell`. Đáp án và `accepted_answers` từ **A6**. `dong_ho_chon_gio`: 1 đáp án đúng + 3 đáp án nhiễu **tự kiểm tra không trùng bất kỳ biến thể hợp lệ nào** của cùng giờ (ví dụ nhiễu: dùng `halb` + giờ hiện tại thay vì giờ kế tiếp; đảo `nach ↔ vor`; lệch giờ ±1; đọc phút sai). Đồng hồ kim vẽ đúng vị trí kim. |
| **E6** | **Case Classifier** | `phan_loai_cach` | Mỗi hàng sinh từ một mẫu có **siêu dữ liệu** (chủ ngữ → `Nom`, tân ngữ → `Akk`); xác định nhãn từ siêu dữ liệu, **không đoán**. Mỗi bộ 4 hàng có **ít nhất 1 Nom và 1 Akk**. |
| **E7** | **Dialogue Orderer** | `hoi_thoai_sap_xep` | Lấy 4 hội thoại cố định (câu 119–122) và hội thoại mẫu theo khung (chào hỏi → câu hỏi → trả lời → kết thúc). Xáo trộn **khác** thứ tự gốc. Giờ trong hội thoại đọc bằng chữ khi 🔊. |
| **E8** | **Arena Extension** | Đấu trường | **Thêm** (không thay thế) 20 câu hỗn hợp Bài 14 (5 Akkusativ, 5 sở hữu, 4 tách động từ, 3 Präteritum, 3 Uhrzeit) vào kho Đấu trường, giữ nguyên toàn bộ câu cũ. |

---

## PHẦN 5: KIỂM THỬ TOÀN DIỆN & QA ZERO-BUG (`verify_lesson14_qa.py`)

> **Yêu cầu bắt buộc:** Sau khi code xong, Antigravity IDE phải **viết và chạy** `verify_lesson14_qa.py` (hoặc `pytest` tương đương), **sửa mọi lỗi** cho đến khi toàn bộ test đạt, rồi **dán báo cáo** theo mẫu mục 5.5. **Không được báo "xong" khi chưa chạy.**

### 5.1. Bảng đối chiếu: lỗi cũ → kiểm tra tự động
| # | Lỗi đã từng gặp | Kiểm tra tự động (phải đạt) |
| :-: | :--- | :--- |
| 1 | Dịch sai nghĩa | Mọi câu có phần `Dịch` không rỗng; bản dịch chứa từ khóa nghĩa của danh từ / động từ chính (từ điển `KEYWORDS_VI`: `Museum → bảo tàng`, `Brief → thư`, `anrufen → gọi`, `abholen → đón`, `halb → rưỡi`…); câu `Präteritum` có *"đã/hôm qua/trước/…"*. Rà soát thủ công 30 câu ngẫu nhiên. |
| 2 | Thiếu phần dịch | Quét thẻ từ vựng, động từ, đoạn văn, bảng lý thuyết, 150 câu: không còn trường `*_vi` rỗng. |
| 3 | Dịch / đáp án không liên quan đề | `Giải thích` **chứa chuỗi đáp án** (chuẩn hóa); ghép đáp án vào `display_sentence` → khớp `audio_text` (với `nghe_dien`). |
| 4 | Voice thiếu / sai | Mọi nút 🔊 có `speak_text` không rỗng; không chứa `[_→↔€°\[\]/]`, **chữ số** (giờ phải đọc bằng chữ), emoji, ký tự tiếng Việt có dấu; câu điền khuyết đọc **câu đã điền đủ**; giờ đọc qua `time_formell` / `time_informell_variants[0]`. |
| 5 | Ví dụ không khớp thẻ từ | Mỗi thẻ danh từ: `example_de` chứa **lemma hoặc số nhiều**; thẻ động từ tách: ví dụ chứa **một dạng chia** của gốc động từ đó. |
| 6 | Giải thích sai đáp án | Kiểm tra chéo bằng hàm: giống danh từ (A1), mạo từ Akk (A3), mạo từ sở hữu (A2), động từ tách (A4), Präteritum (A5), giờ (A6). |
| 7 | Câu hỏi trùng nhau | `len(set(normalize(q))) == 150`; so sánh thêm với toàn bộ câu của các bài trước. |
| 8 | **Giờ đọc sai** (`eins Uhr`, `halb` nhầm giờ) | `test_time_answers`: tính lại mọi đáp án giờ bằng **A6** và so với đáp án trong dữ liệu; `halb` luôn dùng **giờ kế tiếp**; trước `Uhr` luôn là `ein`. |
| 9 | **Sai mạo từ Akkusativ** | `test_akk_articles`: mọi cụm `ein/einen/eine/kein/keinen/keine + Danh từ` trong đề và đáp án khớp giống ở **A1**. |
| 10 | **Sai đuôi mạo từ sở hữu** | `test_possessive_endings`: mọi cụm `mein/dein/sein/ihr/unser/euer/Ihr` (+ `e`) + danh từ khớp **`possessive()`**. |
| 11 | Làm hỏng bài cũ | `Zero-Regression Check` mục 5.2. |
| 12 | Số lượng sai | Đúng 150 câu; đúng phân bổ `16,16,6,6,8,10,10,8,8,10,4,10,6,4,6,8,6,8`; đúng 50 thẻ danh từ và 20 thẻ động từ (trừ thẻ trùng đã bỏ qua và ghi vào báo cáo). |
| 13 | Chip bộ lọc sai thứ tự / sai số | `test_ui_chips_sorted`: 18 chip **tăng dần** theo STT bảng 3.1, số trên chip = STT, số lượng trong ngoặc đúng. |
| 14 | Nhãn tab bài tập gõ cứng | `test_ui_tab_label`: nhãn **`Đủ 18 Dạng`** được tính từ dữ liệu. |
| 15 | Tiêu đề danh mục bị che / cắt | `test_ui_sidebar_title`: tiêu đề Bài 14 không bị huy hiệu che (thử màn hình 360px và 1280px). |

### 5.2. Kiểm tra không phá bài cũ (`Zero-Regression Check`)
1. **Trước khi code:** tạo nhánh `lesson-14`; làm sạch working tree; lưu **băm SHA-256** của toàn bộ file bài cũ (`lessons/a1/seed_a1_b*.py`, `verbs_db.js`, `lexikon_db.js`, `arena_generator.py`) vào `baseline_hashes.json`.
2. **Sau khi code:** so sánh băm. Các `seed_a1_b*.py` cũ: **giữ nguyên 100%**. `verbs_db.js`, `lexikon_db.js`, `arena_generator.py`: chỉ được **thêm** dòng (`git diff --numstat`: số dòng xóa = 0).
3. **Kiểm tra giao diện cũ:** mở các bài trước, chạy thử mỗi dạng bài → kết quả y như trước; **không có lỗi trong Console**.
4. **Tiến độ người dùng:** tiến độ, EXP, chuỗi ngày, huy hiệu ở các bài cũ **không đổi**.
5. **Kiểm tra `lesson_order`:** không trùng với bài nào đang có (xem Chỉ thị 0.2).

### 5.3. Danh sách test tự động bắt buộc
| Nhóm | Test | Mô tả |
| :--- | :--- | :--- |
| **Dữ liệu** | `test_lexikon_50` | 50 thẻ (trừ trùng); `article ∈ {der,die,das}`; `plural` hoặc `nur Sg./Pl.`; `meaning_vi`, `example_de`, `example_vi` không rỗng; giống khớp bảng chuẩn. |
| | `test_lexikon_example_matches` | `example_de` chứa lemma hoặc số nhiều của chính thẻ. |
| | `test_verbs_20` | 20 thẻ động từ: 6 ngôi khớp **`conj_separable`** (kể cả bất quy tắc `fängt, fährt, sieht, liest, lädt`); tiền tố ở cuối; Perfekt khớp bảng; ví dụ chứa một dạng chia. |
| **Hàm** | `test_time_functions` | Bảng kiểm A6 (10 dòng) + 500 giờ ngẫu nhiên: mọi kết quả khớp quy tắc, không chứa chữ số, `halb` dùng giờ kế tiếp, `ein Uhr` không phải `eins Uhr`. |
| | `test_possessive_function` | 9 chủ sở hữu × 4 giống/số = 36 tổ hợp khớp bảng 2.3. |
| | `test_conj_separable` | 6 kiểm tra ở A4 + toàn bộ 20 động từ × 6 ngôi. |
| **Bài tập cố định** | `test_150_questions` | Đúng 150 câu; mã 1–150 liên tục; đúng phân bổ 18 dạng. |
| | `test_unique_questions` | Không trùng sau chuẩn hóa. |
| | `test_translation_and_explanation` | `Dịch`, `Giải thích` không rỗng; giải thích chứa đáp án. |
| | `test_akk_articles` | Xem 5.1 mục 9. |
| | `test_possessive_endings` | Xem 5.1 mục 10. |
| | `test_praeteritum_forms` | Mọi `ngôi + war/hatte…` khớp **A5**. |
| | `test_separable_position` | Mọi câu có động từ tách: tiền tố là **từ cuối cùng** của câu khẳng định hoặc câu hỏi; không có tiền tố dính liền động từ chia. |
| | `test_time_answers` | Mọi đáp án giờ khớp **A6**; `dong_ho_chon_gio` có đúng **1** đáp án đúng. |
| | `test_case_labels` | 24 hàng của 6 câu `phan_loai_cach`: nhãn `Nom/Akk` khớp vai trò câu. |
| | `test_tts_clean` | Mọi `speak_text` sạch (xem 5.1 mục 4). |
| **Bộ sinh** | `test_random_engine_uniqueness` | 200 bộ × 150 câu: không trùng trong bộ, không trùng 150 câu cố định, không trùng bài cũ. |
| | `test_random_engine_correctness` | 5.000 câu sinh ngẫu nhiên: 100% qua các hàm kiểm tra (mạo từ, sở hữu, tách, Präteritum, giờ). |
| **Giao diện** | `test_ui_18_types_visible` | Bộ lọc đủ 18 dạng; nút "Tất cả (150)"; nhãn `Đủ 18 Dạng`. |
| | `test_ui_chips_sorted` | Chip tăng dần theo STT, số đúng. |
| | `test_ui_all_audio_buttons` | Click toàn bộ nút 🔊: không lỗi, không im lặng. |
| | `test_ui_lesson_layout` | Có đủ 8 học phần, 6 sơ đồ `V1–V6`, lưới từ vựng (nút lọc trống bị ẩn), thẻ cuối trang và nút chuyển sang bài tập. |
| | `test_no_youtube` | Không có `iframe` / link `youtube` trong trang bài. |
| **Hồi quy** | `test_zero_regression` | Theo mục 5.2. |

### 5.4. Danh sách kiểm tra thủ công cuối cùng (người thật rà soát)
1. Đọc **toàn bộ lý thuyết**: không ô trống, không dịch thiếu, không bảng vỡ cột.
2. Đối chiếu bảng chuẩn hóa 0.4: **`ein Uhr dreißig`**, **`meine beiden Kinder`**, `4:55` và `3:45` ghi rõ, 3 nghĩa của `ihr/Ihr`.
3. Bấm 🔊 ở **mọi** bảng và sơ đồ; nghe thử các câu có giờ: phải đọc *„Viertel vor acht“*, **không** đọc "7:45".
4. Thử sơ đồ `V5` (đồng hồ) với 7 giờ trên bảng giảng: kết quả khớp bảng 5.4.
5. Làm thử **một câu mỗi dạng** (18 dạng) ở chế độ đúng và sai: `Dịch` và `Giải thích` khớp đáp án.
6. Làm đủ **150/150**: tiến độ, EXP, huy hiệu, lưu tiến độ sau khi tải lại trang.
7. Bấm **"Đổi bộ đề ngẫu nhiên mới"** ít nhất 10 lần: không lặp trong cùng bộ; giờ và chia động từ luôn đúng.
8. Chuyển sang vài bài cũ: vẫn hoạt động, nội dung không đổi.
9. Thử trên **điện thoại**: bảng cuộn ngang, 🔊 bấm được, sơ đồ co giãn, 18 chip xuống dòng gọn, tiêu đề danh mục không bị che.
10. Thử **Dark / Light mode** cho 6 sơ đồ.

### 5.5. Mẫu báo cáo cuối cùng (bắt buộc dán vào phản hồi sau khi làm xong)
```
BÁO CÁO QA BÀI 14
- Số câu hỏi: 150 / 150 (18 dạng: 16,16,6,6,8,10,10,8,8,10,4,10,6,4,6,8,6,8)   [ĐẠT/KHÔNG ĐẠT]
- Câu trùng nhau: 0                                                          [ĐẠT/KHÔNG ĐẠT]
- Thẻ danh từ thêm mới / bỏ qua vì trùng: X / Y
- Thẻ động từ thêm mới / bỏ qua vì trùng: X / Y
- test_time_functions / test_time_answers (không còn "eins Uhr")             [ĐẠT/KHÔNG ĐẠT]
- test_akk_articles / test_possessive_endings / test_praeteritum_forms       [ĐẠT/KHÔNG ĐẠT]
- test_separable_position / test_conj_separable                              [ĐẠT/KHÔNG ĐẠT]
- Test TTS sạch (100% nút 🔊, không đọc chữ số)                              [ĐẠT/KHÔNG ĐẠT]
- Chip bộ lọc tăng dần theo STT, nhãn "Đủ 18 Dạng" tính động                 [ĐẠT/KHÔNG ĐẠT]
- Tiêu đề danh mục không bị che (360px và 1280px)                            [ĐẠT/KHÔNG ĐẠT]
- Bộ sinh ngẫu nhiên: 200 bộ không trùng, 5.000 câu đúng                     [ĐẠT/KHÔNG ĐẠT]
- Zero-Regression (băm bài cũ, git diff không xóa dòng nào, lesson_order)    [ĐẠT/KHÔNG ĐẠT]
- Giao diện các bài cũ vẫn chạy đúng                                         [ĐẠT/KHÔNG ĐẠT]
- Các lỗi đã phát hiện và đã sửa: (liệt kê)
- Các điểm cần người dùng quyết định: (liệt kê, nếu có — ví dụ xung đột số bài)
```

---

*Hết đặc tả Bài 14. Nhắc lại ba nguyên tắc cuối cho Antigravity IDE: **(1)** không động chạm bất kỳ bài cũ nào và không ghi đè bài đã tồn tại; **(2)** mọi dữ liệu — đề, đáp án, dịch, giải thích, voice — sinh từ **một nguồn**, giờ luôn đọc bằng chữ và **`ein Uhr` chứ không phải `eins Uhr`**; **(3)** chạy kiểm thử và dán báo cáo trước khi báo hoàn thành.*
