# ĐẶC TẢ KỸ THUẬT VÀ NỘI DUNG: BÀI 13 — "ÔN TẬP A1" (§2 + §3)
## Mạo từ (bestimmt / unbestimmt / kein) · `sein` Präsens & Präteritum · Quốc gia – Ngôn ngữ · Phương hướng · Câu hỏi – Satzbau
### 150 bài tập · 18 dạng · QA Zero-Bug

**Gửi Antigravity IDE,**
Đây là tài liệu đặc tả **duy nhất và đầy đủ** để xây dựng bài ôn tập A1 thuộc **§2 + §3** (video "Ôn tập A1 – Übungen §2+3"): lý thuyết, từ vựng, **150 bài tập đã soạn sẵn**, bộ sinh đề ngẫu nhiên và kiểm thử. Bản đặc tả ngắn trước đây cho nội dung này chỉ có hướng dẫn chung (và bản web hiện có của nội dung này còn ngắn, nhiều lỗi chuyên môn — xem mục 0.5), nên **mọi câu hỏi, đáp án, bản dịch, giải thích và dữ liệu địa lý đã được kiểm chứng và soạn sẵn ở đây**. Không tự đổi nghĩa, không tự bỏ câu, không tự thêm câu ngoài đặc tả (trừ bộ sinh ngẫu nhiên ở Phần 4).

---

## CHỈ THỊ TỐI CAO (ĐỌC TRƯỚC KHI LÀM BẤT CỨ ĐIỀU GÌ)

### 0.1. Cô lập dữ liệu — KHÔNG ĐỘNG VÀO BÀI CŨ
1. **Tuyệt đối không sửa, không xóa, không ghi đè** bất kỳ bài học nào đã có trên web (nội dung, câu hỏi, từ vựng, động từ, tiến độ người dùng, EXP, huy hiệu, bộ lọc, Đấu trường) — **kể cả bài đang có nội dung tương tự (§2 + §3) nhưng còn ngắn**.
2. Chỉ **tạo mới** các file / dữ liệu của bài này và **chỉ thêm dòng** (additive) vào `verbs_db.js`, `lexikon_db.js`, `arena_generator.py`. Cấm xóa dòng, cấm đổi tên khóa cũ.
3. Nếu cần sửa lỗi hiển thị chung (ví dụ thứ tự chip bộ lọc), chỉ được sửa theo cách **không làm đổi nội dung** bài cũ và phải báo cáo riêng.

### 0.2. Chốt số thứ tự bài trước khi code (tránh ghi đè)
1. **Liệt kê** toàn bộ bài hiện có cùng `lesson_order` và tiêu đề của chúng.
2. Trên web **có thể đã tồn tại** một bài mang nội dung tương tự (ví dụ *"Ôn tập A1 (Tiếp theo) — Mạo từ, Động từ sein, Quốc gia/Ngôn ngữ & Phương hướng"*, bản ngắn khoảng 125 câu). Nếu có → **không sửa, không xóa, không ghi đè**. Báo cho người dùng và chờ quyết định (đổi số bài, hay giữ song song).
3. Nếu số bài người dùng yêu cầu (**Bài 13**) **đã bị một bài khác chiếm** với nội dung khác → **DỪNG và hỏi lại**, không tự đổi số.
4. Nếu số bài trống → tạo bài mới. `lesson_order` = **số kế tiếp sau bài cuối cùng hiện có** (không đoán). Tên file: `lessons/a1/seed_a1_b13.py` (đổi theo số bài cuối cùng được chốt); sơ đồ: `static/js/on_tap_a1_b13_svg.js` (V1–V6).
5. Tiêu đề hiển thị: **`Bài 13: Ôn tập A1 — Mạo từ, Động từ sein, Quốc gia – Ngôn ngữ & Phương hướng`**. Tiêu đề ở danh mục trái phải **tự xuống dòng**, không bị huy hiệu "Đã xong" hoặc "150 câu" che.

### 0.3. Quy tắc bắt buộc cho mọi nội dung
1. **Không chèn link hay iframe YouTube** (ảnh bảng giảng có chèn một đường link YouTube ở góc trên — **không** đưa vào web).
2. **Mọi câu tiếng Đức** hiển thị đều có **bản dịch tiếng Việt đúng** và nút **voice `de-DE`** đọc **đúng chuỗi tiếng Đức sạch** (không đọc ký hiệu `___`, `[1]`, `→`, `↔`; không đọc tiếng Việt).
3. **Ví dụ phải khớp thẻ từ vựng**: ví dụ của thẻ chứa **chính từ đó** (hoặc số nhiều của nó), **không** chỉ chứa từ ghép (lỗi cũ: thẻ `das Hotel` chỉ có `Hotelzimmer`, thẻ `das Eis` chỉ có `Erdbeereis`).
4. **Giải thích phải chứa đáp án** và không mâu thuẫn với đáp án.
5. Chip bộ lọc bài tập **sắp tăng dần theo STT bảng 3.1**, số trên chip khớp STT; nhãn tab bài tập **tính động từ dữ liệu** (hiện **`Đủ 18 Dạng`**, không gõ cứng).
6. Bộ lọc thẻ từ vựng nào **không có thẻ** thì **ẩn** nút (lỗi cũ: nút `die` trống).
7. Chạy kiểm thử Phần 5 và **dán báo cáo** trước khi báo hoàn thành.

### 0.4. Chuẩn hóa nội dung bảng giảng (phát hiện khi đối chiếu — phải sửa đúng và ghi chú rõ trong lý thuyết)
| # | Trên bảng giảng | Chuẩn đúng dùng trong web | Ghi chú hiển thị |
| :-: | :--- | :--- | :--- |
| 1 | *„Berlin liegt nordöstlich von Deutschland.“* | **„Berlin liegt im Nordosten von Deutschland.“** | Berlin **nằm trong** nước Đức → dùng `im + hướng + von`. `nordöstlich von` chỉ dùng cho hai địa điểm **tách rời**. |
| 2 | *„Bremen liegt nordwestlich von Deutschland.“* | **„Bremen liegt im Nordwesten von Deutschland.“** | Cùng lý do với dòng 1. |
| 3 | *„Dresden liegt im Osten von Köln.“* | **„Dresden liegt östlich von Köln.“** | Dresden **không nằm trong** Köln → dùng tính từ `östlich von`. |
| 4 | *Ägypten → Ägyptisch* | Dùng **Arabisch** (ngôn ngữ thông dụng của Ai Cập) | Giữ nguyên dòng trên bảng giảng để người học đối chiếu, kèm chú thích. `Ägyptisch` chỉ tiếng Ai Cập cổ / phương ngữ Ai Cập. |
| 5 | *Belgien → Belgisch* | Ngôn ngữ ở Bỉ: **Niederländisch, Französisch, Deutsch** | `Belgisch` là tính từ "thuộc Bỉ", **không phải tên ngôn ngữ**. |
| 6 | *„Niedelande“* (viết sai) | **die Niederlande** (luôn **số nhiều**) | `aus den Niederlanden`, `in den Niederlanden`. |
| 7 | *Türkei → Türkisch* (thiếu mạo từ) | **die Türkei** | `aus der Türkei`, `in der Türkei`. |
| 8 | *„Ich komme aus Espana“* trong hội thoại | Là lỗi chính tả **cố ý**, người đối thoại sửa thành **Spanien** | Hiển thị đúng như bảng giảng kèm chú thích. |
| 9 | Mạo từ khoanh tròn **cách 1** | Bài này chỉ dùng **Nominativ** | Cách 2, 3, 4 đã/ sẽ học ở bài khác; **không** đưa Akkusativ/Dativ vào bài tập mạo từ. |
| 10 | Ký hiệu **ĐB / TB / ĐN / TN** | **Đông Bắc = Nordosten, Tây Bắc = Nordwesten, Đông Nam = Südosten, Tây Nam = Südwesten** | Ghi rõ viết tắt tiếng Việt. Tiếng Đức viết tắt: `NO, NW, SO, SW`. |

### 0.5. Lỗi đã gặp ở bản web cũ của nội dung này (PHẢI TRÁNH)
| # | Lỗi cũ | Cách đúng |
| :-: | :--- | :--- |
| 1 | Coi **`im Norden von`** và **`nördlich von`** là hai cách nói **cùng nghĩa** cho cùng một cặp địa điểm; ví dụ sai: *„Hanoi liegt nördlich von Vietnam.“*, *„München liegt südlich von Deutschland.“* | Hai cấu trúc **khác nghĩa**: `im Norden von B` = nằm **trong** B; `nördlich von B` = nằm ở phía bắc của B, **bên ngoài** B. Xem Học phần 4. |
| 2 | Sơ đồ la bàn tự đổi "Cách 1 ↔ Cách 2" cho cùng một cặp A–B | Sơ đồ phải có **hai loại cặp dữ liệu khác nhau** (A trong B / A tách rời B) lấy từ Phụ lục A6. |
| 3 | Thẻ `die Muttersprache`: *„Seine Muttersprache ist Ägyptisch oder Arabisch.“* | *„Seine Muttersprache ist Arabisch.“* (một người chỉ có một ngôn ngữ mẹ đẻ trong ví dụ này). |
| 4 | Bảng ngôn ngữ ghi *"Ägyptisch (hoặc Arabisch)"* | Chỉ ghi **Arabisch**; `Ägyptisch` để trong chú thích bảng giảng. |
| 5 | Thẻ **`das Europa`** (tên châu lục có mạo từ) | Không tạo thẻ này; ghi "`Europa` không mạo từ". |
| 6 | Quy tắc "thêm `-sch` hoặc `-isch` vào tên quốc gia" | Chỉ nói: đa số kết thúc **`-isch`**; ngoại lệ phải học thuộc: `Deutsch, Englisch, Französisch`. |
| 7 | Dòng "Großbritannien (England)" | Ghi **Großbritannien / England** (England chỉ là một phần của Großbritannien). |
| 8 | Hai thẻ `der Laptop` và `der Computer` dùng **cùng một câu ví dụ** | Mỗi thẻ một ví dụ riêng, khác nhau. |
| 9 | Bảng `sein`: cột "Präsens / Präteritum" nhưng ví dụ lúc Präsens lúc Präteritum | Mỗi ngôi có **2 ví dụ** có nhãn rõ "hiện tại" và "quá khứ". |
| 10 | Lưới từ vựng chỉ ~18 thẻ, lệch giống, ví dụ trùng khuôn, ví dụ `Hotelzimmer`/`Erdbeereis` | 50 thẻ ở Phần 1.2, ví dụ khớp thẻ. |
| 11 | Dấu ngoặc kép đóng `“` rớt xuống dòng riêng ở thẻ hẹp; cột "Ví dụ" dùng font monospace hẹp | Thẻ rộng đủ; không dùng font monospace cho câu ví dụ. |
| 12 | Thẻ cuối trang: huy hiệu "Chưa hoàn thành" xuống dòng chen vào tiêu đề | Huy hiệu không xuống dòng chen tiêu đề. |

---

## PHẦN 1: DỮ LIỆU TỪ VỰNG (`verbs_db.js`, `lexikon_db.js`) — CHỈ THÊM, KHÔNG SỬA

> Nếu một thẻ **đã tồn tại** ở bài trước: **bỏ qua**, không tạo thẻ trùng, không sửa thẻ cũ (ghi vào báo cáo *"bỏ qua vì trùng"*).

### 1.1. 13 thẻ động từ (`verbs_db`)
Chia theo thứ tự **ich / du / er·sie·es / wir / ihr / sie·Sie**.
| STT | Động từ | Nghĩa | Chia (6 ngôi) | Perfekt | Ví dụ (🔊) | Dịch ví dụ |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | **liegen** | nằm, ở vị trí | liege / liegst / liegt / liegen / liegt / liegen | hat gelegen | „Hamburg liegt nördlich von Hannover.“ | Hamburg nằm ở phía bắc của Hannover. |
| 2 | **sagen** | nói, bảo | sage / sagst / sagt / sagen / sagt / sagen | hat gesagt | „Sagen wir „du“?“ | Chúng ta xưng „du“ nhé? |
| 3 | **duzen** | xưng „du“ | duze / duzt / duzt / duzen / duzt / duzen | hat geduzt | „Wir duzen unsere Lehrerin.“ | Chúng tôi xưng „du“ với cô giáo. |
| 4 | **siezen** | xưng „Sie“ | sieze / siezt / siezt / siezen / siezt / siezen | hat gesiezt | „Der Chef siezt seine Kunden.“ | Ông chủ xưng „Sie“ với khách hàng. |
| 5 | **fragen** | hỏi | frage / fragst / fragt / fragen / fragt / fragen | hat gefragt | „Ich frage den Lehrer.“ | Tôi hỏi thầy giáo. |
| 6 | **antworten** | trả lời | antworte / antwortest / antwortet / antworten / antwortet / antworten | hat geantwortet | „Du antwortest sehr schnell.“ | Bạn trả lời rất nhanh. |
| 7 | **lernen** | học | lerne / lernst / lernt / lernen / lernt / lernen | hat gelernt | „Ihr lernt Deutsch im Kurs.“ | Các bạn học tiếng Đức trong khóa học. |
| 8 | **verstehen** | hiểu | verstehe / verstehst / versteht / verstehen / versteht / verstehen | hat verstanden | „Verstehst du Polnisch?“ | Bạn có hiểu tiếng Ba Lan không? |
| 9 | **wiederholen** | nhắc lại, ôn lại | wiederhole / wiederholst / wiederholt / wiederholen / wiederholt / wiederholen | hat wiederholt | „Die Lehrerin wiederholt die Frage.“ | Cô giáo nhắc lại câu hỏi. |
| 10 | **übersetzen** | dịch | übersetze / übersetzt / übersetzt / übersetzen / übersetzt / übersetzen | hat übersetzt | „Sie übersetzt den Brief.“ | Cô ấy dịch bức thư. |
| 11 | **buchstabieren** | đánh vần | buchstabiere / buchstabierst / buchstabiert / buchstabieren / buchstabiert / buchstabieren | hat buchstabiert | „Kannst du deinen Namen buchstabieren?“ | Bạn có thể đánh vần tên của bạn không? |
| 12 | **sitzen** | ngồi | sitze / sitzt / sitzt / sitzen / sitzt / sitzen | hat gesessen | „Die Kinder sitzen im Deutschkurs.“ | Bọn trẻ ngồi trong lớp tiếng Đức. |
| 13 | **bleiben** | ở lại | bleibe / bleibst / bleibt / bleiben / bleibt / bleiben | ist geblieben | „Wir bleiben heute zu Hause.“ | Hôm nay chúng tôi ở nhà. |

> 🔒 Không tạo lại thẻ `sein`, `kommen`, `wohnen`, `sprechen`, `heißen` (đã có ở bài trước). Quy tắc `du duzt / du sitzt / du übersetzt`: gốc kết thúc `-z` thì ngôi `du` **chỉ thêm `-t`**.

### 1.2. 50 thẻ danh từ (`lexikon_db`) — 2 chủ đề, mỗi chủ đề 25 thẻ
#### Chủ đề A: Đồ vật trong lớp học và trong phòng (25 thẻ)
| STT | Mạo từ + Danh từ | Số nhiều | Nghĩa | Ví dụ (🔊) | Dịch ví dụ |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 1 | **der Kuli** | die Kulis | bút bi | „Das ist ein Kuli.“ | Đây là một cây bút bi. |
| 2 | **das Heft** | die Hefte | quyển vở | „Das ist kein Heft.“ | Đây không phải quyển vở. |
| 3 | **das Buch** | die Bücher | quyển sách | „Das Buch ist alt.“ | Quyển sách thì cũ. |
| 4 | **der Bleistift** | die Bleistifte | bút chì | „Das ist ein Bleistift.“ | Đây là một cây bút chì. |
| 5 | **der Füller** | die Füller | bút máy | „Das ist kein Füller.“ | Đây không phải bút máy. |
| 6 | **die Brille** | die Brillen | kính đeo mắt | „Das ist keine Brille.“ | Đây không phải kính đeo mắt. |
| 7 | **das Handy** | die Handys | điện thoại di động | „Das ist ein Handy.“ | Đây là một chiếc điện thoại di động. |
| 8 | **der Computer** | die Computer | máy tính | „Ist das ein Computer?“ | Đây có phải máy tính không? |
| 9 | **der Laptop** | die Laptops | máy tính xách tay | „Mein Laptop ist neu.“ | Máy tính xách tay của tôi còn mới. |
| 10 | **die Tafel** | die Tafeln | bảng (lớp học) | „Das ist eine Tafel.“ | Đây là một cái bảng. |
| 11 | **das Whiteboard** | die Whiteboards | bảng trắng | „Das ist ein Whiteboard.“ | Đây là một cái bảng trắng. |
| 12 | **der Stuhl** | die Stühle | cái ghế | „Das ist der Stuhl von David.“ | Đây là cái ghế của David. |
| 13 | **der Tisch** | die Tische | cái bàn | „Ist das ein Tisch?“ | Đây có phải cái bàn không? |
| 14 | **das Radio** | die Radios | cái đài | „Das ist kein Radio.“ | Đây không phải cái đài. |
| 15 | **das Bild** | die Bilder | bức tranh | „Das ist ein Bild.“ | Đây là một bức tranh. |
| 16 | **der Fernseher** | die Fernseher | tivi | „Das ist kein Fernseher.“ | Đây không phải tivi. |
| 17 | **die Tasche** | die Taschen | cái túi | „Die Tasche ist neu.“ | Cái túi thì mới. |
| 18 | **die Lampe** | die Lampen | cái đèn | „Das ist keine Lampe.“ | Đây không phải cái đèn. |
| 19 | **die Uhr** | die Uhren | đồng hồ | „Die Uhr ist alt.“ | Cái đồng hồ thì cũ. |
| 20 | **das Fenster** | die Fenster | cửa sổ | „Das Fenster ist groß.“ | Cửa sổ thì to. |
| 21 | **die Tür** | die Türen | cửa ra vào | „Die Tür ist alt.“ | Cánh cửa thì cũ. |
| 22 | **der Schrank** | die Schränke | cái tủ | „Der Schrank ist neu.“ | Cái tủ thì mới. |
| 23 | **das Wörterbuch** | die Wörterbücher | từ điển | „Das ist ein Wörterbuch.“ | Đây là một quyển từ điển. |
| 24 | **der Kalender** | die Kalender | quyển lịch | „Der Kalender ist neu.“ | Quyển lịch thì mới. |
| 25 | **das Papier** | nur Sg. | giấy | „Ich brauche Papier.“ | Tôi cần giấy. |

#### Chủ đề B: Quốc gia, ngôn ngữ, phương hướng, địa điểm (25 thẻ)
| STT | Mạo từ + Danh từ | Số nhiều | Nghĩa | Ví dụ (🔊) | Dịch ví dụ |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 26 | **das Land** | die Länder | đất nước | „Deutschland ist ein Land in Europa.“ | Đức là một đất nước ở châu Âu. |
| 27 | **die Sprache** | die Sprachen | ngôn ngữ | „Welche Sprache sprichst du?“ | Bạn nói ngôn ngữ nào? |
| 28 | **die Muttersprache** | die Muttersprachen | tiếng mẹ đẻ | „Meine Muttersprache ist Vietnamesisch.“ | Tiếng mẹ đẻ của tôi là tiếng Việt. |
| 29 | **der Norden** | nur Sg. | phía bắc, miền bắc | „Hanoi liegt im Norden von Vietnam.“ | Hà Nội nằm ở miền bắc Việt Nam. |
| 30 | **der Süden** | nur Sg. | phía nam, miền nam | „München liegt im Süden von Deutschland.“ | München nằm ở miền nam nước Đức. |
| 31 | **der Osten** | nur Sg. | phía đông | „Dresden liegt im Osten von Deutschland.“ | Dresden nằm ở miền đông nước Đức. |
| 32 | **der Westen** | nur Sg. | phía tây | „Köln liegt im Westen von Deutschland.“ | Köln nằm ở miền tây nước Đức. |
| 33 | **der Nordosten** | nur Sg. | phía đông bắc | „Berlin liegt im Nordosten von Deutschland.“ | Berlin nằm ở miền đông bắc nước Đức. |
| 34 | **der Nordwesten** | nur Sg. | phía tây bắc | „Bremen liegt im Nordwesten von Deutschland.“ | Bremen nằm ở miền tây bắc nước Đức. |
| 35 | **der Südosten** | nur Sg. | phía đông nam | „Griechenland liegt im Südosten von Europa.“ | Hy Lạp nằm ở phía đông nam châu Âu. |
| 36 | **der Südwesten** | nur Sg. | phía tây nam | „Spanien liegt im Südwesten von Europa.“ | Tây Ban Nha nằm ở phía tây nam châu Âu. |
| 37 | **die Mitte** | nur Sg. | phần giữa, trung tâm | „Da Nang liegt in der Mitte von Vietnam.“ | Đà Nẵng nằm ở miền trung Việt Nam. |
| 38 | **die Stadt** | die Städte | thành phố | „Köln ist eine Stadt in Deutschland.“ | Köln là một thành phố ở Đức. |
| 39 | **die Hauptstadt** | die Hauptstädte | thủ đô | „Berlin ist die Hauptstadt von Deutschland.“ | Berlin là thủ đô của nước Đức. |
| 40 | **die Karte** | die Karten | bản đồ; tấm thẻ | „Auf der Karte siehst du Europa.“ | Trên bản đồ bạn thấy châu Âu. |
| 41 | **das Meer** | die Meere | biển | „Rostock liegt am Meer.“ | Rostock nằm bên bờ biển. |
| 42 | **der Deutschkurs** | die Deutschkurse | lớp / khóa tiếng Đức | „Wir sind im Deutschkurs.“ | Chúng tôi đang ở lớp tiếng Đức. |
| 43 | **die Bar** | die Bars | quán bar | „Gestern war ich in der Bar.“ | Hôm qua tôi ở quán bar. |
| 44 | **die Oper** | die Opern | nhà hát opera | „Wir waren gestern in der Oper.“ | Hôm qua chúng tôi ở nhà hát opera. |
| 45 | **das Theater** | die Theater | nhà hát, kịch | „Warst du schon mal im Theater?“ | Bạn đã từng đến nhà hát chưa? |
| 46 | **der Platz** | die Plätze | chỗ ngồi; quảng trường | „Ist hier noch ein Platz frei?“ | Ở đây còn chỗ ngồi trống không? |
| 47 | **die Türkei** | nur Sg. | Thổ Nhĩ Kỳ | „Sie kommt aus der Türkei.“ | Cô ấy đến từ Thổ Nhĩ Kỳ. |
| 48 | **die Schweiz** | nur Sg. | Thụy Sĩ | „Er kommt aus der Schweiz.“ | Anh ấy đến từ Thụy Sĩ. |
| 49 | **die Niederlande** | nur Pl. | Hà Lan | „Sie kommt aus den Niederlanden.“ | Cô ấy đến từ Hà Lan. |
| 50 | **die USA** | nur Pl. | Hoa Kỳ | „Mein Onkel kommt aus den USA.“ | Chú tôi đến từ Hoa Kỳ. |

---

## PHẦN 2: LÝ THUYẾT (TRANG "LÝ THUYẾT & NGỮ PHÁP") — DÀI, ĐẦY ĐỦ, CÓ ÂM THANH

> **Nguyên tắc:** bám sát bảng giảng và video, rồi **mở rộng** trong phạm vi A1. **Không rút gọn**, không bỏ ví dụ. Mọi câu tiếng Đức có dịch + nút 🔊. Mục ⭐ là mở rộng (hiển thị nhãn "⭐ Mở rộng").

### 2.0. Bố cục trang (giữ như các bài gần nhất)
1. **Đầu trang:** huy hiệu `ÔN TẬP A1 · ARTIKEL · SEIN · LÄNDER & SPRACHEN · HIMMELSRICHTUNGEN`; tiêu đề lớn; đoạn mô tả; 5 pill chủ điểm.
2. **8 thẻ đánh số** (Học phần 1–8), mỗi thẻ có tiêu đề, bảng, ví dụ, ô cảnh báo.
3. **6 sơ đồ SVG tương tác `V1–V6`** (đặc tả ở Học phần 8).
4. **Lưới thẻ từ vựng** (50 thẻ): bộ lọc `Tất cả / der / die / das / nur Sg. / nur Pl.` (nút nào trống thì **ẩn**); mỗi thẻ: mạo từ, nghĩa, số nhiều (🔊), ví dụ (🔊) và **dòng dịch ví dụ**.
5. **Thẻ cuối trang:** *"Nắm vững toàn bộ lý thuyết bài học?"* + nút **"Đã học xong lý thuyết • Tiếp theo ➡️"**; huy hiệu trạng thái không xuống dòng chen vào tiêu đề.
6. Bảng có cột "Ví dụ" **không** dùng font monospace hẹp; cột đủ rộng để dấu „…“ không rớt xuống dòng riêng.

---

### HỌC PHẦN 1: MẠO TỪ (`ARTIKEL`) Ở NOMINATIV (CÁCH 1) — XÁC ĐỊNH · KHÔNG XÁC ĐỊNH · PHỦ ĐỊNH

#### 1.1. Mạo từ phản ánh điều gì? (bảng giảng)
Mạo từ cho biết **số** (ít / nhiều), **giống** (đực / cái / trung) và **cách** (1, 2, 3, 4). Bài này chỉ học **cách 1 (Nominativ)** — cách của **chủ ngữ** và của danh từ đứng sau `sein`.
| Loại | Tên Đức | Dùng khi | Ví dụ (🔊) | Dịch |
| :--- | :--- | :--- | :--- | :--- |
| **Mạo từ xác định** | *bestimmter Artikel* | Vật **đã biết**, **đã được nhắc đến**, hoặc duy nhất | „Das Buch ist alt.“ | Quyển sách (đó) thì cũ. |
| **Mạo từ không xác định** | *unbestimmter Artikel* | Vật **chưa biết**, **nhắc đến lần đầu** | „Das ist ein Buch.“ | Đây là một quyển sách. |
| **Mạo từ phủ định** | *Verneinung mit „kein“* | **Phủ định** một danh từ | „Das ist kein Buch.“ | Đây không phải quyển sách. |

#### 1.2. Bảng mạo từ ở Nominativ (đối chiếu bảng giảng)
| | **Maskulinum** (đực) | **Femininum** (cái) | **Neutrum** (trung) | **Plural** (số nhiều) |
| :--- | :--- | :--- | :--- | :--- |
| Xác định | **der** Tisch | **die** Tafel | **das** Heft | **die** Tische |
| Không xác định | **ein** Tisch | **eine** Tafel | **ein** Heft | **✗** (không có) |
| Phủ định | **kein** Tisch | **keine** Tafel | **kein** Heft | **keine** Tische |
* 🔑 **`ein` và `kein` chia giống nhau:** thêm `-e` ở giống cái và số nhiều (`eine / keine`); giống đực và giống trung không đổi (`ein / kein`).
* Số nhiều **không có** mạo từ không xác định: *„Das sind Tische.“* (không nói *„Das sind eine Tische“*).

#### 1.3. Mẫu hỏi – đáp với `Was ist das?` và `Ist das …?`
| Câu hỏi (🔊) | Trả lời (🔊) | Dịch |
| :--- | :--- | :--- |
| *Was ist das?* | *Das ist **ein** Kuli.* | Đây là gì? — Đây là một cây bút bi. |
| *Ist das **ein** Buch?* | *Ja, das ist ein Buch.* | Đây có phải một quyển sách không? — Vâng, đây là một quyển sách. |
| *Ist das **ein** Buch?* | *Nein, das ist **kein** Buch. Das ist **ein** Heft.* | — Không, đây không phải quyển sách. Đây là một quyển vở. |
| *Ist das **eine** Brille?* | *Nein, das ist **keine** Brille. Das ist **ein** Handy.* | Đây có phải kính không? — Không, đây không phải kính. Đây là điện thoại. |
| *Sind das Stühle?* | *Nein, das sind **keine** Stühle. Das sind Tische.* | Đây có phải những cái ghế không? — Không, đây không phải ghế. Đây là những cái bàn. |
* Công thức câu trả lời phủ định: **`Nein, das ist kein/keine + Danh từ. Das ist ein/eine + Danh từ khác.`**
* `Das` ở đây là **đại từ chỉ định** (*đây / đó*) nên luôn là `das`, dù danh từ giống gì.

#### 1.4. Mạo từ xác định ↔ không xác định (câu chuyện của một vật)
*„Das ist **ein** Handy. **Das** Handy ist neu.“* → lần đầu nói `ein Handy` (chưa biết); lần sau `das Handy` (đã biết).
* *„Ich habe **eine** Tasche. **Die** Tasche ist alt.“* · *„Hier ist **ein** Stuhl. **Der** Stuhl ist von David.“*

#### 1.5. ⭐ `kein` hay `nicht`?
| Phủ định | Dùng | Ví dụ (🔊) | Dịch |
| :--- | :--- | :--- | :--- |
| **`kein/keine`** | trước **danh từ có `ein` hoặc không mạo từ** | „Das ist kein Tisch.“ | Đây không phải cái bàn. |
| **`nicht`** | phủ định **động từ, tính từ, danh từ có `der/die/das`** | „Das Buch ist nicht neu.“ | Quyển sách không mới. |
| | | „Das ist nicht der Stuhl von Anna.“ | Đây không phải cái ghế của Anna. |

#### 1.6. ⭐ Hình thành số nhiều (xem ở thẻ từ vựng)
| Kiểu | Ví dụ |
| :--- | :--- |
| `-e` | das Heft → die Hefte · der Tisch → die Tische |
| `-e` + Umlaut | der Stuhl → die Stühle · der Schrank → die Schränke |
| `-er` + Umlaut | das Buch → die Bücher · das Wörterbuch → die Wörterbücher |
| `-n` / `-en` | die Lampe → die Lampen · die Brille → die Brillen |
| `-s` | das Handy → die Handys · das Radio → die Radios |
| không đổi | der Fernseher → die Fernseher · das Fenster → die Fenster |
* Luôn học danh từ **kèm số nhiều**.

#### 1.7. ⭐ Đại từ thay thế danh từ (`er / sie / es`)
| Danh từ | Đại từ | Ví dụ (🔊) |
| :--- | :--- | :--- |
| der Stuhl (m) | **er** | „Der Stuhl ist neu. Er ist von David.“ |
| die Lampe (f) | **sie** | „Die Lampe ist alt. Sie ist von Anna.“ |
| das Buch (n) | **es** | „Das Buch ist alt. Es ist von Tom.“ |
| die Stühle (PL) | **sie** | „Die Stühle sind neu. Sie sind von David.“ |

#### 1.8. ⭐ Chỉ sở hữu bằng `von` (bảng giảng: *„Der Stuhl von Anna“*)
* *„Ist das der Stuhl von Anna? — Nein, das ist der Stuhl von David.“* (Đây có phải cái ghế của Anna không? — Không, đây là cái ghế của David.)
* Cách ngắn gọn với tên riêng: *Annas Stuhl*, *Davids Tasche* (thêm `-s`, không dùng dấu nháy).

#### 1.9. ⭐ Mẹo đoán giống danh từ
| Đuôi / nhóm | Thường là | Ví dụ |
| :--- | :--- | :--- |
| `-ung`, `-heit`, `-keit`, `-ion`, `-tät` | **die** | die Wohnung, die Schweiz (tên nước dùng riêng) |
| đuôi `-e` (đa số) | **die** | die Lampe, die Tasche, die Brille, die Sprache, die Karte |
| `-er` (đồ vật, nghề nghiệp) | **der** | der Computer, der Kalender, der Fernseher, der Lehrer |
| `-chen`, `-lein`, `-um`, `-ment` | **das** | das Mädchen, das Museum |
| Hướng, mùa, thứ, tháng | **der** | der Norden, der Süden, der Montag |
* ⚠️ Đây chỉ là **mẹo**, có ngoại lệ (`der Käse`, `die Mitte`…). Hãy học thuộc cùng mạo từ.

#### 1.10. Phân tích các câu trên bảng giảng
| # | Câu (🔊) | Dịch | Dạng |
| :-: | :--- | :--- | :--- |
| 1 | *„Was ist das? → Das ist ein Kuli.“* | Đây là gì? — Đây là một cây bút bi. | `ein` + der Kuli (m) |
| 2 | *„Ist das ein Buch? Nein, das ist kein Buch. Das ist ein Heft.“* | Không phải sách, là vở. | `kein` + n; `ein` + n |
| 3 | *„Ist das ein Tisch? Nein, das ist kein Tisch. Das ist ein Bleistift.“* | Không phải bàn, là bút chì. | `kein` + m; `ein` + m |
| 4 | *„Ist das eine Brille? Nein, das ist keine Brille. Das ist ein Handy.“* | Không phải kính, là điện thoại. | `keine` + f; `ein` + n |
| 5 | *„Ist das ein Computer? Nein, das ist kein Computer. Das ist ein Laptop.“* | Không phải máy tính (để bàn), là laptop. | `kein` + m |
| 6 | *„Ist das eine Tafel? Nein, das ist ein Whiteboard.“* | Không phải bảng đen, là bảng trắng. | `eine` + f; `ein` + n |
| 7 | *„Ist das der Stuhl von Anna? Nein, das ist der Stuhl von David.“* | Đây có phải ghế của Anna không? — Không, là ghế của David. | `der` + von |
| 8 | Hình: *Studio 21 → „Ist das ein Heft? Nein, das ist kein Heft. Das ist ein Buch.“* | Không phải vở, là sách. | |
| 9 | Hình: bút chì → *„Ist das ein Füller? Nein, … kein Füller. Das ist ein Bleistift.“* | Không phải bút máy, là bút chì. | |
| 10 | Hình: bức tranh → *„Ist das ein Radio? Nein, … kein Radio. Das ist ein Bild.“* | Không phải cái đài, là bức tranh. | |
| 11 | Hình: điện thoại → *„Ist das ein Fernseher? Nein, … kein Fernseher. Das ist ein Handy.“* | Không phải tivi, là điện thoại. | |

#### 1.11. 10 lỗi hay gặp
| # | Sai ❌ | Đúng ✅ | Lý do |
| :-: | :--- | :--- | :--- |
| 1 | *Das ist eine Kuli.* | *Das ist **ein** Kuli.* | `der Kuli` giống đực. |
| 2 | *Das ist ein Brille.* | *Das ist **eine** Brille.* | `die Brille` giống cái. |
| 3 | *Das ist keine Heft.* | *Das ist **kein** Heft.* | `das Heft` giống trung. |
| 4 | *Das sind kein Stühle.* | *Das sind **keine** Stühle.* | Số nhiều → `keine`. |
| 5 | *Das sind eine Tische.* | *Das sind Tische.* | Số nhiều không có `ein/eine`. |
| 6 | *Das ist nicht ein Tisch.* | *Das ist **kein** Tisch.* | Trước danh từ có `ein` dùng `kein`. |
| 7 | *Das Buch ist kein alt.* | *Das Buch ist **nicht** alt.* | Phủ định tính từ dùng `nicht`. |
| 8 | *Ein Buch ist alt.* (nói về vật đã biết) | *Das Buch ist alt.* | Đã biết → mạo từ xác định. |
| 9 | *Der Lampe ist neu.* | *Die Lampe ist neu.* | `die Lampe` giống cái. |
| 10 | *Ist das die Computer?* | *Ist das ein Computer?* | `der Computer`; hỏi vật chưa biết dùng `ein`. |

---

### HỌC PHẦN 2: ĐỘNG TỪ `sein` — PRÄSENS (HIỆN TẠI) VÀ PRÄTERITUM (QUÁ KHỨ)

#### 2.1. `sein` nghĩa là gì?
`sein` = **thì, là, ở** (bảng giảng: *„Sein: thì, là, ở“*). Dùng cho **danh tính** (*Ich bin Mai.*), **trạng thái** (*Es ist sehr schön.*), **vị trí** (*Ich bin in der Oper.*), **quê quán** (*Er ist aus Polen.*).

#### 2.2. Bảng chia (đối chiếu bảng giảng)
| Ngôi | **Präsens** (HT — hiện tại) | **Präteritum** (QKĐ — quá khứ đơn) |
| :--- | :--- | :--- |
| ich | **bin** | **war** |
| du | **bist** | **warst** |
| er / sie / es | **ist** | **war** |
| wir | **sind** | **waren** |
| ihr | **seid** | **wart** |
| sie / Sie | **sind** | **waren** |
* 🔑 `sein` là động từ **bất quy tắc hoàn toàn**: phải học thuộc.
* **Ở Präteritum:** `ich` và `er/sie/es` **giống nhau** (`war`); `wir` và `sie/Sie` **giống nhau** (`waren`).
* **Dấu hiệu thời gian:** *Präsens* — `jetzt, heute, hier`; *Präteritum* — `gestern, letzte Woche, früher, am Montag (đã qua)`.

#### 2.3. Mỗi ngôi 2 ví dụ (có nhãn "hiện tại" / "quá khứ")
| Ngôi | Hiện tại (🔊) | Dịch | Quá khứ (🔊) | Dịch |
| :--- | :--- | :--- | :--- | :--- |
| ich | „Ich bin in der Oper.“ | Tôi đang ở nhà hát opera. | „Ich war im Stadttheater.“ | Tôi đã ở nhà hát thành phố. |
| du | „Wo bist du jetzt?“ | Bây giờ bạn ở đâu? | „Warst du schon mal im Theater?“ | Bạn đã từng đến nhà hát chưa? |
| er | „Er ist hier im Kurs.“ | Anh ấy ở đây trong lớp. | „Er war gestern krank.“ | Hôm qua anh ấy bị ốm. |
| sie (cô ấy) | „Sie ist zu Hause.“ | Cô ấy ở nhà. | „Sie war in Madrid.“ | Cô ấy đã ở Madrid. |
| es | „Es ist fantastisch!“ | Thật tuyệt vời! | „Es war sehr schön.“ | Nó (đã) rất đẹp. |
| wir | „Wir sind in der Bar.“ | Chúng tôi đang ở quán bar. | „Wir waren in Hai Phong.“ | Chúng tôi đã ở Hải Phòng. |
| ihr | „Seid ihr auch im Deutschkurs?“ | Các bạn cũng học lớp tiếng Đức à? | „Wo wart ihr gestern?“ | Hôm qua các bạn ở đâu? |
| sie (họ) | „Sie sind aus Polen.“ | Họ đến từ Ba Lan. | „Sie waren im Park.“ | Họ đã ở công viên. |
| Sie | „Sind Sie aus der Türkei?“ | Ngài đến từ Thổ Nhĩ Kỳ phải không? | „Waren Sie schon mal in Berlin?“ | Ngài đã từng ở Berlin chưa? |

#### 2.4. Phân tích hai hội thoại trên bảng giảng
**Hội thoại 1 — `sein` im Präsens (🔊):**
| Lượt | Câu | Dịch |
| :-: | :--- | :--- |
| 1 | **Tom:** *„Hallo Carol Ann! **Ich bin** in der Oper. **Es ist** fantastisch! Wo **bist du** jetzt?“* | Chào Carol Ann! Mình đang ở nhà hát opera. Tuyệt vời lắm! Bây giờ bạn đang ở đâu? |
| 2 | **Carol Ann:** *„Hallo Tom! **Wir sind** in der Bar. **Ich bin** mit Freunden zusammen. Steven **ist** auch hier. Kommst du?“* | Chào Tom! Chúng mình đang ở quán bar. Mình ở cùng bạn bè. Steven cũng ở đây. Bạn có đến không? |

**Hội thoại 2 — `sein` im Präteritum (🔊):**
| Lượt | Câu | Dịch |
| :-: | :--- | :--- |
| 1 | **Martin:** *„Hallo Lan, gestern **waren wir** in Hai Phong. **Es war** sehr schön. **Ich war** im Stadttheater. **Warst du** schon mal im Theater? **Wir waren** dann noch in einer Bar. Tschüss, Martin.“* | Chào Lan, hôm qua chúng mình ở Hải Phòng. Rất đẹp. Mình đã ở nhà hát thành phố. Bạn đã từng đến nhà hát chưa? Sau đó chúng mình còn ở một quán bar. Tạm biệt, Martin. |

#### 2.5. Câu hỏi, phủ định và cụm hay gặp
| Mẫu | Ví dụ (🔊) | Dịch |
| :--- | :--- | :--- |
| Câu hỏi Ja/Nein: động từ đứng đầu | „Bist du müde?“ · „Wart ihr im Kino?“ | Bạn có mệt không? · Các bạn có ở rạp phim không? |
| Câu hỏi W-Frage | „Wo warst du gestern?“ | Hôm qua bạn ở đâu? |
| Phủ định | „Ich bin nicht zu Hause.“ · „Er war nicht da.“ | Tôi không ở nhà. · Anh ấy không có mặt. |
| `schon mal` (đã từng) | „Ich war schon mal in Madrid.“ | Tôi đã từng ở Madrid. |
| ⭐ `noch nie` (chưa bao giờ) | „Ich war noch nie in Wien.“ | Tôi chưa bao giờ ở Wien. |
* ⭐ Đừng nhầm `sein` (*Ich bin müde.*) với `haben` (*Ich habe Hunger.*) — bạn đã học `haben` ở bài khác.

#### 2.6. 10 lỗi hay gặp
| # | Sai ❌ | Đúng ✅ | Lý do |
| :-: | :--- | :--- | :--- |
| 1 | *Gestern bin ich in Köln.* | *Gestern **war** ich in Köln.* | `gestern` → Präteritum. |
| 2 | *Heute war ich müde.* (đang nói về bây giờ) | *Heute **bin** ich müde.* | Hiện tại dùng `bin`. |
| 3 | *Du bin zu Hause.* | *Du **bist** zu Hause.* | `du bist`. |
| 4 | *Wir ist in der Bar.* | *Wir **sind** in der Bar.* | `wir sind`. |
| 5 | *Ihr sind im Kurs.* | *Ihr **seid** im Kurs.* | `ihr seid`. |
| 6 | *Ihr waren gestern da.* | *Ihr **wart** gestern da.* | `ihr wart`. |
| 7 | *Er warst krank.* | *Er **war** krank.* | `er war` (không `-st`). |
| 8 | *Sie waren (cô ấy) in Madrid.* | *Sie **war** in Madrid.* | `sie` số ít → `war`. |
| 9 | *Warst ihr schon mal in Rom?* | *Wart ihr schon mal in Rom?* | `ihr wart`. |
| 10 | *Ich war gewesen in Berlin.* | *Ich war in Berlin.* | Dùng `war` trực tiếp. |

---

### HỌC PHẦN 3: QUỐC GIA VÀ NGÔN NGỮ (`LÄNDER UND SPRACHEN`)

#### 3.1. 13 cặp trên bảng giảng (kèm chú thích đã đối chiếu)
| # | Quốc gia (🔊) | Ngôn ngữ (🔊) | Nghĩa | Ghi chú |
| :-: | :--- | :--- | :--- | :--- |
| 1 | Deutschland | **Deutsch** | Đức – tiếng Đức | |
| 2 | Ägypten | Ägyptisch ⚠️ | Ai Cập | ⚠️ Bảng giảng ghi `Ägyptisch`; ngôn ngữ thông dụng là **Arabisch** (tiếng Ả Rập). |
| 3 | Belgien | Belgisch ⚠️ | Bỉ | ⚠️ `Belgisch` là tính từ "thuộc Bỉ", **không phải ngôn ngữ**. Ngôn ngữ: **Niederländisch, Französisch, Deutsch**. |
| 4 | Dänemark | **Dänisch** | Đan Mạch | |
| 5 | Finnland | **Finnisch** | Phần Lan | |
| 6 | Frankreich | **Französisch** | Pháp | `Französisch` là ngoại lệ không theo `Land + isch`. |
| 7 | Griechenland | **Griechisch** | Hy Lạp | |
| 8 | die Niederlande | **Niederländisch** | Hà Lan | ⚠️ luôn **số nhiều**: *aus den Niederlanden*. |
| 9 | Österreich | **Deutsch** | Áo | Áo cũng nói tiếng Đức. |
| 10 | Italien | **Italienisch** | Ý | |
| 11 | Polen | **Polnisch** | Ba Lan | |
| 12 | Russland | **Russisch** | Nga | |
| 13 | die Türkei | **Türkisch** | Thổ Nhĩ Kỳ | luôn có mạo từ `die`: *aus der Türkei*. |

#### 3.2. Mở rộng: thêm quốc gia và ngôn ngữ
| Quốc gia | Ngôn ngữ | Quốc gia | Ngôn ngữ |
| :--- | :--- | :--- | :--- |
| Spanien (Tây Ban Nha) | Spanisch | Vietnam (Việt Nam) | Vietnamesisch |
| Portugal (Bồ Đào Nha) | Portugiesisch | China (Trung Quốc) | Chinesisch |
| England / Großbritannien (Anh) | Englisch | Japan (Nhật Bản) | Japanisch |
| die USA (Hoa Kỳ) | Englisch | Korea (Hàn Quốc) | Koreanisch |
| Schweden (Thụy Điển) | Schwedisch | Thailand (Thái Lan) | Thailändisch |
| Norwegen (Na Uy) | Norwegisch | Ungarn (Hungary) | Ungarisch |
| Tschechien (Séc) | Tschechisch | die Schweiz (Thụy Sĩ) | Deutsch, Französisch, Italienisch |

#### 3.3. Quy tắc
* Tên ngôn ngữ thường = tên nước bỏ đuôi + **`-isch`** (*Polen → Polnisch*, *Russland → Russisch*, *Spanien → Spanisch*).
* **Ngoại lệ phải học thuộc:** `Deutsch`, `Englisch`, `Französisch`.
* Tên ngôn ngữ **viết hoa** (*Deutsch, Polnisch*). Nói **không có mạo từ**: *„Sprichst du Russisch?“*, *„Ich lerne Deutsch.“*
* ⭐ `auf Deutsch` = *bằng tiếng Đức*: *„Wie heißt das auf Deutsch?“*

#### 3.4. `aus`, `in`, `nach` với quốc gia
| Câu hỏi | Giới từ | Nước **không** mạo từ | Nước **có** mạo từ | Ví dụ (🔊) |
| :--- | :--- | :--- | :--- | :--- |
| **Woher?** (từ đâu) | **aus** | aus Polen | aus **der** Türkei · aus **der** Schweiz · aus **den** Niederlanden · aus **den** USA | „Ich komme aus Polen.“ · „Sie kommt aus der Türkei.“ |
| **Wo?** (ở đâu) | **in** | in Polen | in **der** Türkei · in **den** Niederlanden | „Ich war in Madrid.“ · „Wir waren in der Türkei.“ |
| ⭐ **Wohin?** (đi đâu) | **nach** | nach Polen | (dùng `in die …`) | „Wir fahren nach Polen.“ |
* Nước có mạo từ là **ngoại lệ** (số ít `die`: die Türkei, die Schweiz; số nhiều: die Niederlande, die USA). Đa số nước **không** có mạo từ.
* `Europa`, `Asien` (châu lục) **không** có mạo từ.

#### 3.5. ⭐ Quốc tịch (nam / nữ)
| Nam | Nữ | Nam | Nữ |
| :--- | :--- | :--- | :--- |
| Deutscher | Deutsche | Vietnamese | Vietnamesin |
| Franzose | Französin | Spanier | Spanierin |
| Italiener | Italienerin | Pole | Polin |
| Russe | Russin | Türke | Türkin |
| Österreicher | Österreicherin | Schweizer | Schweizerin |
| Amerikaner | Amerikanerin | Japaner | Japanerin |
* *„Ich bin Vietnamese.“* (nam) · *„Ich bin Vietnamesin.“* (nữ) · *„Er ist Pole.“* · *„Sie ist Polin.“*

#### 3.6. Câu hỏi – đáp về ngôn ngữ (🔊)
| Câu hỏi | Trả lời | Dịch |
| :--- | :--- | :--- |
| *Woher kommst du?* | *Ich komme aus Russland.* | Bạn đến từ đâu? — Tôi đến từ Nga. |
| *Sprichst du Russisch?* | *Nein, ich spreche Deutsch, Englisch und Französisch.* | Bạn có nói tiếng Nga không? — Không, tôi nói tiếng Đức, tiếng Anh và tiếng Pháp. |
| *Warst du schon mal in Moskau?* | *Ich war schon mal in Moskau.* | Bạn đã từng ở Moskva chưa? — Tôi đã từng ở Moskva. |
| *Welche Sprache sprichst du?* | *Ich spreche Vietnamesisch und ein bisschen Deutsch.* | Bạn nói ngôn ngữ nào? — Tôi nói tiếng Việt và một chút tiếng Đức. |

#### 3.7. 8 lỗi hay gặp
| # | Sai ❌ | Đúng ✅ | Lý do |
| :-: | :--- | :--- | :--- |
| 1 | *Ich komme von Polen.* | *Ich komme **aus** Polen.* | Quê quán → `aus`. |
| 2 | *Ich komme aus Türkei.* | *Ich komme aus **der** Türkei.* | Nước có mạo từ. |
| 3 | *Er spricht Polen.* | *Er spricht **Polnisch**.* | Ngôn ngữ ≠ tên nước. |
| 4 | *Sie spricht Deutschisch.* | *Sie spricht **Deutsch**.* | `Deutsch` là ngoại lệ. |
| 5 | *Ich spreche das Deutsch.* | *Ich spreche Deutsch.* | Không dùng mạo từ trước ngôn ngữ. |
| 6 | *Ich war in Spanisch.* | *Ich war in **Spanien**.* | `in` + tên nước. |
| 7 | *Ich komme aus der Polen.* | *Ich komme aus Polen.* | `Polen` không có mạo từ. |
| 8 | *Wir kommen aus Niederlande.* | *Wir kommen aus **den Niederlanden**.* | Số nhiều, có mạo từ. |

---

### HỌC PHẦN 4: PHƯƠNG HƯỚNG (`HIMMELSRICHTUNGEN`)

#### 4.1. Tám hướng
| Tiếng Việt | Danh từ (đều **der**) | Tính từ | Viết tắt (Đức) | Viết tắt (VN) |
| :--- | :--- | :--- | :--- | :--- |
| Bắc | der **Norden** | **nördlich** | N | B |
| Nam | der **Süden** | **südlich** | S | N |
| Đông | der **Osten** | **östlich** | O | Đ |
| Tây | der **Westen** | **westlich** | W | T |
| Đông Bắc | der **Nordosten** | **nordöstlich** | NO | ĐB |
| Tây Bắc | der **Nordwesten** | **nordwestlich** | NW | TB |
| Đông Nam | der **Südosten** | **südöstlich** | SO | ĐN |
| Tây Nam | der **Südwesten** | **südwestlich** | SW | TN |
* **Cách lập tính từ:** bỏ `-en` cuối danh từ rồi thêm **`-lich`** (*Norden → nördlich* có Umlaut; *Nordosten → nordöstlich*; *Westen → westlich* không Umlaut).
* Giữa bản đồ là **die Mitte** (*in der Mitte von …*).

#### 4.2. Hai cách nói — KHÁC NGHĨA (quy tắc cốt lõi)
| | **Cách 1: `im` + Danh từ hướng + `von`** | **Cách 2: Tính từ hướng + `von`** |
| :--- | :--- | :--- |
| Dùng khi | A **nằm trong** vùng B (B là nước / vùng / thành phố chứa A) | A và B là **hai nơi tách rời**; A ở phía X **so với** B |
| Cấu trúc | `A liegt im Norden von B.` | `A liegt nördlich von B.` |
| Ví dụ (🔊) | „München liegt **im Süden von** Deutschland.“ | „Hannover liegt **südlich von** Hamburg.“ |
| Dịch | München nằm ở miền nam nước Đức. | Hannover nằm ở phía nam của Hamburg. |
| Ví dụ (🔊) | „Berlin liegt **im Nordosten von** Deutschland.“ | „Polen liegt **östlich von** Deutschland.“ |
| Dịch | Berlin nằm ở miền đông bắc nước Đức. | Ba Lan nằm ở phía đông của nước Đức. |
* 🔑 **Câu hỏi kiểm tra:** *"A có nằm bên trong B không?"* **Có** → `im …`. **Không** → tính từ `…lich`.
* ⚠️ **Sai kinh điển:** *„Hanoi liegt nördlich von Vietnam.“* (Hà Nội nằm **trong** Việt Nam) → đúng: *„Hanoi liegt im Norden von Vietnam.“* Và *„Hanoi liegt nördlich von Hue.“* (Hà Nội nằm ở phía bắc **của Huế**).
* `im` = `in dem` (danh từ giống đực: `der Norden` → `im Norden`).

#### 4.3. Sáu câu trên bảng giảng — đã sửa lỗi
| # | Tiếng Việt | Bảng giảng viết | **Chuẩn dùng trong web** (🔊) |
| :-: | :--- | :--- | :--- |
| 1 | Berlin nằm ở hướng Đông Bắc của Đức. | ~~Berlin liegt nordöstlich von Deutschland.~~ | **Berlin liegt im Nordosten von Deutschland.** |
| 2 | München nằm ở hướng Nam của Đức. | München liegt im Süden von Deutschland. ✅ | **München liegt im Süden von Deutschland.** |
| 3 | Bremen nằm ở hướng Tây Bắc của Đức. | ~~Bremen liegt nordwestlich von Deutschland.~~ | **Bremen liegt im Nordwesten von Deutschland.** |
| 4 | Hannover nằm ở hướng nam của Hamburg. | Hannover liegt südlich von Hamburg. ✅ | **Hannover liegt südlich von Hamburg.** |
| 5 | Dresden nằm ở hướng đông của Köln. | ~~Dresden liegt im Osten von Köln.~~ | **Dresden liegt östlich von Köln.** |
| 6 | Bonn nằm ở hướng tây nam của Rostock. | Bonn liegt südwestlich von Rostock. ✅ | **Bonn liegt südwestlich von Rostock.** |
> Giải thích hiển thị cho dòng 1, 3, 5: Berlin và Bremen **nằm trong** nước Đức → dùng `im …`. Dresden **không nằm trong** Köln (hai thành phố riêng) → dùng `östlich von`.

#### 4.4. Thêm ví dụ (đã kiểm chứng địa lý) — nằm **trong** vùng (`im … von`)
| Câu (🔊) | Dịch |
| :--- | :--- |
| Hanoi liegt **im Norden von** Vietnam. | Hà Nội nằm ở miền bắc Việt Nam. |
| Saigon liegt **im Süden von** Vietnam. | Sài Gòn nằm ở miền nam Việt Nam. |
| Da Nang liegt **in der Mitte von** Vietnam. | Đà Nẵng nằm ở miền trung Việt Nam. |
| Haiphong liegt **im Nordosten von** Vietnam. | Hải Phòng nằm ở phía đông bắc Việt Nam. |
| Köln liegt **im Westen von** Deutschland. | Köln nằm ở miền tây nước Đức. |
| Dresden liegt **im Osten von** Deutschland. | Dresden nằm ở miền đông nước Đức. |
| Spanien liegt **im Südwesten von** Europa. | Tây Ban Nha nằm ở phía tây nam châu Âu. |
| Griechenland liegt **im Südosten von** Europa. | Hy Lạp nằm ở phía đông nam châu Âu. |
| Finnland liegt **im Norden von** Europa. | Phần Lan nằm ở phía bắc châu Âu. |

#### 4.5. Thêm ví dụ — hai nơi **tách rời** (`…lich von`)
| Câu (🔊) | Dịch |
| :--- | :--- |
| München liegt **südlich von** Berlin. | München nằm ở phía nam của Berlin. |
| Hamburg liegt **nördlich von** Hannover. | Hamburg nằm ở phía bắc của Hannover. |
| Köln liegt **westlich von** Dresden. | Köln nằm ở phía tây của Dresden. |
| Rostock liegt **nordöstlich von** Köln. | Rostock nằm ở phía đông bắc của Köln. |
| Polen liegt **östlich von** Deutschland. | Ba Lan nằm ở phía đông của nước Đức. |
| Frankreich liegt **westlich von** Deutschland. | Pháp nằm ở phía tây của nước Đức. |
| Dänemark liegt **nördlich von** Deutschland. | Đan Mạch nằm ở phía bắc của nước Đức. |
| Wien liegt **östlich von** Salzburg. | Viên nằm ở phía đông của Salzburg. |
| Hanoi liegt **nördlich von** Hue. | Hà Nội nằm ở phía bắc của Huế. |

#### 4.6. 8 lỗi hay gặp
| # | Sai ❌ | Đúng ✅ | Lý do |
| :-: | :--- | :--- | :--- |
| 1 | *Hanoi liegt nördlich von Vietnam.* | *Hanoi liegt im Norden von Vietnam.* | Hà Nội nằm **trong** Việt Nam. |
| 2 | *München liegt südlich von Deutschland.* | *München liegt im Süden von Deutschland.* | München nằm trong Đức. |
| 3 | *Dresden liegt im Osten von Köln.* | *Dresden liegt östlich von Köln.* | Hai thành phố tách rời. |
| 4 | *Polen liegt im Osten von Deutschland.* | *Polen liegt östlich von Deutschland.* | Ba Lan không nằm trong Đức. |
| 5 | *Köln liegt Westen von Deutschland.* | *Köln liegt im Westen von Deutschland.* | Thiếu `im`. |
| 6 | *Hamburg liegt im Nördlich von Hannover.* | *Hamburg liegt nördlich von Hannover.* | Tính từ không có `im`. |
| 7 | *Berlin liegt nordöstlich von Deutschland.* | *Berlin liegt im Nordosten von Deutschland.* | Berlin nằm trong Đức. |
| 8 | *Bremen liegt Nordwesten von Deutschland.* | *Bremen liegt im Nordwesten von Deutschland.* | Thiếu `im`. |

---

### HỌC PHẦN 5: CÂU HỎI VÀ TRẬT TỰ TỪ (`SATZBAU`)

#### 5.1. Ba kiểu câu
| Kiểu | Quy tắc | Ví dụ (🔊) | Dịch |
| :--- | :--- | :--- | :--- |
| Câu trần thuật | **Chủ ngữ + V (vị trí 2) + …** | „Ich komme aus Russland.“ | Tôi đến từ Nga. |
| Câu hỏi **W-Frage** | **W-từ + V + chủ ngữ + …?** | „Woher kommst du?“ | Bạn đến từ đâu? |
| Câu hỏi **Ja/Nein** | **V + chủ ngữ + …?** | „Sprichst du Russisch?“ · „Trinken wir zusammen Kaffee?“ | Bạn có nói tiếng Nga không? · Chúng ta cùng uống cà phê nhé? |
* **Động từ luôn ở vị trí 2** trong câu trần thuật và câu hỏi W-Frage. Nếu một thành phần khác (trạng ngữ) đứng đầu thì **chủ ngữ ra sau động từ**: *„Gestern waren wir in Hai Phong.“*

#### 5.2. Các từ để hỏi (W-Fragen) đã học
| W-từ | Nghĩa | Ví dụ (🔊) | Trả lời |
| :--- | :--- | :--- | :--- |
| **Wie** | như thế nào | „Wie heißt du?“ | „Ich heiße Mai.“ |
| **Woher** | từ đâu | „Woher kommst du?“ | „Aus Polen.“ |
| **Wo** | ở đâu | „Wo wohnst du?“ | „In Berlin.“ |
| **Was** | cái gì | „Was ist das?“ | „Das ist ein Kuli.“ |
| **Wann** | khi nào | „Wann warst du in Madrid?“ | „Letzte Woche.“ |

#### 5.3. Sáu câu sắp xếp trên bảng giảng (đã đối chiếu)
| # | Các từ bị xáo | Câu đúng (🔊) | Dịch |
| :-: | :--- | :--- | :--- |
| 1 | du – Woher – kommst – ? | *Woher kommst du?* | Bạn đến từ đâu? |
| 2 | Russland – aus – komme – Ich | *Ich komme aus Russland.* | Tôi đến từ Nga. |
| 3 | mal – war – schon – in – Ich – Moskau | *Ich war schon mal in Moskau.* | Tôi đã từng ở Moskva. |
| 4 | Russisch – Sprichst – du – ? | *Sprichst du Russisch?* | Bạn có nói tiếng Nga không? |
| 5 | ich – Nein – Englisch – spreche – und – Französisch – Deutsch | *Nein, ich spreche Deutsch, Englisch und Französisch.* | Không, tôi nói tiếng Đức, tiếng Anh và tiếng Pháp. |
| 6 | zusammen – wir – Trinken – Kaffee – ? | *Trinken wir zusammen Kaffee?* | Chúng ta cùng uống cà phê nhé? |

#### 5.4. Chia động từ cần nhớ (bảng nhanh)
| Ngôi | sprechen | kommen | sagen | trinken | sein |
| :--- | :--- | :--- | :--- | :--- | :--- |
| ich | spreche | komme | sage | trinke | bin / war |
| du | **sprichst** | kommst | sagst | trinkst | bist / warst |
| er/sie/es | **spricht** | kommt | sagt | trinkt | ist / war |
| wir | sprechen | kommen | sagen | trinken | sind / waren |
| ihr | sprecht | kommt | sagt | trinkt | seid / wart |
| sie/Sie | sprechen | kommen | sagen | trinken | sind / waren |
* `sprechen`: `e → i` ở `du` và `er/sie/es`, ngôi `ihr` **không** đổi.
* Trạng từ `schon mal`, `zusammen` đứng **sau** chủ ngữ (trong câu đảo: sau cả động từ và chủ ngữ).

#### 5.5. 8 lỗi hay gặp
| # | Sai ❌ | Đúng ✅ | Lý do |
| :-: | :--- | :--- | :--- |
| 1 | *Woher du kommst?* | *Woher kommst du?* | W-Frage: động từ ở vị trí 2. |
| 2 | *Du sprichst Russisch?* (viết như câu hỏi chuẩn) | *Sprichst du Russisch?* | Câu hỏi Ja/Nein: động từ đứng đầu. |
| 3 | *Ich komme Russland aus.* | *Ich komme aus Russland.* | `aus` là giới từ, không tách. |
| 4 | *Ich spreche Englisch, Deutsch, und Französisch.* | *Ich spreche Englisch, Deutsch und Französisch.* | Liệt kê: dấu phẩy rồi `und`, không dấu phẩy trước `und`. |
| 5 | *Gestern wir waren in Köln.* | *Gestern waren wir in Köln.* | Động từ ở vị trí 2. |
| 6 | *Wir trinken zusammen Kaffee?* (câu hỏi) | *Trinken wir zusammen Kaffee?* | Câu hỏi Ja/Nein. |
| 7 | *War du schon mal in Rom?* | *Warst du schon mal in Rom?* | `du warst`. |
| 8 | *Ich schon mal war in Moskau.* | *Ich war schon mal in Moskau.* | Động từ ở vị trí 2. |

---

### HỌC PHẦN 6: HỘI THOẠI — „IM DEUTSCHKURS“ (CÓ DỊCH + AUDIO)

#### 6.1. Hội thoại trên bảng giảng (🔊 từng dòng)
| Lượt | Câu | Dịch |
| :-: | :--- | :--- |
| A | *„Entschuldigung, ist hier frei?“* | Xin lỗi, ở đây còn trống không ạ? |
| B | *„Ja, bitte. Sind Sie auch im Deutschkurs?“* | Vâng, mời bạn. Bạn cũng học lớp tiếng Đức à? |
| A | *„Ja. Sagen wir „du“?“* | Vâng. Chúng ta xưng „du“ nhé? |
| B | *„Okay. Woher kommst du?“* | Được. Bạn đến từ đâu? |
| A | *„Ich komme aus Espana.“* ⚠️ | Mình đến từ Espana (viết sai chính tả). |
| B | *„Ach, aus Spanien.“* | À, từ Tây Ban Nha. |
| A | *„Ja, aus Spanien. Warst du schon mal in Spanien?“* | Vâng, từ Tây Ban Nha. Bạn đã từng ở Tây Ban Nha chưa? |
| B | *„Ja, ich war in Madrid.“* | Rồi, mình đã ở Madrid. |
* ⚠️ `Espana` là cách viết tiếng Tây Ban Nha (`España`); tiếng Đức viết **Spanien** — người B sửa lại.
* **Từ để điền vào chỗ trống trong bài (bảng giảng):** *aus Spanien · bitte · frei · Entschuldigung · ich · im Deutschkurs · komme · sagen · schon mal · warst · woher*.

#### 6.2. `duzen` hay `siezen`?
| | **siezen** (xưng *Sie*) | **duzen** (xưng *du*) |
| :--- | :--- | :--- |
| Dùng với | người lạ, người lớn tuổi, cấp trên | bạn bè, người thân, trẻ em, bạn cùng lớp |
| Câu hỏi | *Woher kommen Sie?* | *Woher kommst du?* |
| Đề nghị chuyển | | *„Sagen wir „du“?“* · *„Wir können „du“ sagen.“* |

#### 6.3. Ba hội thoại bổ sung (🔊)
**Hội thoại 1 — Hỏi đồ vật:**
* *Lehrerin:* „Was ist das?“ — Đây là gì? · *Tom:* „Ist das ein Handy?“ — Đây có phải điện thoại không? · *Lehrerin:* „Nein, das ist kein Handy.“ — Không, đây không phải điện thoại. · *Tom:* „Dann ist das ein Radio?“ — Vậy đây là cái đài? · *Lehrerin:* „Ja, genau.“ — Vâng, đúng rồi.

**Hội thoại 2 — Hôm qua bạn ở đâu?**
* *Lena:* „Wo warst du gestern?“ — Hôm qua bạn ở đâu? · *Jan:* „Ich war in der Oper.“ — Mình ở nhà hát opera. · *Lena:* „Und? Wie war es?“ — Thế nào? · *Jan:* „Es war fantastisch!“ — Tuyệt vời!

**Hội thoại 3 — Ngôn ngữ và quê quán:**
* *Mai:* „Woher kommt dein Lehrer?“ — Thầy giáo của bạn đến từ đâu? · *Tom:* „Er kommt aus Österreich.“ — Thầy đến từ Áo. · *Mai:* „Spricht er Deutsch?“ — Thầy nói tiếng Đức à? · *Tom:* „Ja, und ein bisschen Französisch.“ — Vâng, và một chút tiếng Pháp.

---

### HỌC PHẦN 7: ĐỌC HIỂU BỔ SUNG (CÓ DỊCH + AUDIO)

#### 7.1. Văn bản: *„Hallo, ich bin Lan“* (sein, Länder, Sprachen)
> *„Hallo, ich bin Lan. Ich komme aus Vietnam und wohne jetzt in Berlin. Meine Muttersprache ist Vietnamesisch, aber ich spreche auch Deutsch und ein bisschen Englisch. Gestern war ich mit meiner Freundin im Theater. Sie kommt aus Polen und spricht Polnisch. Das Theater war sehr schön.“*
> **Dịch:** *„Chào, mình là Lan. Mình đến từ Việt Nam và hiện sống ở Berlin. Tiếng mẹ đẻ của mình là tiếng Việt, nhưng mình cũng nói tiếng Đức và một chút tiếng Anh. Hôm qua mình đã ở nhà hát cùng bạn gái. Bạn ấy đến từ Ba Lan và nói tiếng Ba Lan. Nhà hát rất đẹp.“*
* Phân tích: *ich bin* (Präsens) · *war ich* (Präteritum, `gestern`) · *aus Vietnam* (nước không mạo từ) · *spricht Polnisch* (không mạo từ) · *war sehr schön* (`es`/`das Theater` → `war`).

#### 7.2. Văn bản: *„Das ist mein Klassenzimmer“* (Artikel, kein)
> *„Das ist mein Klassenzimmer. Hier ist eine Tafel und ein Tisch. Der Tisch ist alt. Das ist kein Computer, das ist ein Fernseher. Mein Handy liegt auf dem Tisch. Es ist neu. Wir haben kein Radio, aber wir haben ein Whiteboard.“*
> **Dịch:** *„Đây là phòng học của mình. Ở đây có một cái bảng và một cái bàn. Cái bàn thì cũ. Đây không phải máy tính, đây là tivi. Điện thoại của mình nằm trên bàn. Nó còn mới. Chúng mình không có cái đài, nhưng có một cái bảng trắng.“*
* Phân tích: *eine Tafel / ein Tisch* (lần đầu nhắc → `ein/eine`) · *Der Tisch* (đã biết → `der`) · *kein Computer* · *kein Radio* · *liegt* (động từ `liegen`) · *Es ist neu* (`es` thay `das Handy`).

#### 7.3. Văn bản: *„Deutschland und seine Nachbarn“* (Himmelsrichtungen)
> *„Deutschland liegt in der Mitte von Europa. Dänemark liegt nördlich von Deutschland. Polen liegt östlich von Deutschland. Frankreich liegt westlich von Deutschland. Österreich und die Schweiz liegen südlich von Deutschland. Hamburg liegt im Norden von Deutschland, und München liegt im Süden von Deutschland.“*
> **Dịch:** *„Nước Đức nằm ở trung tâm châu Âu. Đan Mạch nằm ở phía bắc của nước Đức. Ba Lan nằm ở phía đông của nước Đức. Pháp nằm ở phía tây của nước Đức. Áo và Thụy Sĩ nằm ở phía nam của nước Đức. Hamburg nằm ở miền bắc nước Đức, còn München nằm ở miền nam nước Đức.“*
* Phân tích: các **nước láng giềng** (tách rời) dùng `…lich von Deutschland`; các **thành phố trong nước Đức** dùng `im Norden/Süden von Deutschland`.

---

### HỌC PHẦN 8: BẢNG TỔNG HỢP & ĐẶC TẢ 6 SƠ ĐỒ SVG (`static/js/on_tap_a1_b13_svg.js`)

#### 8.1. Bảng tổng hợp (Cheat Sheet — in được 1 trang)
| Chủ điểm | Ghi nhớ nhanh |
| :--- | :--- |
| **Mạo từ Nominativ** | m: `der / ein / kein` · f: `die / eine / keine` · n: `das / ein / kein` · PL: `die / — / keine`. |
| **Khi nào dùng** | Đã biết → `der/die/das`; lần đầu → `ein/eine`; phủ định danh từ → `kein/keine`. |
| **Hỏi – đáp** | `Was ist das? Das ist ein …` · `Ist das ein …? Nein, das ist kein … Das ist ein …` |
| **sein** | `bin/war · bist/warst · ist/war · sind/waren · seid/wart · sind/waren` |
| **Dấu hiệu** | `jetzt/heute` → Präsens; `gestern/früher` → Präteritum. |
| **Ngôn ngữ** | Tên nước + `-isch` (ngoại lệ: `Deutsch, Englisch, Französisch`); viết hoa; không mạo từ. |
| **Quê quán** | `aus` + nước (`aus der Türkei, aus den Niederlanden`); `in` + nước (ở). |
| **Phương hướng** | **Trong** vùng: `im Norden von …`. **Tách rời**: `nördlich von …`. |
| **Trật tự** | Động từ ở **vị trí 2**; câu hỏi Ja/Nein: động từ **đứng đầu**. |

#### 8.2. Đặc tả 6 sơ đồ SVG
Mỗi sơ đồ có tiêu đề `Sơ đồ V#: …` (tiếng Việt), nhãn tiếng Đức, hoạt động đúng ở Dark/Light, nút `◀ n / N ▶` đổi ví dụ, và mọi câu Đức có nút 🔊. Dữ liệu lấy từ các bảng ở Phần 4 (không tự bịa).
| Mã | Đặt ở học phần | Tên sơ đồ | Hành vi bắt buộc |
| :-: | :-: | :--- | :--- |
| **V1** | 1 | **Bảng mạo từ tương tác** | Chọn **danh từ** (từ Chủ đề A) → hiện hàng giống/số, 3 mạo từ (`der/ein/kein`…) được tô sáng đúng ô, câu mẫu *„Das ist ein Kuli. Der Kuli ist neu.“* + dịch + 🔊. Số nhiều: ô `ein` hiện `✗`. |
| **V2** | 1 | **Cỗ máy hỏi – đáp `Ist das ein …?`** | Chọn vật hỏi + vật thật (hai danh từ khác nhau) → sinh *„Ist das ein Heft? Nein, das ist kein Heft. Das ist ein Buch.“* với mạo từ đúng cho cả giống đực / cái / trung và số nhiều (`Sind das …? … keine …`); dịch + 🔊. |
| **V3** | 2 | **Đường thời gian `sein`** | Trục `gestern ◀ ● ▶ heute`. Chọn ngôi → hiện `bin/war`, `bist/warst`… và câu mẫu của bảng 2.3 theo thì; bảng chia 6 ngôi đổi theo thì. |
| **V4** | 3 | **Bản đồ quốc gia – ngôn ngữ** | Danh sách quốc gia (13 nước bảng giảng + mở rộng). Bấm nước → hiện: tên nước (kèm `die` nếu có), ngôn ngữ, câu `Ich komme aus …`, `Ich spreche …`, `Ich war in …`. Nước có mạo từ hiện nhãn **"có mạo từ"**; `Belgien` và `Ägypten` hiện chú thích sửa lỗi. Dữ liệu từ Phụ lục A3. |
| **V5** | 4 | **La bàn 8 hướng** | La bàn có 8 mũi tên + `Mitte`. Chọn hướng → hiện danh từ (`der Norden`), tính từ (`nördlich`), viết tắt Đức và Việt. **Hai tab:** *"Nằm trong"* hiển thị cặp từ bảng A6 loại `INSIDE` (`im Norden von`); *"Tách rời"* hiển thị cặp loại `OUTSIDE` (`nördlich von`). **Cấm** dùng cùng một cặp A–B cho cả hai tab. Có ô kiểm tra nhanh *"A có nằm trong B không?"*. |
| **V6** | 6 | **Hội thoại „Im Deutschkurs“** | Bóng nói A và B. Nút ▶ phát từng lượt (8 lượt của bảng 6.1), có bật/tắt dịch; lượt `Espana` hiện chú thích sửa lỗi. |

---

## PHẦN 3: KHO 150 BÀI TẬP ĐỘC NHẤT (`lessons/a1/seed_a1_b13.py`) — 18 DẠNG BÀI

Toàn bộ **150 câu** dưới đây là câu **mới sáng tác** (chỉ lấy ý tưởng từ bảng giảng, **không bê nguyên**). Chủ ngữ **xoay đủ 9 ngôi** (`ich, du, er, sie, es, wir, ihr, sie (họ), Sie`) cùng tên riêng (Lan, Mai, Tom, Jan, Frau Kim…), nhiều bối cảnh (lớp học, nhà hát, quán bar, bản đồ). Mọi dữ kiện địa lý đã được kiểm chứng và đối chiếu với Phụ lục A6.

> 🔒 **Ràng buộc nội dung:** bài này chỉ dùng **Nominativ** cho mạo từ (`ein/eine/kein/keine`, `der/die/das`). **Cấm** `einen/keinen/den` trong đáp án của phần mạo từ. Câu về phương hướng **chỉ** dùng cặp địa điểm có trong bảng A6, theo đúng loại `INSIDE` (`im … von`) hoặc `OUTSIDE` (`…lich von`).

### 3.1. Bảng phân bổ 150 câu theo 18 dạng
| STT | Mã dạng (`type`) | Tên dạng bài hiển thị | Số lượng | Mã câu | Trọng tâm |
| :-: | :--- | :--- | :-: | :-: | :--- |
| 1 | `trac_nghiem` | Trắc nghiệm | **16** | 1–16 | Mạo từ, `kein`, `sein`, ngôn ngữ, phương hướng |
| 2 | `dien_khuyet` | Điền khuyết | **16** | 17–32 | `ein/eine/kein/keine`, `sein`, `aus`, `im` |
| 3 | `dich_nghia_vd` | Dịch từ: Việt → Đức | **6** | 33–38 | Danh từ kèm mạo từ |
| 4 | `dich_nghia_dv` | Dịch từ / câu ngắn: Đức → Việt | **6** | 39–44 | Từ vựng, câu hỏi ngắn |
| 5 | `noi_o` | Nối ô (Matching) | **12** | 45–56 | Mạo từ, `sein`, quốc gia – ngôn ngữ, phương hướng, hỏi – đáp |
| 6 | `dien_tao_cau` | Điền 2 chỗ trống tạo câu | **12** | 57–68 | `ein/kein`, `sein`, `aus/in`, phương hướng |
| 7 | `nghe_dien` | Nghe `de-DE` và điền từ | **8** | 69–76 | Nghe và điền |
| 8 | `dich_cau_vd` | Dịch câu: Việt → Đức | **8** | 77–84 | Câu hoàn chỉnh |
| 9 | `dich_cau_dv` | Dịch câu: Đức → Việt | **8** | 85–92 | Câu / đoạn ngắn |
| 10 | `sap_xep_cau` | Sắp xếp từ thành câu | **10** | 93–102 | Trật tự từ, câu hỏi |
| 11 | `phan_loai_giong` | Phân loại `der / die / das` | **4** | 103–106 | Đồ vật trong lớp |
| 12 | `tim_loi_sai` | Tìm lỗi và sửa câu | **10** | 107–116 | Mạo từ, `sein`, `aus`, ngôn ngữ, phương hướng |
| 13 | `dung_sai` | Đọc hiểu Đúng / Sai | **6** | 117–122 | 2 đoạn văn × 3 mệnh đề |
| 14 | `hoi_thoai_sap_xep` | Sắp xếp hội thoại | **4** | 123–126 | Hội thoại ở lớp học |
| 15 | `chia_sein_bang` 🆕 | **Điền bảng chia `sein` (6 ngôi)** | **4** | 127–130 | Präsens và Präteritum |
| 16 | `viet_lai_cau_kein` 🆕 | **Viết câu trả lời phủ định `Nein, das ist kein …`** | **6** | 131–136 | `kein/keine` + `ein/eine` |
| 17 | `chon_huong_la_ban` 🆕 | **Nhìn la bàn chọn hướng** | **6** | 137–142 | 8 hướng (danh từ và tính từ) |
| 18 | `chon_cau_dia_ly` 🆕 | **Nhìn bản đồ chọn câu đúng** | **8** | 143–150 | `im … von` hay `…lich von` |
| | | **TỔNG CỘNG** | **150** | 1–150 | **100% độc nhất + QA Zero-Bug** |

### 3.2. Đặc tả giao diện và chấm điểm cho 4 dạng bài MỚI (🆕) — dùng lại component cũ cho các dạng còn lại
| Dạng | Giao diện người học | Dữ liệu (`question object`) | Quy tắc chấm điểm |
| :--- | :--- | :--- | :--- |
| `chia_sein_bang` | Bảng 6 hàng (`ich / du / er·sie·es / wir / ihr / sie·Sie`), mỗi hàng 1 ô nhập; có nhãn **Präsens** hoặc **Präteritum** | `tense`, `rows` = 6 × {`pronoun`, `accepted_answers`}, `translation_vi` | Đúng khi **cả 6 ô** đúng; ô sai tô đỏ và hiện dạng đúng; không phân biệt hoa thường. |
| `viet_lai_cau_kein` | Hiển thị câu hỏi `Ist das ein X?` kèm **gợi ý vật thật** (từ + hình emoji hoặc chữ); người học **gõ cả câu trả lời** | `question_de`, `real_object`, `accepted_answers`, `translation_vi` | So khớp không phân biệt hoa thường, bỏ dấu câu cuối; chấp nhận một hoặc hai câu viết liền, đúng mạo từ. |
| `chon_huong_la_ban` | **La bàn SVG** tô sáng một hướng; 4 lựa chọn (danh từ hoặc tính từ) | `direction_code` (`N, NO, O, SO, S, SW, W, NW`), `mode` (`noun`/`adjective`), `options`, `correct_option_id`, `translation_vi`, `explanation` | Trắc nghiệm một đáp án; voice đọc **đáp án đúng**. |
| `chon_cau_dia_ly` | **Bản đồ SVG** đơn giản đánh dấu A và B (hoặc A trong B); 4 câu tiếng Đức | `fact_id` (khóa trong A6), `options`, `correct_option_id`, `translation_vi`, `explanation` | Trắc nghiệm một đáp án; đáp án đúng **phải khớp bảng A6** (loại `INSIDE` hay `OUTSIDE`). |

> 🔊 **Voice:** sau khi trả lời, nút `🔊` đọc **câu tiếng Đức đúng đầy đủ**. Không đọc `___`, `[1]`, `→`, `↔`, emoji.
> 🈯 **Quy tắc `Dịch` theo dạng:** `dich_nghia_vd` = nghĩa tiếng Việt của đề kèm đáp án Đức; `dich_nghia_dv`, `dich_cau_dv` = **đáp án tiếng Việt**; `dien_tao_cau`, `dich_cau_vd`, `sap_xep_cau` = **nghĩa tiếng Việt của câu đáp án**; `nghe_dien` = bản dịch câu nghe; `noi_o`, `phan_loai_*` = dịch từng cặp / hàng; `hoi_thoai_sap_xep` = dịch từng lượt. **Không được để trống phần dịch.**
> 🔠 So khớp **không phân biệt hoa thường**; chấp nhận `ä/ö/ü/ß` gõ thành `ae/oe/ue/ss`.

### 3.3. Danh sách chi tiết 150 câu hỏi
> **Quy ước:** `Đề` — nội dung câu hỏi; `Lựa chọn` — chỉ có ở dạng trắc nghiệm / chọn; `Đáp án` — các đáp án chấp nhận cách nhau bởi ` / ` (ô trống: `[1] …; [2] …`); `Dịch` — bản dịch tiếng Việt; `Giải thích` — **luôn chứa đáp án**.

#### NHÓM 1: TRẮC NGHIỆM (`trac_nghiem` — Câu 1 → 16)

**Câu 1** · `trac_nghiem`
- Đề: Chọn mạo từ đúng: „Das ist ___ Kuli.“
- Lựa chọn: A. ein | B. eine | C. einen | D. einem
- Đáp án: A. ein
- Dịch: Đây là một cây bút bi.
- Giải thích: `der Kuli` là giống đực; ở Nominativ mạo từ không xác định là **ein** → *Das ist ein Kuli.*

**Câu 2** · `trac_nghiem`
- Đề: Chọn mạo từ đúng: „Ist das ___ Brille? — Ja, das ist eine Brille.“
- Lựa chọn: A. ein | B. eine | C. kein | D. der
- Đáp án: B. eine
- Dịch: Đây có phải một chiếc kính không? — Vâng, đây là một chiếc kính.
- Giải thích: `die Brille` là giống cái → **eine** Brille.

**Câu 3** · `trac_nghiem`
- Đề: Chọn từ đúng: „Nein, das ist ___ Tisch. Das ist ein Stuhl.“
- Lựa chọn: A. nicht | B. kein | C. keine | D. eine
- Đáp án: B. kein
- Dịch: Không, đây không phải cái bàn. Đây là cái ghế.
- Giải thích: Phủ định danh từ giống đực `der Tisch` → **kein** Tisch.

**Câu 4** · `trac_nghiem`
- Đề: Chọn từ đúng: „Nein, das ist ___ Tasche. Das ist ein Rucksack.“
- Lựa chọn: A. kein | B. keine | C. nicht | D. ein
- Đáp án: B. keine
- Dịch: Không, đây không phải cái túi. Đây là một chiếc ba lô.
- Giải thích: `die Tasche` là giống cái → **keine** Tasche.

**Câu 5** · `trac_nghiem`
- Đề: Chọn mạo từ xác định đúng (vật đã biết): „___ Buch ist alt.“
- Lựa chọn: A. Der | B. Die | C. Das | D. Den
- Đáp án: C. Das
- Dịch: Quyển sách (đó) thì cũ.
- Giải thích: `das Buch` là giống trung → **Das** Buch ist alt.

**Câu 6** · `trac_nghiem`
- Đề: Chọn cặp mạo từ đúng: „Das ist ___ Handy. ___ Handy ist neu.“
- Lựa chọn: A. ein / Das | B. das / Ein | C. ein / Ein | D. das / Das
- Đáp án: A. ein / Das
- Dịch: Đây là một chiếc điện thoại. Chiếc điện thoại (đó) thì mới.
- Giải thích: Lần đầu nhắc đến → `ein`; lần sau đã biết → `das`: **ein / Das**.

**Câu 7** · `trac_nghiem`
- Đề: Chọn từ đúng (số nhiều): „Das sind ___ Kinder.“ (phủ định)
- Lựa chọn: A. kein | B. keine | C. keinen | D. nicht
- Đáp án: B. keine
- Dịch: Đây không phải những đứa trẻ.
- Giải thích: Số nhiều phủ định dùng **keine**.

**Câu 8** · `trac_nghiem`
- Đề: Chọn dạng đúng: „Wo ___ du gestern?“
- Lựa chọn: A. bist | B. warst | C. war | D. waren
- Đáp án: B. warst
- Dịch: Hôm qua bạn ở đâu?
- Giải thích: `gestern` → Präteritum; `du` + `sein` → **warst**.

**Câu 9** · `trac_nghiem`
- Đề: Chọn dạng đúng: „Wir ___ jetzt in der Bar.“
- Lựa chọn: A. sind | B. waren | C. seid | D. bin
- Đáp án: A. sind
- Dịch: Bây giờ chúng tôi đang ở quán bar.
- Giải thích: `jetzt` → Präsens; `wir` + `sein` → **sind**.

**Câu 10** · `trac_nghiem`
- Đề: Chọn dạng đúng: „Gestern ___ es sehr schön in Hai Phong.“
- Lựa chọn: A. ist | B. war | C. waren | D. wart
- Đáp án: B. war
- Dịch: Hôm qua ở Hải Phòng rất đẹp.
- Giải thích: `gestern` → quá khứ; `es` + `sein` → **war**.

**Câu 11** · `trac_nghiem`
- Đề: Chọn dạng đúng: „Ihr ___ gestern im Theater, oder?“
- Lựa chọn: A. seid | B. wart | C. warst | D. waren
- Đáp án: B. wart
- Dịch: Hôm qua các bạn ở nhà hát, đúng không?
- Giải thích: `ihr` + `sein` ở Präteritum là **wart**.

**Câu 12** · `trac_nghiem`
- Đề: Chọn từ đúng: „In Polen spricht man ___.“
- Lựa chọn: A. Polisch | B. Polnisch | C. Polonisch | D. Polen
- Đáp án: B. Polnisch
- Dịch: Ở Ba Lan người ta nói tiếng Ba Lan.
- Giải thích: Polen → **Polnisch** (tên nước + `-isch`, bỏ đuôi).

**Câu 13** · `trac_nghiem`
- Đề: Chọn mạo từ đúng: „Woher kommst du? — Aus ___ Türkei.“
- Lựa chọn: A. dem | B. der | C. die | D. den
- Đáp án: B. der
- Dịch: Bạn đến từ đâu? — Từ Thổ Nhĩ Kỳ.
- Giải thích: `die Türkei` có mạo từ, sau `aus` đổi thành **der** → *aus der Türkei*.

**Câu 14** · `trac_nghiem`
- Đề: Chọn cách nói đúng: „Hamburg liegt ___ von Hannover.“ (hai thành phố riêng biệt)
- Lựa chọn: A. im Norden | B. nördlich | C. nord | D. der Norden
- Đáp án: B. nördlich
- Dịch: Hamburg nằm ở phía bắc của Hannover.
- Giải thích: Hai nơi tách rời → dùng tính từ **nördlich** von.

**Câu 15** · `trac_nghiem`
- Đề: Chọn cách nói đúng: „München liegt ___ von Deutschland.“ (München nằm trong nước Đức)
- Lựa chọn: A. südlich | B. im Süden | C. Süden | D. südlichen
- Đáp án: B. im Süden
- Dịch: München nằm ở miền nam nước Đức.
- Giải thích: München nằm **trong** nước Đức → **im Süden** von Deutschland.

**Câu 16** · `trac_nghiem`
- Đề: Chọn dòng ghi đúng mạo từ của cả ba danh từ (bút bi – kính – vở):
- Lựa chọn: A. der Kuli – die Brille – das Heft | B. die Kuli – der Brille – das Heft | C. der Kuli – das Brille – die Heft | D. das Kuli – die Brille – der Heft
- Đáp án: A. der Kuli – die Brille – das Heft
- Dịch: bút bi – kính đeo mắt – quyển vở.
- Giải thích: **der Kuli**, **die Brille**, **das Heft** là giống đực, cái, trung tương ứng.

---

#### NHÓM 2: ĐIỀN KHUYẾT (`dien_khuyet` — Câu 17 → 32)

**Câu 17** · `dien_khuyet`
- Đề: Điền mạo từ không xác định: „Was ist das? — Das ist ___ Whiteboard.“
- Đáp án: ein
- Dịch: Đây là gì? — Đây là một cái bảng trắng.
- Giải thích: `das Whiteboard` giống trung → **ein** Whiteboard.

**Câu 18** · `dien_khuyet`
- Đề: Điền mạo từ không xác định: „Ist das ___ Tafel? — Nein, das ist keine Tafel.“
- Đáp án: eine
- Dịch: Đây có phải cái bảng không? — Không, đây không phải cái bảng.
- Giải thích: `die Tafel` giống cái → **eine** Tafel.

**Câu 19** · `dien_khuyet`
- Đề: Điền mạo từ phủ định: „Nein, das ist ___ Radio. Das ist ein Fernseher.“
- Đáp án: kein
- Dịch: Không, đây không phải cái đài. Đây là tivi.
- Giải thích: `das Radio` giống trung → **kein** Radio.

**Câu 20** · `dien_khuyet`
- Đề: Điền mạo từ phủ định: „Nein, das ist ___ Lampe. Das ist eine Uhr.“
- Đáp án: keine
- Dịch: Không, đây không phải cái đèn. Đây là cái đồng hồ.
- Giải thích: `die Lampe` giống cái → **keine** Lampe.

**Câu 21** · `dien_khuyet`
- Đề: Điền mạo từ xác định (vật đã nhắc): „___ Wörterbuch ist neu.“
- Đáp án: Das
- Dịch: Quyển từ điển (đó) thì mới.
- Giải thích: `das Wörterbuch` giống trung → **Das** Wörterbuch.

**Câu 22** · `dien_khuyet`
- Đề: Điền mạo từ xác định: „Ich habe eine Tasche. ___ Tasche ist neu.“
- Đáp án: Die
- Dịch: Tôi có một cái túi. Cái túi (đó) thì mới.
- Giải thích: Đã nhắc `eine Tasche` → lần sau dùng mạo từ xác định; `die Tasche` giống cái → **Die** Tasche.

**Câu 23** · `dien_khuyet`
- Đề: Điền mạo từ phủ định: „Das sind ___ Stühle. Das sind Tische.“
- Đáp án: keine
- Dịch: Đây không phải những cái ghế. Đây là những cái bàn.
- Giải thích: Số nhiều phủ định → **keine** Stühle.

**Câu 24** · `dien_khuyet`
- Đề: Chia `sein` ở Präsens: „Du ___ jetzt im Deutschkurs.“
- Đáp án: bist
- Dịch: Bây giờ bạn đang ở lớp tiếng Đức.
- Giải thích: `du` + `sein` ở Präsens là **bist**.

**Câu 25** · `dien_khuyet`
- Đề: Chia `sein` ở Präteritum: „Er ___ gestern nicht zu Hause.“
- Đáp án: war
- Dịch: Hôm qua anh ấy không ở nhà.
- Giải thích: `gestern` → Präteritum; `er` + `sein` → **war**.

**Câu 26** · `dien_khuyet`
- Đề: Chia `sein` ở Präsens: „Ihr ___ heute in der Oper.“
- Đáp án: seid
- Dịch: Hôm nay các bạn ở nhà hát opera.
- Giải thích: `ihr` + `sein` ở Präsens là **seid**.

**Câu 27** · `dien_khuyet`
- Đề: Chia `sein` ở Präteritum: „Meine Eltern ___ letzten Sommer in Spanien.“
- Đáp án: waren
- Dịch: Mùa hè năm ngoái bố mẹ tôi ở Tây Ban Nha.
- Giải thích: `meine Eltern` = `sie` (họ) → Präteritum **waren**.

**Câu 28** · `dien_khuyet`
- Đề: Chia `sein` ở Präteritum: „Frau Kim, ___ Sie schon mal in Berlin?“
- Đáp án: Waren
- Dịch: Bà Kim, bà đã từng ở Berlin chưa?
- Giải thích: `Sie` (lịch sự) + `sein` ở Präteritum là **Waren** (đứng đầu câu hỏi).

**Câu 29** · `dien_khuyet`
- Đề: Điền giới từ: „Ich komme ___ Frankreich.“
- Đáp án: aus
- Dịch: Tôi đến từ Pháp.
- Giải thích: Quê quán (`Woher?`) → giới từ **aus**.

**Câu 30** · `dien_khuyet`
- Đề: Điền tên nước: „Mein Freund spricht Russisch und kommt aus ___.“
- Đáp án: Russland
- Dịch: Bạn tôi nói tiếng Nga và đến từ nước Nga.
- Giải thích: Russisch ↔ **Russland**.

**Câu 31** · `dien_khuyet`
- Đề: Điền từ: „Köln liegt ___ Westen von Deutschland.“
- Đáp án: im
- Dịch: Köln nằm ở miền tây nước Đức.
- Giải thích: Köln nằm **trong** Đức → **im** Westen von Deutschland (`im` = `in dem`).

**Câu 32** · `dien_khuyet`
- Đề: Điền tính từ chỉ hướng: „Rostock liegt ___ von Köln.“ (hướng đông bắc; hai thành phố riêng)
- Đáp án: nordöstlich / nordoestlich
- Dịch: Rostock nằm ở phía đông bắc của Köln.
- Giải thích: Hai nơi tách rời → tính từ **nordöstlich** von Köln.

---

#### NHÓM 3: DỊCH TỪ VIỆT → ĐỨC (`dich_nghia_vd` — Câu 33 → 38)

**Câu 33** · `dich_nghia_vd`
- Đề: Dịch sang tiếng Đức (kèm mạo từ): „kính đeo mắt“
- Đáp án: die Brille / Brille
- Dịch: kính đeo mắt = die Brille
- Giải thích: Kính đeo mắt là **die Brille** (số nhiều: `die Brillen`).

**Câu 34** · `dich_nghia_vd`
- Đề: Dịch sang tiếng Đức (kèm mạo từ): „bảng (trong lớp học)“
- Đáp án: die Tafel / Tafel
- Dịch: bảng (lớp học) = die Tafel
- Giải thích: Cái bảng là **die Tafel** (số nhiều: `die Tafeln`).

**Câu 35** · `dich_nghia_vd`
- Đề: Dịch sang tiếng Đức (kèm mạo từ): „điện thoại di động“
- Đáp án: das Handy / Handy
- Dịch: điện thoại di động = das Handy
- Giải thích: Điện thoại di động là **das Handy** (số nhiều: `die Handys`).

**Câu 36** · `dich_nghia_vd`
- Đề: Dịch sang tiếng Đức (kèm mạo từ): „tiếng mẹ đẻ“
- Đáp án: die Muttersprache / Muttersprache
- Dịch: tiếng mẹ đẻ = die Muttersprache
- Giải thích: Tiếng mẹ đẻ là **die Muttersprache** (số nhiều: `die Muttersprachen`).

**Câu 37** · `dich_nghia_vd`
- Đề: Dịch sang tiếng Đức (kèm mạo từ): „thủ đô“
- Đáp án: die Hauptstadt / Hauptstadt
- Dịch: thủ đô = die Hauptstadt
- Giải thích: Thủ đô là **die Hauptstadt** (số nhiều: `die Hauptstädte`).

**Câu 38** · `dich_nghia_vd`
- Đề: Dịch sang tiếng Đức (kèm mạo từ): „phía tây“
- Đáp án: der Westen / Westen
- Dịch: phía tây = der Westen
- Giải thích: Phía tây là **der Westen**; tính từ tương ứng là `westlich`.

---

#### NHÓM 4: DỊCH TỪ / CÂU NGẮN ĐỨC → VIỆT (`dich_nghia_dv` — Câu 39 → 44)

**Câu 39** · `dich_nghia_dv`
- Đề: Dịch sang tiếng Việt: „das Wörterbuch“
- Đáp án: từ điển / quyển từ điển
- Dịch: das Wörterbuch = từ điển
- Giải thích: **das Wörterbuch** là quyển từ điển (số nhiều: `die Wörterbücher`).

**Câu 40** · `dich_nghia_dv`
- Đề: Dịch sang tiếng Việt: „der Fernseher“
- Đáp án: tivi / cái tivi / ti vi
- Dịch: der Fernseher = tivi
- Giải thích: **der Fernseher** là cái tivi (số nhiều: `die Fernseher`).

**Câu 41** · `dich_nghia_dv`
- Đề: Dịch sang tiếng Việt: „nördlich“
- Đáp án: phía bắc / ở phía bắc / thuộc phía bắc / hướng bắc
- Dịch: nördlich = ở phía bắc
- Giải thích: **nördlich** là tính từ chỉ hướng bắc, tương ứng danh từ `der Norden`.

**Câu 42** · `dich_nghia_dv`
- Đề: Dịch sang tiếng Việt: „Polnisch“
- Đáp án: tiếng Ba Lan
- Dịch: Polnisch = tiếng Ba Lan
- Giải thích: **Polnisch** là tiếng Ba Lan (nước: `Polen`).

**Câu 43** · `dich_nghia_dv`
- Đề: Dịch sang tiếng Việt: „Wo warst du gestern?“
- Đáp án: Hôm qua bạn đã ở đâu? / Hôm qua bạn ở đâu? / Bạn đã ở đâu hôm qua?
- Dịch: Hôm qua bạn đã ở đâu?
- Giải thích: **Wo warst du gestern?** dùng `sein` ngôi `du` ở Präteritum (`warst`) với `gestern`.

**Câu 44** · `dich_nghia_dv`
- Đề: Dịch sang tiếng Việt: „Warst du schon mal in Italien?“
- Đáp án: Bạn đã từng ở Ý chưa? / Bạn đã từng đến Ý chưa? / Bạn đã từng ở nước Ý chưa?
- Dịch: Bạn đã từng ở Ý chưa?
- Giải thích: **Warst du schon mal in Italien?** — `schon mal` = đã từng; `warst` = `sein` ngôi `du` quá khứ.

---

#### NHÓM 5: NỐI Ô (`noi_o` — Câu 45 → 56, mỗi bài 4 cặp)

**Câu 45** · `noi_o`
- Đề: Nối danh từ với nghĩa tiếng Việt. Cột trái: der Kuli | die Brille | das Heft | das Handy.
- Đáp án: der Kuli ↔ bút bi; die Brille ↔ kính đeo mắt; das Heft ↔ quyển vở; das Handy ↔ điện thoại di động
- Dịch: bút bi; kính đeo mắt; quyển vở; điện thoại di động.
- Giải thích: **der Kuli** = bút bi, **die Brille** = kính, **das Heft** = vở, **das Handy** = điện thoại.

**Câu 46** · `noi_o`
- Đề: Nối mạo từ xác định với mạo từ không xác định. Cột trái: der Stuhl | die Tafel | das Radio | der Tisch.
- Đáp án: der Stuhl ↔ ein Stuhl; die Tafel ↔ eine Tafel; das Radio ↔ ein Radio; der Tisch ↔ ein Tisch
- Dịch: một cái ghế; một cái bảng; một cái đài; một cái bàn.
- Giải thích: Giống đực và trung → **ein**; giống cái → **eine**: *ein Stuhl, eine Tafel, ein Radio, ein Tisch*.

**Câu 47** · `noi_o`
- Đề: Nối cụm xác định với cụm phủ định. Cột trái: der Füller | die Lampe | das Bild | die Stühle.
- Đáp án: der Füller ↔ kein Füller; die Lampe ↔ keine Lampe; das Bild ↔ kein Bild; die Stühle ↔ keine Stühle
- Dịch: không phải bút máy; không phải cái đèn; không phải bức tranh; không phải những cái ghế.
- Giải thích: Giống đực và trung → **kein**; giống cái và số nhiều → **keine**.

**Câu 48** · `noi_o`
- Đề: Nối ngôi với `sein` ở Präsens. Cột trái: ich | du | wir | ihr.
- Đáp án: ich ↔ bin; du ↔ bist; wir ↔ sind; ihr ↔ seid
- Dịch: tôi là; bạn là; chúng tôi là; các bạn là.
- Giải thích: **bin, bist, sind, seid** là dạng Präsens của `sein`.

**Câu 49** · `noi_o`
- Đề: Nối ngôi với `sein` ở Präteritum. Cột trái: ich | du | wir | ihr.
- Đáp án: ich ↔ war; du ↔ warst; wir ↔ waren; ihr ↔ wart
- Dịch: tôi đã là / ở; bạn đã là / ở; chúng tôi đã là / ở; các bạn đã là / ở.
- Giải thích: **war, warst, waren, wart** là dạng Präteritum của `sein`.

**Câu 50** · `noi_o`
- Đề: Nối quốc gia với ngôn ngữ (nhóm 1). Cột trái: Polen | Frankreich | Italien | Russland.
- Đáp án: Polen ↔ Polnisch; Frankreich ↔ Französisch; Italien ↔ Italienisch; Russland ↔ Russisch
- Dịch: tiếng Ba Lan; tiếng Pháp; tiếng Ý; tiếng Nga.
- Giải thích: **Polnisch, Französisch, Italienisch, Russisch** — ngôn ngữ của Ba Lan, Pháp, Ý, Nga.

**Câu 51** · `noi_o`
- Đề: Nối quốc gia với ngôn ngữ (nhóm 2). Cột trái: Spanien | Dänemark | Griechenland | Finnland.
- Đáp án: Spanien ↔ Spanisch; Dänemark ↔ Dänisch; Griechenland ↔ Griechisch; Finnland ↔ Finnisch
- Dịch: tiếng Tây Ban Nha; tiếng Đan Mạch; tiếng Hy Lạp; tiếng Phần Lan.
- Giải thích: **Spanisch, Dänisch, Griechisch, Finnisch** — theo quy tắc tên nước + `-isch`.

**Câu 52** · `noi_o`
- Đề: Nối quốc gia với ngôn ngữ (nhóm 3). Cột trái: Österreich | die Türkei | die Niederlande | Vietnam.
- Đáp án: Österreich ↔ Deutsch; die Türkei ↔ Türkisch; die Niederlande ↔ Niederländisch; Vietnam ↔ Vietnamesisch
- Dịch: tiếng Đức; tiếng Thổ Nhĩ Kỳ; tiếng Hà Lan; tiếng Việt.
- Giải thích: Áo nói **Deutsch**; **Türkisch**, **Niederländisch**, **Vietnamesisch** theo thứ tự.

**Câu 53** · `noi_o`
- Đề: Nối danh từ hướng với tính từ hướng (4 hướng chính). Cột trái: der Norden | der Süden | der Osten | der Westen.
- Đáp án: der Norden ↔ nördlich; der Süden ↔ südlich; der Osten ↔ östlich; der Westen ↔ westlich
- Dịch: bắc; nam; đông; tây.
- Giải thích: **nördlich, südlich, östlich, westlich** là tính từ của bốn hướng chính.

**Câu 54** · `noi_o`
- Đề: Nối danh từ hướng với tính từ hướng (4 hướng phụ). Cột trái: der Nordosten | der Nordwesten | der Südosten | der Südwesten.
- Đáp án: der Nordosten ↔ nordöstlich; der Nordwesten ↔ nordwestlich; der Südosten ↔ südöstlich; der Südwesten ↔ südwestlich
- Dịch: đông bắc; tây bắc; đông nam; tây nam.
- Giải thích: **nordöstlich, nordwestlich, südöstlich, südwestlich** là tính từ của bốn hướng phụ.

**Câu 55** · `noi_o`
- Đề: Nối hướng tiếng Việt với danh từ tiếng Đức. Cột trái: Đông Bắc | Tây Bắc | Đông Nam | Tây Nam.
- Đáp án: Đông Bắc ↔ der Nordosten; Tây Bắc ↔ der Nordwesten; Đông Nam ↔ der Südosten; Tây Nam ↔ der Südwesten
- Dịch: đông bắc; tây bắc; đông nam; tây nam.
- Giải thích: **Nordosten** = Đông Bắc, **Nordwesten** = Tây Bắc, **Südosten** = Đông Nam, **Südwesten** = Tây Nam.

**Câu 56** · `noi_o`
- Đề: Nối câu hỏi với câu trả lời. Cột trái: Woher kommst du? | Wo wohnst du? | Wo warst du gestern? | Was ist das?
- Đáp án: Woher kommst du? ↔ Aus Polen.; Wo wohnst du? ↔ In Hanoi.; Wo warst du gestern? ↔ Im Theater.; Was ist das? ↔ Das ist ein Kuli.
- Dịch: Bạn đến từ đâu? — Từ Ba Lan. · Bạn sống ở đâu? — Ở Hà Nội. · Hôm qua bạn ở đâu? — Ở nhà hát. · Đây là gì? — Đây là một cây bút bi.
- Giải thích: `Woher` → **aus** + nước; `Wo` → **in** + nơi; `Was ist das?` → *Das ist ein …*.

---

#### NHÓM 6: ĐIỀN 2 CHỖ TRỐNG TẠO CÂU (`dien_tao_cau` — Câu 57 → 68)

**Câu 57** · `dien_tao_cau`
- Đề: Điền 2 từ: `Ist das [1] Heft? Nein, das ist [2] Heft.`
- Đáp án: [1] ein; [2] kein
- Dịch: Đây có phải quyển vở không? Không, đây không phải quyển vở.
- Giải thích: `das Heft` giống trung → hỏi bằng **ein** Heft, phủ định bằng **kein** Heft.

**Câu 58** · `dien_tao_cau`
- Đề: Điền 2 từ: `Ist das [1] Brille? Nein, das ist [2] Brille.`
- Đáp án: [1] eine; [2] keine
- Dịch: Đây có phải một chiếc kính không? Không, đây không phải kính.
- Giải thích: `die Brille` giống cái → **eine** Brille, **keine** Brille.

**Câu 59** · `dien_tao_cau`
- Đề: Điền 2 từ: `Das ist [1] Laptop. [2] Laptop ist neu.`
- Đáp án: [1] ein; [2] Der
- Dịch: Đây là một chiếc laptop. Chiếc laptop (đó) thì mới.
- Giải thích: Lần đầu nhắc → **ein** Laptop; lần sau đã biết → **Der** Laptop (`der Laptop` giống đực).

**Câu 60** · `dien_tao_cau`
- Đề: Điền 2 từ: `Wir [1] heute in Köln, aber gestern [2] wir in Bonn.`
- Đáp án: [1] sind; [2] waren
- Dịch: Hôm nay chúng tôi ở Köln, nhưng hôm qua chúng tôi ở Bonn.
- Giải thích: `heute` → Präsens, `wir` → **sind**; `gestern` → Präteritum, `wir` → **waren**.

**Câu 61** · `dien_tao_cau`
- Đề: Điền 2 từ: `Wo [1] du jetzt? Gestern [2] du im Theater.`
- Đáp án: [1] bist; [2] warst
- Dịch: Bây giờ bạn ở đâu? Hôm qua bạn ở nhà hát.
- Giải thích: `jetzt` → **bist**; `gestern` → **warst** (ngôi `du`).

**Câu 62** · `dien_tao_cau`
- Đề: Điền 2 từ: `Ich [1] schon mal in Paris. [2] du schon mal in Rom?`
- Đáp án: [1] war; [2] Warst
- Dịch: Tôi đã từng ở Paris. Bạn đã từng ở Rome chưa?
- Giải thích: `ich` → **war**; câu hỏi Ja/Nein, `du` → **Warst** đứng đầu.

**Câu 63** · `dien_tao_cau`
- Đề: Điền 2 từ: `Er kommt [1] Italien und spricht [2].`
- Đáp án: [1] aus; [2] Italienisch
- Dịch: Anh ấy đến từ Ý và nói tiếng Ý.
- Giải thích: Quê quán → **aus** Italien; ngôn ngữ của Ý là **Italienisch**.

**Câu 64** · `dien_tao_cau`
- Đề: Điền 2 từ: `Sie kommt [1] der Schweiz und wohnt [2] Berlin.`
- Đáp án: [1] aus; [2] in
- Dịch: Cô ấy đến từ Thụy Sĩ và sống ở Berlin.
- Giải thích: Quê quán → **aus** der Schweiz; nơi ở (`Wo?`) → **in** Berlin.

**Câu 65** · `dien_tao_cau`
- Đề: Điền 2 từ: `Hamburg liegt [1] von Hannover, und München liegt [2] von Hannover.`
- Đáp án: [1] nördlich; [2] südlich
- Dịch: Hamburg nằm ở phía bắc của Hannover, còn München nằm ở phía nam của Hannover.
- Giải thích: Các thành phố tách rời → **nördlich** von Hannover và **südlich** von Hannover.

**Câu 66** · `dien_tao_cau`
- Đề: Điền 2 từ: `Bonn liegt [1] Westen von Deutschland, und Dresden liegt [2] Osten von Deutschland.`
- Đáp án: [1] im; [2] im
- Dịch: Bonn nằm ở miền tây nước Đức, còn Dresden nằm ở miền đông nước Đức.
- Giải thích: Cả hai thành phố nằm **trong** nước Đức → **im** Westen, **im** Osten von Deutschland.

**Câu 67** · `dien_tao_cau`
- Đề: Điền 2 từ: `Hallo Tom, ich [1] in der Oper. Es [2] sehr schön!`
- Đáp án: [1] bin; [2] ist
- Dịch: Chào Tom, mình đang ở nhà hát opera. Ở đây rất đẹp!
- Giải thích: Hiện tại: `ich` → **bin**; `es` → **ist**.

**Câu 68** · `dien_tao_cau`
- Đề: Điền 2 từ: `Wann [1] ihr in Berlin? Wir [2] letzte Woche dort.`
- Đáp án: [1] wart; [2] waren
- Dịch: Khi nào các bạn ở Berlin? Chúng tôi đã ở đó tuần trước.
- Giải thích: `ihr` → **wart**; `wir` → **waren** (quá khứ: `letzte Woche`).

---

#### NHÓM 7: NGHE `de-DE` VÀ ĐIỀN TỪ (`nghe_dien` — Câu 69 → 76)

**Câu 69** · `nghe_dien`
- Audio: Das ist keine Tasche.
- Đề: Das ist ___ Tasche.
- Đáp án: keine
- Dịch: Đây không phải cái túi.
- Giải thích: `die Tasche` giống cái → phủ định **keine** Tasche.

**Câu 70** · `nghe_dien`
- Audio: Ist das ein Fernseher?
- Đề: Ist das ___ Fernseher?
- Đáp án: ein
- Dịch: Đây có phải cái tivi không?
- Giải thích: `der Fernseher` giống đực → **ein** Fernseher.

**Câu 71** · `nghe_dien`
- Audio: Am Samstag waren wir in der Oper.
- Đề: Am Samstag ___ wir in der Oper.
- Đáp án: waren
- Dịch: Hôm thứ Bảy chúng tôi ở nhà hát opera.
- Giải thích: Quá khứ; `wir` + `sein` → **waren**.

**Câu 72** · `nghe_dien`
- Audio: Warst du schon mal in Portugal?
- Đề: ___ du schon mal in Portugal?
- Đáp án: Warst
- Dịch: Bạn đã từng ở Bồ Đào Nha chưa?
- Giải thích: Câu hỏi Ja/Nein: động từ đứng đầu; `du` + `sein` quá khứ → **Warst**.

**Câu 73** · `nghe_dien`
- Audio: Mein Lehrer kommt aus Österreich.
- Đề: Mein Lehrer kommt ___ Österreich.
- Đáp án: aus
- Dịch: Thầy giáo của tôi đến từ Áo.
- Giải thích: Quê quán → giới từ **aus**.

**Câu 74** · `nghe_dien`
- Audio: Spricht deine Mutter Polnisch?
- Đề: Spricht deine Mutter ___?
- Đáp án: Polnisch
- Dịch: Mẹ của bạn có nói tiếng Ba Lan không?
- Giải thích: Tên ngôn ngữ của Polen là **Polnisch** (viết hoa, không mạo từ).

**Câu 75** · `nghe_dien`
- Audio: Bremen liegt im Nordwesten von Deutschland.
- Đề: Bremen liegt im ___ von Deutschland.
- Đáp án: Nordwesten
- Dịch: Bremen nằm ở miền tây bắc nước Đức.
- Giải thích: Bremen nằm **trong** Đức, hướng Tây Bắc → **im Nordwesten** von Deutschland.

**Câu 76** · `nghe_dien`
- Audio: Hannover liegt südlich von Hamburg.
- Đề: Hannover liegt ___ von Hamburg.
- Đáp án: südlich
- Dịch: Hannover nằm ở phía nam của Hamburg.
- Giải thích: Hai thành phố tách rời → tính từ **südlich** von Hamburg.

---

#### NHÓM 8: DỊCH CÂU VIỆT → ĐỨC (`dich_cau_vd` — Câu 77 → 84)

**Câu 77** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „Đây là một cây bút chì.“
- Đáp án: Das ist ein Bleistift.
- Dịch: Đây là một cây bút chì.
- Giải thích: `der Bleistift` giống đực → **Das ist ein Bleistift.**

**Câu 78** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „Đây không phải một chiếc kính. Đây là một chiếc điện thoại.“
- Đáp án: Das ist keine Brille. Das ist ein Handy.
- Dịch: Đây không phải một chiếc kính. Đây là một chiếc điện thoại.
- Giải thích: `die Brille` giống cái → `keine`; `das Handy` giống trung → `ein`: **Das ist keine Brille. Das ist ein Handy.**

**Câu 79** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „Tôi có một cái túi. Cái túi thì mới.“
- Đáp án: Ich habe eine Tasche. Die Tasche ist neu.
- Dịch: Tôi có một cái túi. Cái túi (đó) thì mới.
- Giải thích: Lần đầu → `eine Tasche`; lần sau đã biết → `die Tasche`: **Ich habe eine Tasche. Die Tasche ist neu.**

**Câu 80** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „Hôm qua chúng tôi ở nhà hát.“
- Đáp án: Gestern waren wir im Theater. / Wir waren gestern im Theater.
- Dịch: Hôm qua chúng tôi ở nhà hát.
- Giải thích: `wir` + `sein` quá khứ → `waren`; nếu `gestern` đứng đầu, động từ ở vị trí 2: **Gestern waren wir im Theater.**

**Câu 81** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „Bạn đã từng ở Thụy Sĩ chưa?“ (bạn = du)
- Đáp án: Warst du schon mal in der Schweiz?
- Dịch: Bạn đã từng ở Thụy Sĩ chưa?
- Giải thích: `die Schweiz` có mạo từ: **Warst du schon mal in der Schweiz?**

**Câu 82** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „Anh ấy đến từ Thổ Nhĩ Kỳ và nói tiếng Thổ Nhĩ Kỳ.“
- Đáp án: Er kommt aus der Türkei und spricht Türkisch.
- Dịch: Anh ấy đến từ Thổ Nhĩ Kỳ và nói tiếng Thổ Nhĩ Kỳ.
- Giải thích: `aus der Türkei` (nước có mạo từ) và `Türkisch` (không mạo từ): **Er kommt aus der Türkei und spricht Türkisch.**

**Câu 83** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „Hà Nội nằm ở miền bắc Việt Nam.“
- Đáp án: Hanoi liegt im Norden von Vietnam.
- Dịch: Hà Nội nằm ở miền bắc Việt Nam.
- Giải thích: Hà Nội nằm **trong** Việt Nam → **Hanoi liegt im Norden von Vietnam.**

**Câu 84** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „München nằm ở phía nam của Berlin.“
- Đáp án: München liegt südlich von Berlin.
- Dịch: München nằm ở phía nam của Berlin.
- Giải thích: Hai thành phố tách rời → **München liegt südlich von Berlin.**

---

#### NHÓM 9: DỊCH CÂU ĐỨC → VIỆT (`dich_cau_dv` — Câu 85 → 92)

**Câu 85** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Ist das ein Radio? Nein, das ist kein Radio. Das ist ein Fernseher.“
- Đáp án: Đây có phải cái đài không? Không, đây không phải cái đài. Đây là cái tivi. / Đây có phải cái đài không? Không, đây không phải cái đài. Đây là tivi.
- Dịch: Đây có phải cái đài không? Không, đây không phải cái đài. Đây là cái tivi.
- Giải thích: **kein Radio** (`das Radio`, n) và **ein Fernseher** (`der Fernseher`, m).

**Câu 86** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Ich war gestern in der Bar. Es war sehr schön.“
- Đáp án: Hôm qua tôi ở quán bar. Ở đó rất tuyệt. / Hôm qua tôi đã ở quán bar. Ở đó rất đẹp. / Hôm qua tôi ở quán bar. Rất tuyệt.
- Dịch: Hôm qua tôi ở quán bar. Ở đó rất tuyệt.
- Giải thích: **war** = quá khứ của `sein` (`ich war`, `es war`); `gestern` = hôm qua.

**Câu 87** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Wo wart ihr am Wochenende?“
- Đáp án: Cuối tuần các bạn đã ở đâu? / Cuối tuần các bạn ở đâu? / Vào cuối tuần các bạn ở đâu?
- Dịch: Cuối tuần các bạn đã ở đâu?
- Giải thích: **wart** = `ihr` + `sein` ở quá khứ; `am Wochenende` = vào cuối tuần.

**Câu 88** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Sie kommt aus den Niederlanden und spricht Niederländisch.“
- Đáp án: Cô ấy đến từ Hà Lan và nói tiếng Hà Lan.
- Dịch: Cô ấy đến từ Hà Lan và nói tiếng Hà Lan.
- Giải thích: **aus den Niederlanden** (Hà Lan, số nhiều) và **Niederländisch** (tiếng Hà Lan).

**Câu 89** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Entschuldigung, sind Sie aus der Schweiz?“
- Đáp án: Xin lỗi, ngài đến từ Thụy Sĩ phải không? / Xin lỗi, ông là người Thụy Sĩ phải không? / Xin lỗi, bà đến từ Thụy Sĩ phải không?
- Dịch: Xin lỗi, ngài đến từ Thụy Sĩ phải không?
- Giải thích: **Sie** (lịch sự) + **sind**; **aus der Schweiz** = từ Thụy Sĩ.

**Câu 90** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Wien liegt östlich von Salzburg.“
- Đáp án: Viên nằm ở phía đông của Salzburg. / Wien nằm ở phía đông của Salzburg. / Viên nằm ở phía đông Salzburg.
- Dịch: Viên nằm ở phía đông của Salzburg.
- Giải thích: **östlich von** = ở phía đông của (hai thành phố tách rời).

**Câu 91** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Spanien liegt im Südwesten von Europa.“
- Đáp án: Tây Ban Nha nằm ở phía tây nam châu Âu. / Tây Ban Nha nằm ở phía tây nam của châu Âu.
- Dịch: Tây Ban Nha nằm ở phía tây nam châu Âu.
- Giải thích: **im Südwesten von Europa** = ở phía tây nam châu Âu (Tây Ban Nha nằm **trong** châu Âu).

**Câu 92** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Sagen wir „du“? Ja, gern!“
- Đáp án: Chúng ta xưng „du“ nhé? Vâng, rất sẵn lòng! / Chúng ta xưng "du" nhé? Vâng, rất sẵn lòng! / Chúng ta gọi nhau là „du“ nhé? Vâng, rất sẵn lòng!
- Dịch: Chúng ta xưng „du“ nhé? Vâng, rất sẵn lòng!
- Giải thích: **Sagen wir „du“?** là cách đề nghị chuyển sang xưng hô thân mật `du`; `gern` = sẵn lòng.

---

#### NHÓM 10: SẮP XẾP TỪ THÀNH CÂU (`sap_xep_cau` — Câu 93 → 102)

**Câu 93** · `sap_xep_cau`
- Đề: Sắp xếp: [kein Computer | ist | Das]
- Đáp án: Das ist kein Computer.
- Dịch: Đây không phải máy tính.
- Giải thích: Công thức `S + V + …`: **Das ist kein Computer.**

**Câu 94** · `sap_xep_cau`
- Đề: Sắp xếp: [ein Buch | das | Ist]
- Đáp án: Ist das ein Buch?
- Dịch: Đây có phải một quyển sách không?
- Giải thích: Câu hỏi Ja/Nein: động từ đứng đầu: **Ist das ein Buch?**

**Câu 95** · `sap_xep_cau`
- Đề: Sắp xếp: [waren | Wir | gestern | in der Oper]
- Đáp án: Wir waren gestern in der Oper. / Gestern waren wir in der Oper.
- Dịch: Hôm qua chúng tôi ở nhà hát opera.
- Giải thích: **Wir waren gestern in der Oper.** Nếu `gestern` đứng đầu, `waren` vẫn ở vị trí 2.

**Câu 96** · `sap_xep_cau`
- Đề: Sắp xếp: [bist | Wo | jetzt | du]
- Đáp án: Wo bist du jetzt?
- Dịch: Bây giờ bạn ở đâu?
- Giải thích: W-Frage: **Wo bist du jetzt?** (động từ ở vị trí 2).

**Câu 97** · `sap_xep_cau`
- Đề: Sắp xếp: [schon mal | Warst | in Wien | du]
- Đáp án: Warst du schon mal in Wien?
- Dịch: Bạn đã từng ở Wien chưa?
- Giải thích: Câu hỏi Ja/Nein: **Warst du schon mal in Wien?**

**Câu 98** · `sap_xep_cau`
- Đề: Sắp xếp: [aus der Türkei | kommt | Meine Freundin]
- Đáp án: Meine Freundin kommt aus der Türkei.
- Dịch: Bạn gái của tôi đến từ Thổ Nhĩ Kỳ.
- Giải thích: **Meine Freundin kommt aus der Türkei.** (`aus der Türkei` đi cùng nhau).

**Câu 99** · `sap_xep_cau`
- Đề: Sắp xếp: [spricht | Mein Opa | Deutsch und Polnisch]
- Đáp án: Mein Opa spricht Deutsch und Polnisch.
- Dịch: Ông tôi nói tiếng Đức và tiếng Ba Lan.
- Giải thích: **Mein Opa spricht Deutsch und Polnisch.**

**Câu 100** · `sap_xep_cau`
- Đề: Sắp xếp: [liegt | Köln | im Westen | von Deutschland]
- Đáp án: Köln liegt im Westen von Deutschland.
- Dịch: Köln nằm ở miền tây nước Đức.
- Giải thích: **Köln liegt im Westen von Deutschland.** (Köln nằm trong Đức).

**Câu 101** · `sap_xep_cau`
- Đề: Sắp xếp: [nördlich | liegt | von Hannover | Hamburg]
- Đáp án: Hamburg liegt nördlich von Hannover.
- Dịch: Hamburg nằm ở phía bắc của Hannover.
- Giải thích: **Hamburg liegt nördlich von Hannover.**

**Câu 102** · `sap_xep_cau`
- Đề: Sắp xếp: [wir | Trinken | zusammen | Tee]
- Đáp án: Trinken wir zusammen Tee?
- Dịch: Chúng ta cùng uống trà nhé?
- Giải thích: Câu hỏi Ja/Nein: **Trinken wir zusammen Tee?**

---

#### NHÓM 11: PHÂN LOẠI `der / die / das` (`phan_loai_giong` — Câu 103 → 106)

**Câu 103** · `phan_loai_giong`
- Đề: Xếp 4 danh từ vào đúng mạo từ: Kuli | Brille | Heft | Tisch
- Đáp án: Kuli = der; Brille = die; Heft = das; Tisch = der
- Dịch: bút bi; kính đeo mắt; quyển vở; cái bàn.
- Giải thích: **der Kuli**, **die Brille**, **das Heft**, **der Tisch**.

**Câu 104** · `phan_loai_giong`
- Đề: Xếp 4 danh từ vào đúng mạo từ: Tafel | Handy | Stuhl | Lampe
- Đáp án: Tafel = die; Handy = das; Stuhl = der; Lampe = die
- Dịch: cái bảng; điện thoại; cái ghế; cái đèn.
- Giải thích: **die Tafel**, **das Handy**, **der Stuhl**, **die Lampe**.

**Câu 105** · `phan_loai_giong`
- Đề: Xếp 4 danh từ vào đúng mạo từ: Fernseher | Uhr | Fenster | Tür
- Đáp án: Fernseher = der; Uhr = die; Fenster = das; Tür = die
- Dịch: tivi; đồng hồ; cửa sổ; cửa ra vào.
- Giải thích: **der Fernseher**, **die Uhr**, **das Fenster**, **die Tür**.

**Câu 106** · `phan_loai_giong`
- Đề: Xếp 4 danh từ vào đúng mạo từ: Wörterbuch | Kalender | Tasche | Radio
- Đáp án: Wörterbuch = das; Kalender = der; Tasche = die; Radio = das
- Dịch: từ điển; quyển lịch; cái túi; cái đài.
- Giải thích: **das Wörterbuch**, **der Kalender**, **die Tasche**, **das Radio**.

---

#### NHÓM 12: TÌM LỖI VÀ SỬA CÂU (`tim_loi_sai` — Câu 107 → 116)

**Câu 107** · `tim_loi_sai`
- Đề: Câu sai: „Das ist eine Kuli.“ Hãy sửa lại.
- Đáp án: Das ist ein Kuli.
- Dịch: Đây là một cây bút bi.
- Giải thích: Lỗi **mạo từ**: `der Kuli` giống đực → **Das ist ein Kuli.**

**Câu 108** · `tim_loi_sai`
- Đề: Câu sai: „Nein, das ist keine Tisch.“ Hãy sửa lại.
- Đáp án: Nein, das ist kein Tisch.
- Dịch: Không, đây không phải cái bàn.
- Giải thích: Lỗi **phủ định**: `der Tisch` giống đực → **Nein, das ist kein Tisch.**

**Câu 109** · `tim_loi_sai`
- Đề: Câu sai: „Das sind kein Stühle.“ Hãy sửa lại.
- Đáp án: Das sind keine Stühle.
- Dịch: Đây không phải những cái ghế.
- Giải thích: Lỗi **số nhiều**: số nhiều phủ định dùng `keine` → **Das sind keine Stühle.**

**Câu 110** · `tim_loi_sai`
- Đề: Câu sai: „Gestern bin ich in der Bar.“ Hãy sửa lại.
- Đáp án: Gestern war ich in der Bar.
- Dịch: Hôm qua tôi ở quán bar.
- Giải thích: Lỗi **thì**: `gestern` → Präteritum → **Gestern war ich in der Bar.**

**Câu 111** · `tim_loi_sai`
- Đề: Câu sai: „Wo warst ihr gestern?“ Hãy sửa lại.
- Đáp án: Wo wart ihr gestern?
- Dịch: Hôm qua các bạn ở đâu?
- Giải thích: Lỗi **chia động từ**: `ihr` → `wart` → **Wo wart ihr gestern?**

**Câu 112** · `tim_loi_sai`
- Đề: Câu sai: „Er kommt in Polen.“ Hãy sửa lại.
- Đáp án: Er kommt aus Polen.
- Dịch: Anh ấy đến từ Ba Lan.
- Giải thích: Lỗi **giới từ**: quê quán dùng `aus` → **Er kommt aus Polen.**

**Câu 113** · `tim_loi_sai`
- Đề: Câu sai: „Sie spricht Polen.“ Hãy sửa lại.
- Đáp án: Sie spricht Polnisch.
- Dịch: Cô ấy nói tiếng Ba Lan.
- Giải thích: Lỗi **tên ngôn ngữ**: nói tiếng Ba Lan là `Polnisch`, không phải `Polen` → **Sie spricht Polnisch.**

**Câu 114** · `tim_loi_sai`
- Đề: Câu sai: „Ich komme aus Türkei.“ Hãy sửa lại.
- Đáp án: Ich komme aus der Türkei.
- Dịch: Tôi đến từ Thổ Nhĩ Kỳ.
- Giải thích: Lỗi **thiếu mạo từ**: `die Türkei` → **Ich komme aus der Türkei.**

**Câu 115** · `tim_loi_sai`
- Đề: Câu sai: „Hanoi liegt nördlich von Vietnam.“ Hãy sửa lại.
- Đáp án: Hanoi liegt im Norden von Vietnam.
- Dịch: Hà Nội nằm ở miền bắc Việt Nam.
- Giải thích: Lỗi **phương hướng**: Hà Nội nằm **trong** Việt Nam → **Hanoi liegt im Norden von Vietnam.**

**Câu 116** · `tim_loi_sai`
- Đề: Câu sai: „Dresden liegt im Osten von Köln.“ Hãy sửa lại.
- Đáp án: Dresden liegt östlich von Köln.
- Dịch: Dresden nằm ở phía đông của Köln.
- Giải thích: Lỗi **phương hướng** (cũng là lỗi trên bảng giảng): Dresden không nằm trong Köln → **Dresden liegt östlich von Köln.**

---

#### NHÓM 13: ĐỌC HIỂU ĐÚNG / SAI — RICHTIG / FALSCH (`dung_sai` — Câu 117 → 122)

**Đoạn văn A** (hiển thị phía trên Câu 117–119):
> *„Hallo, ich bin Mai. Ich komme aus Vietnam und wohne jetzt in Köln. Meine Muttersprache ist Vietnamesisch, aber ich spreche auch Deutsch und ein bisschen Englisch. Gestern war ich mit meinem Freund Tom im Theater. Er kommt aus der Schweiz. Das Theater war sehr schön.“*
> **Dịch:** *„Chào, mình là Mai. Mình đến từ Việt Nam và hiện sống ở Köln. Tiếng mẹ đẻ của mình là tiếng Việt, nhưng mình cũng nói tiếng Đức và một chút tiếng Anh. Hôm qua mình đã ở nhà hát cùng bạn Tom. Anh ấy đến từ Thụy Sĩ. Nhà hát rất đẹp.“*

**Câu 117** · `dung_sai`
- Đề: Mệnh đề: „Mai wohnt in Vietnam.“
- Đáp án: Falsch
- Dịch: Mai sống ở Việt Nam.
- Giải thích: **Falsch** — Mai **komme aus Vietnam** nhưng **wohnt jetzt in Köln** (hiện sống ở Köln).

**Câu 118** · `dung_sai`
- Đề: Mệnh đề: „Mai spricht Vietnamesisch, Deutsch und ein bisschen Englisch.“
- Đáp án: Richtig
- Dịch: Mai nói tiếng Việt, tiếng Đức và một chút tiếng Anh.
- Giải thích: **Richtig** — Muttersprache Vietnamesisch, dazu Deutsch và ein bisschen Englisch.

**Câu 119** · `dung_sai`
- Đề: Mệnh đề: „Tom kommt aus Österreich.“
- Đáp án: Falsch
- Dịch: Tom đến từ Áo.
- Giải thích: **Falsch** — *Er kommt aus der Schweiz*: Tom đến từ **Thụy Sĩ**, không phải Áo.

**Đoạn văn B** (hiển thị phía trên Câu 120–122):
> *„Das ist mein Zimmer. Hier ist ein Tisch, ein Stuhl und eine Lampe. Der Tisch ist alt. Das ist kein Computer, das ist ein Fernseher. Mein Handy liegt auf dem Tisch. Es ist neu. Ich habe keine Tafel, aber ich habe ein Whiteboard.“*
> **Dịch:** *„Đây là phòng của mình. Ở đây có một cái bàn, một cái ghế và một cái đèn. Cái bàn thì cũ. Đây không phải máy tính, đây là tivi. Điện thoại của mình nằm trên bàn. Nó còn mới. Mình không có cái bảng đen, nhưng mình có một cái bảng trắng.“*

**Câu 120** · `dung_sai`
- Đề: Mệnh đề: „Der Tisch ist neu.“
- Đáp án: Falsch
- Dịch: Cái bàn thì mới.
- Giải thích: **Falsch** — *Der Tisch ist alt*: cái bàn **cũ**.

**Câu 121** · `dung_sai`
- Đề: Mệnh đề: „Das Handy ist neu.“
- Đáp án: Richtig
- Dịch: Chiếc điện thoại thì mới.
- Giải thích: **Richtig** — *Mein Handy liegt auf dem Tisch. Es ist neu.* (`es` = `das Handy`).

**Câu 122** · `dung_sai`
- Đề: Mệnh đề: „Der Sprecher hat ein Whiteboard.“
- Đáp án: Richtig
- Dịch: Người nói có một cái bảng trắng.
- Giải thích: **Richtig** — *Ich habe keine Tafel, aber ich habe ein Whiteboard.*

---

#### NHÓM 14: SẮP XẾP HỘI THOẠI (`hoi_thoai_sap_xep` — Câu 123 → 126)

**Câu 123** · `hoi_thoai_sap_xep`
- Đề: Sắp xếp các lượt lời thành hội thoại đúng (web xáo trộn khi hiển thị). Tình huống: làm quen ở lớp học.
- Thứ tự đúng:
  1. A: „Entschuldigung, ist hier noch frei?“ — Xin lỗi, ở đây còn trống không ạ?
  2. B: „Ja, bitte. Sind Sie neu im Deutschkurs?“ — Vâng, mời bạn. Bạn mới vào lớp tiếng Đức à?
  3. A: „Ja, ich bin neu. Sagen wir „du“?“ — Vâng, mình mới vào. Chúng ta xưng „du“ nhé?
  4. B: „Gern. Woher kommst du?“ — Rất sẵn lòng. Bạn đến từ đâu?
  5. A: „Ich komme aus der Türkei. Und du?“ — Mình đến từ Thổ Nhĩ Kỳ. Còn bạn?
  6. B: „Ich komme aus Polen.“ — Mình đến từ Ba Lan.
- Đáp án: 1 → 2 → 3 → 4 → 5 → 6
- Dịch: (dịch từng lượt như trên)
- Giải thích: Hỏi chỗ ngồi → trả lời và hỏi lớp → đề nghị `du` → hỏi quê quán → trả lời và hỏi lại → trả lời. Thứ tự 1 → 2 → 3 → 4 → 5 → 6.

**Câu 124** · `hoi_thoai_sap_xep`
- Đề: Sắp xếp các lượt lời thành hội thoại đúng. Tình huống: hôm qua bạn ở đâu?
- Thứ tự đúng:
  1. A: „Hallo Lena! Wo warst du gestern?“ — Chào Lena! Hôm qua bạn ở đâu?
  2. B: „Ich war in der Oper.“ — Mình ở nhà hát opera.
  3. A: „Und? Wie war es?“ — Thế nào? Có hay không?
  4. B: „Es war fantastisch! Warst du schon mal in der Oper?“ — Tuyệt vời! Bạn đã từng đến nhà hát opera chưa?
  5. A: „Nein, noch nie.“ — Chưa, chưa bao giờ.
- Đáp án: 1 → 2 → 3 → 4 → 5
- Dịch: (dịch từng lượt như trên)
- Giải thích: Hỏi (**wo warst du**) → trả lời (**war**) → hỏi cảm nhận → trả lời và hỏi lại → đáp. Thứ tự 1 → 2 → 3 → 4 → 5.

**Câu 125** · `hoi_thoai_sap_xep`
- Đề: Sắp xếp các lượt lời thành hội thoại đúng. Tình huống: đoán đồ vật.
- Thứ tự đúng:
  1. Lehrerin: „Was ist das?“ — Đây là gì?
  2. Tom: „Ist das ein Handy?“ — Đây có phải điện thoại không?
  3. Lehrerin: „Nein, das ist kein Handy.“ — Không, đây không phải điện thoại.
  4. Tom: „Dann ist das ein Radio?“ — Vậy đây là cái đài?
  5. Lehrerin: „Ja, genau. Das ist ein Radio.“ — Vâng, đúng rồi. Đây là cái đài.
- Đáp án: 1 → 2 → 3 → 4 → 5
- Dịch: (dịch từng lượt như trên)
- Giải thích: Cô hỏi → đoán lần 1 → phủ định (**kein Handy**) → đoán lần 2 → xác nhận (**ein Radio**). Thứ tự 1 → 2 → 3 → 4 → 5.

**Câu 126** · `hoi_thoai_sap_xep`
- Đề: Sắp xếp các lượt lời thành hội thoại đúng. Tình huống: ngôn ngữ và quê quán.
- Thứ tự đúng:
  1. A: „Woher kommt dein Lehrer?“ — Thầy giáo của bạn đến từ đâu?
  2. B: „Er kommt aus Österreich.“ — Thầy đến từ Áo.
  3. A: „Spricht er Deutsch?“ — Thầy có nói tiếng Đức không?
  4. B: „Ja, und er spricht auch ein bisschen Französisch.“ — Có, và thầy cũng nói một chút tiếng Pháp.
  5. A: „Toll! Ich möchte auch Französisch lernen.“ — Hay quá! Mình cũng muốn học tiếng Pháp.
- Đáp án: 1 → 2 → 3 → 4 → 5
- Dịch: (dịch từng lượt như trên)
- Giải thích: Hỏi quê quán → trả lời → hỏi ngôn ngữ → trả lời → bình luận. Thứ tự 1 → 2 → 3 → 4 → 5.

---

#### NHÓM 15: 🆕 ĐIỀN BẢNG CHIA `sein` (`chia_sein_bang` — Câu 127 → 130)

**Câu 127** · `chia_sein_bang`
- Đề: Điền bảng chia `sein` ở **Präsens**: ich | du | er/sie/es | wir | ihr | sie/Sie
- Đáp án: ich = bin; du = bist; er/sie/es = ist; wir = sind; ihr = seid; sie/Sie = sind
- Dịch: tôi là; bạn là; anh ấy / cô ấy / nó là; chúng tôi là; các bạn là; họ / ngài là.
- Giải thích: Präsens của `sein`: **bin, bist, ist, sind, seid, sind**.

**Câu 128** · `chia_sein_bang`
- Đề: Điền bảng chia `sein` ở **Präteritum**: ich | du | er/sie/es | wir | ihr | sie/Sie
- Đáp án: ich = war; du = warst; er/sie/es = war; wir = waren; ihr = wart; sie/Sie = waren
- Dịch: tôi đã là / ở; bạn đã là / ở; anh ấy / cô ấy / nó đã là / ở; chúng tôi đã là / ở; các bạn đã là / ở; họ / ngài đã là / ở.
- Giải thích: Präteritum của `sein`: **war, warst, war, waren, wart, waren**.

**Câu 129** · `chia_sein_bang`
- Đề: Điền `sein` ở **Präteritum**: `Gestern [ich] ___ in Köln, [du] ___ in Bonn, [Lan] ___ zu Hause, [wir] ___ im Kino, [ihr] ___ im Park, [die Kinder] ___ in der Schule.`
- Đáp án: 1) war; 2) warst; 3) war; 4) waren; 5) wart; 6) waren
- Dịch: Hôm qua tôi ở Köln, bạn ở Bonn, Lan ở nhà, chúng tôi ở rạp phim, các bạn ở công viên, bọn trẻ ở trường.
- Giải thích: `gestern` → Präteritum: **war** (ich), **warst** (du), **war** (Lan = sie), **waren** (wir), **wart** (ihr), **waren** (die Kinder).

**Câu 130** · `chia_sein_bang`
- Đề: Điền `sein` ở **Präsens**: `Heute [ich] ___ müde, [du] ___ da, [Tom] ___ krank, [wir] ___ im Kurs, [ihr] ___ hier, [Sie] ___ nett.`
- Đáp án: 1) bin; 2) bist; 3) ist; 4) sind; 5) seid; 6) sind
- Dịch: Hôm nay tôi mệt, bạn có mặt, Tom bị ốm, chúng tôi ở trong lớp, các bạn ở đây, ngài tốt bụng.
- Giải thích: `heute` → Präsens: **bin** (ich), **bist** (du), **ist** (Tom), **sind** (wir), **seid** (ihr), **sind** (Sie).

---

#### NHÓM 16: 🆕 VIẾT CÂU TRẢ LỜI PHỦ ĐỊNH (`viet_lai_cau_kein` — Câu 131 → 136)
Hiển thị câu hỏi và **vật thật**; người học gõ câu trả lời phủ định rồi nêu vật đúng.

**Câu 131** · `viet_lai_cau_kein`
- Đề: Câu hỏi: „Ist das ein Bleistift?“ — Vật thật: der Füller. Hãy trả lời phủ định rồi nêu vật đúng.
- Đáp án: Nein, das ist kein Bleistift. Das ist ein Füller.
- Dịch: Không, đây không phải bút chì. Đây là bút máy.
- Giải thích: `der Bleistift` và `der Füller` giống đực: **Nein, das ist kein Bleistift. Das ist ein Füller.**

**Câu 132** · `viet_lai_cau_kein`
- Đề: Câu hỏi: „Ist das eine Lampe?“ — Vật thật: die Uhr. Hãy trả lời phủ định rồi nêu vật đúng.
- Đáp án: Nein, das ist keine Lampe. Das ist eine Uhr.
- Dịch: Không, đây không phải cái đèn. Đây là cái đồng hồ.
- Giải thích: `die Lampe` và `die Uhr` giống cái: **Nein, das ist keine Lampe. Das ist eine Uhr.**

**Câu 133** · `viet_lai_cau_kein`
- Đề: Câu hỏi: „Ist das ein Fenster?“ — Vật thật: die Tür. Hãy trả lời phủ định rồi nêu vật đúng.
- Đáp án: Nein, das ist kein Fenster. Das ist eine Tür.
- Dịch: Không, đây không phải cửa sổ. Đây là cửa ra vào.
- Giải thích: `das Fenster` giống trung → `kein`; `die Tür` giống cái → `eine`: **Nein, das ist kein Fenster. Das ist eine Tür.**

**Câu 134** · `viet_lai_cau_kein`
- Đề: Câu hỏi: „Ist das ein Laptop?“ — Vật thật: der Computer. Hãy trả lời phủ định rồi nêu vật đúng.
- Đáp án: Nein, das ist kein Laptop. Das ist ein Computer.
- Dịch: Không, đây không phải laptop. Đây là máy tính (để bàn).
- Giải thích: Cả hai giống đực: **Nein, das ist kein Laptop. Das ist ein Computer.**

**Câu 135** · `viet_lai_cau_kein`
- Đề: Câu hỏi: „Sind das Stühle?“ — Vật thật: die Tische. Hãy trả lời phủ định rồi nêu vật đúng.
- Đáp án: Nein, das sind keine Stühle. Das sind Tische.
- Dịch: Không, đây không phải những cái ghế. Đây là những cái bàn.
- Giải thích: Số nhiều: `keine Stühle`, và không dùng `ein`: **Nein, das sind keine Stühle. Das sind Tische.**

**Câu 136** · `viet_lai_cau_kein`
- Đề: Câu hỏi: „Ist das eine Tasche?“ — Vật thật: der Rucksack. Hãy trả lời phủ định rồi nêu vật đúng.
- Đáp án: Nein, das ist keine Tasche. Das ist ein Rucksack.
- Dịch: Không, đây không phải cái túi. Đây là một chiếc ba lô.
- Giải thích: `die Tasche` giống cái → `keine`; `der Rucksack` giống đực → `ein`: **Nein, das ist keine Tasche. Das ist ein Rucksack.**

---

#### NHÓM 17: 🆕 NHÌN LA BÀN CHỌN HƯỚNG (`chon_huong_la_ban` — Câu 137 → 142)
La bàn SVG tô sáng **một hướng**; chọn danh từ hoặc tính từ đúng.

**Câu 137** · `chon_huong_la_ban`
- Đề: La bàn tô sáng hướng **Bắc (N)**. Chọn danh từ đúng.
- Lựa chọn: A. der Süden | B. der Norden | C. der Osten | D. der Westen
- Đáp án: B. der Norden
- Dịch: Phía bắc.
- Giải thích: Hướng Bắc là **der Norden** (tính từ: `nördlich`).

**Câu 138** · `chon_huong_la_ban`
- Đề: La bàn tô sáng hướng **Đông Nam (SO)**. Chọn danh từ đúng.
- Lựa chọn: A. der Südosten | B. der Südwesten | C. der Nordosten | D. der Osten
- Đáp án: A. der Südosten
- Dịch: Phía đông nam.
- Giải thích: Đông Nam là **der Südosten** (tính từ: `südöstlich`).

**Câu 139** · `chon_huong_la_ban`
- Đề: La bàn tô sáng hướng **Tây (W)**. Chọn tính từ đúng.
- Lựa chọn: A. nördlich | B. westlich | C. östlich | D. südlich
- Đáp án: B. westlich
- Dịch: Ở phía tây.
- Giải thích: Hướng Tây → tính từ **westlich** (danh từ: `der Westen`).

**Câu 140** · `chon_huong_la_ban`
- Đề: La bàn tô sáng hướng **Tây Bắc (NW)**. Chọn tính từ đúng.
- Lựa chọn: A. nordwestlich | B. nordöstlich | C. südwestlich | D. westlich
- Đáp án: A. nordwestlich
- Dịch: Ở phía tây bắc.
- Giải thích: Tây Bắc → tính từ **nordwestlich** (danh từ: `der Nordwesten`).

**Câu 141** · `chon_huong_la_ban`
- Đề: La bàn tô sáng hướng **Đông Bắc (NO)**. Chọn danh từ đúng.
- Lựa chọn: A. der Nordosten | B. der Nordwesten | C. der Südosten | D. der Norden
- Đáp án: A. der Nordosten
- Dịch: Phía đông bắc.
- Giải thích: Đông Bắc là **der Nordosten** (tính từ: `nordöstlich`).

**Câu 142** · `chon_huong_la_ban`
- Đề: La bàn tô sáng hướng **Tây Nam (SW)**. Chọn tính từ đúng.
- Lựa chọn: A. südwestlich | B. südöstlich | C. nordwestlich | D. südlich
- Đáp án: A. südwestlich
- Dịch: Ở phía tây nam.
- Giải thích: Tây Nam → tính từ **südwestlich** (danh từ: `der Südwesten`).

---

#### NHÓM 18: 🆕 NHÌN BẢN ĐỒ CHỌN CÂU ĐÚNG (`chon_cau_dia_ly` — Câu 143 → 150)
Bản đồ SVG đánh dấu địa điểm; chọn **câu đúng** (chú ý `im … von` hay `…lich von`). Mỗi câu gắn một dòng trong bảng A6.

**Câu 143** · `chon_cau_dia_ly`
- Đề: Bản đồ (A = Hamburg, B = Hannover; hai thành phố riêng): Hamburg nằm ở phía bắc của Hannover. Chọn câu đúng.
- Lựa chọn: A. Hamburg liegt nördlich von Hannover. | B. Hamburg liegt Norden von Hannover. | C. Hamburg liegt südlich von Hannover. | D. Hamburg liegt im Süden von Hannover.
- Đáp án: A. Hamburg liegt nördlich von Hannover.
- Dịch: Hamburg nằm ở phía bắc của Hannover.
- Giải thích: Hai nơi tách rời → tính từ: **Hamburg liegt nördlich von Hannover.**

**Câu 144** · `chon_cau_dia_ly`
- Đề: Bản đồ (A = München nằm trong B = Deutschland): München nằm ở miền nam nước Đức. Chọn câu đúng.
- Lựa chọn: A. München liegt südlich von Deutschland. | B. München liegt im Süden von Deutschland. | C. München liegt im Norden von Deutschland. | D. München liegt nördlich von Deutschland.
- Đáp án: B. München liegt im Süden von Deutschland.
- Dịch: München nằm ở miền nam nước Đức.
- Giải thích: München nằm **trong** Đức → **München liegt im Süden von Deutschland.**

**Câu 145** · `chon_cau_dia_ly`
- Đề: Bản đồ (A = Dresden, B = Köln; hai thành phố riêng): Dresden nằm ở phía đông của Köln. Chọn câu đúng.
- Lựa chọn: A. Dresden liegt westlich von Köln. | B. Dresden liegt im Osten von Köln. | C. Dresden liegt östlich von Köln. | D. Dresden liegt östlich Köln.
- Đáp án: C. Dresden liegt östlich von Köln.
- Dịch: Dresden nằm ở phía đông của Köln.
- Giải thích: Dresden không nằm trong Köln → **Dresden liegt östlich von Köln.** (Câu B là lỗi trên bảng giảng.)

**Câu 146** · `chon_cau_dia_ly`
- Đề: Bản đồ (A = Bremen nằm trong B = Deutschland): Bremen nằm ở miền tây bắc nước Đức. Chọn câu đúng.
- Lựa chọn: A. Bremen liegt nordwestlich von Deutschland. | B. Bremen liegt im Nordwesten von Deutschland. | C. Bremen liegt im Südosten von Deutschland. | D. Bremen liegt südöstlich von Deutschland.
- Đáp án: B. Bremen liegt im Nordwesten von Deutschland.
- Dịch: Bremen nằm ở miền tây bắc nước Đức.
- Giải thích: Bremen nằm **trong** Đức → **Bremen liegt im Nordwesten von Deutschland.**

**Câu 147** · `chon_cau_dia_ly`
- Đề: Bản đồ (A = Haiphong, B = Hanoi; hai thành phố riêng): Hải Phòng nằm ở phía đông của Hà Nội. Chọn câu đúng.
- Lựa chọn: A. Haiphong liegt im Osten von Hanoi. | B. Haiphong liegt westlich von Hanoi. | C. Haiphong liegt östlich von Hanoi. | D. Haiphong liegt im Westen von Hanoi.
- Đáp án: C. Haiphong liegt östlich von Hanoi.
- Dịch: Hải Phòng nằm ở phía đông của Hà Nội.
- Giải thích: Hai thành phố tách rời → **Haiphong liegt östlich von Hanoi.**

**Câu 148** · `chon_cau_dia_ly`
- Đề: Bản đồ (A = Polen, B = Deutschland; hai nước riêng): Ba Lan nằm ở phía đông của nước Đức. Chọn câu đúng.
- Lựa chọn: A. Polen liegt westlich von Deutschland. | B. Polen liegt im Osten von Deutschland. | C. Polen liegt östlich von Deutschland. | D. Polen liegt nördlich von Deutschland.
- Đáp án: C. Polen liegt östlich von Deutschland.
- Dịch: Ba Lan nằm ở phía đông của nước Đức.
- Giải thích: Ba Lan không nằm trong Đức → **Polen liegt östlich von Deutschland.**

**Câu 149** · `chon_cau_dia_ly`
- Đề: Bản đồ (A = Spanien nằm trong B = Europa): Tây Ban Nha nằm ở phía tây nam châu Âu. Chọn câu đúng.
- Lựa chọn: A. Spanien liegt südwestlich von Europa. | B. Spanien liegt im Südwesten von Europa. | C. Spanien liegt im Nordosten von Europa. | D. Spanien liegt nordöstlich von Europa.
- Đáp án: B. Spanien liegt im Südwesten von Europa.
- Dịch: Tây Ban Nha nằm ở phía tây nam châu Âu.
- Giải thích: Tây Ban Nha nằm **trong** châu Âu → **Spanien liegt im Südwesten von Europa.**

**Câu 150** · `chon_cau_dia_ly`
- Đề: Bản đồ (A = Frankreich, B = Deutschland; hai nước riêng): Pháp nằm ở phía tây của nước Đức. Chọn câu đúng.
- Lựa chọn: A. Frankreich liegt westlich von Deutschland. | B. Frankreich liegt im Westen von Deutschland. | C. Frankreich liegt östlich von Deutschland. | D. Frankreich liegt im Osten von Deutschland.
- Đáp án: A. Frankreich liegt westlich von Deutschland.
- Dịch: Pháp nằm ở phía tây của nước Đức.
- Giải thích: Pháp không nằm trong Đức → **Frankreich liegt westlich von Deutschland.**

---

## PHẦN 4: BỘ SINH ĐỀ NGẪU NHIÊN VÔ HẠN & DỮ LIỆU NGUỒN CHUẨN (`SINGLE SOURCE OF TRUTH`)

### 4.1. Mục tiêu và nguyên tắc
Màn hình bài tập có khu vực **"Luyện Phản Xạ Ngẫu Nhiên Không Giới Hạn"** với nút **"Đổi bộ đề ngẫu nhiên mới"** (giữ nguyên cơ chế, cách tính EXP và bộ lọc dạng bài như các bài trước). Nội dung ngẫu nhiên do các Engine dưới đây sinh ra, theo các nguyên tắc:
1. **Một nguồn dữ liệu duy nhất:** mọi câu lấy từ các bảng ở mục 4.2 và các bảng ở Phần 1. **Cấm** sinh dạng từ hay **dữ kiện địa lý** ngoài các bảng này.
2. **Đề, đáp án, dịch nghĩa, giải thích và voice cùng sinh ra từ MỘT đối tượng** (`question object`).
3. **Mỗi bộ đề ngẫu nhiên** gồm 150 câu theo **đúng phân bổ 18 dạng** của bảng 3.1; **không có hai câu trùng nhau** (so khớp sau khi chuẩn hóa chữ hoa/thường, dấu câu, khoảng trắng); **không trùng với 150 câu cố định** và **không trùng câu của các bài trước**. Trùng thì bốc lại tối đa 20 lần, vẫn trùng thì đổi mẫu câu.
4. **Hạt giống (`seed`)** được lưu cùng bộ đề để tái hiện lỗi.
5. **Không sinh câu mơ hồ:** câu có nhiều đáp án đúng phải liệt kê **đủ** vào `accepted_answers`. Đáp án nhiễu của dạng chọn **không được vô tình đúng** (xem E4, E5).
6. **Bài này chỉ dùng Nominativ** cho mạo từ. **Cấm** sinh `einen / keinen / den`.
7. **Cấm** sinh câu địa lý ngoài bảng **A6**. Mỗi câu địa lý phải mang `fact_id`.

### 4.2. DỮ LIỆU NGUỒN CHUẨN (Phụ lục A)
#### A1. `NOUN_POOL` — danh từ cho engine mạo từ
Lấy 25 danh từ Chủ đề A (Phần 1.2) cộng thêm `der Rucksack (die Rucksäcke)`, `die Kinder` (số nhiều của `das Kind`), `die Studenten` (số nhiều của `der Student`). Mỗi từ có `gender ∈ {m, f, n, pl}` và `plural`.

#### A2. `ARTICLES` — Nominativ
```python
DEF     = {"m": "der", "f": "die", "n": "das", "pl": "die"}
INDEF   = {"m": "ein", "f": "eine", "n": "ein"}          # số nhiều: KHÔNG có
NEG     = {"m": "kein", "f": "keine", "n": "kein", "pl": "keine"}
PRONOUN = {"m": "er", "f": "sie", "n": "es", "pl": "sie"}

def neg_answer(asked_noun, real_noun):     # mẫu câu trả lời phủ định (dạng viet_lai_cau_kein)
    a, r = asked_noun, real_noun
    if a.gender == "pl":
        return f"Nein, das sind keine {a.plural}. Das sind {r.plural}."
    return f"Nein, das ist {NEG[a.gender]} {a.noun}. Das ist {INDEF[r.gender]} {r.noun}."
# neg_answer(Heft, Buch) -> "Nein, das ist kein Heft. Das ist ein Buch."
# neg_answer(Brille, Handy) -> "Nein, das ist keine Brille. Das ist ein Handy."
```
> Quy tắc: `asked_noun` và `real_noun` **khác nhau**; câu hỏi `Ist das ein/eine X?` dùng `INDEF` đúng giống của X.

#### A3. `LAENDER` — quốc gia, mạo từ, ngôn ngữ, cụm `aus` / `in`
| Quốc gia | Mạo từ | Ngôn ngữ | `aus …` | `in …` | Nghĩa |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Deutschland | — | Deutsch | aus Deutschland | in Deutschland | Đức |
| Österreich | — | Deutsch | aus Österreich | in Österreich | Áo |
| die Schweiz | die | Deutsch / Französisch / Italienisch | aus der Schweiz | in der Schweiz | Thụy Sĩ |
| Frankreich | — | Französisch | aus Frankreich | in Frankreich | Pháp |
| Spanien | — | Spanisch | aus Spanien | in Spanien | Tây Ban Nha |
| Italien | — | Italienisch | aus Italien | in Italien | Ý |
| Polen | — | Polnisch | aus Polen | in Polen | Ba Lan |
| Russland | — | Russisch | aus Russland | in Russland | Nga |
| die Türkei | die | Türkisch | aus der Türkei | in der Türkei | Thổ Nhĩ Kỳ |
| Griechenland | — | Griechisch | aus Griechenland | in Griechenland | Hy Lạp |
| Dänemark | — | Dänisch | aus Dänemark | in Dänemark | Đan Mạch |
| Finnland | — | Finnisch | aus Finnland | in Finnland | Phần Lan |
| die Niederlande | die (Pl) | Niederländisch | aus den Niederlanden | in den Niederlanden | Hà Lan |
| Ägypten | — | Arabisch | aus Ägypten | in Ägypten | Ai Cập |
| Vietnam | — | Vietnamesisch | aus Vietnam | in Vietnam | Việt Nam |
| England | — | Englisch | aus England | in England | Anh |
| die USA | die (Pl) | Englisch | aus den USA | in den USA | Hoa Kỳ |
| China | — | Chinesisch | aus China | in China | Trung Quốc |
| Japan | — | Japanisch | aus Japan | in Japan | Nhật Bản |
| Korea | — | Koreanisch | aus Korea | in Korea | Hàn Quốc |
| Portugal | — | Portugiesisch | aus Portugal | in Portugal | Bồ Đào Nha |
| Schweden | — | Schwedisch | aus Schweden | in Schweden | Thụy Điển |
| Ungarn | — | Ungarisch | aus Ungarn | in Ungarn | Hungary |
| Tschechien | — | Tschechisch | aus Tschechien | in Tschechien | Séc |
| Thailand | — | Thailändisch | aus Thailand | in Thailand | Thái Lan |
> Ghi chú: `Belgien` **không** dùng trong bài sinh 1–1 vì không có một ngôn ngữ duy nhất. Với `die Schweiz`, câu sinh dạng *„In der Schweiz spricht man Deutsch, Französisch und Italienisch.“* (không hỏi 1–1). Nước có `Mạo từ` ≠ `—` luôn hiện nhãn **"có mạo từ"**.

#### A4. `SEIN` — chia và ngữ cảnh
```python
SEIN_PRAES = {"ich": "bin", "du": "bist", "er": "ist", "wir": "sind", "ihr": "seid", "sie": "sind"}
SEIN_PRAET = {"ich": "war", "du": "warst", "er": "war", "wir": "waren", "ihr": "wart", "sie": "waren"}
PRAES_MARK = ["jetzt", "heute", "hier"]                      # dấu hiệu hiện tại
PRAET_MARK = ["gestern", "letzte Woche", "am Samstag", "früher"]   # dấu hiệu quá khứ
PLACES     = ["in der Oper", "in der Bar", "im Theater", "im Deutschkurs", "in Köln", "zu Hause", "im Park"]
```
Quy tắc: câu có `PRAES_MARK` → `SEIN_PRAES`; câu có `PRAET_MARK` → `SEIN_PRAET`. **Cấm** trộn hai loại trong cùng một câu (trừ khi đề cố ý đối lập *heute … gestern*, và mỗi vế dùng đúng thì).

#### A5. `DIRS` — tám hướng
| Mã | Tiếng Việt | Danh từ | Tính từ | `im …` |
| :-: | :--- | :--- | :--- | :--- |
| N | Bắc | der Norden | nördlich | im Norden |
| NO | Đông Bắc | der Nordosten | nordöstlich | im Nordosten |
| O | Đông | der Osten | östlich | im Osten |
| SO | Đông Nam | der Südosten | südöstlich | im Südosten |
| S | Nam | der Süden | südlich | im Süden |
| SW | Tây Nam | der Südwesten | südwestlich | im Südwesten |
| W | Tây | der Westen | westlich | im Westen |
| NW | Tây Bắc | der Nordwesten | nordwestlich | im Nordwesten |
Hướng đối lập: `N↔S`, `O↔W`, `NO↔SW`, `NW↔SO`.

#### A6. `GEO_FACTS` — dữ kiện địa lý ĐÃ KIỂM CHỨNG (nguồn duy nhất cho mọi câu về phương hướng)
Loại `INSIDE`: A nằm **trong** B → câu chuẩn dùng `im <Hướng> von B` (riêng `Mitte` dùng `in der Mitte von B`). Loại `OUTSIDE`: A và B **tách rời** → `<Tính từ> von B`.
| ID | Loại | A | Hướng | B | Câu chuẩn |
| :-: | :-: | :--- | :--- | :--- | :--- |
| F01 | INSIDE | Hanoi | Norden | Vietnam | Hanoi liegt im Norden von Vietnam. |
| F02 | INSIDE | Saigon | Süden | Vietnam | Saigon liegt im Süden von Vietnam. |
| F03 | INSIDE | Da Nang | Mitte | Vietnam | Da Nang liegt in der Mitte von Vietnam. |
| F04 | INSIDE | Haiphong | Nordosten | Vietnam | Haiphong liegt im Nordosten von Vietnam. |
| F05 | INSIDE | München | Süden | Deutschland | München liegt im Süden von Deutschland. |
| F06 | INSIDE | Köln | Westen | Deutschland | Köln liegt im Westen von Deutschland. |
| F07 | INSIDE | Dresden | Osten | Deutschland | Dresden liegt im Osten von Deutschland. |
| F08 | INSIDE | Berlin | Nordosten | Deutschland | Berlin liegt im Nordosten von Deutschland. |
| F09 | INSIDE | Bremen | Nordwesten | Deutschland | Bremen liegt im Nordwesten von Deutschland. |
| F10 | INSIDE | Hamburg | Norden | Deutschland | Hamburg liegt im Norden von Deutschland. |
| F11 | INSIDE | Bonn | Westen | Deutschland | Bonn liegt im Westen von Deutschland. |
| F12 | INSIDE | Spanien | Südwesten | Europa | Spanien liegt im Südwesten von Europa. |
| F13 | INSIDE | Griechenland | Südosten | Europa | Griechenland liegt im Südosten von Europa. |
| F14 | INSIDE | Finnland | Norden | Europa | Finnland liegt im Norden von Europa. |
| F15 | INSIDE | Portugal | Südwesten | Europa | Portugal liegt im Südwesten von Europa. |
| F16 | INSIDE | Ägypten | Nordosten | Afrika | Ägypten liegt im Nordosten von Afrika. |
| F20 | OUTSIDE | Hamburg | nördlich | Hannover | Hamburg liegt nördlich von Hannover. |
| F21 | OUTSIDE | Hannover | südlich | Hamburg | Hannover liegt südlich von Hamburg. |
| F22 | OUTSIDE | München | südlich | Berlin | München liegt südlich von Berlin. |
| F23 | OUTSIDE | Köln | westlich | Dresden | Köln liegt westlich von Dresden. |
| F24 | OUTSIDE | Dresden | östlich | Köln | Dresden liegt östlich von Köln. |
| F25 | OUTSIDE | Rostock | nordöstlich | Köln | Rostock liegt nordöstlich von Köln. |
| F26 | OUTSIDE | Bonn | südwestlich | Rostock | Bonn liegt südwestlich von Rostock. |
| F27 | OUTSIDE | Polen | östlich | Deutschland | Polen liegt östlich von Deutschland. |
| F28 | OUTSIDE | Frankreich | westlich | Deutschland | Frankreich liegt westlich von Deutschland. |
| F29 | OUTSIDE | Dänemark | nördlich | Deutschland | Dänemark liegt nördlich von Deutschland. |
| F31 | OUTSIDE | Wien | östlich | Salzburg | Wien liegt östlich von Salzburg. |
| F32 | OUTSIDE | Hanoi | nördlich | Hue | Hanoi liegt nördlich von Hue. |
| F33 | OUTSIDE | Saigon | südlich | Da Nang | Saigon liegt südlich von Da Nang. |
| F34 | OUTSIDE | Leipzig | nördlich | München | Leipzig liegt nördlich von München. |
| F35 | OUTSIDE | Kiel | nördlich | Hamburg | Kiel liegt nördlich von Hamburg. |
| F36 | OUTSIDE | Haiphong | östlich | Hanoi | Haiphong liegt östlich von Hanoi. |
| F37 | OUTSIDE | Hue | nördlich | Da Nang | Hue liegt nördlich von Da Nang. |
| F38 | OUTSIDE | Frankfurt | südlich | Hannover | Frankfurt liegt südlich von Hannover. |
> 🔒 **Cấm** thêm dữ kiện ngoài bảng này khi chưa kiểm chứng. Cặp nào hướng không rõ ràng (ví dụ nằm chéo giữa hai hướng) **không** được đưa vào.

#### A7. Quy tắc tạo đáp án nhiễu cho `chon_cau_dia_ly` và `chon_huong_la_ban`
* **`chon_cau_dia_ly`** (1 đúng + 3 nhiễu), nhiễu lấy từ ba kiểu: **(a) sai cấu trúc** — hoán `im …` ↔ `…lich` cho cùng cặp (ví dụ *„Dresden liegt im Osten von Köln.“*); **(b) sai hướng** — đổi sang hướng đối lập theo A5 nhưng giữ cấu trúc đúng; **(c) hỏng cú pháp** — thiếu `im` hoặc thiếu `von`. **Kiểm tra bắt buộc:** nhiễu **không** được trùng một dòng đúng trong A6 (đảo A↔B coi là khác).
* **`chon_huong_la_ban`**: nhiễu lấy từ 3 hướng khác trong A5; ở chế độ `noun` mọi lựa chọn là danh từ, ở chế độ `adjective` mọi lựa chọn là tính từ (không trộn).

### 4.3. CÁC ENGINE SINH ĐỀ
| Mã | Tên | Sinh ra dạng bài | Đặc tả và ràng buộc (BẮT BUỘC) |
| :-: | :--- | :--- | :--- |
| **E1** | **Artikel Builder** | `trac_nghiem`, `dien_khuyet`, `dien_tao_cau`, `noi_o`, `nghe_dien`, `phan_loai_giong`, `viet_lai_cau_kein`, `tim_loi_sai`, `dich_cau_*` | Dùng `NOUN_POOL` và **A2**. Mẫu: `Das ist ein/eine X.`, `Ist das ein/eine X? Nein, das ist kein/keine X. Das ist ein/eine Y.`, `Das sind keine X.`, và cặp `ein … / Das …` (lần đầu / đã biết). **Chỉ Nominativ.** Số nhiều không dùng `ein/eine`. `X ≠ Y`. |
| **E2** | **Sein Builder** | `trac_nghiem`, `dien_khuyet`, `dien_tao_cau`, `chia_sein_bang`, `noi_o`, `tim_loi_sai`, `dich_cau_*` | Ngôi (9, xoay đều) × thì × ngữ cảnh theo **A4**. Có dấu hiệu thời gian khớp thì. `sie` (họ) và `Sie` dùng `sind/waren`; `es` và `er/sie` (số ít) dùng `ist/war`. Bảng `chia_sein_bang` luôn đủ 6 hàng. |
| **E3** | **Länder & Sprachen Builder** | `trac_nghiem`, `dien_khuyet`, `dien_tao_cau`, `noi_o`, `nghe_dien`, `dich_cau_*`, `sap_xep_cau`, `tim_loi_sai` | Chỉ dùng **A3**. Mẫu: `Woher kommst du? — Aus {X}.`, `Ich komme {aus-cụm}.`, `{Người} spricht {Sprache}.`, `Warst du schon mal {in-cụm}?`. Nước có mạo từ **luôn** dùng cụm `aus der / aus den`, `in der / in den`. Ngôn ngữ viết hoa, không mạo từ. |
| **E4** | **Geo Builder** | `trac_nghiem`, `dien_khuyet`, `dien_tao_cau`, `nghe_dien`, `dich_cau_*`, `sap_xep_cau`, `tim_loi_sai`, `chon_cau_dia_ly` | **Chỉ** lấy dữ kiện từ **A6** (có `fact_id`). `INSIDE` → `im <Hướng> von B` (hoặc `in der Mitte von B`); `OUTSIDE` → `<Tính từ> von B`. Đáp án nhiễu theo **A7**. Lỗi `tim_loi_sai` là **hoán cấu trúc** của cùng một fact. |
| **E5** | **Compass Builder** | `chon_huong_la_ban`, `noi_o`, `trac_nghiem` | Dùng **A5**. Chế độ `noun` / `adjective`; nhiễu theo **A7**. La bàn SVG tô sáng đúng mũi tên. |
| **E6** | **Satzbau Builder** | `sap_xep_cau`, `tim_loi_sai` (lỗi vị trí) | Khung: trần thuật, W-Frage, Ja/Nein, trạng ngữ đứng đầu; **động từ ở vị trí 2** (hoặc đứng đầu câu hỏi Ja/Nein). `accepted_answers` có **mọi trật tự hợp lệ**. Token xáo trộn **khác** trật tự đúng. |
| **E7** | **Dialogue Orderer** | `hoi_thoai_sap_xep` | Lấy 4 hội thoại cố định (câu 123–126) và hội thoại theo khung (chào hỏi → hỏi → trả lời → kết thúc). Xáo trộn **khác** thứ tự gốc. Mỗi lượt có dịch. |
| **E8** | **Arena Extension** | Đấu trường | **Thêm** (không thay thế) 20 câu hỗn hợp của bài này (6 mạo từ, 4 `sein`, 4 quốc gia – ngôn ngữ, 4 phương hướng, 2 trật tự từ) vào kho Đấu trường, giữ nguyên toàn bộ câu cũ. |

---

## PHẦN 5: KIỂM THỬ TOÀN DIỆN & QA ZERO-BUG (`verify_lesson13_qa.py`)

> **Yêu cầu bắt buộc:** Sau khi code xong, Antigravity IDE phải **viết và chạy** `verify_lesson13_qa.py` (hoặc `pytest` tương đương), **sửa mọi lỗi** cho đến khi toàn bộ test đạt, rồi **dán báo cáo** theo mẫu mục 5.5. **Không được báo "xong" khi chưa chạy.**

### 5.1. Bảng đối chiếu: lỗi cũ → kiểm tra tự động
| # | Lỗi đã từng gặp | Kiểm tra tự động (phải đạt) |
| :-: | :--- | :--- |
| 1 | Dịch sai nghĩa | Mọi câu có phần `Dịch` không rỗng; bản dịch chứa từ khóa nghĩa của danh từ / quốc gia / hướng chính (từ điển `KEYWORDS_VI`: `Brille → kính`, `Tafel → bảng`, `Süden → nam`, `Polen → Ba Lan`…); câu Präteritum có *"hôm qua / đã / trước"*. Rà soát thủ công 30 câu ngẫu nhiên. |
| 2 | Thiếu phần dịch | Quét thẻ từ vựng, động từ, đoạn văn, bảng lý thuyết, 150 câu: không còn trường `*_vi` rỗng. |
| 3 | Dịch / đáp án không liên quan đề | `Giải thích` **chứa đáp án** (chuẩn hóa); ghép đáp án vào `display_sentence` → khớp `audio_text` (với `nghe_dien`). |
| 4 | Voice thiếu / sai | Mọi nút 🔊 có `speak_text` không rỗng; không chứa `[_→↔\[\]/]`, emoji, chữ số, ký tự tiếng Việt có dấu; câu điền khuyết đọc **câu đã điền đủ**. |
| 5 | Ví dụ không khớp thẻ từ (`Hotelzimmer`, `Erdbeereis`) | `test_lexikon_example_matches`: `example_de` chứa **chính lemma hoặc số nhiều** (không chỉ từ ghép). |
| 6 | Giải thích sai đáp án | Kiểm tra chéo bằng hàm: mạo từ `A2`, `sein` `A4`, quốc gia – ngôn ngữ `A3`, hướng `A5`, địa lý `A6`. |
| 7 | Câu hỏi trùng nhau | `len(set(normalize(q))) == 150`; so sánh thêm với các bài trước. |
| 8 | **`im Norden von` và `nördlich von` bị coi là một** | `test_geo_facts`: mọi câu dạng `X liegt … von Y` trong đề, đáp án, lý thuyết **phải khớp một dòng A6** (đúng loại `INSIDE`/`OUTSIDE`, đúng hướng); câu sai chỉ được nằm ở trường `Câu sai`, `Lựa chọn` hoặc bảng "Sai ❌". |
| 9 | Dữ kiện địa lý sai (`Hanoi liegt nördlich von Vietnam`) | `test_geo_facts` + `test_geo_no_inside_with_adjective`: `INSIDE` không được dùng dạng tính từ. |
| 10 | Quốc gia – ngôn ngữ sai (`Ägyptisch oder Arabisch`, `das Europa`, thẻ `Belgisch`) | `test_laender`: mọi cặp quốc gia → ngôn ngữ khớp **A3**; không có thẻ `das Europa`; ví dụ `Muttersprache` không có `oder`. |
| 11 | Thiếu mạo từ nước (`aus Türkei`) | `test_laender_article`: mọi cụm `aus/in` + `Türkei/Schweiz/Niederlande/USA` phải có `der/den`. |
| 12 | Sai mạo từ `ein/kein` | `test_artikel_nominativ`: mọi cụm `ein/eine/kein/keine + Danh từ` khớp giống ở **A1**; **không** có `einen/keinen` trong đáp án. |
| 13 | Sai chia `sein` | `test_sein_forms`: mọi cặp `ngôi + bin/ist/… war/…` khớp **A4**. |
| 14 | Làm hỏng bài cũ | `Zero-Regression Check` mục 5.2. |
| 15 | Số lượng sai | Đúng 150 câu; đúng phân bổ `16,16,6,6,12,12,8,8,8,10,4,10,6,4,4,6,6,8`; đúng 50 thẻ danh từ và 13 thẻ động từ (trừ thẻ trùng đã bỏ qua và ghi vào báo cáo). |
| 16 | Chip bộ lọc sai thứ tự / sai số | `test_ui_chips_sorted`: 18 chip **tăng dần** theo STT bảng 3.1, số trên chip = STT, số lượng trong ngoặc đúng. |
| 17 | Nhãn tab bài tập gõ cứng | `test_ui_tab_label`: nhãn **`Đủ 18 Dạng`** tính từ dữ liệu. |
| 18 | Nút lọc `die` trống | `test_ui_empty_filter_hidden`: nút lọc không có thẻ thì **ẩn**. |
| 19 | Tiêu đề danh mục bị che / cắt | `test_ui_sidebar_title`: thử màn hình 360px và 1280px. |

### 5.2. Kiểm tra không phá bài cũ (`Zero-Regression Check`)
1. **Trước khi code:** tạo nhánh `lesson-13`; làm sạch working tree; lưu **băm SHA-256** của toàn bộ file bài cũ (`lessons/a1/seed_a1_b*.py`, `verbs_db.js`, `lexikon_db.js`, `arena_generator.py`) vào `baseline_hashes.json`.
2. **Sau khi code:** so sánh băm. Các `seed_a1_b*.py` cũ: **giữ nguyên 100%** (kể cả bài có nội dung tương tự nhưng còn ngắn). `verbs_db.js`, `lexikon_db.js`, `arena_generator.py`: chỉ được **thêm** dòng (`git diff --numstat`: số dòng xóa = 0).
3. **Kiểm tra giao diện cũ:** mở các bài trước, chạy thử mỗi dạng bài → kết quả y như trước; **không có lỗi trong Console**.
4. **Tiến độ người dùng:** tiến độ, EXP, chuỗi ngày, huy hiệu ở các bài cũ **không đổi**.
5. **Kiểm tra `lesson_order` và số bài:** không trùng với bài nào đang có (xem Chỉ thị 0.2).

### 5.3. Danh sách test tự động bắt buộc
| Nhóm | Test | Mô tả |
| :--- | :--- | :--- |
| **Dữ liệu** | `test_lexikon_50` | 50 thẻ (trừ trùng); `article ∈ {der,die,das}`; `plural` hoặc `nur Sg./Pl.`; `meaning_vi`, `example_de`, `example_vi` không rỗng; giống khớp bảng chuẩn. |
| | `test_lexikon_example_matches` | `example_de` chứa lemma hoặc số nhiều của chính thẻ; **không** hai thẻ nào có cùng câu ví dụ. |
| | `test_verbs_13` | 13 thẻ động từ: 6 ngôi khớp công thức (gốc `-z`: `du duzt/sitzt/übersetzt`; gốc `-t`: `antwortest`); Perfekt khớp bảng; ví dụ chứa một dạng chia. |
| | `test_laender` | Mọi cặp quốc gia → ngôn ngữ khớp **A3**; `die Türkei, die Schweiz, die Niederlande, die USA` luôn đi với mạo từ đúng. |
| | `test_geo_facts` | Xem 5.1 mục 8–9; đồng thời mọi `fact_id` trong câu hỏi tồn tại trong **A6**. |
| **Bài tập cố định** | `test_150_questions` | Đúng 150 câu; mã 1–150 liên tục; đúng phân bổ 18 dạng. |
| | `test_unique_questions` | Không trùng sau chuẩn hóa. |
| | `test_translation_and_explanation` | `Dịch`, `Giải thích` không rỗng; giải thích chứa đáp án. |
| | `test_artikel_nominativ` | Xem 5.1 mục 12. |
| | `test_sein_forms` | Xem 5.1 mục 13. |
| | `test_compass_mapping` | 6 câu `chon_huong_la_ban`: hướng tô sáng, danh từ và tính từ khớp **A5**; mỗi câu đúng 1 đáp án đúng, các lựa chọn cùng chế độ. |
| | `test_geo_options_unique_correct` | 8 câu `chon_cau_dia_ly`: đáp án đúng khớp A6; **3 đáp án nhiễu không khớp bất kỳ dòng A6 nào**. |
| | `test_neg_answers` | 6 câu `viet_lai_cau_kein`: đáp án khớp hàm `neg_answer()`. |
| | `test_tts_clean` | Mọi `speak_text` sạch (xem 5.1 mục 4). |
| **Bộ sinh** | `test_random_engine_uniqueness` | 200 bộ × 150 câu: không trùng trong bộ, không trùng 150 câu cố định, không trùng bài cũ. |
| | `test_random_engine_correctness` | 5.000 câu sinh ngẫu nhiên: 100% qua các hàm kiểm tra (mạo từ, `sein`, quốc gia – ngôn ngữ, địa lý). |
| **Giao diện** | `test_ui_18_types_visible` | Bộ lọc đủ 18 dạng; nút "Tất cả (150)"; nhãn `Đủ 18 Dạng`. |
| | `test_ui_chips_sorted` | Chip tăng dần theo STT, số đúng. |
| | `test_ui_all_audio_buttons` | Click toàn bộ nút 🔊: không lỗi, không im lặng. |
| | `test_ui_lesson_layout` | Có đủ 8 học phần, 6 sơ đồ `V1–V6`, lưới từ vựng (nút lọc trống bị ẩn), thẻ cuối trang và nút chuyển sang bài tập; sơ đồ V5 có hai tab `INSIDE`/`OUTSIDE` dùng hai bộ cặp khác nhau. |
| | `test_no_youtube` | Không có `iframe` / link `youtube` trong trang bài. |
| **Hồi quy** | `test_zero_regression` | Theo mục 5.2. |

### 5.4. Danh sách kiểm tra thủ công cuối cùng (người thật rà soát)
1. Đọc **toàn bộ lý thuyết**: không ô trống, không dịch thiếu, không bảng vỡ cột.
2. Đối chiếu bảng chuẩn hóa 0.4: câu **Berlin / Bremen / Dresden** đã sửa, chú thích **Ägyptisch**, **Belgisch**, **die Niederlande**, **die Türkei**.
3. Mở sơ đồ **V5 (la bàn)**: hai tab dùng **hai bộ cặp khác nhau**; không có câu kiểu *„Hanoi liegt nördlich von Vietnam“*.
4. Bấm 🔊 ở **mọi** bảng, thẻ và sơ đồ; nghe thử các câu `aus der Türkei`, `aus den Niederlanden`, `im Nordosten`, `nordöstlich`.
5. Làm thử **một câu mỗi dạng** (18 dạng) ở chế độ đúng và sai: `Dịch` và `Giải thích` khớp đáp án.
6. Làm đủ **150/150**: tiến độ, EXP, huy hiệu, lưu tiến độ sau khi tải lại trang.
7. Bấm **"Đổi bộ đề ngẫu nhiên mới"** ít nhất 10 lần: không lặp trong cùng bộ; không câu địa lý nào sai.
8. Mở **lưới từ vựng**: đủ 50 thẻ, bộ lọc `die` có thẻ; hai thẻ `der Laptop`/`der Computer` (nếu có) ví dụ khác nhau; thẻ `die Muttersprache` không có `oder`.
9. Chuyển sang vài bài cũ: vẫn hoạt động, nội dung không đổi.
10. Thử trên **điện thoại**: bảng cuộn ngang, 🔊 bấm được, sơ đồ co giãn, 18 chip xuống dòng gọn, tiêu đề danh mục không bị che, dấu „…“ không rớt dòng.
11. Thử **Dark / Light mode** cho 6 sơ đồ.

### 5.5. Mẫu báo cáo cuối cùng (bắt buộc dán vào phản hồi sau khi làm xong)
```
BÁO CÁO QA BÀI 13 (§2+3)
- Số bài / lesson_order được chốt: ... (đã kiểm tra xung đột với bài hiện có)  [ĐẠT/KHÔNG ĐẠT]
- Số câu hỏi: 150 / 150 (18 dạng: 16,16,6,6,12,12,8,8,8,10,4,10,6,4,4,6,6,8)    [ĐẠT/KHÔNG ĐẠT]
- Câu trùng nhau: 0                                                           [ĐẠT/KHÔNG ĐẠT]
- Thẻ danh từ thêm mới / bỏ qua vì trùng: X / Y
- Thẻ động từ thêm mới / bỏ qua vì trùng: X / Y
- test_geo_facts / test_geo_options_unique_correct (không còn "im Norden = nördlich") [ĐẠT/KHÔNG ĐẠT]
- test_laender / test_laender_article                                         [ĐẠT/KHÔNG ĐẠT]
- test_artikel_nominativ / test_sein_forms / test_neg_answers                 [ĐẠT/KHÔNG ĐẠT]
- Test TTS sạch (100% nút 🔊)                                                 [ĐẠT/KHÔNG ĐẠT]
- Chip bộ lọc tăng dần theo STT, nhãn "Đủ 18 Dạng" tính động                  [ĐẠT/KHÔNG ĐẠT]
- Nút lọc `die` không trống; tiêu đề danh mục không bị che (360px và 1280px)  [ĐẠT/KHÔNG ĐẠT]
- Bộ sinh ngẫu nhiên: 200 bộ không trùng, 5.000 câu đúng                      [ĐẠT/KHÔNG ĐẠT]
- Zero-Regression (băm bài cũ, git diff không xóa dòng nào)                   [ĐẠT/KHÔNG ĐẠT]
- Giao diện các bài cũ vẫn chạy đúng                                          [ĐẠT/KHÔNG ĐẠT]
- Các lỗi đã phát hiện và đã sửa: (liệt kê)
- Các điểm cần người dùng quyết định: (liệt kê, nếu có — ví dụ xung đột số bài)
```

---

*Hết đặc tả. Nhắc lại ba nguyên tắc cuối cho Antigravity IDE: **(1)** không động chạm bất kỳ bài cũ nào, kể cả bài có nội dung tương tự nhưng còn ngắn, và không ghi đè bài đã tồn tại; **(2)** mọi dữ liệu — đề, đáp án, dịch, giải thích, voice, dữ kiện địa lý — sinh từ **một nguồn**, và **`im Norden von` (nằm trong) khác `nördlich von` (tách rời)**; **(3)** chạy kiểm thử và dán báo cáo trước khi báo hoàn thành.*
