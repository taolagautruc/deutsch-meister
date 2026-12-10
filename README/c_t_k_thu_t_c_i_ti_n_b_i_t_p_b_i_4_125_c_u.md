# ĐẶC TẢ KỸ THUẬT VÀ NỘI DUNG: CẢI TIẾN PHẦN BÀI TẬP BÀI 4 — "MENSCHEN UND HÄUSER"
## Nhà ở & Nội thất (Möbel) · Cách 1 (Nominativ) vs. Cách 4 (Akkusativ) · Mạo từ sở hữu (9 ngôi) · 9 cặp tính từ đối lập
### Nâng cấp 50 → 125 bài tập · 16 dạng · Bộ sinh đề ngẫu nhiên · QA Zero-Bug

**Gửi Antigravity IDE,**
Đây là tài liệu đặc tả **duy nhất và đầy đủ** để nâng cấp **Phần 2 (Bài tập) của Bài 4** từ 50 câu lên **125 câu hỏi độc nhất** thuộc **16 dạng bài đa dạng** (kế thừa trực tiếp các dạng bài và UI component đã có ở các bài dưới như Bài 5, Bài 6, Bài 14, Bài 15, Bài 16), kèm bộ sinh đề ngẫu nhiên và bộ kiểm thử tự động `verify_lesson4_qa.py`. **Hãy đọc kỹ từng mục và tuân thủ tuyệt đối.** Toàn bộ 125 câu hỏi, lựa chọn, đáp án, bản dịch tiếng Việt và giải thích đã được soạn sẵn ở Phần 2; **Antigravity IDE chỉ thực hiện phần code**, không tự ý rút gọn, không tự đổi nghĩa, không tự bỏ câu hay thêm câu ngoài đặc tả (trừ bộ sinh ngẫu nhiên tuân thủ chặt chẽ Phần 3).

---

## CHỈ THỊ TỐI CAO (ĐỌC TRƯỚC KHI LÀM BẤT CỨ ĐIỀU GÌ)

### 0.1. Cô lập phạm vi tuyệt đối — TUYỆT ĐỐI KHÔNG ĐỘNG VÀO PHẦN / BÀI KHÁC
1. **CHỈ ĐƯỢC LÀM ĐÚNG NHỮNG GÌ ĐƯỢC YÊU CẦU TRONG FILE NÀY.**
2. **Tuyệt đối không sửa, không xóa, không ghi đè** bất kỳ phần nào ngoài **Phần Bài tập của Bài 4**, bao gồm:
   - Toàn bộ **Bài 1 (P1 & P2), Bài 2, Bài 3** (cả Lý thuyết và Bài tập — đã nghiệm thu hoàn chỉnh).
   - **Phần 1 (Lý thuyết & Từ vựng) của Bài 4** (đã nghiệm thu hoàn chỉnh).
   - Toàn bộ **Bài 5 đến Bài 18** (cả Lý thuyết, Từ vựng, Bài tập, sơ đồ SVG).
   - Các file dùng chung: `verbs_db.js`, `lexikon_db.js`, `arena_generator.py`, hệ thống đăng nhập, bảng xếp hạng, tính EXP tổng, tiến độ các bài khác.
3. **Kế thừa component hiện có từ các bài dưới (Bài 5, 6, 14, 15, 16...):**
   - Khảo sát trực tiếp mã nguồn các bài 150 câu hiện có để dùng đúng `type` / schema dữ liệu của từng dạng bài (`trac_nghiem`, `dien_khuyet`, `dich_nghia_vd`, `dich_nghia_dv`, `noi_o`, `dien_tao_cau`, `nghe_dien`, `dich_cau_vd`, `dich_cau_dv`, `sap_xep_cau`, `phan_loai_giong`, `tim_loi_sai`, `dung_sai`, `hoi_thoai_sap_xep`, `phan_loai_cach`, `viet_lai_cau`).
   - **Cấm sửa đổi phá vỡ (breaking change)** trên các component render dùng chung. Nếu Bài 4 cần nhãn/cấu hình riêng (ví dụ: Dạng 15 chỉ phân loại 2 cột `Nominativ / Akkusativ` thay vì 3 cột `Nominativ / Akkusativ / Dativ`), chỉ truyền qua `config`/`props` riêng trong dữ liệu Bài 4.

### 0.2. Các lỗi của bản Bài 4 cũ (50 câu) bắt buộc phải loại bỏ
1. **Xóa sạch bug mất đề bài:** Bản cũ có 5 câu Dynamic (Câu 12, 23, 24, 32, 50) bị mất câu gốc trên UI. Bản mới **100% cả 125 câu phải hiển thị đầy đủ nội dung đề bài**.
2. **Loại bỏ kiến thức lạc bài:** Bỏ câu chia `haben` Präteritum (Câu 22 cũ) và từ vựng ngoài Bài 4 (`Schlüssel`).
3. **Loại bỏ trùng lặp:** Không lặp đi lặp lại cùng vài câu trong bức thư Julia ở nhiều dạng bài.
4. **Chuẩn chính tả thư tiếng Đức:** Sau dấu phẩy lời chào `Liebe Claudia,` phải viết thường (`wir haben...`) và **KHÔNG đặt dấu phẩy** sau `Viele Grüße`.

### 0.3. Quy tắc bắt buộc chống lặp lại lỗi cũ (ZERO-BUG)
1. **Dịch nghĩa chuẩn & đầy đủ 100%:** Mọi câu tiếng Đức trong 125 câu bài tập đều phải có bản dịch tiếng Việt chính xác, sát ngữ cảnh.
2. **Voice `de-DE` sạch 100%:** Mọi nút 🔊 phải có `speak_text` là chuỗi tiếng Đức hoàn chỉnh, sạch (không chứa `___`, `[1]`, `→`, `↔`, `/`, emoji, tiếng Việt). Ở dạng điền khuyết / nghe điền, nút 🔊 phát **câu tiếng Đức hoàn chỉnh đã điền đáp án**.
3. **Giải thích khớp đáp án:** Phần giải thích **luôn chứa đáp án đúng**, không mâu thuẫn với đáp án.
4. **Tuyệt đối không lộ đáp án ở dòng Hướng dẫn:** Dạng `dien_tao_cau` (Điền 2 chỗ trống) dùng ví dụ minh họa `(ví dụ: das, neu)` — **không trùng đáp án của bất kỳ câu nào**.
5. **Tách biệt `displayAnswer` và `acceptedAnswers`:** Hiển thị 1–2 đáp án chuẩn đẹp trên UI; mở rộng tối đa biến thể đồng nghĩa hợp lệ trong `acceptedAnswers` (không phân biệt hoa/thường khi chấm, bỏ dấu chấm cuối, nhưng **kiểm tra chặt Umlaut `ä, ö, ü` và `ß`**).
6. **UI bộ lọc & tab:** 16 chip bộ lọc sắp **tăng dần theo STT bảng 1.1**, tổng `Tất cả (125)`, số lượng trong ngoặc khớp dữ liệu thật; nhãn tab bài tập tính động (**`Đủ 16 Dạng`**).
7. **Bắt buộc chạy `verify_lesson4_qa.py`** (Phần 4), dán báo cáo kết quả và **đẩy code lên GitHub** (Phần 5) trước khi báo hoàn thành.

---

## PHẦN 1: BẢNG PHÂN BỔ 125 CÂU THEO 16 DẠNG BÀI

### 1.1. Bảng phân bổ 16 dạng bài
| STT | Mã dạng (`type`) | Tên dạng bài hiển thị | Số lượng | Mã câu | Trọng tâm kiến thức Bài 4 |
| :-: | :--- | :--- | :-: | :-: | :--- |
| 1 | `trac_nghiem` | Trắc nghiệm | **14** | 1–14 | Bẫy Nominativ/Akkusativ, 9 ngôi sở hữu (`eure/euren`, `sein/ihr/Ihr`), đại từ thay thế |
| 2 | `dien_khuyet` | Điền khuyết | **14** | 15–28 | Mạo từ bất định, phủ định `kein-`, phó từ `zu`, sở hữu 9 ngôi |
| 3 | `dich_nghia_vd` | Dịch từ: Việt → Đức | **6** | 29–34 | Từ vựng nhà ở, nội thất (kèm mạo từ `der/die/das`) & tính từ |
| 4 | `dich_nghia_dv` | Dịch từ: Đức → Việt | **6** | 35–40 | Danh từ nội thất, số nhiều `die Möbel`, tính từ đối lập |
| 5 | `noi_o` | Nối ô (Matching) | **6** | 41–46 | 9 cặp tính từ đối lập, phòng `-zimmer`, số nhiều, sở hữu, Akkusativ |
| 6 | `dien_tao_cau` | Điền 2 chỗ trống tạo câu | **10** | 47–56 | Lần 1 → Lần 2 (`einen → den`), Nom.+Akk., `euer/euren`, đại từ thay thế |
| 7 | `nghe_dien` | Nghe `de-DE` và điền từ | **10** | 57–66 | Nghe phân biệt `einen/keinen/euren`, nội thất, tính từ và chép câu |
| 8 | `dich_cau_vd` | Dịch câu: Việt → Đức | **8** | 67–74 | Miêu tả nhà cửa, phòng ốc, nội thất, `es gibt`, `finden` |
| 9 | `dich_cau_dv` | Dịch câu: Đức → Việt | **8** | 75–82 | Hiểu câu phức `aber/und`, `im ersten Stock`, `zu + Adj.` |
| 10 | `sap_xep_cau` | Sắp xếp từ thành câu | **8** | 83–90 | Đảo ngữ `Oben gibt es...`, `Im Bad gibt es...`, câu hỏi sở hữu |
| 11 | `phan_loai_giong` | Phân loại `der / die / das` | **5** | 91–95 | Toàn bộ 30 danh từ không gian sống & đồ nội thất Bài 4 |
| 12 | `tim_loi_sai` | Tìm lỗi và sửa câu | **8** | 96–103 | Lỗi `sein + einen`, `es gibt + ein`, `euere/eueren`, chia đuôi tính từ |
| 13 | `dung_sai` | Đọc hiểu Đúng / Sai | **6** | 104–109 | 2 văn bản × 3 mệnh đề (Thư của Julia + Tin cho thuê nhà *Wohnungsanzeige*) |
| 14 | `hoi_thoai_sap_xep` | Sắp xếp hội thoại | **4** | 110–113 | Hỏi thăm nhà mới, xem căn hộ, mua nội thất, xác nhận chủ sở hữu |
| 15 | `phan_loai_cach` | Phân loại Nominativ / Akkusativ | **6** | 114–119 | Mỗi câu 4 mệnh đề có cụm in đậm → chọn đúng Cách 1 / Cách 4 |
| 16 | `viet_lai_cau` | Viết lại & Biến đổi câu | **6** | 120–125 | Nom.→Akk., phủ định `kein-`, đổi `von + Tên` → sở hữu, đổi ngôi, số nhiều |
| | | **TỔNG CỘNG BÀI 4** | **125** | **1–125** | **100% độc nhất · Khớp Lý thuyết Bài 4 · QA Zero-Bug** |

---

## PHẦN 2: DANH SÁCH CHI TIẾT 125 CÂU HỎI ĐỘC NHẤT

### NHÓM 1: TRẮC NGHIỆM (`trac_nghiem` — Câu 1 → 14)

**Câu 1** · `trac_nghiem`
- Đề: Chọn mạo từ đúng: „Das ist ___ Kühlschrank.“
- Lựa chọn: A. ein | B. einen | C. den | D. eine
- Đáp án: A. ein
- Dịch: Đó là một chiếc tủ lạnh.
- Giải thích: Động từ `sein` (`ist`) luôn đi với Cách 1 (Nominativ), nên `der Kühlschrank` dùng **ein** (không đổi sang `einen`).

**Câu 2** · `trac_nghiem`
- Đề: Chọn mạo từ đúng: „Oben gibt es ___ Balkon.“
- Lựa chọn: A. ein | B. der | C. eine | D. einen
- Đáp án: D. einen
- Dịch: Ở phía trên có một ban công.
- Giải thích: Cấu trúc `es gibt` luôn đi với Cách 4 (Akkusativ); `der Balkon` (giống đực) đổi `ein →` **einen**.

**Câu 3** · `trac_nghiem`
- Đề: Chọn mạo từ đúng: „Ich finde ___ Garten sehr schön.“
- Lựa chọn: A. die | B. den | C. der | D. das
- Đáp án: B. den
- Dịch: Tôi thấy khu vườn đó rất đẹp.
- Giải thích: `finden` đòi hỏi Akkusativ; `der Garten` (giống đực) đổi `der →` **den**.

**Câu 4** · `trac_nghiem`
- Đề: Chọn mạo từ đúng: „Das Wohnzimmer ist groß, aber ich finde ___ Küche zu klein.“
- Lựa chọn: A. den | B. der | C. die | D. das
- Đáp án: C. die
- Dịch: Phòng khách thì rộng, nhưng tôi thấy phòng bếp quá nhỏ.
- Giải thích: `die Küche` là giống cái, ở Akkusativ mạo từ **die** giữ nguyên.

**Câu 5** · `trac_nghiem`
- Đề: Chọn mạo từ đúng: „Ich brauche ___ Bett für mein Schlafzimmer.“
- Lựa chọn: A. ein | B. einen | C. eine | D. den
- Đáp án: A. ein
- Dịch: Tôi cần một chiếc giường cho phòng ngủ của tôi.
- Giải thích: `das Bett` là giống trung, ở Akkusativ mạo từ bất định **ein** giữ nguyên.

**Câu 6** · `trac_nghiem`
- Đề: Chọn từ phủ định đúng: „Wir kaufen ___ Fernseher. Er ist zu teuer.“
- Lựa chọn: A. kein | B. keine | C. keinen | D. nicht
- Đáp án: C. keinen
- Dịch: Chúng tôi không mua tivi. Nó quá đắt.
- Giải thích: `der Fernseher` (giống đực) đứng sau `kaufen` (Akkusativ) → phủ định bằng **keinen**.

**Câu 7** · `trac_nghiem`
- Đề: Chọn từ phủ định đúng: „Hier gibt es ___ Toiletten.“
- Lựa chọn: A. kein | B. keinen | C. nicht | D. keine
- Đáp án: D. keine
- Dịch: Ở đây không có nhà vệ sinh nào.
- Giải thích: `die Toiletten` là danh từ số nhiều → phủ định ở Akkusativ dùng **keine**.

**Câu 8** · `trac_nghiem`
- Đề: Chọn đại từ nhân xưng thay thế: „Das Haus hat einen Flur. ___ ist lang und dunkel.“
- Lựa chọn: A. Es | B. Er | C. Ihn | D. Sie
- Đáp án: B. Er
- Dịch: Ngôi nhà có một hành lang. Nó dài và tối.
- Giải thích: Thay thế chủ ngữ cho danh từ giống đực `der Flur` dùng `er` (viết hoa đầu câu: **Er**).

**Câu 9** · `trac_nghiem`
- Đề: Chọn đại từ nhân xưng thay thế: „Ich kaufe eine Lampe. ___ ist modern und günstig.“
- Lựa chọn: A. Er | B. Es | C. Sie | D. Ihr
- Đáp án: C. Sie
- Dịch: Tôi mua một cây đèn. Nó hiện đại và giá phải chăng.
- Giải thích: Thay thế chủ ngữ cho danh từ giống cái `die Lampe` dùng `sie` (viết hoa đầu câu: **Sie**).

**Câu 10** · `trac_nghiem`
- Đề: Chọn mạo từ sở hữu đúng: „Sind das ___ Kinder, Maria und Lukas?“ (nói chuyện với 2 người bạn)
- Lựa chọn: A. euer | B. eure | C. euren | D. euere
- Đáp án: B. eure
- Dịch: Maria và Lukas, đó có phải là các con của hai bạn không?
- Giải thích: Ngôi `ihr` có gốc `euer-`; khi thêm `-e` cho số nhiều (`Kinder`) bắt buộc rụng chữ `e` ở giữa → **eure**.

**Câu 11** · `trac_nghiem`
- Đề: Chọn mạo từ sở hữu đúng: „Maria und Lukas, ich finde ___ Garten sehr schön!“
- Lựa chọn: A. euer | B. eure | C. euren | D. eueren
- Đáp án: C. euren
- Dịch: Maria và Lukas ơi, mình thấy khu vườn của hai bạn rất đẹp!
- Giải thích: `der Garten` (giống đực) ở Akkusativ sau `finden` + ngôi `ihr` → `euer-` + `-en` rụng `e` thành **euren**.

**Câu 12** · `trac_nghiem`
- Đề: Chọn mạo từ sở hữu đúng: „Das ist Anna. Sie sucht ___ Spiegel.“
- Lựa chọn: A. seinen | B. ihren | C. ihr | D. ihre
- Đáp án: B. ihren
- Dịch: Đây là Anna. Cô ấy đang tìm chiếc gương của mình.
- Giải thích: Chủ sở hữu là Anna (`sie` → `ihr-`), `der Spiegel` (giống đực) ở Akkusativ sau `suchen` → **ihren**.

**Câu 13** · `trac_nghiem`
- Đề: Chọn mạo từ sở hữu đúng: „Das ist Peter. ___ Wohnung liegt im ersten Stock.“
- Lựa chọn: A. Seine | B. Ihre | C. Sein | D. Seinen
- Đáp án: A. Seine
- Dịch: Đây là Peter. Căn hộ của anh ấy nằm ở lầu 1 (tầng 2).
- Giải thích: Chủ sở hữu là Peter (`er` → `sein-`), `die Wohnung` (giống cái) làm chủ ngữ Nominativ → **Seine**.

**Câu 14** · `trac_nghiem`
- Đề: Chọn mạo từ sở hữu lịch sự đúng: „Herr Müller, ich finde ___ Schrank sehr modern.“
- Lựa chọn: A. Ihr | B. Ihre | C. Ihren | D. ihren
- Đáp án: C. Ihren
- Dịch: Ông Müller, tôi thấy chiếc tủ của ông rất hiện đại.
- Giải thích: Ngôi lịch sự `Sie` luôn viết hoa `Ihr-`; `der Schrank` (giống đực) ở Akkusativ sau `finden` → **Ihren**.

---

### NHÓM 2: ĐIỀN KHUYẾT — 1 CHỖ TRỐNG (`dien_khuyet` — Câu 15 → 28)

**Câu 15** · `dien_khuyet`
- Đề: Điền mạo từ bất định: „Wir haben ___ Haus. Es ist sehr alt.“
- Đáp án: ein
- Dịch: Chúng tôi có một ngôi nhà. Nó rất cũ.
- Giải thích: `das Haus` là giống trung nên ở Akkusativ giữ nguyên **ein**.

**Câu 16** · `dien_khuyet`
- Đề: Điền mạo từ bất định: „Das Haus hat ___ Flur.“
- Đáp án: einen
- Dịch: Ngôi nhà có một hành lang.
- Giải thích: `der Flur` (giống đực) đứng sau `hat` (Akkusativ) → **einen**.

**Câu 17** · `dien_khuyet`
- Đề: Điền mạo từ phủ định (`kein-`): „Die Wohnung hat ___ Keller.“
- Đáp án: keinen
- Dịch: Căn hộ không có tầng hầm.
- Giải thích: `der Keller` (giống đực) ở Akkusativ → phủ định là **keinen**.

**Câu 18** · `dien_khuyet`
- Đề: Điền mạo từ phủ định (`kein-`): „Das Zimmer hat ___ Fenster.“
- Đáp án: kein
- Dịch: Căn phòng không có cửa sổ.
- Giải thích: `das Fenster` (giống trung) ở Akkusativ giữ nguyên **kein**.

**Câu 19** · `dien_khuyet`
- Đề: Điền mạo từ phủ định (`kein-`): „Das Haus hat ___ Garage.“
- Đáp án: keine
- Dịch: Ngôi nhà không có ga-ra.
- Giải thích: `die Garage` (giống cái) ở Akkusativ giữ nguyên **keine**.

**Câu 20** · `dien_khuyet`
- Đề: Điền phó từ mang sắc thái phàn nàn („quá mức“): „Ich finde die Küche ___ klein.“
- Đáp án: zu
- Dịch: Tôi thấy phòng bếp quá nhỏ.
- Giải thích: Phó từ **zu** + tính từ (`zu klein`) diễn tả mức độ quá mong muốn.

**Câu 21** · `dien_khuyet`
- Đề: Điền mạo từ sở hữu của ngôi `wir`: „Das ist ___ Wohnung.“ (Căn hộ của chúng tôi)
- Đáp án: unsere
- Dịch: Đó là căn hộ của chúng tôi.
- Giải thích: Ngôi `wir` (`unser-`) + `die Wohnung` (giống cái, Nominativ) → **unsere**.

**Câu 22** · `dien_khuyet`
- Đề: Điền mạo từ sở hữu của ngôi `wir`: „Wir suchen ___ Bücherregal.“ (Kệ sách của chúng tôi)
- Đáp án: unser
- Dịch: Chúng tôi đang tìm kệ sách của mình.
- Giải thích: `das Bücherregal` là giống trung nên ở Akkusativ giữ nguyên **unser**.

**Câu 23** · `dien_khuyet`
- Đề: Điền mạo từ sở hữu của ngôi `du`: „Paul, ich finde ___ Schrank sehr modern.“ (Cái tủ của bạn)
- Đáp án: deinen
- Dịch: Paul, mình thấy cái tủ của bạn rất hiện đại.
- Giải thích: Ngôi `du` (`dein-`) + `der Schrank` (giống đực, Akkusativ) → **deinen**.

**Câu 24** · `dien_khuyet`
- Đề: Điền mạo từ sở hữu của ngôi `du`: „Anna, ist das ___ Lampe?“ (Cây đèn của bạn)
- Đáp án: deine
- Dịch: Anna, đó có phải là cây đèn của bạn không?
- Giải thích: Ngôi `du` (`dein-`) + `die Lampe` (giống cái, Nominativ) → **deine**.

**Câu 25** · `dien_khuyet`
- Đề: Điền mạo từ sở hữu của ngôi `sie` (họ): „Paul und Lisa wohnen hier. Ich finde ___ Haus sehr schön.“
- Đáp án: ihr
- Dịch: Paul và Lisa sống ở đây. Tôi thấy ngôi nhà của họ rất đẹp.
- Giải thích: Ngôi `sie` (họ → `ihr-`) + `das Haus` (giống trung, Akkusativ) → **ihr**.

**Câu 26** · `dien_khuyet`
- Đề: Điền mạo từ bất định: „Ich kaufe ___ Tisch, aber er ist ein bisschen teuer.“
- Đáp án: einen
- Dịch: Tôi mua một cái bàn, nhưng nó hơi đắt một chút.
- Giải thích: `der Tisch` (giống đực) đứng sau `kaufe` (Akkusativ) → **einen**.

**Câu 27** · `dien_khuyet`
- Đề: Điền mạo từ bất định: „Im Bad gibt es ___ Spiegel.“
- Đáp án: einen
- Dịch: Trong phòng tắm có một chiếc gương.
- Giải thích: `der Spiegel` (giống đực) đứng sau `es gibt` (Akkusativ) → **einen**.

**Câu 28** · `dien_khuyet`
- Đề: Điền mạo từ sở hữu lịch sự của ngôi `Sie`: „Frau Schiller, ist das ___ Arbeitszimmer?“
- Đáp án: Ihr
- Dịch: Bà Schiller, đó có phải là phòng làm việc của bà không?
- Giải thích: Ngôi lịch sự `Sie` luôn viết hoa **Ihr** (`das Arbeitszimmer` giống trung, Nominativ).

---

### NHÓM 3: DỊCH TỪ: VIỆT → ĐỨC (`dich_nghia_vd` — Câu 29 → 34)

**Câu 29** · `dich_nghia_vd`
- Đề: Dịch sang tiếng Đức (kèm mạo từ `der / die / das`): „tủ lạnh“
- Đáp án: der Kühlschrank
- Dịch: tủ lạnh = der Kühlschrank
- Giải thích: Tủ lạnh là **der Kühlschrank** (ghép từ `kühl` + `der Schrank`, số nhiều: `die Kühlschränke`).

**Câu 30** · `dich_nghia_vd`
- Đề: Dịch sang tiếng Đức (kèm mạo từ `der / die / das`): „phòng làm việc“
- Đáp án: das Arbeitszimmer
- Dịch: phòng làm việc = das Arbeitszimmer
- Giải thích: Mọi phòng ghép với `-zimmer` đều mang giống trung → **das Arbeitszimmer**.

**Câu 31** · `dich_nghia_vd`
- Đề: Dịch sang tiếng Đức (kèm mạo từ `der / die / das`): „bồn rửa bát“
- Đáp án: die Spüle
- Dịch: bồn rửa bát = die Spüle
- Giải thích: Bồn rửa bát là **die Spüle** (số nhiều: `die Spülen`).

**Câu 32** · `dich_nghia_vd`
- Đề: Dịch sang tiếng Đức (kèm mạo từ `der / die / das`): „tầng hầm“
- Đáp án: der Keller
- Dịch: tầng hầm = der Keller
- Giải thích: Tầng hầm là **der Keller** (số nhiều giữ nguyên: `die Keller`).

**Câu 33** · `dich_nghia_vd`
- Đề: Dịch sang tiếng Đức (kèm mạo từ `der / die / das`): „sân hiên / hiên nhà“
- Đáp án: die Terrasse
- Dịch: sân hiên = die Terrasse
- Giải thích: Sân hiên / hiên nhà là **die Terrasse** (số nhiều: `die Terrassen`).

**Câu 34** · `dich_nghia_vd`
- Đề: Dịch tính từ sang tiếng Đức: „ấm cúng, thoải mái“
- Đáp án: gemütlich
- Dịch: ấm cúng, thoải mái = gemütlich
- Giải thích: Tính từ **gemütlich** (trái nghĩa: `ungemütlich`).

---

### NHÓM 4: DỊCH TỪ: ĐỨC → VIỆT (`dich_nghia_dv` — Câu 35 → 40)

**Câu 35** · `dich_nghia_dv`
- Đề: Dịch sang tiếng Việt: „das Wohnheim“
- Đáp án: ký túc xá / khu ký túc xá / ký túc xá sinh viên
- Dịch: das Wohnheim = ký túc xá
- Giải thích: **das Wohnheim** (số nhiều: `die Wohnheime`) nghĩa là ký túc xá.

**Câu 36** · `dich_nghia_dv`
- Đề: Dịch sang tiếng Việt: „der Teppich“
- Đáp án: tấm thảm / thảm / cái thảm
- Dịch: der Teppich = tấm thảm
- Giải thích: **der Teppich** (số nhiều: `die Teppiche`) nghĩa là tấm thảm.

**Câu 37** · `dich_nghia_dv`
- Đề: Dịch sang tiếng Việt: „das Bücherregal“
- Đáp án: kệ sách / giá sách / tủ sách
- Dịch: das Bücherregal = kệ sách, giá sách
- Giải thích: **das Bücherregal** ghép từ `Bücher` (sách) + `das Regal` (cái kệ).

**Câu 38** · `dich_nghia_dv`
- Đề: Dịch sang tiếng Việt: „die Möbel (Pl.)“
- Đáp án: đồ nội thất / nội thất / đồ đạc
- Dịch: die Möbel = đồ nội thất
- Giải thích: **die Möbel** thường chỉ dùng ở số nhiều, nghĩa là đồ nội thất.

**Câu 39** · `dich_nghia_dv`
- Đề: Dịch sang tiếng Việt: „altmodisch“
- Đáp án: lỗi thời / kiểu cũ / cũ kỹ
- Dịch: altmodisch = lỗi thời, kiểu cũ
- Giải thích: **altmodisch** là từ trái nghĩa của `modern` (hiện đại).

**Câu 40** · `dich_nghia_dv`
- Đề: Dịch sang tiếng Việt: „günstig“
- Đáp án: giá phải chăng / hợp lý / rẻ
- Dịch: günstig = giá phải chăng, hợp lý
- Giải thích: **günstig** (giá phải chăng, hợp lý) trái nghĩa với `teuer` (đắt đỏ).

---

### NHÓM 5: NỐI Ô (`noi_o` — Câu 41 → 46, mỗi bài 4 cặp)

**Câu 41** · `noi_o`
- Đề: Nối 4 cặp tính từ đối lập (Nhóm 1). Cột trái: hell | groß | lang | neu. Cột phải: alt | dunkel | kurz | klein.
- Đáp án: hell ↔ dunkel; groß ↔ klein; lang ↔ kurz; neu ↔ alt
- Dịch: sáng – tối; rộng – nhỏ; dài – ngắn; mới – cũ.
- Giải thích: 4 cặp tính từ cơ bản: **hell/dunkel**, **groß/klein**, **lang/kurz**, **neu/alt**.

**Câu 42** · `noi_o`
- Đề: Nối 4 cặp tính từ đối lập (Nhóm 2). Cột trái: schön | modern | gemütlich | günstig. Cột phải: teuer | ungemütlich | hässlich | altmodisch.
- Đáp án: schön ↔ hässlich; modern ↔ altmodisch; gemütlich ↔ ungemütlich; günstig ↔ teuer
- Dịch: đẹp – xấu; hiện đại – lỗi thời; ấm cúng – không ấm cúng; phải chăng – đắt.
- Giải thích: **schön/hässlich**, **modern/altmodisch**, **gemütlich/ungemütlich**, **günstig/teuer**.

**Câu 43** · `noi_o`
- Đề: Nối 4 phòng ghép `-zimmer` với nghĩa tiếng Việt. Cột trái: das Wohnzimmer | das Schlafzimmer | das Badezimmer | das Esszimmer. Cột phải: phòng ăn | phòng ngủ | phòng khách | phòng tắm.
- Đáp án: das Wohnzimmer ↔ phòng khách; das Schlafzimmer ↔ phòng ngủ; das Badezimmer ↔ phòng tắm; das Esszimmer ↔ phòng ăn
- Dịch: phòng khách; phòng ngủ; phòng tắm; phòng ăn.
- Giải thích: Tất cả các phòng ghép `-zimmer` đều mang giống trung `das`.

**Câu 44** · `noi_o`
- Đề: Nối 4 đồ nội thất với dạng số nhiều (Plural) chuẩn. Cột trái: der Schrank | das Bett | das Regal | das Sofa. Cột phải: die Sofas | die Schränke | die Regale | die Betten.
- Đáp án: der Schrank ↔ die Schränke; das Bett ↔ die Betten; das Regal ↔ die Regale; das Sofa ↔ die Sofas
- Dịch: tủ; giường; kệ; ghế sofa.
- Giải thích: **die Schränke** (biến âm a→ä + e), **die Betten**, **die Regale**, **die Sofas**.

**Câu 45** · `noi_o`
- Đề: Nối 4 ngôi nhân xưng với gốc Mạo từ sở hữu tương ứng. Cột trái: er / es | sie (cô ấy) | wir | ihr (các bạn). Cột phải: euer- | sein- | unser- | ihr-.
- Đáp án: er / es ↔ sein-; sie (cô ấy) ↔ ihr-; wir ↔ unser-; ihr (các bạn) ↔ euer-
- Dịch: của anh ấy/nó; của cô ấy; của chúng tôi; của các bạn.
- Giải thích: Bảng gốc sở hữu chuẩn: er/es → **sein-**, sie → **ihr-**, wir → **unser-**, ihr → **euer-**.

**Câu 46** · `noi_o`
- Đề: Nối 4 danh từ với dạng Akkusativ xác định & đại từ thay thế. Cột trái: der Garten | die Küche | das Haus | die Möbel. Cột phải: das Haus (es) | den Garten (er) | die Möbel (sie - Pl.) | die Küche (sie).
- Đáp án: der Garten ↔ den Garten (er); die Küche ↔ die Küche (sie); das Haus ↔ das Haus (es); die Möbel ↔ die Möbel (sie - Pl.)
- Dịch: khu vườn; nhà bếp; ngôi nhà; đồ nội thất.
- Giải thích: Chỉ giống đực đổi `der →` **den Garten (er)**; các giống còn lại giữ nguyên.

---

### NHÓM 6: ĐIỀN 2 CHỖ TRỐNG TẠO CÂU (`dien_tao_cau` — Câu 47 → 56)
*(Dòng hướng dẫn chuẩn không lộ đáp án: `Điền 2 từ theo đúng thứ tự chỗ trống, ngăn cách bằng dấu phẩy (ví dụ: das, neu)`)*

**Câu 47** · `dien_tao_cau`
- Đề: Lần 1 bất định → Lần 2 xác định: `Wir haben [1] Garten. Ich finde [2] Garten sehr schön.`
- Đáp án: [1] einen; [2] den
- Dịch: Chúng tôi có một khu vườn. Tôi thấy khu vườn đó rất đẹp.
- Giải thích: Nhắc lần 1 sau `haben` dùng **einen**, nhắc lần 2 đã xác định sau `finden` dùng **den**.

**Câu 48** · `dien_tao_cau`
- Đề: Lần 1 bất định → Lần 2 xác định: `Er kauft [1] Schrank, aber er findet [2] Schrank ein bisschen altmodisch.`
- Đáp án: [1] einen; [2] den
- Dịch: Anh ấy mua một chiếc tủ, nhưng anh ấy thấy chiếc tủ đó hơi lỗi thời.
- Giải thích: `der Schrank` (giống đực, Akkusativ): lần 1 là **einen**, lần 2 là **den**.

**Câu 49** · `dien_tao_cau`
- Đề: Bẫy Nominativ + Akkusativ: `Das ist [1] Tisch und ich brauche auch [2] Stuhl.`
- Đáp án: [1] ein; [2] einen
- Dịch: Đó là một cái bàn và tôi cũng cần một cái ghế.
- Giải thích: Sau `ist` là Nominativ (**ein**), sau `brauche` là Akkusativ (**einen**).

**Câu 50** · `dien_tao_cau`
- Đề: Sở hữu ngôi `ich` + mạo từ bất định: `[1] Küche ist klein, aber sie hat [2] Kühlschrank.`
- Đáp án: [1] Meine; [2] einen
- Dịch: Phòng bếp của tôi nhỏ, nhưng nó có một chiếc tủ lạnh.
- Giải thích: `die Küche` (giống cái, Nom.) → **Meine**; `der Kühlschrank` (giống đực, Akk.) → **einen**.

**Câu 51** · `dien_tao_cau`
- Đề: Bẫy giữ `e` (`euer`) vs. rụng `e` (`euren`) của ngôi `ihr`: `Maria und Lukas, ist das [1] Haus? Ich finde [2] Garten sehr schön!`
- Đáp án: [1] euer; [2] euren
- Dịch: Maria và Lukas, đó là nhà của hai bạn à? Mình thấy khu vườn của hai bạn rất đẹp!
- Giải thích: `das Haus` không thêm đuôi nên giữ nguyên **euer**; `der Garten` (Akk.) thêm `-en` rụng `e` thành **euren**.

**Câu 52** · `dien_tao_cau`
- Đề: Phủ định Nominativ + Akkusativ (dùng `kein-`): `Das ist [1] Bett, und das Zimmer hat [2] Spiegel.`
- Đáp án: [1] kein; [2] keinen
- Dịch: Đó không phải là giường, và căn phòng không có gương.
- Giải thích: `das Bett` (giống trung, Nom.) → **kein**; `der Spiegel` (giống đực, Akk.) → **keinen**.

**Câu 53** · `dien_tao_cau`
- Đề: Mạo từ bất định + đại từ thay thế: `Das Wohnzimmer hat [1] Fernseher. [2] ist sehr modern.`
- Đáp án: [1] einen; [2] Er
- Dịch: Phòng khách có một chiếc tivi. Nó rất hiện đại.
- Giải thích: `der Fernseher` sau `hat` là **einen**; đại từ thay thế cho giống đực đầu câu là **Er**.

**Câu 54** · `dien_tao_cau`
- Đề: Sở hữu ngôi `er` (của Tom): `Tom findet [1] Garten schön und [2] Terrasse groß.`
- Đáp án: [1] seinen; [2] seine
- Dịch: Tom thấy khu vườn của anh ấy đẹp và sân hiên của anh ấy rộng.
- Giải thích: `der Garten` (Akk.) → **seinen**; `die Terrasse` (giống cái, Akk.) → **seine**.

**Câu 55** · `dien_tao_cau`
- Đề: Sở hữu ngôi `sie` (của Lisa): `Lisa sucht [1] Tisch und [2] Regal.`
- Đáp án: [1] ihren; [2] ihr
- Dịch: Lisa đang tìm cái bàn và cái kệ của cô ấy.
- Giải thích: `der Tisch` (giống đực, Akk.) → **ihren**; `das Regal` (giống trung, Akk.) → **ihr**.

**Câu 56** · `dien_tao_cau`
- Đề: Cặp tính từ đối lập (`ồn ào` / `nhỏ tiếng`): `Die Straße ist sehr [1], aber die Musik im Zimmer ist [2].`
- Đáp án: [1] laut; [2] leise
- Dịch: Con đường rất ồn ào, nhưng âm nhạc trong phòng thì nhỏ tiếng.
- Giải thích: Ồn ào = **laut**, nhỏ tiếng = **leise**.

---

### NHÓM 7: NGHE `de-DE` VÀ ĐIỀN TỪ / CHÉP CÂU (`nghe_dien` — Câu 57 → 66)

**Câu 57** · `nghe_dien`
- Audio: Oben gibt es einen Balkon.
- Đề: Nghe và điền mạo từ còn thiếu: „Oben gibt es ___ Balkon.“
- Đáp án: einen
- Dịch: Ở phía trên có một ban công.
- Giải thích: `es gibt` + Akkusativ giống đực `der Balkon` → **einen**.

**Câu 58** · `nghe_dien`
- Audio: Das Haus hat einen Flur und eine Garage.
- Đề: Nghe và điền danh từ: „Das Haus hat einen Flur und eine ___.“
- Đáp án: Garage
- Dịch: Ngôi nhà có một hành lang và một ga-ra.
- Giải thích: Danh từ cần điền là **Garage** (*die Garage* = ga-ra ô tô).

**Câu 59** · `nghe_dien`
- Audio: Mein Schlafzimmer ist sehr ruhig und gemütlich.
- Đề: Nghe và điền tính từ: „Mein Schlafzimmer ist sehr ruhig und ___.“
- Đáp án: gemütlich
- Dịch: Phòng ngủ của tôi rất yên tĩnh và ấm cúng.
- Giải thích: Tính từ cần điền là **gemütlich** (ấm cúng).

**Câu 60** · `nghe_dien`
- Audio: Ich finde euren Garten sehr schön.
- Đề: Nghe và điền mạo từ sở hữu: „Ich finde ___ Garten sehr schön.“
- Đáp án: euren
- Dịch: Tôi thấy khu vườn của các bạn rất đẹp.
- Giải thích: Ngôi `ihr` ở Akkusativ giống đực rụng `e` thành **euren**.

**Câu 61** · `nghe_dien`
- Audio: Die Küche hat eine Spüle und einen Kühlschrank.
- Đề: Nghe và điền đồ nội thất: „Die Küche hat eine Spüle und einen ___.“
- Đáp án: Kühlschrank
- Dịch: Phòng bếp có một bồn rửa bát và một tủ lạnh.
- Giải thích: Danh từ cần điền là **Kühlschrank** (tủ lạnh).

**Câu 62** · `nghe_dien`
- Audio: Das Zimmer hat keinen Balkon.
- Đề: Nghe và điền từ phủ định: „Das Zimmer hat ___ Balkon.“
- Đáp án: keinen
- Dịch: Căn phòng không có ban công.
- Giải thích: `der Balkon` (giống đực) ở Akkusativ phủ định bằng **keinen**.

**Câu 63** · `nghe_dien`
- Audio: Ich kaufe das Sofa. Es ist günstig und modern.
- Đề: Nghe và điền đại từ thay thế: „Ich kaufe das Sofa. ___ ist günstig und modern.“
- Đáp án: Es
- Dịch: Tôi mua chiếc ghế sofa đó. Nó có giá phải chăng và hiện đại.
- Giải thích: Thay cho giống trung `das Sofa` dùng **Es**.

**Câu 64** · `nghe_dien`
- Audio: Das Kinderzimmer ist groß und hell.
- Đề: Nghe và viết lại câu hoàn chỉnh bằng tiếng Đức:
- Đáp án: Das Kinderzimmer ist groß und hell.
- Dịch: Phòng trẻ em rộng và sáng.
- Giải thích: Câu hoàn chỉnh: **Das Kinderzimmer ist groß und hell.**

**Câu 65** · `nghe_dien`
- Audio: Wir suchen eine Wohnung in Berlin.
- Đề: Nghe và viết lại câu hoàn chỉnh bằng tiếng Đức:
- Đáp án: Wir suchen eine Wohnung in Berlin.
- Dịch: Chúng tôi đang tìm một căn hộ ở Berlin.
- Giải thích: Câu hoàn chỉnh: **Wir suchen eine Wohnung in Berlin.**

**Câu 66** · `nghe_dien`
- Audio: Im Bad gibt es einen Spiegel.
- Đề: Nghe và viết lại câu hoàn chỉnh bằng tiếng Đức:
- Đáp án: Im Bad gibt es einen Spiegel.
- Dịch: Trong phòng tắm có một chiếc gương.
- Giải thích: Câu hoàn chỉnh: **Im Bad gibt es einen Spiegel.**

---

### NHÓM 8: DỊCH CÂU: VIỆT → ĐỨC (`dich_cau_vd` — Câu 67 → 74)

**Câu 67** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „Tôi có một ngôi nhà. Ngôi nhà của tôi có 5 phòng.“
- Đáp án: Ich habe ein Haus. Mein Haus hat 5 Zimmer. / Ich habe ein Haus. Mein Haus hat fünf Zimmer.
- Dịch: Tôi có một ngôi nhà. Ngôi nhà của tôi có 5 phòng.
- Giải thích: `das Haus` (giống trung) → `ein Haus`, `Mein Haus`; `5 Zimmer` không thêm đuôi.

**Câu 68** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „Phòng khách của tôi sáng và hiện đại. Nó có một tivi và một kệ sách.“
- Đáp án: Mein Wohnzimmer ist hell und modern. Es hat einen Fernseher und ein Bücherregal.
- Dịch: Phòng khách của tôi sáng và hiện đại. Nó có một tivi và một kệ sách.
- Giải thích: `das Wohnzimmer` → `Es`; `der Fernseher` (Akk.) → **einen Fernseher**; `das Bücherregal` → **ein Bücherregal**.

**Câu 69** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „Phòng ngủ của tôi ấm cúng và có một chiếc giường.“
- Đáp án: Mein Schlafzimmer ist gemütlich und hat ein Bett. / Mein Schlafzimmer ist gemütlich und es hat ein Bett.
- Dịch: Phòng ngủ của tôi ấm cúng và có một chiếc giường.
- Giải thích: `das Schlafzimmer` → `Mein Schlafzimmer`; `das Bett` (giống trung, Akk.) → **ein Bett**.

**Câu 70** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „Phòng làm việc của tôi nhỏ nhưng sáng. Nó có một cái bàn và một cái ghế.“
- Đáp án: Mein Arbeitszimmer ist klein, aber hell. Es hat einen Tisch und einen Stuhl.
- Dịch: Phòng làm việc của tôi nhỏ nhưng sáng. Nó có một cái bàn và một cái ghế.
- Giải thích: Cả `der Tisch` và `der Stuhl` đều là giống đực → sau `hat` đổi thành **einen Tisch und einen Stuhl**.

**Câu 71** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „Phòng bếp của tôi nhỏ và đẹp. Nó có một bồn rửa bát và một tủ lạnh.“
- Đáp án: Meine Küche ist klein und schön. Sie hat eine Spüle und einen Kühlschrank.
- Dịch: Phòng bếp của tôi nhỏ và đẹp. Nó có một bồn rửa bát và một tủ lạnh.
- Giải thích: `die Küche` (giống cái) → **Meine Küche**, đại từ thay thế là **Sie**; `der Kühlschrank` → **einen Kühlschrank**.

**Câu 72** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „Phía trên có một ban công và phía dưới có một tầng hầm.“
- Đáp án: Oben gibt es einen Balkon und unten gibt es einen Keller. / Oben gibt es einen Balkon und unten einen Keller.
- Dịch: Phía trên có một ban công và phía dưới có một tầng hầm.
- Giải thích: `Oben` / `unten` + `gibt es` + Akkusativ: **einen Balkon**, **einen Keller**.

**Câu 73** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức: „Anh ấy mua một chiếc tủ và một cây đèn.“
- Đáp án: Er kauft einen Schrank und eine Lampe.
- Dịch: Anh ấy mua một chiếc tủ và một cây đèn.
- Giải thích: `der Schrank` (Akk.) → **einen Schrank**; `die Lampe` (Akk.) → **eine Lampe**.

**Câu 74** · `dich_cau_vd`
- Đề: Dịch sang tiếng Đức (dùng ngôi thân mật `ihr`): „Các bạn thấy khu vườn của chúng tôi thế nào?“
- Đáp án: Wie findet ihr unseren Garten?
- Dịch: Các bạn thấy khu vườn của chúng tôi thế nào?
- Giải thích: `finden` ngôi `ihr` là **findet**; `der Garten` (Akk.) + `wir` → **unseren Garten**.

---

### NHÓM 9: DỊCH CÂU: ĐỨC → VIỆT (`dich_cau_dv` — Câu 75 → 82)

**Câu 75** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Wir haben auch einen Garten. Ich finde den Garten sehr schön.“
- Đáp án: Chúng tôi cũng có một khu vườn. Tôi thấy khu vườn đó rất đẹp.
- Dịch: Chúng tôi cũng có một khu vườn. Tôi thấy khu vườn đó rất đẹp.
- Giải thích: `einen Garten` (lần 1) → `den Garten` (lần 2 đã xác định).

**Câu 76** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Das Wohnzimmer ist groß, aber ich finde die Küche zu klein.“
- Đáp án: Phòng khách thì rộng, nhưng tôi thấy phòng bếp quá nhỏ.
- Dịch: Phòng khách thì rộng, nhưng tôi thấy phòng bếp quá nhỏ.
- Giải thích: `aber` = nhưng; `zu klein` = quá nhỏ.

**Câu 77** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „David wohnt im Studentenwohnheim. Sein Zimmer ist klein, aber ruhig.“
- Đáp án: David sống ở ký túc xá sinh viên. Phòng của anh ấy nhỏ nhưng yên tĩnh.
- Dịch: David sống ở ký túc xá sinh viên. Phòng của anh ấy nhỏ nhưng yên tĩnh.
- Giải thích: `im Studentenwohnheim` = ở ký túc xá sinh viên; `ruhig` = yên tĩnh.

**Câu 78** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Die Wohnung liegt im ersten Stock und hat keine Garage.“
- Đáp án: Căn hộ nằm ở lầu 1 (tầng 2) và không có ga-ra. / Căn hộ ở tầng 2 và không có nhà để xe.
- Dịch: Căn hộ nằm ở lầu 1 (tầng 2) và không có ga-ra.
- Giải thích: `im ersten Stock` = ở lầu 1 (tầng 2 theo cách đếm Việt Nam); `keine Garage` = không có ga-ra.

**Câu 79** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Ich finde das Sofa ein bisschen altmodisch und zu teuer.“
- Đáp án: Tôi thấy chiếc ghế sofa hơi lỗi thời và quá đắt.
- Dịch: Tôi thấy chiếc ghế sofa hơi lỗi thời và quá đắt.
- Giải thích: `ein bisschen altmodisch` = hơi lỗi thời; `zu teuer` = quá đắt.

**Câu 80** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Die Straße ist sehr laut, aber unser Haus ist ruhig und gemütlich.“
- Đáp án: Con đường rất ồn ào, nhưng ngôi nhà của chúng tôi yên tĩnh và ấm cúng.
- Dịch: Con đường rất ồn ào, nhưng ngôi nhà của chúng tôi yên tĩnh và ấm cúng.
- Giải thích: `laut` = ồn ào; `ruhig und gemütlich` = yên tĩnh và ấm cúng.

**Câu 81** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Die Möbel sind neu und günstig.“
- Đáp án: Đồ nội thất thì mới và có giá phải chăng. / Đồ nội thất mới và rẻ.
- Dịch: Đồ nội thất thì mới và có giá phải chăng.
- Giải thích: `Die Möbel` (số nhiều) đi với `sind`; `günstig` = giá phải chăng / hợp lý.

**Câu 82** · `dich_cau_dv`
- Đề: Dịch sang tiếng Việt: „Wir essen im Esszimmer und sitzen auf der Terrasse.“
- Đáp án: Chúng tôi ăn trong phòng ăn và ngồi trên sân hiên.
- Dịch: Chúng tôi ăn trong phòng ăn và ngồi trên sân hiên.
- Giải thích: `im Esszimmer` = trong phòng ăn; `auf der Terrasse` = trên sân hiên.

---

### NHÓM 10: SẮP XẾP TỪ THÀNH CÂU (`sap_xep_cau` — Câu 83 → 90)

**Câu 83** · `sap_xep_cau`
- Đề: Sắp xếp (Ở phía trên có một ban công và hai cửa sổ.): [Oben | es | gibt | Balkon | einen | und | zwei | Fenster]
- Đáp án: Oben gibt es einen Balkon und zwei Fenster.
- Dịch: Ở phía trên có một ban công và hai cửa sổ.
- Giải thích: Đảo ngữ với `Oben` ở vị trí 1 → `gibt` vị trí 2 → `es`: **Oben gibt es einen Balkon und zwei Fenster.**

**Câu 84** · `sap_xep_cau`
- Đề: Sắp xếp (Ngôi nhà có một hành lang. Nó dài và tối.): [Das Haus | einen Flur | hat | . | ist | Er | lang und dunkel]
- Đáp án: Das Haus hat einen Flur. Er ist lang und dunkel.
- Dịch: Ngôi nhà có một hành lang. Nó dài và tối.
- Giải thích: **Das Haus hat einen Flur. Er ist lang und dunkel.** (`Er` thay cho `der Flur`).

**Câu 85** · `sap_xep_cau`
- Đề: Sắp xếp (Maria và Lukas, đó có phải là các con của các bạn không?): [Sind | eure | das | Kinder, | Maria und Lukas | ?]
- Đáp án: Sind das eure Kinder, Maria und Lukas?
- Dịch: Maria và Lukas, đó có phải là các con của hai bạn không?
- Giải thích: Câu hỏi Ja/Nein đảo `Sind` lên đầu: **Sind das eure Kinder, Maria und Lukas?**

**Câu 86** · `sap_xep_cau`
- Đề: Sắp xếp (Tôi thấy tấm thảm đó xấu và quá đắt.): [finde | Ich | den Teppich | hässlich | und | zu teuer]
- Đáp án: Ich finde den Teppich hässlich und zu teuer.
- Dịch: Tôi thấy tấm thảm đó xấu và quá đắt.
- Giải thích: Cấu trúc `finden + Akkusativ + Tính từ`: **Ich finde den Teppich hässlich und zu teuer.**

**Câu 87** · `sap_xep_cau`
- Đề: Sắp xếp (Chúng tôi đang tìm một căn hộ ở Berlin.): [eine Wohnung | suchen | Wir | in Berlin]
- Đáp án: Wir suchen eine Wohnung in Berlin.
- Dịch: Chúng tôi đang tìm một căn hộ ở Berlin.
- Giải thích: **Wir suchen eine Wohnung in Berlin.** (`suchen` vị trí 2).

**Câu 88** · `sap_xep_cau`
- Đề: Sắp xếp (Trong phòng tắm có một chiếc gương, nhưng không có cửa sổ.): [Im Bad | es | gibt | einen Spiegel, | aber | kein Fenster]
- Đáp án: Im Bad gibt es einen Spiegel, aber kein Fenster.
- Dịch: Trong phòng tắm có một chiếc gương, nhưng không có cửa sổ.
- Giải thích: `Im Bad` vị trí 1 → `gibt` vị trí 2: **Im Bad gibt es einen Spiegel, aber kein Fenster.**

**Câu 89** · `sap_xep_cau`
- Đề: Sắp xếp (Phòng ngủ của cô ấy rất yên tĩnh và ấm cúng.): [Ihr Schlafzimmer | sehr | ist | ruhig | und | gemütlich]
- Đáp án: Ihr Schlafzimmer ist sehr ruhig und gemütlich.
- Dịch: Phòng ngủ của cô ấy rất yên tĩnh và ấm cúng.
- Giải thích: **Ihr Schlafzimmer ist sehr ruhig und gemütlich.**

**Câu 90** · `sap_xep_cau`
- Đề: Sắp xếp (Họ cần một cái bàn, một cái ghế và một chiếc tủ.): [brauchen | Sie | einen Tisch, | einen Stuhl | und | einen Schrank]
- Đáp án: Sie brauchen einen Tisch, einen Stuhl und einen Schrank.
- Dịch: Họ cần một cái bàn, một cái ghế và một chiếc tủ.
- Giải thích: Cả 3 danh từ đều giống đực ở Akkusativ: **Sie brauchen einen Tisch, einen Stuhl und einen Schrank.**

---

### NHÓM 11: PHÂN LOẠI `der / die / das` (`phan_loai_giong` — Câu 91 → 95)

**Câu 91** · `phan_loai_giong`
- Đề: Xếp 6 danh từ vào đúng mạo từ: Garten | Balkon | Wohnung | Küche | Haus | Zimmer
- Đáp án: Garten = der; Balkon = der; Wohnung = die; Küche = die; Haus = das; Zimmer = das
- Dịch: khu vườn; ban công; căn hộ; phòng bếp; ngôi nhà; căn phòng.
- Giải thích: **der Garten, der Balkon**; **die Wohnung, die Küche**; **das Haus, das Zimmer**.

**Câu 92** · `phan_loai_giong`
- Đề: Xếp 6 danh từ vào đúng mạo từ: Flur | Keller | Garage | Terrasse | Fenster | Bad
- Đáp án: Flur = der; Keller = der; Garage = die; Terrasse = die; Fenster = das; Bad = das
- Dịch: hành lang; tầng hầm; ga-ra; sân hiên; cửa sổ; phòng tắm.
- Giải thích: **der Flur, der Keller**; **die Garage, die Terrasse**; **das Fenster, das Bad**.

**Câu 93** · `phan_loai_giong`
- Đề: Xếp 6 danh từ vào đúng mạo từ: Stock | Fernseher | Toilette | Wohnheim | Wohnzimmer | Schlafzimmer
- Đáp án: Stock = der; Fernseher = der; Toilette = die; Wohnheim = das; Wohnzimmer = das; Schlafzimmer = das
- Dịch: tầng lầu; tivi; nhà vệ sinh; ký túc xá; phòng khách; phòng ngủ.
- Giải thích: **der Stock, der Fernseher**; **die Toilette**; **das Wohnheim, das Wohnzimmer, das Schlafzimmer**.

**Câu 94** · `phan_loai_giong`
- Đề: Xếp 6 danh từ vào đúng mạo từ: Schrank | Kühlschrank | Lampe | Bett | Regal | Sofa
- Đáp án: Schrank = der; Kühlschrank = der; Lampe = die; Bett = das; Regal = das; Sofa = das
- Dịch: tủ; tủ lạnh; cây đèn; giường; cái kệ; ghế sofa.
- Giải thích: **der Schrank, der Kühlschrank**; **die Lampe**; **das Bett, das Regal, das Sofa**.

**Câu 95** · `phan_loai_giong`
- Đề: Xếp 6 danh từ vào đúng mạo từ: Tisch | Stuhl | Teppich | Spiegel | Spüle | Bücherregal
- Đáp án: Tisch = der; Stuhl = der; Teppich = der; Spiegel = der; Spüle = die; Bücherregal = das
- Dịch: bàn; ghế; tấm thảm; gương; bồn rửa bát; kệ sách.
- Giải thích: **der Tisch, der Stuhl, der Teppich, der Spiegel**; **die Spüle**; **das Bücherregal**.

---

### NHÓM 12: TÌM LỖI VÀ SỬA CÂU (`tim_loi_sai` — Câu 96 → 103)

**Câu 96** · `tim_loi_sai`
- Đề: Câu sai: „Das ist einen Garten.“ Hãy sửa lại.
- Đáp án: Das ist ein Garten.
- Dịch: Đó là một khu vườn.
- Giải thích: Sau `sein` (`ist`) luôn là Nominativ → **Das ist ein Garten.**

**Câu 97** · `tim_loi_sai`
- Đề: Câu sai: „Oben gibt es ein Balkon.“ Hãy sửa lại.
- Đáp án: Oben gibt es einen Balkon.
- Dịch: Ở phía trên có một ban công.
- Giải thích: `es gibt` đi với Akkusativ (`der Balkon → einen Balkon`) → **Oben gibt es einen Balkon.**

**Câu 98** · `tim_loi_sai`
- Đề: Câu sai: „Ich finde der Schrank sehr modern.“ Hãy sửa lại.
- Đáp án: Ich finde den Schrank sehr modern.
- Dịch: Tôi thấy chiếc tủ đó rất hiện đại.
- Giải thích: `finden` đi với Akkusativ (`der → den`) → **Ich finde den Schrank sehr modern.**

**Câu 99** · `tim_loi_sai`
- Đề: Câu sai: „Sind das euere Kinder, Maria und Lukas?“ Hãy sửa lại.
- Đáp án: Sind das eure Kinder, Maria und Lukas?
- Dịch: Maria và Lukas, đó có phải là các con của hai bạn không?
- Giải thích: Ngôi `ihr` khi thêm đuôi `-e` phải rụng chữ `e` ở giữa (`eure`) → **Sind das eure Kinder, Maria und Lukas?**

**Câu 100** · `tim_loi_sai`
- Đề: Câu sai: „Ich finde eueren Garten sehr schön.“ Hãy sửa lại.
- Đáp án: Ich finde euren Garten sehr schön.
- Dịch: Tôi thấy khu vườn của các bạn rất đẹp.
- Giải thích: `euer-` + `-en` rụng chữ `e` thành `euren` → **Ich finde euren Garten sehr schön.**

**Câu 101** · `tim_loi_sai`
- Đề: Câu sai: „Die Küche ist kleine.“ Hãy sửa lại.
- Đáp án: Die Küche ist klein.
- Dịch: Phòng bếp thì nhỏ.
- Giải thích: Tính từ đứng sau `sein` giữ nguyên không chia đuôi → **Die Küche ist klein.**

**Câu 102** · `tim_loi_sai`
- Đề: Câu sai: „Das Haus hat einen Flur. Es ist lang und dunkel.“ Hãy sửa lại.
- Đáp án: Das Haus hat einen Flur. Er ist lang und dunkel.
- Dịch: Ngôi nhà có một hành lang. Nó dài và tối.
- Giải thích: `der Flur` là giống đực nên đại từ thay thế phải là `Er` → **Das Haus hat einen Flur. Er ist lang und dunkel.**

**Câu 103** · `tim_loi_sai`
- Đề: Câu sai: „Wir haben keinen Haus.“ Hãy sửa lại.
- Đáp án: Wir haben kein Haus.
- Dịch: Chúng tôi không có nhà.
- Giải thích: `das Haus` là giống trung nên phủ định ở Akkusativ là `kein` → **Wir haben kein Haus.**

---

### NHÓM 13: ĐỌC HIỂU ĐÚNG / SAI — RICHTIG / FALSCH (`dung_sai` — Câu 104 → 109)

**Đoạn văn A** (hiển thị phía trên Câu 104–106 — Bức thư của Julia gửi Claudia):
> *„Liebe Claudia,*
> *wir haben ein Haus. Unser Haus ist sehr alt und hat 5 Zimmer. Oben gibt es einen Balkon. Das Wohnzimmer ist groß, aber ich finde die Küche zu klein. Das Haus hat einen Flur. Er ist lang und dunkel. Wir haben auch einen Garten. Ich finde den Garten sehr schön.*
> *Viele Grüße*
> *Julia“*
> **Dịch:** *„Claudia thân mến, chúng mình có một ngôi nhà. Ngôi nhà của chúng mình rất cũ và có 5 phòng. Ở phía trên có một ban công. Phòng khách thì rộng, nhưng mình thấy nhà bếp quá nhỏ. Ngôi nhà có một hành lang. Nó dài và tối. Chúng mình cũng có một khu vườn. Mình thấy khu vườn đó rất đẹp. Thân ái, Julia“*

**Câu 104** · `dung_sai`
- Đề: Mệnh đề: „Das Haus von Julia ist sehr neu und modern.“
- Đáp án: Falsch
- Dịch: Ngôi nhà của Julia rất mới và hiện đại.
- Giải thích: **Falsch** — bức thư viết *Unser Haus ist sehr alt*.

**Câu 105** · `dung_sai`
- Đề: Mệnh đề: „Oben gibt es einen Balkon und Julia findet die Küche zu klein.“
- Đáp án: Richtig
- Dịch: Ở phía trên có một ban công và Julia thấy nhà bếp quá nhỏ.
- Giải thích: **Richtig** — khớp hoàn toàn với nội dung bức thư.

**Câu 106** · `dung_sai`
- Đề: Mệnh đề: „Der Flur im Haus ist kurz und hell.“
- Đáp án: Falsch
- Dịch: Hành lang trong nhà ngắn và sáng.
- Giải thích: **Falsch** — bức thư viết *Er ist lang und dunkel*.

**Đoạn văn B** (hiển thị phía trên Câu 107–109 — Tin đăng cho thuê căn hộ *Wohnungsanzeige*):
> *„Wohnung in München (im 1. Stock):*
> *Die Wohnung ist hell, ruhig und modern. Sie hat 3 Zimmer: ein Wohnzimmer, ein Schlafzimmer und ein Arbeitszimmer. Die Küche hat schon eine Spüle und einen Kühlschrank. Es gibt einen Balkon, aber keine Garage und keinen Keller. Die Möbel sind neu und die Wohnung ist sehr günstig!“*
> **Dịch:** *„Căn hộ tại München (ở lầu 1 / tầng 2): Căn hộ sáng sủa, yên tĩnh và hiện đại. Nó có 3 phòng: 1 phòng khách, 1 phòng ngủ và 1 phòng làm việc. Phòng bếp đã có sẵn bồn rửa bát và tủ lạnh. Có một ban công, nhưng không có ga-ra và không có tầng hầm. Đồ nội thất đều mới và căn hộ có giá rất phải chăng!“*

**Câu 107** · `dung_sai`
- Đề: Mệnh đề: „Die Wohnung in München hat drei Zimmer und einen Balkon.“
- Đáp án: Richtig
- Dịch: Căn hộ ở München có ba phòng và một ban công.
- Giải thích: **Richtig** — tin đăng ghi *Sie hat 3 Zimmer* và *Es gibt einen Balkon*.

**Câu 108** · `dung_sai`
- Đề: Mệnh đề: „Die Wohnung hat eine Garage und einen Keller.“
- Đáp án: Falsch
- Dịch: Căn hộ có một ga-ra và một tầng hầm.
- Giải thích: **Falsch** — tin đăng ghi rõ *keine Garage und keinen Keller*.

**Câu 109** · `dung_sai`
- Đề: Mệnh đề: „In der Küche gibt es schon eine Spüle und einen Kühlschrank.“
- Đáp án: Richtig
- Dịch: Trong phòng bếp đã có sẵn một bồn rửa bát và một tủ lạnh.
- Giải thích: **Richtig** — khớp với câu *Die Küche hat schon eine Spüle und einen Kühlschrank*.

---

### NHÓM 14: SẮP XẾP HỘI THOẠI (`hoi_thoai_sap_xep` — Câu 110 → 113)

**Câu 110** · `hoi_thoai_sap_xep`
- Đề: Sắp xếp các lượt lời thành hội thoại đúng. Tình huống: hỏi thăm ngôi nhà của Julia.
- Thứ tự đúng:
  1. A: „Hallo Julia! Wie ist euer Haus?“ — Chào Julia! Ngôi nhà của các bạn thế nào?
  2. B: „Es ist sehr alt, aber es hat 5 Zimmer und einen Garten.“ — Nó rất cũ, nhưng có 5 phòng và một khu vườn.
  3. A: „Super! Wie findest du die Küche?“ — Tuyệt quá! Bạn thấy phòng bếp thế nào?
  4. B: „Ich finde die Küche leider zu klein.“ — Tiếc là mình thấy phòng bếp quá nhỏ.
- Đáp án: 1 → 2 → 3 → 4
- Dịch: (như từng lượt trên)
- Giải thích: Hỏi tổng quan ngôi nhà → trả lời → hỏi chi tiết phòng bếp → nhận xét.

**Câu 111** · `hoi_thoai_sap_xep`
- Đề: Sắp xếp các lượt lời thành hội thoại đúng. Tình huống: đi xem căn hộ cho thuê.
- Thứ tự đúng:
  1. A: „Guten Tag! Suchen Sie eine Wohnung hier?“ — Xin chào! Ngài đang tìm căn hộ ở đây phải không?
  2. B: „Ja, ich suche eine Wohnung. Hat sie einen Balkon?“ — Vâng, tôi đang tìm căn hộ. Nó có ban công không?
  3. A: „Ja, oben gibt es einen Balkon. Aber die Wohnung hat keinen Keller.“ — Có, ở trên có ban công. Nhưng căn hộ không có tầng hầm.
  4. B: „Kein Problem! Ich finde die Wohnung sehr hell und gemütlich.“ — Không sao đâu! Tôi thấy căn hộ rất sáng và ấm cúng.
- Đáp án: 1 → 2 → 3 → 4
- Dịch: (như từng lượt trên)
- Giải thích: Chào hỏi → hỏi ban công → trả lời kèm nhược điểm → đồng ý và khen.

**Câu 112** · `hoi_thoai_sap_xep`
- Đề: Sắp xếp các lượt lời thành hội thoại đúng. Tình huống: mua sắm nội thất cho phòng làm việc.
- Thứ tự đúng:
  1. A: „Was brauchst du für dein Arbeitszimmer, Tom?“ — Bạn cần gì cho phòng làm việc của mình, Tom?
  2. B: „Ich brauche einen Tisch, einen Stuhl und ein Bücherregal.“ — Mình cần một cái bàn, một cái ghế và một kệ sách.
  3. A: „Wie findest du den Tisch hier? Er ist modern.“ — Bạn thấy cái bàn này thế nào? Nó hiện đại đấy.
  4. B: „Ja, er ist schön und sehr günstig. Ich kaufe den Tisch!“ — Ừ, nó đẹp và giá rất phải chăng. Mình mua cái bàn này!
- Đáp án: 1 → 2 → 3 → 4
- Dịch: (như từng lượt trên)
- Giải thích: Hỏi nhu cầu → liệt kê đồ cần mua → gợi ý mẫu bàn → chốt mua.

**Câu 113** · `hoi_thoai_sap_xep`
- Đề: Sắp xếp các lượt lời thành hội thoại đúng. Tình huống: xác nhận chủ sở hữu đồ đạc.
- Thứ tự đúng:
  1. A: „Ist das dein Spiegel, Anna?“ — Đó có phải là gương của bạn không, Anna?
  2. B: „Nein, das ist nicht mein Spiegel. Das ist der Spiegel von Peter.“ — Không, đó không phải gương của mình. Đó là gương của Peter.
  3. A: „Ach so, es ist sein Spiegel! Und ist das die Lampe von Maria und Lukas?“ — À ra vậy, đó là gương của anh ấy! Thế kia có phải là đèn của Maria và Lukas không?
  4. B: „Ja, das ist ihre Lampe. Sie ist sehr schön.“ — Đúng rồi, đó là đèn của họ. Nó rất đẹp.
- Đáp án: 1 → 2 → 3 → 4
- Dịch: (như từng lượt trên)
- Giải thích: Hỏi gương → phủ nhận và báo chủ nhân → xác nhận `sein Spiegel` và hỏi đèn → xác nhận `ihre Lampe`.

---

### NHÓM 15: PHÂN LOẠI NOMINATIV / AKKUSATIV (`phan_loai_cach` — Câu 114 → 119)
*(Mỗi câu gồm 4 mệnh đề có cụm danh từ in đậm; người học chọn **Nominativ** hay **Akkusativ**)*

**Câu 114** · `phan_loai_cach`
- Đề: a) `**Der Garten** ist groß.` · b) `Ich finde **den Garten** schön.` · c) `Das ist **ein Balkon**.` · d) `Oben gibt es **einen Balkon**.`
- Đáp án: a) Nominativ; b) Akkusativ; c) Nominativ; d) Akkusativ
- Dịch: Khu vườn rộng; Tôi thấy khu vườn đẹp; Đó là ban công; Phía trên có ban công.
- Giải thích: Chủ ngữ và sau `sein` là **Nominativ**; sau `finden` và `es gibt` là **Akkusativ**.

**Câu 115** · `phan_loai_cach`
- Đề: a) `**Unser Haus** ist alt.` · b) `Wir haben **ein Haus**.` · c) `**Die Küche** ist hell.` · d) `Ich finde **die Küche** zu klein.`
- Đáp án: a) Nominativ; b) Akkusativ; c) Nominativ; d) Akkusativ
- Dịch: Nhà chúng tôi cũ; Chúng tôi có một ngôi nhà; Phòng bếp sáng; Tôi thấy phòng bếp quá nhỏ.
- Giải thích: Dù `ein Haus` và `die Küche` không đổi hình thức, đứng sau `haben / finden` chúng vẫn là **Akkusativ**.

**Câu 116** · `phan_loai_cach`
- Đề: a) `**Mein Wohnzimmer** ist modern.` · b) `Es hat **einen Fernseher**.` · c) `Das ist **kein Keller**.` · d) `Die Wohnung hat **keinen Keller**.`
- Đáp án: a) Nominativ; b) Akkusativ; c) Nominativ; d) Akkusativ
- Dịch: Phòng khách hiện đại; Nó có tivi; Đó không phải tầng hầm; Căn hộ không có tầng hầm.
- Giải thích: Sau `ist` là **Nominativ**; sau `hat` là **Akkusativ**.

**Câu 117** · `phan_loai_cach`
- Đề: a) `**Die Möbel** sind neu.` · b) `Wir kaufen **einen Schrank**.` · c) `**Der Flur** ist lang.` · d) `Das Haus hat **einen Flur**.`
- Đáp án: a) Nominativ; b) Akkusativ; c) Nominativ; d) Akkusativ
- Dịch: Đồ nội thất mới; Chúng tôi mua tủ; Hành lang dài; Ngôi nhà có hành lang.
- Giải thích: `Die Möbel`, `Der Flur` làm chủ ngữ (**Nominativ**); sau `kaufen`, `hat` là **Akkusativ**.

**Câu 118** · `phan_loai_cach`
- Đề: a) `Ist das **dein Bett**?` · b) `Ich brauche **ein Bett**.` · c) `**Seine Wohnung** ist ruhig.` · d) `Er sucht **eine Wohnung**.`
- Đáp án: a) Nominativ; b) Akkusativ; c) Nominativ; d) Akkusativ
- Dịch: Đó là giường bạn à?; Tôi cần một cái giường; Căn hộ anh ấy yên tĩnh; Anh ấy tìm căn hộ.
- Giải thích: Sau `ist` và chủ ngữ là **Nominativ**; sau `brauche`, `sucht` là **Akkusativ**.

**Câu 119** · `phan_loai_cach`
- Đề: a) `Hier gibt es **keine Toiletten**.` · b) `Sind das **eure Kinder**?` · c) `Ich finde **euren Garten** schön.` · d) `**Ihr Spiegel** ist groß.`
- Đáp án: a) Akkusativ; b) Nominativ; c) Akkusativ; d) Nominativ
- Dịch: Ở đây không có nhà vệ sinh; Đó là con các bạn à?; Tôi thấy vườn các bạn đẹp; Gương của ngài to.
- Giải thích: Sau `gibt es` và `finde` là **Akkusativ**; sau `sind` và chủ ngữ là **Nominativ**.

---

### NHÓM 16: VIẾT LẠI & BIẾN ĐỔI CÂU (`viet_lai_cau` — Câu 120 → 125)

**Câu 120** · `viet_lai_cau`
- Đề: Chuyển sang Akkusativ (bắt đầu bằng `Wir haben ...`): „Das ist ein Garten.“
- Đáp án: Wir haben einen Garten.
- Dịch: Chúng tôi có một khu vườn.
- Giải thích: `der Garten` sau `haben` đổi `ein →` **einen**: **Wir haben einen Garten.**

**Câu 121** · `viet_lai_cau`
- Đề: Chuyển sang dạng phủ định với `kein-`: „Wir haben einen Fernseher.“
- Đáp án: Wir haben keinen Fernseher.
- Dịch: Chúng tôi không có tivi.
- Giải thích: Phủ định của `einen` ở Akkusativ là **keinen**: **Wir haben keinen Fernseher.**

**Câu 122** · `viet_lai_cau`
- Đề: Thay cụm `von Lena` bằng mạo từ sở hữu thích hợp: „Das ist der Teppich von Lena.“
- Đáp án: Das ist ihr Teppich.
- Dịch: Đó là tấm thảm của cô ấy.
- Giải thích: Lena (`sie` → `ihr-`) + `der Teppich` (Nominativ) → **Das ist ihr Teppich.**

**Câu 123** · `viet_lai_cau`
- Đề: Thay cụm `von Peter` bằng mạo từ sở hữu thích hợp: „Ich finde den Schrank von Peter modern.“
- Đáp án: Ich finde seinen Schrank modern.
- Dịch: Tôi thấy chiếc tủ của anh ấy hiện đại.
- Giải thích: Peter (`er` → `sein-`) + `der Schrank` (Akkusativ) → **Ich finde seinen Schrank modern.**

**Câu 124** · `viet_lai_cau`
- Đề: Đổi chủ ngữ sang `ihr` (các bạn) và chia lại động từ + mạo từ sở hữu: „Wir suchen unseren Kühlschrank.“
- Đáp án: Ihr sucht euren Kühlschrank.
- Dịch: Các bạn đang tìm tủ lạnh của các bạn.
- Giải thích: `suchen` ngôi `ihr` là **sucht**; sở hữu `ihr` ở Akk. giống đực rụng `e` là **euren** → **Ihr sucht euren Kühlschrank.**

**Câu 125** · `viet_lai_cau`
- Đề: Đổi số lượng cả hai đồ vật sang số nhiều **2 (`zwei`)**: „Das Zimmer hat einen Schrank und ein Bett.“
- Đáp án: Das Zimmer hat zwei Schränke und zwei Betten. / Das Zimmer hat 2 Schränke und 2 Betten.
- Dịch: Căn phòng có hai chiếc tủ và hai chiếc giường.
- Giải thích: Số nhiều của `der Schrank` là **Schränke**, của `das Bett` là **Betten** → **Das Zimmer hat zwei Schränke und zwei Betten.**

---

## PHẦN 3: BỘ SINH ĐỀ NGẪU NHIÊN VÔ HẠN & DỮ LIỆU NGUỒN CHUẨN (`SINGLE SOURCE OF TRUTH`)

### 3.1. Nguyên tắc bắt buộc
1. Nút **"Đổi bộ đề ngẫu nhiên mới"** sinh 125 câu theo đúng phân bổ 16 dạng (bảng 1.1).
2. Mọi đề, đáp án, dịch nghĩa, giải thích và `speak_text` sinh từ một đối tượng duy nhất lấy từ bảng chuẩn 3.2; **0 trùng lặp** trong cùng bộ và không trùng 125 câu cố định.

### 3.2. Dữ liệu nguồn chuẩn Bài 4 (Python)
```python
POSSESSIV_NOM = {
    "ich": ("mein", "meine", "mein", "meine"),
    "du":  ("dein", "deine", "dein", "deine"),
    "er":  ("sein", "seine", "sein", "seine"),
    "sie": ("ihr",  "ihre",  "ihr",  "ihre"),
    "wir": ("unser","unsere","unser","unsere"),
    "ihr": ("euer", "eure",  "euer", "eure"),
    "Sie": ("Ihr",  "Ihre",  "Ihr",  "Ihre"),
}

POSSESSIV_AKK_MASK = {
    "ich": "meinen", "du": "deinen", "er": "seinen",
    "sie": "ihren",  "wir": "unseren", "ihr": "euren", "Sie": "Ihren",
}

B4_NOUNS = {
    # noun: (art, plural, vi_meaning, category)
    "Garten":       ("der", "Gärten",       "khu vườn",      "house"),
    "Balkon":       ("der", "Balkone",      "ban công",      "house"),
    "Flur":         ("der", "Flure",        "hành lang",     "house"),
    "Keller":       ("der", "Keller",       "tầng hầm",      "house"),
    "Wohnung":      ("die", "Wohnungen",    "căn hộ",        "house"),
    "Küche":        ("die", "Küchen",       "phòng bếp",     "house"),
    "Garage":       ("die", "Garagen",      "ga-ra",         "house"),
    "Terrasse":     ("die", "Terrassen",    "sân hiên",      "house"),
    "Toilette":     ("die", "Toiletten",    "nhà vệ sinh",   "house"),
    "Haus":         ("das", "Häuser",       "ngôi nhà",      "house"),
    "Zimmer":       ("das", "Zimmer",       "căn phòng",     "house"),
    "Fenster":      ("das", "Fenster",      "cửa sổ",        "house"),
    "Bad":          ("das", "Bäder",        "phòng tắm",     "house"),
    "Schrank":      ("der", "Schränke",     "chiếc tủ",      "moebel"),
    "Kühlschrank":  ("der", "Kühlschränke", "tủ lạnh",       "moebel"),
    "Tisch":        ("der", "Tische",       "cái bàn",       "moebel"),
    "Stuhl":        ("der", "Stühle",       "cái ghế",       "moebel"),
    "Fernseher":    ("der", "Fernseher",    "chiếc tivi",    "moebel"),
    "Teppich":      ("der", "Teppiche",     "tấm thảm",      "moebel"),
    "Spiegel":      ("der", "Spiegel",      "chiếc gương",   "moebel"),
    "Lampe":        ("die", "Lampen",       "cây đèn",       "moebel"),
    "Spüle":        ("die", "Spülen",       "bồn rửa bát",   "moebel"),
    "Bett":         ("das", "Betten",       "chiếc giường",  "moebel"),
    "Regal":        ("das", "Regale",       "cái kệ",        "moebel"),
    "Bücherregal":  ("das", "Bücherregale", "kệ sách",       "moebel"),
    "Sofa":         ("das", "Sofas",        "ghế sofa",      "moebel"),
}

B4_ADJ_PAIRS = [
    ("hell", "dunkel"), ("groß", "klein"), ("ruhig", "laut"),
    ("leise", "laut"), ("lang", "kurz"), ("neu", "alt"),
    ("billig", "teuer"), ("günstig", "teuer"), ("schön", "hässlich"),
    ("modern", "altmodisch"), ("gemütlich", "ungemütlich"),
]
```

### 3.3. Các Engine sinh đề ngẫu nhiên
- **E1 (Nominativ/Akkusativ Engine):** Xoay đều `B4_NOUNS` × động từ `sein` (Nom.) vs. `haben, finden, suchen, brauchen, kaufen, es gibt` (Akk.) cho các dạng `trac_nghiem`, `dien_khuyet`, `dien_tao_cau`, `phan_loai_cach`, `tim_loi_sai`.
- **E2 (Possessivartikel Engine):** Xoay đều 7/9 ngôi trong `POSSESSIV_NOM` và `POSSESSIV_AKK_MASK`, tạo bẫy `euere / eueren` và nhầm `sein- / ihr- / Ihr-`.
- **E3 (Möbel & Adjektive Engine):** Sinh câu ghép tính từ đối lập (`B4_ADJ_PAIRS`), `zu + Adj.`, số nhiều nội thất và phân loại `der / die / das`.

---

## PHẦN 4: KIỂM THỬ TOÀN DIỆN & QA ZERO-BUG (`verify_lesson4_qa.py`)

> **Bắt buộc:** Sau khi code xong, Antigravity IDE phải chạy `verify_lesson4_qa.py`, sửa hết 100% lỗi rồi dán báo cáo theo mẫu mục 4.3.

### 4.1. Kiểm tra không phá bài cũ (`Zero-Regression Check`)
1. Lưu SHA-256 của toàn bộ file bài cũ (Bài 1–3, Lý thuyết Bài 4, Bài 5–18, `verbs_db.js`, `lexikon_db.js`, `arena_generator.py`) **trước khi code**.
2. Sau khi code: kiểm tra `git diff --stat` và đối chiếu SHA-256 — **0 byte thay đổi** ở tất cả các file ngoài phạm vi Phần Bài tập Bài 4.

### 4.2. Danh sách test tự động bắt buộc
- `test_125_questions_and_16_types`: Đủ 125 câu, mã 1–125 liên tục, phân bổ đúng `14,14,6,6,6,10,10,8,8,8,5,8,6,4,6,6`.
- `test_no_empty_prompts`: 100% câu hỏi có nội dung đề bài đầy đủ (fix triệt để bug mất đề ở bản cũ).
- `test_zero_duplicates`: 0 câu trùng sau chuẩn hóa; không trùng bài cũ.
- `test_translations_and_explanations`: 100% câu có `Dịch` và `Giải thích` không rỗng; `Giải thích` chứa đáp án.
- `test_tts_clean`: 100% nút 🔊 có `speak_text` sạch (không chứa `___`, `[1]`, emoji, tiếng Việt).
- `test_no_leaked_hints`: Không có dòng `Hướng dẫn` nào chứa ví dụ trùng đáp án.
- `test_grammar_accuracy`: Kiểm tra chéo 100% đáp án Nominativ/Akkusativ và Mạo từ sở hữu (`eure/euren`, không có `euere/eueren`, không có `ist einen`, không có `gibt es ein` đi với danh từ `der`).
- `test_random_engine`: Chạy 100 bộ ngẫu nhiên × 125 câu, 0 trùng lặp, 100% pass bộ kiểm tra ngữ pháp.
- `test_ui_chips_and_layout`: 16 chip tăng dần theo STT, `Tất cả (125)`, nhãn `Đủ 16 Dạng` tính động.

### 4.3. Mẫu báo cáo QA bắt buộc
```text
BÁO CÁO QA CẢI TIẾN BÀI TẬP BÀI 4
- Số câu hỏi: 125 / 125 (16 dạng: 14,14,6,6,6,10,10,8,8,8,5,8,6,4,6,6)        [ĐẠT/KHÔNG ĐẠT]
- Câu trống đề bài (bug bản cũ): 0                                            [ĐẠT/KHÔNG ĐẠT]
- Câu trùng nhau: 0                                                           [ĐẠT/KHÔNG ĐẠT]
- test_grammar_accuracy (Nom./Akk., 9 ngôi sở hữu, eure/euren, đại từ)        [ĐẠT/KHÔNG ĐẠT]
- test_translations_and_explanations / test_no_leaked_hints                   [ĐẠT/KHÔNG ĐẠT]
- Test TTS sạch (100% nút 🔊)                                                 [ĐẠT/KHÔNG ĐẠT]
- Chip bộ lọc tăng dần theo STT, nhãn "Đủ 16 Dạng" tính động                  [ĐẠT/KHÔNG ĐẠT]
- Bộ sinh ngẫu nhiên: 100 bộ không trùng, 100% đúng ngữ pháp                  [ĐẠT/KHÔNG ĐẠT]
- Zero-Regression (SHA-256 bài cũ & Lý thuyết B4 nguyên vẹn 100%)             [ĐẠT/KHÔNG ĐẠT]
```

---

## PHẦN 5: QUY TRÌNH ĐẨY CODE LÊN GITHUB (BẮT BUỘC)

Sau khi `verify_lesson4_qa.py` đạt **100% ĐẠT** và build thành công không lỗi:
1. Chạy `git status` và `git diff --stat` để xác nhận **chỉ** có các file thuộc phạm vi Bài tập Bài 4 (và `verify_lesson4_qa.py`) được thay đổi/thêm mới.
2. Xác nhận remote trỏ đúng về: **`https://github.com/taolagautruc/deutsch-meister`** và sử dụng tài khoản **`taolagautruc`**.
3. Commit và đẩy code lên GitHub:
   ```bash
   git add <chi_cac_file_bai_tap_bai_4> verify_lesson4_qa.py
   git commit -m "feat(lesson-4): upgrade exercises from 50 to 125 across 16 diverse question types"
   git push origin main
   ```
   *(Nếu nhánh mặc định của repo không phải `main`, push đúng lên nhánh mặc định hiện tại.)*
4. Báo cáo lại cho người dùng: **Báo cáo QA (mục 4.3) + Danh sách file đã thay đổi + Commit Hash đã push thành công**.