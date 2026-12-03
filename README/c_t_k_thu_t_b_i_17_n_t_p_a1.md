# ĐẶC TẢ KỸ THUẬT VÀ NỘI DUNG: BÀI 17 — "ÔN TẬP A1" (§10 + §11)
## Komparativ & Superlativ · Demonstrativ- & Fragepronomen (`dies-` / `welch-`) · Adjektive im Akkusativ
### 150 bài tập · 18 dạng · QA Zero-Bug

**Gửi Antigravity IDE,**
Đây là tài liệu đặc tả **duy nhất và đầy đủ** để xây dựng **Bài 17** (lý thuyết, từ vựng, 150 bài tập cố định, bộ sinh đề ngẫu nhiên không giới hạn và kiểm thử tự động QA Zero-Bug) cho hệ thống **DeutschMeister**. **Hãy đọc kỹ từng mục và tuân thủ tuyệt đối.** Toàn bộ lý thuyết, ví dụ, từ vựng, 150 câu hỏi, đáp án, bản dịch tiếng Việt và giải thích chi tiết đã được soạn sẵn trong tài liệu này — Antigravity IDE **không tự chế lại nội dung cố định**, không tự bỏ câu, không rút gọn lý thuyết, chỉ thực thi phần code, tích hợp UI, bộ sinh ngẫu nhiên theo Phần 4 và chạy kiểm thử Phần 5.

---

## CHỈ THỊ TỐI CAO (ĐỌC TRƯỚC KHI LÀM BẤT CỨ ĐIỀU GÌ)

### 0.1. Cô lập dữ liệu — TUYỆT ĐỐI KHÔNG ĐỘNG VÀO BÀI CŨ
1. **Không sửa, không xóa, không ghi đè** bất kỳ bài học nào đã có trên web (toàn bộ các bài từ Bài 1 đến Bài 16: nội dung lý thuyết, 150 câu hỏi, từ vựng, động từ, sơ đồ SVG cũ, tiến độ người dùng, EXP, huy hiệu, bộ lọc, câu hỏi Đấu trường cũ).
2. Chỉ **tạo mới** các file của Bài 17 và **chỉ thêm dòng (additive)** vào `verbs_db.js`, `lexikon_db.js`, `arena_generator.py` (hoặc file tương đương trong repo). **Cấm xóa dòng, cấm sửa khóa cũ.**
3. Nếu phải cập nhật router / registry để đăng ký thêm 4 dạng bài mới (`phan_loai_cach_chi_dinh`, `chia_bac_so_sanh`, `nhin_hinh_chon_cum_akk`, `viet_lai_cau_tong_hop`), phải đảm bảo các component dạng bài cũ không bị thay đổi hành vi.

### 0.2. Chốt số thứ tự bài và tên file trước khi code
1. Liệt kê toàn bộ các bài hiện có trong DB/seed và kiểm tra `lesson_order` lớn nhất (hiện tại sau Bài 16: *Wegbeschreibung, Modalverben & Perfekt*).
2. Nếu đã có bài mang số 17 với nội dung **khác** → **DỪNG, không ghi đè**, báo người dùng quyết định.
3. Nếu chưa có → tạo **Bài 17** với `lesson_order` = **số kế tiếp sau bài cuối cùng hiện có**.
   - File seed bài học: `lessons/a1/seed_a1_b17.py`
   - File sơ đồ SVG tương tác: `static/js/on_tap_a1_b17_svg.js` (6 sơ đồ `V1–V6`)
   - File kiểm thử QA: `verify_lesson17_qa.py`
4. **Tiêu đề hiển thị:**
   - Huy hiệu đầu trang: `ÔN TẬP A1 · KOMPARATION · DIES-/WELCH- · ADJEKTIVE IM AKKUSATIV (BÀI 17)`
   - Tiêu đề chính: **`Bài 17: Ôn tập A1 — Komparativ & Superlativ, Demonstrativ- & Fragepronomen (dies- / welch-) & Adjektive im Akkusativ`**
   - 4 pill chủ điểm: `📈 Komparativ` · `🏆 Superlativ` · `👉 dies- / welch- (Nom & Akk)` · `🎨 Adjektive im Akkusativ`
   - Tiêu đề ở danh mục bên trái phải **tự xuống dòng gọn gàng**, không bị huy hiệu `Đã xong` hoặc `150 câu` che khuất trên cả mobile (`360px`) và desktop (`1280px`).

### 0.3. Quy tắc bắt buộc chống lặp lại lỗi cũ (QA Zero-Bug)
1. **Không chèn link hay iframe YouTube** vào web.
2. **Không bao giờ thiếu hoặc sai bản dịch tiếng Việt:** mọi câu tiếng Đức ở lý thuyết, bảng ví dụ, thẻ từ vựng, thẻ động từ, đoạn văn, hội thoại và 150 bài tập đều phải có bản dịch tiếng Việt khớp 100% ngữ cảnh và đáp án.
3. **Voice `de-DE` chuẩn và sạch 100%:**
   - Mọi nút 🔊 có `speak_text` là chuỗi tiếng Đức sạch, hoàn chỉnh.
   - **Cấm** đưa vào `speak_text`: `___`, `[1]`, `[2]`, `→`, `↔`, `/`, `:`, emoji, chữ tiếng Việt có dấu, hoặc ký hiệu ghi chú như `(m)`, `(f)`, `(n)`, `(PL)`.
   - Với câu điền khuyết / chọn đáp án, sau khi người học trả lời xong, nút `Nghe câu tiếng Đức chuẩn` phải đọc **câu tiếng Đức hoàn chỉnh đã điền đáp án đúng**.
   - Các số trong câu đọc (ví dụ giá tiền `30 Euro`, `60 Euro`, `15 m²`) phải được chuyển thành chữ Đức trong `speak_text` (`dreißig Euro`, `sechzig Euro`, `fünfzehn Quadratmeter`).
4. **Ví dụ khớp 100% với thẻ từ vựng / động từ:**
   - Thẻ danh từ: câu ví dụ bắt buộc chứa chính danh từ đó (dạng số ít hoặc số nhiều chuẩn của thẻ).
   - Thẻ động từ: câu ví dụ bắt buộc chứa một dạng chia chuẩn của chính động từ đó.
5. **Giải thích khớp tuyệt đối với đáp án:** mỗi phần `Giải thích` luôn chứa đúng chuỗi đáp án đã chuẩn hóa và nêu rõ quy tắc ngữ pháp (giống danh từ, cách Nom/Akk, bậc so sánh, loại mạo từ).
6. **Chip bộ lọc & nhãn tab bài tập tính động:** 18 chip bộ lọc sắp tăng dần theo STT trong Bảng 3.1, số đếm trong ngoặc khớp dữ liệu thực tế; nhãn tab tự tính là **`Đủ 18 Dạng`** (không hardcode).
7. **Bắt buộc chạy `verify_lesson17_qa.py`** và dán đầy đủ báo cáo Phần 5.5 trước khi báo hoàn thành.

### 0.4. Chuẩn hóa nội dung bảng giảng §10 + 11 (BẮT BUỘC sửa đúng và hiển thị ô ghi chú trong Lý thuyết)
| # | Ghi chép trên bảng giảng | Chuẩn tiếng Đức đúng dùng trên web | Ghi chú giải thích hiển thị cho người học |
| :-: | :--- | :--- | :--- |
| 1 | *„Ich lese **gern** Bücher als Comics.“* | **„Ich lese lieber Bücher als Comics.“** | Khi so sánh hơn có `als`, bắt buộc dùng bậc Komparativ **`lieber`**, không dùng bậc gốc `gern`. |
| 2 | *„r. Kamilentee“* | **`der Kamillentee`** | Chính tả chuẩn viết với **hai chữ `l`** (`Kamille` + `Tee`). |
| 3 | *„Welchen Käse möchten Sie kaufen? **diesen** oder diesen?“* và *„Welche Tasche ist besser? **diese** oder diese?“* | **`Diesen oder diesen?`** và **`Diese oder diese?`** | Sau dấu chấm hỏi `?` bắt đầu câu mới nên phải viết hoa chữ cái đầu. |
| 4 | *„Aber **Welcher** ist gut zum Einkaufen?“* | **`Aber welcher ist gut zum Kaufen / günstig?`** | Sau liên từ `Aber` trong cùng một câu, `welcher` viết thường. Khi nói về đồ vật đáng mua dùng *günstig* hoặc *gut zum Kaufen* tự nhiên hơn *zum Einkaufen* (đi chợ/mua sắm). |
| 5 | Bảng tính từ Akkusativ chỉ ghi `rote Schuhe` (PL) và `ein rotes Kleid` (n) | Phân biệt rõ **3 nhóm mạo từ**: không mạo từ PL (`rote Schuhe`, `-e`) vs có `die/keine/meine` PL (`die roten Schuhe`, `-en`); `ein` n (`ein rotes Kleid`, `-es`) vs `das/dieses` n (`das rote Kleid`, `-e`) | Giúp người học không bị sai khi gặp `das/dieses` hoặc `keine/meine` ở số nhiều. |
| 6 | Ghi *„đại từ chỉ định → có thể đứng 1 mình“* cho `dies-` | Làm rõ cả **2 vai trò** của `welch-` và `dies-`: đi trước danh từ (*Welchen Film…?*) và đứng độc lập (*Ich nehme diesen.*); đuôi chia ở 2 vai trò là như nhau. | Tránh nhầm lẫn giữa chức năng mạo từ (`Artikelwort`) và đại từ độc lập (`Pronomen`). |

---

## PHẦN 1: DỮ LIỆU TỪ VỰNG (`verbs_db.js`, `lexikon_db.js`) — CHỈ THÊM, KHÔNG SỬA

> 🔒 Nếu một thẻ **đã tồn tại** ở Bài 1–16: **bỏ qua**, tuyệt đối không tạo thẻ trùng và không sửa thẻ cũ. Ghi số lượng thêm mới / bỏ qua vào báo cáo QA mục 5.5.

### 1.1. 20 thẻ động từ trọng tâm §10 + 11 (`verbs_db.js`)
Cột "Chia" liệt kê 6 ngôi theo thứ tự **ich / du / er·sie·es / wir / ihr / sie·Sie**.
| STT | Động từ | Nghĩa | Chia (6 ngôi) | Perfekt | Ví dụ (🔊) | Dịch ví dụ |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | **tragen** | mặc, đeo, mang | trage / trägst / trägt / tragen / tragt / tragen | hat getragen | „Anna trägt heute eine blaue Bluse.“ | Hôm nay Anna mặc một chiếc áo sơ mi nữ màu xanh dương. |
| 2 | **kaufen** | mua | kaufe / kaufst / kauft / kaufen / kauft / kaufen | hat gekauft | „Wir kaufen einen neuen Kühlschrank.“ | Chúng tôi mua một chiếc tủ lạnh mới. |
| 3 | **verkaufen** | bán | verkaufe / verkaufst / verkauft / verkaufen / verkauft / verkaufen | hat verkauft | „Er verkauft sein altes Fahrrad.“ | Anh ấy bán chiếc xe đạp cũ của anh ấy. |
| 4 | **mieten** | thuê | miete / mietest / mietet / mieten / mietet / mieten | hat gemietet | „Welche Wohnung möchten Sie mieten?“ | Ngài muốn thuê căn hộ nào? |
| 5 | **finden** | thấy, cảm thấy; tìm thấy | finde / findest / findet / finden / findet / finden | hat gefunden | „Ich finde diesen Mantel sehr schön.“ | Tôi thấy chiếc áo khoác dài này rất đẹp. |
| 6 | **nehmen** | lấy, chọn, dùng | nehme / nimmst / nimmt / nehmen / nehmt / nehmen | hat genommen | „Das ist egal, ich nehme diesen Pullover.“ | Sao cũng được, tôi lấy chiếc áo len này. |
| 7 | **suchen** | tìm kiếm | suche / suchst / sucht / suchen / sucht / suchen | hat gesucht | „Wir suchen ein modernes Haus im Stadtzentrum.“ | Chúng tôi tìm một ngôi nhà hiện đại ở trung tâm thành phố. |
| 8 | **besuchen** | thăm, tham quan | besuche / besuchst / besucht / besuchen / besucht / besuchen | hat besucht | „Heute besuche ich ein altes Museum.“ | Hôm nay tôi tham quan một bảo tàng cổ. |
| 9 | **mögen** | thích | mag / magst / mag / mögen / mögt / mögen | hat gemocht | „Welches Mädchen mag er in der Schule?“ | Anh ấy thích cô gái nào ở trường? |
| 10 | **möchten** | muốn (lịch sự) | möchte / möchtest / möchte / möchten / möchtet / möchten | *(dùng wollen)* | „Ich möchte ein grünes Kleid kaufen.“ | Tôi muốn mua một chiếc đầm màu xanh lá. |
| 11 | **sprechen** | nói (ngôn ngữ) | spreche / sprichst / spricht / sprechen / sprecht / sprechen | hat gesprochen | „Welche Sprachen sprichst du?“ | Bạn nói những ngôn ngữ nào? |
| 12 | **schauen** | xem, nhìn | schaue / schaust / schaut / schauen / schaut / schauen | hat geschaut | „Welchen Film schaust du gern?“ | Bạn thích xem bộ phim nào? |
| 13 | **probieren** | nếm thử, thử | probiere / probierst / probiert / probieren / probiert / probieren | hat probiert | „Sie probiert einen leckeren Kuchen.“ | Cô ấy nếm thử một chiếc bánh ngọt ngon. |
| 14 | **anprobieren** | thử (quần áo, giày) | probiere … an / probierst … an / probiert … an / probieren … an / probiert … an / probieren … an | hat anprobiert | „Darf ich diese rote Jacke anprobieren?“ | Tôi có thể thử chiếc áo khoác đỏ này không? |
| 15 | **vergleichen** | so sánh | vergleiche / vergleichst / vergleicht / vergleichen / vergleicht / vergleichen | hat verglichen | „Wir vergleichen zwei günstige Handys.“ | Chúng tôi so sánh hai chiếc điện thoại giá phải chăng. |
| 16 | **bevorzugen** | ưa chuộng hơn | bevorzuge / bevorzugst / bevorzugt / bevorzugen / bevorzugt / bevorzugen | hat bevorzugt | „Mein Vater bevorzugt dunklen Kaffee.“ | Bố tôi ưa chuộng cà phê đậm hơn. |
| 17 | **empfehlen** | gợi ý, khuyên dùng | empfehle / empfiehlst / empfiehlt / empfehlen / empfehlt / empfehlen | hat empfohlen | „Der Verkäufer empfiehlt diesen warmen Schal.“ | Người bán hàng gợi ý chiếc khăn quàng ấm này. |
| 18 | **brauchen** | cần | brauche / brauchst / braucht / brauchen / braucht / brauchen | hat gebraucht | „Im Winter brauche ich warme Stiefel.“ | Vào mùa đông tôi cần những đôi bốt ấm. |
| 19 | **bestellen** | đặt hàng, gọi món | bestelle / bestellst / bestellt / bestellen / bestellt / bestellen | hat bestellt | „Sie bestellt eine heiße Suppe.“ | Cô ấy gọi một món súp nóng. |
| 20 | **gefallen** | làm hài lòng (thích) | gefalle / gefällst / gefällt / gefallen / gefallt / gefallen | hat gefallen | „Dieses weiße Hemd gefällt mir am besten.“ | Chiếc áo sơ mi trắng này làm tôi hài lòng nhất. |

### 1.2. 50 thẻ danh từ trọng tâm (`lexikon_db.js`) — 2 chủ đề × 25 thẻ

#### Chủ đề A: Quần áo, phụ kiện & đồ dùng mua sắm (25 thẻ)
| STT | Mạo từ + Danh từ | Số nhiều | Nghĩa | Ví dụ (🔊) | Dịch ví dụ |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 1 | **der Rock** | die Röcke | chân váy | „Sie kauft einen roten Rock.“ | Cô ấy mua một chiếc chân váy màu đỏ. |
| 2 | **die Bluse** | die Blusen | áo sơ mi nữ | „Anna trägt eine blaue Bluse.“ | Anna mặc một chiếc áo sơ mi nữ màu xanh dương. |
| 3 | **das Kleid** | die Kleider | chiếc đầm, váy liền | „Ich möchte ein grünes Kleid kaufen.“ | Tôi muốn mua một chiếc đầm màu xanh lá. |
| 4 | **der Schuh** | die Schuhe | chiếc giày | „Im Geschäft sehe ich rote Schuhe.“ | Trong cửa hàng tôi thấy những đôi giày màu đỏ. |
| 5 | **die Hose** | die Hosen | chiếc quần dài | „Diese schwarze Hose ist sehr bequem.“ | Chiếc quần đen này rất thoải mái. |
| 6 | **das Hemd** | die Hemden | áo sơ mi nam | „Er trägt ein weißes Hemd.“ | Anh ấy mặc một chiếc áo sơ mi màu trắng. |
| 7 | **die Jacke** | die Jacken | áo khoác ngắn | „Welche Jacke findest du wärmer?“ | Bạn thấy chiếc áo khoác nào ấm hơn? |
| 8 | **der Mantel** | die Mäntel | áo khoác dài, áo măng-tô | „Lukas braucht einen warmen Mantel.“ | Lukas cần một chiếc áo khoác dài ấm áp. |
| 9 | **der Pullover** | die Pullover | áo len chui đầu | „Ich nehme diesen blauen Pullover.“ | Tôi lấy chiếc áo len màu xanh dương này. |
| 10 | **das T-Shirt** | die T-Shirts | áo thun, áo phông | „Mia kauft ein buntes T-Shirt.“ | Mia mua một chiếc áo thun nhiều màu. |
| 11 | **die Mütze** | die Mützen | mũ len | „Welche Mütze ist am billigsten?“ | Chiếc mũ len nào rẻ nhất? |
| 12 | **der Schal** | die Schals | khăn quàng cổ | „Ich kaufe einen grauen Schal.“ | Tôi mua một chiếc khăn quàng màu xám. |
| 13 | **die Brille** | die Brillen | cặp kính mắt | „Welche Brille findest du besser?“ | Bạn thấy cặp kính nào đẹp hơn? |
| 14 | **die Tasche** | die Taschen | túi xách | „Diese Tasche ist kleiner als meine.“ | Chiếc túi này nhỏ hơn chiếc của tôi. |
| 15 | **der Rucksack** | die Rucksäcke | ba lô | „Welchen Rucksack nimmst du für die Reise?“ | Bạn mang chiếc ba lô nào cho chuyến đi? |
| 16 | **der Kühlschrank** | die Kühlschränke | tủ lạnh | „Welchen Kühlschrank finden Sie moderner?“ | Ngài thấy chiếc tủ lạnh nào hiện đại hơn? |
| 17 | **der Fernseher** | die Fernseher | chiếc tivi | „Wir kaufen einen großen Fernseher.“ | Chúng tôi mua một chiếc tivi lớn. |
| 18 | **das Handy** | die Handys | điện thoại di động | „Dieses Handy ist teurer als mein altes.“ | Chiếc điện thoại này đắt hơn chiếc cũ của tôi. |
| 19 | **der Laptop** | die Laptops | máy tính xách tay | „Er sucht einen schnellen Laptop.“ | Anh ấy tìm một chiếc laptop chạy nhanh. |
| 20 | **der Ring** | die Ringe | chiếc nhẫn | „Sie trägt einen kleinen Ring.“ | Cô ấy đeo một chiếc nhẫn nhỏ. |
| 21 | **die Kette** | die Ketten | dây chuyền | „Welche Kette gefällt dir am meisten?“ | Bạn thích sợi dây chuyền nào nhất? |
| 22 | **der Hut** | die Hüte | chiếc mũ vành | „Felix trägt einen braunen Hut.“ | Felix đội một chiếc mũ màu nâu. |
| 23 | **der Stiefel** | die Stiefel | đôi ủng, giày bốt | „Ich brauche keine teuren Stiefel.“ | Tôi không cần những đôi bốt đắt tiền. |
| 24 | **die Socke** | die Socken | chiếc tất, vớ | „Sie kauft warme Socken für den Winter.“ | Cô ấy mua những đôi tất ấm cho mùa đông. |
| 25 | **das Geschenk** | die Geschenke | món quà | „Lena kauft ein schönes Geschenk.“ | Lena mua một món quà đẹp. |

#### Chủ đề B: Ẩm thực, giáo dục, nhà ở & giải trí (25 thẻ)
| STT | Mạo từ + Danh từ | Số nhiều | Nghĩa | Ví dụ (🔊) | Dịch ví dụ |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 26 | **der Käse** | nur Sg. | phô mai | „Welchen Käse möchten Sie kaufen?“ | Ngài muốn mua loại phô mai nào? |
| 27 | **der Kuchen** | die Kuchen | bánh ngọt | „Sie isst einen kleinen Kuchen.“ | Cô ấy ăn một chiếc bánh ngọt nhỏ. |
| 28 | **der Kamillentee** | nur Sg. | trà hoa cúc | „Er trinkt am liebsten Kamillentee.“ | Anh ấy thích uống trà hoa cúc nhất. |
| 29 | **das Gemüse** | nur Sg. | rau củ | „Ich esse viel Gemüse.“ | Tôi ăn nhiều rau củ. |
| 30 | **der Weißkohl** | nur Sg. | bắp cải trắng | „Am meisten mag ich Weißkohl.“ | Tôi thích ăn bắp cải trắng nhất. |
| 31 | **die Traube** | die Trauben | quả nho | „Meine Schwester isst gern Trauben.“ | Chị gái tôi thích ăn nho. |
| 32 | **der Apfel** | die Äpfel | quả táo | „Ich esse lieber Äpfel als Bananen.“ | Tôi thích ăn táo hơn chuối. |
| 33 | **die Banane** | die Bananen | quả chuối | „Diese gelben Bananen sind sehr süß.“ | Những quả chuối vàng này rất ngọt. |
| 34 | **der Saft** | die Säfte | nước ép | „Ich trinke lieber Saft als Cola.“ | Tôi thích uống nước ép hơn nước ngọt có ga. |
| 35 | **die Schokolade** | die Schokoladen | sô-cô-la | „Kinder essen am liebsten Schokolade.“ | Trẻ em thích ăn sô-cô-la nhất. |
| 36 | **das Buch** | die Bücher | quyển sách | „Welches Buch möchte er lesen?“ | Anh ấy muốn đọc quyển sách nào? |
| 37 | **der Comic** | die Comics | truyện tranh | „Ich lese lieber Bücher als Comics.“ | Tôi thích đọc sách hơn truyện tranh. |
| 38 | **die Sprache** | die Sprachen | ngôn ngữ | „Welche Sprache spricht man in Frankreich?“ | Ở Pháp người ta nói ngôn ngữ nào? |
| 39 | **die Klasse** | die Klassen | lớp học | „In meiner Klasse lernt Tam am besten.“ | Trong lớp tôi thì Tâm học giỏi nhất. |
| 40 | **die Tafel** | die Tafeln | cái bảng (đen/trắng) | „Welche Tafel ist kaputt?“ | Cái bảng nào bị hỏng? |
| 41 | **das Mädchen** | die Mädchen | cô gái, cô bé | „Welches Mädchen mag er in der Schule?“ | Anh ấy thích cô gái nào ở trường? |
| 42 | **der Hund** | die Hunde | con chó | „Er hat einen braunen Hund gekauft.“ | Anh ấy đã mua một con chó màu nâu. |
| 43 | **die Katze** | die Katzen | con mèo | „Wir haben eine kleine Katze.“ | Chúng tôi có một con mèo nhỏ. |
| 44 | **das Haus** | die Häuser | ngôi nhà | „Wir suchen ein modernes Haus.“ | Chúng tôi tìm một ngôi nhà hiện đại. |
| 45 | **das Stadtzentrum** | die Stadtzentren | trung tâm thành phố | „Die Wohnung liegt im Stadtzentrum.“ | Căn hộ nằm ở trung tâm thành phố. |
| 46 | **das Museum** | die Museen | viện bảo tàng | „Heute besuche ich ein altes Museum.“ | Hôm nay tôi tham quan một viện bảo tàng cổ. |
| 47 | **die Wohnung** | die Wohnungen | căn hộ | „Welche Wohnung möchten Sie mieten?“ | Ngài muốn thuê căn hộ nào? |
| 48 | **der Film** | die Filme | bộ phim | „Welchen Film schaust du gern?“ | Bạn thích xem bộ phim nào? |
| 49 | **das Restaurant** | die Restaurants | nhà hàng | „Dieses Restaurant ist am besten.“ | Nhà hàng này là ngon nhất. |
| 50 | **der Urlaub** | nur Sg. | kỳ nghỉ phép | „Wir planen einen langen Urlaub.“ | Chúng tôi lên kế hoạch cho một kỳ nghỉ dài. |

---

## PHẦN 2: LÝ THUYẾT (TRANG "LÝ THUYẾT & NGỮ PHÁP") — CHUYÊN SÂU 4 CHỦ ĐIỂM

> **Nguyên tắc hiển thị:** Giữ nguyên layout của Bài 14 & Bài 16 (Dark/Light mode, đầu trang có huy hiệu + tiêu đề + 4 pill chủ điểm, 8 học phần đánh số, 6 sơ đồ SVG tương tác `V1–V6`, lưới 50 thẻ từ vựng có bộ lọc `Tất cả / der / die / das / nur Sg.` và ẩn bộ lọc rỗng, thẻ hoàn thành lý thuyết ở cuối trang). Mọi câu tiếng Đức đều có nút 🔊 và dòng dịch tiếng Việt chính xác.

---

### HỌC PHẦN 1: SO SÁNH HƠN (`KOMPARATIV`) & SO SÁNH BẰNG

#### 1.1. Cấu trúc so sánh bằng và so sánh hơn
| Loại so sánh | Công thức | Ý nghĩa | Ví dụ (🔊) | Dịch |
| :--- | :--- | :--- | :--- | :--- |
| **So sánh bằng** | **`so + Positiv + wie`** | … như … | „Mein Zimmer ist **so groß wie** dein Zimmer.“ | Phòng của tôi rộng bằng phòng của bạn. |
| **So sánh hơn** | **`Komparativ + als`** | … hơn … | „Der Zug ist **schneller als** der Bus.“ | Tàu hỏa nhanh hơn xe buýt. |

* 🔑 **Ghi nhớ vàng:** Bằng dùng **`so … wie`**, Hơn dùng **`-er + als`**. Tuyệt đối không nhầm *„schneller wie“* (sai chuẩn ngữ pháp viết).

#### 1.2. Cách thành lập Komparativ
1. **Quy tắc chung:** `Tính từ gốc + -er`
   - `schnell → schneller` · `klein → kleiner` · `billig → billiger` · `schön → schöner` · `modern → moderner` · `interessant → interessanter`
2. **Nhóm 1 âm tiết thêm Umlaut (`a→ä, o→ö, u→ü`):**
   - `alt → älter` · `groß → größer` · `jung → jünger` · `kalt → kälter` · `warm → wärmer` · `lang → länger` · `kurz → kürzer` · `stark → stärker` · `klug → klüger`
3. **Nhóm tận cùng `-el` hoặc `-er` (rơi chữ `e` trước `l/r`):**
   - `dunkel → dunkler` (không viết *dunkeler*)
   - `teuer → teurer` (không viết *teuerer*)
4. **Nhóm BẤT QUY TẮC (trọng tâm bảng giảng §10+11):**
   | Positiv | Komparativ | Nghĩa so sánh hơn | Ví dụ (🔊) | Dịch |
   | :--- | :--- | :--- | :--- | :--- |
   | **viel** (nhiều) | **mehr** | nhiều hơn | „Lukas liest **mehr** Bücher **als** sein Bruder.“ | Lukas đọc nhiều sách hơn anh trai của cậu ấy. |
   | **gut** (tốt, giỏi) | **besser** | tốt hơn, giỏi hơn | „Quynh lernt **besser** Deutsch **als** Manh.“ | Quỳnh học tiếng Đức giỏi hơn Mạnh. |
   | **gern** (thích) | **lieber** | thích … hơn | „Ich lese **lieber** Bücher **als** Comics.“ | Tôi thích đọc sách hơn truyện tranh. |
   | **hoch** (cao) ⭐ | **höher** | cao hơn | „Dieser Berg ist **höher als** jener.“ | Ngọn núi này cao hơn ngọn núi kia. |
   | **nah** (gần) ⭐ | **näher** | gần hơn | „Der Supermarkt ist **näher als** der Bahnhof.“ | Siêu thị gần hơn nhà ga. |

#### 1.3. Phân biệt `gut` và `gern` (rất dễ nhầm khi dịch từ tiếng Việt)
* **`gut / besser`**: đánh giá **chất lượng, năng lực** (*tốt, giỏi, ngon*). Ví dụ: *„Sie lernt **gut**, aber er lernt **besser**.“* (Cô ấy học giỏi, nhưng anh ấy học giỏi hơn.)
* **`gern / lieber`**: diễn tả **sở thích làm một hành động** (luôn đi kèm động từ: `essen, trinken, lesen, schauen, spielen…`). Ví dụ: *„Ich esse **gern** Äpfel.“* (Tôi thích ăn táo.) → *„Ich esse **lieber** Äpfel **als** Trauben.“* (Tôi thích ăn táo hơn nho.)

#### 1.4. 8 lỗi hay gặp ở Komparativ (Sai ❌ → Đúng ✅)
| # | Sai ❌ | Đúng ✅ | Lý do |
| :-: | :--- | :--- | :--- |
| 1 | *Ich lese **gern** Bücher als Comics.* *(lỗi bảng giảng)* | *Ich lese **lieber** Bücher als Comics.* | So sánh hơn với `als` bắt buộc dùng Komparativ `lieber`. |
| 2 | *Er lernt **mehr gut** als ich.* | *Er lernt **besser** als ich.* | Không ghép `mehr + tính từ`; `gut` bất quy tắc thành `besser`. |
| 3 | *Berlin ist größer **wie** Köln.* | *Berlin ist größer **als** Köln.* | So sánh hơn dùng `als`; `wie` chỉ dùng cho so sánh bằng. |
| 4 | *Mein Haus ist **großer** als dein Haus.* | *Mein Haus ist **größer** als dein Haus.* | `groß` thêm Umlaut `o → ö`. |
| 5 | *Diese Jacke ist **teuerer** als der Rock.* | *Diese Jacke ist **teurer** als der Rock.* | `teuer` bỏ chữ `e` trước `r`. |
| 6 | *Das Zimmer ist **dunkeler**.* | *Das Zimmer ist **dunkler**.* | `dunkel` bỏ chữ `e` trước `l`. |
| 7 | *Er hat **vieler** Bücher als ich.* | *Er hat **mehr** Bücher als ich.* | `viel` bất quy tắc thành `mehr` (không chia đuôi). |
| 8 | *Der Turm ist **hocher** als das Haus.* | *Der Turm ist **höher** als das Haus.* | `hoch` bỏ `c` và thêm Umlaut → `höher`. |

---

### HỌC PHẦN 2: SO SÁNH NHẤT (`SUPERLATIV`)

#### 2.1. Công thức Superlativ (dạng vị ngữ / trạng ngữ ở A1)
* **Công thức chung:** **`am + Tính từ + -sten`**
  - `schnell → am schnellsten` · `klein → am kleinsten` · `schön → am schönsten` · `teuer → am teuersten` · `dunkel → am dunkelsten`
* **Quy tắc thêm `-esten`:** Khi tính từ kết thúc bằng **`-t, -d, -s, -ß, -z, -x, -sch`** → thêm **`-esten`** để dễ phát âm:
  - `alt → am ältesten` · `kalt → am kältesten` · `kurz → am kürzesten` · `heiß → am heißesten` · `bunt → am buntesten` · `interessant → am interessantesten` · `leicht → am leichtesten` · `neu → am neuesten`
* ⚠️ **NGOẠI LỆ VÀNG:** **`groß → am größten`** (KHÔNG thêm `e`, không viết *am größesten*!).
* **Nhóm BẤT QUY TẮC trọng tâm:**
  - `viel → mehr →` **`am meisten`** (nhiều nhất)
  - `gut → besser →` **`am besten`** (tốt nhất, giỏi nhất)
  - `gern → lieber →` **`am liebsten`** (thích nhất)
  - `hoch → höher →` **`am höchsten`** (cao nhất — lấy lại `ch`!)
  - `nah → näher →` **`am nächsten`** (gần nhất)

#### 2.2. Bảng tổng hợp 3 bậc của 20 tính từ / trạng từ A1 thường gặp nhất
| Positiv | Komparativ | Superlativ | Nghĩa | Nhóm |
| :--- | :--- | :--- | :--- | :--- |
| **viel** | **mehr** | **am meisten** | nhiều | Bất quy tắc |
| **gut** | **besser** | **am besten** | tốt, giỏi | Bất quy tắc |
| **gern** | **lieber** | **am liebsten** | thích | Bất quy tắc |
| **hoch** | **höher** | **am höchsten** | cao | Bất quy tắc |
| **nah** | **näher** | **am nächsten** | gần | Bất quy tắc |
| **groß** | **größer** | **am größten** | to, lớn | Umlaut + ngoại lệ `-ten` |
| **alt** | **älter** | **am ältesten** | cũ, già | Umlaut + `-esten` |
| **kalt** | **kälter** | **am kältesten** | lạnh | Umlaut + `-esten` |
| **kurz** | **kürzer** | **am kürzesten** | ngắn | Umlaut + `-esten` |
| **warm** | **wärmer** | **am wärmsten** | ấm | Umlaut |
| **jung** | **jünger** | **am jüngsten** | trẻ | Umlaut |
| **lang** | **länger** | **am längsten** | dài | Umlaut |
| **stark** | **stärker** | **am stärksten** | mạnh | Umlaut |
| **teuer** | **teurer** | **am teuersten** | đắt | Rơi `e` ở Komp. |
| **dunkel** | **dunkler** | **am dunkelsten** | tối | Rơi `e` ở Komp. |
| **schnell** | **schneller** | **am schnellsten** | nhanh | Quy tắc |
| **klein** | **kleiner** | **am kleinsten** | nhỏ | Quy tắc |
| **billig / günstig** | **billiger / günstiger** | **am billigsten / am günstigsten** | rẻ / phải chăng | Quy tắc |
| **schön** | **schöner** | **am schönsten** | đẹp | Quy tắc |
| **interessant** | **interessanter** | **am interessantesten** | thú vị | Thêm `-esten` |

#### 2.3. Phân tích 7 câu trên bảng giảng §10 + 11 (đã chuẩn hóa câu 1 & câu 3)
| # | Tiếng Việt | Câu Đức chuẩn (🔊) | Chủ điểm | Ghi chú |
| :-: | :--- | :--- | :--- | :--- |
| 1 | Tôi thích đọc sách hơn truyện tranh. | „Ich lese **lieber** Bücher **als** Comics.“ | Komparativ (`gern`) | ⚠️ Đã sửa từ `*gern ... als*` trên bảng giảng. |
| 2 | Tôi thích ăn táo, và chị gái tôi thích ăn nho. | „Ich esse **gern** Äpfel und meine Schwester isst **gern** Trauben.“ | Positiv (`gern`) | Hai sở thích ngang nhau, chưa so sánh hơn. |
| 3 | Anh ấy thích uống trà, và thích nhất trà cúc. | „Er trinkt **gern** Tee und **am liebsten** Kamillentee.“ | Positiv + Superlativ | ⚠️ Sửa chính tả `Kamilentee` → **`Kamillentee`**. |
| 4 | Trong lớp tôi thì Tâm học giỏi nhất. | „In meiner Klasse lernt Tam **am besten**.“ | Superlativ (`gut`) | Đảo trạng ngữ đầu câu → `lernt` vị trí 2. |
| 5 | Quỳnh học giỏi tiếng Đức hơn Mạnh. | „Quynh lernt **besser** Deutsch **als** Manh.“ | Komparativ (`gut`) | `besser … als`. |
| 6 | Cô ấy học giỏi, nhưng anh ấy học giỏi hơn. | „Sie lernt **gut**, aber er lernt **besser**.“ | Positiv + Komparativ | Đối chiếu `gut` vs `besser`. |
| 7 | Tôi ăn nhiều rau, nhiều nhất là bắp cải. | „Ich esse **viel** Gemüse, **am meisten** Weißkohl.“ | Positiv + Superlativ | `viel → am meisten`. |

#### 2.4. 8 lỗi hay gặp ở Superlativ (Sai ❌ → Đúng ✅)
| # | Sai ❌ | Đúng ✅ | Lý do |
| :-: | :--- | :--- | :--- |
| 1 | *Sie lernt **besten**.* | *Sie lernt **am besten**.* | Thiếu `am` trước dạng `-sten`. |
| 2 | *Ich trinke **am mehrsten** Wasser.* | *Ich trinke **am meisten** Wasser.* | `viel → am meisten`, không có `am mehrsten`. |
| 3 | *Er kocht **am gutsten**.* | *Er kocht **am besten**.* | `gut → am besten`. |
| 4 | *Ich esse **am gernsten** Pizza.* | *Ich esse **am liebsten** Pizza.* | `gern → am liebsten`. |
| 5 | *Mein Zimmer ist **am größesten**.* | *Mein Zimmer ist **am größten**.* | Ngoại lệ `groß`: chỉ thêm `-ten`. |
| 6 | *Im Januar ist es **am kaltsten**.* | *Im Januar ist es **am kältesten**.* | Thiếu Umlaut `ä` và thiếu `e` sau `-t`. |
| 7 | *Dieser Baum ist **am höhsten**.* | *Dieser Baum ist **am höchsten**.* | Superlativ của `hoch` giữ nguyên `ch` → `am höchsten`. |
| 8 | *Das Auto ist **am teursten**.* | *Das Auto ist **am teuersten**.* | Chỉ rơi `e` ở Komparativ (`teurer`); Superlativ giữ `teuer` → `am teuersten`. |

---

### HỌC PHẦN 3: ĐẠI TỪ NGHI VẤN `welch-` & ĐẠI TỪ CHỈ ĐỊNH `dies-` (NOMINATIV & AKKUSATIV)

#### 3.1. Chức năng và hai cách sử dụng
* **`welch-`** (*nào? / cái nào?*) dùng trong câu hỏi để yêu cầu người nghe **chọn ra một đối tượng cụ thể** trong một nhóm.
* **`dies-`** (*này / cái này*) dùng để **chỉ đích danh** đối tượng đang ở gần hoặc vừa được nhắc tới.
* Cả hai đều có **2 cách dùng**, và **đuôi chia hoàn toàn giống nhau** ở trình độ A1:
  1. **Đứng trước danh từ (`Artikelwort`):** *„**Welchen** Käse möchten Sie kaufen?“* · *„Ich kaufe **diesen** Käse.“*
  2. **Đứng một mình thay thế danh từ (`Pronomen`):** *„**Diesen** oder **diesen**?“* · *„Ich nehme **diesen**.“* · *„**Welcher** ist günstiger?“*

#### 3.2. Bảng chia đầy đủ Nominativ (C1) ↔ Akkusativ (C4)
> 🔑 **Mẹo nhớ siêu nhanh:** Đuôi của `welch-` và `dies-` **chép nguyên đuôi của mạo từ xác định `der / den / die / das`**! Chỉ **giống đực (m)** đổi từ `-er` sang `-en` khi chuyển sang Akkusativ.

| Giống / Số | Mạo từ Nom | `welch-` (Nom) | `dies-` (Nom) | Mạo từ **Akk** | `welch-` (**Akk**) | `dies-` (**Akk**) |
| :--- | :---: | :--- | :--- | :---: | :--- | :--- |
| **m** (đực) | `der` | **welcher** | **dieser** | **`den`** | **welchen** | **diesen** |
| **f** (cái) | `die` | **welche** | **diese** | `die` | **welche** | **diese** |
| **n** (trung) | `das` | **welches** | **dieses** | `das` | **welches** | **dieses** |
| **PL** (số nhiều) | `die` | **welche** | **diese** | `die` | **welche** | **diese** |

#### 3.3. Cách phân biệt Nominativ và Akkusativ khi chia `welch-` / `dies-`
* **Bước 1:** Xác định **giống và số** của danh từ (ví dụ: `der Kühlschrank` = m, `die Tasche` = f, `das Buch` = n, `die Sprachen` = PL).
* **Bước 2:** Xác định **chức năng** của cụm danh từ đó trong câu:
  - Là **chủ ngữ** (thường đi với `sein` — *ist, sind*, hoặc `gefallen`) → **Nominativ**: *„**Welche** Tafel ist kaputt?“* · *„**Welcher** Kühlschrank ist günstiger?“*
  - Là **tân ngữ trực tiếp** (đi sau các động từ ngoại động: `kaufen, finden, nehmen, mögen, möchten, lesen, schauen, mieten, sprechen, suchen, tragen…`) → **Akkusativ**: *„**Welchen** Kühlschrank findest du besser?“* · *„Ich nehme **diesen**.“*

#### 3.4. Phân tích hội thoại & 7 câu dịch trên bảng giảng §10 + 11 (đã chuẩn hóa chính tả)
* **Hội thoại mẫu (🔊):**
  - A: *„**Welchen** Kühlschrank findest du besser? **Diesen** oder **diesen**?“* (Bạn thấy chiếc tủ lạnh nào tốt hơn? Chiếc này hay chiếc này?) → `finden` + Akk, `der Kühlschrank` (m) → `welchen / diesen`.
  - B: *„Ich finde **diesen** besser. Aber **welcher** ist günstiger?“* (Mình thấy chiếc này tốt hơn. Nhưng chiếc nào rẻ hơn?) → vế 1: `finden` + Akk (`diesen`); vế 2: chủ ngữ của `ist` → Nom (`welcher`).
  - A: *„Das ist egal. Ich nehme **diesen**.“* (Sao cũng được. Mình lấy chiếc này.) → `nehmen` + Akk (`diesen`).

| # | Tiếng Việt | Câu Đức chuẩn (🔊) | Danh từ (giống) | Cách | Dạng `welch-` |
| :-: | :--- | :--- | :--- | :---: | :--- |
| 1 | Bạn nói những ngôn ngữ nào? | „**Welche** Sprachen sprichst du?“ | `die Sprachen` (PL) | Akk | welche |
| 2 | Ở Pháp người ta nói ngôn ngữ nào? | „**Welche** Sprache spricht man in Frankreich?“ | `die Sprache` (f) | Akk | welche |
| 3 | Anh ấy thích cô gái nào ở trường? | „**Welches** Mädchen mag er in der Schule?“ | `das Mädchen` (n) | Akk | welches |
| 4 | Cái bảng đen nào thì hỏng? | „**Welche** Tafel ist kaputt?“ | `die Tafel` (f) | Nom | welche |
| 5 | Anh ấy muốn đọc quyển sách nào? | „**Welches** Buch möchte er lesen?“ | `das Buch` (n) | Akk | welches |
| 6 | Bạn thích xem bộ phim nào? | „**Welchen** Film schaust du gern?“ | `der Film` (m) | Akk | welchen |
| 7 | Ngài muốn thuê căn hộ nào? | „**Welche** Wohnung möchten Sie mieten?“ | `die Wohnung` (f) | Akk | welche |

#### 3.5. 8 lỗi hay gặp với `welch-` / `dies-` (Sai ❌ → Đúng ✅)
| # | Sai ❌ | Đúng ✅ | Lý do |
| :-: | :--- | :--- | :--- |
| 1 | ***Welcher** Film schaust du gern?* | ***Welchen** Film schaust du gern?* | `du` là chủ ngữ; `der Film` là tân ngữ Akk → `welchen`. |
| 2 | *Ich nehme **dieser**.* (nói về `der Käse`) | *Ich nehme **diesen**.* | Sau `nehmen` là Akk; `der Käse` (m) → `diesen`. |
| 3 | ***Welchen** Kühlschrank ist besser?* | ***Welcher** Kühlschrank ist besser?* | `der Kühlschrank` là chủ ngữ của `ist` → Nom → `welcher`. |
| 4 | ***Welche** Mädchen mag er?* | ***Welches** Mädchen mag er?* | `das Mädchen` là giống trung (đuôi `-chen`) → `welches`. |
| 5 | ***Welches** Buch ist gut? — Ich kaufe **dieser**.* | *… — Ich kaufe **dieses**.* | `das Buch` là giống trung → đại từ thay thế là `dieses`. |
| 6 | ***Welcher** Sprachen sprichst du?* | ***Welche** Sprachen sprichst du?* | `die Sprachen` là số nhiều → `welche`. |
| 7 | *Er kauft **diese** Pullover.* (1 chiếc) | *Er kauft **diesen** Pullover.* | `der Pullover` số ít giống đực, Akk → `diesen`. |
| 8 | *Welchen Käse möchten Sie? **diesen**?* | *… **Diesen**?* | Sau dấu `?` phải viết hoa chữ cái đầu. |

---

### HỌC PHẦN 4: CHIA TÍNH TỪ Ở AKKUSATIV (`ADJEKTIVE IM AKKUSATIV`)

#### 4.1. Khi nào tính từ phải chia đuôi?
* **Tính từ vị ngữ** (đứng **sau** động từ `sein / werden / bleiben`): **KHÔNG chia đuôi**.
  - Ví dụ: *„Das Kleid ist **grün**.“* · *„Die Schuhe sind **rot**.“*
* **Tính từ bổ ngữ** (đứng **trước danh từ**): **BẮT BUỘC chia đuôi** theo **cách (Akk)**, **giống/số của danh từ**, và **loại mạo từ đứng trước nó**.

#### 4.2. Bảng chia tính từ ở Akkusativ với mạo từ bất định `ein / kein / mein` & không mạo từ số nhiều (trọng tâm bảng giảng §10+11)
| Giống / Số | Mạo từ Akk | Đuôi tính từ | Cụm mẫu bảng giảng (🔊) | Dịch |
| :--- | :--- | :---: | :--- | :--- |
| **m** (đực) | `einen / keinen / meinen` | **`-en`** | „**einen roten** Rock“ | một chiếc chân váy màu đỏ |
| **f** (cái) | `eine / keine / meine` | **`-e`** | „**eine rote** Bluse“ | một chiếc áo sơ mi nữ màu đỏ |
| **n** (trung) | `ein / kein / mein` | **`-es`** | „**ein rotes** Kleid“ | một chiếc đầm màu đỏ |
| **PL** (không mạo từ) | *(không có)* | **`-e`** | „**rote** Schuhe“ | những đôi giày màu đỏ |

> 🔑 **Mẹo nhớ siêu dễ (quy tắc "Mạo từ đã lộ giống hay chưa?"):**
> - Giống **đực** Akk: `einen` đã đổi sang `-en` → tính từ đi theo **`-en`** (`einen roten Rock`).
> - Giống **cái** Akk: `eine` kết thúc bằng `-e` → tính từ đi theo **`-e`** (`eine rote Bluse`).
> - Giống **trung** Akk: `ein` **chưa** lộ chữ `s` của `das` → tính từ phải gánh đuôi **`-es`** (`ein rotes Kleid`).
> - **Số nhiều không mạo từ**: chưa có `die` → tính từ gánh đuôi **`-e`** (`rote Schuhe`).

#### 4.3. Mở rộng chuẩn A1: Chia tính từ ở Akkusativ sau mạo từ xác định (`den / die / das`, `dies-`, `welch-`) và phủ định/sở hữu số nhiều (`keine / meine`)
| Giống / Số | Sau `den / die / das` · `dies-` · `welch-` | Đuôi | Ví dụ (🔊) |
| :--- | :--- | :---: | :--- |
| **m** (đực) | `den / diesen / welchen` | **`-en`** | „Ich nehme **diesen blauen** Pullover.“ |
| **f** (cái) | `die / diese / welche` | **`-e`** | „Sie kauft **die weiße** Bluse.“ |
| **n** (trung) | `das / dieses / welches` | **`-e`** | „Er trägt **das weiße** Hemd.“ |
| **PL** (có mạo từ) | `die / diese / welche / keine / meine` | **`-en`** | „Ich kaufe **die roten** Schuhe.“ / „Ich brauche **keine teuren** Stiefel.“ |

* ⚠️ **Điểm khác biệt cốt lõi cần nhớ:**
  - Giống trung: **`ein rotes Kleid`** (`-es`) ↔ **`das / dieses rote Kleid`** (`-e`).
  - Số nhiều: **`rote Schuhe`** (không mạo từ → `-e`) ↔ **`die / diese / keine roten Schuhe`** (có mạo từ → `-en`).
* ⚠️ **Lưu ý chính tả khi chia tính từ:**
  - `teuer` → `teure / teuren / teures` (rơi `e` trước `r`).
  - `dunkel` → `dunkle / dunklen / dunkles` (rơi `e` trước `l`).
  - `hoch` → `hohe / hohen / hohes` (bỏ `c` khi thêm đuôi).

#### 4.4. Phân tích 6 câu trên bảng giảng §10 + 11
| # | Tiếng Việt | Câu Đức chuẩn (🔊) | Danh từ (giống) | Cụm Akk |
| :-: | :--- | :--- | :--- | :--- |
| 1 | Tôi muốn mua một chiếc đầm màu xanh lá. | „Ich möchte **ein grünes Kleid** kaufen.“ | `das Kleid` (n) | `ein` + `-es` |
| 2 | Anh ấy đã mua một con chó màu nâu. | „Er hat **einen braunen Hund** gekauft.“ | `der Hund` (m) | `einen` + `-en` |
| 3 | Cô ấy ăn một chiếc bánh ngọt nhỏ. | „Sie isst **einen kleinen Kuchen**.“ | `der Kuchen` (m) | `einen` + `-en` |
| 4 | Anna mặc một chiếc áo sơ mi nữ màu xanh dương. | „Anna trägt **eine blaue Bluse**.“ | `die Bluse` (f) | `eine` + `-e` |
| 5 | Chúng tôi tìm một ngôi nhà hiện đại ở trung tâm thành phố. | „Wir suchen **ein modernes Haus** im Stadtzentrum.“ | `das Haus` (n) | `ein` + `-es` |
| 6 | Hôm nay tôi tham quan một viện bảo tàng cổ ở Đức. | „Heute besuche ich **ein altes Museum** in Deutschland.“ | `das Museum` (n) | `ein` + `-es` |

#### 4.5. 8 lỗi hay gặp ở Adjektive im Akkusativ (Sai ❌ → Đúng ✅)
| # | Sai ❌ | Đúng ✅ | Lý do |
| :-: | :--- | :--- | :--- |
| 1 | *Ich kaufe **ein rot Kleid**.* | *Ich kaufe **ein rotes Kleid**.* | Tính từ trước danh từ giống trung sau `ein` phải thêm `-es`. |
| 2 | *Er hat **einen braune Hund**.* | *Er hat **einen braunen Hund**.* | Giống đực Akk: `einen` + đuôi `-en`. |
| 3 | *Sie trägt **eine blauen Bluse**.* | *Sie trägt **eine blaue Bluse**.* | Giống cái Akk: `eine` + đuôi `-e`. |
| 4 | *Wir kaufen **das neues Auto**.* | *Wir kaufen **das neue Auto**.* | Sau `das` (mạo từ xác định), giống trung chỉ thêm `-e`. |
| 5 | *Ich brauche **keine neue Schuhe**.* | *Ich brauche **keine neuen Schuhe**.* | Sau `keine` (số nhiều có mạo từ), tính từ thêm `-en`. |
| 6 | *Er kauft **ein teueres Handy**.* | *Er kauft **ein teures Handy**.* | `teuer` rơi `e` trước `r` khi thêm đuôi → `teures`. |
| 7 | *Sie sucht **einen dunkelen Mantel**.* | *Sie sucht **einen dunklen Mantel**.* | `dunkel` rơi `e` trước `l` khi thêm đuôi → `dunklen`. |
| 8 | *Das Haus ist **modernes**.* | *Das Haus ist **modern**.* | Tính từ đứng sau `ist` (vị ngữ) KHÔNG chia đuôi. |

---

### HỌC PHẦN 5: TỔNG HỢP 4 CHỦ ĐIỂM TRONG NGỮ CẢNH MUA SẮM (BÀI ĐỌC TỔNG HỢP)

#### 5.1. Đoạn văn: *„Einkaufen im Kaufhaus“* (🔊)
> *„Am Samstag gehen Minh und seine Schwester Linh ins Kaufhaus. Linh sucht ein grünes Kleid und weiße Schuhe. Im ersten Stock sieht sie zwei Kleider. Sie fragt Minh: ‚Welches Kleid findest du schöner? Dieses oder dieses?‘ Minh sagt: ‚Ich finde das grüne Kleid besser. Es ist auch moderner als das blaue Kleid.‘ Danach kauft Minh einen warmen Mantel für den Winter. Er mag dunkle Farben am liebsten. Am Ende trinken sie im Café Tee. Minh trinkt gern grünen Tee, aber am liebsten trinkt er Kamillentee.“*
>
> **Dịch:** *„Vào thứ Bảy, Minh và em gái Linh đi trung tâm thương mại. Linh tìm một chiếc đầm màu xanh lá và những đôi giày màu trắng. Ở tầng một cô ấy thấy hai chiếc đầm. Cô hỏi Minh: ‚Anh thấy chiếc đầm nào đẹp hơn? Chiếc này hay chiếc này?‘ Minh nói: ‚Anh thấy chiếc đầm màu xanh lá đẹp hơn. Nó cũng hiện đại hơn chiếc đầm màu xanh dương.‘ Sau đó Minh mua một chiếc áo khoác dài ấm áp cho mùa đông. Cậu ấy thích các màu tối nhất. Cuối cùng họ uống trà ở quán cà phê. Minh thích uống trà xanh, nhưng cậu ấy thích nhất là trà hoa cúc.“*

#### 5.2. Bảng phân tích ngữ pháp đoạn văn
| Cụm trong đoạn | Chủ điểm | Giải thích |
| :--- | :--- | :--- |
| *ein grünes Kleid* | Adjektiv im Akk | `das Kleid` (n) sau `ein` → `-es`. |
| *weiße Schuhe* | Adjektiv im Akk | `die Schuhe` (PL) không mạo từ → `-e`. |
| *Welches Kleid …? Dieses oder dieses?* | `welch-` / `dies-` | `das Kleid` (n), Akk của `finden` → `welches / dieses`. |
| *das grüne Kleid* | Adjektiv im Akk | Sau mạo từ xác định `das` (n) → `-e`. |
| *moderner als* | Komparativ | `modern + -er + als`. |
| *einen warmen Mantel* | Adjektiv im Akk | `der Mantel` (m) sau `einen` → `-en`. |
| *am liebsten* | Superlativ | Bất quy tắc của `gern`. |

---

### HỌC PHẦN 6: HỘI THOẠI TỔNG HỢP (CÓ DỊCH + AUDIO)

#### 6.1. Hội thoại: *„Im Elektroladen“* (🔊)
| Lượt | Câu tiếng Đức | Dịch tiếng Việt |
| :-: | :--- | :--- |
| 1 | **Verkäufer:** „Guten Tag! Kann ich Ihnen helfen?“ | Chào ngài! Tôi có thể giúp gì cho ngài ạ? |
| 2 | **Herr Tan:** „Ja, ich suche einen neuen Kühlschrank.“ | Vâng, tôi đang tìm một chiếc tủ lạnh mới. |
| 3 | **Verkäufer:** „Welchen Kühlschrank finden Sie besser? Diesen weißen oder diesen grauen?“ | Ngài thấy chiếc tủ lạnh nào tốt hơn? Chiếc màu trắng này hay chiếc màu xám này? |
| 4 | **Herr Tan:** „Der graue Kühlschrank ist größer, aber welcher ist günstiger?“ | Chiếc tủ lạnh màu xám to hơn, nhưng chiếc nào giá phải chăng hơn? |
| 5 | **Verkäufer:** „Dieser weiße ist am günstigsten. Er kostet nur dreihundert Euro.“ | Chiếc màu trắng này là rẻ nhất. Nó chỉ giá ba trăm euro. |
| 6 | **Herr Tan:** „Prima! Dann nehme ich diesen.“ | Tuyệt! Vậy tôi lấy chiếc này. |

---

### HỌC PHẦN 7: ĐỌC HIỂU BỔ SUNG — *„Was essen und lesen wir gern?“* (🔊)

> *„In unserer Klasse haben alle verschiedene Hobbys. Paul liest gern Comics, aber er liest lieber spannende Bücher. Lisa lernt sehr gut Deutsch, doch ihr Bruder Jonas lernt noch besser. In der Mensa essen die Schüler viel Obst und Gemüse. Die meisten Schüler essen gern Äpfel, und am liebsten essen sie süße Trauben. Nur Tim isst am meisten Weißkohl, weil seine Mutter eine leckere Suppe kocht.“*
>
> **Dịch:** *„Trong lớp của chúng tôi mọi người đều có sở thích khác nhau. Paul thích đọc truyện tranh, nhưng cậu ấy thích đọc những quyển sách hấp dẫn hơn. Lisa học tiếng Đức rất giỏi, nhưng anh trai Jonas của cô ấy học còn giỏi hơn nữa. Ở căng-tin học sinh ăn nhiều trái cây và rau củ. Phần lớn học sinh thích ăn táo, và họ thích ăn nhất là những quả nho ngọt. Chỉ có Tim ăn nhiều bắp cải trắng nhất, vì mẹ cậu ấy nấu một món súp ngon.“*

---

### HỌC PHẦN 8: BẢNG TỔNG HỢP (CHEAT SHEET) & ĐẶC TẢ 6 SƠ ĐỒ SVG (`static/js/on_tap_a1_b17_svg.js`)

#### 8.1. Bảng tóm tắt nhanh (in được 1 trang)
| Chủ điểm | Quy tắc cốt lõi |
| :--- | :--- |
| **Komparativ** | `Tính từ + -er + als` (bằng: `so … wie`). 1 âm tiết hay thêm Umlaut (`größer, älter, wärmer`). `-el/-er` rơi `e` (`dunkler, teurer`). Bất quy tắc: **`viel → mehr`**, **`gut → besser`**, **`gern → lieber`**. |
| **Superlativ** | **`am + Tính từ + -sten`** (tận cùng `t/d/s/ß/z/x/sch` → `-esten`, trừ **`am größten`**). Bất quy tắc: **`am meisten`**, **`am besten`**, **`am liebsten`**. |
| **`welch-` / `dies-`** | Chép đuôi `der/die/das/den`: Nom `welcher/welche/welches/welche`, Akk `welchen/welche/welches/welche`. Chỉ giống đực đổi `-er → -en`. Dùng được cả trước danh từ lẫn đứng độc lập. |
| **Adjektiv im Akk** | Sau `einen/eine/ein/∅`: **m `-en`**, **f `-e`**, **n `-es`**, **PL `-e`**. Sau `den/die/das/dies-/keine`: **m `-en`**, **f `-e`**, **n `-e`**, **PL `-en`**. |

#### 8.2. Đặc tả 6 sơ đồ SVG tương tác (`V1–V6`)
Mỗi sơ đồ có tiêu đề `Sơ đồ V#: …`, hoạt động tốt ở cả Dark/Light mode, có nút `◀ n / N ▶` chuyển mẫu, mọi câu tiếng Đức có nút 🔊.
| Mã | Đặt ở học phần | Tên sơ đồ | Hành vi tương tác bắt buộc |
| :-: | :-: | :--- | :--- |
| **V1** | 1 | **Thang đo Komparativ (`Positiv → Komparativ + als`)** | Chọn 1 trong 12 tính từ (gồm `viel, gut, gern, groß, alt, teuer, dunkel, schnell, warm, hoch, klein, modern`). Vẽ 2 cột so sánh A và B, hiển thị biến đổi Umlaut / rơi `e` / bất quy tắc + câu ví dụ hoàn chỉnh + dịch + 🔊. |
| **V2** | 2 | **Bục huy chương Superlativ (`Positiv → Komparativ → am …sten`)** | Bục 3 bậc (Đồng – Bạc – Vàng) cho 3 đối tượng. Bấm chọn nhóm (`viel/gut/gern`, `groß/alt/kalt`, `schnell/schön/teuer`) → hiển thị 3 bậc so sánh tương ứng + cảnh báo ngoại lệ (`am größten`, `am ältesten`, `am liebsten`) + 🔊. |
| **V3** | 3 | **Bảng chuyển đổi `welch-` / `dies-` (Nom ↔ Akk)** | Công tắc chuyển **Nominativ ↔ Akkusativ** + 4 nút giống (`der / die / das / PL`). Tô sáng ô giống đực đổi `-er → -en`, minh họa cả 2 chế độ: **đi kèm danh từ** (*Welchen Käse?*) và **đứng độc lập** (*Diesen!*), kèm dịch + 🔊. |
| **V4** | 4 | **Máy lắp đuôi tính từ Akkusativ** | 3 bánh chọn: **Loại mạo từ** (`ein/kein` vs `der/dies-` vs `∅ PL`) × **Tính từ** (`rot, blau, grün, braun, klein, modern, alt, teuer, warm`) × **Danh từ** (`Rock, Bluse, Kleid, Schuhe, Hund, Haus, Museum, Mantel`). Tô màu đuôi `-en / -e / -es` và giải thích quy tắc + 🔊. |
| **V5** | 4 | **So sánh 2 nhóm: `ein rotes Kleid` vs `das rote Kleid` & `rote Schuhe` vs `die roten Schuhe`** | Sơ đồ đối chiếu trực quan 2 cột để người học bấm qua lại và thấy ngay sự thay đổi đuôi `-es ↔ -e` (giống trung) và `-e ↔ -en` (số nhiều) + 🔊. |
| **V6** | 5 | **Bản đồ gian hàng mua sắm (Tổng hợp 4 chủ điểm)** | 4 gian hàng (`Kleidung`, `Elektro`, `Obst & Tee`, `Bücher & Filme`). Bấm mỗi gian hàng → hiện hội thoại mini tích hợp đủ Komparativ, Superlativ, `welch-/dies-` và Adjektiv im Akk + dịch + 🔊. |

---

## PHẦN 3: KHO 150 BÀI TẬP ĐỘC NHẤT CỦA BÀI 17 (`lessons/a1/seed_a1_b17.py`) — 18 DẠNG BÀI

Toàn bộ **150 câu** dưới đây đã được biên soạn mới, sáng tạo đa dạng ngữ cảnh (mua sắm, lớp học, ẩm thực, nhà ở, du lịch, giải trí), xoay đều các ngôi (`ich, du, er, sie, wir, ihr, sie (họ), Sie` và tên riêng), phân bổ thật đều cho cả **4 chủ điểm**: Komparativ (~37 câu), Superlativ (~37 câu), `dies-/welch-` Nom & Akk (~38 câu), Adjektive im Akkusativ (~38 câu). Đã rà soát **0 câu trùng lặp**.

### 3.1. Bảng phân bổ 150 câu theo 18 dạng
| STT | Mã dạng (`type`) | Tên dạng bài hiển thị | Số lượng | Mã câu | Trọng tâm |
| :-: | :--- | :--- | :-: | :-: | :--- |
| 1 | `trac_nghiem` | Trắc nghiệm | **16** | 1–16 | Đều 4 chủ điểm (4 câu/chủ điểm) |
| 2 | `dien_khuyet` | Điền khuyết | **16** | 17–32 | Đều 4 chủ điểm (4 câu/chủ điểm) |
| 3 | `dich_nghia_vd` | Dịch từ: Việt → Đức | **6** | 33–38 | Danh từ & tính từ trọng tâm §10+11 |
| 4 | `dich_nghia_dv` | Dịch từ / cụm ngắn: Đức → Việt | **6** | 39–44 | Cụm so sánh, đại từ chỉ định, cụm tính từ Akk |
| 5 | `noi_o` | Nối ô (Matching) | **8** | 45–52 | 3 bậc so sánh, `welch-/dies-`, đuôi tính từ Akk |
| 6 | `dien_tao_cau` | Điền 2 chỗ trống tạo câu | **10** | 53–62 | Kết hợp so sánh, `welch-/dies-`, tính từ Akk |
| 7 | `nghe_dien` | Nghe `de-DE` và điền từ | **10** | 63–72 | Nghe phân biệt đuôi `-er/-en/-es/-e` và bậc so sánh |
| 8 | `dich_cau_vd` | Dịch câu: Việt → Đức | **8** | 73–80 | 2 câu mỗi chủ điểm |
| 9 | `dich_cau_dv` | Dịch câu: Đức → Việt | **8** | 81–88 | 2 câu mỗi chủ điểm |
| 10 | `sap_xep_cau` | Sắp xếp từ thành câu | **10** | 89–98 | Trật tự câu so sánh, câu hỏi `welch-`, cụm Akk |
| 11 | `phan_loai_giong` | Phân loại `der / die / das` | **4** | 99–102 | Danh từ quần áo, đồ ăn, đồ dùng §10+11 |
| 12 | `tim_loi_sai` | Tìm lỗi và sửa câu | **10** | 103–112 | Lỗi điển hình của 4 chủ điểm (kể cả lỗi bảng giảng) |
| 13 | `dung_sai` | Đọc hiểu Đúng / Sai | **6** | 113–118 | 2 đoạn văn × 3 mệnh đề |
| 14 | `hoi_thoai_sap_xep` | Sắp xếp hội thoại | **4** | 119–122 | Mua sắm, chọn món, so sánh sản phẩm |
| 15 | `phan_loai_cach_chi_dinh` 🆕 | **Phân loại Nom / Akk (`welch-`/`dies-`)** | **6** | 123–128 | Xác định cụm `welch-`/`dies-` in đậm là Nom hay Akk |
| 16 | `chia_bac_so_sanh` 🆕 | **Điền 2 bậc Komparativ & Superlativ** | **8** | 129–136 | Cho Positiv → gõ Komparativ & Superlativ |
| 17 | `nhin_hinh_chon_cum_akk` 🆕 | **Nhìn thẻ trực quan chọn cụm đúng** | **6** | 137–142 | Thẻ SVG (màu sắc/kích cỡ/giá) → chọn cụm Akk/so sánh |
| 18 | `viet_lai_cau_tong_hop` 🆕 | **Viết lại / Chuyển đổi câu tổng hợp** | **8** | 143–150 | Chuyển sang so sánh hơn/nhất, `welch-`, hoặc thêm tính từ Akk |
| | | **TỔNG CỘNG BÀI 17** | **150** | 1–150 | **100% độc nhất · Phân bổ đều 4 chủ điểm · QA Zero-Bug** |

### 3.2. Đặc tả giao diện và chấm điểm cho 4 dạng bài MỚI (🆕)
| Dạng | Giao diện người học | Dữ liệu (`question object`) | Quy tắc chấm điểm |
| :--- | :--- | :--- | :--- |
| `phan_loai_cach_chi_dinh` | Bảng 4 hàng; mỗi hàng 1 câu có cụm **`welch-`/`dies-` in đậm**, 2 nút **`Nominativ`** / **`Akkusativ`** | `items` = 4 × {`sentence`, `target_phrase`, `case` (`Nom`/`Akk`), `reason_vi`, `translation_vi`} | Đúng khi cả 4 hàng đúng; hàng sai tô đỏ và hiện `reason_vi`. |
| `chia_bac_so_sanh` | Hiển thị tính từ gốc (`Positiv`) + nghĩa tiếng Việt; 2 ô nhập: `[1] Komparativ` và `[2] Superlativ (có am)` | `positiv`, `meaning_vi`, `komparativ_accepted`, `superlativ_accepted`, `example_de`, `translation_vi` | Không phân biệt hoa thường; chấp nhận `ä/ö/ü/ß` gõ thành `ae/oe/ue/ss`. |
| `nhin_hinh_chon_cum_akk` | Khung **SVG trực quan** (minh họa đồ vật có màu sắc hoặc 2–3 món kèm giá/kích thước) + 4 lựa chọn | `svg_spec`, `options`, `correct_option_id`, `translation_vi`, `explanation` | Trắc nghiệm 1 đáp án; voice đọc câu đúng đầy đủ. |
| `viet_lai_cau_tong_hop` | Hiển thị câu gốc + yêu cầu chuyển đổi rõ ràng + ô gõ câu hoàn chỉnh | `source_sentence`, `instruction_vi`, `accepted_answers`, `translation_vi`, `explanation` | Không phân biệt hoa thường, bỏ dấu câu cuối, chấp nhận mọi trật tự hợp lệ trong `accepted_answers`. |

---

### 3.3. Danh sách chi tiết 150 câu hỏi

#### NHÓM 1: TRẮC NGHIỆM (`trac_nghiem` — Câu 1 → 16)

**Câu 1** · `trac_nghiem`
- Đề: Chọn dạng đúng: „Mein Bruder liest ___ Bücher als Comics.“
- Lựa chọn: A. gern | B. lieber | C. am liebsten | D. gut
- Đáp án: B. lieber
- Dịch: Anh trai tôi thích đọc sách hơn truyện tranh.
- Giải thích: Có từ so sánh hơn `als` nên phải dùng Komparativ của `gern` là **lieber**.

**Câu 2** · `trac_nghiem`
- Đề: Chọn dạng đúng: „Im Winter ist es in Deutschland ___ als in Vietnam.“
- Lựa chọn: A. kalter | B. kälter | C. am kältesten | D. kalt
- Đáp án: B. kälter
- Dịch: Vào mùa đông ở Đức lạnh hơn ở Việt Nam.
- Giải thích: `kalt` là tính từ 1 âm tiết thêm Umlaut ở Komparativ → **kälter** (+ `als`).

**Câu 3** · `trac_nghiem`
- Đề: Chọn dạng đúng: „Dieses Handy ist ___ als mein altes Handy.“
- Lựa chọn: A. teuerer | B. teurer | C. am teuersten | D. teuer
- Đáp án: B. teurer
- Dịch: Chiếc điện thoại này đắt hơn chiếc điện thoại cũ của tôi.
- Giải thích: Tính từ tận cùng `-er` (`teuer`) rơi chữ `e` trước `r` ở Komparativ → **teurer**.

**Câu 4** · `trac_nghiem`
- Đề: Chọn dạng đúng: „Lina lernt ___ Deutsch als ihr Cousin.“
- Lựa chọn: A. guter | B. mehr gut | C. besser | D. am besten
- Đáp án: C. besser
- Dịch: Lina học tiếng Đức giỏi hơn anh họ của cô ấy.
- Giải thích: `gut` bất quy tắc ở Komparativ thành **besser** (+ `als`).

**Câu 5** · `trac_nghiem`
- Đề: Chọn dạng đúng: „In unserer Klasse spricht Minh ___ Deutsch.“
- Lựa chọn: A. besser | B. am besten | C. am gutsten | D. gut
- Đáp án: B. am besten
- Dịch: Trong lớp chúng tôi Minh nói tiếng Đức giỏi nhất.
- Giải thích: So sánh nhất trong một nhóm (`In unserer Klasse`) của `gut` là **am besten**.

**Câu 6** · `trac_nghiem`
- Đề: Chọn dạng đúng: „Ich trinke gern Tee, aber ___ trinke ich Kamillentee.“
- Lựa chọn: A. lieber | B. am gernsten | C. am liebsten | D. am meisten
- Đáp án: C. am liebsten
- Dịch: Tôi thích uống trà, nhưng tôi thích uống trà hoa cúc nhất.
- Giải thích: So sánh nhất của `gern` (thích nhất) là **am liebsten**.

**Câu 7** · `trac_nghiem`
- Đề: Chọn dạng đúng: „Welcher Raum in der Wohnung ist ___?“
- Lựa chọn: A. am größesten | B. am größten | C. am großten | D. größer
- Đáp án: B. am größten
- Dịch: Căn phòng nào trong căn hộ là rộng nhất?
- Giải thích: Ngoại lệ quan trọng của `groß`: Superlativ là **am größten** (không thêm `e`).

**Câu 8** · `trac_nghiem`
- Đề: Chọn dạng đúng: „Im Sommer esse ich viel Obst, ___ esse ich Trauben.“
- Lựa chọn: A. am mehrsten | B. am meisten | C. mehr | D. am besten
- Đáp án: B. am meisten
- Dịch: Vào mùa hè tôi ăn nhiều trái cây, nhiều nhất là tôi ăn nho.
- Giải thích: So sánh nhất của `viel` (nhiều nhất) là **am meisten**.

**Câu 9** · `trac_nghiem`
- Đề: Chọn từ đúng: „___ Rock möchtest du kaufen?“
- Lựa chọn: A. Welcher | B. Welche | C. Welchen | D. Welches
- Đáp án: C. Welchen
- Dịch: Bạn muốn mua chiếc chân váy nào?
- Giải thích: `der Rock` (m) làm tân ngữ Akkusativ của `kaufen` → **Welchen**.

**Câu 10** · `trac_nghiem`
- Đề: Chọn từ đúng: „___ Tafel im Klassenzimmer ist kaputt?“
- Lựa chọn: A. Welcher | B. Welche | C. Welches | D. Welchen
- Đáp án: B. Welche
- Dịch: Cái bảng nào trong lớp học bị hỏng?
- Giải thích: `die Tafel` (f) làm chủ ngữ Nominativ của `ist` → **Welche**.

**Câu 11** · `trac_nghiem`
- Đề: Chọn từ đúng: „Wie findest du den Pullover? — Ich finde ___ super!“
- Lựa chọn: A. dieser | B. diese | C. dieses | D. diesen
- Đáp án: D. diesen
- Dịch: Bạn thấy chiếc áo len thế nào? — Tôi thấy chiếc này tuyệt lắm!
- Giải thích: `der Pullover` (m), sau `finden` là Akkusativ → đại từ đứng độc lập là **diesen**.

**Câu 12** · `trac_nghiem`
- Đề: Chọn từ đúng: „___ Buch liegt dort auf dem Tisch?“
- Lựa chọn: A. Welcher | B. Welche | C. Welches | D. Welchen
- Đáp án: C. Welches
- Dịch: Quyển sách nào đang nằm trên bàn kia?
- Giải thích: `das Buch` (n) làm chủ ngữ Nominativ → **Welches**.

**Câu 13** · `trac_nghiem`
- Đề: Chọn cụm đúng: „Meine Mutter kauft ___ Mantel.“
- Lựa chọn: A. einen warmen | B. einen warme | C. ein warmes | D. eine warme
- Đáp án: A. einen warmen
- Dịch: Mẹ tôi mua một chiếc áo khoác dài ấm áp.
- Giải thích: `der Mantel` (m) ở Akkusativ → `einen` + tính từ đuôi `-en` → **einen warmen**.

**Câu 14** · `trac_nghiem`
- Đề: Chọn cụm đúng: „Herr Weber trägt heute ___ Hemd.“
- Lựa chọn: A. ein weiß | B. ein weiße | C. ein weißes | D. einen weißen
- Đáp án: C. ein weißes
- Dịch: Hôm nay ông Weber mặc một chiếc áo sơ mi màu trắng.
- Giải thích: `das Hemd` (n) sau `ein` ở Akkusativ → tính từ thêm `-es` → **ein weißes**.

**Câu 15** · `trac_nghiem`
- Đề: Chọn cụm đúng: „Im Schuhgeschäft sieht Lea ___ Schuhe.“
- Lựa chọn: A. rotes | B. roten | C. rote | D. roter
- Đáp án: C. rote
- Dịch: Trong cửa hàng giày Lea nhìn thấy những đôi giày màu đỏ.
- Giải thích: `die Schuhe` (số nhiều) **không có mạo từ** ở Akkusativ → tính từ thêm `-e` → **rote**.

**Câu 16** · `trac_nghiem`
- Đề: Chọn cụm đúng: „Wir kaufen ___ moderne Wohnung.“
- Lựa chọn: A. einen | B. ein | C. eine | D. eines
- Đáp án: C. eine
- Dịch: Chúng tôi mua một căn hộ hiện đại.
- Giải thích: `die Wohnung` (f) ở Akkusativ → **eine** moderne Wohnung.

---

#### NHÓM 2: ĐIỀN KHUYẾT (`dien_khuyet` — Câu 17 → 32)

**Câu 17** · `dien_khuyet`
- Đề: Điền Komparativ của `schnell`: „Der ICE-Zug fährt ___ als der Regionalzug.“
- Đáp án: schneller
- Dịch: Tàu cao tốc ICE chạy nhanh hơn tàu địa phương.
- Giải thích: `schnell` theo quy tắc thêm `-er` → **schneller**.

**Câu 18** · `dien_khuyet`
- Đề: Điền Komparativ của `viel`: „Heute habe ich ___ Arbeit als gestern.“
- Đáp án: mehr
- Dịch: Hôm nay tôi có nhiều việc hơn hôm qua.
- Giải thích: `viel` bất quy tắc ở Komparativ thành **mehr**.

**Câu 19** · `dien_khuyet`
- Đề: Điền Komparativ của `alt`: „Mein Vater ist drei Jahre ___ als meine Mutter.“
- Đáp án: älter
- Dịch: Bố tôi lớn hơn mẹ tôi ba tuổi.
- Giải thích: `alt` thêm Umlaut `a → ä` + `-er` → **älter**.

**Câu 20** · `dien_khuyet`
- Đề: Điền Komparativ của `dunkel`: „Dein Zimmer ist ___ als mein Zimmer.“
- Đáp án: dunkler
- Dịch: Phòng của bạn tối hơn phòng của tôi.
- Giải thích: `dunkel` tận cùng `-el` rơi chữ `e` trước `l` → **dunkler**.

**Câu 21** · `dien_khuyet`
- Đề: Điền Superlativ của `gut`: „Welcher Kuchen schmeckt dir ___?“ (có `am`)
- Đáp án: am besten
- Dịch: Bạn thấy chiếc bánh ngọt nào ngon nhất?
- Giải thích: Superlativ bất quy tắc của `gut` là **am besten**.

**Câu 22** · `dien_khuyet`
- Đề: Điền Superlativ của `gern`: „Unsere Kinder essen ___ Schokolade.“ (có `am`)
- Đáp án: am liebsten
- Dịch: Con cái chúng tôi thích ăn sô-cô-la nhất.
- Giải thích: Superlativ bất quy tắc của `gern` là **am liebsten**.

**Câu 23** · `dien_khuyet`
- Đề: Điền Superlativ của `alt`: „Opa Karl ist in unserer Familie ___.“ (có `am`)
- Đáp án: am ältesten
- Dịch: Trong gia đình chúng tôi ông Karl là người lớn tuổi nhất.
- Giải thích: `alt` thêm Umlaut `ä` và tận cùng `-t` nên thêm `-esten` → **am ältesten**.

**Câu 24** · `dien_khuyet`
- Đề: Điền Superlativ của `hoch`: „Die Zugspitze ist in Deutschland ___.“ (có `am`)
- Đáp án: am höchsten
- Dịch: Đỉnh Zugspitze là cao nhất ở Đức.
- Giải thích: Superlativ của `hoch` giữ nguyên `ch` và thêm Umlaut `ö` → **am höchsten**.

**Câu 25** · `dien_khuyet`
- Đề: Điền dạng đúng của `welch-`: „___ Film schaut ihr am Samstag?“
- Đáp án: Welchen
- Dịch: Thứ Bảy các bạn xem bộ phim nào?
- Giải thích: `der Film` (m), tân ngữ Akkusativ của `schauen` → **Welchen**.

**Câu 26** · `dien_khuyet`
- Đề: Điền dạng đúng của `dies-`: „___ Tasche kostet vierzig Euro.“
- Đáp án: Diese
- Dịch: Chiếc túi xách này giá bốn mươi euro.
- Giải thích: `die Tasche` (f), chủ ngữ Nominativ → **Diese**.

**Câu 27** · `dien_khuyet`
- Đề: Điền dạng đúng của `welch-`: „___ Sprachen sprecht ihr zu Hause?“
- Đáp án: Welche
- Dịch: Ở nhà các bạn nói những ngôn ngữ nào?
- Giải thích: `die Sprachen` (PL), Akkusativ → **Welche**.

**Câu 28** · `dien_khuyet`
- Đề: Điền dạng đúng của `dies-`: „Welches Kleid nimmst du? — Ich nehme ___.“
- Đáp án: dieses
- Dịch: Bạn lấy chiếc đầm nào? — Tôi lấy chiếc này.
- Giải thích: Thay cho `das Kleid` (n) ở Akkusativ → **dieses**.

**Câu 29** · `dien_khuyet`
- Đề: Chia tính từ `blau`: „Tim trägt heute einen ___ Pullover.“
- Đáp án: blauen
- Dịch: Hôm nay Tim mặc một chiếc áo len màu xanh dương.
- Giải thích: `der Pullover` (m) sau `einen` ở Akkusativ → thêm `-en` → **blauen**.

**Câu 30** · `dien_khuyet`
- Đề: Chia tính từ `grün`: „Sie kauft eine ___ Jacke.“
- Đáp án: grüne
- Dịch: Cô ấy mua một chiếc áo khoác màu xanh lá.
- Giải thích: `die Jacke` (f) sau `eine` ở Akkusativ → thêm `-e` → **grüne**.

**Câu 31** · `dien_khuyet`
- Đề: Chia tính từ `modern`: „Wir besuchen ein ___ Museum in München.“
- Đáp án: modernes
- Dịch: Chúng tôi tham quan một viện bảo tàng hiện đại ở München.
- Giải thích: `das Museum` (n) sau `ein` ở Akkusativ → thêm `-es` → **modernes**.

**Câu 32** · `dien_khuyet`
- Đề: Chia tính từ `teuer`: „Ich brauche keine ___ Stiefel.“
- Đáp án: teuren
- Dịch: Tôi không cần những đôi bốt đắt tiền.
- Giải thích: `die Stiefel` (PL) sau `keine` (có mạo từ) → thêm `-en`, đồng thời `teuer` rơi `e` → **teuren**.

---

#### NHÓM 3: DỊCH TỪ VIỆT → ĐỨC (`dich_nghia_vd` — Câu 33 → 38)

**Câu 33** · `dich_nghia_vd`
- Đề: Dịch sang tiếng Đức (kèm mạo từ): „chân váy“
- Đáp án: der Rock / Rock
- Dịch: chân váy = der Rock
- Giải thích: Chân váy là **der Rock** (số nhiều: `die Röcke`).

**Câu 34** · `dich_nghia_vd`
- Đề: Dịch sang tiếng Đức (kèm mạo từ): „tủ lạnh“
- Đáp án: der Kühlschrank / Kühlschrank
- Dịch: tủ lạnh = der Kühlschrank
- Giải thích: Tủ lạnh là **der Kühlschrank** (số nhiều: `die Kühlschränke`).

**Câu 35** · `dich_nghia_vd`
- Đề: Dịch sang tiếng Đức (kèm mạo từ): „trà hoa cúc“
- Đáp án: der Kamillentee / Kamillentee
- Dịch: trà hoa cúc = der Kamillentee
- Giải thích: Trà hoa cúc là **der Kamillentee** (chú ý viết hai chữ `l`).

**Câu 36** · `dich_nghia_vd`
- Đề: Dịch sang tiếng Đức (kèm mạo từ): „bắp cải trắng“
- Đáp án: der Weißkohl / Weißkohl
- Dịch: bắp cải trắng = der Weißkohl
- Giải thích: Bắp cải trắng là **der Weißkohl** (chỉ dùng số ít).

**Câu 37** · `dich_nghia_vd`
- Đề: Dịch sang tiếng Đức (kèm mạo từ): „áo khoác dài“
- Đáp án: der Mantel / Mantel
- Dịch: áo khoác dài = der Mantel
- Giải thích: Áo khoác dài là **der Mantel** (số nhiều: `die Mäntel`).

**Câu 38** · `dich_nghia_vd`
- Đề: Dịch sang tiếng Đức (kèm mạo từ): „cái bảng (lớp học)“
- Đáp án: die Tafel / Tafel
- Dịch: cái bảng = die Tafel
- Giải thích: Cái bảng là **die Tafel** (số nhiều: `die Tafeln`).

---

#### NHÓM 4: DỊCH TỪ / CỤM NGẮN ĐỨC → VIỆT (`dich_nghia_dv` — Câu 39 → 44)

**Câu 39** · `dich_nghia_dv`
- Đề: Dịch sang tiếng Việt: „am liebsten“
- Đáp án: thích nhất / thích làm gì nhất
- Dịch: am liebsten = thích nhất
- Giải thích: **am liebsten** là bậc Superlativ của `gern` (thích).

**Câu 40** · `dich_nghia_dv`
- Đề: Dịch sang tiếng Việt: „am meisten“
- Đáp án: nhiều nhất
- Dịch: am meisten = nhiều nhất
- Giải thích: **am meisten** là bậc Superlativ của `viel` (nhiều).

**Câu 41** · `dich_nghia_dv`
- Đề: Dịch sang tiếng Việt: „Welchen Käse?“
- Đáp án: Loại phô mai nào? / Phô mai nào?
- Dịch: Welchen Käse? = Loại phô mai nào?
- Giải thích: **Welchen Käse?** dùng `welchen` ở Akkusativ cho `der Käse` (m).

**Câu 42** · `dich_nghia_dv`
- Đề: Dịch sang tiếng Việt: „ein grünes Kleid“
- Đáp án: một chiếc đầm màu xanh lá / một chiếc váy màu xanh lá
- Dịch: ein grünes Kleid = một chiếc đầm màu xanh lá
- Giải thích: **ein grünes Kleid** là cụm tính từ Akkusativ giống trung (`das Kleid`).

**Câu 43** · `dich_nghia_dv`
- Đề: Dịch sang tiếng Việt: „besser als“
- Đáp án: tốt hơn / giỏi hơn / ngon hơn
- Dịch: besser als = tốt hơn / giỏi hơn
- Giải thích: **besser als** là dạng Komparativ của `gut` đi với từ so sánh `als`.

**Câu 44** · `dich_nghia_dv`
- Đề: Dịch sang tiếng Việt: „Diese Tasche“
- Đáp án: Chiếc túi này / Cái túi xách này
- Dịch: Diese Tasche = Chiếc túi xách này
- Giải thích: **Diese Tasche** dùng đại từ chỉ định `diese` cho `die Tasche` (f).

---

#### NHÓM 5: NỐI Ô (`noi_o` — Câu 45 → 52, mỗi bài 4 cặp)

**Câu 45** · `noi_o`
- Đề: Nối Positiv với Komparativ đúng. Cột trái: viel | gut | gern | hoch. Cột phải: besser | höher | mehr | lieber.
- Đáp án: viel ↔ mehr; gut ↔ besser; gern ↔ lieber; hoch ↔ höher
- Dịch: nhiều – nhiều hơn; tốt – tốt hơn; thích – thích hơn; cao – cao hơn.
- Giải thích: Bất quy tắc Komparativ: viel → **mehr**, gut → **besser**, gern → **lieber**, hoch → **höher**.

**Câu 46** · `noi_o`
- Đề: Nối Positiv với Superlativ đúng. Cột trái: viel | gut | gern | groß. Cột phải: am besten | am größten | am meisten | am liebsten.
- Đáp án: viel ↔ am meisten; gut ↔ am besten; gern ↔ am liebsten; groß ↔ am größten
- Dịch: nhiều nhất; tốt nhất; thích nhất; to nhất.
- Giải thích: viel → **am meisten**, gut → **am besten**, gern → **am liebsten**, groß → **am größten**.

**Câu 47** · `noi_o`
- Đề: Nối tính từ với Komparativ có Umlaut / rơi `e`. Cột trái: alt | warm | teuer | dunkel. Cột phải: dunkler | wärmer | teurer | älter.
- Đáp án: alt ↔ älter; warm ↔ wärmer; teuer ↔ teurer; dunkel ↔ dunkler
- Dịch: cũ hơn; ấm hơn; đắt hơn; tối hơn.
- Giải thích: alt → **älter**, warm → **wärmer**, teuer → **teurer**, dunkel → **dunkler**.

**Câu 48** · `noi_o`
- Đề: Nối danh từ với dạng `welch-` ở Akkusativ. Cột trái: der Film | die Wohnung | das Buch | die Schuhe (PL). Cột phải: welche Wohnung | welches Buch | welchen Film | welche Schuhe.
- Đáp án: der Film ↔ welchen Film; die Wohnung ↔ welche Wohnung; das Buch ↔ welches Buch; die Schuhe (PL) ↔ welche Schuhe
- Dịch: bộ phim nào; căn hộ nào; quyển sách nào; những đôi giày nào.
- Giải thích: Chỉ giống đực đổi sang **welchen** Film; các giống còn lại: **welche** Wohnung, **welches** Buch, **welche** Schuhe.

**Câu 49** · `noi_o`
- Đề: Nối đại từ chỉ định `dies-` (Nominativ) với danh từ phù hợp. Cột trái: dieser | diese (Sg.) | dieses | diese (PL). Cột phải: Kleid | Kühlschrank | Bluse | Comics.
- Đáp án: dieser ↔ Kühlschrank; diese (Sg.) ↔ Bluse; dieses ↔ Kleid; diese (PL) ↔ Comics
- Dịch: chiếc tủ lạnh này; chiếc áo sơ mi nữ này; chiếc đầm này; những quyển truyện tranh này.
- Giải thích: **dieser** Kühlschrank (m), **diese** Bluse (f), **dieses** Kleid (n), **diese** Comics (PL).

**Câu 50** · `noi_o`
- Đề: Nối cụm tính từ Akkusativ đúng (sau `ein / ∅`). Cột trái: der Rock (rot) | die Bluse (blau) | das Kleid (grün) | die Schuhe (weiß). Cột phải: ein grünes Kleid | weiße Schuhe | einen roten Rock | eine blaue Bluse.
- Đáp án: der Rock (rot) ↔ einen roten Rock; die Bluse (blau) ↔ eine blaue Bluse; das Kleid (grün) ↔ ein grünes Kleid; die Schuhe (weiß) ↔ weiße Schuhe
- Dịch: một chiếc chân váy đỏ; một chiếc áo sơ mi nữ xanh dương; một chiếc đầm xanh lá; những đôi giày trắng.
- Giải thích: m: **einen roten** Rock; f: **eine blaue** Bluse; n: **ein grünes** Kleid; PL (không mạo từ): **weiße** Schuhe.

**Câu 51** · `noi_o`
- Đề: Nối cụm sau mạo từ xác định ở Akkusativ. Cột trái: der Mantel (warm) | die Hose (schwarz) | das Hemd (weiß) | die Stiefel (teuer). Cột phải: die teuren Stiefel | das weiße Hemd | den warmen Mantel | die schwarze Hose.
- Đáp án: der Mantel (warm) ↔ den warmen Mantel; die Hose (schwarz) ↔ die schwarze Hose; das Hemd (weiß) ↔ das weiße Hemd; die Stiefel (teuer) ↔ die teuren Stiefel
- Dịch: chiếc áo khoác dài ấm; chiếc quần đen; chiếc áo sơ mi trắng; những đôi bốt đắt tiền.
- Giải thích: Sau `den/die/das`: m `-en` (**den warmen**), f `-e` (**die schwarze**), n `-e` (**das weiße**), PL `-en` (**die teuren**).

**Câu 52** · `noi_o`
- Đề: Nối câu hỏi với câu trả lời có đại từ chỉ định đứng độc lập. Cột trái: Welchen Schal nimmst du? | Welche Brille findest du besser? | Welches Handy kaufst du? | Welche Socken möchtest du? Cột phải: Ich nehme diesen. | Ich finde diese besser. | Ich kaufe dieses. | Ich möchte diese.
- Đáp án: Welchen Schal nimmst du? ↔ Ich nehme diesen.; Welche Brille findest du besser? ↔ Ich finde diese besser.; Welches Handy kaufst du? ↔ Ich kaufe dieses.; Welche Socken möchtest du? ↔ Ich möchte diese.
- Dịch: Bạn lấy khăn nào? — Tôi lấy cái này; Kính nào? — Cái này; Điện thoại nào? — Cái này; Tất nào? — Đôi này.
- Giải thích: Đại từ độc lập khớp giống/cách với danh từ vừa hỏi: **diesen** (m), **diese** (f), **dieses** (n), **diese** (PL).

---

#### NHÓM 6: ĐIỀN 2 CHỖ TRỐNG TẠO CÂU (`dien_tao_cau` — Câu 53 → 62)

**Câu 53** · `dien_tao_cau`
- Đề: Điền 2 từ: `Ich trinke [1] Saft [2] Cola.` (thích … hơn)
- Đáp án: [1] lieber; [2] als
- Dịch: Tôi thích uống nước ép hơn nước ngọt có ga.
- Giải thích: So sánh hơn của `gern` là **lieber**, đi với **als**.

**Câu 54** · `dien_tao_cau`
- Đề: Điền 2 từ: `Mein Zimmer ist [1] hell [2] dein Zimmer.` (sáng bằng)
- Đáp án: [1] so; [2] wie
- Dịch: Phòng của tôi sáng bằng phòng của bạn.
- Giải thích: So sánh bằng dùng công thức **so** + Positiv + **wie**.

**Câu 55** · `dien_tao_cau`
- Đề: Điền 2 từ: `Sie kocht [1], aber ihre Mutter kocht [2].` (`gut` → bậc gốc & bậc hơn)
- Đáp án: [1] gut; [2] besser
- Dịch: Cô ấy nấu ăn ngon, nhưng mẹ cô ấy nấu còn ngon hơn.
- Giải thích: Vế 1 bậc gốc **gut**, vế 2 bậc hơn **besser**.

**Câu 56** · `dien_tao_cau`
- Đề: Điền 2 từ: `Er isst [1] Obst, und [2] isst er Äpfel.` (`viel` → bậc gốc & bậc nhất)
- Đáp án: [1] viel; [2] am meisten
- Dịch: Anh ấy ăn nhiều trái cây, và nhiều nhất là anh ấy ăn táo.
- Giải thích: `viel` (bậc gốc) → **am meisten** (nhiều nhất).

**Câu 57** · `dien_tao_cau`
- Đề: Điền 2 từ: `[1] Rucksack findest du besser? — Ich finde [2] besser.` (`welch-` / `dies-`)
- Đáp án: [1] Welchen; [2] diesen
- Dịch: Bạn thấy chiếc ba lô nào tốt hơn? — Tôi thấy chiếc này tốt hơn.
- Giải thích: `der Rucksack` (m), tân ngữ Akkusativ của `finden` → **Welchen** và **diesen**.

**Câu 58** · `dien_tao_cau`
- Đề: Điền 2 từ: `[1] Pullover ist am billigsten? — [2] hier kostet nur zwanzig Euro.` (`welch-` / `dies-`)
- Đáp án: [1] Welcher; [2] Dieser
- Dịch: Chiếc áo len nào rẻ nhất? — Chiếc này ở đây chỉ giá hai mươi euro.
- Giải thích: `der Pullover` (m) làm chủ ngữ Nominativ của `ist / kostet` → **Welcher** và **Dieser**.

**Câu 59** · `dien_tao_cau`
- Đề: Điền 2 từ: `[1] Jacke möchtest du anprobieren? — Ich möchte [2] anprobieren.` (`welch-` / `dies-`)
- Đáp án: [1] Welche; [2] diese
- Dịch: Bạn muốn thử chiếc áo khoác nào? — Tôi muốn thử chiếc này.
- Giải thích: `die Jacke` (f), Akkusativ → **Welche** và **diese**.

**Câu 60** · `dien_tao_cau`
- Đề: Điền 2 từ: `Lukas hat [1] [2] Hund gekauft.` (`ein` + `braun`)
- Đáp án: [1] einen; [2] braunen
- Dịch: Lukas đã mua một con chó màu nâu.
- Giải thích: `der Hund` (m) ở Akkusativ → **einen braunen** Hund.

**Câu 61** · `dien_tao_cau`
- Đề: Điền 2 từ: `Wir suchen [1] [2] Haus im Stadtzentrum.` (`ein` + `modern`)
- Đáp án: [1] ein; [2] modernes
- Dịch: Chúng tôi tìm một ngôi nhà hiện đại ở trung tâm thành phố.
- Giải thích: `das Haus` (n) sau `ein` ở Akkusativ → **ein modernes** Haus.

**Câu 62** · `dien_tao_cau`
- Đề: Điền 2 từ: `Anna trägt [1] [2] Bluse.` (`ein` + `weiß`)
- Đáp án: [1] eine; [2] weiße
- Dịch: Anna mặc một chiếc áo sơ mi nữ màu trắng.
- Giải thích: `die Bluse` (f) sau `eine` ở Akkusativ → **eine weiße** Bluse.

---

#### NHÓM 7: NGHE `de-DE` VÀ ĐIỀN TỪ (`nghe_dien` — Câu 63 → 72)

**Câu 63** · `nghe_dien`
- Audio: Ich lese lieber Bücher als Comics.
- Đề: Ich lese ___ Bücher als Comics.
- Đáp án: lieber
- Dịch: Tôi thích đọc sách hơn truyện tranh.
- Giải thích: Komparativ của `gern` đi với `als` là **lieber**.

**Câu 64** · `nghe_dien`
- Audio: In meiner Klasse lernt Tam am besten.
- Đề: In meiner Klasse lernt Tam ___.
- Đáp án: am besten
- Dịch: Trong lớp tôi thì Tâm học giỏi nhất.
- Giải thích: Superlativ của `gut` là **am besten**.

**Câu 65** · `nghe_dien`
- Audio: Dieser Mantel ist wärmer als die Jacke.
- Đề: Dieser Mantel ist ___ als die Jacke.
- Đáp án: wärmer
- Dịch: Chiếc áo khoác dài này ấm hơn chiếc áo khoác ngắn.
- Giải thích: Komparativ của `warm` thêm Umlaut → **wärmer**.

**Câu 66** · `nghe_dien`
- Audio: Das rote Auto ist am teuersten.
- Đề: Das rote Auto ist ___.
- Đáp án: am teuersten
- Dịch: Chiếc ô tô màu đỏ là đắt nhất.
- Giải thích: Superlativ của `teuer` giữ nguyên `e` → **am teuersten**.

**Câu 67** · `nghe_dien`
- Audio: Welchen Film schaust du gern?
- Đề: ___ Film schaust du gern?
- Đáp án: Welchen
- Dịch: Bạn thích xem bộ phim nào?
- Giải thích: `der Film` (m), Akkusativ → **Welchen**.

**Câu 68** · `nghe_dien`
- Audio: Welches Mädchen mag er in der Schule?
- Đề: ___ Mädchen mag er in der Schule?
- Đáp án: Welches
- Dịch: Anh ấy thích cô gái nào ở trường?
- Giải thích: `das Mädchen` (n), Akkusativ → **Welches**.

**Câu 69** · `nghe_dien`
- Audio: Das ist egal, ich nehme diesen.
- Đề: Das ist egal, ich nehme ___.
- Đáp án: diesen
- Dịch: Sao cũng được, tôi lấy chiếc này.
- Giải thích: Đại từ chỉ định đứng độc lập ở Akkusativ giống đực → **diesen**.

**Câu 70** · `nghe_dien`
- Audio: Ich möchte ein grünes Kleid kaufen.
- Đề: Ich möchte ein ___ Kleid kaufen.
- Đáp án: grünes
- Dịch: Tôi muốn mua một chiếc đầm màu xanh lá.
- Giải thích: `das Kleid` (n) sau `ein` ở Akkusativ → **grünes**.

**Câu 71** · `nghe_dien`
- Audio: Sie isst einen kleinen Kuchen.
- Đề: Sie isst einen ___ Kuchen.
- Đáp án: kleinen
- Dịch: Cô ấy ăn một chiếc bánh ngọt nhỏ.
- Giải thích: `der Kuchen` (m) sau `einen` ở Akkusativ → **kleinen**.

**Câu 72** · `nghe_dien`
- Audio: Heute besuche ich ein altes Museum.
- Đề: Heute besuche ich ein ___ Museum.
- Đáp án: altes
- Dịch: Hôm nay tôi tham quan một viện bảo tàng cổ.
- Giải thích: `das Museum` (n) sau `ein` ở Akkusativ → **altes**.

---

#### NHÓM 8: DỊCH CÂU VIỆT → ĐỨC (`dich_cau_vd` — Câu 73 → 80)

**Câu 73** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „Tôi thích ăn táo hơn chuối.“
- Đáp án: Ich esse lieber Äpfel als Bananen.
- Dịch: Tôi thích ăn táo hơn chuối.
- Giải thích: `thích … hơn` = **lieber … als** → **Ich esse lieber Äpfel als Bananen.**

**Câu 74** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „Cà phê nóng hơn trà.“
- Đáp án: Der Kaffee ist heißer als der Tee. / Kaffee ist heißer als Tee.
- Dịch: Cà phê nóng hơn trà.
- Giải thích: Komparativ của `heiß` là **heißer** + `als` → **Der Kaffee ist heißer als der Tee.**

**Câu 75** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „Anh ấy thích uống trà hoa cúc nhất.“
- Đáp án: Er trinkt am liebsten Kamillentee. / Am liebsten trinkt er Kamillentee.
- Dịch: Anh ấy thích uống trà hoa cúc nhất.
- Giải thích: `thích nhất` = **am liebsten**; `Kamillentee` viết hai chữ `l` → **Er trinkt am liebsten Kamillentee.**

**Câu 76** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „Ngôi nhà này là lớn nhất.“
- Đáp án: Dieses Haus ist am größten.
- Dịch: Ngôi nhà này là lớn nhất.
- Giải thích: `das Haus` (n) Nom → **Dieses Haus**; Superlativ của `groß` → **am größten**. Câu đúng: **Dieses Haus ist am größten.**

**Câu 77** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „Ngài muốn thuê căn hộ nào?“
- Đáp án: Welche Wohnung möchten Sie mieten?
- Dịch: Ngài muốn thuê căn hộ nào?
- Giải thích: `die Wohnung` (f), Akkusativ → **Welche Wohnung möchten Sie mieten?**

**Câu 78** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „Bạn thích chiếc áo len nào? Chiếc này hay chiếc này?“ (bạn = du)
- Đáp án: Welchen Pullover magst du? Diesen oder diesen? / Welchen Pullover findest du besser? Diesen oder diesen?
- Dịch: Bạn thích chiếc áo len nào? Chiếc này hay chiếc này?
- Giải thích: `der Pullover` (m), Akkusativ → **Welchen Pullover magst du? Diesen oder diesen?**

**Câu 79** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „Cô ấy mua một chiếc chân váy màu đỏ.“
- Đáp án: Sie kauft einen roten Rock.
- Dịch: Cô ấy mua một chiếc chân váy màu đỏ.
- Giải thích: `der Rock` (m) Akk → **einen roten Rock** → **Sie kauft einen roten Rock.**

**Câu 80** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „Tôi cần một chiếc áo sơ mi trắng.“ (áo sơ mi nam = das Hemd)
- Đáp án: Ich brauche ein weißes Hemd.
- Dịch: Tôi cần một chiếc áo sơ mi trắng.
- Giải thích: `das Hemd` (n) sau `ein` ở Akkusativ → **ein weißes Hemd** → **Ich brauche ein weißes Hemd.**

---

#### NHÓM 9: DỊCH CÂU ĐỨC → VIỆT (`dich_cau_dv` — Câu 81 → 88)

**Câu 81** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Quynh lernt besser Deutsch als Manh.“
- Đáp án: Quỳnh học tiếng Đức giỏi hơn Mạnh. / Quỳnh học giỏi tiếng Đức hơn Mạnh.
- Dịch: Quỳnh học tiếng Đức giỏi hơn Mạnh.
- Giải thích: **besser … als** = giỏi hơn / tốt hơn.

**Câu 82** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Meine Schwester isst mehr Gemüse als ich.“
- Đáp án: Chị gái tôi ăn nhiều rau hơn tôi. / Em gái tôi ăn nhiều rau củ hơn tôi.
- Dịch: Chị gái tôi ăn nhiều rau hơn tôi.
- Giải thích: **mehr … als** = nhiều hơn (`viel → mehr`).

**Câu 83** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Welches Restaurant in dieser Stadt ist am besten?“
- Đáp án: Nhà hàng nào trong thành phố này là ngon nhất? / Nhà hàng nào ở thành phố này tốt nhất?
- Dịch: Nhà hàng nào trong thành phố này là ngon nhất?
- Giải thích: **Welches Restaurant** (n, Nom) + **am besten** (ngon nhất / tốt nhất).

**Câu 84** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Im Januar ist es am kältesten.“
- Đáp án: Vào tháng Một trời lạnh nhất. / Tháng Một là lạnh nhất.
- Dịch: Vào tháng Một trời lạnh nhất.
- Giải thích: **am kältesten** = lạnh nhất (`kalt` thêm Umlaut và `-esten`).

**Câu 85** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Welche Sprache spricht man in Frankreich?“
- Đáp án: Ở Pháp người ta nói ngôn ngữ nào? / Người ta nói ngôn ngữ nào ở Pháp?
- Dịch: Ở Pháp người ta nói ngôn ngữ nào?
- Giải thích: **Welche Sprache** (f, Akk) + `man` (người ta).

**Câu 86** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Welchen Laptop findest du besser? Diesen oder diesen?“
- Đáp án: Bạn thấy chiếc laptop nào tốt hơn? Chiếc này hay chiếc này? / Bạn thấy máy tính xách tay nào tốt hơn? Chiếc này hay chiếc này?
- Dịch: Bạn thấy chiếc laptop nào tốt hơn? Chiếc này hay chiếc này?
- Giải thích: **Welchen Laptop** (m, Akk) và đại từ độc lập **Diesen**.

**Câu 87** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Anna trägt eine blaue Bluse und schwarze Schuhe.“
- Đáp án: Anna mặc một chiếc áo sơ mi nữ màu xanh dương và đi những đôi giày màu đen. / Anna mặc một chiếc áo sơ mi màu xanh dương và giày màu đen.
- Dịch: Anna mặc một chiếc áo sơ mi nữ màu xanh dương và đi những đôi giày màu đen.
- Giải thích: **eine blaue Bluse** (f, Akk) và **schwarze Schuhe** (PL không mạo từ, `-e`).

**Câu 88** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Wir möchten einen großen Fernseher kaufen.“
- Đáp án: Chúng tôi muốn mua một chiếc tivi lớn.
- Dịch: Chúng tôi muốn mua một chiếc tivi lớn.
- Giải thích: `der Fernseher` (m) Akk → **einen großen Fernseher**.

---

#### NHÓM 10: SẮP XẾP TỪ THÀNH CÂU (`sap_xep_cau` — Câu 89 → 98)

**Câu 89** · `sap_xep_cau`
- Đề: Sắp xếp: [liest | lieber | Mein Bruder | als Comics | Bücher]
- Đáp án: Mein Bruder liest lieber Bücher als Comics.
- Dịch: Anh trai tôi thích đọc sách hơn truyện tranh.
- Giải thích: Cấu trúc so sánh hơn: **Mein Bruder liest lieber Bücher als Comics.**

**Câu 90** · `sap_xep_cau`
- Đề: Sắp xếp: [ist | als | Dieser Mantel | teurer | die Jacke]
- Đáp án: Dieser Mantel ist teurer als die Jacke.
- Dịch: Chiếc áo khoác dài này đắt hơn chiếc áo khoác ngắn.
- Giải thích: **Dieser Mantel ist teurer als die Jacke.**

**Câu 91** · `sap_xep_cau`
- Đề: Sắp xếp: [trinkt | am liebsten | Mein Opa | Kamillentee]
- Đáp án: Mein Opa trinkt am liebsten Kamillentee. / Am liebsten trinkt mein Opa Kamillentee.
- Dịch: Ông tôi thích uống trà hoa cúc nhất.
- Giải thích: **Mein Opa trinkt am liebsten Kamillentee.**

**Câu 92** · `sap_xep_cau`
- Đề: Sắp xếp: [lernt | In unserer Klasse | am besten | Laura]
- Đáp án: In unserer Klasse lernt Laura am besten. / Laura lernt in unserer Klasse am besten.
- Dịch: Trong lớp của chúng tôi Laura học giỏi nhất.
- Giải thích: Động từ `lernt` đứng vị trí 2: **In unserer Klasse lernt Laura am besten.**

**Câu 93** · `sap_xep_cau`
- Đề: Sắp xếp: [möchten | Welchen Käse | kaufen | Sie]
- Đáp án: Welchen Käse möchten Sie kaufen?
- Dịch: Ngài muốn mua loại phô mai nào?
- Giải thích: Câu hỏi với `welch-`: **Welchen Käse möchten Sie kaufen?**

**Câu 94** · `sap_xep_cau`
- Đề: Sắp xếp: [ist | Welche Tasche | besser]
- Đáp án: Welche Tasche ist besser?
- Dịch: Chiếc túi xách nào tốt hơn?
- Giải thích: `Welche Tasche` (Nom) + `ist` + `besser`: **Welche Tasche ist besser?**

**Câu 95** · `sap_xep_cau`
- Đề: Sắp xếp: [möchte | Welches Buch | er | lesen]
- Đáp án: Welches Buch möchte er lesen?
- Dịch: Anh ấy muốn đọc quyển sách nào?
- Giải thích: **Welches Buch möchte er lesen?**

**Câu 96** · `sap_xep_cau`
- Đề: Sắp xếp: [hat | einen braunen Hund | Er | gekauft]
- Đáp án: Er hat einen braunen Hund gekauft.
- Dịch: Anh ấy đã mua một con chó màu nâu.
- Giải thích: Perfekt + cụm tính từ Akk: **Er hat einen braunen Hund gekauft.**

**Câu 97** · `sap_xep_cau`
- Đề: Sắp xếp: [kauft | ein grünes Kleid | Meine Schwester]
- Đáp án: Meine Schwester kauft ein grünes Kleid.
- Dịch: Chị gái tôi mua một chiếc đầm màu xanh lá.
- Giải thích: **Meine Schwester kauft ein grünes Kleid.**

**Câu 98** · `sap_xep_cau`
- Đề: Sắp xếp: [suchen | ein modernes Haus | Wir | im Stadtzentrum]
- Đáp án: Wir suchen ein modernes Haus im Stadtzentrum.
- Dịch: Chúng tôi tìm một ngôi nhà hiện đại ở trung tâm thành phố.
- Giải thích: **Wir suchen ein modernes Haus im Stadtzentrum.**

---

#### NHÓM 11: PHÂN LOẠI `der / die / das` (`phan_loai_giong` — Câu 99 → 102)

**Câu 99** · `phan_loai_giong`
- Đề: Xếp 4 danh từ vào đúng mạo từ: Rock | Bluse | Kleid | Mantel
- Đáp án: Rock = der; Bluse = die; Kleid = das; Mantel = der
- Dịch: chân váy; áo sơ mi nữ; chiếc đầm; áo khoác dài.
- Giải thích: **der Rock**, **die Bluse**, **das Kleid**, **der Mantel**.

**Câu 100** · `phan_loai_giong`
- Đề: Xếp 4 danh từ vào đúng mạo từ: Kühlschrank | Tafel | Mädchen | Käse
- Đáp án: Kühlschrank = der; Tafel = die; Mädchen = das; Käse = der
- Dịch: tủ lạnh; cái bảng; cô gái; phô mai.
- Giải thích: **der Kühlschrank**, **die Tafel**, **das Mädchen** (đuôi `-chen` luôn `das`), **der Käse**.

**Câu 101** · `phan_loai_giong`
- Đề: Xếp 4 danh từ vào đúng mạo từ: Hemd | Jacke | Pullover | Tasche
- Đáp án: Hemd = das; Jacke = die; Pullover = der; Tasche = die
- Dịch: áo sơ mi nam; áo khoác ngắn; áo len; túi xách.
- Giải thích: **das Hemd**, **die Jacke**, **der Pullover**, **die Tasche**.

**Câu 102** · `phan_loai_giong`
- Đề: Xếp 4 danh từ vào đúng mạo từ: Gemüse | Weißkohl | Sprache | Museum
- Đáp án: Gemüse = das; Weißkohl = der; Sprache = die; Museum = das
- Dịch: rau củ; bắp cải trắng; ngôn ngữ; bảo tàng.
- Giải thích: **das Gemüse**, **der Weißkohl**, **die Sprache**, **das Museum**.

---

#### NHÓM 12: TÌM LỖI VÀ SỬA CÂU (`tim_loi_sai` — Câu 103 → 112)

**Câu 103** · `tim_loi_sai`
- Đề: Câu sai: „Ich lese gern Bücher als Comics.“ Hãy sửa lại.
- Đáp án: Ich lese lieber Bücher als Comics.
- Dịch: Tôi thích đọc sách hơn truyện tranh.
- Giải thích: Có `als` phải dùng Komparativ **lieber** (không dùng `gern`). Câu đúng: **Ich lese lieber Bücher als Comics.**

**Câu 104** · `tim_loi_sai`
- Đề: Câu sai: „Mein Bruder ist größer wie ich.“ Hãy sửa lại.
- Đáp án: Mein Bruder ist größer als ich.
- Dịch: Anh trai tôi cao lớn hơn tôi.
- Giải thích: So sánh hơn dùng **als**, không dùng `wie`. Câu đúng: **Mein Bruder ist größer als ich.**

**Câu 105** · `tim_loi_sai`
- Đề: Câu sai: „Dieses Haus ist am größesten.“ Hãy sửa lại.
- Đáp án: Dieses Haus ist am größten.
- Dịch: Ngôi nhà này là lớn nhất.
- Giải thích: Ngoại lệ của `groß`: Superlativ là **am größten** (không thêm `e`). Câu đúng: **Dieses Haus ist am größten.**

**Câu 106** · `tim_loi_sai`
- Đề: Câu sai: „Er trinkt am gernsten Kamillentee.“ Hãy sửa lại.
- Đáp án: Er trinkt am liebsten Kamillentee.
- Dịch: Anh ấy thích uống trà hoa cúc nhất.
- Giải thích: Superlativ bất quy tắc của `gern` là **am liebsten**. Câu đúng: **Er trinkt am liebsten Kamillentee.**

**Câu 107** · `tim_loi_sai`
- Đề: Câu sai: „Welcher Film schaust du gern?“ Hãy sửa lại.
- Đáp án: Welchen Film schaust du gern?
- Dịch: Bạn thích xem bộ phim nào?
- Giải thích: `der Film` (m) là tân ngữ Akkusativ của `schauen` → **Welchen**. Câu đúng: **Welchen Film schaust du gern?**

**Câu 108** · `tim_loi_sai`
- Đề: Câu sai: „Welchen Kühlschrank ist günstiger?“ Hãy sửa lại.
- Đáp án: Welcher Kühlschrank ist günstiger?
- Dịch: Chiếc tủ lạnh nào rẻ hơn?
- Giải thích: `der Kühlschrank` là chủ ngữ Nominativ của `ist` → **Welcher**. Câu đúng: **Welcher Kühlschrank ist günstiger?**

**Câu 109** · `tim_loi_sai`
- Đề: Câu sai: „Welche Mädchen mag er in der Schule?“ Hãy sửa lại.
- Đáp án: Welches Mädchen mag er in der Schule?
- Dịch: Anh ấy thích cô gái nào ở trường?
- Giải thích: `das Mädchen` là giống trung (đuôi `-chen`) → **Welches**. Câu đúng: **Welches Mädchen mag er in der Schule?**

**Câu 110** · `tim_loi_sai`
- Đề: Câu sai: „Ich möchte ein grün Kleid kaufen.“ Hãy sửa lại.
- Đáp án: Ich möchte ein grünes Kleid kaufen.
- Dịch: Tôi muốn mua một chiếc đầm màu xanh lá.
- Giải thích: Tính từ trước `das Kleid` (n) sau `ein` phải thêm `-es` → **ein grünes Kleid**. Câu đúng: **Ich möchte ein grünes Kleid kaufen.**

**Câu 111** · `tim_loi_sai`
- Đề: Câu sai: „Sie isst einen kleine Kuchen.“ Hãy sửa lại.
- Đáp án: Sie isst einen kleinen Kuchen.
- Dịch: Cô ấy ăn một chiếc bánh ngọt nhỏ.
- Giải thích: Giống đực Akkusativ sau `einen` phải thêm `-en` → **einen kleinen Kuchen**. Câu đúng: **Sie isst einen kleinen Kuchen.**

**Câu 112** · `tim_loi_sai`
- Đề: Câu sai: „Ich brauche keine neue Schuhe.“ Hãy sửa lại.
- Đáp án: Ich brauche keine neuen Schuhe.
- Dịch: Tôi không cần những đôi giày mới.
- Giải thích: Số nhiều có mạo từ `keine` → tính từ thêm `-en` → **keine neuen Schuhe**. Câu đúng: **Ich brauche keine neuen Schuhe.**

---

#### NHÓM 13: ĐỌC HIỂU ĐÚNG / SAI — RICHTIG / FALSCH (`dung_sai` — Câu 113 → 118)

**Đoạn văn A** (hiển thị phía trên Câu 113–115):
> *„Sofia und ihr Bruder Ben kaufen heute Kleidung ein. Sofia kauft ein rotes Kleid und eine weiße Bluse. Ben sucht einen warmen Mantel. Im Geschäft gibt es einen grauen Mantel für achtzig Euro und einen blauen Mantel für hundert Euro. Ben findet den blauen Mantel schöner, aber der graue Mantel ist günstiger. Am Ende nimmt Ben den grauen Mantel.“*
> **Dịch:** *„Hôm nay Sofia và anh trai Ben đi mua quần áo. Sofia mua một chiếc đầm đỏ và một chiếc áo sơ mi nữ màu trắng. Ben tìm một chiếc áo khoác dài ấm áp. Trong cửa hàng có một chiếc áo khoác màu xám giá tám mươi euro và một chiếc màu xanh dương giá một trăm euro. Ben thấy chiếc màu xanh dương đẹp hơn, nhưng chiếc màu xám rẻ hơn. Cuối cùng Ben lấy chiếc áo khoác màu xám.“*

**Câu 113** · `dung_sai`
- Đề: Mệnh đề: „Sofia kauft ein grünes Kleid.“
- Đáp án: Falsch
- Dịch: Sofia mua một chiếc đầm màu xanh lá.
- Giải thích: **Falsch** — đoạn văn nói Sofia mua *ein rotes Kleid* (một chiếc đầm màu đỏ).

**Câu 114** · `dung_sai`
- Đề: Mệnh đề: „Der graue Mantel ist günstiger als der blaue Mantel.“
- Đáp án: Richtig
- Dịch: Chiếc áo khoác màu xám rẻ hơn chiếc màu xanh dương.
- Giải thích: **Richtig** — áo màu xám giá 80 Euro, áo màu xanh dương giá 100 Euro (*der graue Mantel ist günstiger*).

**Câu 115** · `dung_sai`
- Đề: Mệnh đề: „Ben kauft am Ende den blauen Mantel.“
- Đáp án: Falsch
- Dịch: Cuối cùng Ben mua chiếc áo khoác màu xanh dương.
- Giải thích: **Falsch** — câu cuối viết *Am Ende nimmt Ben den grauen Mantel* (Ben lấy chiếc màu xám).

**Đoạn văn B** (hiển thị phía trên Câu 116–118):
> *„In unserer Sprachschule lernen wir Deutsch, Englisch und Französisch. Nam spricht sehr gut Englisch, aber er spricht noch besser Deutsch. In der Pause trinkt er gern Tee, am liebsten Kamillentee. Seine Freundin Hoa isst viel Obst, am meisten Äpfel. Sie liest lieber Bücher als Comics.“*
> **Dịch:** *„Ở trường ngoại ngữ của chúng tôi, chúng tôi học tiếng Đức, tiếng Anh và tiếng Pháp. Nam nói tiếng Anh rất giỏi, nhưng cậu ấy nói tiếng Đức còn giỏi hơn nữa. Giờ giải lao cậu ấy thích uống trà, thích nhất là trà hoa cúc. Bạn gái Hoa của cậu ấy ăn nhiều trái cây, nhiều nhất là táo. Cô ấy thích đọc sách hơn truyện tranh.“*

**Câu 116** · `dung_sai`
- Đề: Mệnh đề: „Nam spricht besser Englisch als Deutsch.“
- Đáp án: Falsch
- Dịch: Nam nói tiếng Anh giỏi hơn tiếng Đức.
- Giải thích: **Falsch** — đoạn văn viết *er spricht noch besser Deutsch* (Nam nói tiếng Đức giỏi hơn).

**Câu 117** · `dung_sai`
- Đề: Mệnh đề: „Nam trinkt am liebsten Kamillentee.“
- Đáp án: Richtig
- Dịch: Nam thích uống trà hoa cúc nhất.
- Giải thích: **Richtig** — trùng khớp với câu *trinkt er gern Tee, am liebsten Kamillentee*.

**Câu 118** · `dung_sai`
- Đề: Mệnh đề: „Hoa liest lieber Comics als Bücher.“
- Đáp án: Falsch
- Dịch: Hoa thích đọc truyện tranh hơn sách.
- Giải thích: **Falsch** — đoạn văn viết *Sie liest lieber Bücher als Comics* (cô ấy thích đọc sách hơn truyện tranh).

---

#### NHÓM 14: SẮP XẾP HỘI THOẠI (`hoi_thoai_sap_xep` — Câu 119 → 122)

**Câu 119** · `hoi_thoai_sap_xep`
- Đề: Sắp xếp các lượt lời thành hội thoại đúng. Tình huống: mua tủ lạnh.
- Thứ tự đúng:
  1. A: „Welchen Kühlschrank findest du besser? Diesen oder diesen?“ — Bạn thấy chiếc tủ lạnh nào tốt hơn? Chiếc này hay chiếc này?
  2. B: „Ich finde diesen moderner. Aber welcher ist günstiger?“ — Mình thấy chiếc này hiện đại hơn. Nhưng chiếc nào rẻ hơn?
  3. A: „Dieser weiße hier ist am günstigsten.“ — Chiếc màu trắng này ở đây là rẻ nhất.
  4. B: „Super! Dann kaufen wir diesen.“ — Tuyệt! Vậy chúng ta mua chiếc này.
- Đáp án: 1 → 2 → 3 → 4
- Dịch: (dịch từng lượt như trên)
- Giải thích: Hỏi ý kiến (`Welchen…`) → so sánh (`moderner`, `welcher ist günstiger`) → trả lời (`am günstigsten`) → chốt mua (`diesen`). Thứ tự 1 → 2 → 3 → 4.

**Câu 120** · `hoi_thoai_sap_xep`
- Đề: Sắp xếp các lượt lời thành hội thoại đúng. Tình huống: chọn đầm ở cửa hàng.
- Thứ tự đúng:
  1. Verkäuferin: „Guten Tag! Was suchen Sie?“ — Chào chị! Chị đang tìm gì ạ?
  2. Kundin: „Ich möchte ein grünes Kleid kaufen.“ — Tôi muốn mua một chiếc đầm màu xanh lá.
  3. Verkäuferin: „Welches Kleid gefällt Ihnen besser? Dieses oder dieses?“ — Chị thích chiếc đầm nào hơn? Chiếc này hay chiếc này?
  4. Kundin: „Ich nehme dieses. Es ist am schönsten.“ — Tôi lấy chiếc này. Nó đẹp nhất.
- Đáp án: 1 → 2 → 3 → 4
- Dịch: (dịch từng lượt như trên)
- Giải thích: Hỏi nhu cầu → nêu sản phẩm (`ein grünes Kleid`) → đưa lựa chọn (`Welches…`) → chốt lấy (`dieses`, `am schönsten`). Thứ tự 1 → 2 → 3 → 4.

**Câu 121** · `hoi_thoai_sap_xep`
- Đề: Sắp xếp các lượt lời thành hội thoại đúng. Tình huống: hỏi về sở thích ăn uống.
- Thứ tự đúng:
  1. A: „Isst du gern Obst?“ — Bạn có thích ăn trái cây không?
  2. B: „Ja, ich esse viel Obst, am meisten Äpfel.“ — Có, mình ăn nhiều trái cây, nhiều nhất là táo.
  3. A: „Und was trinkst du am liebsten?“ — Và bạn thích uống gì nhất?
  4. B: „Ich trinke gern Tee, aber lieber trinke ich Saft.“ — Mình thích uống trà, nhưng mình thích uống nước ép hơn.
- Đáp án: 1 → 2 → 3 → 4
- Dịch: (dịch từng lượt như trên)
- Giải thích: Hỏi ăn → trả lời (`viel`, `am meisten`) → hỏi uống (`am liebsten`) → trả lời (`gern`, `lieber`). Thứ tự 1 → 2 → 3 → 4.

**Câu 122** · `hoi_thoai_sap_xep`
- Đề: Sắp xếp các lượt lời thành hội thoại đúng. Tình huống: hỏi về phim và sách.
- Thứ tự đúng:
  1. A: „Welchen Film schaust du heute Abend?“ — Tối nay bạn xem bộ phim nào?
  2. B: „Ich schaue keinen Film. Ich lese lieber ein spannendes Buch.“ — Mình không xem phim. Mình thích đọc một quyển sách hấp dẫn hơn.
  3. A: „Welches Buch liest du gerade?“ — Bạn đang đọc quyển sách nào vậy?
  4. B: „Ich lese diesen neuen Krimi. Er ist sehr gut!“ — Mình đọc quyển truyện trinh thám mới này. Nó rất hay!
- Đáp án: 1 → 2 → 3 → 4
- Dịch: (dịch từng lượt như trên)
- Giải thích: Hỏi phim → từ chối và nêu sở thích đọc sách (`lieber`) → hỏi sách nào (`Welches Buch`) → trả lời (`diesen neuen Krimi`). Thứ tự 1 → 2 → 3 → 4.

---

#### NHÓM 15: 🆕 PHÂN LOẠI NOMINATIV / AKKUSATIV VỚI `welch-` / `dies-` (`phan_loai_cach_chi_dinh` — Câu 123 → 128)

**Câu 123** · `phan_loai_cach_chi_dinh`
- Đề: a) „**Welcher Rock** ist am schönsten?“ · b) „**Welchen Rock** kaufst du?“ · c) „Ich nehme **diesen**.“ · d) „**Dieser** kostet dreißig Euro.“
- Đáp án: a) Nominativ; b) Akkusativ; c) Akkusativ; d) Nominativ
- Dịch: a) Chân váy nào đẹp nhất? b) Bạn mua chân váy nào? c) Tôi lấy chiếc này. d) Chiếc này giá 30 euro.
- Giải thích: a) Chủ ngữ của `ist` → **Nominativ**. b) Tân ngữ của `kaufst` → **Akkusativ**. c) Tân ngữ của `nehme` → **Akkusativ**. d) Chủ ngữ của `kostet` → **Nominativ**.

**Câu 124** · `phan_loai_cach_chi_dinh`
- Đề: a) „**Welche Tafel** ist kaputt?“ · b) „**Welche Wohnung** möchten Sie mieten?“ · c) „**Diese Tasche** ist sehr teuer.“ · d) „Anna kauft **diese Tasche**.“
- Đáp án: a) Nominativ; b) Akkusativ; c) Nominativ; d) Akkusativ
- Dịch: a) Cái bảng nào hỏng? b) Ngài muốn thuê căn hộ nào? c) Chiếc túi này rất đắt. d) Anna mua chiếc túi này.
- Giải thích: a) Chủ ngữ của `ist` → **Nominativ**. b) Tân ngữ của `mieten` → **Akkusativ**. c) Chủ ngữ của `ist` → **Nominativ**. d) Tân ngữ của `kauft` → **Akkusativ**.

**Câu 125** · `phan_loai_cach_chi_dinh`
- Đề: a) „**Welches Buch** möchte er lesen?“ · b) „**Dieses Buch** ist interessant.“ · c) „**Welches Mädchen** lernt am besten?“ · d) „Er mag **dieses Mädchen**.“
- Đáp án: a) Akkusativ; b) Nominativ; c) Nominativ; d) Akkusativ
- Dịch: a) Anh ấy muốn đọc quyển sách nào? b) Quyển sách này thú vị. c) Cô gái nào học giỏi nhất? d) Anh ấy thích cô gái này.
- Giải thích: a) Tân ngữ của `lesen` → **Akkusativ**. b) Chủ ngữ của `ist` → **Nominativ**. c) Chủ ngữ của `lernt` → **Nominativ**. d) Tân ngữ của `mag` → **Akkusativ**.

**Câu 126** · `phan_loai_cach_chi_dinh`
- Đề: a) „**Welchen Käse** möchten Sie kaufen?“ · b) „**Dieser Käse** schmeckt am besten.“ · c) „**Welche Sprachen** sprichst du?“ · d) „**Diese Schuhe** sind zu klein.“
- Đáp án: a) Akkusativ; b) Nominativ; c) Akkusativ; d) Nominativ
- Dịch: a) Ngài muốn mua phô mai nào? b) Loại phô mai này ngon nhất. c) Bạn nói những ngôn ngữ nào? d) Những đôi giày này quá nhỏ.
- Giải thích: a) Tân ngữ của `kaufen` → **Akkusativ**. b) Chủ ngữ của `schmeckt` → **Nominativ**. c) Tân ngữ của `sprichst` → **Akkusativ**. d) Chủ ngữ của `sind` → **Nominativ**.

**Câu 127** · `phan_loai_cach_chi_dinh`
- Đề: a) „**Welcher Pullover** gefällt dir?“ · b) „Ich finde **diesen Pullover** toll.“ · c) „**Welchen Film** schaust du gern?“ · d) „**Dieser Film** ist am spannendsten.“
- Đáp án: a) Nominativ; b) Akkusativ; c) Akkusativ; d) Nominativ
- Dịch: a) Chiếc áo len nào làm bạn hài lòng? b) Tôi thấy chiếc áo len này tuyệt. c) Bạn thích xem bộ phim nào? d) Bộ phim này hấp dẫn nhất.
- Giải thích: a) Chủ ngữ của `gefällt` → **Nominativ**. b) Tân ngữ của `finde` → **Akkusativ**. c) Tân ngữ của `schaust` → **Akkusativ**. d) Chủ ngữ của `ist` → **Nominativ**.

**Câu 128** · `phan_loai_cach_chi_dinh`
- Đề: a) „Wir besuchen **dieses Museum**.“ · b) „**Dieses Museum** ist sehr alt.“ · c) „**Welchen Mantel** trägt dein Vater?“ · d) „**Welcher Mantel** ist wärmer?“
- Đáp án: a) Akkusativ; b) Nominativ; c) Akkusativ; d) Nominativ
- Dịch: a) Chúng tôi tham quan bảo tàng này. b) Bảo tàng này rất cổ. c) Bố bạn mặc chiếc áo khoác dài nào? d) Chiếc áo khoác dài nào ấm hơn?
- Giải thích: a) Tân ngữ của `besuchen` → **Akkusativ**. b) Chủ ngữ của `ist` → **Nominativ**. c) Tân ngữ của `trägt` → **Akkusativ**. d) Chủ ngữ của `ist` → **Nominativ**.

---

#### NHÓM 16: 🆕 ĐIỀN 2 BẬC KOMPARATIV & SUPERLATIV (`chia_bac_so_sanh` — Câu 129 → 136)

**Câu 129** · `chia_bac_so_sanh`
- Đề: Cho Positiv: **viel** (nhiều). Điền `[1] Komparativ` và `[2] Superlativ (có am)`.
- Đáp án: [1] mehr; [2] am meisten
- Dịch: nhiều → nhiều hơn → nhiều nhất.
- Giải thích: Bất quy tắc: `viel` → **mehr** → **am meisten**.

**Câu 130** · `chia_bac_so_sanh`
- Đề: Cho Positiv: **gut** (tốt, giỏi). Điền `[1] Komparativ` và `[2] Superlativ (có am)`.
- Đáp án: [1] besser; [2] am besten
- Dịch: tốt/giỏi → tốt/giỏi hơn → tốt/giỏi nhất.
- Giải thích: Bất quy tắc: `gut` → **besser** → **am besten**.

**Câu 131** · `chia_bac_so_sanh`
- Đề: Cho Positiv: **gern** (thích). Điền `[1] Komparativ` và `[2] Superlativ (có am)`.
- Đáp án: [1] lieber; [2] am liebsten
- Dịch: thích → thích hơn → thích nhất.
- Giải thích: Bất quy tắc: `gern` → **lieber** → **am liebsten**.

**Câu 132** · `chia_bac_so_sanh`
- Đề: Cho Positiv: **groß** (to, lớn). Điền `[1] Komparativ` và `[2] Superlativ (có am)`.
- Đáp án: [1] größer; [2] am größten
- Dịch: to/lớn → to/lớn hơn → to/lớn nhất.
- Giải thích: Umlaut `o → ö`, ngoại lệ Superlativ không thêm `e`: **größer** → **am größten**.

**Câu 133** · `chia_bac_so_sanh`
- Đề: Cho Positiv: **kalt** (lạnh). Điền `[1] Komparativ` và `[2] Superlativ (có am)`.
- Đáp án: [1] kälter; [2] am kältesten
- Dịch: lạnh → lạnh hơn → lạnh nhất.
- Giải thích: Umlaut `a → ä`, tận cùng `-t` nên Superlativ thêm `-esten`: **kälter** → **am kältesten**.

**Câu 134** · `chia_bac_so_sanh`
- Đề: Cho Positiv: **teuer** (đắt). Điền `[1] Komparativ` và `[2] Superlativ (có am)`.
- Đáp án: [1] teurer; [2] am teuersten
- Dịch: đắt → đắt hơn → đắt nhất.
- Giải thích: Komparativ rơi `e` (**teurer**), Superlativ giữ nguyên `teuer` (**am teuersten**).

**Câu 135** · `chia_bac_so_sanh`
- Đề: Cho Positiv: **hoch** (cao). Điền `[1] Komparativ` và `[2] Superlativ (có am)`.
- Đáp án: [1] höher; [2] am höchsten
- Dịch: cao → cao hơn → cao nhất.
- Giải thích: Komparativ bỏ `c` (**höher**), Superlativ giữ `ch` (**am höchsten**).

**Câu 136** · `chia_bac_so_sanh`
- Đề: Cho Positiv: **dunkel** (tối). Điền `[1] Komparativ` và `[2] Superlativ (có am)`.
- Đáp án: [1] dunkler; [2] am dunkelsten
- Dịch: tối → tối hơn → tối nhất.
- Giải thích: Komparativ rơi `e` trước `l` (**dunkler**), Superlativ là **am dunkelsten**.

---

#### NHÓM 17: 🆕 NHÌN THẺ TRỰC QUAN SVG CHỌN CỤM ĐÚNG (`nhin_hinh_chon_cum_akk` — Câu 137 → 142)

**Câu 137** · `nhin_hinh_chon_cum_akk`
- Đề: Hình SVG: 1 chiếc đầm màu xanh lá (`das Kleid`, `grün`). Chọn câu đúng:
- Lựa chọn: A. Ich kaufe einen grünen Kleid. | B. Ich kaufe ein grünes Kleid. | C. Ich kaufe eine grüne Kleid. | D. Ich kaufe ein grün Kleid.
- Đáp án: B. Ich kaufe ein grünes Kleid.
- Dịch: Tôi mua một chiếc đầm màu xanh lá.
- Giải thích: `das Kleid` (n) sau `ein` ở Akkusativ → **Ich kaufe ein grünes Kleid.**

**Câu 138** · `nhin_hinh_chon_cum_akk`
- Đề: Hình SVG: 1 chiếc chân váy màu đỏ (`der Rock`, `rot`). Chọn câu đúng:
- Lựa chọn: A. Sie trägt einen roten Rock. | B. Sie trägt ein rotes Rock. | C. Sie trägt eine rote Rock. | D. Sie trägt einen rote Rock.
- Đáp án: A. Sie trägt einen roten Rock.
- Dịch: Cô ấy mặc một chiếc chân váy màu đỏ.
- Giải thích: `der Rock` (m) sau `einen` ở Akkusativ → **Sie trägt einen roten Rock.**

**Câu 139** · `nhin_hinh_chon_cum_akk`
- Đề: Hình SVG: 2 đôi giày màu nâu (`die Schuhe`, `braun`, không mạo từ). Chọn câu đúng:
- Lựa chọn: A. Er kauft braunen Schuhe. | B. Er kauft braunes Schuhe. | C. Er kauft braune Schuhe. | D. Er kauft brauner Schuhe.
- Đáp án: C. Er kauft braune Schuhe.
- Dịch: Anh ấy mua những đôi giày màu nâu.
- Giải thích: Số nhiều không mạo từ ở Akkusativ thêm `-e` → **Er kauft braune Schuhe.**

**Câu 140** · `nhin_hinh_chon_cum_akk`
- Đề: Hình SVG: 3 chiếc túi xách có nhãn giá — Túi A: `30 €`, Túi B: `50 €`, Túi C: `80 €`. Chọn câu đúng:
- Lựa chọn: A. Tasche C ist am billigsten. | B. Tasche A ist am teuersten. | C. Tasche C ist am teuersten. | D. Tasche B ist teurer als Tasche C.
- Đáp án: C. Tasche C ist am teuersten.
- Dịch: Chiếc túi C là đắt nhất.
- Giải thích: 80 € là giá cao nhất trong 3 túi → **Tasche C ist am teuersten.**

**Câu 141** · `nhin_hinh_chon_cum_akk`
- Đề: Hình SVG: Bàn tay chỉ vào 1 chiếc tủ lạnh (`der Kühlschrank`) trong cửa hàng. Chọn câu đúng:
- Lựa chọn: A. Ich nehme dieser. | B. Ich nehme diese. | C. Ich nehme dieses. | D. Ich nehme diesen.
- Đáp án: D. Ich nehme diesen.
- Dịch: Tôi lấy chiếc này.
- Giải thích: `der Kühlschrank` (m) là tân ngữ Akkusativ của `nehmen` → **Ich nehme diesen.**

**Câu 142** · `nhin_hinh_chon_cum_akk`
- Đề: Hình SVG: 3 căn phòng có diện tích — Phòng A: `12 m²`, Phòng B: `18 m²`, Phòng C: `25 m²`. Chọn câu đúng:
- Lựa chọn: A. Zimmer C ist am größten. | B. Zimmer A ist größer als Zimmer B. | C. Zimmer C ist am größesten. | D. Zimmer B ist am kleinsten.
- Đáp án: A. Zimmer C ist am größten.
- Dịch: Phòng C là rộng nhất.
- Giải thích: 25 m² là lớn nhất; Superlativ của `groß` là **am größten** → **Zimmer C ist am größten.**

---

#### NHÓM 18: 🆕 VIẾT LẠI / CHUYỂN ĐỔI CÂU TỔNG HỢP (`viet_lai_cau_tong_hop` — Câu 143 → 150)

**Câu 143** · `viet_lai_cau_tong_hop`
- Đề: Viết lại câu so sánh hơn: „Ich trinke gern Kaffee, aber Tee mag ich noch mehr.“ → Dùng `lieber … als`: „Ich trinke …“
- Đáp án: Ich trinke lieber Tee als Kaffee.
- Dịch: Tôi thích uống trà hơn cà phê.
- Giải thích: Thích trà hơn cà phê dùng `lieber … als` → **Ich trinke lieber Tee als Kaffee.**

**Câu 144** · `viet_lai_cau_tong_hop`
- Đề: Viết lại câu dùng Superlativ: „Max lernt gut. Leo lernt besser. Anna lernt …“ (Anna giỏi nhất)
- Đáp án: Anna lernt am besten.
- Dịch: Anna học giỏi nhất.
- Giải thích: Superlativ của `gut` là **am besten** → **Anna lernt am besten.**

**Câu 145** · `viet_lai_cau_tong_hop`
- Đề: Chuyển sang câu hỏi dùng `welch-`: „Ich kaufe diesen blauen Pullover.“ → Hỏi „Bạn mua chiếc áo len nào?“ (bạn = du)
- Đáp án: Welchen Pullover kaufst du?
- Dịch: Bạn mua chiếc áo len nào?
- Giải thích: `der Pullover` (m) ở Akkusativ → **Welchen Pullover kaufst du?**

**Câu 146** · `viet_lai_cau_tong_hop`
- Đề: Chuyển sang câu hỏi dùng `welch-`: „Diese Wohnung ist sehr modern.“ → Hỏi „Căn hộ nào rất hiện đại?“
- Đáp án: Welche Wohnung ist sehr modern?
- Dịch: Căn hộ nào rất hiện đại?
- Giải thích: `die Wohnung` (f) ở Nominativ → **Welche Wohnung ist sehr modern?**

**Câu 147** · `viet_lai_cau_tong_hop`
- Đề: Ghép tính từ `alt` vào trước danh từ: „Das Museum ist alt. Ich besuche ein Museum.“ → „Ich besuche …“
- Đáp án: Ich besuche ein altes Museum.
- Dịch: Tôi tham quan một bảo tàng cổ.
- Giải thích: `das Museum` (n) sau `ein` ở Akkusativ → **Ich besuche ein altes Museum.**

**Câu 148** · `viet_lai_cau_tong_hop`
- Đề: Ghép tính từ `klein` vào trước danh từ: „Der Kuchen ist klein. Sie isst einen Kuchen.“ → „Sie isst …“
- Đáp án: Sie isst einen kleinen Kuchen.
- Dịch: Cô ấy ăn một chiếc bánh ngọt nhỏ.
- Giải thích: `der Kuchen` (m) sau `einen` ở Akkusativ → **Sie isst einen kleinen Kuchen.**

**Câu 149** · `viet_lai_cau_tong_hop`
- Đề: Ghép tính từ `blau` vào trước danh từ: „Die Bluse ist blau. Anna trägt eine Bluse.“ → „Anna trägt …“
- Đáp án: Anna trägt eine blaue Bluse.
- Dịch: Anna mặc một chiếc áo sơ mi nữ màu xanh dương.
- Giải thích: `die Bluse` (f) sau `eine` ở Akkusativ → **Anna trägt eine blaue Bluse.**

**Câu 150** · `viet_lai_cau_tong_hop`
- Đề: Trả lời ngắn dùng đại từ chỉ định `dies-` đứng độc lập: „Welchen Schal möchten Sie kaufen?“ → „Tôi lấy chiếc này.“ (`nehmen`)
- Đáp án: Ich nehme diesen.
- Dịch: Tôi lấy chiếc này.
- Giải thích: Thay cho `der Schal` (m) ở Akkusativ → **Ich nehme diesen.**

---

## PHẦN 4: BỘ SINH ĐỀ NGẪU NHIÊN KHÔNG GIỚI HẠN (`SINGLE SOURCE OF TRUTH`)

### 4.1. Nguyên tắc sinh đề
1. Mỗi lần bấm **"Đổi bộ đề ngẫu nhiên mới"**, hệ thống sinh đủ **150 câu** theo đúng phân bổ 18 dạng của Bảng 3.1.
2. **Không trùng lặp** trong cùng 1 bộ đề, **không trùng 150 câu cố định**, và **không trùng câu của Bài 1–16**.
3. Mọi câu hỏi, đáp án, bản dịch, giải thích và `speak_text` phải được sinh từ **cùng một đối tượng dữ liệu** thông qua 3 hàm chuẩn hóa dưới đây (cấm nối chuỗi thủ công ngoài hàm).

### 4.2. Các hàm lõi chuẩn hóa (`Single Source of Truth`)
```python
# 1. Bảng Komparativ & Superlativ chuẩn
KOMP_TABLE = {
    "viel": ("mehr", "am meisten"),
    "gut": ("besser", "am besten"),
    "gern": ("lieber", "am liebsten"),
    "hoch": ("höher", "am höchsten"),
    "nah": ("näher", "am nächsten"),
    "groß": ("größer", "am größten"),
    "alt": ("älter", "am ältesten"),
    "kalt": ("kälter", "am kältesten"),
    "kurz": ("kürzer", "am kürzesten"),
    "warm": ("wärmer", "am wärmsten"),
    "jung": ("jünger", "am jüngsten"),
    "lang": ("länger", "am längsten"),
    "stark": ("stärker", "am stärksten"),
    "teuer": ("teurer", "am teuersten"),
    "dunkel": ("dunkler", "am dunkelsten"),
    "schnell": ("schneller", "am schnellsten"),
    "klein": ("kleiner", "am kleinsten"),
    "billig": ("billiger", "am billigsten"),
    "günstig": ("günstiger", "am günstigsten"),
    "schön": ("schöner", "am schönsten"),
    "modern": ("moderner", "am modernsten"),
    "interessant": ("interessanter", "am interessantesten"),
}

# 2. Hàm chia welch- / dies- (Nom & Akk)
def det_form(stem, gender, case):  # stem: "welch" | "dies"; gender: m/f/n/pl; case: "Nom" | "Akk"
    if gender == "m":
        return stem + ("en" if case == "Akk" else "er")
    if gender == "n":
        return stem + "es"
    return stem + "e"  # f, pl

# 3. Hàm chia tính từ ở Akkusativ
def adj_akk(adj, gender, art_type):  # art_type: "indef" (ein/kein/mein) | "def" (der/dies-/welch-/keine PL) | "zero" (PL không mạo từ)
    stem = {"teuer": "teur", "dunkel": "dunkl", "hoch": "hoh"}.get(adj, adj)
    if gender == "m":
        return stem + "en"
    if gender == "f":
        return stem + "e"
    if gender == "n":
        return stem + ("es" if art_type == "indef" else "e")
    if gender == "pl":
        return stem + ("en" if art_type == "def" else "e")
```

### 4.3. Các Engine sinh đề Bài 17
| Mã | Tên Engine | Dạng bài sinh ra | Ràng buộc bắt buộc |
| :-: | :--- | :--- | :--- |
| **E1** | **Komparativ & Superlativ Engine** | `trac_nghiem`, `dien_khuyet`, `dien_tao_cau`, `chia_bac_so_sanh`, `tim_loi_sai`, `dich_cau_*`, `sap_xep_cau` | Lấy từ `KOMP_TABLE`; cấm sinh `gern … als`, `am größesten`, `am mehrsten`, `teuerer`. |
| **E2** | **Demonstrativ & Frage Engine** | `trac_nghiem`, `dien_khuyet`, `dien_tao_cau`, `phan_loai_cach_chi_dinh`, `noi_o`, `tim_loi_sai` | Dùng `det_form()`; tách rõ động từ Nom (`sein, kosten, schmecken, gefallen`) vs động từ Akk (`kaufen, finden, nehmen, mieten, lesen, schauen, mögen, tragen`). |
| **E3** | **Adjektiv-Akkusativ Engine** | `trac_nghiem`, `dien_khuyet`, `dien_tao_cau`, `nhin_hinh_chon_cum_akk`, `viet_lai_cau_tong_hop`, `tim_loi_sai` | Dùng `adj_akk()`; ghép tính từ với danh từ hợp nghĩa (màu sắc/kích cỡ với quần áo, đồ vật; `modern/alt/groß` với `Haus/Museum/Wohnung`). |
| **E4** | **Arena Extension** | Đấu trường | **Chỉ thêm** 20 câu hỗn hợp Bài 17 (5 Komparativ, 5 Superlativ, 5 `welch-/dies-`, 5 Adjektive im Akk) vào kho Đấu trường, giữ nguyên toàn bộ câu cũ. |

---

## PHẦN 5: KIỂM THỬ TOÀN DIỆN & QA ZERO-BUG (`verify_lesson17_qa.py`)

> **Yêu cầu bắt buộc:** Sau khi code xong, Antigravity IDE phải viết và chạy `verify_lesson17_qa.py`, sửa toàn bộ lỗi cho đến khi 100% test đạt, rồi dán báo cáo theo mẫu Mục 5.5.

### 5.1. Danh sách test tự động bắt buộc
1. `test_zero_regression`: Lưu băm SHA-256 toàn bộ `seed_a1_b*.py` cũ trước khi code; sau khi code 100% file cũ không đổi; `git diff --numstat` trên `verbs_db.js`, `lexikon_db.js`, `arena_generator.py` có số dòng xóa = 0.
2. `test_150_unique_questions`: Đúng 150 câu (mã 1–150), phân bổ đúng `16,16,6,6,8,10,10,8,8,10,4,10,6,4,6,8,6,8`, **0 câu trùng lặp** sau chuẩn hóa.
3. `test_translation_and_explanation`: 100% câu hỏi, thẻ từ vựng, thẻ động từ, đoạn văn có bản dịch tiếng Việt không rỗng; mỗi `Giải thích` chứa đúng chuỗi đáp án.
4. `test_tts_clean`: 100% `speak_text` không rỗng, không chứa `___`, `[1]`, `→`, `↔`, chữ số, emoji, hay chữ tiếng Việt có dấu.
5. `test_grammar_helpers`: Kiểm tra 100% hàm `KOMP_TABLE`, `det_form()`, `adj_akk()` và đối chiếu chéo với đáp án của 150 câu cố định + 5.000 câu sinh ngẫu nhiên.
6. `test_no_whiteboard_typos`: Đảm bảo không còn `*gern ... als*`, `*Kamilentee*`, `*am größesten*` ở bất kỳ đáp án đúng hay câu mẫu nào.
7. `test_ui_18_chips_and_layout`: 18 chip bộ lọc tăng dần theo STT, nhãn `Đủ 18 Dạng` tính động, tiêu đề danh mục trái không bị che ở 360px và 1280px, không có iframe/link YouTube.

### 5.2. Mẫu báo cáo QA bắt buộc dán vào phản hồi sau khi hoàn thành
```
BÁO CÁO QA BÀI 17
- Số câu hỏi: 150 / 150 (18 dạng: 16,16,6,6,8,10,10,8,8,10,4,10,6,4,6,8,6,8)   [ĐẠT/KHÔNG ĐẠT]
- Câu trùng nhau: 0                                                          [ĐẠT/KHÔNG ĐẠT]
- Thẻ danh từ thêm mới / bỏ qua vì trùng: X / Y
- Thẻ động từ thêm mới / bỏ qua vì trùng: X / Y
- test_grammar_helpers (Komparativ, Superlativ, dies-/welch-, Adjektiv Akk)  [ĐẠT/KHÔNG ĐẠT]
- test_no_whiteboard_typos (đã chuẩn hóa lieber...als, Kamillentee...)       [ĐẠT/KHÔNG ĐẠT]
- Test TTS sạch 100% nút 🔊 (không ký tự thừa, không đọc chữ số)             [ĐẠT/KHÔNG ĐẠT]
- Chip bộ lọc tăng dần theo STT, nhãn "Đủ 18 Dạng" tính động                 [ĐẠT/KHÔNG ĐẠT]
- Tiêu đề danh mục không bị che (360px và 1280px)                            [ĐẠT/KHÔNG ĐẠT]
- Bộ sinh ngẫu nhiên: 200 bộ không trùng, 5.000 câu đúng                     [ĐẠT/KHÔNG ĐẠT]
- Zero-Regression (băm bài cũ, git diff không xóa dòng nào, lesson_order)    [ĐẠT/KHÔNG ĐẠT]
- Giao diện các bài cũ (Bài 1–16) vẫn chạy đúng                              [ĐẠT/KHÔNG ĐẠT]
- Các lỗi đã phát hiện và đã sửa: (liệt kê)
```