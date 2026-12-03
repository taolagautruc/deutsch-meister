# ĐẶC TẢ KỸ THUẬT VÀ NỘI DUNG: BÀI 15 — "ÔN TẬP A1" (§6 + §7)
## Artikelwörter im Akkusativ · Modalverben (können / müssen) · Zahlen, Ordinalzahlen & Datum · Lokale Präpositionen + Dativ (Wo?)
### 150 bài tập · 18 dạng · Trọng tâm: NGỮ PHÁP + SỐ ĐẾM + SỐ THỨ TỰ + NGÀY THÁNG NĂM SINH · QA Zero-Bug

**Gửi Antigravity IDE,**
Đây là tài liệu đặc tả **duy nhất và đầy đủ** để xây dựng **Bài 15** (lý thuyết, từ vựng, 150 bài tập, bộ sinh đề ngẫu nhiên và kiểm thử). Mọi câu hỏi, đáp án, bản dịch và giải thích **đã được soạn sẵn** ở Phần 3 — hãy nhập đúng như đặc tả, không tự đổi nghĩa, không tự bỏ câu, không tự thêm câu ngoài đặc tả (trừ bộ sinh ngẫu nhiên ở Phần 4). **Đọc kỹ từng mục và tuân thủ tuyệt đối.**

---

## CHỈ THỊ TỐI CAO (ĐỌC TRƯỚC KHI LÀM BẤT CỨ ĐIỀU GÌ)

### 0.1. Cô lập dữ liệu — KHÔNG ĐỘNG VÀO BÀI CŨ
1. **Tuyệt đối không sửa, không xóa, không ghi đè** bất kỳ bài học nào đã có (Bài 1 → Bài 14: nội dung, câu hỏi, từ vựng, động từ, tiến độ người dùng, EXP, huy hiệu, bộ lọc, Đấu trường).
2. Chỉ **tạo mới** dữ liệu của Bài 15 và **chỉ thêm dòng** (additive) vào `verbs_db.js`, `lexikon_db.js`, `arena_generator.py`. Cấm xóa dòng, cấm đổi tên khóa cũ.
3. Nếu cần sửa lỗi hiển thị **chung** (xem mục 0.5), chỉ được sửa theo cách **không làm đổi nội dung** bài cũ, và phải báo cáo riêng.

### 0.2. Chốt số thứ tự bài trước khi code (tránh ghi đè)
1. **Liệt kê** toàn bộ bài hiện có và `lesson_order` của chúng (hiện web đã có Bài 1 → Bài 14; Bài 6 = *Dativ – Giới từ – Phương tiện – Số thứ tự – Ngày tháng năm*, Bài 7 = *Beruf – Modalverben*; Bài 15 này **ôn tập §6 + §7** kết hợp Akkusativ).
2. Nếu đã tồn tại bài tên "Bài 15" với nội dung **khác** → **DỪNG, không ghi đè**, báo người dùng và chờ quyết định.
3. Nếu chưa có → tạo Bài 15. `lesson_order` = **số kế tiếp sau bài cuối cùng hiện có** (không đoán số). Tên file: `lessons/a1/seed_a1_b15.py`; sơ đồ: `static/js/on_tap_a1_b15_svg.js` (V1–V6).
4. Tiêu đề hiển thị trong danh mục: **`Bài 15: Ôn tập A1 — Akkusativ, Modalverben (können/müssen), Số đếm – Số thứ tự – Ngày tháng & Giới từ chỉ vị trí + Dativ`** (đặt theo mẫu Bài 14). Tiêu đề **tự xuống dòng**, không bị huy hiệu "Đã xong" hay "150 câu" che.
5. Huy hiệu đầu trang lý thuyết: `ÔN TẬP A1 · AKKUSATIV · MODALVERBEN · ZAHLEN & DATUM · DATIV (WO?) (BÀI 15)`. Tiêu đề lớn: **`Ôn tập A1: Akkusativ, Modalverben, Số đếm – Số thứ tự – Ngày tháng & Giới từ + Dativ`**.

### 0.3. Quy tắc bắt buộc cho mọi nội dung
1. **Không chèn link hay iframe YouTube** vào web (video chỉ là tài liệu tham khảo khi soạn đề).
2. **Mọi câu tiếng Đức** hiển thị đều có **bản dịch tiếng Việt đúng** và nút **voice `de-DE`** đọc **đúng chuỗi tiếng Đức sạch** (không đọc `___`, `[1]`, `→`, `↔`, `:`, `€`, emoji; không đọc tiếng Việt).
3. **SỐ PHẢI ĐỌC BẰNG CHỮ — tuyệt đối không đọc chữ số.** Voice phải dùng các hàm ở Phụ lục A6–A8 (`cardinal`, `ordinal`, `date_words`, `price_words`):
   - `10.000 Euro` → *„zehntausend Euro“*; `2,50 €` → *„zwei Euro fünfzig“*;
   - `12.4.1990` sau `am` → *„am zwölften April neunzehnhundertneunzig“*;
   - `3. Etage` → *„dritte Etage“* (đọc số thứ tự bằng chữ, không đọc "drei Punkt").
4. **Ví dụ phải khớp thẻ từ vựng**: ví dụ của thẻ chứa **chính từ đó** (hoặc số nhiều). Thẻ động từ: ví dụ chứa **một dạng chia** của động từ.
5. **Giải thích phải chứa đáp án** và không mâu thuẫn với đáp án.
6. Chip bộ lọc bài tập **sắp tăng dần theo STT trong bảng 3.1**, số trên chip khớp STT; nhãn tab bài tập **tính từ dữ liệu** (hiện **`Đủ 18 Dạng`**, thanh tiến độ **`/150`**) — không gõ cứng.
7. Chạy kiểm thử Phần 5 và **dán báo cáo** trước khi báo hoàn thành.

### 0.4. Chuẩn hóa nội dung bảng giảng (đã đối chiếu — ghi chú rõ trong phần lý thuyết)
| # | Trên bảng giảng | Chuẩn dùng trong web | Ghi chú hiển thị |
| :-: | :--- | :--- | :--- |
| 1 | `1. Etage` trong sơ đồ tòa nhà | **`die erste Etage` = tầng 2 theo cách đếm Việt Nam** | Ở Đức: `das Erdgeschoss` = tầng trệt (tầng 1 của VN), `die erste Etage` = tầng 2 VN… Phải có ô cảnh báo ⚠️. |
| 2 | `in dem Erdgeschoss` (ô khoanh) | **`im Erdgeschoss`** | `in + dem = im` (rút gọn thường dùng); `an + dem = am`. Cả hai dạng đều được chấp nhận ở đáp án gõ. |
| 3 | `Ich bin am … geboren` + số thứ tự có đuôi `n` gạch chân | **`am` + Dativ ⇒ số thứ tự thêm `-en`** | `am zwölften`, `am dritten`, `am ersten`… |
| 4 | Tháng viết dạng số thứ tự hoa (`Vierten`, `Zwölften`, `Elften`) | Nói nhanh: **`am zwölften Vierten`** = *am zwölften April* | Cho phép **cả hai** cách đọc tháng (số thứ tự hoặc tên tháng) trong đáp án gõ. |
| 5 | Năm `2009`, `2012`, `2022` | **`zweitausendneun`, `zweitausendzwölf`, `zweitausendzweiundzwanzig`** | Năm 1100–1999 đọc kiểu `neunzehnhundert…`; từ 2000 đọc `zweitausend…`. Cho phép gõ có/không dấu cách. |
| 6 | `Tom isst einen Kuchen. … macht den Kuchen.` | `ein/einen` (lần đầu nhắc) → `der/den` (đã biết) | Nhắc quy tắc **mạo từ bất định → xác định** khi nhắc lại danh từ. |
| 7 | `Und er braucht kein Auto. Denn er arbeitet zu Hause.` | `denn` là liên từ **vị trí 0** | Sau `denn` trật tự câu **không đổi**. |
| 8 | Bảng mạo từ Akkusativ có cột `meinen / meine / mein / meine` | Bài 15 **dùng mạo từ sở hữu ở Akkusativ giống đực** (`meinen, deinen, seinen, ihren, unseren, euren, Ihren`) | Khác Bài 14 (Bài 14 cấm). Bài 15 **được dùng**. |
| 9 | `Musst du …?`, `Müsst ihr …?` | Ghi rõ **`du musst` (không `müsst`)**, **`ihr müsst`** | Hai dạng này hay bị nhầm. |
| 10 | `Wo ist … ? — an dem Fenster` (bảng giảng 4 câu in/an/auf) | Chấp nhận `am Fenster` và `an dem Fenster` | Voice đọc dạng **đầy đủ người dùng thấy trên đáp án**. |

### 0.5. LỖI GIAO DIỆN ĐÃ THẤY TRÊN WEB BÀI 14 — PHẢI SỬA CHO BÀI 15 (và không lặp lại)
Dựa trên ảnh chụp web thực tế của chủ dự án:
1. **Ô "Giải thích" đang hiện nguyên ký tự `**ein**`** (dấu `**` hiển thị thô) thay vì **in đậm**. → Mọi chuỗi `**…**` trong dữ liệu phải được **render thành `<strong>`** (và `` `…` `` thành `<code>`), **tuyệt đối không để lộ `**` hoặc dấu backtick** trên màn hình. Thêm test `test_no_raw_markdown`.
2. **Bảng "Cheat Sheet"** đang dùng font monospace (chữ giãn, khó đọc). → Dùng font thường (sans-serif) cho cột ghi nhớ.
3. Giữ nguyên các điểm tốt: tiêu đề danh mục tự xuống dòng; nhãn `Phần 2: Bài tập (Đủ 18 Dạng)`; chip bộ lọc đánh số tăng dần; nút `Làm tiếp Câu N`; `Đổi bộ đề ngẫu nhiên mới`; hiển thị `Dịch nghĩa` và `Giải thích` ngay sau khi trả lời (cả khi đúng và sai).
4. Các lỗi người dùng đã báo từ trước (dịch sai nghĩa, thiếu dịch, dịch đáp án không liên quan đề, voice thiếu/sai, ví dụ không khớp thẻ từ, giải thích sai đáp án) → **kiểm thử tự động ở Phần 5**.

---

## PHẦN 1: DỮ LIỆU TỪ VỰNG (`verbs_db.js`, `lexikon_db.js`) — CHỈ THÊM, KHÔNG SỬA

> Nếu một thẻ **đã tồn tại** ở bài trước: **bỏ qua**, không tạo thẻ trùng, không sửa thẻ cũ (ghi vào báo cáo: *"bỏ qua vì trùng"*).

### 1.1. 14 thẻ động từ (`verbs_db`)
Cột "Chia" theo thứ tự **ich / du / er·sie·es / wir / ihr / sie·Sie**. Hai động từ 1–2 là **Modalverb** (khi dùng: chia ở vị trí 2, động từ chính **nguyên mẫu ở cuối câu**).
| STT | Động từ | Nghĩa | Chia (6 ngôi) | Ví dụ (🔊) | Dịch ví dụ |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 1 | **können** (modal) | có thể, biết (làm gì) | kann / kannst / kann / können / könnt / können | „Ich kann drei Sprachen sprechen.“ | Tôi nói được ba ngôn ngữ. |
| 2 | **müssen** (modal) | phải | muss / musst / muss / müssen / müsst / müssen | „Wir müssen heute früh aufstehen.“ | Hôm nay chúng tôi phải dậy sớm. |
| 3 | **sprechen** | nói | spreche / sprichst / spricht / sprechen / sprecht / sprechen | „Meine Lehrerin spricht sehr gut Deutsch.“ | Cô giáo tôi nói tiếng Đức rất giỏi. |
| 4 | **kochen** | nấu ăn | koche / kochst / kocht / kochen / kocht / kochen | „Mein Vater kocht heute Reis.“ | Hôm nay bố tôi nấu cơm. |
| 5 | **arbeiten** | làm việc | arbeite / arbeitest / arbeitet / arbeiten / arbeitet / arbeiten | „Sie arbeitet als Lehrerin in einer Schule.“ | Cô ấy làm giáo viên ở một trường học. |
| 6 | **kosten** | có giá, tốn | koste / kostest / kostet / kosten / kostet / kosten | „Das Fahrrad kostet zweihundert Euro.“ | Chiếc xe đạp giá hai trăm euro. |
| 7 | **funktionieren** | hoạt động, chạy tốt | funktioniere / funktionierst / funktioniert / funktionieren / funktioniert / funktionieren | „Mein Handy funktioniert nicht.“ | Điện thoại của tôi không hoạt động. |
| 8 | **brauchen** | cần | brauche / brauchst / braucht / brauchen / braucht / brauchen | „Wir brauchen keinen Regenschirm.“ | Chúng tôi không cần ô. |
| 9 | **essen** | ăn | esse / isst / isst / essen / esst / essen | „Mai isst einen Apfel.“ | Mai ăn một quả táo. |
| 10 | **hängen** (treo, ở vị trí treo) | treo | hänge / hängst / hängt / hängen / hängt / hängen | „Die Lampe hängt über dem Tisch.“ | Cái đèn treo phía trên cái bàn. |
| 11 | **stehen** | đứng (đồ vật dựng đứng) | stehe / stehst / steht / stehen / steht / stehen | „Der Stuhl steht neben dem Schrank.“ | Cái ghế đứng cạnh cái tủ. |
| 12 | **liegen** | nằm (đồ vật nằm ngang) | liege / liegst / liegt / liegen / liegt / liegen | „Die Zeitung liegt auf dem Sofa.“ | Tờ báo nằm trên ghế sofa. |
| 13 | **feiern** | ăn mừng, tổ chức (tiệc) | feiere / feierst / feiert / feiern / feiert / feiern | „Wir feiern am fünften Mai Geburtstag.“ | Chúng tôi mừng sinh nhật vào ngày 5 tháng 5. |
| 14 | **kaufen** | mua | kaufe / kaufst / kauft / kaufen / kauft / kaufen | „Anna kauft eine Lampe im Supermarkt.“ | Anna mua một cái đèn ở siêu thị. |

> Lưu ý hiển thị thẻ: `essen` đổi `e → i` ở `du` và `er/sie/es` (**isst, isst**: `du isst`, không phải `du ißt`); `sprechen`: `du sprichst`, `er spricht`; `arbeiten`/`kosten` thêm `-e-` ở `du`/`er`/`ihr` (`arbeitest, arbeitet`; `kostest, kostet`).

### 1.2. 40 thẻ danh từ (`lexikon_db`) — 2 chủ đề, mỗi chủ đề 20 thẻ
#### Chủ đề A: Tòa nhà, vị trí, đồ vật (20 thẻ)
| STT | Mạo từ + Danh từ | Số nhiều | Nghĩa | Ví dụ (🔊) | Dịch ví dụ |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 1 | **das Erdgeschoss** | die Erdgeschosse | tầng trệt | „Der Eingang liegt im Erdgeschoss.“ | Lối vào nằm ở tầng trệt. |
| 2 | **die Etage** | die Etagen | tầng (từ tầng 2 VN trở lên) | „Das Büro liegt in der ersten Etage.“ | Văn phòng nằm ở tầng một (tầng 2 theo cách đếm VN). |
| 3 | **der Eingang** | die Eingänge | lối vào | „Der Eingang ist links.“ | Lối vào ở bên trái. |
| 4 | **der Ausgang** | die Ausgänge | lối ra | „Der Ausgang ist rechts.“ | Lối ra ở bên phải. |
| 5 | **die Toilette** | die Toiletten | nhà vệ sinh | „Wo ist die Toilette?“ | Nhà vệ sinh ở đâu? |
| 6 | **die Bibliothek** | die Bibliotheken | thư viện | „Die Bibliothek ist sehr groß.“ | Thư viện rất rộng. |
| 7 | **der Lesesaal** | die Lesesäle | phòng đọc | „Der Lesesaal liegt rechts.“ | Phòng đọc nằm bên phải. |
| 8 | **die Garderobe** | die Garderoben | chỗ gửi / treo áo khoác | „Meine Jacke hängt an der Garderobe.“ | Áo khoác của tôi treo ở chỗ treo áo. |
| 9 | **die Post** | nur Sg. | bưu điện | „Die Post liegt in der vierten Etage.“ | Bưu điện nằm ở tầng bốn. |
| 10 | **das Café** | die Cafés | quán cà phê | „Wir trinken Kaffee im Café.“ | Chúng tôi uống cà phê trong quán cà phê. |
| 11 | **das Büro** | die Büros | văn phòng | „Mein Büro ist klein.“ | Văn phòng của tôi nhỏ. |
| 12 | **der Fernseher** | die Fernseher | ti vi | „Unser Fernseher ist neu.“ | Ti vi của chúng tôi còn mới. |
| 13 | **die Wand** | die Wände | bức tường | „Das Foto hängt an der Wand.“ | Bức ảnh treo trên tường. |
| 14 | **das Fenster** | die Fenster | cửa sổ | „Der Tisch steht am Fenster.“ | Cái bàn đứng cạnh cửa sổ. |
| 15 | **der Boden** | die Böden | sàn nhà, mặt đất | „Die Flasche liegt auf dem Boden.“ | Cái chai nằm trên sàn. |
| 16 | **die Flasche** | die Flaschen | cái chai | „Der Wein ist in der Flasche.“ | Rượu vang ở trong chai. |
| 17 | **der Wein** | die Weine | rượu vang | „Wir trinken heute Wein.“ | Hôm nay chúng tôi uống rượu vang. |
| 18 | **der Becher** | die Becher | cái cốc (không quai) | „Der Becher steht neben dem Glas.“ | Cái cốc đứng cạnh cái ly. |
| 19 | **das Glas** | die Gläser | cái ly thủy tinh | „Das Glas steht neben der Flasche.“ | Cái ly đứng cạnh cái chai. |
| 20 | **der Aufzug** | die Aufzüge | thang máy | „Der Aufzug ist links.“ | Thang máy ở bên trái. |

#### Chủ đề B: Số, ngày tháng, gia đình, ngôn ngữ (20 thẻ)
| STT | Mạo từ + Danh từ | Số nhiều | Nghĩa | Ví dụ (🔊) | Dịch ví dụ |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 21 | **der Geburtstag** | die Geburtstage | sinh nhật, ngày sinh | „Mein Geburtstag ist am dritten März.“ | Sinh nhật tôi vào ngày 3 tháng 3. |
| 22 | **das Datum** | die Daten | ngày tháng | „Wie ist das Datum heute?“ | Hôm nay là ngày bao nhiêu? |
| 23 | **das Jahr** | die Jahre | năm | „Ein Jahr hat zwölf Monate.“ | Một năm có mười hai tháng. |
| 24 | **der Monat** | die Monate | tháng | „Der Dezember ist der zwölfte Monat.“ | Tháng Mười hai là tháng thứ mười hai. |
| 25 | **die Woche** | die Wochen | tuần | „Eine Woche hat sieben Tage.“ | Một tuần có bảy ngày. |
| 26 | **der Tag** | die Tage | ngày | „Der erste Tag im Jahr ist der erste Januar.“ | Ngày đầu tiên của năm là mùng 1 tháng 1. |
| 27 | **das Wochenende** | die Wochenenden | cuối tuần | „Am Wochenende muss ich nicht arbeiten.“ | Cuối tuần tôi không phải làm việc. |
| 28 | **die Sprache** | die Sprachen | ngôn ngữ | „Mein Lehrer spricht vier Sprachen.“ | Thầy giáo tôi nói bốn ngôn ngữ. |
| 29 | **der Lehrer** | die Lehrer | thầy giáo | „Unser Lehrer kommt um acht Uhr.“ | Thầy giáo của chúng tôi đến lúc tám giờ. |
| 30 | **die Lehrerin** | die Lehrerinnen | cô giáo | „Meine Tochter ist Lehrerin.“ | Con gái tôi là giáo viên. |
| 31 | **das Telefon** | die Telefone | điện thoại bàn / cuộc gọi | „Am Telefon muss ich freundlich sein.“ | Khi nghe điện thoại tôi phải thân thiện. |
| 32 | **der Reis** | nur Sg. | cơm, gạo | „Meine Tochter kocht gern Reis.“ | Con gái tôi thích nấu cơm. |
| 33 | **die Tochter** | die Töchter | con gái | „Unsere Tochter ist zehn Jahre alt.“ | Con gái chúng tôi mười tuổi. |
| 34 | **der Sohn** | die Söhne | con trai | „Mein Sohn ist am vierten Juli geboren.“ | Con trai tôi sinh ngày 4 tháng 7. |
| 35 | **der Onkel** | die Onkel | chú / bác / cậu | „Mein Onkel wohnt in Hamburg.“ | Chú tôi sống ở Hamburg. |
| 36 | **der Preis** | die Preise | giá | „Der Preis ist sehr gut.“ | Giá rất tốt. |
| 37 | **der Euro** | die Euro | đồng euro | „Das Buch kostet zwanzig Euro.“ | Quyển sách giá hai mươi euro. |
| 38 | **die Zahl** | die Zahlen | con số | „Ich lerne die Zahlen von eins bis hundert.“ | Tôi học các con số từ một đến một trăm. |
| 39 | **die Nummer** | die Nummern | số (thứ tự, số phòng) | „Welche Nummer hat dein Zimmer?“ | Phòng của bạn số mấy? |
| 40 | **das Kind** | die Kinder | đứa trẻ | „Das Kind hat ein Fahrrad.“ | Đứa trẻ có một chiếc xe đạp. |

> Bộ lọc thẻ `Tất cả / der / die / das / nur Sg. / nur Pl.`: nút nào không có thẻ thì **ẩn**. Mỗi thẻ có: mạo từ, nghĩa, số nhiều (🔊), ví dụ (🔊) và **dòng dịch ví dụ**.

---
## PHẦN 2: LÝ THUYẾT (TRANG "LÝ THUYẾT & NGỮ PHÁP") — DÀI, ĐẦY ĐỦ, CÓ ÂM THANH

> **Nguyên tắc:** bám sát bảng giảng (§6 + §7) rồi **mở rộng** trong phạm vi A1. **Đây là bài ôn tập → phải nhắc lại TOÀN BỘ kiến thức của 5 nhóm bảng giảng**: (1) Artikelwörter im Akkusativ, (2) Modalverben können/müssen, (3) Ordinalzahlen + `Ich bin am … geboren` + cách đọc năm, (4) Gebäudeplan + `in + Dativ`, (5) Präpositionen mit Dativ (`an, auf, hinter, in, neben, über, unter, vor, zwischen` + `hängen/stehen/liegen`). Mọi câu tiếng Đức có dịch + nút 🔊. Mục ⭐ là mở rộng (nhãn "⭐ Mở rộng"). **Mọi số trong lý thuyết cũng có nút 🔊 đọc bằng chữ.**

### 2.0. Bố cục trang
1. **Đầu trang:** huy hiệu (mục 0.2.5); tiêu đề lớn; đoạn mô tả (*"…8 học phần lý thuyết, 6 sơ đồ SVG, 40 thẻ danh từ + 14 thẻ động từ, 150 bài tập 18 dạng…"* — số liệu **tính từ dữ liệu**); 5 pill chủ điểm: `Akkusativ`, `Modalverben`, `Zahlen & Datum`, `Gebäude`, `Dativ (Wo?)`.
2. **8 thẻ đánh số** (Học phần 1–8), mỗi thẻ có tiêu đề, bảng, ví dụ, ô cảnh báo.
3. **6 sơ đồ SVG tương tác `V1–V6`** (Học phần 8).
4. **Lưới thẻ từ vựng** (14 động từ + 40 danh từ), bộ lọc ẩn nút trống.
5. **Thẻ cuối trang:** *"Nắm vững toàn bộ lý thuyết bài học?"* + nút **"Đã học xong lý thuyết • Tiếp theo ➡️"**.
6. Bảng có cột "Ví dụ" **không** dùng font monospace; cột đủ rộng để dấu „…“ không rớt dòng; Markdown `**…**` phải render thành **in đậm** (mục 0.5).

---

### HỌC PHẦN 1: ARTIKELWÖRTER IM AKKUSATIV (MẠO TỪ Ở CÁCH 4)

#### 1.1. Akkusativ là gì?
- **Nominativ (C1)** = chủ ngữ — hỏi `Wer?` (ai) / `Was?` (cái gì) + động từ.
- **Akkusativ (C4)** = **tân ngữ trực tiếp** — hỏi `Wen?` (ai) / `Was?` (cái gì) + động từ + chủ ngữ.
- Cách tìm nhanh: tìm động từ → hỏi *„Wer + V?“* ra chủ ngữ → hỏi *„Wen/Was + V + chủ ngữ?“* ra tân ngữ. Ví dụ *„Tom isst einen Kuchen.“*: `Wer isst?` → Tom (Nom); `Was isst Tom?` → einen Kuchen (Akk).
- ⚠️ **Chỉ GIỐNG ĐỰC (m) đổi hình thức khi sang Akkusativ.** Giống cái (f), giống trung (n), số nhiều (PL) **giữ nguyên** như Nominativ.

#### 1.2. Bảng Nominativ → Akkusativ (đúng bảng giảng, thêm cột Nominativ để so sánh)
| Giống | Xác định (Nom → **Akk**) | Bất định (Nom → **Akk**) | Phủ định `kein` (Nom → **Akk**) | Sở hữu `mein` (Nom → **Akk**) |
| :-: | :--- | :--- | :--- | :--- |
| **m** | der → **den** | ein → **einen** | kein → **keinen** | mein → **meinen** |
| **f** | die → **die** | eine → **eine** | keine → **keine** | meine → **meine** |
| **n** | das → **das** | ein → **ein** | kein → **kein** | mein → **mein** |
| **PL** | die → **die** | (không có mạo từ) → **–** | keine → **keine** | meine → **meine** |

Ví dụ (🔊 mỗi câu): *„Ich habe einen Computer.“* (Tôi có một cái máy tính.) · *„Sie hat eine Tasche.“* (Cô ấy có một cái túi.) · *„Er hat ein Auto.“* (Anh ấy có một cái ô tô.) · *„Wir haben Hunger.“* · *„Ich habe keine Kinder.“* (Tôi không có con.)

#### 1.3. Mạo từ sở hữu ở Akkusativ — 9 chủ sở hữu × 4 loại danh từ (⚠️ Bài 15 **được dùng** giống đực Akk)
Quy tắc: **chủ sở hữu quyết định từ gốc**, **danh từ bị sở hữu quyết định đuôi**. Đuôi Akk: m **`-en`**, f **`-e`**, n **không đuôi**, PL **`-e`**.
| Chủ sở hữu | m (der Bruder) | f (die Schwester) | n (das Auto) | PL (die Eltern) |
| :-: | :--- | :--- | :--- | :--- |
| ich | **meinen** Bruder | **meine** Schwester | **mein** Auto | **meine** Eltern |
| du | **deinen** Bruder | **deine** Schwester | **dein** Auto | **deine** Eltern |
| er | **seinen** Bruder | **seine** Schwester | **sein** Auto | **seine** Eltern |
| sie (cô ấy) | **ihren** Bruder | **ihre** Schwester | **ihr** Auto | **ihre** Eltern |
| es | **seinen** Bruder | **seine** Schwester | **sein** Auto | **seine** Eltern |
| wir | **unseren** Bruder | **unsere** Schwester | **unser** Auto | **unsere** Eltern |
| ihr (các bạn) | **euren** Bruder | **eure** Schwester | **euer** Auto | **eure** Eltern |
| sie (họ) | **ihren** Bruder | **ihre** Schwester | **ihr** Auto | **ihre** Eltern |
| Sie (ngài) | **Ihren** Bruder | **Ihre** Schwester | **Ihr** Auto | **Ihre** Eltern |

- ⚠️ `euer` bỏ `e` khi có đuôi: `euer → eure, euren` (không phải *eurere*, *eueren*).
- **Ba nghĩa của `ihr/Ihr`:** `ihr` (viết thường) = **của cô ấy** hoặc **của họ**; `Ihr` (viết hoa) = **của ngài/quý vị**. Ví dụ: *Sie besucht **ihren** Opa* (cô ấy – ông của cô ấy) · *Sie besuchen **ihren** Opa* (họ) · *Besuchen Sie **Ihren** Opa?* (ngài).
- Ví dụ bảng giảng: *„Thomas hat ein Auto. **Sein** Auto ist neu und kostet zehntausend Euro.“* (`das Auto` n → `sein`, không đuôi) · *„Tom isst einen Kuchen. **Seine** Mutter macht den Kuchen.“* (`die Mutter` f → `seine`; chủ sở hữu là Tom → `sein-`).

#### 1.4. Mạo từ bất định → xác định (nhắc lại danh từ đã biết)
Lần **đầu** nhắc danh từ (chưa biết) → `ein/eine/einen`. Lần **sau** (đã biết, cả hai bên đều biết) → `der/die/das/den`.
| Câu | Giải thích |
| :--- | :--- |
| *Anna hat **eine** Tasche. Sie kauft **die** Tasche im Supermarkt.* | `eine` (lần đầu) → `die` (đã biết) |
| *Tom isst **einen** Kuchen. Seine Mutter macht **den** Kuchen.* | giống đực Akk: `einen` → `den` |
| *David hat **einen** Computer. **Der** Computer funktioniert sehr gut.* | câu sau `der Computer` là **chủ ngữ** (Nominativ) nên là `der`, không phải `den` |

#### 1.5. `kein` và `nicht` (phủ định)
- `kein-` phủ định **danh từ có `ein` hoặc không có mạo từ**: *Ich habe **kein** Auto.* · *Er braucht **keinen** Computer.* · *Wir haben **keine** Zeit.*
- `nicht` phủ định **động từ / tính từ / câu**: *Meine Tochter kann **nicht** kochen.* · *Ich arbeite **nicht**.*
- Danh từ có mạo từ **xác định hoặc sở hữu** → dùng `nicht`: *Ich suche **nicht** meinen Kuli.*
- Phủ định của `ein-` = `kein-` (đuôi giống `ein`): `einen → keinen`, `eine → keine`, `ein → kein`.

#### 1.6. Động từ hay đi với Akkusativ (ôn tập)
`haben, brauchen, kaufen, suchen, essen, trinken, lesen, sehen, schreiben, machen, nehmen, besuchen, kochen, lieben, finden`. Ví dụ: *Du kochst Reis.* · *Wir sehen einen Film.* · *Sie liest eine Zeitung.* · *Ihr kauft einen Rucksack.*
⭐ **Giới từ + Akkusativ (FUDGO):** `für, um, durch, gegen, ohne` — *Das Geschenk ist für **den** Lehrer.* (`der Lehrer` → `den`). ⭐ **Đại từ Akk:** `mich, dich, ihn, sie, es, uns, euch, sie, Sie` — *Ich sehe **ihn**.* (không có trong bài tập).

#### 1.7. Phân tích 4 đoạn trên bảng giảng (đối chiếu Việt – Đức, 🔊)
| Câu | Dịch | Phân tích |
| :--- | :--- | :--- |
| *Thomas hat ein Auto. Sein Auto ist neu und kostet zehntausend Euro.* | Thomas có một chiếc ô tô. Ô tô của anh ấy còn mới và giá mười nghìn euro. | `ein Auto` Akk (n, không đổi); `Sein Auto` Nom (chủ ngữ) |
| *Anna hat eine Tasche. Sie kauft die Tasche im Supermarkt.* | Anna có một cái túi. Cô ấy mua cái túi ở siêu thị. | `die Tasche` f: Akk = Nom; `im` = `in dem` (Dativ) |
| *Tom isst einen Kuchen. Seine Mutter macht den Kuchen.* | Tom ăn một cái bánh. Mẹ anh ấy làm cái bánh đó. | `einen/den` = m Akk |
| *David hat einen Computer. Der Computer funktioniert sehr gut. Und er braucht kein Auto. Denn er arbeitet zu Hause.* | David có một cái máy tính. Máy tính chạy rất tốt. Và anh ấy không cần ô tô, vì anh ấy làm việc ở nhà. | `kein Auto` Akk n; `denn` = vì (vị trí 0) |

#### 1.8. 10 lỗi hay gặp (hiển thị "Sai ❌ → Đúng ✅")
| Sai ❌ | Đúng ✅ | Vì sao |
| :--- | :--- | :--- |
| Ich habe ein Bruder. | Ich habe **einen** Bruder. | `der Bruder` m → Akk `einen` |
| Er kauft ein Hund. | Er kauft **einen** Hund. | `der Hund` m |
| Sie hat einen Tasche. | Sie hat **eine** Tasche. | `die Tasche` f không đổi |
| Wir haben keinen Auto. | Wir haben **kein** Auto. | `das Auto` n → `kein` |
| Sie besucht ihre Opa. | Sie besucht **ihren** Opa. | `der Opa` m → `-en` |
| Ich suche mein Kuli. | Ich suche **meinen** Kuli. | `der Kuli` m |
| Du brauchst deinen Tasche. | Du brauchst **deine** Tasche. | f → `-e` |
| Wir sehen den Film. (khi lần đầu nhắc) | Wir sehen **einen** Film. | chưa biết → bất định |
| Ich habe nicht Zeit. | Ich habe **keine** Zeit. | phủ định danh từ → `kein-` |
| Wir besuchen unsere Onkel. | Wir besuchen **unseren** Onkel. | `der Onkel` m số ít |

---

### HỌC PHẦN 2: MODALVERBEN `können` VÀ `müssen`

#### 2.1. Bảng chia (đúng bảng giảng) và nghĩa
| Ngôi | **können** (có thể / biết) | **müssen** (phải) |
| :-: | :--- | :--- |
| ich | **kann** | **muss** |
| du | **kannst** | **musst** |
| er / sie / es | **kann** | **muss** |
| wir | **können** | **müssen** |
| ihr | **könnt** | **müsst** |
| sie / Sie | **können** | **müssen** |

- Ngôi `ich` và `er/sie/es` **giống nhau** (không có đuôi `-t`): *ich kann, er kann* (không phải *er kannt*).
- ⚠️ **`du musst`** (không có `ü`); **`ihr müsst`** (có `ü`).
- Nghĩa: `können` = **khả năng** (*Ich kann drei Sprachen sprechen.*) hoặc **khả thi**; `müssen` = **bắt buộc** (*Ich muss um sechs Uhr aufstehen.*).

#### 2.2. Cấu trúc câu — Satzklammer (khung câu)
`Chủ ngữ + Modalverb (vị trí 2) + … + Động từ chính NGUYÊN MẪU (cuối câu).`
| Loại câu | Ví dụ | Dịch |
| :--- | :--- | :--- |
| Khẳng định | *Ich kann drei Sprachen sprechen.* | Tôi nói được ba ngôn ngữ. |
| Câu hỏi Ja/Nein | *Kannst du viele Sprachen sprechen?* | Bạn nói được nhiều ngôn ngữ không? |
| Câu hỏi W | *Wann musst du aufstehen?* | Khi nào bạn phải dậy? |
| Trạng ngữ đứng đầu | *Am Samstag muss ich arbeiten.* | Thứ Bảy tôi phải làm việc. (Modalverb vẫn ở vị trí 2) |
| Phủ định | *Meine Tochter kann nicht kochen.* | Con gái tôi không biết nấu ăn. |

- **Động từ tách + modal:** động từ chính **ở nguyên mẫu, KHÔNG tách**: *Ich muss um sechs Uhr **aufstehen**.* (không phải *Ich muss um sechs Uhr auf stehen / steht auf*).
- **Trả lời câu hỏi:** *Musst du als Lehrerin am Wochenende arbeiten? — Ja, ich muss am Samstag arbeiten.* · *Müsst ihr immer freundlich sein? — Ja, wir müssen am Telefon immer freundlich sein.* · *Kann deine Tochter Reis kochen? — Nein, meine Tochter kann nicht kochen.* Khi trả lời đổi đại từ: `du → ich`, `ihr → wir`, `deine Tochter → meine Tochter`.
- `als Lehrerin` = *với tư cách là giáo viên* (sau `als` không có mạo từ).
- `nicht müssen` = **không cần phải** (không bắt buộc): *Du musst nicht kommen.* = Bạn không cần phải đến.

#### 2.3. 10 lỗi hay gặp
| Sai ❌ | Đúng ✅ | Vì sao |
| :--- | :--- | :--- |
| Ich kannst kochen. | Ich **kann** kochen. | `ich` → `kann` |
| Er kannt kochen. | Er **kann** kochen. | `er` không có `-t` |
| Du müsst arbeiten. | Du **musst** arbeiten. | `du` → `musst` |
| Ihr musst arbeiten. | Ihr **müsst** arbeiten. | `ihr` → `müsst` |
| Wir kann sprechen. | Wir **können** sprechen. | `wir` → `können` |
| Er kann sprechen drei Sprachen. | Er kann drei Sprachen **sprechen**. | nguyên mẫu ở cuối |
| Ich muss um sieben Uhr steht auf. | Ich muss um sieben Uhr **aufstehen**. | sau modal dùng nguyên mẫu |
| Ich kann zu sprechen. | Ich kann **sprechen**. | modal không dùng `zu` |
| Kannst kochen du? | **Kannst du** kochen? | chủ ngữ sau động từ chia |
| Am Samstag ich muss arbeiten. | Am Samstag **muss ich** arbeiten. | modal ở vị trí 2 |

---

### HỌC PHẦN 3: SỐ ĐẾM (`KARDINALZAHLEN`) — ÔN TẬP KỸ

#### 3.1. 0 – 20 (🔊 từng số)
| Số | Chữ | Số | Chữ | Số | Chữ |
| :-: | :--- | :-: | :--- | :-: | :--- |
| 0 | null | 7 | sieben | 14 | vierzehn |
| 1 | eins | 8 | acht | 15 | fünfzehn |
| 2 | zwei | 9 | neun | 16 | sechzehn |
| 3 | drei | 10 | zehn | 17 | siebzehn |
| 4 | vier | 11 | elf | 18 | achtzehn |
| 5 | fünf | 12 | zwölf | 19 | neunzehn |
| 6 | sechs | 13 | dreizehn | 20 | zwanzig |

#### 3.2. Hàng chục và số ghép (đơn vị trước, chục sau, nối bằng `und`)
| Số | Chữ |
| :-: | :--- |
| 20 | zwanzig |
| 21 | einundzwanzig |
| 22 | zweiundzwanzig |
| 30 | dreißig |
| 40 | vierzig |
| 50 | fünfzig |
| 60 | sechzig |
| 70 | siebzig |
| 80 | achtzig |
| 90 | neunzig |
| 99 | neunundneunzig |
- Quy tắc: **số đơn vị + `und` + số chục**: 21 = `einundzwanzig` (**một**-và-hai-mươi). Viết liền một từ, đơn vị `1` là **`ein`** (không phải `eins`).
- ⚠️ Chính tả: `sechzehn` (bỏ `s`), `siebzehn` (bỏ `en`), `dreißig` (có `ß`), `sechzig`, `siebzig`.
- ⚠️ `eins` chỉ khi **đứng một mình/cuối số** (*Es ist eins.*, *hunderteins*); **trước danh từ** dùng `ein-` (*ein Euro*, *ein Uhr*).

#### 3.3. Số lớn và giá tiền (phát hiện: bảng giảng có `10.000 Euro`)
| Số | Chữ | Ghi chú |
| :-: | :--- | :--- |
| 100 | einhundert | cũng nói `hundert` |
| 101 | einhunderteins | cuối số dùng `eins` |
| 250 | zweihundertfünfzig |  |
| 999 | neunhundertneunundneunzig |  |
| 1.000 | eintausend | cũng nói `tausend` |
| 1.250 | eintausendzweihundertfünfzig | giá tiền cũng đọc `zwölfhundertfünfzig` |
| 2.000 | zweitausend |  |
| 10.000 | zehntausend | nhà bảng giảng: Auto kostet 10.000 Euro |
| 45.000 | fünfundvierzigtausend |  |
| 100.000 | einhunderttausend | cũng nói `hunderttausend` |
- Ở Đức **dấu chấm ngăn hàng nghìn** (`10.000`), **dấu phẩy là thập phân** (`2,50`). 
- Giá tiền: `2,50 €` = *zwei Euro fünfzig*; `9,99 €` = *neun Euro neunundneunzig*; `1,20 €` = *ein Euro zwanzig*. Nghìn trở lên viết liền: `zehntausend`, `fünfundvierzigtausend`.
- Hỏi giá: *Was kostet das Fahrrad?* — *Es kostet zweihundertfünfzig Euro.*

#### 3.4. Năm (`Jahreszahlen`)
| Năm | Cách đọc |
| :-: | :--- |
| 1900 | neunzehnhundert |
| 1905 | neunzehnhundertfünf |
| 1978 | neunzehnhundertachtundsiebzig |
| 1990 | neunzehnhundertneunzig |
| 1999 | neunzehnhundertneunundneunzig |
| 2000 | zweitausend |
| 2005 | zweitausendfünf |
| 2009 | zweitausendneun |
| 2012 | zweitausendzwölf |
| 2020 | zweitausendzwanzig |
| 2022 | zweitausendzweiundzwanzig |
- **1100–1999** đọc **số trăm** (`neunzehn`+`hundert`+…): 1990 = *neunzehnhundertneunzig*. **Từ 2000** đọc như số thường: 2012 = *zweitausendzwölf*. Không dùng `im Jahr` bắt buộc: *Ich bin 2012 geboren.* hoặc *Ich bin im Jahr 2012 geboren.*
- Tuổi: *Ich bin neunundzwanzig Jahre alt.* (`Jahre` luôn số nhiều sau số).

---

### HỌC PHẦN 4: SỐ THỨ TỰ (`ORDINALZAHLEN`) VÀ NGÀY THÁNG NĂM SINH

#### 4.1. Quy tắc tạo số thứ tự (đúng bảng giảng: 1–20)
- **1 → 19:** số đếm + **`-te`**: `zweite, vierte, fünfte, sechste, neunte, zehnte, elfte, zwölfte, dreizehnte … neunzehnte`.
- **Từ 20 trở lên:** số đếm + **`-ste`**: `zwanzigste, einundzwanzigste … dreißigste, einunddreißigste`.
- ⚠️ **4 từ bất quy tắc:** `erste` (1), `dritte` (3), `siebte` (7), `achte` (8).
- Viết bằng chữ số: thêm **dấu chấm** sau số: `3.` = *dritte*; `20.` = *zwanzigste*.
- **Đuôi theo cách (case):** sau `der` (Nom, m/f) → **`-e`** (*der dritte Mai*); sau `am` / `in der` (Dativ) → **`-en`** (*am dritten Mai*, *in der dritten Etage*).

#### 4.2. Bảng số thứ tự 1.–31. (🔊 mỗi dòng)
| STT | Số thứ tự (Nom, sau `der`) | Sau `am` (Dativ, +n) | Ghi chú |
| :-: | :--- | :--- | :--- |
| 1. | erste | am ersten | bất quy tắc |
| 2. | zweite | am zweiten |  |
| 3. | dritte | am dritten | bất quy tắc |
| 4. | vierte | am vierten |  |
| 5. | fünfte | am fünften |  |
| 6. | sechste | am sechsten |  |
| 7. | siebte | am siebten | bất quy tắc (`siebte`, không `siebente` ở A1) |
| 8. | achte | am achten | bất quy tắc (chỉ một `t`) |
| 9. | neunte | am neunten |  |
| 10. | zehnte | am zehnten |  |
| 11. | elfte | am elften |  |
| 12. | zwölfte | am zwölften |  |
| 13. | dreizehnte | am dreizehnten |  |
| 14. | vierzehnte | am vierzehnten |  |
| 15. | fünfzehnte | am fünfzehnten |  |
| 16. | sechzehnte | am sechzehnten |  |
| 17. | siebzehnte | am siebzehnten |  |
| 18. | achtzehnte | am achtzehnten |  |
| 19. | neunzehnte | am neunzehnten | 1–19 thêm **-te** |
| 20. | zwanzigste | am zwanzigsten | từ 20 trở lên thêm **-ste** |
| 21. | einundzwanzigste | am einundzwanzigsten |  |
| 22. | zweiundzwanzigste | am zweiundzwanzigsten |  |
| 23. | dreiundzwanzigste | am dreiundzwanzigsten |  |
| 24. | vierundzwanzigste | am vierundzwanzigsten |  |
| 25. | fünfundzwanzigste | am fünfundzwanzigsten |  |
| 26. | sechsundzwanzigste | am sechsundzwanzigsten |  |
| 27. | siebenundzwanzigste | am siebenundzwanzigsten |  |
| 28. | achtundzwanzigste | am achtundzwanzigsten |  |
| 29. | neunundzwanzigste | am neunundzwanzigsten |  |
| 30. | dreißigste | am dreißigsten |  |
| 31. | einunddreißigste | am einunddreißigsten | `einunddreißigste` |

#### 4.3. Tháng (`Monate`) và hai cách nói tháng
| Tháng | Tên | Nói nhanh bằng số thứ tự | Câu |
| :-: | :--- | :--- | :--- |
| 1 | Januar | der erste (tháng thứ 1) | im Januar |
| 2 | Februar | der zweite (tháng thứ 2) | im Februar |
| 3 | März | der dritte (tháng thứ 3) | im März |
| 4 | April | der vierte (tháng thứ 4) | im April |
| 5 | Mai | der fünfte (tháng thứ 5) | im Mai |
| 6 | Juni | der sechste (tháng thứ 6) | im Juni |
| 7 | Juli | der siebte (tháng thứ 7) | im Juli |
| 8 | August | der achte (tháng thứ 8) | im August |
| 9 | September | der neunte (tháng thứ 9) | im September |
| 10 | Oktober | der zehnte (tháng thứ 10) | im Oktober |
| 11 | November | der elfte (tháng thứ 11) | im November |
| 12 | Dezember | der zwölfte (tháng thứ 12) | im Dezember |
- *Im Mai* = vào tháng Năm (`im` = `in dem`, Dativ).

#### 4.4. `Ich bin am … geboren` (đúng bảng giảng) — mẫu và ví dụ
**Công thức:** `Ich bin am` + **số thứ tự + `-en`** + **tháng** + **năm** + `geboren.`
| Ngày sinh | Đọc sau `am` (tên tháng) | Đọc sau `am` (tháng bằng số thứ tự, như bảng giảng) |
| :-: | :--- | :--- |
| 12.4.1990 | am zwölften April neunzehnhundertneunzig | am zwölften Vierten neunzehnhundertneunzig |
| 5.12.2009 | am fünften Dezember zweitausendneun | am fünften Zwölften zweitausendneun |
| 17.8.1993 | am siebzehnten August neunzehnhundertdreiundneunzig | am siebzehnten Achten neunzehnhundertdreiundneunzig |
| 9.11.2012 | am neunten November zweitausendzwölf | am neunten Elften zweitausendzwölf |
| 16.1.1978 | am sechzehnten Januar neunzehnhundertachtundsiebzig | am sechzehnten Ersten neunzehnhundertachtundsiebzig |
| 24.3.2022 | am vierundzwanzigsten März zweitausendzweiundzwanzig | am vierundzwanzigsten Dritten zweitausendzweiundzwanzig |
- Hỏi ngày sinh: *Wann bist du geboren?* · *Wann hast du Geburtstag?* — Trả lời: *Ich bin am zwölften April neunzehnhundertneunzig geboren.* · *Ich habe am dritten März Geburtstag.*
- Hỏi ngày hôm nay: *Der Wievielte ist heute?* (**Nominativ**) → *Heute ist **der** dritte Dezember.* ; *Den Wievielten haben wir heute?* (**Akkusativ**) → *Heute haben wir **den** dritten Dezember.*
- ⚠️ `am` + ngày (Dativ → `-en`) **luôn**: *am ersten*, *am zwanzigsten*, *am einunddreißigsten*.
- Cách viết số ngày: `12.4.1990` hoặc `12. April 1990`. Voice đọc **bằng chữ** (mục 0.3.3).

#### 4.5. 10 lỗi hay gặp
| Sai ❌ | Đúng ✅ | Vì sao |
| :--- | :--- | :--- |
| Ich bin am zwölfte April geboren. | am **zwölften** April | `am` + Dativ → `-en` |
| am dreite Mai | am **dritten** Mai | bất quy tắc `dritte` |
| am einste Juli | am **ersten** Juli | bất quy tắc `erste` |
| am siebente / siebzehnte (nhầm 7 và 17) | 7. **siebten**; 17. **siebzehnten** | khác nhau hoàn toàn |
| am achtte August | am **achten** August | chỉ một `t` |
| am zwanzigten | am **zwanzigsten** | từ 20 thêm `-ste` |
| siebenzehn / sechszehn | **siebzehn / sechzehn** | bỏ `en` / `s` |
| eins Euro | **ein** Euro | trước danh từ dùng `ein` |
| neunzehn-hundert-neunzig đọc "neunzehn neunzig" | **neunzehnhundertneunzig** | năm 1900+ phải có `hundert` |
| zweitausend und zwölf (tách rời, có `und`) | **zweitausendzwölf** | không `und` ở năm 2012 |

---

### HỌC PHẦN 5: GIỚI TỪ CHỈ VỊ TRÍ + DATIV (`WO?`) — `an, auf, hinter, in, neben, über, unter, vor, zwischen`

#### 5.1. Chín giới từ (đúng sơ đồ hình hộp trên bảng giảng)
| Giới từ | Nghĩa | Hình dung | Ví dụ (🔊) | Dịch |
| :-: | :--- | :--- | :--- | :--- |
| **in** | bên trong | trong hộp | *Die Zeitung liegt in der Tasche.* | Tờ báo nằm trong cái túi. |
| **auf** | trên (mặt phẳng, tiếp xúc) | trên nóc hộp | *Der Becher steht auf dem Tisch.* | Cái cốc đứng trên bàn. |
| **an** | sát cạnh / bám vào (mặt đứng, mép) | dính vào cạnh hộp | *Der Fernseher hängt an der Wand.* | Ti vi treo trên tường. |
| **über** | phía trên (không chạm) | lơ lửng trên hộp | *Die Lampe hängt über dem Tisch.* | Đèn treo phía trên bàn. |
| **unter** | phía dưới | dưới hộp | *Das Buch liegt unter dem Heft.* | Quyển sách nằm dưới quyển vở. |
| **vor** | phía trước | trước hộp | *Das Fahrrad steht vor dem Haus.* | Xe đạp đứng trước nhà. |
| **hinter** | phía sau | sau hộp | *Der Garten ist hinter dem Haus.* | Khu vườn ở phía sau nhà. |
| **neben** | bên cạnh | cạnh hộp | *Der Tisch steht neben dem Stuhl.* | Cái bàn đứng cạnh cái ghế. |
| **zwischen** | ở giữa (hai vật) | giữa hai hộp | *Der Tisch steht zwischen dem Stuhl und dem Schrank.* | Cái bàn đứng giữa cái ghế và cái tủ. |

#### 5.2. Mạo từ ở Dativ khi hỏi `Wo?` (đứng yên, vị trí)
Bảng giảng ghi: *`in` = bên trong + **C3 (Dativ)***. Cả 9 giới từ trên khi trả lời **`Wo?`** (ở đâu, không di chuyển) đi với **Dativ**.
| Giống | Nominativ | **Dativ (xác định)** | **Dativ (bất định)** | Ví dụ |
| :-: | :--- | :--- | :--- | :--- |
| m | der Tisch | **dem** Tisch | einem Tisch | auf **dem** Tisch |
| f | die Wand | **der** Wand | einer Wand | an **der** Wand |
| n | das Fenster | **dem** Fenster | einem Fenster | vor **dem** Fenster |
| PL | die Taschen | **den** Taschen (+`n`) | – | in **den** Taschen |
- **Số nhiều:** danh từ thêm **`-n`** ở Dativ (`die Kinder → den Kindern`; đã có `-n`/`-s` thì không thêm: `den Taschen`, `den Autos`).
- ⭐ **Rút gọn:** `an + dem = am` (*am Fenster*), `in + dem = im` (*im Erdgeschoss*). Chỉ rút gọn với **`dem`**. Với `der` thì giữ nguyên: *in der Tasche*, *an der Wand*.
- ⭐ **Xem trước:** `Wohin?` (đi đâu, có chuyển động) dùng **Akkusativ** — *Ich stelle den Becher auf den Tisch.* **Không có trong bài tập Bài 15.**

#### 5.3. Ba động từ vị trí `hängen – stehen – liegen`
| Động từ | Dùng cho | Ví dụ |
| :-: | :--- | :--- |
| **stehen** | đồ vật **đứng/dựng** (bàn, ghế, tủ, chai, cốc, ly, máy tính) | *Die Flasche steht auf dem Tisch.* |
| **liegen** | đồ vật **nằm ngang/phẳng** (sách, vở, báo, điện thoại, bút, thư) | *Das Handy liegt auf dem Sofa.* |
| **hängen** | đồ vật **treo** (tranh, ti vi trên tường, đèn, áo khoác) | *Das Bild hängt an der Wand.* |
- Câu hỏi: *Wo steht / liegt / hängt …?* hoặc *Wo ist …?* (dùng được cho mọi vật). Trả lời: *Der Becher steht auf dem Tisch.*
- Chọn `in / an / auf`: **`in`** = bên trong (*in der Flasche, in der Tasche*); **`auf`** = trên mặt phẳng nằm ngang (*auf dem Tisch, auf dem Boden*); **`an`** = sát/dính vào mặt đứng hoặc mép (*an der Wand, am Fenster*).

#### 5.4. 5 + 4 câu trên bảng giảng (đối chiếu Việt – Đức, 🔊)
| Tiếng Việt | Tiếng Đức |
| :--- | :--- |
| Ti vi treo trên tường. | Der Fernseher hängt **an der Wand**. |
| Cái bàn đứng cạnh cái ghế. | Der Tisch steht **neben dem Stuhl**. |
| Quyển sách nằm dưới quyển vở. | Das Buch liegt **unter dem Heft**. |
| Chiếc cốc đứng trên bàn. | Der Becher steht **auf dem Tisch**. |
| Tờ báo nằm trong túi xách. | Die Zeitung liegt **in der Tasche**. |
| Bàn ở đâu? — sát cửa sổ. | Wo ist der Tisch? — **An dem Fenster / Am Fenster.** |
| Chai ở đâu? — trên sàn. | Wo ist die Flasche? — **Auf dem Boden.** |
| Rượu vang ở đâu? — trong chai. | Wo ist der Wein? — **In der Flasche.** |
| Bức tranh ở đâu? — trên tường. | Wo ist das Bild? — **An der Wand.** |

#### 5.5. 10 lỗi hay gặp
| Sai ❌ | Đúng ✅ | Vì sao |
| :--- | :--- | :--- |
| Der Becher steht auf der Tisch. | auf **dem** Tisch | `der Tisch` m → `dem` |
| Das Bild hängt an dem Wand. | an **der** Wand | `die Wand` f → `der` |
| Die Zeitung liegt in die Tasche. | in **der** Tasche | `Wo?` → Dativ (không Akk) |
| Das Bild hängt auf der Wand. | **an** der Wand | mặt đứng → `an` |
| Die Flasche steht an dem Boden. | **auf** dem Boden | mặt nằm ngang → `auf` |
| Der Wein ist auf der Flasche. | **in** der Flasche | bên trong → `in` |
| Das Buch steht auf dem Tisch. | Das Buch **liegt** … | sách nằm ngang → `liegen` |
| Das Bild liegt an der Wand. | Das Bild **hängt** … | tranh treo → `hängen` |
| Der Hund liegt hinter den Tür. | hinter **der** Tür | `die Tür` f → `der` |
| Wir wohnen in der Wohnung im ersten Etage. | in **der ersten** Etage | `die Etage` f Dativ → `der ersten` |

---

### HỌC PHẦN 6: SƠ ĐỒ TÒA NHÀ (`GEBÄUDEPLAN`) — NÓI VỊ TRÍ BẰNG SỐ THỨ TỰ + `links / rechts`

#### 6.1. Sơ đồ (đúng bảng giảng) — **dùng chung cho các câu hỏi về tòa nhà**
| Tầng (Đức) | Cách gọi theo VN | **links** (bên trái) | **rechts** (bên phải) |
| :--- | :--- | :--- | :--- |
| **die vierte Etage** (4.) | tầng 5 | die Post | das Café |
| **die dritte Etage** (3.) | tầng 4 | die Garderobe | die Zeitung |
| **die zweite Etage** (2.) | tầng 3 | die Bibliothek | der Lesesaal |
| **die erste Etage** (1.) | tầng 2 | das Büro | die Toilette |
| **das Erdgeschoss** (EG) | tầng 1 (trệt) | der Eingang | der Ausgang |

⚠️ **Cảnh báo cho người Việt:** ở Đức **tầng trệt không được tính là "Etage"**. `das Erdgeschoss` = tầng trệt; `die erste Etage` = tầng **trên** tầng trệt (tầng 2 của VN). Nhiều bài tập bên dưới nhắc lại thông tin tầng ngay trong đề để người học không cần nhìn sơ đồ.

#### 6.2. Mẫu câu
| Mẫu | Ví dụ (🔊) | Dịch |
| :--- | :--- | :--- |
| `Wo liegt/ist …?` | *Wo liegt die Bibliothek?* | Thư viện nằm ở đâu? |
| `… liegt in der + số thứ tự + -en + Etage + links/rechts.` | *Die Bibliothek liegt in der zweiten Etage links.* | Thư viện nằm ở tầng ba (2.) bên trái. |
| Tầng trệt: `im Erdgeschoss` | *Der Eingang liegt im Erdgeschoss links.* | Lối vào nằm ở tầng trệt, bên trái. |
| `In welcher Etage …?` | *In welcher Etage liegt die Post? — In der vierten Etage.* | Bưu điện ở tầng nào? — Ở tầng bốn (4.). |
- Quy tắc: `die Etage` giống **cái** → Dativ `in der` + số thứ tự **`-en`**: *in der ersten / zweiten / dritten / vierten Etage*. `das Erdgeschoss` giống **trung** → `im` (= `in dem`).
- `links` / `rechts` đứng **cuối câu**; `geradeaus` = đi thẳng ⭐.

---

### HỌC PHẦN 7: BÀI ĐỌC TỔNG HỢP (CÓ DỊCH + AUDIO 🔊)

#### 7.1. Văn bản T1: *„Steckbrief: Lena“* (Akkusativ + können/müssen + ngày sinh) — dùng cho câu 113–115
> Lena ist am neunten Oktober zweitausendfünf geboren. Sie wohnt in der vierten Etage. Sie hat einen Hund, aber sie hat keine Katze. Lena kann zwei Sprachen sprechen: Deutsch und Englisch. Am Wochenende muss sie nicht arbeiten.

*Dịch:* Lena sinh ngày 9 tháng 10 năm 2005. Cô ấy sống ở tầng bốn (4.). Cô ấy có một con chó nhưng không có con mèo nào. Lena nói được hai ngôn ngữ: tiếng Đức và tiếng Anh. Cuối tuần cô ấy không phải làm việc.

#### 7.2. Văn bản T2: *„Das Gebäude“* (Gebäudeplan + in + Dativ) — dùng cho câu 116–118
> Das Gebäude hat ein Erdgeschoss und vier Etagen. Im Erdgeschoss ist der Eingang links und der Ausgang rechts. In der ersten Etage links ist das Büro. Die Toilette ist in der ersten Etage rechts. Die Bibliothek liegt in der zweiten Etage links und der Lesesaal liegt rechts.

*Dịch:* Tòa nhà có một tầng trệt và bốn tầng. Ở tầng trệt, lối vào bên trái, lối ra bên phải. Văn phòng ở tầng một (1.) bên trái. Nhà vệ sinh ở tầng một (1.) bên phải. Thư viện nằm ở tầng hai (2.) bên trái và phòng đọc nằm bên phải.

---

### HỌC PHẦN 8: BẢNG TỔNG HỢP & ĐẶC TẢ 6 SƠ ĐỒ SVG (`static/js/on_tap_a1_b15_svg.js`)

#### 8.1. Bảng tổng hợp (Cheat Sheet — in được 1 trang; **font thường, không monospace**)
| Chủ điểm | Ghi nhớ nhanh |
| :--- | :--- |
| **Akkusativ** | Tân ngữ (`Wen/Was?`). Chỉ **giống đực** đổi: `der→den`, `ein→einen`, `kein→keinen`, `mein→meinen`. f, n, PL giữ nguyên. |
| **Sở hữu Akk** | Từ gốc theo chủ sở hữu; đuôi theo danh từ: m `-en`, f `-e`, n ∅, PL `-e`; `euer → eure/euren`. |
| **ein → der** | Lần đầu `ein/eine/einen`, nhắc lại `der/die/das/den`. |
| **kein / nicht** | `kein` phủ định danh từ; `nicht` phủ định động từ/tính từ. |
| **können** | `kann, kannst, kann, können, könnt, können`. |
| **müssen** | `muss, musst, muss, müssen, müsst, müssen`. |
| **Khung modal** | `S + Modal (vị trí 2) + … + Infinitiv (cuối)`. Động từ tách giữ nguyên mẫu: *Ich muss aufstehen.* |
| **Số đếm** | `21 = einundzwanzig` (đơn vị trước); `16 sechzehn`, `17 siebzehn`, `30 dreißig`; `10.000 = zehntausend`; `eins` → `ein` trước danh từ. |
| **Số thứ tự** | 1–19 `+te`, từ 20 `+ste`; bất quy tắc **erste, dritte, siebte, achte**. |
| **Ngày sinh** | `am` + số thứ tự **`-en`** + tháng + năm: *am zwölften April neunzehnhundertneunzig*. |
| **Năm** | 1100–1999: `…hundert…`; từ 2000: `zweitausend…`. |
| **Tầng** | `im Erdgeschoss`; `in der ersten/zweiten/dritten/vierten Etage` (links/rechts cuối câu). |
| **Giới từ + Dativ** | `an, auf, hinter, in, neben, über, unter, vor, zwischen`; m/n `dem`, f `der`, PL `den + n`; `am`, `im`. |
| **Động từ vị trí** | `stehen` (đứng), `liegen` (nằm), `hängen` (treo). |

#### 8.2. Đặc tả 6 sơ đồ SVG
Mỗi sơ đồ có tiêu đề `Sơ đồ V#: …` (tiếng Việt), nhãn tiếng Đức, hoạt động đúng ở Dark/Light, nút `◀ n / N ▶` đổi ví dụ, và mọi câu Đức có nút 🔊 (số/ngày **đọc bằng chữ**).
| Mã | Đặt ở học phần | Tên sơ đồ | Hành vi bắt buộc |
| :-: | :-: | :--- | :--- |
| **V1** | 1 | **Máy mạo từ Akkusativ** | Chọn **động từ** + **danh từ** (theo bảng ghép `VERB_NOUN_PAIRS`, A9) + **loại mạo từ** (`xác định / bất định / kein / sở hữu`) + **chủ ngữ** (9 ngôi). Hiện bảng Nom → Akk, **tô sáng ô đổi (chỉ giống đực)**; sinh câu + dịch + 🔊. Có chế độ "Lần đầu → nhắc lại" (`ein → der`). |
| **V2** | 2 | **Khung câu Modalverb (`Satzklammer`)** | Chọn ngôi + `können/müssen` + động từ chính (kể cả động từ tách) + trạng ngữ. Hoạt ảnh: modal ở vị trí 2, nguyên mẫu bay xuống **cuối câu**. Có chế độ câu hỏi và `nicht`. |
| **V3** | 3 | **Máy đọc số** | Ô nhập số (0–999.999) hoặc thanh trượt + nút **giá tiền (€)**; hiển thị cách đọc từng khối (`hundert`, `und`, `tausend`) tô màu; 🔊 đọc bằng chữ. Phải khớp hàm `cardinal()` (A6). |
| **V4** | 4 | **Máy số thứ tự & ngày sinh** | Chọn ngày (1–31), tháng (1–12), năm (1950–2025) → hiển thị `Ich bin am … geboren.` theo **2 cách đọc tháng**; tô sáng đuôi `-en`; 🔊. Phải khớp `date_words()` (A8). |
| **V5** | 6 | **Tòa nhà tương tác (`Gebäudeplan`)** | Vẽ 5 tầng (EG + 4 Etage) × `links/rechts` theo bảng 6.1. Bấm một phòng → câu *„Die Bibliothek liegt in der zweiten Etage links.“* + dịch + 🔊; có nút "Hỏi ngẫu nhiên: Wo liegt …?". |
| **V6** | 5 | **Hình hộp giới từ (`Wo?` + Dativ)** | Hình hộp trung tâm + 9 vòng tròn giới từ (đúng bảng giảng). Chọn **vật** (từ `POS_OBJECTS`, A10) + giới từ → sinh câu đúng **động từ vị trí** và **Dativ** (vd *„Das Buch liegt unter dem Heft.“*), tô sáng mạo từ Dativ, hiện rút gọn `am/im` khi hợp lệ. |

---
## PHẦN 3: KHO 150 BÀI TẬP ĐỘC NHẤT CỦA BÀI 15 (`lessons/a1/seed_a1_b15.py`) — 18 DẠNG BÀI

Toàn bộ **150 câu** dưới đây là câu **mới sáng tác** (chỉ lấy ý tưởng từ bảng giảng, **không bê nguyên**). Chủ ngữ **xoay đủ 9 ngôi** (`ich, du, er, sie, es, wir, ihr, sie (họ), Sie`) cùng nhiều tên riêng (Lan, Mai, Tom, Minh, Anna, Lara, Herr Weber, Frau Kim…), nhiều bối cảnh (nhà, văn phòng, tòa nhà, siêu thị, sinh nhật, lớp học). **Số, ngày, năm, giá tiền, tầng, ngôi và danh từ được đổi liên tục** để người học không học vẹt. **Trọng tâm theo yêu cầu: ngữ pháp (Akkusativ, Modalverben, Dativ) + số đếm + số thứ tự + ngày tháng năm sinh** — khoảng **65/150 câu** xoay quanh số/số thứ tự/ngày tháng/tầng.

> 🔒 **Ràng buộc nội dung:** Bài 15 **được dùng** mạo từ sở hữu Akkusativ giống đực (`meinen, deinen, seinen, ihren, unseren, euren`). **Không dùng** `Wohin?` + Akkusativ (chỉ có `Wo?` + Dativ). **Không dùng** `dürfen`. Giờ giấc (nếu có) viết bằng chữ như Bài 14.

### 3.1. Bảng phân bổ 150 câu theo 18 dạng
| STT | Mã dạng (`type`) | Tên dạng bài hiển thị | Số lượng | Mã câu | Trọng tâm |
| :-: | :--- | :--- | :-: | :-: | :--- |
| 1 | `trac_nghiem` | Trắc nghiệm | **16** | 1–16 | Mạo từ Akk, `kein`, sở hữu Akk, modal, số thứ tự, số đếm, giới từ + Dativ |
| 2 | `dien_khuyet` | Điền khuyết | **16** | 17–32 | Mạo từ, sở hữu Akk, chia `können/müssen`, số thứ tự, mạo từ Dativ |
| 3 | `dich_nghia_vd` | Dịch từ: Việt → Đức | **6** | 33–38 | Danh từ tòa nhà, số đếm, số thứ tự |
| 4 | `dich_nghia_dv` | Dịch từ: Đức → Việt | **6** | 39–44 | Giới từ, động từ, danh từ |
| 5 | `noi_o` | Nối ô (Matching) | **8** | 45–52 | Số đếm, số thứ tự, sở hữu Akk, chia modal, giới từ, ngày tháng |
| 6 | `dien_tao_cau` | Điền 2 chỗ trống tạo câu | **10** | 53–62 | Akk, modal, ngày sinh, Dativ, tầng, giá tiền |
| 7 | `nghe_dien` | Nghe `de-DE` và điền từ | **10** | 63–72 | Nghe và điền: Akk, modal, ngày, tầng, giá tiền, năm |
| 8 | `dich_cau_vd` | Dịch câu: Việt → Đức | **8** | 73–80 | Câu hoàn chỉnh theo 5 chủ điểm |
| 9 | `dich_cau_dv` | Dịch câu: Đức → Việt | **8** | 81–88 | Câu ngắn |
| 10 | `sap_xep_cau` | Sắp xếp từ thành câu | **10** | 89–98 | Vị trí modal, khung câu, ngày sinh, tầng, giới từ |
| 11 | `phan_loai_giong` | Phân loại `der / die / das` | **4** | 99–102 | Danh từ tòa nhà, đồ vật |
| 12 | `tim_loi_sai` | Tìm lỗi và sửa câu | **10** | 103–112 | Lỗi Akk, modal, số thứ tự, Dativ, số đếm |
| 13 | `dung_sai` | Đọc hiểu Đúng / Sai | **6** | 113–118 | 2 đoạn văn × 3 mệnh đề |
| 14 | `hoi_thoai_sap_xep` | Sắp xếp hội thoại | **4** | 119–122 | Ngày sinh, hỏi đường, phỏng vấn, tìm đồ |
| 15 | `phan_loai_cach` 🆕 | **Phân loại Nominativ / Akkusativ / Dativ** | **6** | 123–128 | Cụm in đậm là C1, C4 hay C3 |
| 16 | `viet_so_bang_chu` 🆕 | **Viết số bằng chữ** | **8** | 129–136 | Số 2–6 chữ số, giá tiền |
| 17 | `viet_ngay_thang` 🆕 | **Viết ngày tháng năm sinh bằng chữ** | **8** | 137–144 | `am` + số thứ tự + tháng + năm |
| 18 | `toa_nha_vi_tri` 🆕 | **Tòa nhà: chọn câu chỉ vị trí đúng** | **6** | 145–150 | Tầng + links/rechts + Dativ |
| | | **TỔNG CỘNG BÀI 15** | **150** | 1–150 | **100% độc nhất + QA Zero-Bug** |

> Phân bổ chuẩn để kiểm thử: `16,16,6,6,8,10,10,8,8,10,4,10,6,4,6,8,8,6`.

### 3.2. Đặc tả giao diện và chấm điểm cho 4 dạng bài MỚI (🆕) — dùng lại component cũ cho 14 dạng còn lại
| Dạng | Giao diện người học | Dữ liệu (`question object`) | Quy tắc chấm điểm |
| :--- | :--- | :--- | :--- |
| `phan_loai_cach` | Bảng 4 hàng; mỗi hàng 1 câu tiếng Đức, **cụm cần xét in đậm**, **3 nút**: `Nominativ` / `Akkusativ` / `Dativ` | `items` = 4 × {`sentence`, `target_phrase`, `case` (`Nom`/`Akk`/`Dat`), `reason_vi`, `translation_vi`} | Đúng khi **cả 4 hàng** đúng; hàng sai tô đỏ và hiện `reason_vi` (nêu câu hỏi `Wer/Wen/Wo` hoặc giới từ). |
| `viet_so_bang_chu` | Hiển thị **số bằng chữ số** (đúng định dạng Đức: `1.250`, `2,50 €`); ô gõ chữ | `number` (hoặc `euro`, `cent`), `accepted_answers`, `translation_vi` | Chuẩn hóa: chữ thường, **bỏ khoảng trắng và dấu `-`**, `ä/ö/ü/ß` gõ thành `ae/oe/ue/ss`. Chấp nhận `hundert/einhundert`, `tausend/eintausend`; giá tiền chấp nhận có/không từ `Euro`. |
| `viet_ngay_thang` | Hiển thị ngày dạng số (`3.5.1985`); yêu cầu gõ phần **sau `am`** (hoặc sau `Heute ist der`) | `day`, `month`, `year`, `case` (`dat`/`nom`), `accepted_answers`, `translation_vi` | Chuẩn hóa như trên. **Chấp nhận cả hai cách đọc tháng**: tên tháng (*Mai*) **hoặc** số thứ tự (*Fünften*), không phân biệt hoa thường. Đáp án phải khớp `date_words()` (A8). |
| `toa_nha_vi_tri` | Hiển thị **mini-sơ đồ tòa nhà** (bảng 6.1) tô sáng phòng cần hỏi + câu hỏi + 4 lựa chọn | `room`, `floor`, `side`, `question`, `options`, `correct_option_id`, `translation_vi`, `explanation` | Trắc nghiệm một đáp án; voice đọc **câu đáp án đúng**; số thứ tự đọc bằng chữ. |

> 🔊 **Voice:** sau khi trả lời, nút `🔊` đọc **câu tiếng Đức đúng đầy đủ**. Không đọc `___`, `[1]`, `→`, `↔`, `:`, `€`, emoji. **Số, năm, ngày, giá tiền đọc bằng chữ** (A6–A8).
> 🈯 **Quy tắc `Dịch` theo dạng:** `dich_nghia_vd` = nghĩa tiếng Việt của đề kèm đáp án Đức; `dich_nghia_dv`, `dich_cau_dv` = **đáp án tiếng Việt**; `dien_khuyet`, `dien_tao_cau`, `dich_cau_vd`, `tim_loi_sai`, `sap_xep_cau` = **nghĩa tiếng Việt của câu đáp án**; `nghe_dien` = bản dịch câu nghe; `noi_o`, `phan_loai_*` = dịch từng cặp / hàng; `hoi_thoai_sap_xep` = dịch từng lượt; `viet_so_bang_chu`, `viet_ngay_thang` = nghĩa tiếng Việt của số/ngày. **Không được để trống phần dịch.**
> 🔠 So khớp **không phân biệt hoa thường**, bỏ dấu câu cuối; chấp nhận `ä/ö/ü/ß` gõ thành `ae/oe/ue/ss`.
> ✳️ **Hiển thị Markdown:** `**…**` → in đậm, `` `…` `` → code; **không để lộ ký tự thô** (mục 0.5).

### 3.3. Danh sách chi tiết 150 câu hỏi
> **Quy ước:** `Đề` — nội dung câu hỏi; `Lựa chọn` — chỉ ở trắc nghiệm / chọn vị trí; `Đáp án` — các đáp án chấp nhận cách nhau ` / ` (ô trống: `[1] …; [2] …`); `Dịch` — bản dịch tiếng Việt; `Giải thích` — **luôn chứa đáp án**.

#### NHÓM 1: TRẮC NGHIỆM (`trac_nghiem` — Câu 1 → 16)

**Câu 1** · `trac_nghiem`
- Đề: Chọn mạo từ đúng: „Die Studentin braucht heute ___ Heft.“
- Lựa chọn: A. einen | B. eine | C. ein | D. einem
- Đáp án: C. ein
- Dịch: Hôm nay nữ sinh viên cần một quyển vở.
- Giải thích: `das Heft` là giống trung; ở Akkusativ giống trung không đổi → **ein** Heft.

**Câu 2** · `trac_nghiem`
- Đề: Chọn mạo từ đúng: „Wir haben ___ Garten hinter dem Haus.“
- Lựa chọn: A. ein | B. eine | C. einen | D. einer
- Đáp án: C. einen
- Dịch: Chúng tôi có một khu vườn phía sau nhà.
- Giải thích: `der Garten` là giống đực, tân ngữ của `haben` → Akkusativ → **einen** Garten.

**Câu 3** · `trac_nghiem`
- Đề: Chọn mạo từ đúng: „Ihr habt ___ Wohnung in der Stadt.“
- Lựa chọn: A. einen | B. ein | C. eine | D. einem
- Đáp án: C. eine
- Dịch: Các bạn có một căn hộ trong thành phố.
- Giải thích: `die Wohnung` là giống cái; Akkusativ giống cái không đổi → **eine** Wohnung.

**Câu 4** · `trac_nghiem`
- Đề: Chọn từ phủ định đúng: „Ich habe heute ___ Zeit.“
- Lựa chọn: A. kein | B. keinen | C. keine | D. keiner
- Đáp án: C. keine
- Dịch: Hôm nay tôi không có thời gian.
- Giải thích: `die Zeit` là giống cái → phủ định bằng **keine** Zeit.

**Câu 5** · `trac_nghiem`
- Đề: Chọn mạo từ sở hữu đúng: „Er besucht am Sonntag ___ Opa.“ (sein)
- Lựa chọn: A. seine | B. sein | C. seinen | D. seinem
- Đáp án: C. seinen
- Dịch: Chủ nhật anh ấy thăm ông của mình.
- Giải thích: `der Opa` là giống đực, tân ngữ Akkusativ → thêm `-en` → **seinen** Opa.

**Câu 6** · `trac_nghiem`
- Đề: Chọn mạo từ sở hữu đúng: „Ich suche ___ Handy.“ (mein)
- Lựa chọn: A. meinen | B. meine | C. mein | D. meinem
- Đáp án: C. mein
- Dịch: Tôi tìm điện thoại của tôi.
- Giải thích: `das Handy` là giống trung → Akkusativ không đổi, không đuôi → **mein** Handy.

**Câu 7** · `trac_nghiem`
- Đề: Chọn dạng chia đúng: „Er ___ gut Reis kochen.“
- Lựa chọn: A. kannst | B. können | C. kann | D. könnt
- Đáp án: C. kann
- Dịch: Anh ấy nấu cơm giỏi (biết nấu cơm ngon).
- Giải thích: ngôi `er` của `können` là **kann** (không có đuôi `-t`).

**Câu 8** · `trac_nghiem`
- Đề: Chọn dạng chia đúng: „Ihr ___ heute Abend arbeiten.“
- Lựa chọn: A. muss | B. musst | C. müssen | D. müsst
- Đáp án: D. müsst
- Dịch: Tối nay các bạn phải làm việc.
- Giải thích: ngôi `ihr` của `müssen` là **müsst** (có `ü`); `du` mới là `musst`.

**Câu 9** · `trac_nghiem`
- Đề: Chọn câu đúng.
- Lựa chọn: A. Ich muss um sieben Uhr aufstehen. | B. Ich muss um sieben Uhr steht auf. | C. Ich stehe muss um sieben Uhr auf. | D. Ich muss um sieben Uhr auf stehen.
- Đáp án: A. Ich muss um sieben Uhr aufstehen.
- Dịch: Tôi phải dậy lúc bảy giờ.
- Giải thích: sau modal, động từ tách để **nguyên mẫu, không tách** → **Ich muss um sieben Uhr aufstehen.**

**Câu 10** · `trac_nghiem`
- Đề: Chọn số thứ tự đúng cho ngày 3.: „Mein Geburtstag ist am ___ März.“
- Lựa chọn: A. drei | B. dritte | C. dritten | D. dreiten
- Đáp án: C. dritten
- Dịch: Sinh nhật tôi vào ngày 3 tháng 3.
- Giải thích: `am` + Dativ → đuôi `-en`; số 3 là bất quy tắc `dritte` → am **dritten** März.

**Câu 11** · `trac_nghiem`
- Đề: Chọn số thứ tự đúng cho ngày 7.: „Heute ist der ___ Juni.“
- Lựa chọn: A. siebzehnte | B. siebte | C. sieben | D. siebten
- Đáp án: B. siebte
- Dịch: Hôm nay là ngày 7 tháng 6.
- Giải thích: `Heute ist der …` là Nominativ → đuôi `-e`; số 7 bất quy tắc → **siebte** (còn `siebzehnte` là 17).

**Câu 12** · `trac_nghiem`
- Đề: Chọn số thứ tự đúng cho ngày 17.: „Sein Geburtstag ist am ___ August.“
- Lựa chọn: A. siebzehnten | B. siebten | C. siebzigsten | D. siebzehnsten
- Đáp án: A. siebzehnten
- Dịch: Sinh nhật của anh ấy vào ngày 17 tháng 8.
- Giải thích: 1–19 thêm `-te`, sau `am` thêm `-n` → am **siebzehnten** August (`siebzigsten` là 70.).

**Câu 13** · `trac_nghiem`
- Đề: Chọn cách đọc đúng của giá: 10.000 Euro
- Lựa chọn: A. hunderttausend Euro | B. zehntausend Euro | C. tausendzehn Euro | D. zehnhundert Euro
- Đáp án: B. zehntausend Euro
- Dịch: Mười nghìn euro.
- Giải thích: 10.000 = 10 × 1.000 → **zehntausend** Euro.

**Câu 14** · `trac_nghiem`
- Đề: Chọn cách đọc đúng của số 36.
- Lựa chọn: A. sechsunddreißig | B. dreißigundsechs | C. sechsundsechzig | D. dreiundsechzig
- Đáp án: A. sechsunddreißig
- Dịch: Ba mươi sáu.
- Giải thích: số đơn vị trước, `und`, rồi số chục: 6 + und + 30 → **sechsunddreißig**.

**Câu 15** · `trac_nghiem`
- Đề: Chọn cụm đúng: „Das Foto hängt ___ Tür.“
- Lựa chọn: A. an der | B. an dem | C. auf der | D. in den
- Đáp án: A. an der
- Dịch: Bức ảnh treo trên cửa.
- Giải thích: `die Tür` giống cái, `Wo?` → Dativ `der`; vật treo trên mặt đứng → **an der** Tür.

**Câu 16** · `trac_nghiem`
- Đề: Chọn cụm đúng: „Die Katze liegt ___ Sofa.“
- Lựa chọn: A. auf der | B. auf dem | C. auf den | D. auf das
- Đáp án: B. auf dem
- Dịch: Con mèo nằm trên ghế sofa.
- Giải thích: `das Sofa` giống trung, `Wo?` → Dativ `dem` → **auf dem** Sofa.

#### NHÓM 2: ĐIỀN KHUYẾT (`dien_khuyet` — Câu 17 → 32)

**Câu 17** · `dien_khuyet`
- Đề: Điền mạo từ xác định: „Minh kauft einen Rucksack. Er findet ___ Rucksack sehr schön.“
- Đáp án: den
- Dịch: Minh mua một cái ba lô. Anh ấy thấy cái ba lô rất đẹp.
- Giải thích: danh từ đã biết → mạo từ xác định; `der Rucksack` giống đực, tân ngữ của `finden` → Akkusativ → **den** Rucksack.

**Câu 18** · `dien_khuyet`
- Đề: Điền dạng của `kein-`: „Ich habe heute ___ Hunger.“
- Đáp án: keinen
- Dịch: Hôm nay tôi không đói.
- Giải thích: `der Hunger` giống đực, Akkusativ → **keinen** Hunger.

**Câu 19** · `dien_khuyet`
- Đề: Điền dạng của `kein-`: „Hast du ___ Geschwister?“
- Đáp án: keine
- Dịch: Bạn không có anh chị em à?
- Giải thích: `die Geschwister` là số nhiều → **keine** Geschwister.

**Câu 20** · `dien_khuyet`
- Đề: Điền mạo từ sở hữu (unser): „Wir besuchen am Samstag ___ Onkel.“
- Đáp án: unseren
- Dịch: Thứ Bảy chúng tôi thăm chú của chúng tôi.
- Giải thích: `der Onkel` giống đực, tân ngữ Akkusativ → **unseren** Onkel.

**Câu 21** · `dien_khuyet`
- Đề: Điền mạo từ sở hữu (dein): „Hast du ___ Kuli dabei?“
- Đáp án: deinen
- Dịch: Bạn có mang bút bi của bạn theo không?
- Giải thích: `der Kuli` giống đực, Akkusativ → **deinen** Kuli.

**Câu 22** · `dien_khuyet`
- Đề: Điền mạo từ sở hữu (ihr = của cô ấy): „Lan sucht ___ Tasche.“
- Đáp án: ihre
- Dịch: Lan tìm cái túi của cô ấy.
- Giải thích: `die Tasche` giống cái → thêm `-e` → **ihre** Tasche.

**Câu 23** · `dien_khuyet`
- Đề: Điền dạng chia của `können`: „Du ___ sehr gut Gitarre spielen.“
- Đáp án: kannst
- Dịch: Bạn chơi guitar rất giỏi.
- Giải thích: ngôi `du` của `können` là **kannst**.

**Câu 24** · `dien_khuyet`
- Đề: Điền dạng chia của `müssen`: „Wir ___ am Montag um halb sieben aufstehen.“
- Đáp án: müssen
- Dịch: Thứ Hai chúng tôi phải dậy lúc sáu giờ rưỡi.
- Giải thích: ngôi `wir` của `müssen` là **müssen**; `aufstehen` ở nguyên mẫu cuối câu.

**Câu 25** · `dien_khuyet`
- Đề: Điền dạng chia của `müssen`: „___ ihr am Samstag arbeiten?“
- Đáp án: Müsst
- Dịch: Thứ Bảy các bạn có phải làm việc không?
- Giải thích: ngôi `ihr` của `müssen` là **müsst**; đầu câu hỏi viết hoa → **Müsst** ihr …?

**Câu 26** · `dien_khuyet`
- Đề: Điền số thứ tự (3.): „Heute ist der ___ Dezember.“
- Đáp án: dritte
- Dịch: Hôm nay là ngày 3 tháng 12.
- Giải thích: Nominativ sau `der` → đuôi `-e`; 3 bất quy tắc → der **dritte** Dezember.

**Câu 27** · `dien_khuyet`
- Đề: Điền số thứ tự (21.): „Ich habe am ___ Mai Geburtstag.“
- Đáp án: einundzwanzigsten
- Dịch: Tôi sinh nhật vào ngày 21 tháng 5.
- Giải thích: từ 20 trở lên thêm `-ste`; sau `am` thêm `-n` → am **einundzwanzigsten** Mai.

**Câu 28** · `dien_khuyet`
- Đề: Điền số thứ tự (8.): „Das Konzert ist am ___ Juli.“
- Đáp án: achten
- Dịch: Buổi hòa nhạc diễn ra vào ngày 8 tháng 7.
- Giải thích: 8 bất quy tắc `achte`; sau `am` → am **achten** Juli.

**Câu 29** · `dien_khuyet`
- Đề: Điền mạo từ Dativ: „Das Handy liegt auf ___ Tisch.“
- Đáp án: dem
- Dịch: Điện thoại nằm trên bàn.
- Giải thích: `der Tisch` giống đực, `Wo?` → Dativ → auf **dem** Tisch.

**Câu 30** · `dien_khuyet`
- Đề: Điền mạo từ Dativ: „Der Hund steht vor ___ Tür.“
- Đáp án: der
- Dịch: Con chó đứng trước cửa.
- Giải thích: `die Tür` giống cái, Dativ → vor **der** Tür.

**Câu 31** · `dien_khuyet`
- Đề: Điền mạo từ Dativ: „Die Kinder spielen in ___ Garten.“
- Đáp án: dem
- Dịch: Bọn trẻ chơi trong vườn.
- Giải thích: `der Garten` giống đực, `Wo?` → Dativ → in **dem** Garten (có thể nói *im Garten*).

**Câu 32** · `dien_khuyet`
- Đề: Điền giới từ (an / auf / in): „Die Jacke hängt ___ der Garderobe.“
- Đáp án: an
- Dịch: Áo khoác treo ở chỗ treo áo.
- Giải thích: vật treo sát mặt đứng/giá treo → **an** der Garderobe.

#### NHÓM 3: DỊCH TỪ VIỆT → ĐỨC (`dich_nghia_vd` — Câu 33 → 38)

**Câu 33** · `dich_nghia_vd`
- Đề: Dịch sang tiếng Đức (kèm mạo từ): „tầng trệt“
- Đáp án: das Erdgeschoss / Erdgeschoss
- Dịch: tầng trệt = das Erdgeschoss
- Giải thích: Tầng trệt là **das Erdgeschoss** (số nhiều: `die Erdgeschosse`).

**Câu 34** · `dich_nghia_vd`
- Đề: Dịch sang tiếng Đức (kèm mạo từ): „sinh nhật“
- Đáp án: der Geburtstag / Geburtstag
- Dịch: sinh nhật = der Geburtstag
- Giải thích: Sinh nhật là **der Geburtstag** (số nhiều: `die Geburtstage`).

**Câu 35** · `dich_nghia_vd`
- Đề: Dịch sang tiếng Đức (số thứ tự, dạng sau `der`): „thứ bảy (7.)“
- Đáp án: siebte / die siebte / der siebte
- Dịch: thứ bảy (7.) = siebte
- Giải thích: Số thứ tự 7 là bất quy tắc: **siebte**.

**Câu 36** · `dich_nghia_vd`
- Đề: Dịch sang tiếng Đức (kèm mạo từ): „cái chai“
- Đáp án: die Flasche / Flasche
- Dịch: cái chai = die Flasche
- Giải thích: Cái chai là **die Flasche** (số nhiều: `die Flaschen`).

**Câu 37** · `dich_nghia_vd`
- Đề: Dịch sang tiếng Đức (số đếm): „mười hai“
- Đáp án: zwölf
- Dịch: mười hai = zwölf
- Giải thích: 12 là **zwölf** (có `ö`; `zwölfte` là thứ mười hai).

**Câu 38** · `dich_nghia_vd`
- Đề: Dịch sang tiếng Đức (kèm mạo từ): „tầng (của tòa nhà)“
- Đáp án: die Etage / Etage
- Dịch: tầng (của tòa nhà) = die Etage
- Giải thích: Tầng là **die Etage** (số nhiều: `die Etagen`).

#### NHÓM 4: DỊCH TỪ ĐỨC → VIỆT (`dich_nghia_dv` — Câu 39 → 44)

**Câu 39** · `dich_nghia_dv`
- Đề: Dịch sang tiếng Việt: „links“
- Đáp án: bên trái / trái / phía bên trái
- Dịch: links = bên trái
- Giải thích: `links` nghĩa là **bên trái**; ví dụ *Der Eingang ist links.*

**Câu 40** · `dich_nghia_dv`
- Đề: Dịch sang tiếng Việt: „hinter“
- Đáp án: phía sau / đằng sau / sau
- Dịch: hinter = phía sau
- Giải thích: `hinter` nghĩa là **phía sau**; ví dụ *Der Garten ist hinter dem Haus.*

**Câu 41** · `dich_nghia_dv`
- Đề: Dịch sang tiếng Việt: „geboren“
- Đáp án: sinh ra / được sinh ra
- Dịch: geboren = (được) sinh ra
- Giải thích: `geboren` nghĩa là **được sinh ra**; ví dụ *Ich bin am dritten Mai geboren.*

**Câu 42** · `dich_nghia_dv`
- Đề: Dịch sang tiếng Việt: „kosten“
- Đáp án: có giá / giá / tốn / tốn tiền
- Dịch: kosten = có giá
- Giải thích: `kosten` nghĩa là **có giá**; ví dụ *Das Buch kostet zwanzig Euro.*

**Câu 43** · `dich_nghia_dv`
- Đề: Dịch sang tiếng Việt: „die Garderobe“
- Đáp án: chỗ treo áo khoác / chỗ gửi áo khoác / chỗ treo áo / phòng gửi đồ
- Dịch: die Garderobe = chỗ gửi / treo áo khoác
- Giải thích: `die Garderobe` là **chỗ gửi/treo áo khoác**; ví dụ *Meine Jacke hängt an der Garderobe.*

**Câu 44** · `dich_nghia_dv`
- Đề: Dịch sang tiếng Việt: „neben“
- Đáp án: bên cạnh / cạnh / ở cạnh
- Dịch: neben = bên cạnh
- Giải thích: `neben` nghĩa là **bên cạnh**; ví dụ *Der Becher steht neben dem Glas.*

#### NHÓM 5: NỐI Ô (`noi_o` — Câu 45 → 52, mỗi bài 4 cặp)

**Câu 45** · `noi_o`
- Đề: Nối số với cách đọc. Cột trái: 13 | 40 | 17 | 60. Cột phải: vierzig | dreizehn | sechzig | siebzehn.
- Đáp án: 13 ↔ dreizehn; 40 ↔ vierzig; 17 ↔ siebzehn; 60 ↔ sechzig
- Dịch: mười ba; bốn mươi; mười bảy; sáu mươi.
- Giải thích: 13 = **dreizehn**, 40 = **vierzig**, 17 = **siebzehn** (bỏ `en`), 60 = **sechzig** (bỏ `s`).

**Câu 46** · `noi_o`
- Đề: Nối số thứ tự với cách đọc. Cột trái: 1. | 3. | 7. | 8. Cột phải: achte | erste | siebte | dritte.
- Đáp án: 1. ↔ erste; 3. ↔ dritte; 7. ↔ siebte; 8. ↔ achte
- Dịch: thứ nhất; thứ ba; thứ bảy; thứ tám.
- Giải thích: bốn số bất quy tắc: 1. **erste**, 3. **dritte**, 7. **siebte**, 8. **achte**.

**Câu 47** · `noi_o`
- Đề: Nối chủ sở hữu + danh từ với cụm Akkusativ. Cột trái: ich + der Bruder | du + die Schwester | wir + das Haus | er + die Kinder. Cột phải: seine Kinder | unser Haus | meinen Bruder | deine Schwester.
- Đáp án: ich + der Bruder ↔ meinen Bruder; du + die Schwester ↔ deine Schwester; wir + das Haus ↔ unser Haus; er + die Kinder ↔ seine Kinder
- Dịch: anh trai của tôi; chị/em gái của bạn; ngôi nhà của chúng tôi; những đứa con của anh ấy.
- Giải thích: giống đực Akk thêm `-en` (**meinen** Bruder); giống cái và số nhiều thêm `-e` (**deine** Schwester, **seine** Kinder); giống trung không đuôi (**unser** Haus).

**Câu 48** · `noi_o`
- Đề: Nối ngôi với dạng của `können`. Cột trái: ich | du | wir | ihr. Cột phải: können | kann | könnt | kannst.
- Đáp án: ich ↔ kann; du ↔ kannst; wir ↔ können; ihr ↔ könnt
- Dịch: tôi có thể; bạn có thể; chúng tôi có thể; các bạn có thể.
- Giải thích: ich **kann**, du **kannst**, wir **können**, ihr **könnt**.

**Câu 49** · `noi_o`
- Đề: Nối ngôi với dạng của `müssen`. Cột trái: er | ihr | du | sie (họ). Cột phải: musst | müssen | muss | müsst.
- Đáp án: er ↔ muss; ihr ↔ müsst; du ↔ musst; sie (họ) ↔ müssen
- Dịch: anh ấy phải; các bạn phải; bạn phải; họ phải.
- Giải thích: er **muss**, ihr **müsst**, du **musst**, sie (họ) **müssen**.

**Câu 50** · `noi_o`
- Đề: Nối giới từ với nghĩa. Cột trái: auf | unter | hinter | neben. Cột phải: phía sau | bên cạnh | trên (bề mặt) | dưới.
- Đáp án: auf ↔ trên (bề mặt); unter ↔ dưới; hinter ↔ phía sau; neben ↔ bên cạnh
- Dịch: trên; dưới; phía sau; bên cạnh.
- Giải thích: **auf** = trên, **unter** = dưới, **hinter** = phía sau, **neben** = bên cạnh.

**Câu 51** · `noi_o`
- Đề: Nối giới từ + danh từ với cụm Dativ đúng. Cột trái: in + die Tasche | auf + der Tisch | an + das Fenster | neben + die Kinder. Cột phải: am Fenster | in der Tasche | neben den Kindern | auf dem Tisch.
- Đáp án: in + die Tasche ↔ in der Tasche; auf + der Tisch ↔ auf dem Tisch; an + das Fenster ↔ am Fenster; neben + die Kinder ↔ neben den Kindern
- Dịch: trong cái túi; trên cái bàn; cạnh cửa sổ; bên cạnh bọn trẻ.
- Giải thích: f → **der** (in der Tasche); m → **dem** (auf dem Tisch); n → **dem** = `am` (am Fenster); PL → **den + n** (neben den Kindern).

**Câu 52** · `noi_o`
- Đề: Nối ngày tháng với cách đọc sau `am`. Cột trái: 1. Mai | 3. Oktober | 24. Dezember | 30. Juni. Cột phải: am dreißigsten Juni | am ersten Mai | am vierundzwanzigsten Dezember | am dritten Oktober.
- Đáp án: 1. Mai ↔ am ersten Mai; 3. Oktober ↔ am dritten Oktober; 24. Dezember ↔ am vierundzwanzigsten Dezember; 30. Juni ↔ am dreißigsten Juni
- Dịch: ngày 1 tháng 5; ngày 3 tháng 10; ngày 24 tháng 12; ngày 30 tháng 6.
- Giải thích: `am` + Dativ → `-en`: am **ersten** Mai, am **dritten** Oktober, am **vierundzwanzigsten** Dezember, am **dreißigsten** Juni.

#### NHÓM 6: ĐIỀN 2 CHỖ TRỐNG TẠO CÂU (`dien_tao_cau` — Câu 53 → 62)

**Câu 53** · `dien_tao_cau`
- Đề: Điền 2 từ (ihr = của cô ấy): `Lan besucht [1] Oma, aber sie sieht [2] Opa nicht.`
- Đáp án: [1] ihre; [2] ihren
- Dịch: Lan thăm bà của cô ấy, nhưng cô ấy không gặp ông của mình.
- Giải thích: `die Oma` giống cái → **ihre**; `der Opa` giống đực Akk → **ihren**.

**Câu 54** · `dien_tao_cau`
- Đề: Điền 2 từ: `Herr Weber hat [1] Computer. [2] Computer ist neu.`
- Đáp án: [1] einen; [2] Der
- Dịch: Ông Weber có một cái máy tính. Cái máy tính còn mới.
- Giải thích: lần đầu `einen` Computer (giống đực Akk); nhắc lại làm chủ ngữ (Nominativ) → **Der** Computer.

**Câu 55** · `dien_tao_cau`
- Đề: Điền 2 từ: `Meine Schwester hat [1] Auto, aber sie hat [2] Fahrrad.`
- Đáp án: [1] kein; [2] ein
- Dịch: Chị gái tôi không có ô tô, nhưng chị ấy có một chiếc xe đạp.
- Giải thích: `das Auto` giống trung → phủ định **kein**; `das Fahrrad` giống trung → **ein**.

**Câu 56** · `dien_tao_cau`
- Đề: Điền 2 từ: `[1] du heute Abend arbeiten? Nein, ich [2] nicht arbeiten.`
- Đáp án: [1] Musst; [2] muss
- Dịch: Tối nay bạn phải làm việc à? Không, tôi không phải làm việc.
- Giải thích: `du` → **Musst**; `ich` → **muss**; `arbeiten` ở nguyên mẫu cuối câu.

**Câu 57** · `dien_tao_cau`
- Đề: Điền 2 từ: `Mein Sohn [1] schon lesen, aber meine Töchter [2] noch nicht lesen.`
- Đáp án: [1] kann; [2] können
- Dịch: Con trai tôi đã biết đọc, nhưng các con gái tôi chưa biết đọc.
- Giải thích: `Mein Sohn` = `er` → **kann**; `meine Töchter` = `sie` (họ) → **können**.

**Câu 58** · `dien_tao_cau`
- Đề: Điền 2 từ (ngày 6.2.1995): `Ich bin am [1] Februar [2] geboren.`
- Đáp án: [1] sechsten; [2] neunzehnhundertfünfundneunzig
- Dịch: Tôi sinh ngày 6 tháng 2 năm 1995.
- Giải thích: 6. + `am` → **sechsten**; năm 1995 = **neunzehnhundertfünfundneunzig**.

**Câu 59** · `dien_tao_cau`
- Đề: Điền 2 từ (13. März; 30. April): `Lara hat am [1] März Geburtstag und ihr Bruder am [2] April.`
- Đáp án: [1] dreizehnten; [2] dreißigsten
- Dịch: Lara sinh nhật vào ngày 13 tháng 3 và anh trai cô ấy vào ngày 30 tháng 4.
- Giải thích: 13. → **dreizehnten**; 30. (từ 20 trở lên) → **dreißigsten**.

**Câu 60** · `dien_tao_cau`
- Đề: Điền 2 từ: `Die Katze liegt auf [1] Sofa und der Hund liegt hinter [2] Tür.`
- Đáp án: [1] dem; [2] der
- Dịch: Con mèo nằm trên ghế sofa và con chó nằm sau cánh cửa.
- Giải thích: `das Sofa` n → **dem**; `die Tür` f → **der**.

**Câu 61** · `dien_tao_cau`
- Đề: Điền 2 từ: `Das Büro liegt in [1] ersten Etage links. Der Eingang liegt [2] Erdgeschoss links.`
- Đáp án: [1] der; [2] im
- Dịch: Văn phòng nằm ở tầng một (1.) bên trái. Lối vào nằm ở tầng trệt bên trái.
- Giải thích: `die Etage` f → in **der** ersten Etage; `das Erdgeschoss` n → `in dem` = **im** Erdgeschoss.

**Câu 62** · `dien_tao_cau`
- Đề: Điền 2 từ (viết số bằng chữ): `Das Auto kostet [1] (12.000) Euro, das Fahrrad nur [2] (250) Euro.`
- Đáp án: [1] zwölftausend; [2] zweihundertfünfzig
- Dịch: Chiếc ô tô giá mười hai nghìn euro, chiếc xe đạp chỉ hai trăm năm mươi euro.
- Giải thích: 12.000 = **zwölftausend**; 250 = **zweihundertfünfzig**.

#### NHÓM 7: NGHE `de-DE` VÀ ĐIỀN TỪ (`nghe_dien` — Câu 63 → 72)

**Câu 63** · `nghe_dien`
- Audio: Meine Eltern haben keinen Fernseher.
- Đề: Meine Eltern haben ___ Fernseher.
- Đáp án: keinen
- Dịch: Bố mẹ tôi không có ti vi.
- Giải thích: `der Fernseher` giống đực, Akkusativ → **keinen** Fernseher.

**Câu 64** · `nghe_dien`
- Audio: Ich kann heute leider nicht kommen.
- Đề: Ich ___ heute leider nicht kommen.
- Đáp án: kann
- Dịch: Tiếc là hôm nay tôi không đến được.
- Giải thích: ngôi `ich` của `können` là **kann**.

**Câu 65** · `nghe_dien`
- Audio: Müsst ihr am Sonntag wirklich arbeiten?
- Đề: ___ ihr am Sonntag wirklich arbeiten?
- Đáp án: Müsst
- Dịch: Chủ nhật các bạn thật sự phải làm việc à?
- Giải thích: ngôi `ihr` của `müssen` là **Müsst**.

**Câu 66** · `nghe_dien`
- Audio: Er ist am vierzehnten Februar geboren.
- Đề: Er ist am ___ Februar geboren.
- Đáp án: vierzehnten
- Dịch: Anh ấy sinh ngày 14 tháng 2.
- Giải thích: 14. + `am` → **vierzehnten**.

**Câu 67** · `nghe_dien`
- Audio: Meine Großeltern wohnen in der fünften Etage.
- Đề: Meine Großeltern wohnen in der ___ Etage.
- Đáp án: fünften
- Dịch: Ông bà tôi sống ở tầng năm (5.).
- Giải thích: `die Etage` f Dativ → số thứ tự thêm `-en`: **fünften** (5. = fünfte).

**Câu 68** · `nghe_dien`
- Audio: Der Ausgang ist im Erdgeschoss rechts.
- Đề: Der Ausgang ist ___ Erdgeschoss rechts.
- Đáp án: im / in dem
- Dịch: Lối ra ở tầng trệt bên phải.
- Giải thích: `das Erdgeschoss` giống trung, Dativ → `in dem` = **im** Erdgeschoss.

**Câu 69** · `nghe_dien`
- Audio: Die Flasche steht neben dem Computer.
- Đề: Die Flasche steht neben ___ Computer.
- Đáp án: dem
- Dịch: Cái chai đứng cạnh cái máy tính.
- Giải thích: `der Computer` giống đực, Dativ → neben **dem** Computer.

**Câu 70** · `nghe_dien`
- Audio: Der Rucksack kostet vierzig Euro.
- Đề: Der Rucksack kostet ___ Euro.
- Đáp án: vierzig
- Dịch: Chiếc ba lô giá bốn mươi euro.
- Giải thích: 40 = **vierzig**.

**Câu 71** · `nghe_dien`
- Audio: Meine Tochter ist zweitausendzwölf geboren.
- Đề: Meine Tochter ist ___ geboren.
- Đáp án: zweitausendzwölf / zweitausend zwölf
- Dịch: Con gái tôi sinh năm 2012.
- Giải thích: năm 2012 đọc **zweitausendzwölf**.

**Câu 72** · `nghe_dien`
- Audio: Ich rufe meinen Chef am Montag an.
- Đề: Ich rufe ___ Chef am Montag an.
- Đáp án: meinen
- Dịch: Thứ Hai tôi gọi điện cho sếp của tôi.
- Giải thích: `der Chef` giống đực, tân ngữ Akkusativ → **meinen** Chef.

#### NHÓM 8: DỊCH CÂU VIỆT → ĐỨC (`dich_cau_vd` — Câu 73 → 80)

**Câu 73** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „Cô ấy không có ô tô.“
- Đáp án: Sie hat kein Auto.
- Dịch: Cô ấy không có ô tô.
- Giải thích: `das Auto` giống trung → phủ định **kein** → **Sie hat kein Auto.**

**Câu 74** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „Chúng tôi cần một cái tủ.“
- Đáp án: Wir brauchen einen Schrank.
- Dịch: Chúng tôi cần một cái tủ.
- Giải thích: `der Schrank` giống đực, tân ngữ Akk → **einen** → **Wir brauchen einen Schrank.**

**Câu 75** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức (dùng `du`): „Bạn nói được ba ngôn ngữ không?“
- Đáp án: Kannst du drei Sprachen sprechen?
- Dịch: Bạn nói được ba ngôn ngữ không?
- Giải thích: câu hỏi Ja/Nein: modal đứng đầu, `du` → **Kannst du** drei Sprachen **sprechen**?

**Câu 76** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức (dùng `ihr`): „Các bạn có phải dậy sớm không?“
- Đáp án: Müsst ihr früh aufstehen?
- Dịch: Các bạn có phải dậy sớm không?
- Giải thích: `ihr` → **Müsst**; `aufstehen` nguyên mẫu cuối câu → **Müsst ihr früh aufstehen?**

**Câu 77** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „Tôi sinh ngày 18 tháng 9.“
- Đáp án: Ich bin am achtzehnten September geboren. / Ich bin am 18. September geboren.
- Dịch: Tôi sinh ngày 18 tháng 9.
- Giải thích: `am` + số thứ tự `-en`: 18. = **achtzehnten** → **Ich bin am achtzehnten September geboren.**

**Câu 78** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „Sinh nhật của anh ấy là ngày 22 tháng 11.“
- Đáp án: Sein Geburtstag ist am zweiundzwanzigsten November. / Sein Geburtstag ist am 22. November.
- Dịch: Sinh nhật của anh ấy là ngày 22 tháng 11.
- Giải thích: `der Geburtstag` giống đực, chủ ngữ → `Sein`; 22. + `am` → **zweiundzwanzigsten** → **Sein Geburtstag ist am zweiundzwanzigsten November.**

**Câu 79** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „Bưu điện nằm ở tầng bốn (4.) bên trái.“
- Đáp án: Die Post liegt in der vierten Etage links.
- Dịch: Bưu điện nằm ở tầng bốn (4.) bên trái.
- Giải thích: `die Etage` f Dativ + `-en` → **Die Post liegt in der vierten Etage links.**

**Câu 80** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „Quyển sách nằm dưới cái ghế.“
- Đáp án: Das Buch liegt unter dem Stuhl.
- Dịch: Quyển sách nằm dưới cái ghế.
- Giải thích: sách nằm ngang → `liegen`; `der Stuhl` m Dativ → **Das Buch liegt unter dem Stuhl.**

#### NHÓM 9: DỊCH CÂU ĐỨC → VIỆT (`dich_cau_dv` — Câu 81 → 88)

**Câu 81** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Meine Tochter kann noch nicht lesen.“
- Đáp án: Con gái tôi chưa biết đọc. / Con gái tôi vẫn chưa đọc được.
- Dịch: Con gái tôi chưa biết đọc.
- Giải thích: `kann noch nicht lesen` = chưa biết/chưa thể đọc; **Meine Tochter** = con gái tôi.

**Câu 82** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Ihr müsst heute nicht arbeiten.“
- Đáp án: Hôm nay các bạn không phải làm việc. / Hôm nay các bạn không cần làm việc.
- Dịch: Hôm nay các bạn không phải làm việc.
- Giải thích: `nicht müssen` = **không phải / không cần**; **Ihr müsst nicht arbeiten.**

**Câu 83** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Die Katze liegt unter dem Tisch.“
- Đáp án: Con mèo nằm dưới cái bàn. / Con mèo nằm dưới bàn.
- Dịch: Con mèo nằm dưới cái bàn.
- Giải thích: `liegt unter dem Tisch` = **nằm dưới cái bàn**.

**Câu 84** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Mein Onkel hat einen Hund und eine Katze.“
- Đáp án: Chú tôi có một con chó và một con mèo. / Bác tôi có một con chó và một con mèo. / Cậu tôi có một con chó và một con mèo.
- Dịch: Chú tôi có một con chó và một con mèo.
- Giải thích: **einen Hund** (`der Hund`, Akk) và **eine Katze** (`die Katze`); `Onkel` = chú/bác/cậu.

**Câu 85** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Der Kurs fängt am fünften Januar an.“
- Đáp án: Khóa học bắt đầu vào ngày 5 tháng 1. / Khóa học bắt đầu ngày 5 tháng 1.
- Dịch: Khóa học bắt đầu vào ngày 5 tháng 1.
- Giải thích: **am fünften Januar** = ngày 5 tháng 1; `fängt … an` = bắt đầu.

**Câu 86** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Der Tisch steht vor dem Fenster.“
- Đáp án: Cái bàn đứng trước cửa sổ. / Cái bàn đặt trước cửa sổ.
- Dịch: Cái bàn đứng trước cửa sổ.
- Giải thích: **vor dem Fenster** = trước cửa sổ.

**Câu 87** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Meine Großmutter ist neunundachtzig Jahre alt.“
- Đáp án: Bà tôi 89 tuổi. / Bà của tôi 89 tuổi. / Bà tôi tám mươi chín tuổi.
- Dịch: Bà tôi 89 tuổi.
- Giải thích: **neunundachtzig** = 89 (9 + und + 80); `Großmutter` = bà.

**Câu 88** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Der Lesesaal liegt in der zweiten Etage rechts, und die Bibliothek ist links.“
- Đáp án: Phòng đọc nằm ở tầng hai (2.) bên phải, còn thư viện ở bên trái. / Phòng đọc nằm ở tầng hai bên phải, và thư viện ở bên trái.
- Dịch: Phòng đọc nằm ở tầng hai (2.) bên phải, còn thư viện ở bên trái.
- Giải thích: **in der zweiten Etage rechts** = tầng hai (2.) bên phải; **links** = bên trái.

#### NHÓM 10: SẮP XẾP TỪ THÀNH CÂU (`sap_xep_cau` — Câu 89 → 98)

**Câu 89** · `sap_xep_cau`
- Đề: Sắp xếp: [kauft | Mein Onkel | einen Rucksack | heute]
- Đáp án: Mein Onkel kauft heute einen Rucksack. / Heute kauft mein Onkel einen Rucksack.
- Dịch: Hôm nay chú tôi mua một cái ba lô.
- Giải thích: động từ chia ở **vị trí 2**: **Mein Onkel kauft heute einen Rucksack.** (hoặc trạng ngữ `Heute` đứng đầu thì `kauft` vẫn ở vị trí 2).

**Câu 90** · `sap_xep_cau`
- Đề: Sắp xếp: [kann | Meine Tochter | nicht | kochen]
- Đáp án: Meine Tochter kann nicht kochen.
- Dịch: Con gái tôi không biết nấu ăn.
- Giải thích: modal ở vị trí 2, `nicht` trước nguyên mẫu cuối câu: **Meine Tochter kann nicht kochen.**

**Câu 91** · `sap_xep_cau`
- Đề: Sắp xếp: [muss | Ich | um sechs Uhr | aufstehen]
- Đáp án: Ich muss um sechs Uhr aufstehen. / Um sechs Uhr muss ich aufstehen.
- Dịch: Tôi phải dậy lúc sáu giờ.
- Giải thích: `muss` ở vị trí 2, `aufstehen` nguyên mẫu cuối câu: **Ich muss um sechs Uhr aufstehen.**

**Câu 92** · `sap_xep_cau`
- Đề: Sắp xếp: [Musst | du | am Samstag | arbeiten | ?]
- Đáp án: Musst du am Samstag arbeiten?
- Dịch: Thứ Bảy bạn có phải làm việc không?
- Giải thích: câu hỏi Ja/Nein: modal đứng đầu → **Musst du am Samstag arbeiten?**

**Câu 93** · `sap_xep_cau`
- Đề: Sắp xếp: [können | Wir | drei Sprachen | sprechen]
- Đáp án: Wir können drei Sprachen sprechen.
- Dịch: Chúng tôi nói được ba ngôn ngữ.
- Giải thích: **Wir können drei Sprachen sprechen.** — `können` vị trí 2, `sprechen` cuối câu.

**Câu 94** · `sap_xep_cau`
- Đề: Sắp xếp: [bin | Ich | am zwölften April | geboren]
- Đáp án: Ich bin am zwölften April geboren.
- Dịch: Tôi sinh ngày 12 tháng 4.
- Giải thích: `geboren` ở cuối câu: **Ich bin am zwölften April geboren.**

**Câu 95** · `sap_xep_cau`
- Đề: Sắp xếp: [liegt | Die Bibliothek | in der zweiten Etage | links]
- Đáp án: Die Bibliothek liegt in der zweiten Etage links.
- Dịch: Thư viện nằm ở tầng hai (2.) bên trái.
- Giải thích: **Die Bibliothek liegt in der zweiten Etage links.** — `links` đứng cuối câu.

**Câu 96** · `sap_xep_cau`
- Đề: Sắp xếp: [steht | Das Glas | auf | dem Fensterbrett]
- Đáp án: Das Glas steht auf dem Fensterbrett.
- Dịch: Cái ly đứng trên bệ cửa sổ.
- Giải thích: `das Fensterbrett` n, Dativ → **auf dem** Fensterbrett: **Das Glas steht auf dem Fensterbrett.**

**Câu 97** · `sap_xep_cau`
- Đề: Sắp xếp: [hat | Er | keinen | Computer]
- Đáp án: Er hat keinen Computer.
- Dịch: Anh ấy không có máy tính.
- Giải thích: `der Computer` m Akk → **keinen**: **Er hat keinen Computer.**

**Câu 98** · `sap_xep_cau`
- Đề: Sắp xếp: [ist | Wo | die Toilette | ?]
- Đáp án: Wo ist die Toilette?
- Dịch: Nhà vệ sinh ở đâu?
- Giải thích: câu hỏi W: từ hỏi + động từ ở vị trí 2: **Wo ist die Toilette?**

#### NHÓM 11: PHÂN LOẠI `der / die / das` (`phan_loai_giong` — Câu 99 → 102)

**Câu 99** · `phan_loai_giong`
- Đề: Xếp 4 danh từ vào đúng mạo từ: Eingang | Etage | Büro | Ausgang
- Đáp án: Eingang = der; Etage = die; Büro = das; Ausgang = der
- Dịch: lối vào; tầng; văn phòng; lối ra.
- Giải thích: **der Eingang**, **die Etage** (đuôi `-e` thường giống cái), **das Büro**, **der Ausgang**.

**Câu 100** · `phan_loai_giong`
- Đề: Xếp 4 danh từ vào đúng mạo từ: Bibliothek | Lesesaal | Garderobe | Café
- Đáp án: Bibliothek = die; Lesesaal = der; Garderobe = die; Café = das
- Dịch: thư viện; phòng đọc; chỗ treo áo; quán cà phê.
- Giải thích: **die Bibliothek**, **der Lesesaal**, **die Garderobe**, **das Café**.

**Câu 101** · `phan_loai_giong`
- Đề: Xếp 4 danh từ vào đúng mạo từ: Fernseher | Wand | Fenster | Boden
- Đáp án: Fernseher = der; Wand = die; Fenster = das; Boden = der
- Dịch: ti vi; bức tường; cửa sổ; sàn nhà.
- Giải thích: **der Fernseher**, **die Wand**, **das Fenster**, **der Boden**.

**Câu 102** · `phan_loai_giong`
- Đề: Xếp 4 danh từ vào đúng mạo từ: Flasche | Wein | Glas | Becher
- Đáp án: Flasche = die; Wein = der; Glas = das; Becher = der
- Dịch: cái chai; rượu vang; cái ly; cái cốc.
- Giải thích: **die Flasche**, **der Wein**, **das Glas**, **der Becher**.

#### NHÓM 12: TÌM LỖI VÀ SỬA CÂU (`tim_loi_sai` — Câu 103 → 112)

**Câu 103** · `tim_loi_sai`
- Đề: Câu sai: „Ich habe ein Bruder.“ Hãy sửa lại.
- Đáp án: Ich habe einen Bruder.
- Dịch: Tôi có một người anh/em trai.
- Giải thích: Lỗi **mạo từ Akkusativ**: `der Bruder` giống đực → **einen** Bruder. Câu đúng: **Ich habe einen Bruder.**

**Câu 104** · `tim_loi_sai`
- Đề: Câu sai: „Sie besucht ihre Opa.“ Hãy sửa lại.
- Đáp án: Sie besucht ihren Opa.
- Dịch: Cô ấy thăm ông của mình.
- Giải thích: Lỗi **đuôi sở hữu Akk**: `der Opa` giống đực → **ihren** Opa. Câu đúng: **Sie besucht ihren Opa.**

**Câu 105** · `tim_loi_sai`
- Đề: Câu sai: „Ich kannst gut kochen.“ Hãy sửa lại.
- Đáp án: Ich kann gut kochen.
- Dịch: Tôi nấu ăn giỏi.
- Giải thích: Lỗi **chia động từ**: ngôi `ich` → **kann** (`kannst` là của `du`). Câu đúng: **Ich kann gut kochen.**

**Câu 106** · `tim_loi_sai`
- Đề: Câu sai: „Wir müssen um sieben Uhr steht auf.“ Hãy sửa lại.
- Đáp án: Wir müssen um sieben Uhr aufstehen.
- Dịch: Chúng tôi phải dậy lúc bảy giờ.
- Giải thích: Lỗi **động từ chính sau modal**: phải ở nguyên mẫu, không tách → **aufstehen**. Câu đúng: **Wir müssen um sieben Uhr aufstehen.**

**Câu 107** · `tim_loi_sai`
- Đề: Câu sai: „Er kann sprechen drei Sprachen.“ Hãy sửa lại.
- Đáp án: Er kann drei Sprachen sprechen.
- Dịch: Anh ấy nói được ba ngôn ngữ.
- Giải thích: Lỗi **vị trí nguyên mẫu**: phải ở **cuối câu**. Câu đúng: **Er kann drei Sprachen sprechen.**

**Câu 108** · `tim_loi_sai`
- Đề: Câu sai: „Meine Schwester ist am zwanzigste Juni geboren.“ Hãy sửa lại.
- Đáp án: Meine Schwester ist am zwanzigsten Juni geboren.
- Dịch: Chị/em gái tôi sinh ngày 20 tháng 6.
- Giải thích: Lỗi **đuôi số thứ tự**: sau `am` (Dativ) phải thêm `-n` → **zwanzigsten**. Câu đúng: **Meine Schwester ist am zwanzigsten Juni geboren.**

**Câu 109** · `tim_loi_sai`
- Đề: Câu sai: „Das Büro liegt in die erste Etage links.“ Hãy sửa lại.
- Đáp án: Das Büro liegt in der ersten Etage links.
- Dịch: Văn phòng nằm ở tầng một (1.) bên trái.
- Giải thích: Lỗi **Dativ chỉ vị trí**: `Wo?` + `die Etage` → **in der ersten Etage**. Câu đúng: **Das Büro liegt in der ersten Etage links.**

**Câu 110** · `tim_loi_sai`
- Đề: Câu sai: „Das Foto hängt auf der Wand.“ Hãy sửa lại.
- Đáp án: Das Foto hängt an der Wand.
- Dịch: Bức ảnh treo trên tường.
- Giải thích: Lỗi **chọn giới từ**: mặt tường thẳng đứng → **an**, không phải `auf`. Câu đúng: **Das Foto hängt an der Wand.**

**Câu 111** · `tim_loi_sai`
- Đề: Câu sai: „Die Flasche steht auf der Tisch.“ Hãy sửa lại.
- Đáp án: Die Flasche steht auf dem Tisch.
- Dịch: Cái chai đứng trên bàn.
- Giải thích: Lỗi **mạo từ Dativ**: `der Tisch` giống đực → **dem**. Câu đúng: **Die Flasche steht auf dem Tisch.**

**Câu 112** · `tim_loi_sai`
- Đề: Câu sai: „Mein Sohn ist siebenzehn Jahre alt.“ Hãy sửa lại.
- Đáp án: Mein Sohn ist siebzehn Jahre alt.
- Dịch: Con trai tôi mười bảy tuổi.
- Giải thích: Lỗi **chính tả số đếm**: 17 = **siebzehn** (bỏ `en`). Câu đúng: **Mein Sohn ist siebzehn Jahre alt.**

#### NHÓM 13: ĐỌC HIỂU ĐÚNG / SAI (`dung_sai` — Câu 113 → 118) — 2 đoạn văn (Học phần 7.1 và 7.2), hiển thị đoạn văn kèm 🔊 và dịch

**Câu 113** · `dung_sai`
- Đoạn văn: T1 *„Steckbrief: Lena“* (Học phần 7.1)
- Đề: Mệnh đề: „Lena ist am neunten Oktober geboren.“
- Đáp án: Richtig
- Dịch: Lena sinh ngày 9 tháng 10.
- Giải thích: **Richtig** — đoạn văn nói *Lena ist am neunten Oktober zweitausendfünf geboren.*

**Câu 114** · `dung_sai`
- Đoạn văn: T1 *„Steckbrief: Lena“*
- Đề: Mệnh đề: „Lena hat eine Katze.“
- Đáp án: Falsch
- Dịch: Lena có một con mèo.
- Giải thích: **Falsch** — Lena có **einen Hund** và **keine Katze**.

**Câu 115** · `dung_sai`
- Đoạn văn: T1 *„Steckbrief: Lena“*
- Đề: Mệnh đề: „Lena kann drei Sprachen sprechen.“
- Đáp án: Falsch
- Dịch: Lena nói được ba ngôn ngữ.
- Giải thích: **Falsch** — Lena nói được **zwei Sprachen** (Deutsch und Englisch), không phải ba.

**Câu 116** · `dung_sai`
- Đoạn văn: T2 *„Das Gebäude“* (Học phần 7.2)
- Đề: Mệnh đề: „Der Ausgang ist im Erdgeschoss rechts.“
- Đáp án: Richtig
- Dịch: Lối ra ở tầng trệt bên phải.
- Giải thích: **Richtig** — *Im Erdgeschoss ist der Eingang links und der Ausgang rechts.*

**Câu 117** · `dung_sai`
- Đoạn văn: T2 *„Das Gebäude“*
- Đề: Mệnh đề: „Die Toilette liegt in der zweiten Etage.“
- Đáp án: Falsch
- Dịch: Nhà vệ sinh nằm ở tầng hai (2.).
- Giải thích: **Falsch** — nhà vệ sinh ở **der ersten Etage** rechts, không phải tầng hai.

**Câu 118** · `dung_sai`
- Đoạn văn: T2 *„Das Gebäude“*
- Đề: Mệnh đề: „Der Lesesaal liegt in der zweiten Etage rechts.“
- Đáp án: Richtig
- Dịch: Phòng đọc nằm ở tầng hai (2.) bên phải.
- Giải thích: **Richtig** — *Die Bibliothek liegt in der zweiten Etage links und der Lesesaal liegt rechts.*

#### NHÓM 14: SẮP XẾP HỘI THOẠI (`hoi_thoai_sap_xep` — Câu 119 → 122)

**Câu 119** · `hoi_thoai_sap_xep`
- Đề: Sắp xếp các lượt lời thành hội thoại đúng (web xáo trộn khi hiển thị). Tình huống: hỏi ngày sinh nhật.
- Thứ tự đúng:
  1. A: „Wann hast du Geburtstag?“ — Khi nào bạn sinh nhật?
  2. B: „Am dritten Mai. Und du?“ — Ngày 3 tháng 5. Còn bạn?
  3. A: „Ich habe am einunddreißigsten Mai Geburtstag.“ — Mình sinh nhật vào ngày 31 tháng 5.
  4. B: „Dann feiern wir im Mai zweimal!“ — Vậy chúng ta mừng hai lần trong tháng Năm!
- Đáp án: 1 → 2 → 3 → 4
- Dịch: (dịch từng lượt như trên)
- Giải thích: Hỏi (**Wann hast du Geburtstag?**) → trả lời (**am dritten Mai**) → hỏi lại và trả lời (**am einunddreißigsten Mai**) → nhận xét. Thứ tự 1 → 2 → 3 → 4.

**Câu 120** · `hoi_thoai_sap_xep`
- Đề: Sắp xếp các lượt lời thành hội thoại đúng. Tình huống: hỏi đường trong tòa nhà.
- Thứ tự đúng:
  1. A: „Entschuldigung, wo ist die Bibliothek?“ — Xin lỗi, thư viện ở đâu ạ?
  2. B: „Sie liegt in der zweiten Etage.“ — Nó nằm ở tầng hai (2.).
  3. A: „Links oder rechts?“ — Bên trái hay bên phải?
  4. B: „Links. Der Lesesaal ist rechts.“ — Bên trái. Phòng đọc ở bên phải.
  5. A: „Vielen Dank!“ — Cảm ơn nhiều!
  6. B: „Gern geschehen.“ — Không có gì.
- Đáp án: 1 → 2 → 3 → 4 → 5 → 6
- Dịch: (dịch từng lượt như trên)
- Giải thích: Hỏi vị trí → trả lời tầng → hỏi trái/phải → trả lời → cảm ơn → đáp lại. Thứ tự 1 → 2 → 3 → 4 → 5 → 6.

**Câu 121** · `hoi_thoai_sap_xep`
- Đề: Sắp xếp các lượt lời thành hội thoại đúng. Tình huống: phỏng vấn xin việc.
- Thứ tự đúng:
  1. Chef: „Können Sie gut Deutsch sprechen?“ — Bà có nói tiếng Đức giỏi không?
  2. Frau Kim: „Ja, ich kann auch Englisch sprechen.“ — Có, tôi còn nói được cả tiếng Anh.
  3. Chef: „Sehr gut. Sie müssen am Telefon immer freundlich sein.“ — Rất tốt. Bà phải luôn thân thiện khi nghe điện thoại.
  4. Frau Kim: „Kein Problem. Muss ich am Samstag arbeiten?“ — Không vấn đề gì. Tôi có phải làm việc vào thứ Bảy không?
  5. Chef: „Nein, am Samstag müssen Sie nicht arbeiten.“ — Không, thứ Bảy bà không phải làm việc.
- Đáp án: 1 → 2 → 3 → 4 → 5
- Dịch: (dịch từng lượt như trên)
- Giải thích: Hỏi khả năng (**Können Sie …?**) → trả lời (**ich kann**) → yêu cầu (**Sie müssen**) → hỏi lại (**Muss ich …?**) → trả lời (**müssen Sie nicht**). Thứ tự 1 → 2 → 3 → 4 → 5.

**Câu 122** · `hoi_thoai_sap_xep`
- Đề: Sắp xếp các lượt lời thành hội thoại đúng. Tình huống: tìm điện thoại.
- Thứ tự đúng:
  1. Mai: „Wo ist mein Handy?“ — Điện thoại của mình đâu rồi?
  2. Tom: „Es liegt auf dem Tisch.“ — Nó nằm trên bàn.
  3. Mai: „Nein, da liegt nur eine Zeitung.“ — Không, ở đó chỉ có một tờ báo.
  4. Tom: „Dann liegt es vielleicht unter dem Sofa.“ — Vậy có lẽ nó nằm dưới ghế sofa.
  5. Mai: „Da ist es! Danke!“ — Đây rồi! Cảm ơn!
- Đáp án: 1 → 2 → 3 → 4 → 5
- Dịch: (dịch từng lượt như trên)
- Giải thích: Hỏi vị trí (**Wo ist …?**) → đoán (**auf dem Tisch**) → phủ nhận → đoán tiếp (**unter dem Sofa**) → tìm thấy. Thứ tự 1 → 2 → 3 → 4 → 5.

#### NHÓM 15: 🆕 PHÂN LOẠI NOMINATIV / AKKUSATIV / DATIV (`phan_loai_cach` — Câu 123 → 128)

**Câu 123** · `phan_loai_cach`
- Đề: a) „**Der Hund** liegt unter dem Tisch.“ · b) „Der Hund liegt unter **dem Tisch**.“ · c) „Wir kaufen **einen Hund**.“ · d) „**Meine Mutter** kocht Reis.“
- Đáp án: a) Nominativ; b) Dativ; c) Akkusativ; d) Nominativ
- Dịch: a) Con chó nằm dưới cái bàn. b) (như a) c) Chúng tôi mua một con chó. d) Mẹ tôi nấu cơm.
- Giải thích: a) `Wer liegt?` → Der Hund = **Nominativ**. b) `unter` + `Wo?` → dem Tisch = **Dativ**. c) `Was kaufen wir?` → einen Hund = **Akkusativ**. d) `Wer kocht?` → Meine Mutter = **Nominativ**.

**Câu 124** · `phan_loai_cach`
- Đề: a) „Ich suche **meinen Kuli**.“ · b) „Mein Kuli liegt auf **dem Boden**.“ · c) „**Mein Kuli** ist neu.“ · d) „Sie hat **keine Zeit**.“
- Đáp án: a) Akkusativ; b) Dativ; c) Nominativ; d) Akkusativ
- Dịch: a) Tôi tìm bút bi của tôi. b) Bút bi của tôi nằm trên sàn. c) Bút bi của tôi còn mới. d) Cô ấy không có thời gian.
- Giải thích: a) `Was suche ich?` → meinen Kuli = **Akkusativ**. b) `auf` + `Wo?` → dem Boden = **Dativ**. c) `Was ist neu?` → Mein Kuli = **Nominativ**. d) `Was hat sie?` → keine Zeit = **Akkusativ**.

**Câu 125** · `phan_loai_cach`
- Đề: a) „**Die Lehrerin** spricht drei Sprachen.“ · b) „Die Lehrerin spricht **drei Sprachen**.“ · c) „Die Lehrerin wohnt in **der ersten Etage**.“ · d) „**Ihr Mann** kocht gern.“
- Đáp án: a) Nominativ; b) Akkusativ; c) Dativ; d) Nominativ
- Dịch: a) Cô giáo nói ba ngôn ngữ. b) (như a) c) Cô giáo sống ở tầng một (1.). d) Chồng cô ấy thích nấu ăn.
- Giải thích: a) `Wer spricht?` → Die Lehrerin = **Nominativ**. b) `Was spricht sie?` → drei Sprachen = **Akkusativ**. c) `in` + `Wo?` → der ersten Etage = **Dativ**. d) `Wer kocht?` → Ihr Mann = **Nominativ**.

**Câu 126** · `phan_loai_cach`
- Đề: a) „Der Becher steht auf **dem Tisch**.“ · b) „Du brauchst **einen Becher**.“ · c) „**Der Becher** ist neu.“ · d) „Das Bild hängt an **der Wand**.“
- Đáp án: a) Dativ; b) Akkusativ; c) Nominativ; d) Dativ
- Dịch: a) Cái cốc đứng trên bàn. b) Bạn cần một cái cốc. c) Cái cốc còn mới. d) Bức tranh treo trên tường.
- Giải thích: a) `auf` + `Wo?` → dem Tisch = **Dativ**. b) `Was brauchst du?` → einen Becher = **Akkusativ**. c) `Was ist neu?` → Der Becher = **Nominativ**. d) `an` + `Wo?` → der Wand = **Dativ**.

**Câu 127** · `phan_loai_cach`
- Đề: a) „**Wir** haben ein Haus.“ · b) „Wir haben **ein Haus**.“ · c) „Das Haus hat **keinen Garten**.“ · d) „Das Haus steht neben **dem Café**.“
- Đáp án: a) Nominativ; b) Akkusativ; c) Akkusativ; d) Dativ
- Dịch: a) Chúng tôi có một ngôi nhà. b) (như a) c) Ngôi nhà không có vườn. d) Ngôi nhà đứng cạnh quán cà phê.
- Giải thích: a) `Wer hat?` → Wir = **Nominativ**. b) `Was haben wir?` → ein Haus = **Akkusativ**. c) `Was hat das Haus?` → keinen Garten = **Akkusativ**. d) `neben` + `Wo?` → dem Café = **Dativ**.

**Câu 128** · `phan_loai_cach`
- Đề: a) „**Ihr** müsst früh aufstehen.“ · b) „Die Kinder essen **den Kuchen**.“ · c) „**Der Kuchen** liegt in der Küche.“ · d) „Der Kuchen liegt in **der Küche**.“
- Đáp án: a) Nominativ; b) Akkusativ; c) Nominativ; d) Dativ
- Dịch: a) Các bạn phải dậy sớm. b) Bọn trẻ ăn cái bánh. c) Cái bánh nằm trong bếp. d) (như c)
- Giải thích: a) `Wer muss?` → Ihr = **Nominativ**. b) `Was essen die Kinder?` → den Kuchen = **Akkusativ**. c) `Was liegt in der Küche?` → Der Kuchen = **Nominativ**. d) `in` + `Wo?` → der Küche = **Dativ**.

#### NHÓM 16: 🆕 VIẾT SỐ BẰNG CHỮ (`viet_so_bang_chu` — Câu 129 → 136)

**Câu 129** · `viet_so_bang_chu`
- Đề: Viết bằng chữ: **14**
- Đáp án: vierzehn
- Dịch: mười bốn
- Giải thích: 14 = 4 + 10 → **vierzehn**.

**Câu 130** · `viet_so_bang_chu`
- Đề: Viết bằng chữ: **26**
- Đáp án: sechsundzwanzig
- Dịch: hai mươi sáu
- Giải thích: đơn vị trước: 6 + und + 20 → **sechsundzwanzig** (trong số ghép `sechs` giữ nguyên, chỉ `sechzehn`/`sechzig` mới bỏ `s`).

**Câu 131** · `viet_so_bang_chu`
- Đề: Viết bằng chữ: **53**
- Đáp án: dreiundfünfzig
- Dịch: năm mươi ba
- Giải thích: 3 + und + 50 → **dreiundfünfzig**.

**Câu 132** · `viet_so_bang_chu`
- Đề: Viết bằng chữ: **87**
- Đáp án: siebenundachtzig
- Dịch: tám mươi bảy
- Giải thích: 7 + und + 80 → **siebenundachtzig** (ở số ghép `sieben` giữ đủ `en`).

**Câu 133** · `viet_so_bang_chu`
- Đề: Viết bằng chữ: **101**
- Đáp án: hunderteins / einhunderteins
- Dịch: một trăm linh một
- Giải thích: 100 + 1; số `1` ở cuối là `eins` → **hunderteins** (hoặc *einhunderteins*).

**Câu 134** · `viet_so_bang_chu`
- Đề: Viết bằng chữ (giá tiền): **1.250 Euro**
- Đáp án: eintausendzweihundertfünfzig Euro / tausendzweihundertfünfzig Euro / zwölfhundertfünfzig Euro / eintausendzweihundertfünfzig / tausendzweihundertfünfzig / zwölfhundertfünfzig
- Dịch: một nghìn hai trăm năm mươi euro
- Giải thích: 1.000 + 250 → **eintausendzweihundertfünfzig** Euro (giá tiền cũng đọc *zwölfhundertfünfzig*).

**Câu 135** · `viet_so_bang_chu`
- Đề: Viết bằng chữ (giá tiền): **45.000 Euro**
- Đáp án: fünfundvierzigtausend Euro / fünfundvierzigtausend
- Dịch: bốn mươi lăm nghìn euro
- Giải thích: 45 + tausend → **fünfundvierzigtausend** Euro.

**Câu 136** · `viet_so_bang_chu`
- Đề: Viết bằng chữ (giá tiền): **2,50 €**
- Đáp án: zwei Euro fünfzig
- Dịch: hai euro năm mươi (xu)
- Giải thích: phần euro + `Euro` + phần xu (đọc như số thường) → **zwei Euro fünfzig**.

#### NHÓM 17: 🆕 VIẾT NGÀY THÁNG NĂM SINH BẰNG CHỮ (`viet_ngay_thang` — Câu 137 → 144)

> Với 7 câu đầu, người học gõ **phần sau `am`** (số thứ tự có `-en` + tháng + năm). Câu 143 là dạng Nominativ sau `Heute ist der`. **Tháng có thể gõ bằng tên (Mai) hoặc bằng số thứ tự (Fünften).**

**Câu 137** · `viet_ngay_thang`
- Đề: Viết phần sau `am`: „Ich bin am **3.5.1985** geboren.“
- Đáp án: dritten Mai neunzehnhundertfünfundachtzig / dritten Fünften neunzehnhundertfünfundachtzig
- Dịch: Tôi sinh ngày 3 tháng 5 năm 1985.
- Giải thích: 3. → **dritten**; tháng 5 = Mai (hoặc Fünften); năm 1985 = **neunzehnhundertfünfundachtzig**. → Đáp án đầy đủ: **dritten Mai neunzehnhundertfünfundachtzig**.

**Câu 138** · `viet_ngay_thang`
- Đề: Viết phần sau `am`: „Meine Tochter ist am **21.6.2003** geboren.“
- Đáp án: einundzwanzigsten Juni zweitausenddrei / einundzwanzigsten Sechsten zweitausenddrei
- Dịch: Con gái tôi sinh ngày 21 tháng 6 năm 2003.
- Giải thích: 21. → **einundzwanzigsten**; tháng 6 = Juni (hoặc Sechsten); năm 2003 = **zweitausenddrei**. → Đáp án đầy đủ: **einundzwanzigsten Juni zweitausenddrei**.

**Câu 139** · `viet_ngay_thang`
- Đề: Viết phần sau `am`: „Lan ist am **8.8.2010** geboren.“
- Đáp án: achten August zweitausendzehn / achten Achten zweitausendzehn
- Dịch: Lan sinh ngày 8 tháng 8 năm 2010.
- Giải thích: 8. → **achten**; tháng 8 = August (hoặc Achten); năm 2010 = **zweitausendzehn**. → Đáp án đầy đủ: **achten August zweitausendzehn**.

**Câu 140** · `viet_ngay_thang`
- Đề: Viết phần sau `am`: „Herr Weber ist am **30.11.1999** geboren.“
- Đáp án: dreißigsten November neunzehnhundertneunundneunzig / dreißigsten Elften neunzehnhundertneunundneunzig
- Dịch: Ông Weber sinh ngày 30 tháng 11 năm 1999.
- Giải thích: 30. → **dreißigsten**; tháng 11 = November (hoặc Elften); năm 1999 = **neunzehnhundertneunundneunzig**. → Đáp án đầy đủ: **dreißigsten November neunzehnhundertneunundneunzig**.

**Câu 141** · `viet_ngay_thang`
- Đề: Viết phần sau `am`: „Meine Oma ist am **15.2.1976** geboren.“
- Đáp án: fünfzehnten Februar neunzehnhundertsechsundsiebzig / fünfzehnten Zweiten neunzehnhundertsechsundsiebzig
- Dịch: Bà tôi sinh ngày 15 tháng 2 năm 1976.
- Giải thích: 15. → **fünfzehnten**; tháng 2 = Februar (hoặc Zweiten); năm 1976 = **neunzehnhundertsechsundsiebzig**. → Đáp án đầy đủ: **fünfzehnten Februar neunzehnhundertsechsundsiebzig**.

**Câu 142** · `viet_ngay_thang`
- Đề: Viết phần sau `am`: „Sein Sohn ist am **27.9.2015** geboren.“
- Đáp án: siebenundzwanzigsten September zweitausendfünfzehn / siebenundzwanzigsten Neunten zweitausendfünfzehn
- Dịch: Con trai anh ấy sinh ngày 27 tháng 9 năm 2015.
- Giải thích: 27. → **siebenundzwanzigsten**; tháng 9 = September (hoặc Neunten); năm 2015 = **zweitausendfünfzehn**. → Đáp án đầy đủ: **siebenundzwanzigsten September zweitausendfünfzehn**.

**Câu 143** · `viet_ngay_thang`
- Đề: Viết phần sau `Heute ist der` (Nominativ, không có năm): „Heute ist der **12.3.**“
- Đáp án: zwölfte März / zwölfte Dritte
- Dịch: Hôm nay là ngày 12 tháng 3.
- Giải thích: `Heute ist der …` là Nominativ → đuôi `-e`: 12. = **zwölfte**; tháng 3 = März (hoặc Dritte). → Đáp án đầy đủ: **zwölfte März**.

**Câu 144** · `viet_ngay_thang`
- Đề: Viết phần sau `am`: „Der Kurs fängt am **1.7.2020** an.“
- Đáp án: ersten Juli zweitausendzwanzig / ersten Siebten zweitausendzwanzig
- Dịch: Khóa học bắt đầu vào ngày 1 tháng 7 năm 2020.
- Giải thích: 1. → **ersten**; tháng 7 = Juli (hoặc Siebten); năm 2020 = **zweitausendzwanzig**. → Đáp án đầy đủ: **ersten Juli zweitausendzwanzig**.

#### NHÓM 18: 🆕 TÒA NHÀ — CHỌN CÂU CHỈ VỊ TRÍ ĐÚNG (`toa_nha_vi_tri` — Câu 145 → 150)

> Mỗi câu hiển thị mini-sơ đồ (bảng 6.1) và **nhắc lại thông tin phòng ngay trong đề**.

**Câu 145** · `toa_nha_vi_tri`
- Đề: Theo sơ đồ: `das Büro` ở **tầng 1 (erste Etage), bên trái**. Wo liegt das Büro?
- Lựa chọn: A. In der ersten Etage links. | B. In der zweiten Etage links. | C. In der ersten Etage rechts. | D. Im Erdgeschoss links.
- Đáp án: A. In der ersten Etage links.
- Dịch: Văn phòng nằm ở đâu? — Ở tầng một (1.) bên trái.
- Giải thích: Büro = tầng 1 + bên trái → **In der ersten Etage links.**

**Câu 146** · `toa_nha_vi_tri`
- Đề: Theo sơ đồ: `die Toilette` ở **tầng 1 (erste Etage), bên phải**. Wo ist die Toilette?
- Lựa chọn: A. In der ersten Etage links. | B. In der zweiten Etage rechts. | C. In der ersten Etage rechts. | D. Im Erdgeschoss rechts.
- Đáp án: C. In der ersten Etage rechts.
- Dịch: Nhà vệ sinh ở đâu? — Ở tầng một (1.) bên phải.
- Giải thích: Toilette = tầng 1 + bên phải → **In der ersten Etage rechts.**

**Câu 147** · `toa_nha_vi_tri`
- Đề: Theo sơ đồ: `die Garderobe` ở **tầng 3 (dritte Etage), bên trái**. In welcher Etage liegt die Garderobe?
- Lựa chọn: A. In der dritten Etage. | B. In der vierten Etage. | C. In dem dritte Etage. | D. Im Erdgeschoss.
- Đáp án: A. In der dritten Etage.
- Dịch: Chỗ treo áo nằm ở tầng nào? — Ở tầng ba (3.).
- Giải thích: Garderobe = tầng 3; `die Etage` f Dativ + `-en` → **In der dritten Etage.**

**Câu 148** · `toa_nha_vi_tri`
- Đề: Theo sơ đồ: `das Café` ở **tầng 4 (vierte Etage), bên phải**. Wo liegt das Café?
- Lựa chọn: A. In der vierten Etage links. | B. In der vierten Etage rechts. | C. In der dritten Etage rechts. | D. In der zweiten Etage rechts.
- Đáp án: B. In der vierten Etage rechts.
- Dịch: Quán cà phê nằm ở đâu? — Ở tầng bốn (4.) bên phải.
- Giải thích: Café = tầng 4 + bên phải → **In der vierten Etage rechts.**

**Câu 149** · `toa_nha_vi_tri`
- Đề: Theo sơ đồ: `der Ausgang` ở **tầng trệt (Erdgeschoss), bên phải**. Wo ist der Ausgang?
- Lựa chọn: A. Im Erdgeschoss links. | B. In der ersten Etage rechts. | C. Im Erdgeschoss rechts. | D. In der ersten Etage links.
- Đáp án: C. Im Erdgeschoss rechts.
- Dịch: Lối ra ở đâu? — Ở tầng trệt bên phải.
- Giải thích: Ausgang = tầng trệt + bên phải; `das Erdgeschoss` dùng `im` → **Im Erdgeschoss rechts.**

**Câu 150** · `toa_nha_vi_tri`
- Đề: Theo sơ đồ: `die Bibliothek` ở **tầng 2 (zweite Etage), bên trái**. Wo liegt die Bibliothek?
- Lựa chọn: A. In der zweiten Etage rechts. | B. In der zweiten Etage links. | C. In der dritten Etage links. | D. In der ersten Etage links.
- Đáp án: B. In der zweiten Etage links.
- Dịch: Thư viện nằm ở đâu? — Ở tầng hai (2.) bên trái.
- Giải thích: Bibliothek = tầng 2 + bên trái → **In der zweiten Etage links.**

---
## PHẦN 4: BỘ SINH ĐỀ NGẪU NHIÊN VÔ HẠN & DỮ LIỆU NGUỒN CHUẨN (`SINGLE SOURCE OF TRUTH`)

### 4.1. Mục tiêu và nguyên tắc
Màn hình bài tập có khu vực **"Luyện Phản Xạ Ngẫu Nhiên Không Giới Hạn"** với nút **"Đổi bộ đề ngẫu nhiên mới"** (giữ nguyên cơ chế, cách tính EXP và bộ lọc dạng bài như các bài trước). Nội dung ngẫu nhiên của Bài 15 do các Engine ở 4.3 sinh ra, theo các nguyên tắc:
1. **Một nguồn dữ liệu duy nhất:** mọi câu lấy từ các bảng ở mục 4.2 và Phần 1. **Cấm** sinh dạng từ/số bằng cách suy diễn ngoài các hàm đã đặc tả.
2. **Đề, đáp án, dịch nghĩa, giải thích và voice cùng sinh ra từ MỘT đối tượng** (`question object`).
3. **Mỗi bộ đề ngẫu nhiên** gồm 150 câu theo **đúng phân bổ 18 dạng** của bảng 3.1; **không có hai câu trùng nhau** (so khớp sau khi chuẩn hóa chữ hoa/thường, dấu câu, khoảng trắng); **không trùng với 150 câu cố định** và **không trùng câu của các bài trước**. Trùng thì bốc lại tối đa 20 lần, vẫn trùng thì đổi mẫu câu.
4. **Hạt giống (`seed`)** được lưu cùng bộ đề để tái hiện lỗi.
5. **Không sinh câu mơ hồ:** câu có nhiều đáp án đúng phải liệt kê **đủ** vào `accepted_answers` (nhất là tháng đọc bằng tên hoặc số thứ tự, `hundert/einhundert`, `am/an dem`, `im/in dem`, và vật có thể `stehen` **hoặc** `liegen`).
6. **Không sinh câu vô nghĩa** (ví dụ *„Ich esse einen Computer.“*, *„Der Fernseher liegt in der Tasche.“*): chỉ ghép theo `VERB_NOUN_PAIRS` (A9) và `POS_OBJECTS` (A10).
7. **Số ngẫu nhiên:** thay đổi liên tục — số đếm 0–999.999, năm 1950–2025, ngày 1–31 (hợp lệ theo tháng; tháng 2 tối đa 29, tháng 4/6/9/11 tối đa 30), giá tiền, tầng 0–4. **Ngôi xoay đủ 9 ngôi.**
8. Sau khi sinh bộ đề: chạy lại toàn bộ kiểm tra của Phần 5 trên bộ đề đó; câu nào hỏng thì loại và bốc lại.

### 4.2. DỮ LIỆU NGUỒN CHUẨN (Phụ lục A)

#### A1. `NOUN_POOL` — giống và số nhiều
Lấy từ lexikon Bài 15 (40 danh từ) cộng danh từ Bài 14 và thêm: `der Hund (die Hunde)`, `die Katze (die Katzen)`, `der Bruder (die Brüder)`, `die Schwester (die Schwestern)`, `die Oma (die Omas)`, `der Opa (die Opas)`, `die Mutter (die Mütter)`, `der Vater (die Väter)`, `der Chef (die Chefs)`, `das Handy (die Handys)`, `das Sofa (die Sofas)`, `die Tür (die Türen)`, `der Tisch (die Tische)`, `der Stuhl (die Stühle)`, `der Schrank (die Schränke)`, `der Computer (die Computer)`, `der Kuli (die Kulis)`, `das Heft (die Hefte)`, `das Buch (die Bücher)`, `das Bild (die Bilder)`, `das Foto (die Fotos)`, `die Lampe (die Lampen)`, `die Zeitung (die Zeitungen)`, `die Tasche (die Taschen)`, `der Rucksack (die Rucksäcke)`, `das Auto (die Autos)`, `das Fahrrad (die Fahrräder)`, `der Garten (die Gärten)`, `das Haus (die Häuser)`, `das Fensterbrett (die Fensterbretter)`. Mỗi từ có `gender ∈ {m, f, n, pl}`.

#### A2. `ARTICLES` — Nominativ / Akkusativ / Dativ
```python
ART = {  # (Nom, Akk, Dat)
 "def":  {"m":("der","den","dem"), "f":("die","die","der"), "n":("das","das","dem"), "pl":("die","die","den")},
 "indef":{"m":("ein","einen","einem"), "f":("eine","eine","einer"), "n":("ein","ein","einem"), "pl":(None,None,None)},
 "kein": {"m":("kein","keinen","keinem"), "f":("keine","keine","keiner"), "n":("kein","kein","keinem"), "pl":("keine","keine","keinen")},
}
def dative_plural(noun_pl):   # thêm -n nếu chưa kết thúc bằng n hoặc s
    return noun_pl if noun_pl[-1] in "ns" else noun_pl + "n"
CONTRACT = {("an","dem"):"am", ("in","dem"):"im"}   # chỉ với dem
```

#### A3. `POSSESSIVE` — mạo từ sở hữu (Nominativ / Akkusativ)
```python
POSS_STEM = {"ich":"mein","du":"dein","er":"sein","sie_f":"ihr","es":"sein","wir":"unser","ihr":"euer","sie_pl":"ihr","Sie":"Ihr"}
AKK_END = {"m":"en","f":"e","n":"","pl":"e"}
NOM_END = {"m":"","f":"e","n":"","pl":"e"}
def possessive(owner, gender, case="akk"):
    stem = POSS_STEM[owner]; end = (AKK_END if case=="akk" else NOM_END)[gender]
    if end and stem == "euer": stem = "eur"        # euer + e -> eure ; euer + en -> euren
    return stem + end
# possessive("ich","m") -> "meinen"; possessive("ihr","f") -> "eure"; possessive("wir","m") -> "unseren"; possessive("Sie","pl") -> "Ihre"
```

#### A4. `MODAL` — können / müssen
```python
MODAL = {"können": ["kann","kannst","kann","können","könnt","können"],
         "müssen": ["muss","musst","muss","müssen","müsst","müssen"]}
PERSON_IDX = {"ich":0,"du":1,"er":2,"sie_f":2,"es":2,"wir":3,"ihr":4,"sie_pl":5,"Sie":5}
```
Khung câu: `S + MODAL[...] + … + Infinitiv.` Câu hỏi: `MODAL + S + … + Infinitiv?` Phủ định: `nicht` trước nguyên mẫu/ trạng ngữ vị trí cuối. Động từ tách giữ nguyên mẫu.

#### A5. `VERBS_6` — chia 14 động từ (Phần 1.1), bất quy tắc: `sprechen (sprichst, spricht)`, `essen (isst, isst)`, thêm `-e-` cho `arbeiten`, `kosten` ở `du/er/ihr`.

#### A6. `NUMBERS` — hàm đọc số (dùng cho đề, đáp án, 🔊 và kiểm thử)
```python
ONES=["null","ein","zwei","drei","vier","fünf","sechs","sieben","acht","neun","zehn","elf","zwölf",
      "dreizehn","vierzehn","fünfzehn","sechzehn","siebzehn","achtzehn","neunzehn"]
TENS={20:"zwanzig",30:"dreißig",40:"vierzig",50:"fünfzig",60:"sechzig",70:"siebzig",80:"achtzig",90:"neunzig"}
def below100(n, final=False):             # final=True: 1 -> "eins" ở cuối số
    if n < 20: return "eins" if (n == 1 and final) else ONES[n]
    t, u = n // 10 * 10, n % 10
    return TENS[t] if u == 0 else ("ein" if u == 1 else ONES[u]) + "und" + TENS[t]
def below1000(n, final=False):
    h, r = divmod(n, 100); s = ""
    if h: s += ("ein" if h == 1 else ONES[h]) + "hundert"
    if r: s += below100(r, final)
    return s
def cardinal(n, before_noun=False):       # 0 <= n <= 999999
    if n == 0: return "null"
    th, r = divmod(n, 1000); s = ""
    if th: s += ("ein" if th == 1 else below1000(th)) + "tausend"
    if r: s += below1000(r, True)
    if before_noun and s.endswith("eins"): s = s[:-1]
    return s
def price_words(euro, cent=0):            # 2,50 -> "zwei Euro fünfzig" ; 1,20 -> "ein Euro zwanzig"
    s = cardinal(euro, True) + " Euro"
    return s + (" " + cardinal(cent) if cent else "")
```
**Bảng kiểm bắt buộc (phải khớp tuyệt đối):**
| Số | `cardinal` |
| :-: | :--- |
| 1 | eins |
| 14 | vierzehn |
| 16 | sechzehn |
| 17 | siebzehn |
| 21 | einundzwanzig |
| 30 | dreißig |
| 36 | sechsunddreißig |
| 87 | siebenundachtzig |
| 101 | einhunderteins |
| 250 | zweihundertfünfzig |
| 1.250 | eintausendzweihundertfünfzig |
| 10.000 | zehntausend |
| 12.000 | zwölftausend |
| 45.000 | fünfundvierzigtausend |
| 100.000 | einhunderttausend |
> Biến thể chấp nhận khi chấm: `hundert`↔`einhundert`, `tausend`↔`eintausend` ở **đầu** số; giá tiền (≥1.100) chấp nhận kiểu `zwölfhundert…`.

#### A7. `ORDINAL` — số thứ tự
```python
IRR = {1:"erste", 3:"dritte", 7:"siebte", 8:"achte"}
def ordinal(n, ending="e"):               # 1 <= n <= 31 ; ending "e" (Nom) hoặc "en" (Dativ / am)
    stem = IRR[n] if n in IRR else (cardinal(n) + "te" if n < 20 else cardinal(n) + "ste")
    return stem[:-1] + ending
```
Bảng kiểm: `ordinal(1)=erste`, `ordinal(3,"en")=dritten`, `ordinal(7)=siebte`, `ordinal(8,"en")=achten`, `ordinal(12,"en")=zwölften`, `ordinal(17,"en")=siebzehnten`, `ordinal(20,"en")=zwanzigsten`, `ordinal(21,"en")=einundzwanzigsten`, `ordinal(30,"en")=dreißigsten`, `ordinal(31)=einunddreißigste`.

#### A8. `DATE` — năm và ngày tháng
```python
MONTHS = ["Januar","Februar","März","April","Mai","Juni","Juli","August","September","Oktober","November","Dezember"]
def year_words(y):                        # 1100–1999: ...hundert... ; từ 2000: như số thường
    if 1100 <= y <= 1999:
        h, r = divmod(y, 100); return below100(h) + "hundert" + (below100(r, True) if r else "")
    return cardinal(y)
def date_words(d, m, y=None, month_as_ordinal=False):   # phần SAU "am"
    mon = ordinal(m, "en").capitalize() if month_as_ordinal else MONTHS[m-1]
    s = f"{ordinal(d,'en')} {mon}"
    return s + (" " + year_words(y) if y else "")
def date_nom_words(d, m):                 # sau "Heute ist der": ordinal(d,"e") + tháng
    return f"{ordinal(d,'e')} {MONTHS[m-1]}"
```
Bảng kiểm (đúng bảng giảng):
| Ngày | `date_words` | `month_as_ordinal=True` |
| :-: | :--- | :--- |
| 12.4.1990 | zwölften April neunzehnhundertneunzig | zwölften Vierten neunzehnhundertneunzig |
| 5.12.2009 | fünften Dezember zweitausendneun | fünften Zwölften zweitausendneun |
| 17.8.1993 | siebzehnten August neunzehnhundertdreiundneunzig | siebzehnten Achten neunzehnhundertdreiundneunzig |
| 9.11.2012 | neunten November zweitausendzwölf | neunten Elften zweitausendzwölf |
| 16.1.1978 | sechzehnten Januar neunzehnhundertachtundsiebzig | sechzehnten Ersten neunzehnhundertachtundsiebzig |
| 24.3.2022 | vierundzwanzigsten März zweitausendzweiundzwanzig | vierundzwanzigsten Dritten zweitausendzweiundzwanzig |
> 🔊 Voice đọc ngày tháng: **luôn** lấy chuỗi từ `date_words` / `date_nom_words` (tên tháng), **không đọc chữ số**.

#### A9. `VERB_NOUN_PAIRS` — ghép động từ Akkusativ với danh từ hợp nghĩa
| Động từ | Danh từ hợp lệ |
| :--- | :--- |
| haben | Garten, Auto, Fahrrad, Computer, Hund, Katze, Bruder, Schwester, Handy, Fernseher, Sofa |
| brauchen | Regenschirm, Heft, Kuli, Tasche, Schrank, Bett, Computer, Stuhl, Lampe, Rucksack, Handy |
| kaufen | Haus, Fahrrad, Auto, Tisch, Stuhl, Lampe, Rucksack, Tasche, Computer, Fernseher, Sofa, Kuchen |
| suchen | Bild, Lampe, Stuhl, Tasche, Rucksack, Kuli, Heft, Handy |
| besuchen | Museum, Oma, Opa, Onkel, Bruder, Schwester |
| essen | Apfel, Suppe, Kuchen, Käse, Brot, Reis |
| kochen | Reis, Suppe |
| lesen | Buch, Zeitung, Brief, Heft |
| sprechen | Sprache (số nhiều: `drei Sprachen`), Deutsch, Englisch |

#### A10. `POS_OBJECTS` — vật + động từ vị trí + giới từ hợp lý (cho engine Dativ)
| Vật (giống) | Động từ hợp lệ | (Giới từ → Danh từ nền) hợp lệ |
| :--- | :--- | :--- |
| Buch (n), Heft (n), Zeitung (f), Handy (n), Kuli (m), Brief (m) | **liegen** | `auf` Tisch/Sofa/Boden; `in` Tasche; `unter` Heft/Stuhl/Sofa; `neben` Computer/Lampe |
| Becher (m), Glas (n), Flasche (f) | **stehen** | `auf` Tisch/Fensterbrett/Boden; `neben` Computer/Flasche/Glas; `hinter` Glas |
| Stuhl (m), Tisch (m), Schrank (m), Computer (m), Sofa (n), Lampe (f) | **stehen** | `vor` Fenster/Wand/Tür; `neben` Tisch/Schrank/Sofa; `an` Wand (cho Schrank, Tisch); `zwischen` Tisch und Schrank |
| Bild (n), Foto (n), Fernseher (m), Lampe (f), Jacke (f) | **hängen** | `an` Wand/Tür/Garderobe; `über` Tisch/Sofa/Bett |
| Katze (f), Hund (m) | **liegen / stehen** | `auf` Sofa/Boden; `unter` Tisch/Stuhl; `vor` Tür; `hinter` Tür |
| Wein (m) | **sein** | `in` Flasche / Glas |
> Với vật có thể `stehen` **hoặc** `liegen` (ví dụ Flasche trên bàn: *steht* hoặc *liegt*) → liệt kê cả hai trong `accepted_answers`, hoặc **tránh** hỏi động từ (chỉ hỏi mạo từ/giới từ).

### 4.3. CÁC ENGINE SINH ĐỀ
| Mã | Tên | Sinh ra dạng bài | Đặc tả và ràng buộc (BẮT BUỘC) |
| :-: | :--- | :--- | :--- |
| **E1** | **Akkusativ Builder** | `trac_nghiem`, `dien_khuyet`, `dien_tao_cau`, `nghe_dien`, `dich_cau_vd`, `dich_cau_dv`, `sap_xep_cau`, `tim_loi_sai`, `noi_o` | Chủ ngữ (9 ngôi) + động từ + danh từ theo **A9**; chia đúng ngôi (bất quy tắc `essen, sprechen, haben`); mạo từ theo **A2** (`xác định/bất định/kein`) hoặc sở hữu theo **A3** (cho phép Akk giống đực). Có mẫu "lần đầu `ein` → nhắc lại `der`". Cấm câu vô nghĩa. |
| **E2** | **Modal Builder** | `trac_nghiem`, `dien_khuyet`, `dien_tao_cau`, `nghe_dien`, `dich_cau_*`, `sap_xep_cau`, `tim_loi_sai`, `hoi_thoai_sap_xep`, `noi_o` | Ngôi × `können/müssen` (**A4**) × cụm động từ chính hợp nghĩa (`kochen, sprechen, arbeiten, aufstehen, kommen`…) × trạng ngữ. Khẳng định / hỏi Ja-Nein / hỏi W / trạng ngữ đứng đầu / `nicht`. Động từ tách giữ nguyên mẫu. Câu hỏi `du` ↔ trả lời `ich`, `ihr` ↔ `wir`. |
| **E3** | **Number Builder** | `viet_so_bang_chu`, `trac_nghiem`, `noi_o`, `nghe_dien`, `dien_tao_cau`, `dich_cau_*` | Số 2–6 chữ số (A6) và giá tiền; đáp án = `cardinal()`/`price_words()`; chấp nhận biến thể ở A6. **Nhiễu** (trắc nghiệm): đảo thứ tự đơn vị/chục (`dreißigundsechs`), nhầm chục (`sechzehn` ↔ `sechzig`), nhầm `siebzehn/siebzig` — **tự kiểm tra không trùng đáp án đúng**. |
| **E4** | **Ordinal & Date Builder** | `viet_ngay_thang`, `trac_nghiem`, `dien_khuyet`, `dien_tao_cau`, `nghe_dien`, `noi_o`, `sap_xep_cau`, `dich_cau_*`, `tim_loi_sai`, `hoi_thoai_sap_xep` | Ngày hợp lệ theo tháng/năm (kể cả năm nhuận), năm 1950–2025. Mẫu: `Ich bin am … geboren`, `{Poss} Geburtstag ist am …`, `Heute ist der …`, `Wann hast du Geburtstag?`. Đáp án = `date_words` (cả 2 cách đọc tháng) / `date_nom_words`. **Nhiễu**: đuôi sai (`-e` thay `-en`), bất quy tắc sai (`dreite`, `einste`, `achtte`), nhầm 7/17, 20+ dùng `-te`. |
| **E5** | **Dativ-Lokal Builder** | `trac_nghiem`, `dien_khuyet`, `dien_tao_cau`, `nghe_dien`, `dich_cau_*`, `sap_xep_cau`, `tim_loi_sai`, `noi_o`, `phan_loai_cach` | Chọn (vật, động từ, giới từ, danh từ nền) theo **A10**; mạo từ Dativ theo **A2**; số nhiều thêm `-n` (**`dative_plural`**); rút gọn `am/im` chỉ với `dem`. Chấp nhận cả `am Fenster` lẫn `an dem Fenster`. |
| **E6** | **Gebäude Builder** | `toa_nha_vi_tri`, `trac_nghiem`, `dien_khuyet`, `dich_cau_*`, `hoi_thoai_sap_xep` | Từ bảng 6.1 (5 tầng × links/rechts) và `ordinal(n,"en")`; tầng trệt dùng `im Erdgeschoss`. **Nhiễu** (`toa_nha_vi_tri`): đổi tầng ±1, đổi links/rechts, sai mạo từ (`in dem Etage`), sai đuôi (`in der dritte Etage`) — chỉ **1 đáp án đúng**. |
| **E7** | **Case Classifier** | `phan_loai_cach` | Mỗi hàng sinh từ mẫu có **siêu dữ liệu** (chủ ngữ → `Nom`, tân ngữ → `Akk`, cụm sau giới từ `Wo?` → `Dat`); **không đoán**. Mỗi bộ 4 hàng có **đủ cả 3 cách ở ít nhất 1 bộ trên 2**, và mỗi bộ có ít nhất 1 Nom và 1 Akk hoặc Dat. |
| **E8** | **Dialogue Orderer** | `hoi_thoai_sap_xep` | Lấy 4 hội thoại cố định (câu 119–122) và hội thoại mẫu (chào hỏi → câu hỏi → trả lời → kết thúc). Xáo trộn **khác** thứ tự gốc. Số/ngày trong hội thoại 🔊 đọc bằng chữ. |
| **E9** | **Arena Extension** | Đấu trường | **Thêm** (không thay thế) 20 câu hỗn hợp Bài 15 (4 Akkusativ, 3 Modal, 4 số đếm/giá, 4 số thứ tự/ngày sinh, 3 Dativ, 2 tòa nhà) vào kho Đấu trường, giữ nguyên toàn bộ câu cũ. |

---

## PHẦN 5: KIỂM THỬ TOÀN DIỆN & QA ZERO-BUG (`verify_lesson15_qa.py`)

> **Yêu cầu bắt buộc:** Sau khi code xong, Antigravity IDE phải **viết và chạy** `verify_lesson15_qa.py` (hoặc `pytest` tương đương), **sửa mọi lỗi** cho đến khi toàn bộ test đạt, **rà soát lại toàn bộ bài học một lần nữa bằng mắt thường (mục 5.4)**, rồi **dán báo cáo** theo mẫu mục 5.5. **Không được báo "xong" khi chưa chạy.**

### 5.1. Bảng đối chiếu: lỗi cũ → kiểm tra tự động
| # | Lỗi đã từng gặp | Kiểm tra tự động (phải đạt) |
| :-: | :--- | :--- |
| 1 | Dịch sai nghĩa | Mọi câu có `Dịch` không rỗng; bản dịch chứa từ khóa nghĩa của danh từ/động từ chính (từ điển `KEYWORDS_VI`: `Erdgeschoss → trệt`, `Geburtstag → sinh nhật`, `kosten → giá`, `hängen → treo`, `liegen → nằm`, `links → trái`, `rechts → phải`…); câu có số/ngày: bản dịch chứa đúng **chữ số tương ứng** (ví dụ `zweiundzwanzigsten November` ↔ `22` và `11`). Rà soát thủ công 30 câu ngẫu nhiên. |
| 2 | Thiếu phần dịch | Quét thẻ từ vựng, động từ, bảng lý thuyết, bài đọc, 150 câu: không còn trường `*_vi` rỗng. |
| 3 | Dịch / đáp án không liên quan đề | `Giải thích` **chứa chuỗi đáp án** (chuẩn hóa); ghép đáp án vào đề → khớp `audio_text` (với `nghe_dien`). |
| 4 | Voice thiếu / sai | Mọi nút 🔊 có `speak_text` không rỗng; không chứa `[_→↔€°\[\]/]`, **chữ số**, emoji, ký tự tiếng Việt có dấu; câu điền khuyết đọc **câu đã điền đủ**; số/năm/ngày/giá đọc qua `cardinal / year_words / date_words / price_words`. |
| 5 | Ví dụ không khớp thẻ từ | Mỗi thẻ danh từ: `example_de` chứa **lemma hoặc số nhiều**; thẻ động từ: ví dụ chứa **một dạng chia** đúng của động từ đó. |
| 6 | Giải thích sai đáp án | Kiểm tra chéo bằng hàm: giống danh từ (A1), mạo từ (A2), sở hữu (A3), modal (A4), số (A6), số thứ tự (A7), ngày (A8). |
| 7 | Câu hỏi trùng nhau | `len(set(normalize(q))) == 150`; so sánh thêm với toàn bộ câu của các bài trước (kể cả Bài 6, 7, 14). |
| 8 | **Số đọc sai** (`eins Euro`, `siebenzehn`, `dreißigundsechs`) | `test_numbers`: tính lại mọi đáp án số bằng **A6** và so với dữ liệu; 2.000 số ngẫu nhiên không chứa chữ số, không có `eins` trước danh từ. |
| 9 | **Số thứ tự/ngày sai đuôi** | `test_ordinals`, `test_dates`: bảng kiểm A7–A8; mọi cụm `am + số thứ tự` kết thúc `-en`, mọi `der + số thứ tự` kết thúc `-e`; không có `dritte/erste/achte` thiếu đuôi sau `am`. |
| 10 | **Sai mạo từ Akkusativ / sở hữu** | `test_akk_articles`, `test_possessive_akk`: mọi cụm `ein/einen/eine/kein…/mein…/dein…` + danh từ khớp giống ở **A1** theo hàm **A2/A3**. |
| 11 | **Sai modal / vị trí nguyên mẫu** | `test_modal_forms`, `test_modal_order`: modal chia đúng ngôi; trong câu có modal, **nguyên mẫu là từ cuối cùng** (hoặc trước `?`); động từ tách không bị tách. |
| 12 | **Sai Dativ vị trí** | `test_dativ_lokal`: mọi `giới từ vị trí + mạo từ + danh từ` khớp giống (A1) và **A2**; số nhiều có `-n`; vật + động từ vị trí hợp lý (A10). |
| 13 | **Sai thông tin tòa nhà** | `test_gebaeude`: mọi câu về phòng khớp bảng 6.1 (tầng, links/rechts); `toa_nha_vi_tri` có đúng **1** đáp án đúng. |
| 14 | **Hiện thô `**` / backtick trên giao diện** | `test_no_raw_markdown`: quét DOM sau khi render, không còn `**` hoặc `` ` ``. |
| 15 | Làm hỏng bài cũ | `Zero-Regression Check` mục 5.2. |
| 16 | Số lượng sai | Đúng 150 câu; đúng phân bổ `16,16,6,6,8,10,10,8,8,10,4,10,6,4,6,8,8,6`; đúng 40 thẻ danh từ và 14 thẻ động từ (trừ thẻ trùng đã bỏ qua và ghi vào báo cáo). |
| 17 | Chip bộ lọc sai thứ tự / sai số; nhãn tab gõ cứng | `test_ui_chips_sorted`: 18 chip **tăng dần** theo STT bảng 3.1, số trên chip = STT; `test_ui_tab_label`: nhãn **`Đủ 18 Dạng`** và `/150` tính từ dữ liệu. |
| 18 | Tiêu đề danh mục bị che / cắt | `test_ui_sidebar_title`: tiêu đề Bài 15 không bị huy hiệu che (thử màn hình 360px và 1280px). |

### 5.2. Kiểm tra không phá bài cũ (`Zero-Regression Check`)
1. **Trước khi code:** tạo nhánh `lesson-15`; làm sạch working tree; lưu **băm SHA-256** của toàn bộ file bài cũ (`lessons/a1/seed_a1_b*.py`, `verbs_db.js`, `lexikon_db.js`, `arena_generator.py`) vào `baseline_hashes_b15.json`.
2. **Sau khi code:** so sánh băm. Các `seed_a1_b*.py` cũ: **giữ nguyên 100%**. `verbs_db.js`, `lexikon_db.js`, `arena_generator.py`: chỉ được **thêm** dòng (`git diff --numstat`: số dòng xóa = 0).
3. **Kiểm tra giao diện cũ:** mở các bài trước (nhất là Bài 6, 7, 14), chạy thử mỗi dạng bài → kết quả y như trước; **không có lỗi trong Console**.
4. **Tiến độ người dùng:** tiến độ, EXP, chuỗi ngày, huy hiệu ở các bài cũ **không đổi** (ví dụ Bài 14 đang `120/150` phải giữ nguyên).
5. **Kiểm tra `lesson_order`:** không trùng với bài nào đang có (xem Chỉ thị 0.2).

### 5.3. Danh sách test tự động bắt buộc
| Nhóm | Test | Mô tả |
| :--- | :--- | :--- |
| **Dữ liệu** | `test_lexikon_40` | 40 thẻ (trừ trùng); `article ∈ {der,die,das}`; `plural` hoặc `nur Sg./Pl.`; `meaning_vi`, `example_de`, `example_vi` không rỗng; giống khớp A1. |
| | `test_lexikon_example_matches` | `example_de` chứa lemma hoặc số nhiều của chính thẻ. |
| | `test_verbs_14` | 14 thẻ động từ: 6 ngôi khớp bảng 1.1 (kể cả `sprichst, spricht, isst, arbeitest, kostet`); ví dụ chứa một dạng chia. |
| **Hàm** | `test_numbers` | Bảng kiểm A6 (15 dòng) + 2.000 số ngẫu nhiên 0–999.999. |
| | `test_ordinals` | Bảng kiểm A7 + 31 số thứ tự × 2 đuôi. |
| | `test_dates` | Bảng kiểm A8 (6 ngày bảng giảng) + 500 ngày ngẫu nhiên hợp lệ. |
| | `test_possessive_akk` | 9 chủ sở hữu × 4 giống/số = 36 tổ hợp khớp bảng 1.3. |
| | `test_modal_conj` | 2 modal × 6 ngôi khớp bảng 2.1. |
| **Bài tập cố định** | `test_150_questions` | Đúng 150 câu; mã 1–150 liên tục; đúng phân bổ 18 dạng. |
| | `test_unique_questions` | Không trùng sau chuẩn hóa. |
| | `test_translation_and_explanation` | `Dịch`, `Giải thích` không rỗng; giải thích chứa đáp án. |
| | `test_akk_articles` / `test_possessive_akk_in_questions` | Xem 5.1 mục 10. |
| | `test_modal_forms` / `test_modal_order` | Xem 5.1 mục 11. |
| | `test_dativ_lokal` | Xem 5.1 mục 12. |
| | `test_gebaeude` | Xem 5.1 mục 13. |
| | `test_case_labels` | 24 hàng của 6 câu `phan_loai_cach`: nhãn `Nom/Akk/Dat` khớp vai trò. |
| | `test_number_answers` / `test_date_answers` | Mọi đáp án số/ngày của câu 129–144 và các câu có số khớp A6–A8 (kể cả 2 cách đọc tháng). |
| | `test_tts_clean` | Mọi `speak_text` sạch (xem 5.1 mục 4). |
| | `test_no_raw_markdown` | Xem 5.1 mục 14. |
| **Bộ sinh** | `test_random_engine_uniqueness` | 200 bộ × 150 câu: không trùng trong bộ, không trùng 150 câu cố định, không trùng bài cũ. |
| | `test_random_engine_correctness` | 5.000 câu sinh ngẫu nhiên: 100% qua các hàm kiểm tra (mạo từ, sở hữu, modal, số, số thứ tự, ngày, Dativ, tòa nhà). |
| **Giao diện** | `test_ui_18_types_visible` | Bộ lọc đủ 18 dạng; nút "Tất cả (150)"; nhãn `Đủ 18 Dạng`. |
| | `test_ui_chips_sorted` | Chip tăng dần theo STT, số đúng. |
| | `test_ui_all_audio_buttons` | Click toàn bộ nút 🔊: không lỗi, không im lặng. |
| | `test_ui_lesson_layout` | Có đủ 8 học phần, 6 sơ đồ `V1–V6`, lưới từ vựng (nút lọc trống bị ẩn), thẻ cuối trang và nút chuyển sang bài tập. |
| | `test_ui_new_types` | 4 dạng mới (`phan_loai_cach` 3 nút, `viet_so_bang_chu`, `viet_ngay_thang`, `toa_nha_vi_tri`) chấm đúng/sai và hiển thị `Dịch` + `Giải thích` cả khi đúng lẫn sai. |
| | `test_no_youtube` | Không có `iframe` / link `youtube` trong trang bài. |
| **Hồi quy** | `test_zero_regression` | Theo mục 5.2. |

### 5.4. Danh sách kiểm tra thủ công cuối cùng (rà soát lại bài học một lần nữa sau khi code)
1. Đọc **toàn bộ lý thuyết**: không ô trống, không dịch thiếu, không bảng vỡ cột, không lộ `**`.
2. Đối chiếu bảng chuẩn hóa 0.4: tầng `erste Etage` có cảnh báo tầng 2 VN; `im Erdgeschoss`; `am` + `-en`; 2 cách đọc tháng; năm `zweitausendzwölf`; `du musst` / `ihr müsst`.
3. Bấm 🔊 ở **mọi** bảng và sơ đồ; nghe thử: `10.000 Euro` phải đọc *„zehntausend Euro“*; `12.4.1990` phải đọc *„zwölften April neunzehnhundertneunzig“*; **không** đọc chữ số.
4. Thử `V3` (máy đọc số) với 0, 1, 16, 17, 21, 100, 101, 1.250, 10.000, 999.999 và `V4` (ngày sinh) với 6 ngày trên bảng giảng: khớp bảng A6/A8.
5. Thử `V5` (tòa nhà): bấm đủ 10 phòng, câu đúng bảng 6.1. Thử `V6` (hình hộp): 9 giới từ × 3 loại vật, mạo từ Dativ đúng.
6. Làm thử **một câu mỗi dạng** (18 dạng) ở chế độ đúng và sai: `Dịch` và `Giải thích` khớp đáp án.
7. Làm đủ **150/150**: tiến độ, EXP, huy hiệu, lưu tiến độ sau khi tải lại trang.
8. Bấm **"Đổi bộ đề ngẫu nhiên mới"** ít nhất 10 lần: không lặp trong cùng bộ; số, ngày, mạo từ luôn đúng.
9. Chuyển sang vài bài cũ (Bài 6, 7, 14): vẫn hoạt động, nội dung không đổi.
10. Thử trên **điện thoại**: bảng cuộn ngang, 🔊 bấm được, sơ đồ co giãn, 18 chip xuống dòng gọn, tiêu đề danh mục không bị che.
11. Thử **Dark / Light mode** cho 6 sơ đồ.

### 5.5. Mẫu báo cáo cuối cùng (bắt buộc dán vào phản hồi sau khi làm xong)
```
BÁO CÁO QA BÀI 15
- Số câu hỏi: 150 / 150 (18 dạng: 16,16,6,6,8,10,10,8,8,10,4,10,6,4,6,8,8,6)   [ĐẠT/KHÔNG ĐẠT]
- Câu trùng nhau: 0                                                          [ĐẠT/KHÔNG ĐẠT]
- Thẻ danh từ thêm mới / bỏ qua vì trùng: X / Y
- Thẻ động từ thêm mới / bỏ qua vì trùng: X / Y
- test_numbers / test_ordinals / test_dates / test_number_answers / test_date_answers   [ĐẠT/KHÔNG ĐẠT]
- test_akk_articles / test_possessive_akk / test_modal_forms / test_modal_order         [ĐẠT/KHÔNG ĐẠT]
- test_dativ_lokal / test_gebaeude / test_case_labels                                   [ĐẠT/KHÔNG ĐẠT]
- Test TTS sạch (100% nút 🔊, không đọc chữ số)                              [ĐẠT/KHÔNG ĐẠT]
- test_no_raw_markdown (không lộ ** hay backtick)                            [ĐẠT/KHÔNG ĐẠT]
- Chip bộ lọc tăng dần theo STT, nhãn "Đủ 18 Dạng" và "/150" tính động       [ĐẠT/KHÔNG ĐẠT]
- Tiêu đề danh mục không bị che (360px và 1280px)                            [ĐẠT/KHÔNG ĐẠT]
- Bộ sinh ngẫu nhiên: 200 bộ không trùng, 5.000 câu đúng                     [ĐẠT/KHÔNG ĐẠT]
- Zero-Regression (băm bài cũ, git diff không xóa dòng nào, lesson_order)    [ĐẠT/KHÔNG ĐẠT]
- Giao diện các bài cũ vẫn chạy đúng (Bài 6, 7, 14 còn nguyên tiến độ)       [ĐẠT/KHÔNG ĐẠT]
- Các lỗi đã phát hiện và đã sửa: (liệt kê)
- Các điểm cần người dùng quyết định: (liệt kê, nếu có — ví dụ xung đột số bài)
```

---

*Hết đặc tả Bài 15. Nhắc lại ba nguyên tắc cuối cho Antigravity IDE: **(1)** không động chạm bất kỳ bài cũ nào và không ghi đè bài đã tồn tại; **(2)** mọi dữ liệu — đề, đáp án, dịch, giải thích, voice — sinh từ **một nguồn**; số, năm, ngày, giá tiền **luôn đọc bằng chữ**; `**…**` phải hiển thị **in đậm**, không lộ ký tự thô; **(3)** chạy kiểm thử, rà soát lại toàn bộ bài học một lần nữa và dán báo cáo trước khi báo hoàn thành.*
