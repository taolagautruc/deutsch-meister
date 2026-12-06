/**
 * DeutschMeister - CSDL Giống danh từ & Từ vựng theo chủ đề (Genus- & Wortschatz-Lexikon)
 * Tích hợp đầy đủ danh từ lớp học, quy tắc hậu tố der/die/das, số nhiều, mạo từ bất định, phủ định và động từ giao tiếp.
 */

const GERMAN_LEXIKON_DB = [
    // --- 1. ĐỒ DÙNG LỚP HỌC (GIỐNG ĐỰC - DER) ---
    {
        word: "Tisch", article: "der", gender: "der", plural: "die Tische",
        indefinite: "ein Tisch", negation: "kein Tisch",
        meaning: "cái bàn", category: "Đồ dùng lớp học",
        rule: "Danh từ đơn âm tiết chỉ đồ nội thất, số nhiều thêm -e.",
        example: "Ist das ein Tisch? – Ja, das ist der Tisch im Kursraum.",
        example_vi: "Đây có phải là một cái bàn không? – Đúng, đó là cái bàn trong phòng học."
    },
    {
        word: "Stuhl", article: "der", gender: "der", plural: "die Stühle",
        indefinite: "ein Stuhl", negation: "kein Stuhl",
        meaning: "cái ghế", category: "Đồ dùng lớp học",
        rule: "Số nhiều biến âm u -> ü và thêm đuôi -e (die Stühle).",
        example: "Das ist kein Tisch, das ist ein Stuhl.",
        example_vi: "Đó không phải là cái bàn, đó là một cái ghế."
    },
    {
        word: "Füller", article: "der", gender: "der", plural: "die Füller",
        indefinite: "ein Füller", negation: "kein Füller",
        meaning: "bút mực / bút máy", category: "Đồ dùng lớp học",
        rule: "Danh từ kết thúc bằng -er thường mang giống đực (der) và giữ nguyên ở số nhiều.",
        example: "Ist das ein Füller? – Ja, das ist der Füller von Marc.",
        example_vi: "Đây có phải là bút mực không? – Đúng, đó là cây bút mực của Marc."
    },
    {
        word: "Kuli", article: "der", gender: "der", plural: "die Kulis",
        indefinite: "ein Kuli", negation: "kein Kuli",
        meaning: "bút bi (Kugelschreiber)", category: "Đồ dùng lớp học",
        rule: "Viết tắt của der Kugelschreiber, số nhiều thêm -s (die Kulis).",
        example: "Ist das ein Kuli? – Ja, das ist der Kuli von Anna.",
        example_vi: "Đây có phải là một cây bút bi không? – Đúng, đó là bút bi của Anna."
    },
    {
        word: "Bleistift", article: "der", gender: "der", plural: "die Bleistifte",
        indefinite: "ein Bleistift", negation: "kein Bleistift",
        meaning: "bút chì", category: "Đồ dùng lớp học",
        rule: "Ghép từ das Blei (chì) + der Stift (cây bút) -> lấy giống theo từ cuối (der). Số nhiều thêm -e.",
        example: "Ich habe keinen Kuli, aber ich habe einen Bleistift.",
        example_vi: "Tôi không có bút bi, nhưng tôi có một cây bút chì."
    },
    {
        word: "Radiergummi", article: "der", gender: "der", plural: "die Radiergummis",
        indefinite: "ein Radiergummi", negation: "kein Radiergummi",
        meaning: "cục tẩy / cục gôm", category: "Đồ dùng lớp học",
        rule: "Số nhiều thêm đuôi -s (die Radiergummis).",
        example: "Wie heißt das auf Deutsch? – Das ist ein Radiergummi.",
        example_vi: "Cái này tiếng Đức gọi là gì? – Đó là một cục tẩy."
    },
    {
        word: "Becher", article: "der", gender: "der", plural: "die Becher",
        indefinite: "ein Becher", negation: "kein Becher",
        meaning: "cái cốc / cái ly (không quai)", category: "Đồ dùng lớp học",
        rule: "Đuôi -er mang giống đực (der), số nhiều giữ nguyên (die Becher).",
        example: "Ist das ein Becher? – Nein, das ist kein Becher. Das ist ein Heft.",
        example_vi: "Đây có phải là cái cốc không? – Không, đó không phải là cái cốc. Đó là một quyển vở."
    },

    // --- 2. ĐỒ DÙNG LỚP HỌC (GIỐNG CÁI - DIE) ---
    {
        word: "Tafel", article: "die", gender: "die", plural: "die Tafeln",
        indefinite: "eine Tafel", negation: "keine Tafel",
        meaning: "cái bảng đen", category: "Đồ dùng lớp học",
        rule: "Danh từ giống cái kết thúc bằng -el khi sang số nhiều thêm -n (die Tafeln).",
        example: "Die Lehrerin schreibt an die Tafel. Das ist eine Tafel.",
        example_vi: "Cô giáo viết lên bảng. Đó là một cái bảng đen."
    },
    {
        word: "Brille", article: "die", gender: "die", plural: "die Brillen",
        indefinite: "eine Brille", negation: "keine Brille",
        meaning: "cái kính mắt", category: "Đồ dùng lớp học",
        rule: "Đa số danh từ tận cùng bằng -e mang giống cái (die) và thêm -n ở số nhiều.",
        example: "Ist das eine Brille? – Nein, das ist keine Brille. Das ist eine Landkarte.",
        example_vi: "Đây có phải là kính mắt không? – Không, đó không phải kính mắt. Đó là một tấm bản đồ."
    },
    {
        word: "Tasche", article: "die", gender: "die", plural: "die Taschen",
        indefinite: "eine Tasche", negation: "keine Tasche",
        meaning: "túi xách / cặp sách", category: "Đồ dùng lớp học",
        rule: "Tận cùng bằng -e -> giống cái (die), số nhiều thêm -n (die Taschen).",
        example: "Ja, das ist die Tasche von Anna.",
        example_vi: "Đúng vậy, đó là chiếc túi xách của Anna."
    },
    {
        word: "Landkarte", article: "die", gender: "die", plural: "die Landkarten",
        indefinite: "eine Landkarte", negation: "keine Landkarte",
        meaning: "bản đồ", category: "Đồ dùng lớp học",
        rule: "Danh từ ghép (das Land + die Karte) -> lấy giống cái (die) theo từ cuối die Karte.",
        example: "Das ist keine Brille, das ist eine Landkarte.",
        example_vi: "Đó không phải là kính mắt, đó là một tấm bản đồ."
    },

    // --- 3. ĐỒ DÙNG LỚP HỌC (GIỐNG TRUNG - DAS) ---
    {
        word: "Papier", article: "das", gender: "das", plural: "die Papiere",
        indefinite: "ein Papier", negation: "kein Papier",
        meaning: "giấy / tờ giấy (ein Blatt Papier)", category: "Đồ dùng lớp học",
        rule: "Giống trung (das); là danh từ chất liệu không đếm được (một tờ giấy: ein Blatt Papier). Số nhiều die Papiere: giấy tờ tùy thân.",
        example: "Brauchst du Papier? – Ja, ich brauche ein Blatt Papier.",
        example_vi: "Bạn có cần giấy không? – Vâng, tôi cần một tờ giấy."
    },
    {
        word: "Heft", article: "das", gender: "das", plural: "die Hefte",
        indefinite: "ein Heft", negation: "kein Heft",
        meaning: "quyển vở", category: "Đồ dùng lớp học",
        rule: "Giống trung (das), số nhiều thêm -e (die Hefte).",
        example: "Können Sie 'Heft' bitte buchstabieren? – H - E - F - T.",
        example_vi: "Ngài có thể vui lòng đánh vần từ 'Heft' được không? – H - E - F - T."
    },
    {
        word: "Mäppchen", article: "das", gender: "das", plural: "die Mäppchen",
        indefinite: "ein Mäppchen", negation: "kein Mäppchen",
        meaning: "hộp bút / túi đựng bút", category: "Đồ dùng lớp học",
        rule: "Đuôi thu nhỏ -chen luôn mang giống trung (das) 100%, số nhiều giữ nguyên dạng.",
        example: "Ist das dein Mäppchen? – Ja, im Mäppchen sind ein Kuli und ein Bleistift.",
        example_vi: "Đây là hộp bút của bạn à? – Vâng, trong hộp bút có một cây bút bi và một cây bút chì."
    },

    {
        word: "Buch", article: "das", gender: "das", plural: "die Bücher",
        indefinite: "ein Buch", negation: "kein Buch",
        meaning: "quyển sách", category: "Đồ dùng lớp học",
        rule: "Giống trung (das), số nhiều biến âm u -> ü và thêm -er (die Bücher).",
        example: "Ist das ein Buch? – Ja, das ist das Buch von Frau Schiller.",
        example_vi: "Đây có phải là một quyển sách không? – Đúng, đó là quyển sách của bà Schiller."
    },
    {
        word: "Wörterbuch", article: "das", gender: "das", plural: "die Wörterbücher",
        indefinite: "ein Wörterbuch", negation: "kein Wörterbuch",
        meaning: "quyển từ điển", category: "Đồ dùng lớp học",
        rule: "Danh từ ghép (die Wörter + das Buch) -> lấy giống das và số nhiều theo Buch.",
        example: "Das ist kein Heft, das ist ein Wörterbuch.",
        example_vi: "Đó không phải là quyển vở, đó là một quyển từ điển."
    },
    {
        word: "Handy", article: "das", gender: "das", plural: "die Handys",
        indefinite: "ein Handy", negation: "kein Handy",
        meaning: "điện thoại di động", category: "Đồ dùng lớp học",
        rule: "Giống trung (das), số nhiều thêm -s (die Handys - không biến đổi y thành ie).",
        example: "Ist das ein Handy? – Ja, das ist das Handy von David.",
        example_vi: "Đây có phải là điện thoại không? – Đúng, đó là chiếc điện thoại của David."
    },
    {
        word: "Whiteboard", article: "das", gender: "das", plural: "die Whiteboards",
        indefinite: "ein Whiteboard", negation: "kein Whiteboard",
        meaning: "bảng trắng", category: "Đồ dùng lớp học",
        rule: "Từ mượn tiếng Anh đi với das Board -> das Whiteboard, số nhiều thêm -s.",
        example: "Im Deutschkurs haben wir eine Tafel und ein Whiteboard.",
        example_vi: "Trong lớp học tiếng Đức chúng tôi có một bảng đen và một bảng trắng."
    },
    {
        word: "Brötchen", article: "das", gender: "das", plural: "die Brötchen",
        indefinite: "ein Brötchen", negation: "kein Brötchen",
        meaning: "bánh mì nhỏ", category: "Quy tắc hậu tố giống",
        rule: "Mọi danh từ có hậu tố giảm nhẹ -chen luôn mang giống trung (das) 100% và giữ nguyên ở số nhiều.",
        example: "Ich esse ein Brötchen und trinke einen Kaffee.",
        example_vi: "Tôi ăn một chiếc bánh mì nhỏ và uống một ly cà phê."
    },

    // --- 4. ĐỘNG TỪ LỚP HỌC & GIAO TIẾP (VERBEN IM KURS) ---
    {
        word: "verstehen", article: "Verb", gender: "verb", plural: "ich verstehe / Sie verstehen",
        indefinite: "Gốc: versteh-", negation: "Phủ định: verstehe ... nicht",
        meaning: "hiểu, nắm bắt được", category: "Động từ lớp học",
        rule: "Động từ có tiền tố không tách 'ver-'. Khi phủ định cả câu dùng 'nicht': Das verstehe ich nicht.",
        example: "Das verstehe ich nicht. Können Sie das bitte erklären?",
        example_vi: "Điều đó tôi không hiểu. Ngài có thể giải thích điều đó được không?"
    },
    {
        word: "wiederholen", article: "Verb", gender: "verb", plural: "ich wiederhole / Sie wiederholen",
        indefinite: "Gốc: wiederhol-", negation: "Đi với: Können Sie ...?",
        meaning: "lặp lại, nhắc lại", category: "Động từ lớp học",
        rule: "Thường đứng cuối câu ở dạng nguyên mẫu khi đi với động từ khuyết thiếu 'können'.",
        example: "Das verstehe ich nicht. Können Sie das bitte wiederholen?",
        example_vi: "Điều đó tôi không hiểu. Ngài có thể vui lòng lặp lại được không ạ?"
    },
    {
        word: "buchstabieren", article: "Verb", gender: "verb", plural: "ich buchstabiere / Sie buchstabieren",
        indefinite: "Gốc: buchstabier-", negation: "Đuôi: -ieren",
        meaning: "đánh vần từng chữ cái", category: "Động từ lớp học",
        rule: "Động từ đuôi -ieren dùng để yêu cầu đánh vần tên người, thành phố hoặc từ mới.",
        example: "Das verstehe ich nicht. Können Sie das bitte buchstabieren?",
        example_vi: "Điều đó tôi không hiểu. Ngài có thể vui lòng đánh vần từ đó được không ạ?"
    },
    {
        word: "anschreiben", article: "Verb", gender: "verb", plural: "ich schreibe an / Sie schreiben an",
        indefinite: "Tiền tố tách: an-", negation: "Nguyên mẫu cuối câu",
        meaning: "viết lên bảng", category: "Động từ lớp học",
        rule: "Khi đi với 'Können Sie...?', động từ giữ nguyên mẫu 'anschreiben' ở cuối câu.",
        example: "Das verstehe ich nicht. Können Sie das bitte anschreiben?",
        example_vi: "Điều đó tôi không hiểu. Ngài có thể vui lòng viết từ đó lên bảng được không ạ?"
    },
    {
        word: "können", article: "Modalverb", gender: "verb", plural: "ich kann / du kannst / Sie können",
        indefinite: "Khuyết thiếu", negation: "Cấu trúc khung câu",
        meaning: "có thể (nhờ vả lịch sự / khả năng)", category: "Động từ lớp học",
        rule: "Đứng ở vị trí thứ 2 (hoặc đầu câu hỏi Yes/No), đẩy động từ chính về cuối câu ở dạng nguyên mẫu.",
        example: "Können Sie das bitte langsam wiederholen?",
        example_vi: "Ngài có thể vui lòng lặp lại điều đó chậm một chút được không?"
    },

    // --- 5. CÁC DANH TỪ MẪU THEO QUY TẮC HẬU TỐ NHẬN BIẾT GIỐNG ---
    {
        word: "Praktikant", article: "der", gender: "der", plural: "die Praktikanten",
        indefinite: "ein Praktikant", negation: "kein Praktikant",
        meaning: "nam thực tập sinh", category: "Quy tắc hậu tố giống",
        rule: "Hậu tố -ant luôn mang giống đực (der).",
        example: "Er ist Praktikant bei der Post.",
        example_vi: "Anh ấy là một thực tập sinh tại bưu điện."
    },
    {
        word: "Student", article: "der", gender: "der", plural: "die Studenten",
        indefinite: "ein Student", negation: "kein Student",
        meaning: "nam sinh viên", category: "Quy tắc hậu tố giống",
        rule: "Hậu tố -ent luôn mang giống đực (der). Nữ sinh viên là die Studentin.",
        example: "David ist Student aus den USA.",
        example_vi: "David là một sinh viên đến từ Mỹ."
    },
    {
        word: "Teppich", article: "der", gender: "der", plural: "die Teppiche",
        indefinite: "ein Teppich", negation: "kein Teppich",
        meaning: "tấm thảm", category: "Quy tắc hậu tố giống",
        rule: "Hậu tố -ich luôn mang giống đực (der).",
        example: "Ist das ein Teppich? – Ja, der Teppich ist sehr schön.",
        example_vi: "Đây có phải là một tấm thảm không? – Đúng, tấm thảm rất đẹp."
    },
    {
        word: "Polizist", article: "der", gender: "der", plural: "die Polizisten",
        indefinite: "ein Polizist", negation: "kein Polizist",
        meaning: "nam cảnh sát", category: "Quy tắc hậu tố giống",
        rule: "Hậu tố -ist luôn mang giống đực (der).",
        example: "Mein Freund arbeitet als Polizist in Berlin.",
        example_vi: "Bạn tôi làm cảnh sát ở Berlin."
    },
    {
        word: "Zwilling", article: "der", gender: "der", plural: "die Zwillinge",
        indefinite: "ein Zwilling", negation: "kein Zwilling",
        meaning: "anh/em sinh đôi", category: "Quy tắc hậu tố giống",
        rule: "Hậu tố -ling luôn mang giống đực (der).",
        example: "Peter und Paul sind Zwillinge.",
        example_vi: "Peter và Paul là hai anh em sinh đôi."
    },
    {
        word: "Krankheit", article: "die", gender: "die", plural: "die Krankheiten",
        indefinite: "eine Krankheit", negation: "keine Krankheit",
        meaning: "căn bệnh", category: "Quy tắc hậu tố giống",
        rule: "Hậu tố -heit luôn mang giống cái (die) 100%, số nhiều thêm -en.",
        example: "Das ist keine schlimme Krankheit.",
        example_vi: "Đó không phải là một căn bệnh nghiêm trọng."
    },
    {
        word: "Möglichkeit", article: "die", gender: "die", plural: "die Möglichkeiten",
        indefinite: "eine Möglichkeit", negation: "keine Möglichkeit",
        meaning: "khả năng, cơ hội", category: "Quy tắc hậu tố giống",
        rule: "Hậu tố -keit luôn mang giống cái (die) 100%, số nhiều thêm -en.",
        example: "Das ist eine gute Möglichkeit für uns.",
        example_vi: "Đó là một cơ hội tốt cho chúng tôi."
    },
    {
        word: "Freundschaft", article: "die", gender: "die", plural: "die Freundschaften",
        indefinite: "eine Freundschaft", negation: "keine Freundschaft",
        meaning: "tình bạn", category: "Quy tắc hậu tố giống",
        rule: "Hậu tố -schaft luôn mang giống cái (die) 100%.",
        example: "Die Freundschaft zwischen Anna und Sophie ist toll.",
        example_vi: "Tình bạn của Anna và Sophie thật tuyệt vời."
    },
    {
        word: "Kleidung", article: "die", gender: "die", plural: "die Kleidungen",
        indefinite: "eine Kleidung", negation: "keine Kleidung",
        meaning: "quần áo, trang phục", category: "Quy tắc hậu tố giống",
        rule: "Hậu tố -ung luôn mang giống cái (die) 100%.",
        example: "Die Kleidung aus Italien ist sehr modern.",
        example_vi: "Trang phục từ Ý rất hiện đại."
    },
    {
        word: "Sekretärin", article: "die", gender: "die", plural: "die Sekretärinnen",
        indefinite: "eine Sekretärin", negation: "keine Sekretärin",
        meaning: "nữ thư ký", category: "Quy tắc hậu tố giống",
        rule: "Danh từ nghề nghiệp nữ giới có đuôi -in luôn mang giống cái (die), số nhiều thêm -nen.",
        example: "Frau Bui arbeitet als Sekretärin in Hamburg.",
        example_vi: "Bà Bùi làm nữ thư ký tại Hamburg."
    },
    {
        word: "Dokument", article: "das", gender: "das", plural: "die Dokumente",
        indefinite: "ein Dokument", negation: "kein Dokument",
        meaning: "tài liệu, văn kiện", category: "Quy tắc hậu tố giống",
        rule: "Đa số đuôi -ment mang giống trung (das), NGOẠI TRỪ: der Moment (khoảnh khắc)!",
        example: "Ist das ein Dokument? – Ja, das ist das Dokument von Herrn Nguyen.",
        example_vi: "Đây có phải là tài liệu không? – Đúng, đó là tài liệu của ông Nguyễn."
    },
    {
        word: "Moment", article: "der", gender: "der", plural: "die Momente",
        indefinite: "ein Moment", negation: "kein Moment",
        meaning: "khoảnh khắc, giây lát (NGOẠI LỆ)", category: "Quy tắc hậu tố giống",
        rule: "⚠️ NGOẠI LỆ QUAN TRỌNG: Dù kết thúc bằng -ment nhưng 'der Moment' mang giống đực!",
        example: "Einen Moment, bitte! Ich schreibe das Wort an.",
        example_vi: "Xin chờ một lát! Tôi sẽ viết từ đó lên bảng."
    },
    {
        word: "Ergebnis", article: "das", gender: "das", plural: "die Ergebnisse",
        indefinite: "ein Ergebnis", negation: "kein Ergebnis",
        meaning: "kết quả", category: "Quy tắc hậu tố giống",
        rule: "Đa số đuôi -nis mang giống trung (das), NGOẠI TRỪ: die Erlaubnis (sự cho phép)!",
        example: "Das Ergebnis im Deutschkurs ist super.",
        example_vi: "Kết quả trong khóa học tiếng Đức rất tuyệt."
    },
    {
        word: "Erlaubnis", article: "die", gender: "die", plural: "die Erlaubnisse",
        indefinite: "eine Erlaubnis", negation: "keine Erlaubnis",
        meaning: "sự cho phép, giấy phép (NGOẠI LỆ)", category: "Quy tắc hậu tố giống",
        rule: "⚠️ NGOẠI LỆ QUAN TRỌNG: Dù kết thúc bằng -nis nhưng 'die Erlaubnis' mang giống cái!",
        example: "Hast du die Erlaubnis von der Lehrerin?",
        example_vi: "Bạn có sự cho phép của cô giáo chưa?"
    },
    // --- 4. BÀI 3: DANH LAM THẮNG CẢNH CHÂU ÂU (SEHENSWÜRDIGKEITEN) ---
    {
        word: "Sehenswürdigkeit", article: "die", gender: "die", plural: "die Sehenswürdigkeiten",
        indefinite: "eine Sehenswürdigkeit", negation: "keine Sehenswürdigkeit",
        meaning: "danh lam thắng cảnh, điểm tham quan", category: "Danh lam thắng cảnh",
        rule: "Hậu tố -keit luôn mang giống cái (die) 100%, số nhiều thêm -en.",
        example: "Der Eiffelturm ist eine berühmte Sehenswürdigkeit in Europa.",
        example_vi: "Tháp Eiffel là một danh lam thắng cảnh nổi tiếng ở châu Âu."
    },
    {
        word: "Akropolis", article: "die", gender: "die", plural: "— (Danh từ riêng)",
        indefinite: "Athen (Hy Lạp)", negation: "Griechenland",
        meaning: "Thành cổ Akropolis (ở Athens, Hy Lạp)", category: "Danh lam thắng cảnh",
        rule: "Danh thắng nổi tiếng ở Athen (Griechenland), luôn đi kèm mạo từ xác định 'die'.",
        example: "Was ist das? – Das ist die Akropolis. Sie liegt in Athen, Griechenland.",
        example_vi: "Đây là gì? – Đó là thành cổ Akropolis. Nó nằm ở Athens, Hy Lạp."
    },
    {
        word: "Big Ben", article: "der", gender: "der", plural: "— (Danh từ riêng)",
        indefinite: "London (Anh)", negation: "England / Großbritannien",
        meaning: "Tháp đồng hồ Big Ben (ở London, Anh)", category: "Danh lam thắng cảnh",
        rule: "Mang giống đực (der) theo danh từ der Turm (ngọn tháp).",
        example: "Wo ist der Big Ben? – Der Big Ben ist in London, England.",
        example_vi: "Tháp Big Ben ở đâu? – Tháp Big Ben ở London, nước Anh."
    },
    {
        word: "Eiffelturm", article: "der", gender: "der", plural: "die Eiffeltürme",
        indefinite: "Paris (Pháp)", negation: "Frankreich",
        meaning: "Tháp Eiffel (ở Paris, Pháp)", category: "Danh lam thắng cảnh",
        rule: "Danh từ ghép lấy giống theo từ cuối: der Turm (ngọn tháp) -> der Eiffelturm.",
        example: "Der Eiffelturm steht in Paris. Paris liegt in Frankreich.",
        example_vi: "Tháp Eiffel nằm ở Paris. Paris thuộc nước Pháp."
    },
    {
        word: "Schiefe Turm (von Pisa)", article: "der", gender: "der", plural: "Pisa (Ý)",
        indefinite: "ein schiefer Turm", negation: "Italien",
        meaning: "Tháp nghiêng Pisa (ở Pisa, Ý)", category: "Danh lam thắng cảnh",
        rule: "Cụm danh từ có tính từ 'schief' (nghiêng) + der Turm (tháp) -> der Schiefe Turm von Pisa.",
        example: "Wo ist der Schiefe Turm von Pisa? – Er ist in Pisa, Italien.",
        example_vi: "Tháp nghiêng Pisa ở đâu? – Nó nằm ở thành phố Pisa, nước Ý."
    },
    {
        word: "Prater", article: "der", gender: "der", plural: "— (Danh từ riêng)",
        indefinite: "Wien (Áo)", negation: "Österreich",
        meaning: "Công viên giải trí Prater (ở Viên, Áo)", category: "Danh lam thắng cảnh",
        rule: "Mang giống đực (der), tọa lạc tại thủ đô Wien của nước Áo (Österreich).",
        example: "Der Prater ist in Wien. Wien liegt im Osten von Österreich.",
        example_vi: "Công viên Prater ở Viên. Viên nằm ở phía Đông của nước Áo."
    },
    {
        word: "Brandenburger Tor", article: "das", gender: "das", plural: "Berlin (Đức)",
        indefinite: "ein Tor", negation: "Deutschland",
        meaning: "Cổng Brandenburg (ở Berlin, Đức)", category: "Danh lam thắng cảnh",
        rule: "Lấy giống trung (das) theo danh từ chính das Tor (cái cổng).",
        example: "Was ist das? – Das ist das Brandenburger Tor in Berlin, Deutschland.",
        example_vi: "Đây là gì? – Đó là Cổng Brandenburg ở Berlin, CHLB Đức."
    },
    {
        word: "Rote Platz", article: "der", gender: "der", plural: "Moskau (Nga)",
        indefinite: "ein Platz", negation: "Russland",
        meaning: "Quảng trường Đỏ (ở Mát-xcơ-va, Nga)", category: "Danh lam thắng cảnh",
        rule: "Lấy giống đực (der) theo danh từ der Platz (quảng trường).",
        example: "Der Rote Platz ist in Moskau. Moskau liegt in Russland.",
        example_vi: "Quảng trường Đỏ nằm ở Mát-xcơ-va. Mát-xcơ-va thuộc nước Nga."
    },

    // --- 5. BÀI 3: QUỐC GIA CÓ MẠO TỪ & ĐỊA LÝ (LÄNDER MIT ARTIKEL) ---
    {
        word: "Schweiz", article: "die", gender: "die", plural: "Ngôn ngữ: Deutsch, Französisch, Italienisch",
        indefinite: "in der Schweiz", negation: "aus der Schweiz",
        meaning: "Thụy Sỹ (Quốc gia có mạo từ die)", category: "Quốc gia & Ngôn ngữ",
        rule: "Quốc gia mang giống cái (die). Khi đi với 'aus' hoặc 'in' ở Dativ phải đổi thành 'aus der Schweiz' / 'in der Schweiz'.",
        example: "Meine Tante wohnt in der Schweiz. Dort spricht man Deutsch, Französisch und Italienisch.",
        example_vi: "Cô của tôi sống ở Thụy Sỹ. Ở đó người ta nói tiếng Đức, tiếng Pháp và tiếng Ý."
    },
    {
        word: "Türkei", article: "die", gender: "die", plural: "Ngôn ngữ: Türkisch",
        indefinite: "in der Türkei", negation: "aus der Türkei",
        meaning: "Thổ Nhĩ Kỳ (Quốc gia có mạo từ die)", category: "Quốc gia & Ngôn ngữ",
        rule: "Mọi quốc gia tận cùng bằng đuôi -ei đều mang giống cái (die). Dativ: aus/in der Türkei.",
        example: "Er kommt aus der Türkei und spricht Türkisch.",
        example_vi: "Anh ấy đến từ Thổ Nhĩ Kỳ và nói tiếng Thổ Nhĩ Kỳ."
    },
    {
        word: "Slowakei", article: "die", gender: "die", plural: "Ngôn ngữ: Slowakisch",
        indefinite: "in der Slowakei", negation: "aus der Slowakei",
        meaning: "Slovakia (Quốc gia có mạo từ die)", category: "Quốc gia & Ngôn ngữ",
        rule: "Đuôi -ei mang giống cái (die). Dativ: aus/in der Slowakei.",
        example: "Bratislava liegt in der Slowakei. Man spricht dort Slowakisch.",
        example_vi: "Bratislava nằm ở Slovakia. Ở đó người ta nói tiếng Slovakia."
    },
    {
        word: "Iran", article: "der", gender: "der", plural: "Ngôn ngữ: Persisch (Tiếng Ba Tư)",
        indefinite: "im (in dem) Iran", negation: "aus dem Iran",
        meaning: "Iran (Quốc gia có mạo từ der)", category: "Quốc gia & Ngôn ngữ",
        rule: "Quốc gia mang giống đực (der). Ở Dativ đổi thành 'aus dem Iran' và 'im Iran'. Ngôn ngữ là Persisch!",
        example: "Mein Kollege kommt aus dem Iran. Er spricht Persisch.",
        example_vi: "Đồng nghiệp của tôi đến từ Iran. Anh ấy nói tiếng Ba Tư."
    },
    {
        word: "USA", article: "die (Pl.)", gender: "die", plural: "Ngôn ngữ: Englisch",
        indefinite: "in den USA", negation: "aus den USA",
        meaning: "Hợp chủng quốc Hoa Kỳ - Mỹ (Số nhiều)", category: "Quốc gia & Ngôn ngữ",
        rule: "Danh từ số nhiều (Plural). Khi đi với 'aus' hoặc 'in' ở Dativ đổi thành 'aus den USA' / 'in den USA'.",
        example: "Die Lehrerin ist nett, sie kommt aus den USA.",
        example_vi: "Cô giáo rất tốt bụng, cô ấy đến từ nước Mỹ."
    },
    {
        word: "Niederlande", article: "die (Pl.)", gender: "die", plural: "Ngôn ngữ: Niederländisch",
        indefinite: "in den Niederlanden", negation: "aus den Niederlanden",
        meaning: "Hà Lan (Số nhiều)", category: "Quốc gia & Ngôn ngữ",
        rule: "Danh từ số nhiều (Plural). Dativ: in den Niederlanden / aus den Niederlanden.",
        example: "Amsterdam ist in den Niederlanden. Man spricht dort Niederländisch.",
        example_vi: "Amsterdam ở Hà Lan. Ở đó người ta nói tiếng Hà Lan."
    },

    // --- 6. BÀI 3: PHƯƠNG HƯỚNG & ĐỊNH HƯỚNG BẢN ĐỒ (HIMMELSRICHTUNGEN) ---
    {
        word: "Norden", article: "der", gender: "der", plural: "Tính từ: nördlich",
        indefinite: "im Norden von", negation: "nördlich von",
        meaning: "phía Bắc, miền Bắc (im Norden von + (nằm trong) / nördlich von + (nằm ngoài, phía bắc của))", category: "Phương hướng & Bản đồ",
        rule: "Mọi phương hướng đều mang giống đực (der). 'im Norden von' (nằm trong) vs. 'nördlich von' (nằm ngoài, phía bắc của).",
        example: "Wo liegt Hamburg? – Hamburg liegt im Norden von Deutschland (nördlich von Berlin).",
        example_vi: "Hamburg nằm ở đâu? – Hamburg nằm ở miền Bắc nước Đức (về phía Bắc của Berlin)."
    },
    {
        word: "Süden", article: "der", gender: "der", plural: "Tính từ: südlich",
        indefinite: "im Süden von", negation: "südlich von",
        meaning: "phía Nam, miền Nam (im Süden von + (nằm trong) / südlich von + (nằm ngoài, phía nam của))", category: "Phương hướng & Bản đồ",
        rule: "Giống đực (der). 'im Süden von' (nằm trong) vs. 'südlich von' (nằm ngoài, phía nam của).",
        example: "Long An liegt im Süden von Vietnam (südwestlich von Ho-Chi-Minh-Stadt).",
        example_vi: "Long An nằm ở miền Nam của Việt Nam."
    },
    {
        word: "Osten", article: "der", gender: "der", plural: "Tính từ: östlich",
        indefinite: "im Osten von", negation: "östlich von",
        meaning: "phía Đông, miền Đông (im Osten von + (nằm trong) / östlich von + (nằm ngoài, phía đông của))", category: "Phương hướng & Bản đồ",
        rule: "Giống đực (der). 'im Osten von' (nằm trong) vs. 'östlich von' (nằm ngoài, phía đông của). Tính từ: östlich.",
        example: "Berlin liegt im Osten von Deutschland (östlich von Magdeburg).",
        example_vi: "Berlin nằm ở phía Đông của nước Đức."
    },
    {
        word: "Westen", article: "der", gender: "der", plural: "Tính từ: westlich",
        indefinite: "im Westen von", negation: "westlich von",
        meaning: "phía Tây, miền Tây (im Westen von + (nằm trong) / westlich von + (nằm ngoài, phía tây của))", category: "Phương hướng & Bản đồ",
        rule: "Giống đực (der). 'im Westen von' (nằm trong) vs. 'westlich von' (nằm ngoài, phía tây của). Tính từ: westlich.",
        example: "Köln liegt im Westen von Deutschland (westlich von Frankfurt).",
        example_vi: "Köln nằm ở phía Tây của nước Đức."
    },
    {
        word: "Nordosten", article: "der", gender: "der", plural: "Tính từ: nordöstlich",
        indefinite: "im Nordosten von", negation: "nordöstlich von",
        meaning: "phía Đông Bắc (im Nordosten von + (nằm trong) / nordöstlich von + (nằm ngoài, phía đông bắc của))", category: "Phương hướng & Bản đồ",
        rule: "Tiếng Đức đặt Bắc (Nord-) trước Đông (-osten). 'im Nordosten von' (nằm trong) vs. 'nordöstlich von' (nằm ngoài, phía đông bắc của).",
        example: "Hai Phong liegt im Nordosten von Vietnam (nordöstlich von Hanoi).",
        example_vi: "Hải Phòng nằm ở phía Đông Bắc của Việt Nam."
    },
    {
        word: "Südosten", article: "der", gender: "der", plural: "Tính từ: südöstlich",
        indefinite: "im Südosten von", negation: "südöstlich von",
        meaning: "phía Đông Nam (ghép Nam + Đông)", category: "Phương hướng & Bản đồ",
        rule: "Tiếng Đức đặt Nam (Süd-) trước Đông (-osten). Tính từ: südöstlich.",
        example: "Dresden liegt im Südosten von Deutschland.",
        example_vi: "Dresden nằm ở phía Đông Nam của nước Đức."
    },
    {
        word: "Nordwesten", article: "der", gender: "der", plural: "Tính từ: nordwestlich",
        indefinite: "im Nordwesten von", negation: "nordwestlich von",
        meaning: "phía Tây Bắc (ghép Bắc + Tây)", category: "Phương hướng & Bản đồ",
        rule: "Tiếng Đức đặt Bắc (Nord-) trước Tây (-westen). Tính từ: nordwestlich.",
        example: "Dien Bien liegt im Nordwesten von Vietnam.",
        example_vi: "Điện Biên nằm ở phía Tây Bắc của Việt Nam."
    },
    {
        word: "Südwesten", article: "der", gender: "der", plural: "Tính từ: südwestlich",
        indefinite: "im Südwesten von", negation: "südwestlich von",
        meaning: "phía Tây Nam (ghép Nam + Tây)", category: "Phương hướng & Bản đồ",
        rule: "Tiếng Đức đặt Nam (Süd-) trước Tây (-westen). Tính từ: südwestlich.",
        example: "Can Tho liegt im Südwesten von Vietnam.",
        example_vi: "Cần Thơ nằm ở phía Tây Nam của Việt Nam."
    },
    {
        word: "Mitte", article: "die", gender: "die", plural: "Cụm cố định: in der Mitte von",
        indefinite: "in der Mitte", negation: "Không có dạng -lich",
        meaning: "trung tâm, ở giữa, miền Trung", category: "Phương hướng & Bản đồ",
        rule: "Mang giống cái (die) nên khi đi với giới từ 'in' ở Dativ phải đổi thành 'in der Mitte von'.",
        example: "Wo liegt Da Nang? – Da Nang liegt in der Mitte von Vietnam.",
        example_vi: "Đà Nẵng nằm ở đâu? – Đà Nẵng nằm ở miền Trung của Việt Nam."
    },
    {
        word: "Landkarte", article: "die", gender: "die", plural: "die Landkarten",
        indefinite: "eine Landkarte", negation: "keine Landkarte",
        meaning: "bản đồ địa lý", category: "Phương hướng & Bản đồ",
        rule: "Danh từ ghép (das Land + die Karte) -> lấy giống cái theo từ cuối (die Karte).",
        example: "Wir sehen die Städte auf der Landkarte.",
        example_vi: "Chúng tôi xem các thành phố trên bản đồ địa lý."
    },
    {
        word: "Hausaufgabe", article: "die", gender: "die", plural: "die Hausaufgaben (thường dùng số nhiều)",
        indefinite: "eine Hausaufgabe", negation: "keine Hausaufgaben",
        meaning: "bài tập về nhà", category: "Đồ dùng lớp học",
        rule: "Danh từ ghép (das Haus + die Aufgabe) -> lấy giống cái (die), thường dùng ở dạng số nhiều không mạo từ: Hausaufgaben machen.",
        example: "Er macht Hausaufgaben. – Was macht er? / Macht er Hausaufgaben?",
        example_vi: "Anh ấy làm bài tập về nhà. – Anh ấy làm gì? / Anh ấy có làm bài tập về nhà không?"
    },

    // --- 7. BÀI 4: NHÀ Ở & CÁC PHÒNG (MENSCHEN UND HÄUSER) ---
    {
        word: "Garten", article: "der", gender: "der", plural: "die Gärten",
        indefinite: "ein Garten", negation: "kein Garten", akkusativ: "den / einen / keinen Garten",
        meaning: "khu vườn", category: "Nhà ở & Phòng ốc",
        rule: "Biến âm a -> ä ở số nhiều (die Gärten). Giống đực ở Akkusativ đổi thành den/einen/keinen Garten.",
        example: "Wir haben einen großen Garten. Ich finde den Garten sehr schön.",
        example_vi: "Chúng mình có một khu vườn lớn. Mình thấy khu vườn rất đẹp."
    },
    {
        word: "Balkon", article: "der", gender: "der", plural: "die Balkone",
        indefinite: "ein Balkon", negation: "kein Balkon", akkusativ: "den / einen / keinen Balkon",
        meaning: "ban công", category: "Nhà ở & Phòng ốc",
        rule: "Số nhiều thêm -e. Sau cấu trúc 'es gibt' (Akkusativ) đổi thành 'einen Balkon'.",
        example: "Oben gibt es einen Balkon.",
        example_vi: "Ở tầng trên có một cái ban công."
    },
    {
        word: "Flur", article: "der", gender: "der", plural: "die Flure",
        indefinite: "ein Flur", negation: "kein Flur", akkusativ: "den / einen / keinen Flur",
        meaning: "hành lang", category: "Nhà ở & Phòng ốc • Tòa nhà, Văn phòng & Đồ vật Bàn làm việc (Bài 6)",
        rule: "Số nhiều thêm -e. Đại từ nhân xưng thay thế ở Nominativ là 'Er' (Er ist lang und dunkel).",
        example: "Das Haus hat einen Flur. Er ist lang und dunkel.",
        example_vi: "Ngôi nhà có một hành lang. Nó dài và tối."
    },
    {
        word: "Keller", article: "der", gender: "der", plural: "die Keller",
        indefinite: "ein Keller", negation: "kein Keller", akkusativ: "den / einen / keinen Keller",
        meaning: "tầng hầm", category: "Nhà ở & Phòng ốc",
        rule: "Đuôi -er giữ nguyên ở số nhiều. Akkusativ đổi thành: einen Keller / keinen Keller.",
        example: "Die Wohnung hat einen Keller.",
        example_vi: "Căn hộ có một tầng hầm."
    },
    {
        word: "Stock", article: "der", gender: "der", plural: "die Stockwerke",
        indefinite: "ein Stock", negation: "kein Stock", akkusativ: "den / einen / keinen Stock",
        meaning: "tầng lầu", category: "Nhà ở & Phòng ốc • Tòa nhà, Văn phòng & Đồ vật Bàn làm việc (Bài 6)",
        rule: "Số nhiều dùng die Stockwerke (với nghĩa tầng lầu). Ghi chú: der erste Stock = lầu 1 (tầng 2 theo cách đếm Việt Nam); die Stöcke = những cây gậy (nghĩa khác).",
        example: "Meine Wohnung liegt im zweiten Stock.",
        example_vi: "Căn hộ của tôi nằm ở tầng hai."
    },
    {
        word: "Wohnung", article: "die", gender: "die", plural: "die Wohnungen",
        indefinite: "eine Wohnung", negation: "keine Wohnung", akkusativ: "die / eine / keine Wohnung",
        meaning: "căn hộ", category: "Nhà ở & Phòng ốc",
        rule: "Hậu tố -ung luôn mang giống cái (die) 100%, số nhiều thêm -en. Akkusativ giữ nguyên.",
        example: "Wir suchen eine neue Wohnung in Berlin.",
        example_vi: "Chúng mình đang tìm một căn hộ mới ở Berlin."
    },
    {
        word: "Garage", article: "die", gender: "die", plural: "die Garagen",
        indefinite: "eine Garage", negation: "keine Garage", akkusativ: "die / eine / keine Garage",
        meaning: "ga-ra ô tô, nhà để xe", category: "Nhà ở & Phòng ốc",
        rule: "Đuôi -e mang giống cái (die), số nhiều thêm -n. Mạo từ Akkusativ giữ nguyên.",
        example: "Das Haus hat eine große Garage.",
        example_vi: "Ngôi nhà có một ga-ra để xe rộng rãi."
    },
    {
        word: "Terrasse", article: "die", gender: "die", plural: "die Terrassen",
        indefinite: "eine Terrasse", negation: "keine Terrasse", akkusativ: "die / eine / keine Terrasse",
        meaning: "sân hiên, hiên nhà", category: "Nhà ở & Phòng ốc",
        rule: "Đuôi -e mang giống cái (die), số nhiều thêm -n.",
        example: "Im Sommer sitzen wir oft auf der Terrasse.",
        example_vi: "Vào mùa hè chúng tôi hay ngồi ngoài sân hiên."
    },
    {
        word: "Küche", article: "die", gender: "die", plural: "die Küchen",
        indefinite: "eine Küche", negation: "keine Küche", akkusativ: "die / eine / keine Küche",
        meaning: "nhà bếp, phòng bếp", category: "Nhà ở & Phòng ốc",
        rule: "Đuôi -e mang giống cái (die). Mạo từ sở hữu thêm đuôi -e: Meine Küche ist klein und schön.",
        example: "Ich finde die Küche zu klein.",
        example_vi: "Mình thấy căn bếp hơi quá nhỏ."
    },
    {
        word: "Toilette", article: "die", gender: "die", plural: "die Toiletten",
        indefinite: "eine Toilette", negation: "keine Toilette", akkusativ: "die / eine / keine Toilette",
        meaning: "nhà vệ sinh", category: "Nhà ở & Phòng ốc",
        rule: "Đuôi -e mang giống cái (die), số nhiều thêm -n (die Toiletten).",
        example: "Wo ist die Toilette, bitte?",
        example_vi: "Xin hỏi nhà vệ sinh ở đâu ạ?"
    },
    {
        word: "Haus", article: "das", gender: "das", plural: "die Häuser",
        indefinite: "ein Haus", negation: "kein Haus", akkusativ: "das / ein / kein Haus",
        meaning: "ngôi nhà", category: "Nhà ở & Phòng ốc",
        rule: "Số nhiều biến âm au -> äu và thêm đuôi -er (die Häuser). Giống trung ở Akkusativ giữ nguyên.",
        example: "Wir haben ein Haus. Unser Haus ist sehr alt.",
        example_vi: "Chúng mình có một ngôi nhà. Nhà của chúng mình rất cũ."
    },
    {
        word: "Wohnheim", article: "das", gender: "das", plural: "die Wohnheime",
        indefinite: "ein Wohnheim", negation: "kein Wohnheim", akkusativ: "das / ein / kein Wohnheim",
        meaning: "ký túc xá", category: "Nhà ở & Phòng ốc",
        rule: "Ghép wohnen + das Heim -> mang giống trung (das), số nhiều thêm -e.",
        example: "Lukas wohnt im Studentenwohnheim.",
        example_vi: "Lukas sống trong ký túc xá sinh viên."
    },
    {
        word: "Fenster", article: "das", gender: "das", plural: "die Fenster",
        indefinite: "ein Fenster", negation: "kein Fenster", akkusativ: "das / ein / kein Fenster",
        meaning: "cửa sổ", category: "Nhà ở & Phòng ốc",
        rule: "Đuôi -er giống trung, số nhiều giữ nguyên (die Fenster).",
        example: "Das Zimmer hat ein großes Fenster.",
        example_vi: "Căn phòng có một cửa sổ lớn."
    },
    {
        word: "Zimmer", article: "das", gender: "das", plural: "die Zimmer",
        indefinite: "ein Zimmer", negation: "kein Zimmer", akkusativ: "das / ein / kein Zimmer",
        meaning: "căn phòng", category: "Nhà ở & Phòng ốc",
        rule: "Đuôi -er giống trung, số nhiều giữ nguyên. Mọi phòng ghép với -zimmer đều là das!",
        example: "Unser Haus hat 5 Zimmer.",
        example_vi: "Ngôi nhà của chúng tôi có 5 phòng."
    },
    {
        word: "Wohnzimmer", article: "das", gender: "das", plural: "die Wohnzimmer",
        indefinite: "ein Wohnzimmer", negation: "kein Wohnzimmer", akkusativ: "das / ein / kein Wohnzimmer",
        meaning: "phòng khách", category: "Nhà ở & Phòng ốc",
        rule: "Ghép với das Zimmer -> luôn mang giống trung (das), số nhiều giữ nguyên. Đại từ thay thế là Es.",
        example: "Mein Wohnzimmer ist hell und modern. Es hat einen Fernseher.",
        example_vi: "Phòng khách của tôi sáng và hiện đại. Nó có 1 Tivi."
    },
    {
        word: "Badezimmer", article: "das", gender: "das", plural: "die Badezimmer",
        indefinite: "ein Badezimmer", negation: "kein Badezimmer", akkusativ: "das / ein / kein Badezimmer",
        meaning: "phòng tắm (das Bad)", category: "Nhà ở & Phòng ốc",
        rule: "Ghép baden + das Zimmer -> giống trung (das). Viết gọn là das Bad (die Bäder).",
        example: "Das Badezimmer ist sehr sauber.",
        example_vi: "Phòng tắm rất sạch sẽ."
    },
    {
        word: "Schlafzimmer", article: "das", gender: "das", plural: "die Schlafzimmer",
        indefinite: "ein Schlafzimmer", negation: "kein Schlafzimmer", akkusativ: "das / ein / kein Schlafzimmer",
        meaning: "phòng ngủ", category: "Nhà ở & Phòng ốc",
        rule: "Ghép schlafen + das Zimmer -> giống trung (das), số nhiều giữ nguyên.",
        example: "Mein Schlafzimmer ist gemütlich und hat ein Bett.",
        example_vi: "Phòng ngủ của tôi thì ấm cúng và có 1 giường."
    },
    {
        word: "Esszimmer", article: "das", gender: "das", plural: "die Esszimmer",
        indefinite: "ein Esszimmer", negation: "kein Esszimmer", akkusativ: "das / ein / kein Esszimmer",
        meaning: "phòng ăn", category: "Nhà ở & Phòng ốc",
        rule: "Ghép essen + das Zimmer -> giống trung (das).",
        example: "Wir essen zusammen im Esszimmer.",
        example_vi: "Chúng tôi ăn cùng nhau trong phòng ăn."
    },
    {
        word: "Arbeitszimmer", article: "das", gender: "das", plural: "die Arbeitszimmer",
        indefinite: "ein Arbeitszimmer", negation: "kein Arbeitszimmer", akkusativ: "das / ein / kein Arbeitszimmer",
        meaning: "phòng làm việc", category: "Nhà ở & Phòng ốc",
        rule: "Ghép die Arbeit + s + das Zimmer -> giống trung (das). Đại từ thay thế là Es.",
        example: "Mein Arbeitszimmer ist klein, aber hell. Es hat einen Tisch und einen Stuhl.",
        example_vi: "Phòng làm việc của tôi nhỏ nhưng sáng. Nó có 1 bàn và 1 ghế."
    },
    {
        word: "Kinderzimmer", article: "das", gender: "das", plural: "die Kinderzimmer",
        indefinite: "ein Kinderzimmer", negation: "kein Kinderzimmer", akkusativ: "das / ein / kein Kinderzimmer",
        meaning: "phòng trẻ em", category: "Nhà ở & Phòng ốc",
        rule: "Ghép die Kinder + das Zimmer -> giống trung (das).",
        example: "Das Kinderzimmer ist bunt und schön.",
        example_vi: "Phòng trẻ em rực rỡ và đẹp."
    },

    // --- 8. BÀI 4: NỘI THẤT & ĐỒ ĐẠC (MÖBEL & EINRICHTUNG) ---
    {
        word: "Schrank", article: "der", gender: "der", plural: "die Schränke",
        indefinite: "ein Schrank", negation: "kein Schrank", akkusativ: "den / einen / keinen Schrank",
        meaning: "cái tủ (tủ quần áo)", category: "Nội thất & Đồ đạc",
        rule: "Số nhiều thêm Umlaut a -> ä và -e. Sau động từ haben/kaufen (Akkusativ) đổi thành: einen Schrank.",
        example: "Er kauft einen neuen Schrank für das Schlafzimmer.",
        example_vi: "Anh ấy mua một cái tủ mới cho phòng ngủ."
    },
    {
        word: "Kühlschrank", article: "der", gender: "der", plural: "die Kühlschränke",
        indefinite: "ein Kühlschrank", negation: "kein Kühlschrank", akkusativ: "den / einen / keinen Kühlschrank",
        meaning: "tủ lạnh", category: "Nội thất & Đồ đạc",
        rule: "Ghép kühl + der Schrank -> giống đực (der). Akkusativ: einen Kühlschrank.",
        example: "Die Küche hat einen modernen Kühlschrank.",
        example_vi: "Nhà bếp có một chiếc tủ lạnh hiện đại."
    },
    {
        word: "Teppich", article: "der", gender: "der", plural: "die Teppiche",
        indefinite: "ein Teppich", negation: "kein Teppich", akkusativ: "den / einen / keinen Teppich",
        meaning: "tấm thảm", category: "Nội thất & Đồ đạc",
        rule: "Hậu tố -ich luôn mang giống đực (der). Số nhiều thêm -e. Akkusativ: einen Teppich.",
        example: "Im Wohnzimmer liegt ein schöner Teppich.",
        example_vi: "Trong phòng khách có trải một tấm thảm đẹp."
    },
    {
        word: "Spiegel", article: "der", gender: "der", plural: "die Spiegel",
        indefinite: "ein Spiegel", negation: "kein Spiegel", akkusativ: "den / einen / keinen Spiegel",
        meaning: "cái gương", category: "Nội thất & Đồ đạc",
        rule: "Tận cùng -el, số nhiều giữ nguyên. Akkusativ: einen Spiegel.",
        example: "Das Bad hat einen großen Spiegel.",
        example_vi: "Phòng tắm có một chiếc gương lớn."
    },
    {
        word: "Fernseher", article: "der", gender: "der", plural: "die Fernseher",
        indefinite: "ein Fernseher", negation: "kein Fernseher", akkusativ: "den / einen / keinen Fernseher",
        meaning: "Tivi (máy truyền hình)", category: "Nội thất & Đồ đạc",
        rule: "Tận cùng -er chỉ thiết bị mang giống đực (der). Akkusativ đổi thành: einen Fernseher.",
        example: "Mein Wohnzimmer hat einen Fernseher und ein Bücherregal.",
        example_vi: "Phòng khách của tôi có 1 chiếc Tivi và 1 giá sách."
    },
    {
        word: "Lampe", article: "die", gender: "die", plural: "die Lampen",
        indefinite: "eine Lampe", negation: "keine Lampe", akkusativ: "die / eine / keine Lampe",
        meaning: "cái đèn", category: "Nội thất & Đồ đạc",
        rule: "Tận cùng -e mang giống cái (die), số nhiều thêm -n. Akkusativ giữ nguyên.",
        example: "Auf dem Schreibtisch steht eine Lampe.",
        example_vi: "Trên bàn làm việc có một cái đèn."
    },
    {
        word: "Spüle", article: "die", gender: "die", plural: "die Spülen",
        indefinite: "eine Spüle", negation: "keine Spüle", akkusativ: "die / eine / keine Spüle",
        meaning: "bồn rửa bát", category: "Nội thất & Đồ đạc",
        rule: "Đuôi -e mang giống cái (die), số nhiều thêm -n.",
        example: "Die Küche hat eine Spüle und einen Herd.",
        example_vi: "Nhà bếp có một bồn rửa bát và một cái bếp."
    },
    {
        word: "Bett", article: "das", gender: "das", plural: "die Betten",
        indefinite: "ein Bett", negation: "kein Bett", akkusativ: "das / ein / kein Bett",
        meaning: "cái giường", category: "Nội thất & Đồ đạc",
        rule: "Ngoại lệ số nhiều của giống trung thêm -en: die Betten. Akkusativ giữ nguyên ein Bett.",
        example: "Mein Schlafzimmer hat ein bequemes Bett.",
        example_vi: "Phòng ngủ của tôi có một chiếc giường êm ái."
    },
    {
        word: "Regal", article: "das", gender: "das", plural: "die Regale",
        indefinite: "ein Regal", negation: "kein Regal", akkusativ: "das / ein / kein Regal",
        meaning: "cái giá, cái kệ", category: "Nội thất & Đồ đạc",
        rule: "Giống trung (das), số nhiều thêm -e (die Regale).",
        example: "Das Arbeitszimmer hat ein weißes Regal.",
        example_vi: "Phòng làm việc có một cái kệ màu trắng."
    },
    {
        word: "Bücherregal", article: "das", gender: "das", plural: "die Bücherregale",
        indefinite: "ein Bücherregal", negation: "kein Bücherregal", akkusativ: "das / ein / kein Bücherregal",
        meaning: "giá sách, kệ sách", category: "Nội thất & Đồ đạc",
        rule: "Ghép die Bücher + das Regal -> lấy giống theo das Regal. Akkusativ giữ nguyên ein Bücherregal.",
        example: "Das Wohnzimmer hat einen Fernseher und ein Bücherregal.",
        example_vi: "Phòng khách có 1 Tivi và 1 giá sách."
    },
    // --- 11. THỜI GIAN, THỨ, THÁNG & LỊCH TRÌNH (BÀI 5) ---
    {
        word: "Sekunde", article: "die", gender: "die", plural: "die Sekunden",
        indefinite: "eine Sekunde", negation: "keine Sekunde",
        meaning: "giây", category: "Thời gian & Lịch trình",
        rule: "Đơn vị thời gian nhỏ mang giống cái (die), số nhiều thêm -n.",
        example: "Eine Minute hat sechzig Sekunden.",
        example_vi: "Một phút có sáu mươi giây."
    },
    {
        word: "Minute", article: "die", gender: "die", plural: "die Minuten",
        indefinite: "eine Minute", negation: "keine Minute",
        meaning: "phút", category: "Thời gian & Lịch trình",
        rule: "Đơn vị thời gian kết thúc đuôi -e mang giống cái (die), số nhiều thêm -n.",
        example: "Der Bus kommt in fünf Minuten.",
        example_vi: "Xe buýt sẽ đến trong năm phút nữa."
    },
    {
        word: "Stunde", article: "die", gender: "die", plural: "die Stunden",
        indefinite: "eine Stunde", negation: "keine Stunde",
        meaning: "tiếng, giờ đồng hồ (thời lượng)", category: "Thời gian & Lịch trình",
        rule: "Chỉ thời lượng/khoảng thời gian. Số nhiều thêm -n (die Stunden).",
        example: "Heute arbeite ich acht Stunden.",
        example_vi: "Hôm nay tôi làm việc tám tiếng đồng hồ."
    },
    {
        word: "Tag", article: "der", gender: "der", plural: "die Tage",
        indefinite: "ein Tag", negation: "kein Tag",
        meaning: "ngày", category: "Thời gian & Lịch trình",
        rule: "Danh từ giống đực (der Tag), số nhiều thêm -e (die Tage).",
        example: "Ein Tag hat vierundzwanzig Stunden.",
        example_vi: "Một ngày có hai mươi tư tiếng đồng hồ."
    },
    {
        word: "Woche", article: "die", gender: "die", plural: "die Wochen",
        indefinite: "eine Woche", negation: "keine Woche",
        meaning: "tuần", category: "Thời gian & Lịch trình",
        rule: "Danh từ kết thúc đuôi -e mang giống cái (die), số nhiều thêm -n.",
        example: "Eine Woche hat sieben Tage.",
        example_vi: "Một tuần có bảy ngày."
    },
    {
        word: "Wochenende", article: "das", gender: "das", plural: "die Wochenenden",
        indefinite: "ein Wochenende", negation: "kein Wochenende",
        meaning: "cuối tuần", category: "Thời gian & Lịch trình",
        rule: "Ghép die Woche + das Ende -> lấy giống theo das Ende. Đi với am Wochenende.",
        example: "Am Wochenende arbeite ich nicht.",
        example_vi: "Vào cuối tuần tôi không làm việc."
    },
    {
        word: "Monat", article: "der", gender: "der", plural: "die Monate",
        indefinite: "ein Monat", negation: "kein Monat",
        meaning: "tháng", category: "Thời gian & Lịch trình",
        rule: "Danh từ giống đực (der Monat), số nhiều thêm -e (die Monate).",
        example: "Ein Monat hat dreißig oder einunddreißig Tage.",
        example_vi: "Một tháng có ba mươi hoặc ba mươi mốt ngày."
    },
    {
        word: "Jahr", article: "das", gender: "das", plural: "die Jahre",
        indefinite: "ein Jahr", negation: "kein Jahr",
        meaning: "năm", category: "Thời gian & Lịch trình",
        rule: "Danh từ giống trung (das Jahr), số nhiều thêm -e (die Jahre).",
        example: "Ein Jahr hat zwölf Monate.",
        example_vi: "Một năm có mười hai tháng."
    },
    {
        word: "Uhr", article: "die", gender: "die", plural: "die Uhren",
        indefinite: "eine Uhr", negation: "keine Uhr",
        meaning: "đồng hồ / giờ (mốc thời gian)", category: "Thời gian & Lịch trình",
        rule: "Dùng để nói mốc giờ trên đồng hồ (Es ist 8 Uhr) hoặc cái đồng hồ. Số nhiều thêm -en.",
        example: "Es ist acht Uhr.",
        example_vi: "Bây giờ là tám giờ đúng."
    },
    {
        word: "Montag", article: "der", gender: "der", plural: "die Montage",
        indefinite: "ein Montag", negation: "kein Montag",
        meaning: "thứ Hai", category: "Thời gian & Lịch trình",
        rule: "Tất cả các thứ trong tuần đều mang giống đực (der) và đi với am.",
        example: "Am Montag beginnt meine Arbeitswoche.",
        example_vi: "Vào thứ Hai tuần làm việc của tôi bắt đầu."
    },
    {
        word: "Dienstag", article: "der", gender: "der", plural: "die Dienstage",
        indefinite: "ein Dienstag", negation: "kein Dienstag",
        meaning: "thứ Ba", category: "Thời gian & Lịch trình",
        rule: "Thứ trong tuần mang giống đực (der), đi với am Dienstag.",
        example: "Am Dienstag habe ich einen Deutschkurs.",
        example_vi: "Vào thứ Ba tôi có một khóa học tiếng Đức."
    },
    {
        word: "Mittwoch", article: "der", gender: "der", plural: "die Mittwoche",
        indefinite: "ein Mittwoch", negation: "kein Mittwoch",
        meaning: "thứ Tư", category: "Thời gian & Lịch trình",
        rule: "Thứ trong tuần mang giống đực (der), đi với am Mittwoch.",
        example: "Am Mittwoch mache ich um 17 Uhr Sport.",
        example_vi: "Vào thứ Tư tôi tập thể thao lúc 17 giờ."
    },
    {
        word: "Donnerstag", article: "der", gender: "der", plural: "die Donnerstage",
        indefinite: "ein Donnerstag", negation: "kein Donnerstag",
        meaning: "thứ Năm", category: "Thời gian & Lịch trình",
        rule: "Thứ trong tuần mang giống đực (der), đi với am Donnerstag.",
        example: "Am Donnerstag kauft Anna im Supermarkt ein.",
        example_vi: "Vào thứ Năm Anna đi mua sắm ở siêu thị."
    },
    {
        word: "Freitag", article: "der", gender: "der", plural: "die Freitage",
        indefinite: "ein Freitag", negation: "kein Freitag",
        meaning: "thứ Sáu", category: "Thời gian & Lịch trình",
        rule: "Thứ trong tuần mang giống đực (der), đi với am Freitag.",
        example: "Am Freitag um 20 Uhr gehe ich aus.",
        example_vi: "Vào thứ Sáu lúc 20 giờ tôi đi chơi."
    },
    {
        word: "Samstag", article: "der", gender: "der", plural: "die Samstage",
        indefinite: "ein Samstag", negation: "kein Samstag",
        meaning: "thứ Bảy", category: "Thời gian & Lịch trình",
        rule: "Thứ trong tuần mang giống đực (der), đi với am Samstag.",
        example: "Am Samstag treffen wir unsere Freunde.",
        example_vi: "Vào thứ Bảy chúng tôi gặp gỡ bạn bè của mình."
    },
    {
        word: "Sonntag", article: "der", gender: "der", plural: "die Sonntage",
        indefinite: "ein Sonntag", negation: "kein Sonntag",
        meaning: "Chủ nhật", category: "Thời gian & Lịch trình",
        rule: "Thứ trong tuần mang giống đực (der), đi với am Sonntag.",
        example: "Am Sonntag stehe ich um 8 Uhr auf.",
        example_vi: "Vào Chủ nhật tôi thức dậy lúc 8 giờ."
    },
    {
        word: "Morgen", article: "der", gender: "der", plural: "die Morgen",
        indefinite: "ein Morgen", negation: "kein Morgen",
        meaning: "buổi sáng sớm (06:00 – 10:00)", category: "Thời gian & Lịch trình",
        rule: "Buổi trong ngày mang giống đực (der), đi với am Morgen.",
        example: "Am Morgen trinke ich gern eine Tasse Kaffee.",
        example_vi: "Vào buổi sáng tôi thích uống một tách cà phê."
    },
    {
        word: "Vormittag", article: "der", gender: "der", plural: "die Vormittage",
        indefinite: "ein Vormittag", negation: "kein Vormittag",
        meaning: "buổi sáng trước trưa (10:00 – 12:00)", category: "Thời gian & Lịch trình",
        rule: "Buổi trong ngày mang giống đực (der), đi với am Vormittag.",
        example: "Am Vormittag arbeite ich im Büro.",
        example_vi: "Vào buổi sáng trước trưa tôi làm việc ở văn phòng."
    },
    {
        word: "Mittag", article: "der", gender: "der", plural: "die Mittage",
        indefinite: "ein Mittag", negation: "kein Mittag",
        meaning: "buổi trưa (12:00 – 14:00)", category: "Thời gian & Lịch trình",
        rule: "Buổi trong ngày mang giống đực (der), đi với am Mittag.",
        example: "Am Mittag mache ich um 12 Uhr Mittagspause.",
        example_vi: "Vào buổi trưa tôi nghỉ trưa lúc 12 giờ."
    },
    {
        word: "Nachmittag", article: "der", gender: "der", plural: "die Nachmittage",
        indefinite: "ein Nachmittag", negation: "kein Nachmittag",
        meaning: "buổi chiều (14:00 – 18:00)", category: "Thời gian & Lịch trình",
        rule: "Buổi trong ngày mang giống đực (der), đi với am Nachmittag.",
        example: "Am Nachmittag trinken wir Tee und lesen ein Buch.",
        example_vi: "Vào buổi chiều chúng tôi uống trà và đọc một quyển sách."
    },
    {
        word: "Abend", article: "der", gender: "der", plural: "die Abende",
        indefinite: "ein Abend", negation: "kein Abend",
        meaning: "buổi tối (18:00 – 22:00)", category: "Thời gian & Lịch trình",
        rule: "Buổi trong ngày mang giống đực (der), đi với am Abend.",
        example: "Am Abend sehe ich mit meiner Familie fern.",
        example_vi: "Vào buổi tối tôi xem tivi cùng gia đình mình."
    },
    {
        word: "Nacht", article: "die", gender: "die", plural: "die Nächte",
        indefinite: "eine Nacht", negation: "keine Nacht",
        meaning: "ban đêm (22:00 – 06:00)", category: "Thời gian & Lịch trình",
        rule: "Ngoại lệ: mang giống cái (die Nacht) nên bắt buộc đi với in der Nacht (không dùng am Nacht).",
        example: "In der Nacht schlafe ich acht Stunden.",
        example_vi: "Vào ban đêm tôi ngủ tám tiếng đồng hồ."
    },
    {
        word: "Januar", article: "der", gender: "der", plural: "kein Plural (Plural selten)",
        indefinite: "ein Januar", negation: "kein Januar",
        meaning: "tháng Một", category: "Thời gian & Lịch trình",
        rule: "Tất cả 12 tháng đều mang giống đực (der) và đi với giới từ im.",
        example: "Im Januar ist es in Deutschland sehr kalt.",
        example_vi: "Vào tháng Một trời ở Đức rất lạnh."
    },
    {
        word: "Februar", article: "der", gender: "der", plural: "kein Plural (Plural selten)",
        indefinite: "ein Februar", negation: "kein Februar",
        meaning: "tháng Hai", category: "Thời gian & Lịch trình",
        rule: "Tháng trong năm mang giống đực (der), đi với im Februar.",
        example: "Im Februar hat der Monat nur 28 oder 29 Tage.",
        example_vi: "Vào tháng Hai tháng chỉ có 28 hoặc 29 ngày."
    },
    {
        word: "März", article: "der", gender: "der", plural: "kein Plural (Plural selten)",
        indefinite: "ein März", negation: "kein März",
        meaning: "tháng Ba", category: "Thời gian & Lịch trình",
        rule: "Tháng trong năm mang giống đực (der), đi với im März.",
        example: "Im März beginnt der Frühling.",
        example_vi: "Vào tháng Ba mùa xuân bắt đầu."
    },
    {
        word: "April", article: "der", gender: "der", plural: "kein Plural (Plural selten)",
        indefinite: "ein April", negation: "kein April",
        meaning: "tháng Tư", category: "Thời gian & Lịch trình",
        rule: "Tháng trong năm mang giống đực (der), đi với im April.",
        example: "Mein Bruder hat im April Geburtstag.",
        example_vi: "Anh trai tôi có sinh nhật vào tháng Tư."
    },
    {
        word: "Mai", article: "der", gender: "der", plural: "kein Plural (Plural selten)",
        indefinite: "ein Mai", negation: "kein Mai",
        meaning: "tháng Năm", category: "Thời gian & Lịch trình",
        rule: "Tháng trong năm mang giống đực (der), đi với im Mai.",
        example: "Im Mai ist das Wetter in Berlin sehr schön.",
        example_vi: "Vào tháng Năm thời tiết ở Berlin rất đẹp."
    },
    {
        word: "Juni", article: "der", gender: "der", plural: "kein Plural (Plural selten)",
        indefinite: "ein Juni", negation: "kein Juni",
        meaning: "tháng Sáu", category: "Thời gian & Lịch trình",
        rule: "Tháng trong năm mang giống đực (der), đi với im Juni.",
        example: "Im Juni fahren wir nach Italien.",
        example_vi: "Vào tháng Sáu chúng tôi đi sang Ý."
    },
    {
        word: "Juli", article: "der", gender: "der", plural: "kein Plural (Plural selten)",
        indefinite: "ein Juli", negation: "kein Juli",
        meaning: "tháng Bảy", category: "Thời gian & Lịch trình",
        rule: "Tháng trong năm mang giống đực (der), đi với im Juli.",
        example: "Im Juli haben die Studenten Sommerferien.",
        example_vi: "Vào tháng Bảy các sinh viên có kỳ nghỉ hè."
    },
    {
        word: "August", article: "der", gender: "der", plural: "kein Plural (Plural selten)",
        indefinite: "ein August", negation: "kein August",
        meaning: "tháng Tám", category: "Thời gian & Lịch trình",
        rule: "Tháng trong năm mang giống đực (der), đi với im August.",
        example: "Im August ist es in Vietnam oft heiß.",
        example_vi: "Vào tháng Tám trời ở Việt Nam thường nóng."
    },
    {
        word: "September", article: "der", gender: "der", plural: "kein Plural (Plural selten)",
        indefinite: "ein September", negation: "kein September",
        meaning: "tháng Chín", category: "Thời gian & Lịch trình",
        rule: "Tháng trong năm mang giống đực (der), đi với im September.",
        example: "Im September beginnt mein Studium.",
        example_vi: "Vào tháng Chín việc học đại học của tôi bắt đầu."
    },
    {
        word: "Oktober", article: "der", gender: "der", plural: "kein Plural (Plural selten)",
        indefinite: "ein Oktober", negation: "kein Oktober",
        meaning: "tháng Mười", category: "Thời gian & Lịch trình",
        rule: "Tháng trong năm mang giống đực (der), đi với im Oktober.",
        example: "Im Oktober ist der Herbst rất đẹp.",
        example_vi: "Vào tháng Mười mùa thu rất đẹp."
    },
    {
        word: "November", article: "der", gender: "der", plural: "kein Plural (Plural selten)",
        indefinite: "ein November", negation: "kein November",
        meaning: "tháng Mười Một", category: "Thời gian & Lịch trình",
        rule: "Tháng trong năm mang giống đực (der), đi với im November.",
        example: "Im November arbeite ich viel.",
        example_vi: "Vào tháng Mười Một tôi làm việc nhiều."
    },
    {
        word: "Dezember", article: "der", gender: "der", plural: "kein Plural (Plural selten)",
        indefinite: "ein Dezember", negation: "kein Dezember",
        meaning: "tháng Mười Hai", category: "Thời gian & Lịch trình",
        rule: "Tháng trong năm mang giống đực (der), đi với im Dezember.",
        example: "Im Dezember ist Weihnachten.",
        example_vi: "Vào tháng Mười Hai là lễ Giáng sinh."
    },
    {
        word: "Termin", article: "der", gender: "der", plural: "die Termine",
        indefinite: "ein Termin", negation: "kein Termin", akkusativ: "den / einen / keinen Termin",
        meaning: "cuộc hẹn, lịch hẹn", category: "Thời gian & Lịch trình",
        rule: "Danh từ giống đực (der Termin), số nhiều thêm -e. Sau haben đổi sang Akkusativ: einen Termin.",
        example: "Ich habe einen Termin um zehn Uhr.",
        example_vi: "Tôi có một cuộc hẹn vào lúc mười giờ."
    },
    {
        word: "Mittagspause", article: "die", gender: "die", plural: "die Mittagspausen",
        indefinite: "eine Mittagspause", negation: "keine Mittagspause",
        meaning: "giờ nghỉ trưa", category: "Thời gian & Lịch trình",
        rule: "Ghép der Mittag + die Pause -> mang giống cái (die). Đi với cụm Mittagspause machen.",
        example: "Um zwölf Uhr mache ich Mittagspause.",
        example_vi: "Vào lúc mười hai giờ tôi nghỉ trưa."
    },
    {
        word: "Panne", article: "die", gender: "die", plural: "die Pannen",
        indefinite: "eine Panne", negation: "keine Panne",
        meaning: "sự cố hỏng xe dọc đường", category: "Thời gian & Lịch trình",
        rule: "Danh từ giống cái (die Panne). Cụm cố định: eine Panne haben (gặp sự cố).",
        example: "Wir hatten gestern eine Panne.",
        example_vi: "Hôm qua chúng tôi đã gặp một sự cố hỏng xe."
    },
    {
        word: "Zeit", article: "die", gender: "die", plural: "die Zeiten",
        indefinite: "eine Zeit", negation: "keine Zeit",
        meaning: "thời gian", category: "Thời gian & Lịch trình",
        rule: "Danh từ giống cái (die Zeit). Thường dùng: keine Zeit haben (không có thời gian).",
        example: "Gestern hatte ich keine Zeit.",
        example_vi: "Hôm qua tôi đã không có thời gian."
    },
    {
        word: "Bus", article: "der", gender: "der", plural: "die Busse",
        indefinite: "ein Bus", negation: "kein Bus",
        meaning: "xe buýt", category: "Phương tiện Giao thông & Địa điểm Thành phố (Bài 6)",
        rule: "Danh từ giống đực (der Bus), số nhiều die Busse. Đi bằng xe buýt dùng mit dem Bus.",
        example: "Mein Bruder fährt jeden Tag mit dem Bus zur Arbeit.",
        example_vi: "Anh trai tôi đi làm mỗi ngày bằng xe buýt."
    },
    {
        word: "Zug", article: "der", gender: "der", plural: "die Züge",
        indefinite: "ein Zug", negation: "kein Zug",
        meaning: "tàu hỏa", category: "Phương tiện Giao thông & Địa điểm Thành phố (Bài 6)",
        rule: "Danh từ giống đực (der Zug), số nhiều biến âm u -> ü (die Züge). Đi bằng tàu hỏa dùng mit dem Zug.",
        example: "Der Zug fährt um acht Uhr am Bahnhof ab.",
        example_vi: "Chuyến tàu khởi hành lúc 8 giờ tại nhà ga."
    },
    {
        word: "Wagen", article: "der", gender: "der", plural: "die Wagen",
        indefinite: "ein Wagen", negation: "kein Wagen",
        meaning: "xe hơi, ô tô cá nhân", category: "Phương tiện Giao thông & Địa điểm Thành phố (Bài 6)",
        rule: "Danh từ giống đực (der Wagen). Đi bằng xe hơi dùng mit seinem Wagen.",
        example: "Herr Müller fährt mit seinem Wagen ins Büro.",
        example_vi: "Ông Müller lái chiếc xe hơi của ông ấy đến văn phòng."
    },
    {
        word: "U-Bahn", article: "die", gender: "die", plural: "die U-Bahnen",
        indefinite: "eine U-Bahn", negation: "keine U-Bahn",
        meaning: "tàu điện ngầm", category: "Phương tiện Giao thông & Địa điểm Thành phố (Bài 6)",
        rule: "Danh từ giống cái (die U-Bahn). Đi bằng tàu điện ngầm dùng mit der U-Bahn.",
        example: "In Berlin fahren wir immer mit der U-Bahn.",
        example_vi: "Ở Berlin chúng tôi luôn đi bằng tàu điện ngầm."
    },
    {
        word: "S-Bahn", article: "die", gender: "die", plural: "die S-Bahnen",
        indefinite: "eine S-Bahn", negation: "keine S-Bahn",
        meaning: "tàu điện nhanh đô thị", category: "Phương tiện Giao thông & Địa điểm Thành phố (Bài 6)",
        rule: "Danh từ giống cái (die S-Bahn). Đi bằng tàu điện đô thị dùng mit der S-Bahn.",
        example: "Vom Flughafen fährt der Tourist mit der S-Bahn ins Stadtzentrum.",
        example_vi: "Từ sân bay vị khách du lịch đi bằng tàu điện đô thị vào trung tâm thành phố."
    },
    {
        word: "Straßenbahn", article: "die", gender: "die", plural: "die Straßenbahnen",
        indefinite: "eine Straßenbahn", negation: "keine Straßenbahn",
        meaning: "tàu điện mặt đất", category: "Phương tiện Giao thông & Địa điểm Thành phố (Bài 6)",
        rule: "Danh từ giống cái (die Straßenbahn). Đi bằng tàu điện mặt đất dùng mit der Straßenbahn.",
        example: "Am Wochenende fahren unsere Großeltern mit der Straßenbahn zum Markt.",
        example_vi: "Vào cuối tuần ông bà của chúng tôi đi bằng tàu điện mặt đất ra chợ."
    },
    {
        word: "Fähre", article: "die", gender: "die", plural: "die Fähren",
        indefinite: "eine Fähre", negation: "keine Fähre",
        meaning: "phà", category: "Phương tiện Giao thông & Địa điểm Thành phố (Bài 6)",
        rule: "Danh từ giống cái (die Fähre). Đi bằng phà dùng mit der Fähre.",
        example: "Wir fahren mit der Fähre auf die Insel.",
        example_vi: "Chúng tôi đi bằng phà ra đảo."
    },
    {
        word: "Auto", article: "das", gender: "das", plural: "die Autos",
        indefinite: "ein Auto", negation: "kein Auto",
        meaning: "ô tô, xe hơi", category: "Phương tiện Giao thông & Địa điểm Thành phố (Bài 6)",
        rule: "Danh từ giống trung (das Auto). Đi bằng ô tô dùng mit dem Auto.",
        example: "Am Sonntag fahren unsere Nachbarn mit dem Auto ans Meer.",
        example_vi: "Vào Chủ nhật những người hàng xóm của chúng tôi đi bằng ô tô ra biển."
    },
    {
        word: "Fahrrad", article: "das", gender: "das", plural: "die Fahrräder",
        indefinite: "ein Fahrrad", negation: "kein Fahrrad",
        meaning: "xe đạp", category: "Phương tiện Giao thông & Địa điểm Thành phố (Bài 6)",
        rule: "Danh từ giống trung (das Fahrrad), số nhiều die Fahrräder. Đi bằng xe đạp dùng mit dem Fahrrad.",
        example: "Bei schönem Wetter fährt sie mit dem Fahrrad zur Schule.",
        example_vi: "Khi thời tiết đẹp cô ấy đi xe đạp tới trường."
    },
    {
        word: "Motorrad", article: "das", gender: "das", plural: "die Motorräder",
        indefinite: "ein Motorrad", negation: "kein Motorrad",
        meaning: "xe mô tô", category: "Phương tiện Giao thông & Địa điểm Thành phố (Bài 6)",
        rule: "Danh từ giống trung (das Motorrad). Đi bằng xe máy/mô tô dùng mit dem Motorrad.",
        example: "In Vietnam fahren viele Menschen mit dem Motorrad zur Arbeit.",
        example_vi: "Ở Việt Nam nhiều người đi làm bằng xe mô tô."
    },
    {
        word: "Taxi", article: "das", gender: "das", plural: "die Taxis",
        indefinite: "ein Taxi", negation: "kein Taxi",
        meaning: "xe taxi", category: "Phương tiện Giao thông & Địa điểm Thành phố (Bài 6)",
        rule: "Danh từ giống trung (das Taxi). Đi bằng taxi dùng mit dem Taxi.",
        example: "Wir fahren mit dem Taxi nach Hause.",
        example_vi: "Chúng tôi đi bằng taxi về nhà."
    },
    {
        word: "Flugzeug", article: "das", gender: "das", plural: "die Flugzeuge",
        indefinite: "ein Flugzeug", negation: "kein Flugzeug",
        meaning: "máy bay", category: "Phương tiện Giao thông & Địa điểm Thành phố (Bài 6)",
        rule: "Danh từ giống trung (das Flugzeug). Bay bằng máy bay dùng mit dem Flugzeug fliegen.",
        example: "Im August fliegen wir mit dem Flugzeug nach Deutschland.",
        example_vi: "Vào tháng Tám chúng tôi bay bằng máy bay sang Đức."
    },
    {
        word: "Schiff", article: "das", gender: "das", plural: "die Schiffe",
        indefinite: "ein Schiff", negation: "kein Schiff",
        meaning: "tàu thủy lớn", category: "Phương tiện Giao thông & Địa điểm Thành phố (Bài 6)",
        rule: "Danh từ giống trung (das Schiff). Đi bằng tàu thủy dùng mit dem Schiff fahren.",
        example: "Die Touristen machen eine Reise mit dem Schiff.",
        example_vi: "Những du khách thực hiện một chuyến du hành bằng tàu thủy."
    },
    {
        word: "Fuß", article: "der", gender: "der", plural: "die Füße",
        indefinite: "ein Fuß", negation: "kein Fuß",
        meaning: "bàn chân (đi bộ)", category: "Phương tiện Giao thông & Địa điểm Thành phố (Bài 6)",
        rule: "Ngoại lệ đi bộ trong tiếng Đức dùng cụm cố định zu Fuß gehen.",
        example: "Die Schule ist gleich neben meinem Haus, deshalb gehe ich immer zu Fuß.",
        example_vi: "Ngôi trường ở ngay cạnh nhà tôi, vì vậy tôi luôn đi bộ."
    },
    {
        word: "Bahnhof", article: "der", gender: "der", plural: "die Bahnhöfe",
        indefinite: "ein Bahnhof", negation: "kein Bahnhof",
        meaning: "nhà ga xe lửa", category: "Phương tiện Giao thông & Địa điểm Thành phố (Bài 6)",
        rule: "Danh từ giống đực (der Bahnhof). Đến nhà ga dùng zum Bahnhof, tại nhà ga dùng am Bahnhof.",
        example: "Wie komme ich vom Hauptbahnhof zum Stadtmuseum?",
        example_vi: "Tôi đi từ nhà ga trung tâm đến bảo tàng thành phố bằng cách nào?"
    },
    {
        word: "Flughafen", article: "der", gender: "der", plural: "die Flughäfen",
        indefinite: "ein Flughafen", negation: "kein Flughafen",
        meaning: "sân bay", category: "Phương tiện Giao thông & Địa điểm Thành phố (Bài 6)",
        rule: "Danh từ giống đực (der Flughafen). Đến sân bay dùng zum Flughafen, từ sân bay về dùng vom Flughafen.",
        example: "Wann kommt deine Schwester heute Abend vom Flughafen zurück?",
        example_vi: "Tối nay khi nào chị gái của bạn từ sân bay trở về?"
    },
    {
        word: "Haltestelle", article: "die", gender: "die", plural: "die Haltestellen",
        indefinite: "eine Haltestelle", negation: "keine Haltestelle",
        meaning: "trạm dừng (xe buýt/tàu)", category: "Phương tiện Giao thông & Địa điểm Thành phố (Bài 6)",
        rule: "Danh từ giống cái (die Haltestelle). Tại trạm dừng dùng an der Haltestelle.",
        example: "Wann kommt der Bus an der Haltestelle an?",
        example_vi: "Khi nào xe buýt đến trạm dừng?"
    },
    {
        word: "Parkplatz", article: "der", gender: "der", plural: "die Parkplätze",
        indefinite: "ein Parkplatz", negation: "kein Parkplatz",
        meaning: "bãi đỗ xe", category: "Phương tiện Giao thông & Địa điểm Thành phố (Bài 6)",
        rule: "Danh từ giống đực (der Parkplatz). Phía sau bệnh viện dùng hinter dem Krankenhaus.",
        example: "Der große Parkplatz liegt direkt hinter dem Krankenhaus.",
        example_vi: "Bãi đỗ xe lớn nằm ngay phía sau bệnh viện."
    },
    {
        word: "Markt", article: "der", gender: "der", plural: "die Märkte",
        indefinite: "ein Markt", negation: "kein Markt",
        meaning: "khu chợ", category: "Phương tiện Giao thông & Địa điểm Thành phố (Bài 6)",
        rule: "Danh từ giống đực (der Markt). Ra chợ dùng zum Markt hoặc auf dem Markt.",
        example: "Meine Großeltern fahren gern mit der Straßenbahn zum Markt.",
        example_vi: "Ông bà tôi thích đi bằng tàu điện mặt đất ra chợ."
    },
    {
        word: "Park", article: "der", gender: "der", plural: "die Parks",
        indefinite: "ein Park", negation: "kein Park",
        meaning: "công viên", category: "Phương tiện Giao thông & Địa điểm Thành phố (Bài 6)",
        rule: "Danh từ giống đực (der Park). Ở trong công viên dùng im Park.",
        example: "Am Sonntag spielen die Kinder im Park mit ihren Freunden.",
        example_vi: "Vào Chủ nhật bọn trẻ chơi ở trong công viên với những người bạn của chúng."
    },
    {
        word: "Bank", article: "die", gender: "die", plural: "die Banken",
        indefinite: "eine Bank", negation: "keine Bank",
        meaning: "ngân hàng", category: "Phương tiện Giao thông & Địa điểm Thành phố (Bài 6)",
        rule: "Danh từ giống cái (die Bank). Đến ngân hàng dùng zur Bank, làm việc ở ngân hàng dùng bei einer Bank.",
        example: "Frau Bui arbeitet bei einer Bank in Berlin.",
        example_vi: "Bà Bùi làm việc tại một ngân hàng ở Berlin."
    },
    {
        word: "Post", article: "die", gender: "die", plural: "kein Plural (die Postämter = các bưu điện)",
        indefinite: "eine Post", negation: "keine Post",
        meaning: "bưu điện", category: "Phương tiện Giao thông & Địa điểm Thành phố (Bài 6)",
        rule: "Danh từ giống cái (die Post). Không dùng số nhiều (hoặc dùng die Postämter = các bưu điện). Đến bưu điện dùng zur Post, bên cạnh bưu điện dùng neben der Post.",
        example: "Wie komme ich zum Bahnhof und zur Post?",
        example_vi: "Tôi đi đến nhà ga và bưu điện bằng cách nào?"
    },
    {
        word: "Bibliothek", article: "die", gender: "die", plural: "die Bibliotheken",
        indefinite: "eine Bibliothek", negation: "keine Bibliothek",
        meaning: "thư viện", category: "Phương tiện Giao thông & Địa điểm Thành phố (Bài 6)",
        rule: "Danh từ giống cái (die Bibliothek). Đi bộ đến thư viện dùng zu Fuß zur Bibliothek.",
        example: "Morgen gehen wir zu Fuß zur Bibliothek.",
        example_vi: "Ngày mai chúng tôi đi bộ đến thư viện."
    },
    {
        word: "Buchhandlung", article: "die", gender: "die", plural: "die Buchhandlungen",
        indefinite: "eine Buchhandlung", negation: "keine Buchhandlung",
        meaning: "hiệu sách", category: "Phương tiện Giao thông & Địa điểm Thành phố (Bài 6)",
        rule: "Danh từ giống cái (die Buchhandlung). Giữa hiệu sách và rạp phim dùng zwischen der Buchhandlung und dem Kino.",
        example: "Das Café liegt direkt zwischen der Buchhandlung und dem Kino.",
        example_vi: "Quán cà phê nằm ngay giữa hiệu sách và rạp chiếu phim."
    },
    {
        word: "Apotheke", article: "die", gender: "die", plural: "die Apotheken",
        indefinite: "eine Apotheke", negation: "keine Apotheke",
        meaning: "hiệu thuốc tây", category: "Phương tiện Giao thông & Địa điểm Thành phố (Bài 6)",
        rule: "Danh từ giống cái (die Apotheke). Đối diện nhà ga dùng gegenüber vom Bahnhof.",
        example: "Die Apotheke liegt direkt gegenüber vom Bahnhof.",
        example_vi: "Hiệu thuốc nằm ngay đối diện nhà ga."
    },
    {
        word: "Kirche", article: "die", gender: "die", plural: "die Kirchen",
        indefinite: "eine Kirche", negation: "keine Kirche",
        meaning: "nhà thờ", category: "Phương tiện Giao thông & Địa điểm Thành phố (Bài 6)",
        rule: "Danh từ giống cái (die Kirche). Bên cạnh nhà thờ cổ dùng neben einer alten Kirche.",
        example: "Das Museum liegt direkt vor dem Park und neben einer alten Kirche.",
        example_vi: "Bảo tàng nằm ngay phía trước công viên và bên cạnh một nhà thờ cổ."
    },
    {
        word: "Krankenhaus", article: "das", gender: "das", plural: "die Krankenhäuser",
        indefinite: "ein Krankenhaus", negation: "kein Krankenhaus",
        meaning: "bệnh viện", category: "Phương tiện Giao thông & Địa điểm Thành phố (Bài 6)",
        rule: "Danh từ giống trung (das Krankenhaus). Phía sau bệnh viện dùng hinter dem Krankenhaus.",
        example: "Der Parkplatz liegt direkt hinter dem Krankenhaus.",
        example_vi: "Bãi đỗ xe nằm ngay phía sau bệnh viện."
    },
    {
        word: "Hotel", article: "das", gender: "das", plural: "die Hotels",
        indefinite: "ein Hotel", negation: "kein Hotel",
        meaning: "khách sạn", category: "Phương tiện Giao thông & Địa điểm Thành phố (Bài 6)",
        rule: "Danh từ giống trung (das Hotel). Phía trước khách sạn dùng vor dem Hotel.",
        example: "Das Taxi wartet vor dem Hotel auf die Gäste.",
        example_vi: "Chiếc taxi đang đợi khách phía trước khách sạn."
    },
    {
        word: "Café", article: "das", gender: "das", plural: "die Cafés",
        indefinite: "ein Café", negation: "kein Café",
        meaning: "quán cà phê", category: "Phương tiện Giao thông & Địa điểm Thành phố (Bài 6)",
        rule: "Danh từ giống trung (das Café). Trong quán cà phê dùng im Café.",
        example: "Die Studenten sitzen im Café vor der Universität.",
        example_vi: "Các sinh viên đang ngồi trong quán cà phê phía trước trường đại học."
    },
    {
        word: "Kino", article: "das", gender: "das", plural: "die Kinos",
        indefinite: "ein Kino", negation: "kein Kino",
        meaning: "rạp chiếu phim", category: "Phương tiện Giao thông & Địa điểm Thành phố (Bài 6)",
        rule: "Danh từ giống trung (das Kino). Giữa hiệu sách và rạp phim dùng zwischen der Buchhandlung und dem Kino.",
        example: "Am Samstag gehen wir mit unseren Freunden ins Kino.",
        example_vi: "Vào thứ Bảy chúng tôi đi xem phim cùng với những người bạn của chúng tôi."
    },
    {
        word: "Museum", article: "das", gender: "das", plural: "die Museen",
        indefinite: "ein Museum", negation: "kein Museum",
        meaning: "bảo tàng", category: "Phương tiện Giao thông & Địa điểm Thành phố (Bài 6)",
        rule: "Danh từ giống trung (das Museum). Đến bảo tàng thành phố dùng zum Stadtmuseum.",
        example: "Wie komme ich vom Hauptbahnhof zum Stadtmuseum?",
        example_vi: "Tôi đi từ nhà ga trung tâm đến bảo tàng thành phố bằng cách nào?"
    },
    {
        word: "Stadtzentrum", article: "das", gender: "das", plural: "die Stadtzentren",
        indefinite: "ein Stadtzentrum", negation: "kein Stadtzentrum",
        meaning: "trung tâm thành phố", category: "Phương tiện Giao thông & Địa điểm Thành phố (Bài 6)",
        rule: "Danh từ giống trung (das Stadtzentrum). Vào trung tâm thành phố dùng ins Stadtzentrum.",
        example: "Vom Flughafen fährt der Tourist mit der S-Bahn ins Stadtzentrum.",
        example_vi: "Từ sân bay vị khách du lịch đi bằng tàu điện đô thị vào trung tâm thành phố."
    },
    {
        word: "Aufzug", article: "der", gender: "der", plural: "die Aufzüge",
        indefinite: "ein Aufzug", negation: "kein Aufzug",
        meaning: "thang máy", category: "Tòa nhà, Văn phòng & Đồ vật Bàn làm việc (Bài 6)",
        rule: "Danh từ giống đực (der Aufzug). Bên cạnh thang máy dùng neben dem Aufzug.",
        example: "Unser Büro liegt im zweiten Stock neben dem Aufzug.",
        example_vi: "Văn phòng của chúng tôi nằm ở tầng hai bên cạnh thang máy."
    },
    {
        word: "Eingang", article: "der", gender: "der", plural: "die Eingänge",
        indefinite: "ein Eingang", negation: "kein Eingang",
        meaning: "lối vào, cổng vào", category: "Tòa nhà, Văn phòng & Đồ vật Bàn làm việc (Bài 6)",
        rule: "Danh từ giống đực (der Eingang). Bên cạnh lối vào dùng neben dem Eingang.",
        example: "Die Rezeption befindet sich im Erdgeschoss neben dem Eingang.",
        example_vi: "Quầy lễ tân nằm ở tầng trệt bên cạnh lối vào."
    },
    {
        word: "Schreibtisch", article: "der", gender: "der", plural: "die Schreibtische",
        indefinite: "ein Schreibtisch", negation: "kein Schreibtisch",
        meaning: "bàn làm việc", category: "Tòa nhà, Văn phòng & Đồ vật Bàn làm việc (Bài 6)",
        rule: "Danh từ giống đực (der Schreibtisch). Trên bàn làm việc dùng auf dem Schreibtisch.",
        example: "Der Drucker steht auf dem Schreibtisch neben dem Computer.",
        example_vi: "Chiếc máy in nằm trên bàn làm việc bên cạnh máy tính."
    },
    {
        word: "Drucker", article: "der", gender: "der", plural: "die Drucker",
        indefinite: "ein Drucker", negation: "kein Drucker",
        meaning: "máy in", category: "Tòa nhà, Văn phòng & Đồ vật Bàn làm việc (Bài 6)",
        rule: "Danh từ giống đực (der Drucker). Đặt trên mặt bàn làm việc dùng auf dem Schreibtisch.",
        example: "Der schwere Drucker steht auf dem Schreibtisch.",
        example_vi: "Chiếc máy in nặng đặt ở trên mặt bàn làm việc."
    },
    {
        word: "Kalender", article: "der", gender: "der", plural: "die Kalender",
        indefinite: "ein Kalender", negation: "kein Kalender",
        meaning: "cuốn lịch", category: "Tòa nhà, Văn phòng & Đồ vật Bàn làm việc (Bài 6)",
        rule: "Danh từ giống đực (der Kalender). Treo trên tường dùng an der Wand.",
        example: "Der Kalender hängt an der Wand über dem Schreibtisch.",
        example_vi: "Cuốn lịch treo trên tường phía trên bàn làm việc."
    },
    {
        word: "Konferenzraum", article: "der", gender: "der", plural: "die Konferenzräume",
        indefinite: "ein Konferenzraum", negation: "kein Konferenzraum",
        meaning: "phòng họp, phòng hội nghị", category: "Tòa nhà, Văn phòng & Đồ vật Bàn làm việc (Bài 6)",
        rule: "Danh từ giống đực (der Konferenzraum). Ở trong phòng họp dùng im Konferenzraum.",
        example: "Die Mitarbeiter sitzen im Konferenzraum.",
        example_vi: "Các nhân viên đang ngồi ở trong phòng họp."
    },
    {
        word: "Treppe", article: "die", gender: "die", plural: "die Treppen",
        indefinite: "eine Treppe", negation: "keine Treppe",
        meaning: "cầu thang bộ", category: "Tòa nhà, Văn phòng & Đồ vật Bàn làm việc (Bài 6)",
        rule: "Danh từ giống cái (die Treppe). Đi bằng cầu thang bộ dùng über die Treppe.",
        example: "Sie müssen über die Treppe in den dritten Stock gehen.",
        example_vi: "Ngài phải đi bằng cầu thang bộ lên tầng ba."
    },
    {
        word: "Rezeption", article: "die", gender: "die", plural: "die Rezeptionen",
        indefinite: "eine Rezeption", negation: "keine Rezeption",
        meaning: "quầy lễ tân, quầy tiếp tân", category: "Tòa nhà, Văn phòng & Đồ vật Bàn làm việc (Bài 6)",
        rule: "Danh từ giống cái (die Rezeption). Ở quầy lễ tân dùng an der Rezeption.",
        example: "Die Rezeption befindet sich im Erdgeschoss neben dem Eingang.",
        example_vi: "Quầy lễ tân nằm ở tầng trệt bên cạnh lối vào."
    },
    {
        word: "Kantine", article: "die", gender: "die", plural: "die Kantinen",
        indefinite: "eine Kantine", negation: "keine Kantine",
        meaning: "nhà ăn, căng tin cơ quan", category: "Tòa nhà, Văn phòng & Đồ vật Bàn làm việc (Bài 6)",
        rule: "Danh từ giống cái (die Kantine). Trong nhà ăn ở tầng trệt dùng in der Kantine im Erdgeschoss.",
        example: "Die Kantine befindet sich im Erdgeschoss.",
        example_vi: "Nhà ăn nằm ở tầng trệt."
    },
    {
        word: "Erdgeschoss", article: "das", gender: "das", plural: "die Erdgeschosse",
        indefinite: "ein Erdgeschoss", negation: "kein Erdgeschoss",
        meaning: "tầng trệt", category: "Tòa nhà, Văn phòng & Đồ vật Bàn làm việc (Bài 6)",
        rule: "Danh từ giống trung (das Erdgeschoss). Ở tầng trệt luôn dùng im Erdgeschoss.",
        example: "Die Kantine befindet sich im Erdgeschoss und der Konferenzraum ist im siebten Stock.",
        example_vi: "Nhà ăn nằm ở tầng trệt và phòng họp ở tầng bảy."
    },
    {
        word: "Büro", article: "das", gender: "das", plural: "die Büros",
        indefinite: "ein Büro", negation: "kein Büro",
        meaning: "văn phòng làm việc", category: "Tòa nhà, Văn phòng & Đồ vật Bàn làm việc (Bài 6)",
        rule: "Danh từ giống trung (das Büro). Ở văn phòng dùng im Büro.",
        example: "Das Büro von Frau Schneider liegt im dritten Stock neben dem Aufzug.",
        example_vi: "Văn phòng của bà Schneider nằm ở tầng ba bên cạnh thang máy."
    },
    {
        word: "Programmierer", article: "der", gender: "der", plural: "die Programmierer",
        indefinite: "ein Programmierer", negation: "kein Programmierer",
        meaning: "nam lập trình viên", category: "Danh từ Nghề nghiệp Nam & Nữ (Berufe - Bài 7)",
        rule: "Danh từ giống đực (der Programmierer). Số nhiều giữ nguyên die Programmierer.",
        example: "Paula Rausch arbeitet mit einem Programmierer im Büro zusammen.",
        example_vi: "Paula Rausch làm việc cùng một nam lập trình viên ở văn phòng."
    },
    {
        word: "Programmiererin", article: "die", gender: "die", plural: "die Programmiererinnen",
        indefinite: "eine Programmiererin", negation: "keine Programmiererin",
        meaning: "nữ lập trình viên", category: "Danh từ Nghề nghiệp Nam & Nữ (Berufe - Bài 7)",
        rule: "Danh từ giống cái kết thúc bằng -in. Số nhiều gấp đôi -nn thành die Programmiererinnen.",
        example: "Paula Rausch ist 35 Jahre alt und arbeitet als Programmiererin.",
        example_vi: "Paula Rausch 35 tuổi và làm nghề nữ lập trình viên."
    },
    {
        word: "Taxifahrer", article: "der", gender: "der", plural: "die Taxifahrer",
        indefinite: "ein Taxifahrer", negation: "kein Taxifahrer",
        meaning: "nam tài xế taxi", category: "Danh từ Nghề nghiệp Nam & Nữ (Berufe - Bài 7)",
        rule: "Danh từ giống đực (der Taxifahrer). Nghề nghiệp nói sein + Taxifahrer hoặc arbeiten als Taxifahrer.",
        example: "Mein Onkel arbeitet seit fünf Jahren als Taxifahrer in Hamburg.",
        example_vi: "Chú tôi làm nghề tài xế taxi ở Hamburg từ 5 năm nay."
    },
    {
        word: "Taxifahrerin", article: "die", gender: "die", plural: "die Taxifahrerinnen",
        indefinite: "eine Taxifahrerin", negation: "keine Taxifahrerin",
        meaning: "nữ tài xế taxi", category: "Danh từ Nghề nghiệp Nam & Nữ (Berufe - Bài 7)",
        rule: "Danh từ giống cái. Số nhiều thêm -nen: die Taxifahrerinnen.",
        example: "Frau Becker ist eine erfahrene Taxifahrerin in Berlin.",
        example_vi: "Bà Becker là một nữ tài xế taxi giàu kinh nghiệm ở Berlin."
    },
    {
        word: "Krankenpfleger", article: "der", gender: "der", plural: "die Krankenpfleger",
        indefinite: "ein Krankenpfleger", negation: "kein Krankenpfleger",
        meaning: "nam điều dưỡng / y tá", category: "Danh từ Nghề nghiệp Nam & Nữ (Berufe - Bài 7)",
        rule: "Danh từ giống đực chỉ nam y tá, chăm sóc bệnh nhân trong bệnh viện.",
        example: "Der Krankenpfleger hilft dem Arzt jeden Tag im Krankenhaus.",
        example_vi: "Người nam điều dưỡng giúp đỡ bác sĩ mỗi ngày ở bệnh viện."
    },
    {
        word: "Krankenpflegerin", article: "die", gender: "die", plural: "die Krankenpflegerinnen",
        indefinite: "eine Krankenpflegerin", negation: "keine Krankenpflegerin",
        meaning: "nữ điều dưỡng / y tá", category: "Danh từ Nghề nghiệp Nam & Nữ (Berufe - Bài 7)",
        rule: "Danh từ giống cái chỉ nữ y tá (hoặc die Krankenschwester).",
        example: "Meine Tante arbeitet als Krankenpflegerin auf der Station.",
        example_vi: "Dì tôi làm nghề nữ điều dưỡng ở khoa điều trị."
    },
    {
        word: "Florist", article: "der", gender: "der", plural: "die Floristen",
        indefinite: "ein Florist", negation: "kein Florist",
        meaning: "nam nhân viên bán hoa / cắm hoa", category: "Danh từ Nghề nghiệp Nam & Nữ (Berufe - Bài 7)",
        rule: "Danh từ giống đực thuộc nhóm N-Deklination: số nhiều die Floristen.",
        example: "Der Florist bindet wunderschöne Blumen für die Hochzeit.",
        example_vi: "Người nam thợ hoa bó những bông hoa tuyệt đẹp cho đám cưới."
    },
    {
        word: "Floristin", article: "die", gender: "die", plural: "die Floristinnen",
        indefinite: "eine Floristin", negation: "keine Floristin",
        meaning: "nữ nhân viên bán hoa", category: "Danh từ Nghề nghiệp Nam & Nữ (Berufe - Bài 7)",
        rule: "Danh từ giống cái (die Floristin). Nơi làm việc im Blumengeschäft.",
        example: "Die Floristin verkauft schöne Blumen im Blumengeschäft.",
        example_vi: "Người nữ bán hoa bán những bông hoa đẹp ở trong cửa hàng hoa."
    },
    {
        word: "Verkäufer", article: "der", gender: "der", plural: "die Verkäufer",
        indefinite: "ein Verkäufer", negation: "kein Verkäufer",
        meaning: "nam nhân viên bán hàng", category: "Danh từ Nghề nghiệp Nam & Nữ (Berufe - Bài 7)",
        rule: "Danh từ giống đực. Bán hàng trong siêu thị hoặc cửa hàng.",
        example: "Der Verkäufer berät die Kunden freundlich im Supermarkt.",
        example_vi: "Nam nhân viên bán hàng tư vấn khách hàng thân thiện ở siêu thị."
    },
    {
        word: "Verkäuferin", article: "die", gender: "die", plural: "die Verkäuferinnen",
        indefinite: "eine Verkäuferin", negation: "keine Verkäuferin",
        meaning: "nữ nhân viên bán hàng", category: "Danh từ Nghề nghiệp Nam & Nữ (Berufe - Bài 7)",
        rule: "Danh từ giống cái (die Verkäuferin). Số nhiều die Verkäuferinnen.",
        example: "Die Verkäuferin verkauft moderne Schuhe im Schuhgeschäft.",
        example_vi: "Nữ nhân viên bán hàng bán những đôi giày hiện đại ở trong cửa hàng giày."
    },
    {
        word: "Mechatroniker", article: "der", gender: "der", plural: "die Mechatroniker",
        indefinite: "ein Mechatroniker", negation: "kein Mechatroniker",
        meaning: "nam thợ cơ khí ô tô", category: "Danh từ Nghề nghiệp Nam & Nữ (Berufe - Bài 7)",
        rule: "Thợ cơ khí điện tử ô tô (KFZ-Mechatroniker), làm việc in einer Werkstatt.",
        example: "Der Mechatroniker repariert das Auto in einer Werkstatt.",
        example_vi: "Người thợ cơ khí sửa chiếc ô tô ở trong một xưởng sửa chữa."
    },
    {
        word: "Mechatronikerin", article: "die", gender: "die", plural: "die Mechatronikerinnen",
        indefinite: "eine Mechatronikerin", negation: "keine Mechatronikerin",
        meaning: "nữ thợ cơ khí ô tô", category: "Danh từ Nghề nghiệp Nam & Nữ (Berufe - Bài 7)",
        rule: "Nữ thợ cơ khí ô tô (KFZ-Mechatronikerin).",
        example: "Sie lernt fleißig und möchte Mechatronikerin werden.",
        example_vi: "Cô ấy học tập chăm chỉ và muốn trở thành nữ thợ cơ khí."
    },
    {
        word: "Trainer", article: "der", gender: "der", plural: "die Trainer",
        indefinite: "ein Trainer", negation: "kein Trainer",
        meaning: "nam huấn luyện viên", category: "Danh từ Nghề nghiệp Nam & Nữ (Berufe - Bài 7)",
        rule: "Danh từ giống đực (der Trainer), làm việc im Fitnessstudio hoặc im Stadion.",
        example: "Der Trainer leitet das Training im Fitnessstudio.",
        example_vi: "Huấn luyện viên phụ trách buổi tập ở phòng gym."
    },
    {
        word: "Trainerin", article: "die", gender: "die", plural: "die Trainerinnen",
        indefinite: "eine Trainerin", negation: "keine Trainerin",
        meaning: "nữ huấn luyện viên", category: "Danh từ Nghề nghiệp Nam & Nữ (Berufe - Bài 7)",
        rule: "Danh từ giống cái (die Trainerin), số nhiều die Trainerinnen.",
        example: "Unsere Trainerin hilft den Sportlern jeden Tag im Stadion.",
        example_vi: "Nữ huấn luyện viên của chúng tôi giúp đỡ các vận động viên mỗi ngày ở sân vận động."
    },
    {
        word: "Lehrer", article: "der", gender: "der", plural: "die Lehrer",
        indefinite: "ein Lehrer", negation: "kein Lehrer",
        meaning: "nam giáo viên", category: "Danh từ Nghề nghiệp Nam & Nữ (Berufe - Bài 7)",
        rule: "Danh từ giống đực (der Lehrer). Cấu trúc Er ist Lehrer von Beruf không dùng mạo từ.",
        example: "Frank Müller ist Lehrer von Beruf und hat jetzt Ferien.",
        example_vi: "Frank Müller làm nghề giáo viên và hiện đang có kỳ nghỉ."
    },
    {
        word: "Lehrerin", article: "die", gender: "die", plural: "die Lehrerinnen",
        indefinite: "eine Lehrerin", negation: "keine Lehrerin",
        meaning: "nữ giáo viên", category: "Danh từ Nghề nghiệp Nam & Nữ (Berufe - Bài 7)",
        rule: "Danh từ giống cái (die Lehrerin). Giảng dạy ở trường: an einer Schule unterrichten.",
        example: "Die Lehrerin unterrichtet Schüler an einer Schule in Berlin.",
        example_vi: "Nữ giáo viên giảng dạy học sinh tại một trường học ở Berlin."
    },
    {
        word: "Schüler", article: "der", gender: "der", plural: "die Schüler",
        indefinite: "ein Schüler", negation: "kein Schüler",
        meaning: "nam học sinh (phổ thông)", category: "Danh từ Nghề nghiệp Nam & Nữ (Berufe - Bài 7)",
        rule: "Danh từ giống đực (der Schüler), học sinh cấp 1 đến cấp 3.",
        example: "Der Schüler lernt viele Fächer in der Schule.",
        example_vi: "Cậu học sinh học nhiều môn học ở trường."
    },
    {
        word: "Schülerin", article: "die", gender: "die", plural: "die Schülerinnen",
        indefinite: "eine Schülerin", negation: "keine Schülerin",
        meaning: "nữ học sinh (phổ thông)", category: "Danh từ Nghề nghiệp Nam & Nữ (Berufe - Bài 7)",
        rule: "Danh từ giống cái (die Schülerin), số nhiều die Schülerinnen.",
        example: "Anna ist eine fleißige Schülerin am Gymnasium.",
        example_vi: "Anna là một nữ học sinh chăm chỉ tại trường THPT (Gymnasium)."
    },
    {
        word: "Student", article: "der", gender: "der", plural: "die Studenten",
        indefinite: "ein Student", negation: "kein Student",
        meaning: "nam sinh viên (đại học)", category: "Danh từ Nghề nghiệp Nam & Nữ (Berufe - Bài 7)",
        rule: "Danh từ giống đực nhóm N-Deklination: der Student, des Studenten, die Studenten.",
        example: "Der Student studiert Informatik an der Universität.",
        example_vi: "Nam sinh viên học ngành công nghệ thông tin tại trường đại học."
    },
    {
        word: "Studentin", article: "die", gender: "die", plural: "die Studentinnen",
        indefinite: "eine Studentin", negation: "keine Studentin",
        meaning: "nữ sinh viên (đại học)", category: "Danh từ Nghề nghiệp Nam & Nữ (Berufe - Bài 7)",
        rule: "Danh từ giống cái (die Studentin). Học đại học: an der Universität studieren.",
        example: "Die Studentin liest viele deutsche Fachbücher in der Bibliothek.",
        example_vi: "Nữ sinh viên đọc nhiều sách chuyên ngành tiếng Đức trong thư viện."
    },
    {
        word: "Sekretär", article: "der", gender: "der", plural: "die Sekretäre",
        indefinite: "ein Sekretär", negation: "kein Sekretär",
        meaning: "nam thư ký", category: "Danh từ Nghề nghiệp Nam & Nữ (Berufe - Bài 7)",
        rule: "Danh từ giống đực (der Sekretär), số nhiều die Sekretäre.",
        example: "Der Sekretär vereinbart wichtige Termine mit Kunden.",
        example_vi: "Nam thư ký sắp xếp các cuộc hẹn quan trọng với khách hàng."
    },
    {
        word: "Sekretärin", article: "die", gender: "die", plural: "die Sekretärinnen",
        indefinite: "eine Sekretärin", negation: "keine Sekretärin",
        meaning: "nữ thư ký", category: "Danh từ Nghề nghiệp Nam & Nữ (Berufe - Bài 7)",
        rule: "Danh từ giống cái (die Sekretärin). Viết email và gọi điện: E-Mails schreiben und Kunden anrufen.",
        example: "Die Sekretärin schreibt E-Mails und ruft Kunden im Büro an.",
        example_vi: "Nữ thư ký viết email và gọi điện cho khách hàng ở văn phòng."
    },
    {
        word: "Friseur", article: "der", gender: "der", plural: "die Friseure",
        indefinite: "ein Friseur", negation: "kein Friseur",
        meaning: "nam thợ cắt tóc", category: "Danh từ Nghề nghiệp Nam & Nữ (Berufe - Bài 7)",
        rule: "Danh từ giống đực (der Friseur). Nơi làm việc im Friseursalon.",
        example: "Der Friseur schneidet meinem Bruder im Friseursalon die Haare.",
        example_vi: "Người thợ làm tóc cắt tóc cho anh trai tôi ở trong tiệm làm tóc."
    },
    {
        word: "Friseurin", article: "die", gender: "die", plural: "die Friseurinnen",
        indefinite: "eine Friseurin", negation: "keine Friseurin",
        meaning: "nữ thợ làm tóc", category: "Danh từ Nghề nghiệp Nam & Nữ (Berufe - Bài 7)",
        rule: "Danh từ giống cái (die Friseurin), số nhiều die Friseurinnen.",
        example: "Die Friseurin macht eine sehr schöne moderne Frisur.",
        example_vi: "Nữ thợ làm tóc làm một kiểu tóc hiện đại rất đẹp."
    },
    {
        word: "Kellner", article: "der", gender: "der", plural: "die Kellner",
        indefinite: "ein Kellner", negation: "kein Kellner",
        meaning: "nam nhân viên phục vụ bàn", category: "Danh từ Nghề nghiệp Nam & Nữ (Berufe - Bài 7)",
        rule: "Danh từ giống đực (der Kellner). Phục vụ thực khách im Restaurant.",
        example: "Der Kellner bringt den Gästen das Essen im Restaurant.",
        example_vi: "Người bồi bàn mang thức ăn cho thực khách ở nhà hàng."
    },
    {
        word: "Kellnerin", article: "die", gender: "die", plural: "die Kellnerinnen",
        indefinite: "eine Kellnerin", negation: "keine Kellnerin",
        meaning: "nữ nhân viên phục vụ bàn", category: "Danh từ Nghề nghiệp Nam & Nữ (Berufe - Bài 7)",
        rule: "Danh từ giống cái (die Kellnerin), số nhiều die Kellnerinnen.",
        example: "Die Kellnerin bedient Gäste freundlich im Café.",
        example_vi: "Nữ phục vụ bàn phục vụ thực khách thân thiện ở quán cà phê."
    },
    {
        word: "Koch", article: "der", gender: "der", plural: "die Köche",
        indefinite: "ein Koch", negation: "kein Koch",
        meaning: "nam đầu bếp", category: "Danh từ Nghề nghiệp Nam & Nữ (Berufe - Bài 7)",
        rule: "Danh từ giống đực đặc biệt: số nhiều đổi biến âm die Köche.",
        example: "Der Koch bereitet köstliche Gerichte in der Küche zu.",
        example_vi: "Người đầu bếp chuẩn bị những món ăn ngon tuyệt trong nhà bếp."
    },
    {
        word: "Köchin", article: "die", gender: "die", plural: "die Köchinnen",
        indefinite: "eine Köchin", negation: "keine Köchin",
        meaning: "nữ đầu bếp", category: "Danh từ Nghề nghiệp Nam & Nữ (Berufe - Bài 7)",
        rule: "Danh từ giống cái đặc biệt: thêm Umlaut ö và đuôi -in thành die Köchin.",
        example: "Frau Bui ist eine talentierte Köchin in einem Restaurant.",
        example_vi: "Bà Bùi là một nữ đầu bếp tài năng trong một nhà hàng."
    },
    {
        word: "Arzt", article: "der", gender: "der", plural: "die Ärzte",
        indefinite: "ein Arzt", negation: "kein Arzt",
        meaning: "nam bác sĩ", category: "Danh từ Nghề nghiệp Nam & Nữ (Berufe - Bài 7)",
        rule: "Danh từ giống đực đặc biệt: số nhiều thêm Umlaut die Ärzte.",
        example: "Der Arzt untersucht jeden Tag viele Patienten im Krankenhaus.",
        example_vi: "Bác sĩ khám cho nhiều bệnh nhân mỗi ngày ở trong bệnh viện."
    },
    {
        word: "Ärztin", article: "die", gender: "die", plural: "die Ärztinnen",
        indefinite: "eine Ärztin", negation: "keine Ärztin",
        meaning: "nữ bác sĩ", category: "Danh từ Nghề nghiệp Nam & Nữ (Berufe - Bài 7)",
        rule: "Danh từ giống cái đặc biệt: thêm Umlaut ä và đuôi -in thành die Ärztin.",
        example: "Die Ärztin hilft kranken Menschen mit großer Geduld.",
        example_vi: "Nữ bác sĩ giúp đỡ những người bệnh bằng sự kiên nhẫn to lớn."
    },
    {
        word: "Hausmann", article: "der", gender: "der", plural: "die Hausmänner",
        indefinite: "ein Hausmann", negation: "kein Hausmann",
        meaning: "người đàn ông nội trợ", category: "Danh từ Nghề nghiệp Nam & Nữ (Berufe - Bài 7)",
        rule: "Danh từ giống đực (der Hausmann), số nhiều die Hausmänner.",
        example: "Mein Onkel ist Hausmann und kümmert sich um die Kinder.",
        example_vi: "Chú tôi là người nội trợ và chăm sóc con cái."
    },
    {
        word: "Hausfrau", article: "die", gender: "die", plural: "die Hausfrauen",
        indefinite: "eine Hausfrau", negation: "keine Hausfrau",
        meaning: "người phụ nữ nội trợ", category: "Danh từ Nghề nghiệp Nam & Nữ (Berufe - Bài 7)",
        rule: "Danh từ giống cái chuyển từ gốc -mann sang -frau: die Hausfrau.",
        example: "Meine Großmutter war viele Jahre Hausfrau und kochte gern.",
        example_vi: "Bà tôi đã làm nội trợ nhiều năm và rất thích nấu ăn."
    },
    {
        word: "Friseursalon", article: "der", gender: "der", plural: "die Friseursalons",
        indefinite: "ein Friseursalon", negation: "kein Friseursalon",
        meaning: "tiệm làm tóc, salon tóc", category: "Nơi làm việc & Hoạt động Công việc (Arbeitsorte & Alltag - Bài 7)",
        rule: "Danh từ giống đực (der Friseursalon). Trả lời Wo? dùng im Friseursalon (in + dem).",
        example: "Der Friseur arbeitet jeden Tag im Friseursalon.",
        example_vi: "Người thợ làm tóc làm việc mỗi ngày ở trong tiệm làm tóc."
    },
    {
        word: "Supermarkt", article: "der", gender: "der", plural: "die Supermärkte",
        indefinite: "ein Supermarkt", negation: "kein Supermarkt",
        meaning: "siêu thị", category: "Nơi làm việc & Hoạt động Công việc (Arbeitsorte & Alltag - Bài 7)",
        rule: "Danh từ giống đực (der Supermarkt). Trả lời Wo? dùng im Supermarkt.",
        example: "Frau Lindner kauft frische Lebensmittel im Supermarkt ein.",
        example_vi: "Bà Lindner mua thực phẩm tươi ở trong siêu thị."
    },
    {
        word: "Kindergarten", article: "der", gender: "der", plural: "die Kindergärten",
        indefinite: "ein Kindergarten", negation: "kein Kindergarten",
        meaning: "trường mẫu giáo, nhà trẻ", category: "Nơi làm việc & Hoạt động Công việc (Arbeitsorte & Alltag - Bài 7)",
        rule: "Danh từ giống đực. Di chuyển Wohin? -> in den Kindergarten; ở lại Wo? -> im Kindergarten.",
        example: "Um 8.30 Uhr bringt Frank seine Tochter in den Kindergarten.",
        example_vi: "Lúc 8 giờ 30 phút Frank đưa con gái vào trường mẫu giáo."
    },
    {
        word: "Schule", article: "die", gender: "die", plural: "die Schulen",
        indefinite: "eine Schule", negation: "keine Schule",
        meaning: "trường học (phổ thông)", category: "Nơi làm việc & Hoạt động Công việc (Arbeitsorte & Alltag - Bài 7)",
        rule: "Danh từ giống cái (die Schule). Trả lời Wo? dùng an einer Schule hoặc in der Schule.",
        example: "Frau Weber unterrichtet viele Schüler an einer Schule in Berlin.",
        example_vi: "Bà Weber giảng dạy nhiều học sinh tại một trường học ở Berlin."
    },
    {
        word: "Universität", article: "die", gender: "die", plural: "die Universitäten",
        indefinite: "eine Universität", negation: "keine Universität",
        meaning: "trường đại học", category: "Nơi làm việc & Hoạt động Công việc (Arbeitsorte & Alltag - Bài 7)",
        rule: "Danh từ giống cái đuôi -tät. Trả lời Wo? dùng an der Universität / an einer Hochschule.",
        example: "Mein Bruder studiert Informatik an der Universität.",
        example_vi: "Anh trai tôi học ngành tin học tại trường đại học."
    },
    {
        word: "Werkstatt", article: "die", gender: "die", plural: "die Werkstätten",
        indefinite: "eine Werkstatt", negation: "keine Werkstatt",
        meaning: "xưởng sửa chữa", category: "Nơi làm việc & Hoạt động Công việc (Arbeitsorte & Alltag - Bài 7)",
        rule: "Danh từ giống cái (die Werkstatt). Di chuyển Wohin? -> in die Werkstatt; ở tại Wo? -> in der Werkstatt.",
        example: "Der KFZ-Mechatroniker repariert das Auto in einer Werkstatt.",
        example_vi: "Người thợ cơ khí ô tô sửa chiếc xe trong một xưởng sửa chữa."
    },
    {
        word: "Baustelle", article: "die", gender: "die", plural: "die Baustellen",
        indefinite: "eine Baustelle", negation: "keine Baustelle",
        meaning: "công trường xây dựng", category: "Nơi làm việc & Hoạt động Công việc (Arbeitsorte & Alltag - Bài 7)",
        rule: "Danh từ giống cái (die Baustelle). Trả lời Wo? dùng auf der Baustelle / auf einer Baustelle.",
        example: "Die Arbeiter tragen Helme auf der Baustelle.",
        example_vi: "Các công nhân đội mũ bảo hộ trên công trường xây dựng."
    },
    {
        word: "Firma", article: "die", gender: "die", plural: "die Firmen",
        indefinite: "eine Firma", negation: "keine Firma",
        meaning: "công ty, doanh nghiệp", category: "Nơi làm việc & Hoạt động Công việc (Arbeitsorte & Alltag - Bài 7)",
        rule: "Danh từ giống cái (die Firma). Trả lời Wo? dùng in einer Firma hoặc bei einer IT-Firma.",
        example: "Paula Rausch arbeitet als Programmiererin bei einer IT-Firma.",
        example_vi: "Paula Rausch làm nghề lập trình viên tại một công ty công nghệ thông tin."
    },
    {
        word: "Krankenhaus", article: "das", gender: "das", plural: "die Krankenhäuser",
        indefinite: "ein Krankenhaus", negation: "kein Krankenhaus",
        meaning: "bệnh viện", category: "Nơi làm việc & Hoạt động Công việc (Arbeitsorte & Alltag - Bài 7)",
        rule: "Danh từ giống trung (das Krankenhaus). Trả lời Wo? dùng im Krankenhaus (in + dem).",
        example: "Der Arzt untersucht die Patienten im Krankenhaus.",
        example_vi: "Bác sĩ khám cho các bệnh nhân ở trong bệnh viện."
    },
    {
        word: "Restaurant", article: "das", gender: "das", plural: "die Restaurants",
        indefinite: "ein Restaurant", negation: "kein Restaurant",
        meaning: "nhà hàng", category: "Nơi làm việc & Hoạt động Công việc (Arbeitsorte & Alltag - Bài 7)",
        rule: "Danh từ giống trung gốc Pháp (das Restaurant). Trả lời Wo? dùng im Restaurant.",
        example: "Die Köchin kocht leckere Spezialitäten im Restaurant.",
        example_vi: "Nữ đầu bếp nấu các món đặc sản ngon miệng ở trong nhà hàng."
    },
    {
        word: "Blumengeschäft", article: "das", gender: "das", plural: "die Blumengeschäfte",
        indefinite: "ein Blumengeschäft", negation: "kein Blumengeschäft",
        meaning: "cửa hàng hoa tươi", category: "Nơi làm việc & Hoạt động Công việc (Arbeitsorte & Alltag - Bài 7)",
        rule: "Danh từ ghép giống trung (das Blumengeschäft). Trả lời Wo? dùng im Blumengeschäft.",
        example: "Die Floristin verkauft bunte Rosen im Blumengeschäft.",
        example_vi: "Người nữ bán hoa bán hoa hồng nhiều màu sắc ở trong cửa hàng hoa."
    },
    {
        word: "Schuhgeschäft", article: "das", gender: "das", plural: "die Schuhgeschäfte",
        indefinite: "ein Schuhgeschäft", negation: "kein Schuhgeschäft",
        meaning: "cửa hàng giày dép", category: "Nơi làm việc & Hoạt động Công việc (Arbeitsorte & Alltag - Bài 7)",
        rule: "Danh từ ghép giống trung (das Schuhgeschäft). Trả lời Wo? dùng im Schuhgeschäft.",
        example: "Die Verkäuferin verkauft modische Schuhe im Schuhgeschäft.",
        example_vi: "Nữ nhân viên bán hàng bán giày thời trang ở trong cửa hàng giày."
    },
    {
        word: "Sprachzentrum", article: "das", gender: "das", plural: "die Sprachzentren",
        indefinite: "ein Sprachzentrum", negation: "kein Sprachzentrum",
        meaning: "trung tâm ngoại ngữ", category: "Nơi làm việc & Hoạt động Công việc (Arbeitsorte & Alltag - Bài 7)",
        rule: "Danh từ giống trung đuôi -um đổi số nhiều sang -en: die Sprachzentren. Dùng im Sprachzentrum.",
        example: "Wir lernen jeden Tag Deutsch im Sprachzentrum.",
        example_vi: "Chúng tôi học tiếng Đức mỗi ngày ở trong trung tâm ngoại ngữ."
    },
    {
        word: "Bett", article: "das", gender: "das", plural: "die Betten",
        indefinite: "ein Bett", negation: "kein Bett",
        meaning: "chiếc giường ngủ", category: "Nơi làm việc & Hoạt động Công việc (Arbeitsorte & Alltag - Bài 7)",
        rule: "Danh từ giống trung (das Bett). Hướng di chuyển Wohin? -> ins Bett; Vị trí tĩnh Wo? -> im Bett.",
        example: "Um neunzehn Uhr bringt Frank seine Tochter ins Bett.",
        example_vi: "Lúc 19 giờ Frank đưa con gái của mình lên giường đi ngủ."
    },
    {
        word: "Fitnessstudio", article: "das", gender: "das", plural: "die Fitnessstudios",
        indefinite: "ein Fitnessstudio", negation: "kein Fitnessstudio",
        meaning: "phòng tập thể hình, gym", category: "Nơi làm việc & Hoạt động Công việc (Arbeitsorte & Alltag - Bài 7)",
        rule: "Danh từ giống trung (das Fitnessstudio). Trả lời Wo? dùng im Fitnessstudio.",
        example: "Der Trainer trainiert fleißig Sportler im Fitnessstudio.",
        example_vi: "Huấn luyện viên rèn luyện chăm chỉ cho vận động viên ở phòng gym."
    },
    {
        word: "Stadion", article: "das", gender: "das", plural: "die Stadien",
        indefinite: "ein Stadion", negation: "kein Stadion",
        meaning: "sân vận động", category: "Nơi làm việc & Hoạt động Công việc (Arbeitsorte & Alltag - Bài 7)",
        rule: "Danh từ giống trung (das Stadion), số nhiều die Stadien. Trả lời Wo? dùng im Stadion.",
        example: "Am Wochenende spielen Fußballer im großen Stadion.",
        example_vi: "Vào cuối tuần các cầu thủ thi đấu ở trong sân vận động lớn."
    },
    {
        word: "Computer", article: "der", gender: "der", plural: "die Computer",
        indefinite: "ein Computer", negation: "kein Computer",
        meaning: "máy vi tính", category: "Nơi làm việc & Hoạt động Công việc (Arbeitsorte & Alltag - Bài 7)",
        rule: "Danh từ giống đực (der Computer). Tân ngữ Akkusativ sau brauchen: einen Computer brauchen.",
        example: "Bei ihrer Arbeit braucht Petra May einen schnellen Computer.",
        example_vi: "Trong công việc của mình, Petra May cần một chiếc máy tính nhanh."
    },
    {
        word: "Patient", article: "der", gender: "der", plural: "die Patienten",
        indefinite: "ein Patient", negation: "kein Patient", akkusativ: "den / einen / keinen Patienten",
        meaning: "bệnh nhân", category: "Nơi làm việc & Hoạt động Công việc (Arbeitsorte & Alltag - Bài 7)",
        rule: "Danh từ giống đực N-Deklination (der Patient). Tân ngữ Akkusativ sau untersuchen: den Patienten untersuchen.",
        example: "Der Arzt untersucht den kranken Patienten im Behandlungszimmer.",
        example_vi: "Bác sĩ khám cho bệnh nhân bị ốm ở trong phòng khám bệnh."
    }
,
    // =========================================================================
    // TỪ VỰNG BÀI 8: THÀNH PHỐ, DANH LAM THẮNG CẢNH BERLIN & CHỈ ĐƯỜNG
    // =========================================================================
    {
        word: "Bahnhof", article: "der", gender: "der", plural: "die Bahnhöfe",
        indefinite: "ein Bahnhof", negation: "kein Bahnhof",
        meaning: "nhà ga tàu hỏa", category: "Địa điểm trong Thành phố & Giao thông Chỉ đường (In der Stadt & Wegbeschreibung - Bài 8)",
        rule: "Danh từ giống đực (der), số nhiều biến âm a -> ä và thêm đuôi -e (die Bahnhöfe).",
        example: "Entschuldigung, wie komme ich zum Bahnhof?",
        example_vi: "Xin lỗi, làm thế nào tôi đi đến được nhà ga?"
    },
    {
        word: "Hauptbahnhof", article: "der", gender: "der", plural: "die Hauptbahnhöfe",
        indefinite: "ein Hauptbahnhof", negation: "kein Hauptbahnhof",
        meaning: "nhà ga trung tâm", category: "Địa điểm trong Thành phố & Giao thông Chỉ đường (In der Stadt & Wegbeschreibung - Bài 8)",
        rule: "Danh từ ghép với der Bahnhof (Haupt + Bahnhof), số nhiều: die Hauptbahnhöfe.",
        example: "Der Zug nach München fährt vom Hauptbahnhof ab.",
        example_vi: "Chuyến tàu đi München khởi hành từ nhà ga trung tâm."
    },
    {
        word: "Hafen", article: "der", gender: "der", plural: "die Häfen",
        indefinite: "ein Hafen", negation: "kein Hafen",
        meaning: "cảng biển", category: "Địa điểm trong Thành phố & Giao thông Chỉ đường (In der Stadt & Wegbeschreibung - Bài 8)",
        rule: "Danh từ giống đực (der), số nhiều biến âm a -> ä (die Häfen).",
        example: "In Hamburg besichtigen wir den großen Hafen.",
        example_vi: "Ở Hamburg chúng tôi tham quan cảng biển lớn."
    },
    {
        word: "Flughafen", article: "der", gender: "der", plural: "die Flughäfen",
        indefinite: "ein Flughafen", negation: "kein Flughafen",
        meaning: "sân bay", category: "Địa điểm trong Thành phố & Giao thông Chỉ đường (In der Stadt & Wegbeschreibung - Bài 8)",
        rule: "Danh từ ghép (Flug + der Hafen), số nhiều: die Flughäfen.",
        example: "Der Taxifahrer fährt schnell zum Flughafen.",
        example_vi: "Người tài xế taxi lái xe nhanh đến sân bay."
    },
    {
        word: "Markt", article: "der", gender: "der", plural: "die Märkte",
        indefinite: "ein Markt", negation: "kein Markt",
        meaning: "chợ, khu chợ", category: "Địa điểm trong Thành phố & Giao thông Chỉ đường (In der Stadt & Wegbeschreibung - Bài 8)",
        rule: "Danh từ giống đực (der), số nhiều biến âm a -> ä và thêm đuôi -e (die Märkte).",
        example: "Am Samstag kaufe ich frisches Obst auf dem Markt.",
        example_vi: "Vào thứ Bảy tôi mua hoa quả tươi ở chợ."
    },
    {
        word: "Supermarkt", article: "der", gender: "der", plural: "die Supermärkte",
        indefinite: "ein Supermarkt", negation: "kein Supermarkt",
        meaning: "siêu thị", category: "Địa điểm trong Thành phố & Giao thông Chỉ đường (In der Stadt & Wegbeschreibung - Bài 8)",
        rule: "Danh từ ghép (Super + der Markt), số nhiều: die Supermärkte.",
        example: "Er geht nach der Arbeit in den Supermarkt einkaufen.",
        example_vi: "Anh ấy đi vào siêu thị mua sắm sau giờ làm việc."
    },
    {
        word: "Platz", article: "der", gender: "der", plural: "die Plätze",
        indefinite: "ein Platz", negation: "kein Platz",
        meaning: "quảng trường, chỗ", category: "Địa điểm trong Thành phố & Giao thông Chỉ đường (In der Stadt & Wegbeschreibung - Bài 8)",
        rule: "Danh từ giống đực (der), số nhiều biến âm a -> ä và thêm -e (die Plätze). Băng qua quảng trường: über den Platz.",
        example: "Gehen Sie geradeaus über den Platz!",
        example_vi: "Ngài hãy đi thẳng băng qua quảng trường!"
    },
    {
        word: "Park", article: "der", gender: "der", plural: "die Parks",
        indefinite: "ein Park", negation: "kein Park",
        meaning: "công viên", category: "Địa điểm trong Thành phố & Giao thông Chỉ đường (In der Stadt & Wegbeschreibung - Bài 8)",
        rule: "Danh từ giống đực (der), số nhiều thêm -s (die Parks). Đi xuyên qua công viên: durch den Park.",
        example: "Am Nachmittag spazieren wir gern durch den Park.",
        example_vi: "Vào buổi chiều chúng tôi thích đi dạo xuyên qua công viên."
    },
    {
        word: "Zoo", article: "der", gender: "der", plural: "die Zoos",
        indefinite: "ein Zoo", negation: "kein Zoo",
        meaning: "vườn bách thú, sở thú", category: "Địa điểm trong Thành phố & Giao thông Chỉ đường (In der Stadt & Wegbeschreibung - Bài 8)",
        rule: "Danh từ giống đực vay mượn, số nhiều thêm -s (die Zoos).",
        example: "Am Wochenende besuchen viele Familien den Zoo.",
        example_vi: "Vào cuối tuần nhiều gia đình đi tham quan sở thú."
    },
    {
        word: "Turm", article: "der", gender: "der", plural: "die Türme",
        indefinite: "ein Turm", negation: "kein Turm",
        meaning: "tòa tháp, ngọn tháp", category: "Địa điểm trong Thành phố & Giao thông Chỉ đường (In der Stadt & Wegbeschreibung - Bài 8)",
        rule: "Danh từ giống đực (der), số nhiều biến âm u -> ü và thêm -e (die Türme).",
        example: "Von diesem Turm hat man eine schöne Aussicht.",
        example_vi: "Từ ngọn tháp này người ta có một tầm nhìn rất đẹp."
    },
    {
        word: "Dom", article: "der", gender: "der", plural: "die Dome",
        indefinite: "ein Dom", negation: "kein Dom",
        meaning: "nhà thờ lớn, thánh đường", category: "Địa điểm trong Thành phố & Giao thông Chỉ đường (In der Stadt & Wegbeschreibung - Bài 8)",
        rule: "Danh từ giống đực (der), số nhiều thêm đuôi -e (die Dome).",
        example: "Am Nachmittag gehen sie in den Berliner Dom und hören ein Konzert.",
        example_vi: "Vào buổi chiều họ đi vào Nhà thờ lớn Berlin và nghe một buổi hòa nhạc."
    },
    {
        word: "Stadt", article: "die", gender: "die", plural: "die Städte",
        indefinite: "eine Stadt", negation: "keine Stadt",
        meaning: "thành phố", category: "Địa điểm trong Thành phố & Giao thông Chỉ đường (In der Stadt & Wegbeschreibung - Bài 8)",
        rule: "Danh từ giống cái (die), số nhiều biến âm a -> ä và thêm -e (die Städte).",
        example: "Berlin ist eine sehr interessante Stadt.",
        example_vi: "Berlin là một thành phố rất thú vị."
    },
    {
        word: "Kirche", article: "die", gender: "die", plural: "die Kirchen",
        indefinite: "eine Kirche", negation: "keine Kirche",
        meaning: "nhà thờ", category: "Địa điểm trong Thành phố & Giao thông Chỉ đường (In der Stadt & Wegbeschreibung - Bài 8)",
        rule: "Danh từ giống cái (die), số nhiều thêm -n (die Kirchen). Đi ngang qua nhà thờ: an der Kirche vorbei.",
        example: "Gehen Sie an der Kirche vorbei und dann links!",
        example_vi: "Ngài hãy đi ngang qua nhà thờ rồi sau đó rẽ trái!"
    },
    {
        word: "Schule", article: "die", gender: "die", plural: "die Schulen",
        indefinite: "eine Schule", negation: "keine Schule",
        meaning: "trường học", category: "Địa điểm trong Thành phố & Giao thông Chỉ đường (In der Stadt & Wegbeschreibung - Bài 8)",
        rule: "Danh từ giống cái (die), số nhiều thêm -n (die Schulen).",
        example: "Die Kinder gehen jeden Morgen zur Schule.",
        example_vi: "Những đứa trẻ đi đến trường học mỗi buổi sáng."
    },
    {
        word: "Brücke", article: "die", gender: "die", plural: "die Brücken",
        indefinite: "eine Brücke", negation: "keine Brücke",
        meaning: "cây cầu", category: "Địa điểm trong Thành phố & Giao thông Chỉ đường (In der Stadt & Wegbeschreibung - Bài 8)",
        rule: "Danh từ giống cái (die), số nhiều thêm -n (die Brücken). Đi qua cầu: über die Brücke.",
        example: "Paula und Alex laufen über die Schlossbrücke.",
        example_vi: "Paula và Alex đi bộ qua cầu Schlossbrücke."
    },
    {
        word: "Bank", article: "die", gender: "die", plural: "die Banken / die Bänke",
        indefinite: "eine Bank", negation: "keine Bank",
        meaning: "ngân hàng (tiền) / ghế băng dài", category: "Địa điểm trong Thành phố & Giao thông Chỉ đường (In der Stadt & Wegbeschreibung - Bài 8)",
        rule: "Phân biệt 2 nghĩa: Ngân hàng có số nhiều là die Banken; Ghế băng dài có số nhiều là die Bänke. Đi ngang qua: an der Bank vorbei.",
        example: "Dann gehen Sie die erste Straße rechts, an der Bank vorbei.",
        example_vi: "Sau đó Ngài hãy rẽ phải ở con đường thứ nhất, đi ngang qua ngân hàng."
    },
    {
        word: "Post", article: "die", gender: "die", plural: "nur Singular",
        indefinite: "eine Post", negation: "keine Post",
        meaning: "bưu điện, ngành bưu chính", category: "Địa điểm trong Thành phố & Giao thông Chỉ đường (In der Stadt & Wegbeschreibung - Bài 8)",
        rule: "Danh từ giống cái (die), thường chỉ dùng ở số ít (nur Singular). Đi tới bưu điện: zur Post.",
        example: "Direkt hinter der Ampel sehen Sie die Post.",
        example_vi: "Ngay sau đèn giao thông, Ngài sẽ thấy bưu điện."
    },
    {
        word: "Straße", article: "die", gender: "die", plural: "die Straßen",
        indefinite: "eine Straße", negation: "keine Straße",
        meaning: "con đường, phố", category: "Địa điểm trong Thành phố & Giao thông Chỉ đường (In der Stadt & Wegbeschreibung - Bài 8)",
        rule: "Danh từ giống cái (die), số nhiều thêm -n (die Straßen). Đi dọc theo con đường: die Straße entlang.",
        example: "Gehen Sie bitte diese Straße entlang bis zur Kreuzung!",
        example_vi: "Xin Ngài hãy đi dọc theo con đường này cho đến ngã tư!"
    },
    {
        word: "Ampel", article: "die", gender: "die", plural: "die Ampeln",
        indefinite: "eine Ampel", negation: "keine Ampel",
        meaning: "đèn giao thông", category: "Địa điểm trong Thành phố & Giao thông Chỉ đường (In der Stadt & Wegbeschreibung - Bài 8)",
        rule: "Danh từ giống cái (die), số nhiều thêm -n (die Ampeln). Cho đến đèn giao thông: bis zur Ampel.",
        example: "Gehen Sie geradeaus bis zur Ampel!",
        example_vi: "Ngài hãy đi thẳng cho đến đèn giao thông!"
    },
    {
        word: "Kreuzung", article: "die", gender: "die", plural: "die Kreuzungen",
        indefinite: "eine Kreuzung", negation: "keine Kreuzung",
        meaning: "ngã tư, giao lộ", category: "Địa điểm trong Thành phố & Giao thông Chỉ đường (In der Stadt & Wegbeschreibung - Bài 8)",
        rule: "Hậu tố -ung luôn mang giống cái (die), số nhiều thêm -en (die Kreuzungen). Cho đến ngã tư: bis zur Kreuzung.",
        example: "An der zweiten Kreuzung biegen Sie bitte rechts ab!",
        example_vi: "Tại ngã tư thứ hai xin Ngài hãy rẽ phải!"
    },
    {
        word: "Disko", article: "die", gender: "die", plural: "die Diskos",
        indefinite: "eine Disko", negation: "keine Disko",
        meaning: "vũ trường, quán bar nhạc", category: "Địa điểm trong Thành phố & Giao thông Chỉ đường (In der Stadt & Wegbeschreibung - Bài 8)",
        rule: "Danh từ giống cái (die), số nhiều thêm -s (die Diskos). Đi vào vũ trường: in die Disko.",
        example: "Am Abend gehen die Jugendlichen in die Disko.",
        example_vi: "Vào buổi tối các bạn thanh thiếu niên đi vào vũ trường."
    },
    {
        word: "Schloss", article: "das", gender: "das", plural: "die Schlösser",
        indefinite: "ein Schloss", negation: "kein Schloss",
        meaning: "lâu đài, cung điện", category: "Địa điểm trong Thành phố & Giao thông Chỉ đường (In der Stadt & Wegbeschreibung - Bài 8)",
        rule: "Danh từ giống trung (das), số nhiều biến âm o -> ö và thêm -er (die Schlösser).",
        example: "In Deutschland gibt es viele alte Schlösser.",
        example_vi: "Ở nước Đức có rất nhiều lâu đài cổ kính."
    },
    {
        word: "Stadttor", article: "das", gender: "das", plural: "die Stadttore",
        indefinite: "ein Stadttor", negation: "kein Stadttor",
        meaning: "cổng thành", category: "Địa điểm trong Thành phố & Giao thông Chỉ đường (In der Stadt & Wegbeschreibung - Bài 8)",
        rule: "Danh từ ghép giống trung (die Stadt + das Tor), số nhiều: die Stadttore. Đi xuyên qua cổng: durch das Stadttor.",
        example: "Die Touristen gehen durch das alte Stadttor.",
        example_vi: "Các du khách đi xuyên qua cổng thành cổ."
    },
    {
        word: "Kino", article: "das", gender: "das", plural: "die Kinos",
        indefinite: "ein Kino", negation: "kein Kino",
        meaning: "rạp chiếu phim", category: "Địa điểm trong Thành phố & Giao thông Chỉ đường (In der Stadt & Wegbeschreibung - Bài 8)",
        rule: "Danh từ giống trung (das), số nhiều thêm -s (die Kinos). Đi vào rạp chiếu phim: ins Kino (in + das).",
        example: "Heute Abend wollen wir noch einen Film im Kino sehen.",
        example_vi: "Tối nay chúng tôi còn muốn xem một bộ phim ở trong rạp chiếu phim."
    },
    {
        word: "Krankenhaus", article: "das", gender: "das", plural: "die Krankenhäuser",
        indefinite: "ein Krankenhaus", negation: "kein Krankenhaus",
        meaning: "bệnh viện", category: "Địa điểm trong Thành phố & Giao thông Chỉ đường (In der Stadt & Wegbeschreibung - Bài 8)",
        rule: "Danh từ ghép giống trung (krank + das Haus), số nhiều: die Krankenhäuser.",
        example: "Der Arzt arbeitet jeden Tag im Krankenhaus.",
        example_vi: "Bác sĩ làm việc mỗi ngày ở trong bệnh viện."
    },
    {
        word: "Einkaufszentrum", article: "das", gender: "das", plural: "die Einkaufszentren",
        indefinite: "ein Einkaufszentrum", negation: "kein Einkaufszentrum",
        meaning: "trung tâm thương mại", category: "Địa điểm trong Thành phố & Giao thông Chỉ đường (In der Stadt & Wegbeschreibung - Bài 8)",
        rule: "Đuôi -um đổi thành -en ở số nhiều: die Einkaufszentren. Giống trung (das).",
        example: "Am Samstag gehen viele Leute ins Einkaufszentrum.",
        example_vi: "Vào thứ Bảy nhiều người đi vào trung tâm thương mại."
    },
    {
        word: "Hotel", article: "das", gender: "das", plural: "die Hotels",
        indefinite: "ein Hotel", negation: "kein Hotel",
        meaning: "khách sạn", category: "Địa điểm trong Thành phố & Giao thông Chỉ đường (In der Stadt & Wegbeschreibung - Bài 8)",
        rule: "Danh từ giống trung (das), số nhiều thêm -s (die Hotels).",
        example: "Die Touristen übernachten in einem modernen Hotel.",
        example_vi: "Các du khách nghỉ qua đêm trong một khách sạn hiện đại."
    },
    {
        word: "Museum", article: "das", gender: "das", plural: "die Museen",
        indefinite: "ein Museum", negation: "kein Museum",
        meaning: "viện bảo tàng", category: "Địa điểm trong Thành phố & Giao thông Chỉ đường (In der Stadt & Wegbeschreibung - Bài 8)",
        rule: "Đuôi -um đổi thành -en ở số nhiều: die Museen. Giống trung (das).",
        example: "Morgen wollen wir das historische Museum besuchen.",
        example_vi: "Ngày mai chúng tôi muốn đi tham quan viện bảo tàng lịch sử."
    },
    {
        word: "Rathaus", article: "das", gender: "das", plural: "die Rathäuser",
        indefinite: "ein Rathaus", negation: "kein Rathaus",
        meaning: "tòa thị chính", category: "Địa điểm trong Thành phố & Giao thông Chỉ đường (In der Stadt & Wegbeschreibung - Bài 8)",
        rule: "Danh từ ghép giống trung (der Rat + das Haus), số nhiều: die Rathäuser.",
        example: "Vor dem Rathaus gibt es einen schönen Marktplatz.",
        example_vi: "Ở phía trước tòa thị chính có một quảng trường chợ đẹp."
    },
    {
        word: "Theater", article: "das", gender: "das", plural: "die Theater",
        indefinite: "ein Theater", negation: "kein Theater",
        meaning: "nhà hát kịch", category: "Địa điểm trong Thành phố & Giao thông Chỉ đường (In der Stadt & Wegbeschreibung - Bài 8)",
        rule: "Danh từ giống trung (das), giữ nguyên dạng ở số nhiều (die Theater).",
        example: "Am Wochenende gehen wir ins Theater.",
        example_vi: "Vào cuối tuần chúng tôi đi xem kịch ở nhà hát."
    },
    {
        word: "Reichstag", article: "der", gender: "der", plural: "die Reichstage",
        indefinite: "ein Reichstag", negation: "kein Reichstag",
        meaning: "Tòa nhà Quốc hội Đức", category: "Danh lam Thắng cảnh tại Thủ đô Berlin (Sehenswürdigkeiten in Berlin - Bài 8)",
        rule: "Danh lam thắng cảnh Berlin giống đực (vì der Tag). Đi tới: zum Reichstag.",
        example: "Die Touristen stehen vor dem Reichstag und fotografieren die Glaskuppel.",
        example_vi: "Các du khách đứng trước Tòa nhà Quốc hội và chụp ảnh mái vòm kính."
    },
    {
        word: "Alexanderplatz", article: "der", gender: "der", plural: "nur Singular",
        indefinite: "ein Alexanderplatz", negation: "kein Alexanderplatz",
        meaning: "Quảng trường Alexander", category: "Danh lam Thắng cảnh tại Thủ đô Berlin (Sehenswürdigkeiten in Berlin - Bài 8)",
        rule: "Quảng trường nổi tiếng ở Berlin mang giống đực (vì der Platz). Đi tới: zum Alexanderplatz.",
        example: "Wir treffen uns heute Nachmittag am Alexanderplatz.",
        example_vi: "Chúng ta hẹn gặp nhau vào chiều nay ở Quảng trường Alexander."
    },
    {
        word: "Potsdamer Platz", article: "der", gender: "der", plural: "nur Singular",
        indefinite: "ein Potsdamer Platz", negation: "kein Potsdamer Platz",
        meaning: "Quảng trường Potsdam", category: "Danh lam Thắng cảnh tại Thủ đô Berlin (Sehenswürdigkeiten in Berlin - Bài 8)",
        rule: "Quảng trường hiện đại tại Berlin mang giống đực (vì der Platz).",
        example: "Am Potsdamer Platz gibt es viele moderne Hochhäuser und Kinos.",
        example_vi: "Ở Quảng trường Potsdam có rất nhiều tòa nhà cao tầng hiện đại và rạp chiếu phim."
    },
    {
        word: "Berliner Dom", article: "der", gender: "der", plural: "nur Singular",
        indefinite: "ein Berliner Dom", negation: "kein Berliner Dom",
        meaning: "Nhà thờ lớn Berlin", category: "Danh lam Thắng cảnh tại Thủ đô Berlin (Sehenswürdigkeiten in Berlin - Bài 8)",
        rule: "Thánh đường lớn ở Berlin mang giống đực (vì der Dom). Đi vào trong: in den Berliner Dom.",
        example: "Am Nachmittag gehen sie in den Berliner Dom und hören ein Konzert.",
        example_vi: "Vào buổi chiều họ đi vào Nhà thờ lớn Berlin và nghe một buổi hòa nhạc."
    },
    {
        word: "Fernsehturm", article: "der", gender: "der", plural: "die Fernsehtürme",
        indefinite: "ein Fernsehturm", negation: "kein Fernsehturm",
        meaning: "Tháp truyền hình Berlin", category: "Danh lam Thắng cảnh tại Thủ đô Berlin (Sehenswürdigkeiten in Berlin - Bài 8)",
        rule: "Tòa tháp cao nhất nước Đức tại Berlin mang giống đực (vì der Turm).",
        example: "Der Fernsehturm ist das höchste Bauwerk in ganz Deutschland.",
        example_vi: "Tháp truyền hình là công trình kiến trúc cao nhất trên toàn nước Đức."
    },
    {
        word: "Humboldt-Universität", article: "die", gender: "die", plural: "die Humboldt-Universitäten",
        indefinite: "eine Humboldt-Universität", negation: "keine Humboldt-Universität",
        meaning: "Trường Đại học Humboldt", category: "Danh lam Thắng cảnh tại Thủ đô Berlin (Sehenswürdigkeiten in Berlin - Bài 8)",
        rule: "Hậu tố -tät luôn mang giống cái (die). Đi tới: zur Humboldt-Universität.",
        example: "In Deutschland will mein Bruder an der Humboldt-Universität studieren.",
        example_vi: "Ở Đức anh trai tôi muốn học đại học tại trường Đại học Humboldt."
    },
    {
        word: "Staatsoper", article: "die", gender: "die", plural: "die Staatsopern",
        indefinite: "eine Staatsoper", negation: "keine Staatsoper",
        meaning: "Nhà hát Opera Quốc gia Berlin", category: "Danh lam Thắng cảnh tại Thủ đô Berlin (Sehenswürdigkeiten in Berlin - Bài 8)",
        rule: "Danh lam thắng cảnh mang giống cái (vì die Oper). Đi tới: zur Staatsoper.",
        example: "Heute Abend besuchen wir eine berühmte Oper in der Staatsoper.",
        example_vi: "Tối nay chúng tôi đi xem một vở nhạc kịch nổi tiếng ở Nhà hát Opera Quốc gia."
    },
    {
        word: "Friedrichstraße", article: "die", gender: "die", plural: "nur Singular",
        indefinite: "eine Friedrichstraße", negation: "keine Friedrichstraße",
        meaning: "Phố mua sắm Friedrich", category: "Danh lam Thắng cảnh tại Thủ đô Berlin (Sehenswürdigkeiten in Berlin - Bài 8)",
        rule: "Con phố thương mại sầm uất tại Berlin mang giống cái (vì die Straße). Đi dọc phố: die Friedrichstraße entlang.",
        example: "Anschließend wollen Maria und ich auf der Friedrichstraße bummeln.",
        example_vi: "Tiếp sau đó Maria và tôi muốn đi dạo phố trên đường Friedrich."
    },
    {
        word: "Museumsinsel", article: "die", gender: "die", plural: "nur Singular",
        indefinite: "eine Museumsinsel", negation: "keine Museumsinsel",
        meaning: "Đảo Bảo tàng Berlin", category: "Danh lam Thắng cảnh tại Thủ đô Berlin (Sehenswürdigkeiten in Berlin - Bài 8)",
        rule: "Quần thể bảo tàng di sản UNESCO mang giống cái (vì die Insel - hòn đảo). Đi tới: zur Museumsinsel.",
        example: "Auf der Museumsinsel liegen fünf weltberühmte Museen.",
        example_vi: "Trên Đảo Bảo tàng có năm viện bảo tàng nổi tiếng khắp thế giới."
    },
    {
        word: "Alte Nationalgalerie", article: "die", gender: "die", plural: "nur Singular",
        indefinite: "eine Alte Nationalgalerie", negation: "keine Alte Nationalgalerie",
        meaning: "Phòng trưng bày Quốc gia Cũ", category: "Danh lam Thắng cảnh tại Thủ đô Berlin (Sehenswürdigkeiten in Berlin - Bài 8)",
        rule: "Hậu tố -ie luôn mang giống cái (die). Đi vào trong: in die Alte Nationalgalerie.",
        example: "Danach will ich in die Alte Nationalgalerie gehen.",
        example_vi: "Tiếp theo tôi muốn đi vào Phòng trưng bày Quốc gia Cũ."
    },
    {
        word: "Bundeskanzleramt", article: "das", gender: "das", plural: "nur Singular",
        indefinite: "ein Bundeskanzleramt", negation: "kein Bundeskanzleramt",
        meaning: "Phủ Thủ tướng Liên bang Đức", category: "Danh lam Thắng cảnh tại Thủ đô Berlin (Sehenswürdigkeiten in Berlin - Bài 8)",
        rule: "Trụ sở làm việc của Thủ tướng Đức mang giống trung (vì das Amt - cơ quan/phủ). Chạy xe ngang qua: am Bundeskanzleramt vorbei.",
        example: "Sie fahren mit dem Bus am Bundeskanzleramt vorbei.",
        example_vi: "Họ đi xe buýt ngang qua Phủ Thủ tướng."
    },
    {
        word: "Brandenburger Tor", article: "das", gender: "das", plural: "nur Singular",
        indefinite: "ein Brandenburger Tor", negation: "kein Brandenburger Tor",
        meaning: "Cổng thành Brandenburg", category: "Danh lam Thắng cảnh tại Thủ đô Berlin (Sehenswürdigkeiten in Berlin - Bài 8)",
        rule: "Biểu tượng lịch sử của Berlin và nước Đức mang giống trung (vì das Tor). Đi tới: zum Brandenburger Tor.",
        example: "Paula und Alex gehen zum Brandenburger Tor und machen viele Fotos.",
        example_vi: "Paula và Alex đi đến Cổng Brandenburg và chụp nhiều bức ảnh."
    },
    {
        word: "Schloss Bellevue", article: "das", gender: "das", plural: "nur Singular",
        indefinite: "ein Schloss Bellevue", negation: "kein Schloss Bellevue",
        meaning: "Cung điện Bellevue", category: "Danh lam Thắng cảnh tại Thủ đô Berlin (Sehenswürdigkeiten in Berlin - Bài 8)",
        rule: "Nơi làm việc của Tổng thống Đức mang giống trung (vì das Schloss).",
        example: "Das Schloss Bellevue ist der Amtssitz des deutschen Bundespräsidenten.",
        example_vi: "Cung điện Bellevue là nơi làm việc chính thức của Tổng thống Liên bang Đức."
    },
    {
        word: "Sony Center", article: "das", gender: "das", plural: "nur Singular",
        indefinite: "ein Sony Center", negation: "kein Sony Center",
        meaning: "Trung tâm phức hợp Sony", category: "Danh lam Thắng cảnh tại Thủ đô Berlin (Sehenswürdigkeiten in Berlin - Bài 8)",
        rule: "Trung tâm thương mại & rạp chiếu phim hiện đại mang giống trung (vì das Center).",
        example: "Wir schauen uns das moderne Dach im Sony Center an.",
        example_vi: "Chúng tôi ngắm nhìn mái vòm hiện đại ở Trung tâm Sony."
    },
    {
        word: "Stadtrundfahrt", article: "die", gender: "die", plural: "die Stadtrundfahrten",
        indefinite: "eine Stadtrundfahrt", negation: "keine Stadtrundfahrt",
        meaning: "chuyến tham quan thành phố", category: "Địa điểm trong Thành phố & Giao thông Chỉ đường (In der Stadt & Wegbeschreibung - Bài 8)",
        rule: "Danh từ ghép giống cái (die Stadt + die Fahrt), số nhiều: die Stadtrundfahrten.",
        example: "Wir wollen heute eine Stadtrundfahrt in Berlin machen.",
        example_vi: "Hôm nay chúng tôi muốn thực hiện một chuyến tham quan vòng quanh thành phố ở Berlin."
    },
    {
        word: "Fluss", article: "der", gender: "der", plural: "die Flüsse",
        indefinite: "ein Fluss", negation: "kein Fluss",
        meaning: "dòng sông", category: "Địa điểm trong Thành phố & Giao thông Chỉ đường (In der Stadt & Wegbeschreibung - Bài 8)",
        rule: "Danh từ giống đực (der), số nhiều biến âm u -> ü và thêm -e (die Flüsse).",
        example: "Die Spree ist ein bekannter Fluss in Berlin.",
        example_vi: "Spree là một dòng sông nổi tiếng ở Berlin."
    },
    {
        word: "Fußgänger", article: "der", gender: "der", plural: "die Fußgänger",
        indefinite: "ein Fußgänger", negation: "kein Fußgänger",
        meaning: "người đi bộ", category: "Địa điểm trong Thành phố & Giao thông Chỉ đường (In der Stadt & Wegbeschreibung - Bài 8)",
        rule: "Hậu tố -er chỉ người mang giống đực (der), giữ nguyên ở số nhiều (die Fußgänger).",
        example: "An der Kreuzung müssen Fußgänger auf die Ampel achten.",
        example_vi: "Tại ngã tư người đi bộ phải chú ý đến đèn giao thông."
    },
    {
        word: "Haltestelle", article: "die", gender: "die", plural: "die Haltestellen",
        indefinite: "eine Haltestelle", negation: "keine Haltestelle",
        meaning: "trạm dừng, điểm đỗ xe buýt / tàu", category: "Địa điểm trong Thành phố & Giao thông Chỉ đường (In der Stadt & Wegbeschreibung - Bài 8)",
        rule: "Danh từ ghép giống cái (die Stelle), số nhiều thêm -n (die Haltestellen).",
        example: "Der Bus hält an der nächsten Haltestelle.",
        example_vi: "Chiếc xe buýt dừng lại ở trạm dừng tiếp theo."
    },
    {
        word: "Ticket", article: "das", gender: "das", plural: "die Tickets",
        indefinite: "ein Ticket", negation: "kein Ticket",
        meaning: "vé (xe buýt, tàu hỏa, tham quan)", category: "Địa điểm trong Thành phố & Giao thông Chỉ đường (In der Stadt & Wegbeschreibung - Bài 8)",
        rule: "Từ vay mượn giống trung (das), số nhiều thêm -s (die Tickets).",
        example: "Sie kauft ein Ticket für die Stadtrundfahrt.",
        example_vi: "Cô ấy mua một chiếc vé cho chuyến tham quan thành phố."
    },
    {
        word: "Zentrum", article: "das", gender: "das", plural: "die Zentren",
        indefinite: "ein Zentrum", negation: "kein Zentrum",
        meaning: "trung tâm thành phố", category: "Địa điểm trong Thành phố & Giao thông Chỉ đường (In der Stadt & Wegbeschreibung - Bài 8)",
        rule: "Hậu tố -um đổi thành -en ở số nhiều: die Zentren. Giống trung (das). Đi tới trung tâm: ins Zentrum.",
        example: "Die Museumsinsel liegt direkt im Zentrum von Berlin.",
        example_vi: "Đảo Bảo tàng nằm ngay tại trung tâm của Berlin."
    },
    {
        word: "Wald", article: "der", gender: "der", plural: "die Wälder",
        indefinite: "ein Wald", negation: "kein Wald",
        meaning: "rừng", category: "Thiên nhiên & Điểm đến Du lịch (Natur & Reiseziele - Bài 9)",
        rule: "Danh từ đơn âm tiết giống đực, số nhiều biến âm a -> ä và thêm đuôi -er (die Wälder).",
        example: "Wir machen ein Picknick im Wald.",
        example_vi: "Chúng tôi dã ngoại trong rừng."
    },
    {
        word: "Berg", article: "der", gender: "der", plural: "die Berge",
        indefinite: "ein Berg", negation: "kein Berg",
        meaning: "núi", category: "Thiên nhiên & Điểm đến Du lịch (Natur & Reiseziele - Bài 9)",
        rule: "Danh từ giống đực chỉ địa hình đồi núi, số nhiều thêm -e (die Berge).",
        example: "Im Winter liegt auf dem Berg viel Schnee.",
        example_vi: "Vào mùa đông trên núi có nhiều tuyết."
    },
    {
        word: "See", article: "der", gender: "der", plural: "die Seen",
        indefinite: "ein See", negation: "kein See",
        meaning: "hồ", category: "Thiên nhiên & Điểm đến Du lịch (Natur & Reiseziele - Bài 9)",
        rule: "Phân biệt der See (hồ nước) và die See (biển). Số nhiều thêm -n (die Seen).",
        example: "Der See ist morgens ganz ruhig.",
        example_vi: "Buổi sáng hồ hoàn toàn yên tĩnh."
    },
    {
        word: "Strand", article: "der", gender: "der", plural: "die Strände",
        indefinite: "ein Strand", negation: "kein Strand",
        meaning: "bãi biển", category: "Thiên nhiên & Điểm đến Du lịch (Natur & Reiseziele - Bài 9)",
        rule: "Số nhiều biến âm a -> ä và thêm đuôi -e (die Strände).",
        example: "Die Kinder spielen am Strand.",
        example_vi: "Những đứa trẻ chơi ở bãi biển."
    },
    {
        word: "Bummel", article: "der", gender: "der", plural: "die Bummel",
        indefinite: "ein Bummel", negation: "kein Bummel",
        meaning: "cuộc đi dạo (phố)", category: "Thiên nhiên & Điểm đến Du lịch (Natur & Reiseziele - Bài 9)",
        rule: "Danh từ giống đực đuôi -el, số nhiều giữ nguyên hình thức.",
        example: "Nach dem Essen machen wir einen Bummel durch die Stadt.",
        example_vi: "Sau bữa ăn chúng tôi đi dạo quanh thành phố."
    },
    {
        word: "Urlaub", article: "der", gender: "der", plural: "die Urlaube",
        indefinite: "ein Urlaub", negation: "kein Urlaub",
        meaning: "kỳ nghỉ", category: "Thiên nhiên & Điểm đến Du lịch (Natur & Reiseziele - Bài 9)",
        rule: "Khác với die Ferien (kỳ nghỉ học sinh), der Urlaub dành cho người đi làm. Số nhiều: die Urlaube.",
        example: "Mein Urlaub war leider zu kurz.",
        example_vi: "Kỳ nghỉ của tôi tiếc là quá ngắn."
    },
    {
        word: "Reiseführer", article: "der", gender: "der", plural: "die Reiseführer",
        indefinite: "ein Reiseführer", negation: "kein Reiseführer",
        meaning: "sách hướng dẫn du lịch; hướng dẫn viên", category: "Thiên nhiên & Điểm đến Du lịch (Natur & Reiseziele - Bài 9)",
        rule: "Danh từ ghép lấy giống từ cuối der Führer. Mang cả 2 nghĩa: cuốn sách hướng dẫn và người hướng dẫn viên.",
        example: "Der Reiseführer hat viele Tipps für Wien.",
        example_vi: "Cuốn sách hướng dẫn có nhiều mẹo cho Wien."
    },
    {
        word: "Sonnenuntergang", article: "der", gender: "der", plural: "die Sonnenuntergänge",
        indefinite: "ein Sonnenuntergang", negation: "kein Sonnenuntergang",
        meaning: "hoàng hôn", category: "Thiên nhiên & Điểm đến Du lịch (Natur & Reiseziele - Bài 9)",
        rule: "Ghép từ die Sonne + der Untergang -> mang giống đực der. Số nhiều: die Sonnenuntergänge.",
        example: "Am Meer ist der Sonnenuntergang besonders schön.",
        example_vi: "Bên biển hoàng hôn đặc biệt đẹp."
    },
    {
        word: "Ausflug", article: "der", gender: "der", plural: "die Ausflüge",
        indefinite: "ein Ausflug", negation: "kein Ausflug",
        meaning: "chuyến đi chơi trong ngày", category: "Thiên nhiên & Điểm đến Du lịch (Natur & Reiseziele - Bài 9)",
        rule: "Chuyến dã ngoại ngắn ngày, số nhiều biến âm u -> ü (die Ausflüge).",
        example: "Am Sonntag machen wir einen Ausflug.",
        example_vi: "Chủ nhật chúng tôi đi chơi một chuyến."
    },
    {
        word: "Campingplatz", article: "der", gender: "der", plural: "die Campingplätze",
        indefinite: "ein Campingplatz", negation: "kein Campingplatz",
        meaning: "khu cắm trại", category: "Thiên nhiên & Điểm đến Du lịch (Natur & Reiseziele - Bài 9)",
        rule: "Ghép lấy giống theo der Platz (quảng trường/khu đất). Số nhiều: die Campingplätze.",
        example: "Auf dem Campingplatz stehen viele Zelte.",
        example_vi: "Trên khu cắm trại có nhiều lều."
    },
    {
        word: "Altstadt", article: "die", gender: "die", plural: "die Altstädte",
        indefinite: "eine Altstadt", negation: "keine Altstadt",
        meaning: "phố cổ", category: "Thiên nhiên & Điểm đến Du lịch (Natur & Reiseziele - Bài 9)",
        rule: "Ghép từ alt + die Stadt -> mang giống cái die. Số nhiều: die Altstädte.",
        example: "Die Altstadt von Hội An ist sehr schön.",
        example_vi: "Phố cổ Hội An rất đẹp."
    },
    {
        word: "Insel", article: "die", gender: "die", plural: "die Inseln",
        indefinite: "eine Insel", negation: "keine Insel",
        meaning: "hòn đảo", category: "Thiên nhiên & Điểm đến Du lịch (Natur & Reiseziele - Bài 9)",
        rule: "Danh từ giống cái kết thúc bằng -el, số nhiều thêm -n (die Inseln). Thường đi với giới từ auf der Insel.",
        example: "Auf der Insel gibt es keine Autos.",
        example_vi: "Trên đảo không có ô tô."
    },
    {
        word: "Sonne", article: "die", gender: "die", plural: "die Sonnen",
        indefinite: "eine Sonne", negation: "keine Sonne",
        meaning: "mặt trời", category: "Thiên nhiên & Điểm đến Du lịch (Natur & Reiseziele - Bài 9)",
        rule: "Danh từ kết thúc bằng -e thường mang giống cái die. Số nhiều: die Sonnen.",
        example: "Die Sonne scheint den ganzen Tag.",
        example_vi: "Mặt trời chiếu sáng cả ngày."
    },
    {
        word: "Alpen", article: "die", gender: "die", plural: "die Alpen",
        indefinite: "–", negation: "keine Alpen",
        meaning: "dãy An-pơ (Alps)", category: "Thiên nhiên & Điểm đến Du lịch (Natur & Reiseziele - Bài 9)",
        rule: "Danh từ chỉ tồn tại ở dạng số nhiều (Pluraletantum): in den Alpen.",
        example: "Im Winter fahren viele Touristen in die Alpen.",
        example_vi: "Vào mùa đông nhiều khách du lịch đi lên dãy Alps."
    },
    {
        word: "Besichtigung", article: "die", gender: "die", plural: "die Besichtigungen",
        indefinite: "eine Besichtigung", negation: "keine Besichtigung",
        meaning: "sự tham quan, buổi tham quan", category: "Thiên nhiên & Điểm đến Du lịch (Natur & Reiseziele - Bài 9)",
        rule: "Danh từ có hậu tố -ung luôn luôn mang giống cái (die), số nhiều thêm -en.",
        example: "Die Besichtigung des Schlosses dauert eine Stunde.",
        example_vi: "Buổi tham quan lâu đài kéo dài một giờ."
    },
    {
        word: "Radtour", article: "die", gender: "die", plural: "die Radtouren",
        indefinite: "eine Radtour", negation: "keine Radtour",
        meaning: "chuyến đạp xe", category: "Thiên nhiên & Điểm đến Du lịch (Natur & Reiseziele - Bài 9)",
        rule: "Ghép từ das Rad + die Tour -> mang giống cái die. Số nhiều: die Radtouren.",
        example: "Die Radtour war sehr anstrengend.",
        example_vi: "Chuyến đạp xe rất mệt."
    },
    {
        word: "Reise", article: "die", gender: "die", plural: "die Reisen",
        indefinite: "eine Reise", negation: "keine Reise",
        meaning: "chuyến du lịch, chuyến đi", category: "Thiên nhiên & Điểm đến Du lịch (Natur & Reiseziele - Bài 9)",
        rule: "Danh từ giống cái kết thúc bằng -e, số nhiều thêm -n (die Reisen).",
        example: "Die Reise nach Wien dauert vier Stunden.",
        example_vi: "Chuyến đi đến Wien mất bốn tiếng."
    },
    {
        word: "Landschaft", article: "die", gender: "die", plural: "die Landschaften",
        indefinite: "eine Landschaft", negation: "keine Landschaft",
        meaning: "phong cảnh, cảnh quan", category: "Thiên nhiên & Điểm đến Du lịch (Natur & Reiseziele - Bài 9)",
        rule: "Hậu tố -schaft luôn luôn mang giống cái (die), số nhiều thêm -en.",
        example: "Die Landschaft in den Bergen ist wunderschön.",
        example_vi: "Phong cảnh trên núi tuyệt đẹp."
    },
    {
        word: "Küste", article: "die", gender: "die", plural: "die Küsten",
        indefinite: "eine Küste", negation: "keine Küste",
        meaning: "bờ biển", category: "Thiên nhiên & Điểm đến Du lịch (Natur & Reiseziele - Bài 9)",
        rule: "Danh từ giống cái kết thúc bằng -e, số nhiều thêm -n (die Küsten).",
        example: "Wir fahren mit dem Bus die Küste entlang.",
        example_vi: "Chúng tôi đi xe buýt dọc theo bờ biển."
    },
    {
        word: "Pause", article: "die", gender: "die", plural: "die Pausen",
        indefinite: "eine Pause", negation: "keine Pause",
        meaning: "giờ nghỉ, sự nghỉ ngơi", category: "Thiên nhiên & Điểm đến Du lịch (Natur & Reiseziele - Bài 9)",
        rule: "Đi kèm cụm cố định eine Pause machen. Số nhiều: die Pausen.",
        example: "Wir machen eine Pause am See.",
        example_vi: "Chúng tôi nghỉ một lát bên hồ."
    },
    {
        word: "Meer", article: "das", gender: "das", plural: "die Meere",
        indefinite: "ein Meer", negation: "kein Meer",
        meaning: "biển", category: "Thiên nhiên & Điểm đến Du lịch (Natur & Reiseziele - Bài 9)",
        rule: "Danh từ giống trung das Meer, số nhiều thêm -e (die Meere). Thường đi với am Meer.",
        example: "Das Meer ist heute sehr ruhig.",
        example_vi: "Hôm nay biển rất lặng."
    },
    {
        word: "Reiseland", article: "das", gender: "das", plural: "die Reiseländer",
        indefinite: "ein Reiseland", negation: "kein Reiseland",
        meaning: "quốc gia du lịch", category: "Thiên nhiên & Điểm đến Du lịch (Natur & Reiseziele - Bài 9)",
        rule: "Ghép lấy giống theo từ cuối das Land. Số nhiều: die Reiseländer.",
        example: "Vietnam ist ein beliebtes Reiseland.",
        example_vi: "Việt Nam là một quốc gia du lịch được ưa chuộng."
    },
    {
        word: "Reiseziel", article: "das", gender: "das", plural: "die Reiseziele",
        indefinite: "ein Reiseziel", negation: "kein Reiseziel",
        meaning: "điểm đến du lịch", category: "Thiên nhiên & Điểm đến Du lịch (Natur & Reiseziele - Bài 9)",
        rule: "Ghép lấy giống theo từ cuối das Ziel. Số nhiều: die Reiseziele.",
        example: "Unser Reiseziel ist die Insel Cát Bà.",
        example_vi: "Điểm đến của chúng tôi là đảo Cát Bà."
    },
    {
        word: "Wetter", article: "das", gender: "das", plural: "–",
        indefinite: "ein Wetter", negation: "kein Wetter",
        meaning: "thời tiết", category: "Kỳ nghỉ: Chỗ ở, Phương tiện, Hành lý & Thời tiết (Urlaub - Bài 9)",
        rule: "Danh từ giống trung chỉ tồn tại ở số ít (Singularetantum): das Wetter.",
        example: "Das Wetter ist heute wunderbar.",
        example_vi: "Hôm nay thời tiết tuyệt vời."
    },
    {
        word: "Essen", article: "das", gender: "das", plural: "die Essen",
        indefinite: "ein Essen", negation: "kein Essen",
        meaning: "đồ ăn, bữa ăn", category: "Kỳ nghỉ: Chỗ ở, Phương tiện, Hành lý & Thời tiết (Urlaub - Bài 9)",
        rule: "Danh từ hóa từ động từ nguyên mẫu eten -> luôn mang giống trung das Essen.",
        example: "Das Essen im Hotel war sehr gut.",
        example_vi: "Đồ ăn ở khách sạn rất ngon."
    },
    {
        word: "Dorf", article: "das", gender: "das", plural: "die Dörfer",
        indefinite: "ein Dorf", negation: "kein Dorf",
        meaning: "làng", category: "Kỳ nghỉ: Chỗ ở, Phương tiện, Hành lý & Thời tiết (Urlaub - Bài 9)",
        rule: "Danh từ giống trung das Dorf, số nhiều biến âm o -> ö và thêm -er (die Dörfer).",
        example: "Mein Opa wohnt in einem kleinen Dorf.",
        example_vi: "Ông tôi sống trong một ngôi làng nhỏ."
    },
    {
        word: "Picknick", article: "das", gender: "das", plural: "die Picknicks",
        indefinite: "ein Picknick", negation: "kein Picknick",
        meaning: "buổi dã ngoại ăn ngoài trời", category: "Kỳ nghỉ: Chỗ ở, Phương tiện, Hành lý & Thời tiết (Urlaub - Bài 9)",
        rule: "Cụm Kollokation cố định: ein Picknick machen. Số nhiều: die Picknicks.",
        example: "Das Picknick am Fluss war schön.",
        example_vi: "Buổi dã ngoại bên sông thật đẹp."
    },
    {
        word: "Kloster", article: "das", gender: "das", plural: "die Klöster",
        indefinite: "ein Kloster", negation: "kein Kloster",
        meaning: "tu viện", category: "Kỳ nghỉ: Chỗ ở, Phương tiện, Hành lý & Thời tiết (Urlaub - Bài 9)",
        rule: "Danh từ giống trung das Kloster, số nhiều biến âm o -> ö (die Klöster).",
        example: "Das Kloster ist über fünfhundert Jahre alt.",
        example_vi: "Tu viện đã hơn năm trăm năm tuổi."
    },
    {
        word: "Zelt", article: "das", gender: "das", plural: "die Zelte",
        indefinite: "ein Zelt", negation: "kein Zelt",
        meaning: "cái lều", category: "Kỳ nghỉ: Chỗ ở, Phương tiện, Hành lý & Thời tiết (Urlaub - Bài 9)",
        rule: "Danh từ giống trung das Zelt, số nhiều thêm -e (die Zelte). Cụm im Zelt übernachten.",
        example: "Unser Zelt ist sehr klein.",
        example_vi: "Lều của chúng tôi rất nhỏ."
    },
    {
        word: "Foto", article: "das", gender: "das", plural: "die Fotos",
        indefinite: "ein Foto", negation: "kein Foto",
        meaning: "bức ảnh", category: "Kỳ nghỉ: Chỗ ở, Phương tiện, Hành lý & Thời tiết (Urlaub - Bài 9)",
        rule: "Từ mượn quốc tế, số nhiều thêm -s (die Fotos). Cụm Fotos machen.",
        example: "Auf dem Foto sieht man die ganze Familie.",
        example_vi: "Trong bức ảnh có thể thấy cả gia đình."
    },
    {
        word: "Souvenir", article: "das", gender: "das", plural: "die Souvenirs",
        indefinite: "ein Souvenir", negation: "kein Souvenir",
        meaning: "quà lưu niệm", category: "Kỳ nghỉ: Chỗ ở, Phương tiện, Hành lý & Thời tiết (Urlaub - Bài 9)",
        rule: "Từ mượn tiếng Pháp, mang giống trung das Souvenir, số nhiều thêm -s.",
        example: "Ich kaufe ein Souvenir für meine Mutter.",
        example_vi: "Tôi mua một món quà lưu niệm cho mẹ."
    },
    {
        word: "Gepäck", article: "das", gender: "das", plural: "–",
        indefinite: "ein Gepäck", negation: "kein Gepäck",
        meaning: "hành lý", category: "Kỳ nghỉ: Chỗ ở, Phương tiện, Hành lý & Thời tiết (Urlaub - Bài 9)",
        rule: "Danh từ giống trung chỉ tồn tại ở dạng số ít: das Gepäck.",
        example: "Das Gepäck ist sehr schwer.",
        example_vi: "Hành lý rất nặng."
    },
    {
        word: "Frühstück", article: "das", gender: "das", plural: "die Frühstücke",
        indefinite: "ein Frühstück", negation: "kein Frühstück",
        meaning: "bữa sáng", category: "Kỳ nghỉ: Chỗ ở, Phương tiện, Hành lý & Thời tiết (Urlaub - Bài 9)",
        rule: "Ghép từ früh + das Stück -> mang giống trung das Frühstück.",
        example: "Das Frühstück gibt es von sieben bis zehn Uhr.",
        example_vi: "Bữa sáng có từ bảy đến mười giờ."
    },
    {
        word: "Koffer", article: "der", gender: "der", plural: "die Koffer",
        indefinite: "ein Koffer", negation: "kein Koffer",
        meaning: "vali", category: "Kỳ nghỉ: Chỗ ở, Phương tiện, Hành lý & Thời tiết (Urlaub - Bài 9)",
        rule: "Danh từ giống đực kết thúc -er, số nhiều giữ nguyên (die Koffer). Cụm den Koffer packen.",
        example: "Mein Koffer ist rot.",
        example_vi: "Vali của tôi màu đỏ."
    },
    {
        word: "Rucksack", article: "der", gender: "der", plural: "die Rucksäcke",
        indefinite: "ein Rucksack", negation: "kein Rucksack",
        meaning: "ba lô", category: "Kỳ nghỉ: Chỗ ở, Phương tiện, Hành lý & Thời tiết (Urlaub - Bài 9)",
        rule: "Ghép từ der Rücken (lưng) + der Sack (bao tải). Số nhiều biến âm: die Rucksäcke.",
        example: "Im Rucksack sind Wasser und Obst.",
        example_vi: "Trong ba lô có nước và trái cây."
    },
    {
        word: "Reisepass", article: "der", gender: "der", plural: "die Reisepässe",
        indefinite: "ein Reisepass", negation: "kein Reisepass",
        meaning: "hộ chiếu", category: "Kỳ nghỉ: Chỗ ở, Phương tiện, Hành lý & Thời tiết (Urlaub - Bài 9)",
        rule: "Ghép từ die Reise + der Pass -> lấy giống theo der Pass. Số nhiều: die Reisepässe.",
        example: "Ohne Reisepass kann man nicht fliegen.",
        example_vi: "Không có hộ chiếu thì không thể bay."
    },
    {
        word: "Regen", article: "der", gender: "der", plural: "–",
        indefinite: "ein Regen", negation: "kein Regen",
        meaning: "mưa, cơn mưa", category: "Kỳ nghỉ: Chỗ ở, Phương tiện, Hành lý & Thời tiết (Urlaub - Bài 9)",
        rule: "Danh từ giống đực chỉ thời tiết, chỉ có số ít (der Regen).",
        example: "Der Regen hört am Abend auf.",
        example_vi: "Cơn mưa tạnh vào buổi tối."
    },
    {
        word: "Gast", article: "der", gender: "der", plural: "die Gäste",
        indefinite: "ein Gast", negation: "kein Gast",
        meaning: "khách", category: "Kỳ nghỉ: Chỗ ở, Phương tiện, Hành lý & Thời tiết (Urlaub - Bài 9)",
        rule: "Danh từ giống đực, số nhiều biến âm a -> ä và thêm đuôi -e (die Gäste).",
        example: "Die Gäste frühstücken auf der Terrasse.",
        example_vi: "Các vị khách ăn sáng trên sân thượng."
    },
    {
        word: "Pension", article: "die", gender: "die", plural: "die Pensionen",
        indefinite: "eine Pension", negation: "keine Pension",
        meaning: "nhà nghỉ (nhỏ)", category: "Kỳ nghỉ: Chỗ ở, Phương tiện, Hành lý & Thời tiết (Urlaub - Bài 9)",
        rule: "Hậu tố -ion luôn luôn mang giống cái (die), số nhiều thêm -en (die Pensionen).",
        example: "Die Pension ist klein, aber gemütlich.",
        example_vi: "Nhà nghỉ nhỏ nhưng ấm cúng."
    },
    {
        word: "Jugendherberge", article: "die", gender: "die", plural: "die Jugendherbergen",
        indefinite: "eine Jugendherberge", negation: "keine Jugendherberge",
        meaning: "nhà trọ thanh niên (hostel)", category: "Kỳ nghỉ: Chỗ ở, Phương tiện, Hành lý & Thời tiết (Urlaub - Bài 9)",
        rule: "Danh từ giống cái kết thúc bằng -e, số nhiều thêm -n (die Jugendherbergen).",
        example: "In der Jugendherberge schlafen viele junge Leute.",
        example_vi: "Trong nhà trọ thanh niên có nhiều người trẻ ngủ lại."
    },
    {
        word: "Fahrkarte", article: "die", gender: "die", plural: "die Fahrkarten",
        indefinite: "eine Fahrkarte", negation: "keine Fahrkarte",
        meaning: "vé tàu / xe", category: "Kỳ nghỉ: Chỗ ở, Phương tiện, Hành lý & Thời tiết (Urlaub - Bài 9)",
        rule: "Ghép từ fahren + die Karte -> die Fahrkarte. Số nhiều: die Fahrkarten.",
        example: "Ich brauche eine Fahrkarte nach Hamburg.",
        example_vi: "Tôi cần một vé đi Hamburg."
    },
    {
        word: "Rechnung", article: "die", gender: "die", plural: "die Rechnungen",
        indefinite: "eine Rechnung", negation: "keine Rechnung",
        meaning: "hóa đơn", category: "Kỳ nghỉ: Chỗ ở, Phương tiện, Hành lý & Thời tiết (Urlaub - Bài 9)",
        rule: "Hậu tố -ung luôn luôn mang giống cái (die), số nhiều thêm -en. Cụm die Rechnung bezahlen.",
        example: "Die Rechnung für das Zimmer ist hoch.",
        example_vi: "Hóa đơn tiền phòng khá cao."
    },
    {
        word: "Postkarte", article: "die", gender: "die", plural: "die Postkarten",
        indefinite: "eine Postkarte", negation: "keine Postkarte",
        meaning: "bưu thiếp", category: "Kỳ nghỉ: Chỗ ở, Phương tiện, Hành lý & Thời tiết (Urlaub - Bài 9)",
        rule: "Ghép từ die Post + die Karte -> die Postkarte. Cụm eine Postkarte schreiben.",
        example: "Ich schreibe meiner Oma eine Postkarte.",
        example_vi: "Tôi viết một tấm bưu thiếp cho bà."
    },
    // --- DANH TỪ BÀI 10: ESSEN UND TRINKEN (ẨM THỰC, SO SÁNH & MUA SẮM) ---
    // --- CHỦ ĐỀ A: LEBENSMITTEL (RAU CỦ, TRÁI CÂY, THỊT & CÁ) ---
    {
        word: "Käse", article: "der", gender: "der", plural: "die Käse",
        indefinite: "ein Käse", negation: "kein Käse",
        meaning: "phô mai", category: "Lebensmittel - Bài 10",
        rule: "Ngoại lệ đuôi -e nhưng mang giống đực (der). Số nhiều die Käse.",
        example: "Der Käse aus der Schweiz schmeckt sehr gut.",
        example_vi: "Phô mai từ Thụy Sĩ rất ngon."
    },
    {
        word: "Kuchen", article: "der", gender: "der", plural: "die Kuchen",
        indefinite: "ein Kuchen", negation: "kein Kuchen",
        meaning: "bánh ngọt", category: "Lebensmittel - Bài 10",
        rule: "Danh từ kết thúc bằng -en giữ nguyên ở số nhiều: die Kuchen.",
        example: "Meine Oma backt am Sonntag einen Kuchen.",
        example_vi: "Bà tôi nướng bánh ngọt vào Chủ nhật."
    },
    {
        word: "Apfel", article: "der", gender: "der", plural: "die Äpfel",
        indefinite: "ein Apfel", negation: "kein Apfel",
        meaning: "quả táo", category: "Lebensmittel - Bài 10",
        rule: "Số nhiều biến âm a -> ä (die Äpfel).",
        example: "Ein Apfel am Tag ist gesund.",
        example_vi: "Mỗi ngày một quả táo thì tốt cho sức khỏe."
    },
    {
        word: "Fisch", article: "der", gender: "der", plural: "die Fische",
        indefinite: "ein Fisch", negation: "kein Fisch",
        meaning: "cá", category: "Lebensmittel - Bài 10",
        rule: "Danh từ giống đực đơn âm tiết, số nhiều thêm -e (die Fische).",
        example: "Am Freitag gibt es Fisch mit Reis.",
        example_vi: "Thứ Sáu có cá với cơm."
    },
    {
        word: "Salat", article: "der", gender: "der", plural: "die Salate",
        indefinite: "ein Salat", negation: "kein Salat",
        meaning: "xà lách; món salad", category: "Lebensmittel - Bài 10",
        rule: "Danh từ giống đực, số nhiều thêm -e (die Salate).",
        example: "Zum Mittagessen esse ich einen Salat.",
        example_vi: "Vào bữa trưa tôi ăn một món salad."
    },
    {
        word: "Schinken", article: "der", gender: "der", plural: "die Schinken",
        indefinite: "ein Schinken", negation: "kein Schinken",
        meaning: "thịt xông khói, giăm bông", category: "Lebensmittel - Bài 10",
        rule: "Danh từ đuôi -en giữ nguyên ở số nhiều: die Schinken.",
        example: "Das Brötchen mit Schinken ist lecker.",
        example_vi: "Chiếc bánh mì kẹp giăm bông rất ngon."
    },
    {
        word: "Pfeffer", article: "der", gender: "der", plural: "nur Singular",
        indefinite: "Pfeffer", negation: "kein Pfeffer",
        meaning: "tiêu", category: "Lebensmittel - Bài 10",
        rule: "Danh từ không đếm được chỉ gia vị, chỉ dùng ở số ít.",
        example: "Bitte geben Sie mir Salz und Pfeffer.",
        example_vi: "Làm ơn đưa cho tôi muối và tiêu."
    },
    {
        word: "Salami", article: "die", gender: "die", plural: "die Salamis",
        indefinite: "eine Salami", negation: "keine Salami",
        meaning: "xúc xích lên men (salami)", category: "Lebensmittel - Bài 10",
        rule: "Từ mượn gốc Ý mang giống cái (die), số nhiều thêm -s: die Salamis (bảng giảng ghi r. Salami).",
        example: "Ich esse gern ein Brötchen mit Salami.",
        example_vi: "Tôi thích ăn bánh mì kẹp salami."
    },
    {
        word: "Butter", article: "die", gender: "die", plural: "nur Singular",
        indefinite: "Butter", negation: "keine Butter",
        meaning: "bơ", category: "Lebensmittel - Bài 10",
        rule: "Danh từ không đếm được mang giống cái (die), chỉ dùng ở số ít.",
        example: "Zum Frühstück esse ich Brot mit Butter.",
        example_vi: "Vào bữa sáng tôi ăn bánh mì với bơ."
    },
    {
        word: "Kartoffel", article: "die", gender: "die", plural: "die Kartoffeln",
        indefinite: "eine Kartoffel", negation: "keine Kartoffel",
        meaning: "khoai tây", category: "Lebensmittel - Bài 10",
        rule: "Danh từ giống cái kết thúc bằng -el, số nhiều thêm -n: die Kartoffeln.",
        example: "Die Kartoffel ist sehr billig.",
        example_vi: "Khoai tây rất rẻ."
    },
    {
        word: "Tomate", article: "die", gender: "die", plural: "die Tomaten",
        indefinite: "eine Tomate", negation: "keine Tomate",
        meaning: "cà chua", category: "Lebensmittel - Bài 10",
        rule: "Rau củ quả đuôi -e mang giống cái (die), số nhiều thêm -n: die Tomaten.",
        example: "Die Tomate ist rot und frisch.",
        example_vi: "Quả cà chua đỏ và tươi."
    },
    {
        word: "Möhre", article: "die", gender: "die", plural: "die Möhren",
        indefinite: "eine Möhre", negation: "keine Möhre",
        meaning: "cà rốt", category: "Lebensmittel - Bài 10",
        rule: "Rau củ đuôi -e mang giống cái (die), số nhiều thêm -n: die Möhren (= die Karotte).",
        example: "Ich schneide eine Möhre für die Suppe.",
        example_vi: "Tôi thái một củ cà rốt cho món súp."
    },
    {
        word: "Erdbeere", article: "die", gender: "die", plural: "die Erdbeeren",
        indefinite: "eine Erdbeere", negation: "keine Erdbeere",
        meaning: "dâu tây", category: "Lebensmittel - Bài 10",
        rule: "Tên các loại quả mọng (-beere) luôn mang giống cái (die), số nhiều thêm -n: die Erdbeeren.",
        example: "Die Erdbeere ist süß und rot.",
        example_vi: "Quả dâu tây ngọt và đỏ."
    },
    {
        word: "Banane", article: "die", gender: "die", plural: "die Bananen",
        indefinite: "eine Banane", negation: "keine Banane",
        meaning: "quả chuối", category: "Lebensmittel - Bài 10",
        rule: "Hoa quả đuôi -e mang giống cái (die), số nhiều thêm -n: die Bananen.",
        example: "Die Banane ist gelb.",
        example_vi: "Quả chuối màu vàng."
    },
    {
        word: "Orange", article: "die", gender: "die", plural: "die Orangen",
        indefinite: "eine Orange", negation: "keine Orange",
        meaning: "quả cam", category: "Lebensmittel - Bài 10",
        rule: "Hoa quả đuôi -e mang giống cái (die), số nhiều thêm -n: die Orangen.",
        example: "Eine Orange hat viel Vitamin C.",
        example_vi: "Một quả cam có nhiều vitamin C."
    },
    {
        word: "Wurst", article: "die", gender: "die", plural: "die Würste",
        indefinite: "eine Wurst", negation: "keine Wurst",
        meaning: "xúc xích", category: "Lebensmittel - Bài 10",
        rule: "Danh từ giống cái, số nhiều biến âm u -> ü và thêm -e: die Würste.",
        example: "In Deutschland isst man gern Wurst.",
        example_vi: "Ở Đức người ta thích ăn xúc xích."
    },
    {
        word: "Birne", article: "die", gender: "die", plural: "die Birnen",
        indefinite: "eine Birne", negation: "keine Birne",
        meaning: "quả lê", category: "Lebensmittel - Bài 10",
        rule: "Hoa quả đuôi -e mang giống cái (die), số nhiều thêm -n: die Birnen.",
        example: "Die Birne schmeckt süß.",
        example_vi: "Quả lê có vị ngọt."
    },
    {
        word: "Nudel", article: "die", gender: "die", plural: "die Nudeln",
        indefinite: "eine Nudel", negation: "keine Nudel",
        meaning: "sợi mì, mì", category: "Lebensmittel - Bài 10",
        rule: "Danh từ giống cái đuôi -el, số nhiều thêm -n: die Nudeln.",
        example: "Zum Abendessen koche ich Nudeln.",
        example_vi: "Bữa tối tôi nấu mì."
    },
    {
        word: "Paprika", article: "die", gender: "die", plural: "die Paprikas",
        indefinite: "eine Paprika", negation: "keine Paprika",
        meaning: "ớt chuông", category: "Lebensmittel - Bài 10",
        rule: "Danh từ chỉ rau củ mượn từ nước ngoài mang giống cái (die), số nhiều thêm -s: die Paprikas.",
        example: "Die Paprika ist heute billig.",
        example_vi: "Ớt chuông hôm nay rẻ."
    },
    {
        word: "Ananas", article: "die", gender: "die", plural: "die Ananas",
        indefinite: "eine Ananas", negation: "keine Ananas",
        meaning: "quả dứa", category: "Lebensmittel - Bài 10",
        rule: "Hoa quả mang giống cái (die), số nhiều giữ nguyên hoặc thêm -se: die Ananas.",
        example: "Die Ananas aus Vietnam ist sehr süß.",
        example_vi: "Dứa từ Việt Nam rất ngọt."
    },
    {
        word: "Zwiebel", article: "die", gender: "die", plural: "die Zwiebeln",
        indefinite: "eine Zwiebel", negation: "keine Zwiebel",
        meaning: "hành tây", category: "Lebensmittel - Bài 10",
        rule: "Rau củ đuôi -el mang giống cái (die), số nhiều thêm -n: die Zwiebeln.",
        example: "Ich brauche eine Zwiebel für den Salat.",
        example_vi: "Tôi cần một củ hành tây cho món salad."
    },
    {
        word: "Brot", article: "das", gender: "das", plural: "die Brote",
        indefinite: "ein Brot", negation: "kein Brot",
        meaning: "bánh mì", category: "Lebensmittel - Bài 10",
        rule: "Danh từ giống trung (das), số nhiều thêm -e: die Brote.",
        example: "Das Brot ist noch warm.",
        example_vi: "Bánh mì vẫn còn ấm."
    },
    {
        word: "Hähnchen", article: "das", gender: "das", plural: "die Hähnchen",
        indefinite: "ein Hähnchen", negation: "kein Hähnchen",
        meaning: "thịt gà", category: "Lebensmittel - Bài 10",
        rule: "Hậu tố giảm nhẹ -chen luôn luôn mang giống trung (das), số nhiều giữ nguyên.",
        example: "Wir essen heute Hähnchen mit Reis.",
        example_vi: "Hôm nay chúng tôi ăn thịt gà với cơm."
    },
    {
        word: "Ei", article: "das", gender: "das", plural: "die Eier",
        indefinite: "ein Ei", negation: "kein Ei",
        meaning: "quả trứng", category: "Lebensmittel - Bài 10",
        rule: "Danh từ giống trung (das), số nhiều thêm -er: die Eier.",
        example: "Zum Frühstück esse ich ein Ei.",
        example_vi: "Vào bữa sáng tôi ăn một quả trứng."
    },
    {
        word: "Fleisch", article: "das", gender: "das", plural: "nur Singular",
        indefinite: "Fleisch", negation: "kein Fleisch",
        meaning: "thịt", category: "Lebensmittel - Bài 10",
        rule: "Danh từ không đếm được chỉ thực phẩm, mang giống trung (das), chỉ dùng ở số ít.",
        example: "Mein Bruder isst kein Fleisch.",
        example_vi: "Anh trai tôi không ăn thịt."
    },

    // --- CHỦ ĐỀ B: EINKAUFEN (ĐỒ UỐNG, ĐƠN VỊ, CỬA HÀNG & MÓN ĂN) ---
    {
        word: "Reis", article: "der", gender: "der", plural: "nur Singular",
        indefinite: "Reis", negation: "kein Reis",
        meaning: "gạo, cơm", category: "Einkaufen - Bài 10",
        rule: "Chuẩn từ điển Đức: der Reis (giống đực, chỉ số ít, không dùng mạo từ bất định).",
        example: "In Vietnam isst man jeden Tag Reis.",
        example_vi: "Ở Việt Nam người ta ăn cơm mỗi ngày."
    },
    {
        word: "Preis", article: "der", gender: "der", plural: "die Preise",
        indefinite: "ein Preis", negation: "kein Preis",
        meaning: "giá cả", category: "Einkaufen - Bài 10",
        rule: "Danh từ giống đực (der), số nhiều thêm -e: die Preise.",
        example: "Der Preis für den Käse ist hoch.",
        example_vi: "Giá của loại phô mai này cao."
    },
    {
        word: "Liter", article: "der", gender: "der", plural: "die Liter",
        indefinite: "ein Liter", negation: "kein Liter",
        meaning: "lít", category: "Einkaufen - Bài 10",
        rule: "Đơn vị đo lường giống đực (der), giữ nguyên số ít sau số đếm: zwei Liter Milch.",
        example: "Ich kaufe zwei Liter Milch.",
        example_vi: "Tôi mua hai lít sữa."
    },
    {
        word: "Saft", article: "der", gender: "der", plural: "die Säfte",
        indefinite: "ein Saft", negation: "kein Saft",
        meaning: "nước ép", category: "Einkaufen - Bài 10",
        rule: "Danh từ giống đực (der), số nhiều biến âm a -> ä và thêm -e: die Säfte.",
        example: "Zum Frühstück trinke ich ein Glas Saft.",
        example_vi: "Vào bữa sáng tôi uống một ly nước ép."
    },
    {
        word: "Kaffee", article: "der", gender: "der", plural: "die Kaffees",
        indefinite: "ein Kaffee", negation: "kein Kaffee",
        meaning: "cà phê", category: "Einkaufen - Bài 10",
        rule: "Đồ uống giống đực (der), số nhiều die Kaffees (chỉ các ly cà phê).",
        example: "Morgens trinke ich einen Kaffee.",
        example_vi: "Buổi sáng tôi uống một ly cà phê."
    },
    {
        word: "Joghurt", article: "der", gender: "der", plural: "die Joghurts",
        indefinite: "ein Joghurt", negation: "kein Joghurt",
        meaning: "sữa chua", category: "Einkaufen - Bài 10",
        rule: "Chuẩn giao tiếp tiếng Đức dùng der Joghurt, số nhiều thêm -s: die Joghurts.",
        example: "Der Joghurt mit Erdbeeren schmeckt gut.",
        example_vi: "Sữa chua vị dâu tây rất ngon."
    },
    {
        word: "Marmelade", article: "die", gender: "die", plural: "die Marmeladen",
        indefinite: "eine Marmelade", negation: "keine Marmelade",
        meaning: "mứt", category: "Einkaufen - Bài 10",
        rule: "Danh từ đuôi -e mang giống cái (die), số nhiều thêm -n: die Marmeladen.",
        example: "Ich esse gern Brot mit Marmelade.",
        example_vi: "Tôi thích ăn bánh mì với mứt."
    },
    {
        word: "Schokolade", article: "die", gender: "die", plural: "die Schokoladen",
        indefinite: "eine Schokolade", negation: "keine Schokolade",
        meaning: "sô cô la", category: "Einkaufen - Bài 10",
        rule: "Danh từ đuôi -e mang giống cái (die), số nhiều thêm -n: die Schokoladen.",
        example: "Die Schokolade ist sehr süß.",
        example_vi: "Sô cô la rất ngọt."
    },
    {
        word: "Milch", article: "die", gender: "die", plural: "nur Singular",
        indefinite: "Milch", negation: "keine Milch",
        meaning: "sữa", category: "Einkaufen - Bài 10",
        rule: "Danh từ không đếm được mang giống cái (die), chỉ dùng ở số ít.",
        example: "Das Baby trinkt Milch.",
        example_vi: "Em bé uống sữa."
    },
    {
        word: "Cola", article: "die", gender: "die", plural: "die Colas",
        indefinite: "eine Cola", negation: "keine Cola",
        meaning: "nước cô-ca", category: "Einkaufen - Bài 10",
        rule: "Đồ uống ngọt mượn tiếng Anh mang giống cái (die), số nhiều thêm -s: die Colas.",
        example: "Die Cola ist schön kalt.",
        example_vi: "Cô-ca rất lạnh."
    },
    {
        word: "Dose", article: "die", gender: "die", plural: "die Dosen",
        indefinite: "eine Dose", negation: "keine Dose",
        meaning: "lon, hộp", category: "Einkaufen - Bài 10",
        rule: "Đơn vị đóng gói giống cái (die), số nhiều thêm -n: die Dosen (drei Dosen Tomaten).",
        example: "Ich kaufe drei Dosen Tomaten.",
        example_vi: "Tôi mua ba hộp cà chua."
    },
    {
        word: "Flasche", article: "die", gender: "die", plural: "die Flaschen",
        indefinite: "eine Flasche", negation: "keine Flasche",
        meaning: "cái chai", category: "Einkaufen - Bài 10",
        rule: "Đơn vị đóng gói giống cái (die), số nhiều thêm -n: die Flaschen (zwei Flaschen Wasser).",
        example: "Die Flasche Wasser kostet einen Euro.",
        example_vi: "Chai nước giá một euro."
    },
    {
        word: "Tüte", article: "die", gender: "die", plural: "die Tüten",
        indefinite: "eine Tüte", negation: "keine Tüte",
        meaning: "cái túi", category: "Einkaufen - Bài 10",
        rule: "Danh từ giống cái (die), số nhiều thêm -n: die Tüten.",
        example: "Ich brauche eine Tüte für das Obst.",
        example_vi: "Tôi cần một cái túi cho trái cây."
    },
    {
        word: "Bäckerei", article: "die", gender: "die", plural: "die Bäckereien",
        indefinite: "eine Bäckerei", negation: "keine Bäckerei",
        meaning: "tiệm bánh mì", category: "Einkaufen - Bài 10",
        rule: "Hậu tố -ei luôn mang giống cái (die), số nhiều thêm -en: die Bäckereien.",
        example: "In der Bäckerei kaufe ich Brot und Kuchen.",
        example_vi: "Ở tiệm bánh tôi mua bánh mì và bánh ngọt."
    },
    {
        word: "Obst", article: "das", gender: "das", plural: "nur Singular",
        indefinite: "Obst", negation: "kein Obst",
        meaning: "hoa quả, trái cây", category: "Einkaufen - Bài 10",
        rule: "Danh từ tập hợp chỉ hoa quả mang giống trung (das), chỉ dùng số ít.",
        example: "Auf dem Markt kaufe ich frisches Obst.",
        example_vi: "Ở chợ tôi mua trái cây tươi."
    },
    {
        word: "Gemüse", article: "das", gender: "das", plural: "nur Singular",
        indefinite: "Gemüse", negation: "kein Gemüse",
        meaning: "rau củ", category: "Einkaufen - Bài 10",
        rule: "Tiền tố Ge- chỉ tập hợp, mang giống trung (das) dù đuôi -e; chỉ dùng ở số ít.",
        example: "Das Gemüse ist heute billig.",
        example_vi: "Rau củ hôm nay rẻ."
    },
    {
        word: "Eis", article: "das", gender: "das", plural: "nur Singular",
        indefinite: "ein Eis", negation: "kein Eis",
        meaning: "kem; đá", category: "Einkaufen - Bài 10",
        rule: "Danh từ giống trung (das), chỉ dùng ở số ít: ein Eis essen (ăn một cây kem).",
        example: "Im Sommer esse ich gern Eis.",
        example_vi: "Mùa hè tôi thích ăn kem."
    },
    {
        word: "Salz", article: "das", gender: "das", plural: "nur Singular",
        indefinite: "Salz", negation: "kein Salz",
        meaning: "muối", category: "Einkaufen - Bài 10",
        rule: "Danh từ không đếm được chỉ khoáng chất mang giống trung (das), chỉ dùng ở số ít.",
        example: "Die Suppe braucht noch Salz.",
        example_vi: "Món súp còn cần thêm muối."
    },
    {
        word: "Müsli", article: "das", gender: "das", plural: "die Müslis",
        indefinite: "ein Müsli", negation: "kein Müsli",
        meaning: "ngũ cốc ăn sáng", category: "Einkaufen - Bài 10",
        rule: "Hậu tố -li (tiếng Đức Thụy Sĩ) luôn mang giống trung (das), số nhiều thêm -s: die Müslis.",
        example: "Zum Frühstück esse ich Müsli mit Milch.",
        example_vi: "Vào bữa sáng tôi ăn ngũ cốc với sữa."
    },
    {
        word: "Schnitzel", article: "das", gender: "das", plural: "die Schnitzel",
        indefinite: "ein Schnitzel", negation: "kein Schnitzel",
        meaning: "thịt tẩm bột chiên", category: "Einkaufen - Bài 10",
        rule: "Hậu tố -el chỉ vật mang giống trung (das), số nhiều giữ nguyên: die Schnitzel.",
        example: "Das Schnitzel mit Kartoffeln ist mein Lieblingsessen.",
        example_vi: "Món thịt tẩm bột chiên với khoai tây là món ăn yêu thích của tôi."
    },
    {
        word: "Kilo", article: "das", gender: "das", plural: "die Kilos",
        indefinite: "ein Kilo", negation: "kein Kilo",
        meaning: "ký (kg)", category: "Einkaufen - Bài 10",
        rule: "Đơn vị đo lường mang giống trung (das), giữ nguyên số ít sau số đếm: zwei Kilo Äpfel.",
        example: "Ein Kilo Äpfel kostet zwei Euro vierzig.",
        example_vi: "Một ký táo giá hai euro bốn mươi."
    },
    {
        word: "Bier", article: "das", gender: "das", plural: "die Biere",
        indefinite: "ein Bier", negation: "kein Bier",
        meaning: "bia", category: "Einkaufen - Bài 10",
        rule: "Đồ uống có cồn dạng bia mang giống trung (das), số nhiều die Biere.",
        example: "Mein Vater trinkt abends ein Bier.",
        example_vi: "Bố tôi uống một ly bia vào buổi tối."
    },
    {
        word: "Wasser", article: "das", gender: "das", plural: "nur Singular",
        indefinite: "Wasser", negation: "kein Wasser",
        meaning: "nước", category: "Einkaufen - Bài 10",
        rule: "Danh từ chỉ chất lỏng mang giống trung (das), không đếm được.",
        example: "Ich trinke viel Wasser.",
        example_vi: "Tôi uống nhiều nước."
    },,
    // =========================================================================
    // TỪ VỰNG BÀI 11: TRANG PHỤC & PHỤ KIỆN (KLEIDUNG)
    // =========================================================================
    {
        word: "Stiefel", article: "der", gender: "der", plural: "die Stiefel",
        indefinite: "ein Stiefel", negation: "kein Stiefel",
        meaning: "bốt, ủng", category: "Kleidung - Bài 11",
        rule: "Danh từ giống đực đuôi -el giữ nguyên số nhiều: die Stiefel.",
        example: "Im Schnee trage ich gern Stiefel.",
        example_vi: "Trong tuyết tôi thích đi bốt."
    },
    {
        word: "Mantel", article: "der", gender: "der", plural: "die Mäntel",
        indefinite: "ein Mantel", negation: "kein Mantel",
        meaning: "áo măng tô", category: "Kleidung - Bài 11",
        rule: "Đổi nguyên âm thêm Umlaut ở số nhiều: die Mäntel.",
        example: "Bei Kälte trage ich einen Mantel.",
        example_vi: "Khi trời lạnh tôi mặc áo măng tô."
    },
    {
        word: "Pullover", article: "der", gender: "der", plural: "die Pullover",
        indefinite: "ein Pullover", negation: "kein Pullover",
        meaning: "áo len chui đầu", category: "Kleidung - Bài 11",
        rule: "Danh từ mượn đuôi -er giữ nguyên số nhiều: die Pullover.",
        example: "Heute trage ich einen Pullover.",
        example_vi: "Hôm nay tôi mặc một chiếc áo len."
    },
    {
        word: "Rock", article: "der", gender: "der", plural: "die Röcke",
        indefinite: "ein Rock", negation: "kein Rock",
        meaning: "chân váy", category: "Kleidung - Bài 11",
        rule: "Giống đực một âm tiết thêm Umlaut và đuôi -e: die Röcke.",
        example: "Meine Schwester trägt gern einen Rock.",
        example_vi: "Chị tôi thích mặc chân váy."
    },
    {
        word: "Anzug", article: "der", gender: "der", plural: "die Anzüge",
        indefinite: "ein Anzug", negation: "kein Anzug",
        meaning: "bộ com lê", category: "Kleidung - Bài 11",
        rule: "Gốc zug thêm Umlaut: die Anzüge.",
        example: "Mein Vater trägt einen Anzug und eine Krawatte.",
        example_vi: "Bố tôi mặc bộ com lê và thắt cà vạt."
    },
    {
        word: "Schuh", article: "der", gender: "der", plural: "die Schuhe",
        indefinite: "ein Schuh", negation: "kein Schuh",
        meaning: "giày", category: "Kleidung - Bài 11",
        rule: "Số nhiều thêm -e: die Schuhe (thường đi theo đôi).",
        example: "Die Schuhe sind Größe neununddreißig.",
        example_vi: "Đôi giày này cỡ ba mươi chín."
    },
    {
        word: "Gürtel", article: "der", gender: "der", plural: "die Gürtel",
        indefinite: "ein Gürtel", negation: "kein Gürtel",
        meaning: "thắt lưng", category: "Kleidung - Bài 11",
        rule: "Đuôi -el giữ nguyên số nhiều: die Gürtel.",
        example: "Ich brauche einen Gürtel für die Hose.",
        example_vi: "Tôi cần một chiếc thắt lưng cho cái quần."
    },
    {
        word: "Hut", article: "der", gender: "der", plural: "die Hüte",
        indefinite: "ein Hut", negation: "kein Hut",
        meaning: "mũ (có vành)", category: "Kleidung - Bài 11",
        rule: "Thêm Umlaut u -> ü và đuôi -e: die Hüte.",
        example: "In der Sonne trägt er einen Hut.",
        example_vi: "Dưới nắng anh ấy đội một chiếc mũ."
    },
    {
        word: "Handschuh", article: "der", gender: "der", plural: "die Handschuhe",
        indefinite: "ein Handschuh", negation: "kein Handschuh",
        meaning: "găng tay", category: "Kleidung - Bài 11",
        rule: "Danh từ ghép Hand + Schuh, số nhiều: die Handschuhe.",
        example: "Bei Kälte trage ich Handschuhe.",
        example_vi: "Khi trời lạnh tôi đeo găng tay."
    },
    {
        word: "Jeans", article: "die", gender: "die", plural: "die Jeans",
        indefinite: "eine Jeans", negation: "keine Jeans",
        meaning: "quần bò", category: "Kleidung - Bài 11",
        rule: "Hình thức số nhiều từ tiếng Anh, có thể dùng số ít: eine Jeans.",
        example: "Ich trage gern Jeans und ein T-Shirt.",
        example_vi: "Tôi thích mặc quần bò và áo phông."
    },
    {
        word: "Jacke", article: "die", gender: "die", plural: "die Jacken",
        indefinite: "eine Jacke", negation: "keine Jacke",
        meaning: "áo khoác", category: "Kleidung - Bài 11",
        rule: "Đuôi -e là giống cái (die), số nhiều thêm -n: die Jacken.",
        example: "Im Herbst trage ich eine Jacke.",
        example_vi: "Vào mùa thu tôi mặc áo khoác."
    },
    {
        word: "Hose", article: "die", gender: "die", plural: "die Hosen",
        indefinite: "eine Hose", negation: "keine Hose",
        meaning: "quần", category: "Kleidung - Bài 11",
        rule: "Đuôi -e là giống cái (die), số nhiều thêm -n: die Hosen.",
        example: "Die Hose ist mir zu lang.",
        example_vi: "Chiếc quần này dài quá đối với tôi."
    },
    {
        word: "Bluse", article: "die", gender: "die", plural: "die Blusen",
        indefinite: "eine Bluse", negation: "keine Bluse",
        meaning: "áo sơ mi nữ", category: "Kleidung - Bài 11",
        rule: "Đuôi -e là giống cái (die), số nhiều thêm -n: die Blusen.",
        example: "Sie trägt eine Bluse und einen Rock.",
        example_vi: "Cô ấy mặc áo sơ mi nữ và chân váy."
    },
    {
        word: "Socke", article: "die", gender: "die", plural: "die Socken",
        indefinite: "eine Socke", negation: "keine Socke",
        meaning: "tất", category: "Kleidung - Bài 11",
        rule: "Đuôi -e là giống cái (die), số nhiều thêm -n: die Socken.",
        example: "Ich brauche warme Socken.",
        example_vi: "Tôi cần những đôi tất ấm."
    },
    {
        word: "Krawatte", article: "die", gender: "die", plural: "die Krawatten",
        indefinite: "eine Krawatte", negation: "keine Krawatte",
        meaning: "cà vạt", category: "Kleidung - Bài 11",
        rule: "Đuôi -e là giống cái (die), số nhiều thêm -n: die Krawatten.",
        example: "Mein Onkel trägt eine Krawatte.",
        example_vi: "Chú tôi thắt cà vạt."
    },
    {
        word: "T-Shirt", article: "das", gender: "das", plural: "die T-Shirts",
        indefinite: "ein T-Shirt", negation: "kein T-Shirt",
        meaning: "áo phông", category: "Kleidung - Bài 11",
        rule: "Từ mượn tiếng Anh mang giống trung (das), số nhiều thêm -s: die T-Shirts.",
        example: "Im Sommer trage ich ein T-Shirt.",
        example_vi: "Mùa hè tôi mặc áo phông."
    },
    {
        word: "Hemd", article: "das", gender: "das", plural: "die Hemden",
        indefinite: "ein Hemd", negation: "kein Hemd",
        meaning: "áo sơ mi nam", category: "Kleidung - Bài 11",
        rule: "Giống trung (das), số nhiều thêm -en: die Hemden.",
        example: "Er trägt ein Hemd und eine Krawatte.",
        example_vi: "Anh ấy mặc áo sơ mi và thắt cà vạt."
    },
    {
        word: "Kleid", article: "das", gender: "das", plural: "die Kleider",
        indefinite: "ein Kleid", negation: "kein Kleid",
        meaning: "đầm, váy liền", category: "Kleidung - Bài 11",
        rule: "Giống trung (das), số nhiều thêm -er: die Kleider.",
        example: "Sie trägt ein Kleid zur Party.",
        example_vi: "Cô ấy mặc một chiếc đầm đi dự tiệc."
    },
    {
        word: "Schal", article: "der", gender: "der", plural: "die Schals",
        indefinite: "ein Schal", negation: "kein Schal",
        meaning: "khăn quàng", category: "Kleidung - Bài 11",
        rule: "Giống đực, số nhiều thêm -s: die Schals.",
        example: "Im Winter brauche ich einen Schal.",
        example_vi: "Mùa đông tôi cần một chiếc khăn quàng."
    },
    {
        word: "Mütze", article: "die", gender: "die", plural: "die Mützen",
        indefinite: "eine Mütze", negation: "keine Mütze",
        meaning: "mũ len, mũ lưỡi trai", category: "Kleidung - Bài 11",
        rule: "Đuôi -e là giống cái (die), số nhiều thêm -n: die Mützen.",
        example: "Bei Kälte trage ich eine Mütze.",
        example_vi: "Khi trời lạnh tôi đội mũ len."
    },
    {
        word: "Regenmantel", article: "der", gender: "der", plural: "die Regenmäntel",
        indefinite: "ein Regenmantel", negation: "kein Regenmantel",
        meaning: "áo mưa", category: "Kleidung - Bài 11",
        rule: "Danh từ ghép der Regen + der Mantel, số nhiều: die Regenmäntel.",
        example: "Bei Regen trage ich einen Regenmantel.",
        example_vi: "Khi trời mưa tôi mặc áo mưa."
    },
    {
        word: "Regenschirm", article: "der", gender: "der", plural: "die Regenschirme",
        indefinite: "ein Regenschirm", negation: "kein Regenschirm",
        meaning: "cái ô", category: "Kleidung - Bài 11",
        rule: "Danh từ ghép der Regen + der Schirm, số nhiều: die Regenschirme.",
        example: "Ich nehme heute einen Regenschirm mit.",
        example_vi: "Hôm nay tôi mang theo một chiếc ô."
    },
    {
        word: "Sonnenbrille", article: "die", gender: "die", plural: "die Sonnenbrillen",
        indefinite: "eine Sonnenbrille", negation: "keine Sonnenbrille",
        meaning: "kính râm", category: "Kleidung - Bài 11",
        rule: "Danh từ ghép die Sonne + die Brille, số nhiều: die Sonnenbrillen.",
        example: "Bei Sonne trage ich eine Sonnenbrille.",
        example_vi: "Khi trời nắng tôi đeo kính râm."
    },
    {
        word: "Größe", article: "die", gender: "die", plural: "die Größen",
        indefinite: "eine Größe", negation: "keine Größe",
        meaning: "cỡ, kích cỡ", category: "Kleidung - Bài 11",
        rule: "Đuôi -e là giống cái (die), số nhiều thêm -n: die Größen.",
        example: "Welche Größe haben Sie?",
        example_vi: "Ngài mặc cỡ nào ạ?"
    },
    {
        word: "Umkleidekabine", article: "die", gender: "die", plural: "die Umkleidekabinen",
        indefinite: "eine Umkleidekabine", negation: "keine Umkleidekabine",
        meaning: "phòng thử đồ", category: "Kleidung - Bài 11",
        rule: "Đuôi -e là giống cái (die), số nhiều thêm -n: die Umkleidekabinen.",
        example: "Die Umkleidekabine ist dort hinten.",
        example_vi: "Phòng thử đồ ở phía sau kia."
    },

    // =========================================================================
    // TỪ VỰNG BÀI 11: THỜI TIẾT, MÙA & MUA SẮM (WETTER & EINKAUFEN)
    // =========================================================================
    {
        word: "Schnee", article: "der", gender: "der", plural: "nur Singular",
        indefinite: "Schnee", negation: "kein Schnee",
        meaning: "tuyết", category: "Wetter & Einkaufen - Bài 11",
        rule: "Danh từ chỉ hiện tượng tự nhiên mang giống đực (der), chỉ có số ít.",
        example: "Im Winter liegt viel Schnee in den Bergen.",
        example_vi: "Vào mùa đông có nhiều tuyết trên núi."
    },
    {
        word: "Wind", article: "der", gender: "der", plural: "die Winde",
        indefinite: "ein Wind", negation: "kein Wind",
        meaning: "gió", category: "Wetter & Einkaufen - Bài 11",
        rule: "Hiện tượng thời tiết giống đực: der Wind, số nhiều die Winde.",
        example: "Der Wind ist heute kalt.",
        example_vi: "Hôm nay gió lạnh."
    },
    {
        word: "Nebel", article: "der", gender: "der", plural: "nur Singular",
        indefinite: "ein Nebel", negation: "kein Nebel",
        meaning: "sương mù (chỉ có số ít)", category: "Wetter & Einkaufen - Bài 11",
        rule: "Hiện tượng thời tiết der Nebel (chỉ có số ít - nur Singular); tính từ tương ứng: neblig.",
        example: "Im Herbst gibt es oft Nebel.",
        example_vi: "Vào mùa thu thường có sương mù."
    },
    {
        word: "Sturm", article: "der", gender: "der", plural: "die Stürme",
        indefinite: "ein Sturm", negation: "kein Sturm",
        meaning: "cơn bão", category: "Wetter & Einkaufen - Bài 11",
        rule: "Giống đực, số nhiều đổi u -> ü thêm -e: die Stürme.",
        example: "Der Sturm kommt heute Abend.",
        example_vi: "Tối nay bão đến."
    },
    {
        word: "Himmel", article: "der", gender: "der", plural: "die Himmel",
        indefinite: "ein Himmel", negation: "kein Himmel",
        meaning: "bầu trời", category: "Wetter & Einkaufen - Bài 11",
        rule: "Đuôi -el giữ nguyên số nhiều: die Himmel; am Himmel = trên bầu trời.",
        example: "Der Himmel ist heute bewölkt.",
        example_vi: "Hôm nay bầu trời nhiều mây."
    },
    {
        word: "Frühling", article: "der", gender: "der", plural: "die Frühlinge",
        indefinite: "ein Frühling", negation: "kein Frühling",
        meaning: "mùa xuân", category: "Wetter & Einkaufen - Bài 11",
        rule: "Đuôi -ling luôn luôn mang giống đực (der): der Frühling, số nhiều -e.",
        example: "Im Frühling ist es warm.",
        example_vi: "Vào mùa xuân trời ấm."
    },
    {
        word: "Sommer", article: "der", gender: "der", plural: "die Sommer",
        indefinite: "ein Sommer", negation: "kein Sommer",
        meaning: "mùa hè", category: "Wetter & Einkaufen - Bài 11",
        rule: "Bốn mùa trong năm đều mang giống đực (der): im Sommer = in dem Sommer.",
        example: "Im Sommer ist es heiß.",
        example_vi: "Vào mùa hè trời nóng."
    },
    {
        word: "Herbst", article: "der", gender: "der", plural: "die Herbste",
        indefinite: "ein Herbst", negation: "kein Herbst",
        meaning: "mùa thu", category: "Wetter & Einkaufen - Bài 11",
        rule: "Bốn mùa trong năm đều mang giống đực (der): der Herbst, số nhiều die Herbste.",
        example: "Im Herbst regnet es oft.",
        example_vi: "Vào mùa thu trời hay mưa."
    },
    {
        word: "Winter", article: "der", gender: "der", plural: "die Winter",
        indefinite: "ein Winter", negation: "kein Winter",
        meaning: "mùa đông", category: "Wetter & Einkaufen - Bài 11",
        rule: "Bốn mùa trong năm đều mang giống đực (der): der Winter, số nhiều die Winter.",
        example: "Im Winter schneit es in Deutschland.",
        example_vi: "Vào mùa đông ở Đức có tuyết rơi."
    },
    {
        word: "Wetterbericht", article: "der", gender: "der", plural: "die Wetterberichte",
        indefinite: "ein Wetterbericht", negation: "kein Wetterbericht",
        meaning: "bản tin thời tiết", category: "Wetter & Einkaufen - Bài 11",
        rule: "Danh từ ghép das Wetter + der Bericht = der Wetterbericht, số nhiều -e.",
        example: "Der Wetterbericht meldet Regen.",
        example_vi: "Bản tin thời tiết báo có mưa."
    },
    {
        word: "Kleiderschrank", article: "der", gender: "der", plural: "die Kleiderschränke",
        indefinite: "ein Kleiderschrank", negation: "kein Kleiderschrank",
        meaning: "tủ quần áo", category: "Wetter & Einkaufen - Bài 11",
        rule: "Danh từ ghép die Kleider + der Schrank = der Kleiderschrank, số nhiều -ä-e.",
        example: "Mein Kleiderschrank ist voll.",
        example_vi: "Tủ quần áo của tôi đầy ắp."
    },
    {
        word: "Wolke", article: "die", gender: "die", plural: "die Wolken",
        indefinite: "eine Wolke", negation: "keine Wolke",
        meaning: "đám mây", category: "Wetter & Einkaufen - Bài 11",
        rule: "Đuôi -e là giống cái (die), số nhiều thêm -n: die Wolken; tính từ: bewölkt/wolkig.",
        example: "Am Himmel sind viele Wolken.",
        example_vi: "Trên bầu trời có nhiều mây."
    },
    {
        word: "Kälte", article: "die", gender: "die", plural: "nur Singular",
        indefinite: "Kälte", negation: "keine Kälte",
        meaning: "cái lạnh, khí lạnh", category: "Wetter & Einkaufen - Bài 11",
        rule: "Danh từ từ tính từ kalt (thêm Umlaut + -e) mang giống cái (die), chỉ có số ít.",
        example: "Bei Kälte friere ich schnell.",
        example_vi: "Khi trời lạnh tôi dễ bị rét."
    },
    {
        word: "Hitze", article: "die", gender: "die", plural: "nur Singular",
        indefinite: "Hitze", negation: "keine Hitze",
        meaning: "cái nóng, khí nóng", category: "Wetter & Einkaufen - Bài 11",
        rule: "Danh từ từ tính từ heiß mang giống cái (die), chỉ có số ít: die Hitze.",
        example: "Bei Hitze schwitze ich viel.",
        example_vi: "Khi trời nóng tôi đổ nhiều mồ hôi."
    },
    {
        word: "Temperatur", article: "die", gender: "die", plural: "die Temperaturen",
        indefinite: "eine Temperatur", negation: "keine Temperatur",
        meaning: "nhiệt độ", category: "Wetter & Einkaufen - Bài 11",
        rule: "Đuôi -ur luôn mang giống cái (die): die Temperatur, số nhiều thêm -en.",
        example: "Die Temperatur ist heute sehr hoch.",
        example_vi: "Hôm nay nhiệt độ rất cao."
    },
    {
        word: "Jahreszeit", article: "die", gender: "die", plural: "die Jahreszeiten",
        indefinite: "eine Jahreszeit", negation: "keine Jahreszeit",
        meaning: "mùa (trong năm)", category: "Wetter & Einkaufen - Bài 11",
        rule: "Gốc die Zeit mang giống cái (die), số nhiều thêm -en: die Jahreszeiten.",
        example: "Welche Jahreszeit magst du am liebsten?",
        example_vi: "Bạn thích mùa nào nhất?"
    },
    {
        word: "Farbe", article: "die", gender: "die", plural: "die Farben",
        indefinite: "eine Farbe", negation: "keine Farbe",
        meaning: "màu sắc", category: "Wetter & Einkaufen - Bài 11",
        rule: "Đuôi -e là giống cái (die), số nhiều thêm -n: die Farben.",
        example: "Welche Farbe hat dein Hemd?",
        example_vi: "Chiếc áo sơ mi của bạn màu gì?"
    },
    {
        word: "Mode", article: "die", gender: "die", plural: "nur Singular",
        indefinite: "Mode", negation: "keine Mode",
        meaning: "thời trang", category: "Wetter & Einkaufen - Bài 11",
        rule: "Đuôi -e mượn từ tiếng Pháp mang giống cái (die), chỉ có số ít.",
        example: "Meine Schwester mag Mode.",
        example_vi: "Chị tôi thích thời trang."
    },
    {
        word: "Gewitter", article: "das", gender: "das", plural: "die Gewitter",
        indefinite: "ein Gewitter", negation: "kein Gewitter",
        meaning: "cơn dông", category: "Wetter & Einkaufen - Bài 11",
        rule: "Tiền tố Ge- chỉ tập hợp/hiện tượng thường mang giống trung: das Gewitter, số nhiều giữ nguyên.",
        example: "Am Abend gibt es ein Gewitter.",
        example_vi: "Buổi tối có một cơn dông."
    },
    {
        word: "Grad", article: "das", gender: "das", plural: "die Grad",
        indefinite: "ein Grad", negation: "kein Grad",
        meaning: "độ (nhiệt độ)", category: "Wetter & Einkaufen - Bài 11",
        rule: "Giống trung (das), sau số đếm không đổi hình thức: zwanzig Grad.",
        example: "Heute sind es zwanzig Grad.",
        example_vi: "Hôm nay là hai mươi độ."
    },
    {
        word: "Kaufhaus", article: "das", gender: "das", plural: "die Kaufhäuser",
        indefinite: "ein Kaufhaus", negation: "kein Kaufhaus",
        meaning: "trung tâm bách hóa", category: "Wetter & Einkaufen - Bài 11",
        rule: "Danh từ ghép kaufen + das Haus = das Kaufhaus, số nhiều -äu-er.",
        example: "Im Kaufhaus gibt es viele Mäntel.",
        example_vi: "Ở trung tâm bách hóa có nhiều áo măng tô."
    },
    {
        word: "Geschäft", article: "das", gender: "das", plural: "die Geschäfte",
        indefinite: "ein Geschäft", negation: "kein Geschäft",
        meaning: "cửa hàng", category: "Wetter & Einkaufen - Bài 11",
        rule: "Tiền tố Ge- mang giống trung (das), số nhiều thêm -e: die Geschäfte.",
        example: "Das Geschäft öffnet um neun Uhr.",
        example_vi: "Cửa hàng mở cửa lúc chín giờ."
    }
];

let currentLexikonFilter = "all";
let currentLexikonSearchQuery = "";

const LEXIKON_FILTERS = [
    { id: "all", label: "Tất cả" },
    { id: "Kleidung - Bài 11", label: "👗 Trang phục & Phụ kiện (Bài 11)" },
    { id: "Wetter & Einkaufen - Bài 11", label: "🌦️ Thời tiết, Mùa & Mua sắm (Bài 11)" },
    { id: "Natur & Reiseziele - Bài 9", label: "🌲 Thiên nhiên & Điểm đến Du lịch (Bài 9)" },
    { id: "Urlaub - Bài 9", label: "🏖️ Kỳ nghỉ: Chỗ ở, Hành lý & Thời tiết (Bài 9)" },
    { id: "In der Stadt", label: "🏙️ Địa điểm Thành phố & Chỉ đường (Bài 8)" },
    { id: "Sehenswürdigkeiten in Berlin", label: "🏛️ Danh lam Thắng cảnh Berlin (Bài 8)" },
    { id: "Berufe", label: "👨‍💼 Nghề nghiệp Nam & Nữ (Bài 7)" },
    { id: "Arbeitsorte", label: "🏢 Nơi làm việc & Đời sống (Bài 7)" },
    { id: "Phương tiện Giao thông", label: "🚆 Phương tiện Giao thông & Điểm đến (Bài 6)" },
    { id: "Tòa nhà, Văn phòng", label: "🏢 Tòa nhà, Văn phòng & Bàn làm việc (Bài 6)" },
    { id: "der", label: "🔵 Giống đực - der (Maskulinum)" },
    { id: "die", label: "🔴 Giống cái - die (Femininum)" },
    { id: "das", label: "🟢 Giống trung - das (Neutrum)" },
    { id: "Thời gian & Lịch trình", label: "⏰ Thời gian, Thứ, Tháng & Lịch trình (Bài 5)" },
    { id: "Nhà ở & Phòng ốc", label: "🏠 Nhà ở & Phòng ốc (Menschen & Häuser)" },
    { id: "Nội thất & Đồ đạc", label: "🛋️ Nội thất & Đồ đạc (Möbel & Einrichtung)" },
    { id: "Quốc gia & Ngôn ngữ", label: "🌍 Quốc gia & Ngôn ngữ (Länder & Sprachen)" },
    { id: "Danh lam thắng cảnh", label: "🏛️ Danh lam thắng cảnh (Sehenswürdigkeiten)" },
    { id: "Phương hướng & Bản đồ", label: "🧭 Phương hướng & Bản đồ (Himmelsrichtungen)" },
    { id: "Đồ dùng lớp học", label: "🏫 Đồ dùng & Ngôn ngữ lớp học" },
    { id: "Động từ lớp học", label: "🗣️ Động từ lớp học & Giao tiếp" },
    { id: "Quy tắc hậu tố giống", label: "🧩 Quy tắc hậu tố nhận biết giống" }
];

function updateLexikonUI() {
    const cardsGrid = document.getElementById('lexikon-cards-grid');
    const filterPills = document.getElementById('lexikon-filter-pills');
    const clearWrap = document.getElementById('lexikon-clear-btn-wrap');
    if (!cardsGrid || !filterPills || !clearWrap) return;

    const q = (currentLexikonSearchQuery || "").toLowerCase().trim();
    const filteredList = GERMAN_LEXIKON_DB.filter(item => {
        let matchFilter = true;
        if (currentLexikonFilter === "der" || currentLexikonFilter === "die" || currentLexikonFilter === "das") {
            matchFilter = item.gender === currentLexikonFilter;
        } else if (currentLexikonFilter !== "all") {
            matchFilter = item.category === currentLexikonFilter || (item.category && item.category.toLowerCase().includes(currentLexikonFilter.toLowerCase()));
        }

        const matchSearch = !q ||
            item.word.toLowerCase().includes(q) ||
            item.article.toLowerCase().includes(q) ||
            item.meaning.toLowerCase().includes(q) ||
            item.rule.toLowerCase().includes(q) ||
            item.plural.toLowerCase().includes(q);

        return matchFilter && matchSearch;
    });

    // Cập nhật nút xóa tìm kiếm
    clearWrap.innerHTML = currentLexikonSearchQuery ? `
        <button onclick="clearLexikonSearch()" class="px-4 py-3 rounded-2xl bg-white/10 hover:bg-white/20 text-white text-xs font-bold border border-white/20 transition cursor-pointer">
            ✕ Xóa tìm kiếm
        </button>
    ` : '';

    // Cập nhật bộ lọc Pills
    filterPills.innerHTML = LEXIKON_FILTERS.map(f => {
        let count = 0;
        if (f.id === "all") {
            count = GERMAN_LEXIKON_DB.length;
        } else if (f.id === "der" || f.id === "die" || f.id === "das") {
            count = GERMAN_LEXIKON_DB.filter(x => x.gender === f.id).length;
        } else {
            count = GERMAN_LEXIKON_DB.filter(x => x.category === f.id || (x.category && x.category.toLowerCase().includes(f.id.toLowerCase()))).length;
        }

        const isActive = currentLexikonFilter === f.id;
        return `
            <button onclick="setLexikonFilter('${f.id}')" class="px-3.5 py-1.5 rounded-xl text-xs font-bold transition whitespace-nowrap shrink-0 cursor-pointer ${isActive ? 'bg-indigo-600 text-white shadow-sm' : 'bg-slate-100 hover:bg-slate-200 text-slate-700'}">
                ${f.label} (${count})
            </button>
        `;
    }).join('');

    // Cập nhật danh sách thẻ từ vựng
    if (filteredList.length === 0) {
        cardsGrid.innerHTML = `
            <div class="col-span-full p-8 rounded-3xl bg-white border border-slate-200 text-center space-y-3">
                <div class="text-3xl">🔍</div>
                <h4 class="text-base font-bold text-slate-800">Không tìm thấy từ vựng nào phù hợp với từ khóa "${currentLexikonSearchQuery}"</h4>
                <p class="text-xs text-slate-500">Hãy thử gõ tên đồ vật như 'Kuli', 'Brille', 'Buch' hoặc nghĩa tiếng Việt như 'bút', 'kính', 'sách'.</p>
                <button onclick="clearLexikonSearch()" class="px-4 py-2 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white font-bold text-xs cursor-pointer">
                    Hiển thị toàn bộ ${GERMAN_LEXIKON_DB.length} mục tra cứu
                </button>
            </div>
        `;
        return;
    }

    cardsGrid.innerHTML = filteredList.map(item => {
        let badgeStyle = "bg-purple-50 text-purple-700 border-purple-300";
        let displayFullWord = item.word;

        if (item.gender === "der") {
            badgeStyle = "bg-blue-50 text-blue-700 border-blue-300";
            displayFullWord = `der ${item.word}`;
        } else if (item.gender === "die") {
            badgeStyle = "bg-rose-50 text-rose-700 border-rose-300";
            displayFullWord = `die ${item.word}`;
        } else if (item.gender === "das") {
            badgeStyle = "bg-emerald-50 text-emerald-700 border-emerald-300";
            displayFullWord = `das ${item.word}`;
        }

        const safeSpeakWord = displayFullWord.replace(/'/g, "\\'");
        const safeSpeakExample = item.example.replace(/'/g, "\\'");

        let grammarPillsHtml = "";
        if (item.gender === "verb") {
            grammarPillsHtml = `
                <div class="grid grid-cols-2 gap-2 text-xs">
                    <div class="p-2 rounded-xl bg-slate-50 border border-slate-200 font-semibold text-slate-700">
                        <span class="text-slate-400 block text-[10px]">Dạng chia:</span>
                        <span class="font-bold text-slate-900">${item.plural}</span>
                    </div>
                    <div class="p-2 rounded-xl bg-slate-50 border border-slate-200 font-semibold text-slate-700">
                        <span class="text-slate-400 block text-[10px]">Đặc điểm:</span>
                        <span class="font-bold text-purple-700">${item.indefinite}</span>
                    </div>
                </div>
            `;
        } else {
            grammarPillsHtml = `
                <div class="grid grid-cols-2 gap-2 text-xs">
                    <div class="p-2 rounded-xl bg-slate-50 border border-slate-200 font-semibold text-slate-700">
                        <span class="text-slate-400 block text-[10px]">Số nhiều (Plural):</span>
                        <span class="font-bold text-indigo-700">${item.plural}</span>
                    </div>
                    <div class="p-2 rounded-xl bg-slate-50 border border-slate-200 font-semibold text-slate-700">
                        <span class="text-slate-400 block text-[10px]">Bất định / Phủ định:</span>
                        <span class="font-bold text-slate-900">${item.indefinite}</span> / <span class="text-rose-600 font-bold">${item.negation}</span>
                    </div>
                </div>
                ${item.akkusativ ? `
                <div class="p-2 rounded-xl bg-indigo-50/70 border border-indigo-200 text-xs flex items-center justify-between">
                    <span class="text-indigo-900 font-bold text-[10px]">Cách 4 (Akkusativ):</span>
                    <span class="font-mono font-bold text-indigo-700 text-[11px]">${item.akkusativ}</span>
                </div>
                ` : ''}
            `;
        }

        return `
            <div class="p-5 sm:p-6 rounded-3xl bg-white border border-slate-200 shadow-sm hover:shadow-lg hover:border-indigo-300 transition-all flex flex-col justify-between space-y-4">
                <div>
                    <div class="flex items-start justify-between gap-3 flex-wrap">
                        <div class="flex items-baseline gap-2.5">
                            <h3 class="text-2xl font-black text-slate-900 tracking-tight">${displayFullWord}</h3>
                            <button onclick="speakGerman('${safeSpeakWord}')" class="w-8 h-8 rounded-xl bg-slate-100 hover:bg-indigo-600 text-slate-600 hover:text-white flex items-center justify-center text-xs transition shadow-xs cursor-pointer" title="Phát âm chuẩn de-DE">
                                🔊
                            </button>
                        </div>
                        <span class="px-2.5 py-1 rounded-lg text-[11px] font-bold border ${badgeStyle}">
                            ${item.article} (${item.category})
                        </span>
                    </div>
                    <p class="text-sm font-bold text-indigo-600 mt-1">${item.meaning}</p>
                </div>

                ${grammarPillsHtml}

                <div class="p-3 rounded-2xl bg-amber-50/70 border border-amber-200/80 text-xs text-slate-700">
                    💡 <span class="font-semibold text-slate-800">${item.rule}</span>
                </div>

                <div class="pt-2 border-t border-slate-100 space-y-1 text-xs">
                    <div class="flex items-center justify-between gap-2">
                        <span class="text-slate-700 font-medium italic">"${item.example}"</span>
                        <button onclick="speakGerman('${safeSpeakExample}')" class="shrink-0 px-2.5 py-1 rounded-lg bg-indigo-50 hover:bg-indigo-100 text-indigo-700 font-bold transition flex items-center gap-1 cursor-pointer">
                            🔊 Nghe câu
                        </button>
                    </div>
                    <p class="text-[11px] text-slate-500">${item.example_vi}</p>
                </div>
            </div>
        `;
    }).join('');
}

function renderLexikon(containerId) {
    const container = document.getElementById(containerId);
    if (!container) return;

    // Nếu cấu trúc DOM chưa có (lần đầu mở tab), khởi tạo khung tĩnh một lần duy nhất
    if (!document.getElementById('lexikon-cards-grid')) {
        container.innerHTML = `
            <!-- Hero Banner của Tab Từ vựng & Giống -->
            <div class="rounded-3xl bg-gradient-to-r from-slate-900 via-indigo-950 to-slate-900 text-white p-6 sm:p-8 shadow-xl border border-slate-800">
                <div class="flex flex-wrap items-center justify-between gap-4">
                    <div class="space-y-2 max-w-3xl">
                        <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-indigo-500/20 border border-indigo-400/30 text-indigo-300 text-xs font-bold">
                            🏷️ DeutschMeister Genus- & Wortschatz-Lexikon • Tra Cứu Giống & Từ Vựng A1 - A2
                        </div>
                        <h2 class="text-2xl sm:text-3xl font-black tracking-tight text-white">
                            Tra Cứu Giống (der / die / das), Số Nhiều & Từ Vựng Theo Chủ Đề
                        </h2>
                        <p class="text-xs sm:text-sm text-slate-300 leading-relaxed">
                            Hệ thống phân loại tự động Giống đực (<b>der</b>), Giống cái (<b>die</b>), Giống trung (<b>das</b>), Dạng số nhiều (<b>Plural</b>), Mạo từ bất định (<b>ein/eine</b>), Phủ định (<b>kein/keine</b>) và Động từ theo chủ đề kèm câu ví dụ thực tế và giọng đọc bản xứ <b>de-DE</b>.
                        </p>
                    </div>

                    <div class="shrink-0 text-right hidden sm:block">
                        <span class="px-4 py-2 rounded-2xl bg-white/10 border border-white/20 text-amber-400 font-extrabold text-sm flex items-center gap-2">
                            ⚡ ${GERMAN_LEXIKON_DB.length}+ Từ vựng & Quy tắc cốt lõi
                        </span>
                    </div>
                </div>

                <!-- Thanh tìm kiếm thông minh (Giữ nguyên DOM để không bị nhảy chữ khi gõ bàn phím Telex) -->
                <div class="mt-6 flex flex-wrap gap-3">
                    <div class="relative flex-1 min-w-[260px]">
                        <span class="absolute inset-y-0 left-0 pl-3.5 flex items-center pointer-events-none text-slate-400">
                            🔍
                        </span>
                        <input id="lexikon-search-input" value="${currentLexikonSearchQuery}" oninput="onLexikonSearchChange(this.value)" type="text" placeholder="Gõ từ tiếng Đức (Kuli, Brille, Handy, verstehen...) hoặc nghĩa tiếng Việt (bút bi, kính mắt, bảng đen, đánh vần...)" class="w-full pl-10 pr-4 py-3 rounded-2xl bg-white/10 border border-white/20 text-white placeholder:text-slate-400 text-sm focus:outline-none focus:bg-white/20 focus:border-amber-400 transition" autocomplete="off" spellcheck="false">
                    </div>
                    <div id="lexikon-clear-btn-wrap"></div>
                </div>
            </div>

            <!-- Nút bật/tắt Bảng Ma Trận Mạo Từ & Sở Hữu -->
            <div class="flex items-center justify-between flex-wrap gap-2 pt-1">
                <button onclick="toggleMatrixTable()" id="btn-toggle-matrix" class="px-4 py-2.5 rounded-2xl bg-gradient-to-r from-indigo-600 to-purple-600 hover:from-indigo-500 hover:to-purple-500 text-white font-bold text-xs shadow-md transition flex items-center gap-1.5 cursor-pointer">
                    📊 Bảng Tra Cứu Nhanh Mạo Từ & Sở Hữu (Nominativ vs. Akkusativ)
                </button>
                <span class="text-xs text-slate-500 italic">💡 Bấm để đối chiếu nhanh quy tắc biến đổi Cách 1 (Nominativ) sang Cách 4 (Akkusativ)</span>
            </div>

            <!-- Khung Ma Trận Tra Cứu Nhanh (Collapsible) -->
            <div id="lexikon-matrix-table-wrap" class="hidden rounded-3xl bg-white border border-indigo-200 p-5 sm:p-6 shadow-sm space-y-4">
                <div class="flex items-center justify-between border-b border-slate-100 pb-3">
                    <h3 class="text-base font-extrabold text-slate-900 flex items-center gap-2">
                        <span>📋</span> Ma Trận 3 Loại Mạo Từ: Nominativ (Cách 1) vs. Akkusativ (Cách 4)
                    </h3>
                    <button onclick="toggleMatrixTable()" class="text-slate-400 hover:text-slate-700 text-sm font-bold cursor-pointer">✕ Đóng</button>
                </div>

                <div class="overflow-x-auto rounded-2xl border border-slate-200">
                    <table class="w-full text-left text-xs">
                        <thead class="bg-slate-100 text-slate-700 font-bold border-b border-slate-200">
                            <tr>
                                <th class="p-3">Giống / Số</th>
                                <th class="p-3">Xác định (C1 → C4)</th>
                                <th class="p-3">Bất định (C1 → C4)</th>
                                <th class="p-3">Phủ định (C1 → C4)</th>
                                <th class="p-3">Sở hữu ich / du / er / wir (C1 → C4)</th>
                            </tr>
                        </thead>
                        <tbody class="divide-y divide-slate-100">
                            <tr class="bg-blue-50/40">
                                <td class="p-3 font-bold text-blue-800">🔵 Giống Đực (m)</td>
                                <td class="p-3"><b>der</b> → <span class="font-bold text-rose-600">den</span></td>
                                <td class="p-3"><b>ein</b> → <span class="font-bold text-rose-600">einen</span></td>
                                <td class="p-3"><b>kein</b> → <span class="font-bold text-rose-600">keinen</span></td>
                                <td class="p-3">mein → <span class="font-bold text-rose-600">meinen</span> / dein → <span class="font-bold text-rose-600">deinen</span></td>
                            </tr>
                            <tr class="bg-rose-50/40">
                                <td class="p-3 font-bold text-rose-800">🔴 Giống Cái (f)</td>
                                <td class="p-3"><b>die</b> → <b>die</b> (giữ nguyên)</td>
                                <td class="p-3"><b>eine</b> → <b>eine</b> (giữ nguyên)</td>
                                <td class="p-3"><b>keine</b> → <b>keine</b> (giữ nguyên)</td>
                                <td class="p-3">meine / deine / seine / unsere (giữ nguyên)</td>
                            </tr>
                            <tr class="bg-emerald-50/40">
                                <td class="p-3 font-bold text-emerald-800">🟢 Giống Trung (n)</td>
                                <td class="p-3"><b>das</b> → <b>das</b> (giữ nguyên)</td>
                                <td class="p-3"><b>ein</b> → <b>ein</b> (giữ nguyên)</td>
                                <td class="p-3"><b>kein</b> → <b>kein</b> (giữ nguyên)</td>
                                <td class="p-3">mein / dein / sein / unser (giữ nguyên)</td>
                            </tr>
                            <tr class="bg-purple-50/40">
                                <td class="p-3 font-bold text-purple-800">🟣 Số Nhiều (Pl)</td>
                                <td class="p-3"><b>die</b> → <b>die</b> (giữ nguyên)</td>
                                <td class="p-3"><i>— (không có ein)</i></td>
                                <td class="p-3"><b>keine</b> → <b>keine</b> (giữ nguyên)</td>
                                <td class="p-3">meine / deine / eure (bỏ e) / Ihre (giữ nguyên)</td>
                            </tr>
                        </tbody>
                    </table>
                </div>

                <div class="p-3.5 rounded-2xl bg-amber-50 border border-amber-200 text-xs text-slate-700">
                    💡 <b>Quy luật cốt lõi cần nhớ:</b> Chỉ duy nhất <b>Giống đực (der)</b> khi chuyển sang Akkusativ mới đổi đuôi sang <b>-en</b> (<i>den, einen, keinen, meinen, deinen, seinen, ihren, unseren, euren, Ihren</i>). Tất cả các giống còn lại (die, das, Plural) <b>giữ nguyên 100%</b>!
                </div>
            </div>

            <!-- Bộ lọc phân loại theo giống & chủ đề -->
            <div class="flex items-center gap-2 overflow-x-auto pb-1">
                <span class="text-xs font-bold text-slate-500 whitespace-nowrap">Bộ lọc:</span>
                <div id="lexikon-filter-pills" class="flex items-center gap-2 overflow-x-auto"></div>
            </div>

            <!-- Lưới thẻ từ vựng & giống (Cập nhật động nội dung thẻ mà không ảnh hưởng tới ô input) -->
            <div id="lexikon-cards-grid" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5"></div>
        `;
    }

    updateLexikonUI();
}

function setLexikonFilter(filterId) {
    currentLexikonFilter = filterId;
    updateLexikonUI();
}

function onLexikonSearchChange(val) {
    currentLexikonSearchQuery = val;
    updateLexikonUI();
}

function clearLexikonSearch() {
    currentLexikonSearchQuery = "";
    currentLexikonFilter = "all";
    const input = document.getElementById('lexikon-search-input');
    if (input) {
        input.value = "";
        input.focus();
    }
    updateLexikonUI();
}

function toggleMatrixTable() {
    const wrap = document.getElementById('lexikon-matrix-table-wrap');
    const btn = document.getElementById('btn-toggle-matrix');
    if (!wrap || !btn) return;
    const isHidden = wrap.classList.contains('hidden');
    if (isHidden) {
        wrap.classList.remove('hidden');
        btn.innerHTML = '✕ Đóng Bảng Ma Trận Mạo Từ & Sở Hữu';
    } else {
        wrap.classList.add('hidden');
        btn.innerHTML = '📊 Bảng Tra Cứu Nhanh Mạo Từ & Sở Hữu (Nominativ vs. Akkusativ)';
    }
}

if (typeof window !== 'undefined') {
    window.GERMAN_LEXIKON_DB = GERMAN_LEXIKON_DB;
    window.renderLexikon = renderLexikon;
    window.updateLexikonUI = updateLexikonUI;
    window.setLexikonFilter = setLexikonFilter;
    window.onLexikonSearchChange = onLexikonSearchChange;
    window.clearLexikonSearch = clearLexikonSearch;
    window.toggleMatrixTable = toggleMatrixTable;
}

// =============================================================================
// BỔ SUNG 46 DANH TỪ BÀI 12 (KÖRPER & GESUNDHEIT)
// =============================================================================
if (typeof GERMAN_LEXIKON_DB !== 'undefined') {
    GERMAN_LEXIKON_DB.push(
        {"word": "Kopf", "article": "der", "gender": "der", "plural": "die Köpfe", "indefinite": "ein Kopf", "negation": "kein Kopf", "meaning": "cái đầu", "category": "Körper & Gesundheit - Bài 12", "rule": "Danh từ giống der trong chủ đề Cơ thể & Sức khỏe (Bài 12). Số nhiều: die Köpfe.", "example": "Mein Kopf tut sehr weh.", "example_vi": "Đầu tôi rất đau."},
        {"word": "Hals", "article": "der", "gender": "der", "plural": "die Hälse", "indefinite": "ein Hals", "negation": "kein Hals", "meaning": "cổ, họng", "category": "Körper & Gesundheit - Bài 12", "rule": "Danh từ giống der trong chủ đề Cơ thể & Sức khỏe (Bài 12). Số nhiều: die Hälse.", "example": "Ich habe Schmerzen im Hals.", "example_vi": "Tôi bị đau ở họng."},
        {"word": "Arm", "article": "der", "gender": "der", "plural": "die Arme", "indefinite": "ein Arm", "negation": "kein Arm", "meaning": "cánh tay", "category": "Körper & Gesundheit - Bài 12", "rule": "Danh từ giống der trong chủ đề Cơ thể & Sức khỏe (Bài 12). Số nhiều: die Arme.", "example": "Sein linker Arm ist gebrochen.", "example_vi": "Cánh tay trái của anh ấy bị gãy."},
        {"word": "Bauch", "article": "der", "gender": "der", "plural": "die Bäuche", "indefinite": "ein Bauch", "negation": "kein Bauch", "meaning": "bụng", "category": "Körper & Gesundheit - Bài 12", "rule": "Danh từ giống der trong chủ đề Cơ thể & Sức khỏe (Bài 12). Số nhiều: die Bäuche.", "example": "Nach dem Essen tut mein Bauch weh.", "example_vi": "Sau khi ăn bụng tôi bị đau."},
        {"word": "Rücken", "article": "der", "gender": "der", "plural": "die Rücken", "indefinite": "ein Rücken", "negation": "kein Rücken", "meaning": "lưng", "category": "Körper & Gesundheit - Bài 12", "rule": "Danh từ giống der trong chủ đề Cơ thể & Sức khỏe (Bài 12). Số nhiều: die Rücken.", "example": "Er hat Probleme mit dem Rücken.", "example_vi": "Anh ấy có vấn đề với cái lưng."},
        {"word": "Finger", "article": "der", "gender": "der", "plural": "die Finger", "indefinite": "ein Finger", "negation": "kein Finger", "meaning": "ngón tay", "category": "Körper & Gesundheit - Bài 12", "rule": "Danh từ giống der trong chủ đề Cơ thể & Sức khỏe (Bài 12). Số nhiều: die Finger.", "example": "Zeig mir deine Finger!", "example_vi": "Hãy cho tôi xem ngón tay của bạn!"},
        {"word": "Zahn", "article": "der", "gender": "der", "plural": "die Zähne", "indefinite": "ein Zahn", "negation": "kein Zahn", "meaning": "răng", "category": "Körper & Gesundheit - Bài 12", "rule": "Danh từ giống der trong chủ đề Cơ thể & Sức khỏe (Bài 12). Số nhiều: die Zähne.", "example": "Du musst deine Zähne putzen.", "example_vi": "Bạn phải đánh răng."},
        {"word": "Muskel", "article": "der", "gender": "der", "plural": "die Muskeln", "indefinite": "ein Muskel", "negation": "kein Muskel", "meaning": "cơ bắp", "category": "Körper & Gesundheit - Bài 12", "rule": "Danh từ giống der trong chủ đề Cơ thể & Sức khỏe (Bài 12). Số nhiều: die Muskeln.", "example": "Er trainiert seine Muskeln.", "example_vi": "Anh ấy tập luyện cơ bắp."},
        {"word": "Mund", "article": "der", "gender": "der", "plural": "die Münder", "indefinite": "ein Mund", "negation": "kein Mund", "meaning": "miệng", "category": "Körper & Gesundheit - Bài 12", "rule": "Danh từ giống der trong chủ đề Cơ thể & Sức khỏe (Bài 12). Số nhiều: die Münder.", "example": "Mach bitte den Mund auf!", "example_vi": "Xin hãy há miệng ra!"},
        {"word": "Zeh", "article": "der", "gender": "der", "plural": "die Zehen", "indefinite": "ein Zeh", "negation": "kein Zeh", "meaning": "ngón chân", "category": "Körper & Gesundheit - Bài 12", "rule": "Danh từ giống der trong chủ đề Cơ thể & Sức khỏe (Bài 12). Số nhiều: die Zehen.", "example": "Ein Zeh tut mir weh.", "example_vi": "Một ngón chân làm tôi đau."},
        {"word": "Magen", "article": "der", "gender": "der", "plural": "die Mägen", "indefinite": "ein Magen", "negation": "kein Magen", "meaning": "dạ dày", "category": "Körper & Gesundheit - Bài 12", "rule": "Danh từ giống der trong chủ đề Cơ thể & Sức khỏe (Bài 12). Số nhiều: die Mägen.", "example": "Der Magen ist leer.", "example_vi": "Dạ dày đang trống rỗng."},
        {"word": "Hand", "article": "die", "gender": "die", "plural": "die Hände", "indefinite": "eine Hand", "negation": "keine Hand", "meaning": "bàn tay", "category": "Körper & Gesundheit - Bài 12", "rule": "Danh từ giống die trong chủ đề Cơ thể & Sức khỏe (Bài 12). Số nhiều: die Hände.", "example": "Bitte waschen Sie Ihre Hände!", "example_vi": "Xin ngài hãy rửa tay!"},
        {"word": "Nase", "article": "die", "gender": "die", "plural": "die Nasen", "indefinite": "eine Nase", "negation": "keine Nase", "meaning": "mũi", "category": "Körper & Gesundheit - Bài 12", "rule": "Danh từ giống die trong chủ đề Cơ thể & Sức khỏe (Bài 12). Số nhiều: die Nasen.", "example": "Meine Nase läuft.", "example_vi": "Mũi tôi đang chảy nước."},
        {"word": "Lunge", "article": "die", "gender": "die", "plural": "die Lungen", "indefinite": "eine Lunge", "negation": "keine Lunge", "meaning": "phổi", "category": "Körper & Gesundheit - Bài 12", "rule": "Danh từ giống die trong chủ đề Cơ thể & Sức khỏe (Bài 12). Số nhiều: die Lungen.", "example": "Rauchen ist schlecht für die Lunge.", "example_vi": "Hút thuốc thì tồi tệ cho phổi."},
        {"word": "Schulter", "article": "die", "gender": "die", "plural": "die Schultern", "indefinite": "eine Schulter", "negation": "keine Schulter", "meaning": "vai", "category": "Körper & Gesundheit - Bài 12", "rule": "Danh từ giống die trong chủ đề Cơ thể & Sức khỏe (Bài 12). Số nhiều: die Schultern.", "example": "Sie hat Schmerzen in der Schulter.", "example_vi": "Cô ấy bị đau ở vai."},
        {"word": "Brust", "article": "die", "gender": "die", "plural": "die Brüste", "indefinite": "eine Brust", "negation": "keine Brust", "meaning": "ngực", "category": "Körper & Gesundheit - Bài 12", "rule": "Danh từ giống die trong chủ đề Cơ thể & Sức khỏe (Bài 12). Số nhiều: die Brüste.", "example": "Der Arzt hört meine Brust ab.", "example_vi": "Bác sĩ nghe lồng ngực của tôi."},
        {"word": "Zunge", "article": "die", "gender": "die", "plural": "die Zungen", "indefinite": "eine Zunge", "negation": "keine Zunge", "meaning": "lưỡi", "category": "Körper & Gesundheit - Bài 12", "rule": "Danh từ giống die trong chủ đề Cơ thể & Sức khỏe (Bài 12). Số nhiều: die Zungen.", "example": "Zeigen Sie mir Ihre Zunge!", "example_vi": "Hãy cho tôi xem lưỡi của ngài!"},
        {"word": "Auge", "article": "das", "gender": "das", "plural": "die Augen", "indefinite": "ein Auge", "negation": "kein Auge", "meaning": "mắt", "category": "Körper & Gesundheit - Bài 12", "rule": "Danh từ giống das trong chủ đề Cơ thể & Sức khỏe (Bài 12). Số nhiều: die Augen.", "example": "Deine Augen sind sehr schön.", "example_vi": "Đôi mắt của bạn rất đẹp."},
        {"word": "Ohr", "article": "das", "gender": "das", "plural": "die Ohren", "indefinite": "ein Ohr", "negation": "kein Ohr", "meaning": "tai", "category": "Körper & Gesundheit - Bài 12", "rule": "Danh từ giống das trong chủ đề Cơ thể & Sức khỏe (Bài 12). Số nhiều: die Ohren.", "example": "Ein Ohr tut ihm weh.", "example_vi": "Một bên tai làm anh ấy đau."},
        {"word": "Bein", "article": "das", "gender": "das", "plural": "die Beine", "indefinite": "ein Bein", "negation": "kein Bein", "meaning": "chân (cả cẳng)", "category": "Körper & Gesundheit - Bài 12", "rule": "Danh từ giống das trong chủ đề Cơ thể & Sức khỏe (Bài 12). Số nhiều: die Beine.", "example": "Sie hat lange Beine.", "example_vi": "Cô ấy có đôi chân dài."},
        {"word": "Herz", "article": "das", "gender": "das", "plural": "die Herzen", "indefinite": "ein Herz", "negation": "kein Herz", "meaning": "tim", "category": "Körper & Gesundheit - Bài 12", "rule": "Danh từ giống das trong chủ đề Cơ thể & Sức khỏe (Bài 12). Số nhiều: die Herzen.", "example": "Mein Herz schlägt schnell.", "example_vi": "Tim tôi đập nhanh."},
        {"word": "Knie", "article": "das", "gender": "das", "plural": "die Knie", "indefinite": "ein Knie", "negation": "kein Knie", "meaning": "đầu gối", "category": "Körper & Gesundheit - Bài 12", "rule": "Danh từ giống das trong chủ đề Cơ thể & Sức khỏe (Bài 12). Số nhiều: die Knie.", "example": "Mein Knie tut beim Laufen weh.", "example_vi": "Đầu gối tôi đau khi chạy."},
        {"word": "Haar", "article": "das", "gender": "das", "plural": "die Haare", "indefinite": "ein Haar", "negation": "kein Haar", "meaning": "tóc", "category": "Körper & Gesundheit - Bài 12", "rule": "Danh từ giống das trong chủ đề Cơ thể & Sức khỏe (Bài 12). Số nhiều: die Haare.", "example": "Sie wäscht ihre Haare jeden Tag.", "example_vi": "Cô ấy gội đầu mỗi ngày."},
        {"word": "Gesicht", "article": "das", "gender": "das", "plural": "die Gesichter", "indefinite": "ein Gesicht", "negation": "kein Gesicht", "meaning": "khuôn mặt", "category": "Körper & Gesundheit - Bài 12", "rule": "Danh từ giống das trong chủ đề Cơ thể & Sức khỏe (Bài 12). Số nhiều: die Gesichter.", "example": "Wasch dir das Gesicht!", "example_vi": "Hãy rửa mặt đi!"},
        {"word": "Hausarzt", "article": "der", "gender": "der", "plural": "die Hausärzte", "indefinite": "ein Hausarzt", "negation": "kein Hausarzt", "meaning": "bác sĩ gia đình (nam)", "category": "Körper & Gesundheit - Bài 12", "rule": "Danh từ giống der trong chủ đề Cơ thể & Sức khỏe (Bài 12). Số nhiều: die Hausärzte.", "example": "Ich muss zum Hausarzt gehen.", "example_vi": "Tôi phải đi bác sĩ gia đình."},
        {"word": "Schmerz", "article": "der", "gender": "der", "plural": "die Schmerzen", "indefinite": "ein Schmerz", "negation": "kein Schmerz", "meaning": "cơn đau", "category": "Körper & Gesundheit - Bài 12", "rule": "Từ ghép với Schmerzen luôn ở số nhiều khi nói về cơn đau nhức.", "example": "Ich habe starke Zahnschmerzen.", "example_vi": "Tôi bị đau răng dữ dội."},
        {"word": "Hustensaft", "article": "der", "gender": "der", "plural": "die Hustensäfte", "indefinite": "ein Hustensaft", "negation": "kein Hustensaft", "meaning": "siro ho", "category": "Körper & Gesundheit - Bài 12", "rule": "Danh từ giống der trong chủ đề Cơ thể & Sức khỏe (Bài 12). Số nhiều: die Hustensäfte.", "example": "Nehmen Sie diesen Hustensaft!", "example_vi": "Ngài hãy uống siro ho này!"},
        {"word": "Schnupfen", "article": "der", "gender": "der", "plural": "*(nur Sg.)*", "indefinite": "ein Schnupfen", "negation": "kein Schnupfen", "meaning": "bệnh sổ mũi", "category": "Körper & Gesundheit - Bài 12", "rule": "Danh từ giống der trong chủ đề Cơ thể & Sức khỏe (Bài 12). Số nhiều: *(nur Sg.)*.", "example": "Bei Schnupfen brauche ich Taschentücher.", "example_vi": "Khi sổ mũi tôi cần khăn giấy."},
        {"word": "Husten", "article": "der", "gender": "der", "plural": "*(nur Sg.)*", "indefinite": "ein Husten", "negation": "kein Husten", "meaning": "bệnh ho", "category": "Körper & Gesundheit - Bài 12", "rule": "Danh từ giống der trong chủ đề Cơ thể & Sức khỏe (Bài 12). Số nhiều: *(nur Sg.)*.", "example": "Dein Husten klingt schlimm.", "example_vi": "Tiếng ho của bạn nghe tệ đấy."},
        {"word": "Ratschlag", "article": "der", "gender": "der", "plural": "die Ratschläge", "indefinite": "ein Ratschlag", "negation": "kein Ratschlag", "meaning": "lời khuyên", "category": "Körper & Gesundheit - Bài 12", "rule": "Danh từ giống der trong chủ đề Cơ thể & Sức khỏe (Bài 12). Số nhiều: die Ratschläge.", "example": "Der Arzt gibt mir einen guten Ratschlag.", "example_vi": "Bác sĩ cho tôi một lời khuyên tốt."},
        {"word": "Hausärztin", "article": "die", "gender": "die", "plural": "die Hausärztinnen", "indefinite": "eine Hausärztin", "negation": "keine Hausärztin", "meaning": "bác sĩ gia đình (nữ)", "category": "Körper & Gesundheit - Bài 12", "rule": "Danh từ giống die trong chủ đề Cơ thể & Sức khỏe (Bài 12). Số nhiều: die Hausärztinnen.", "example": "Ich habe einen Termin bei der Hausärztin.", "example_vi": "Tôi có lịch hẹn với bác sĩ nữ."},
        {"word": "Patientin", "article": "die", "gender": "die", "plural": "die Patientinnen", "indefinite": "eine Patientin", "negation": "keine Patientin", "meaning": "bệnh nhân (nữ)", "category": "Körper & Gesundheit - Bài 12", "rule": "Danh từ giống die trong chủ đề Cơ thể & Sức khỏe (Bài 12). Số nhiều: die Patientinnen.", "example": "Die Patientin wartet schon lange.", "example_vi": "Bệnh nhân nữ đã đợi lâu rồi."},
        {"word": "Entspannung", "article": "die", "gender": "die", "plural": "*(nur Sg.)*", "indefinite": "eine Entspannung", "negation": "keine Entspannung", "meaning": "sự thư giãn", "category": "Körper & Gesundheit - Bài 12", "rule": "Hậu tố -ung luôn mang giống cái (die), số nhiều thêm -en.", "example": "Yoga ist gut für die Entspannung.", "example_vi": "Yoga tốt cho sự thư giãn."},
        {"word": "Konzentration", "article": "die", "gender": "die", "plural": "*(nur Sg.)*", "indefinite": "eine Konzentration", "negation": "keine Konzentration", "meaning": "sự tập trung", "category": "Körper & Gesundheit - Bài 12", "rule": "Danh từ giống die trong chủ đề Cơ thể & Sức khỏe (Bài 12). Số nhiều: *(nur Sg.)*.", "example": "Die Konzentration fällt mir schwer.", "example_vi": "Sự tập trung thật khó với tôi."},
        {"word": "Bewegung", "article": "die", "gender": "die", "plural": "*(nur Sg.)*", "indefinite": "eine Bewegung", "negation": "keine Bewegung", "meaning": "sự vận động", "category": "Körper & Gesundheit - Bài 12", "rule": "Hậu tố -ung luôn mang giống cái (die), số nhiều thêm -en.", "example": "Bewegung ist wichtig für die Gesundheit.", "example_vi": "Vận động rất quan trọng cho sức khỏe."},
        {"word": "Versichertenkarte", "article": "die", "gender": "die", "plural": "die -karten", "indefinite": "eine Versichertenkarte", "negation": "keine Versichertenkarte", "meaning": "thẻ BHYT", "category": "Körper & Gesundheit - Bài 12", "rule": "Danh từ giống die trong chủ đề Cơ thể & Sức khỏe (Bài 12). Số nhiều: die -karten.", "example": "Ich brauche Ihre Versichertenkarte.", "example_vi": "Tôi cần thẻ BHYT của ngài."},
        {"word": "Arztkosten", "article": "die", "gender": "die", "plural": "*(nur Pl.)*", "indefinite": "eine Arztkosten", "negation": "keine Arztkosten", "meaning": "chi phí y tế", "category": "Körper & Gesundheit - Bài 12", "rule": "Danh từ giống die trong chủ đề Cơ thể & Sức khỏe (Bài 12). Số nhiều: *(nur Pl.)*.", "example": "Die Versicherung bezahlt die Arztkosten.", "example_vi": "Bảo hiểm chi trả chi phí y tế."},
        {"word": "Entzündung", "article": "die", "gender": "die", "plural": "die Entzündungen", "indefinite": "eine Entzündung", "negation": "keine Entzündung", "meaning": "chứng viêm", "category": "Körper & Gesundheit - Bài 12", "rule": "Hậu tố -ung luôn mang giống cái (die), số nhiều thêm -en.", "example": "Er hat eine Halsentzündung.", "example_vi": "Anh ấy bị viêm họng."},
        {"word": "Zigarette", "article": "die", "gender": "die", "plural": "die Zigaretten", "indefinite": "eine Zigarette", "negation": "keine Zigarette", "meaning": "điếu thuốc lá", "category": "Körper & Gesundheit - Bài 12", "rule": "Danh từ giống die trong chủ đề Cơ thể & Sức khỏe (Bài 12). Số nhiều: die Zigaretten.", "example": "Zigaretten sind ungesund.", "example_vi": "Thuốc lá thì không tốt cho sức khỏe."},
        {"word": "Salbe", "article": "die", "gender": "die", "plural": "die Salben", "indefinite": "eine Salbe", "negation": "keine Salbe", "meaning": "thuốc mỡ", "category": "Körper & Gesundheit - Bài 12", "rule": "Danh từ giống die trong chủ đề Cơ thể & Sức khỏe (Bài 12). Số nhiều: die Salben.", "example": "Diese Salbe hilft gegen Rückenschmerzen.", "example_vi": "Thuốc mỡ này giúp trị đau lưng."},
        {"word": "Erkältung", "article": "die", "gender": "die", "plural": "die Erkältungen", "indefinite": "eine Erkältung", "negation": "keine Erkältung", "meaning": "chứng cảm lạnh", "category": "Körper & Gesundheit - Bài 12", "rule": "Hậu tố -ung luôn mang giống cái (die), số nhiều thêm -en.", "example": "Mit einer Erkältung soll man im Bett bleiben.", "example_vi": "Khi bị cảm lạnh nên nằm nghỉ."},
        {"word": "Gesundheit", "article": "die", "gender": "die", "plural": "*(nur Sg.)*", "indefinite": "eine Gesundheit", "negation": "keine Gesundheit", "meaning": "sức khỏe", "category": "Körper & Gesundheit - Bài 12", "rule": "Danh từ giống die trong chủ đề Cơ thể & Sức khỏe (Bài 12). Số nhiều: *(nur Sg.)*.", "example": "Gesundheit ist das Wichtigste im Leben.", "example_vi": "Sức khỏe là điều quan trọng nhất."},
        {"word": "Tablette", "article": "die", "gender": "die", "plural": "die Tabletten", "indefinite": "eine Tablette", "negation": "keine Tablette", "meaning": "thuốc viên", "category": "Körper & Gesundheit - Bài 12", "rule": "Danh từ giống die trong chủ đề Cơ thể & Sức khỏe (Bài 12). Số nhiều: die Tabletten.", "example": "Nehmen Sie täglich zwei Tabletten!", "example_vi": "Mỗi ngày uống hai viên thuốc!"},
        {"word": "Fieber", "article": "das", "gender": "das", "plural": "*(nur Sg.)*", "indefinite": "ein Fieber", "negation": "kein Fieber", "meaning": "cơn sốt", "category": "Körper & Gesundheit - Bài 12", "rule": "Danh từ giống das trong chủ đề Cơ thể & Sức khỏe (Bài 12). Số nhiều: *(nur Sg.)*.", "example": "Das Kind hat hohes Fieber.", "example_vi": "Đứa trẻ bị sốt cao."},
        {"word": "Medikament", "article": "das", "gender": "das", "plural": "die Medikamente", "indefinite": "ein Medikament", "negation": "kein Medikament", "meaning": "thuốc men", "category": "Körper & Gesundheit - Bài 12", "rule": "Danh từ giống das trong chủ đề Cơ thể & Sức khỏe (Bài 12). Số nhiều: die Medikamente.", "example": "Nehmen Sie das Medikament nach dem Essen.", "example_vi": "Hãy uống thuốc sau bữa ăn."},
        {"word": "Rezept", "article": "das", "gender": "das", "plural": "die Rezepte", "indefinite": "ein Rezept", "negation": "kein Rezept", "meaning": "đơn thuốc", "category": "Körper & Gesundheit - Bài 12", "rule": "Danh từ giống das trong chủ đề Cơ thể & Sức khỏe (Bài 12). Số nhiều: die Rezepte.", "example": "Der Arzt schreibt mir ein Rezept.", "example_vi": "Bác sĩ viết cho tôi một đơn thuốc."}
    );
}

// =============================================================================
// BỔ SUNG 12 DANH TỪ BÀI 13 (A1 - ÔN TẬP TỔNG HỢP & GIAO TIẾP CAFE)
// =============================================================================
if (typeof GERMAN_LEXIKON_DB !== 'undefined') {
    GERMAN_LEXIKON_DB.push(
        {"word": "Kaffee", "article": "der", "gender": "der", "plural": "die Kaffees", "indefinite": "ein Kaffee", "negation": "kein Kaffee", "meaning": "cà phê", "category": "Ôn tập A1 - Bài 13", "rule": "Danh từ giống der trong chủ đề Giao tiếp Cafe (Bài 13).", "example": "Ich trinke meinen Kaffee immer mit viel Zucker.", "example_vi": "Tôi luôn uống cà phê của mình với nhiều đường."},
        {"word": "Tee", "article": "der", "gender": "der", "plural": "die Tees", "indefinite": "ein Tee", "negation": "kein Tee", "meaning": "trà", "category": "Ôn tập A1 - Bài 13", "rule": "Danh từ giống der trong chủ đề Giao tiếp Cafe (Bài 13).", "example": "Möchtest du eine Tasse schwarzen Tee?", "example_vi": "Bạn có muốn một tách trà đen không?"},
        {"word": "Zucker", "article": "der", "gender": "der", "plural": "*(nur Sg.)*", "indefinite": "ein Zucker", "negation": "kein Zucker", "meaning": "đường", "category": "Ôn tập A1 - Bài 13", "rule": "Danh từ chỉ vật chất, thông thường không có số nhiều *(nur Sg.)*.", "example": "Zwei Kaffee mit Zucker, bitte!", "example_vi": "Xin cho hai cà phê có đường!"},
        {"word": "Käse", "article": "der", "gender": "der", "plural": "die Käse", "indefinite": "ein Käse", "negation": "kein Käse", "meaning": "phô mai", "category": "Ôn tập A1 - Bài 13", "rule": "Danh từ giống der.", "example": "Wir kaufen frischen Käse im Supermarkt.", "example_vi": "Chúng tôi mua phô mai tươi ở siêu thị."},
        {"word": "Salat", "article": "der", "gender": "der", "plural": "die Salate", "indefinite": "ein Salat", "negation": "kein Salat", "meaning": "rau xà lách, món salad", "category": "Ôn tập A1 - Bài 13", "rule": "Danh từ giống der, số nhiều: die Salate.", "example": "Ich mache heute Abend einen Salat.", "example_vi": "Tối nay tôi làm một món xà lách."},
        {"word": "Hund", "article": "der", "gender": "der", "plural": "die Hunde", "indefinite": "ein Hund", "negation": "kein Hund", "meaning": "con chó", "category": "Ôn tập A1 - Bài 13", "rule": "Danh từ giống der, số nhiều: die Hunde.", "example": "Der Hund schläft gemütlich auf dem Sofa.", "example_vi": "Chú chó đang ngủ thoải mái trên ghế sofa."},
        {"word": "Brief", "article": "der", "gender": "der", "plural": "die Briefe", "indefinite": "ein Brief", "negation": "kein Brief", "meaning": "bức thư", "category": "Ôn tập A1 - Bài 13", "rule": "Danh từ giống der, số nhiều: die Briefe.", "example": "Anna schreibt einen langen Brief an ihre Oma.", "example_vi": "Anna viết một bức thư dài cho bà của cô ấy."},
        {"word": "Eis", "article": "das", "gender": "das", "plural": "*(nur Sg.)*", "indefinite": "ein Eis", "negation": "kein Eis", "meaning": "kem, đá", "category": "Ôn tập A1 - Bài 13", "rule": "Danh từ giống das, thường dùng không có số nhiều *(nur Sg.)*.", "example": "Ich esse gern Eis.", "example_vi": "Tôi thích ăn kem."},
        {"word": "Futter", "article": "das", "gender": "das", "plural": "*(nur Sg.)*", "indefinite": "ein Futter", "negation": "kein Futter", "meaning": "thức ăn thú cưng", "category": "Ôn tập A1 - Bài 13", "rule": "Danh từ giống das dành riêng cho thức ăn thú cưng *(nur Sg.)*.", "example": "Hannes gibt der Katze das Futter.", "example_vi": "Hannes cho mèo ăn thức ăn."},
        {"word": "Hotel", "article": "das", "gender": "das", "plural": "die Hotels", "indefinite": "ein Hotel", "negation": "kein Hotel", "meaning": "khách sạn", "category": "Ôn tập A1 - Bài 13", "rule": "Từ mượn quốc tế giống das, số nhiều thêm -s: die Hotels.", "example": "Schläfst du im Hotel?", "example_vi": "Bạn có ngủ ở khách sạn không?"},
        {"word": "Rathaus", "article": "das", "gender": "das", "plural": "die Rathäuser", "indefinite": "ein Rathaus", "negation": "kein Rathaus", "meaning": "tòa thị chính", "category": "Ôn tập A1 - Bài 13", "rule": "Từ ghép der Rat + das Haus mang giống của từ cuối (das). Số nhiều: die Rathäuser.", "example": "Die Touristen besuchen das alte Rathaus.", "example_vi": "Du khách tham quan tòa thị chính cũ."},
        {"word": "Gemüse", "article": "das", "gender": "das", "plural": "*(nur Sg.)*", "indefinite": "ein Gemüse", "negation": "kein Gemüse", "meaning": "rau củ", "category": "Ôn tập A1 - Bài 13", "rule": "Danh từ tập hợp giống das, không có số nhiều *(nur Sg.)*.", "example": "Gemüse ist sehr gesund für den Körper.", "example_vi": "Rau củ rất tốt cho sức khỏe cơ thể."},
        {"word": "Mädchen", "article": "das", "gender": "das", "plural": "die Mädchen", "indefinite": "ein Mädchen", "negation": "kein Mädchen", "meaning": "cô bé", "category": "Ôn tập A1 - Bài 13", "rule": "Danh từ kết thúc bằng -chen luôn mang giống trung (das).", "example": "Das Mädchen liest ein Buch.", "example_vi": "Cô bé đang đọc một quyển sách."},
        {"word": "Freund", "article": "der", "gender": "der", "plural": "die Freunde", "indefinite": "ein Freund", "negation": "kein Freund", "meaning": "bạn", "category": "Ôn tập A1 - Bài 13", "rule": "Danh từ giống đực, số nhiều thêm -e: die Freunde.", "example": "Wann triffst du deine Freunde?", "example_vi": "Khi nào bạn gặp bạn bè của mình?"},
        {"word": "Fußball", "article": "der", "gender": "der", "plural": "die Fußbälle", "indefinite": "ein Fußball", "negation": "kein Fußball", "meaning": "bóng đá", "category": "Ôn tập A1 - Bài 13", "rule": "Danh từ ghép giống der, số nhiều biến âm a→ä và thêm -e: die Fußbälle.", "example": "Die Kinder spielen Fußball.", "example_vi": "Bọn trẻ đang chơi bóng đá."},
        {"word": "Musik", "article": "die", "gender": "die", "plural": "*(nur Sg.)*", "indefinite": "eine Musik", "negation": "keine Musik", "meaning": "âm nhạc", "category": "Ôn tập A1 - Bài 13", "rule": "Danh từ giống cái (hậu tố -ik), không dùng số nhiều *(nur Sg.)*.", "example": "Karin hört Musik.", "example_vi": "Karin đang nghe nhạc."},
        {"word": "Tennis", "article": "das", "gender": "das", "plural": "*(nur Sg.)*", "indefinite": "ein Tennis", "negation": "kein Tennis", "meaning": "quần vợt", "category": "Ôn tập A1 - Bài 13", "rule": "Tên môn thể thao giống das, không dùng số nhiều *(nur Sg.)*.", "example": "Spielt ihr Tennis?", "example_vi": "Các bạn có chơi quần vợt không?"},
        {"word": "Tourist", "article": "der", "gender": "der", "plural": "die Touristen", "indefinite": "ein Tourist", "negation": "kein Tourist", "meaning": "khách du lịch", "category": "Ôn tập A1 - Bài 13", "rule": "Danh từ giống đực (hậu tố -ist), số nhiều thêm -en: die Touristen.", "example": "Die Touristen besuchen das Rathaus.", "example_vi": "Khách du lịch tham quan tòa thị chính."},
        {"word": "Speisekarte", "article": "die", "gender": "die", "plural": "die Speisekarten", "indefinite": "eine Speisekarte", "negation": "keine Speisekarte", "meaning": "thực đơn", "category": "Ôn tập A1 - Bài 13", "rule": "Danh từ ghép (die Speise + die Karte), lấy giống theo thành phần cuối die Karte; số nhiều thêm -n: die Speisekarten.", "example": "Wir lesen zusammen die Speisekarte.", "example_vi": "Chúng tôi cùng nhau đọc thực đơn."}
    );
}

// =============================================================================
// BỔ SUNG 12 DANH TỪ MỚI BÀI 14 (38 danh từ khác đã có từ Bài 1->13)
// =============================================================================
if (typeof GERMAN_LEXIKON_DB !== 'undefined') {
    GERMAN_LEXIKON_DB.push(
        {"word": "Bild", "article": "das", "gender": "das", "plural": "die Bilder", "indefinite": "ein Bild", "negation": "kein Bild", "meaning": "bức tranh", "category": "Ôn tập A1 - Bài 14", "rule": "Danh từ giống das, số nhiều thêm -er: die Bilder.", "example": "Ich suche ein Bild.", "example_vi": "Tôi tìm một bức tranh."},
        {"word": "Zeitung", "article": "die", "gender": "die", "plural": "die Zeitungen", "indefinite": "eine Zeitung", "negation": "keine Zeitung", "meaning": "tờ báo", "category": "Ôn tập A1 - Bài 14", "rule": "Danh từ có đuôi -ung luôn mang giống cái (die), số nhiều thêm -en: die Zeitungen.", "example": "Er liest eine Zeitung.", "example_vi": "Anh ấy đọc một tờ báo."},
        {"word": "Film", "article": "der", "gender": "der", "plural": "die Filme", "indefinite": "ein Film", "negation": "kein Film", "meaning": "bộ phim", "category": "Ôn tập A1 - Bài 14", "rule": "Danh từ giống đực (der), ở Akkusativ đổi thành den/einen Film.", "example": "Der Film fängt um acht Uhr an.", "example_vi": "Bộ phim bắt đầu lúc tám giờ."},
        {"word": "Konzert", "article": "das", "gender": "das", "plural": "die Konzerte", "indefinite": "ein Konzert", "negation": "kein Konzert", "meaning": "buổi hòa nhạc", "category": "Ôn tập A1 - Bài 14", "rule": "Danh từ giống das, số nhiều thêm -e: die Konzerte.", "example": "Das Konzert ist am Samstag.", "example_vi": "Buổi hòa nhạc diễn ra vào thứ Bảy."},
        {"word": "Party", "article": "die", "gender": "die", "plural": "die Partys", "indefinite": "eine Party", "negation": "keine Party", "meaning": "bữa tiệc", "category": "Ôn tập A1 - Bài 14", "rule": "Danh từ giống die, số nhiều thêm -s: die Partys.", "example": "Die Party fängt am Samstag an.", "example_vi": "Bữa tiệc bắt đầu vào thứ Bảy."},
        {"word": "Fest", "article": "das", "gender": "das", "plural": "die Feste", "indefinite": "ein Fest", "negation": "kein Fest", "meaning": "lễ hội", "category": "Ôn tập A1 - Bài 14", "rule": "Danh từ giống das, số nhiều thêm -e: die Feste.", "example": "Das Fest ist am Sonntag.", "example_vi": "Lễ hội diễn ra vào Chủ nhật."},
        {"word": "Arbeit", "article": "die", "gender": "die", "plural": "*(nur Sg.)*", "indefinite": "eine Arbeit", "negation": "keine Arbeit", "meaning": "công việc", "category": "Ôn tập A1 - Bài 14", "rule": "Danh từ giống cái (die), nghĩa chung chỉ công việc dùng ở số ít *(nur Sg.)*.", "example": "Meine Arbeit fängt um acht Uhr an.", "example_vi": "Công việc của tôi bắt đầu lúc tám giờ."},
        {"word": "Chef", "article": "der", "gender": "der", "plural": "die Chefs", "indefinite": "ein Chef", "negation": "kein Chef", "meaning": "ông / bà chủ, sếp", "category": "Ôn tập A1 - Bài 14", "rule": "Danh từ giống đực (der), số nhiều thêm -s: die Chefs.", "example": "Unser Chef ist nett.", "example_vi": "Sếp của chúng tôi tốt bụng."},
        {"word": "Stress", "article": "der", "gender": "der", "plural": "*(nur Sg.)*", "indefinite": "ein Stress", "negation": "kein Stress", "meaning": "căng thẳng", "category": "Ôn tập A1 - Bài 14", "rule": "Danh từ giống đực (der), không đếm được *(nur Sg.)*. Ở Akkusativ phủ định dùng keinen Stress.", "example": "Wir hatten keinen Stress.", "example_vi": "Chúng tôi đã không bị căng thẳng."},
        {"word": "Suppe", "article": "die", "gender": "die", "plural": "die Suppen", "indefinite": "eine Suppe", "negation": "keine Suppe", "meaning": "món súp", "category": "Ôn tập A1 - Bài 14", "rule": "Danh từ kết thúc bằng -e mang giống cái (die), số nhiều thêm -n: die Suppen.", "example": "Wir nehmen eine Suppe.", "example_vi": "Chúng tôi gọi một món súp."},
        {"word": "Eltern", "article": "die", "gender": "die", "plural": "*(nur Pl.)*", "indefinite": "-", "negation": "keine Eltern", "meaning": "bố mẹ", "category": "Ôn tập A1 - Bài 14", "rule": "Danh từ chỉ tồn tại ở dạng số nhiều *(nur Pl.)*, dùng mạo từ sở hữu thêm -e (meine Eltern).", "example": "Meine Eltern wohnen in Hue.", "example_vi": "Bố mẹ tôi sống ở Huế."},
        {"word": "Tochter", "article": "die", "gender": "die", "plural": "die Töchter", "indefinite": "eine Tochter", "negation": "keine Tochter", "meaning": "con gái", "category": "Ôn tập A1 - Bài 14", "rule": "Danh từ giống cái (die), số nhiều biến âm o→ö: die Töchter.", "example": "Ihre Tochter heißt Maria.", "example_vi": "Con gái của họ tên là Maria."}
    );
}

// =============================================================================
// BỔ SUNG 12 DANH TỪ MỚI BÀI 13 (§2+3 - ÔN TẬP A1) - CHỈ THÊM, KHÔNG SỬA CŨ
// =============================================================================
if (typeof GERMAN_LEXIKON_DB !== 'undefined') {
    GERMAN_LEXIKON_DB.push(
        {"word": "Laptop", "article": "der", "gender": "der", "plural": "die Laptops", "indefinite": "ein Laptop", "negation": "kein Laptop", "meaning": "máy tính xách tay", "category": "Đồ dùng lớp học", "rule": "Danh từ giống đực (der), số nhiều thêm -s: die Laptops.", "example": "Mein Laptop ist neu.", "example_vi": "Máy tính xách tay của tôi còn mới."},
        {"word": "Radio", "article": "das", "gender": "das", "plural": "die Radios", "indefinite": "ein Radio", "negation": "kein Radio", "meaning": "cái đài", "category": "Đồ dùng lớp học", "rule": "Danh từ giống trung (das), số nhiều thêm -s: die Radios.", "example": "Das ist kein Radio.", "example_vi": "Đây không phải cái đài."},
        {"word": "Tür", "article": "die", "gender": "die", "plural": "die Türen", "indefinite": "eine Tür", "negation": "keine Tür", "meaning": "cửa ra vào", "category": "Đồ dùng lớp học", "rule": "Danh từ giống cái (die), số nhiều thêm -en: die Türen.", "example": "Die Tür ist alt.", "example_vi": "Cánh cửa thì cũ."},
        {"word": "Land", "article": "das", "gender": "das", "plural": "die Länder", "indefinite": "ein Land", "negation": "kein Land", "meaning": "đất nước", "category": "Quốc gia & Ngôn ngữ", "rule": "Danh từ giống trung (das), số nhiều biến âm a→ä và thêm -er: die Länder.", "example": "Deutschland ist ein Land in Europa.", "example_vi": "Đức là một đất nước ở châu Âu."},
        {"word": "Sprache", "article": "die", "gender": "die", "plural": "die Sprachen", "indefinite": "eine Sprache", "negation": "keine Sprache", "meaning": "ngôn ngữ", "category": "Quốc gia & Ngôn ngữ", "rule": "Danh từ kết thúc bằng -e thường mang giống cái (die), số nhiều thêm -n: die Sprachen.", "example": "Welche Sprache sprichst du?", "example_vi": "Bạn nói ngôn ngữ nào?"},
        {"word": "Muttersprache", "article": "die", "gender": "die", "plural": "die Muttersprachen", "indefinite": "eine Muttersprache", "negation": "keine Muttersprache", "meaning": "tiếng mẹ đẻ", "category": "Quốc gia & Ngôn ngữ", "rule": "Danh từ ghép (die Mutter + die Sprache) lấy giống cái (die) theo die Sprache.", "example": "Meine Muttersprache ist Vietnamesisch.", "example_vi": "Tiếng mẹ đẻ của tôi là tiếng Việt."},
        {"word": "Hauptstadt", "article": "die", "gender": "die", "plural": "die Hauptstädte", "indefinite": "eine Hauptstadt", "negation": "keine Hauptstadt", "meaning": "thủ đô", "category": "Quốc gia & Ngôn ngữ", "rule": "Danh từ ghép lấy giống theo die Stadt, số nhiều biến âm a→ä và thêm -e: die Hauptstädte.", "example": "Berlin ist die Hauptstadt von Deutschland.", "example_vi": "Berlin là thủ đô của nước Đức."},
        {"word": "Karte", "article": "die", "gender": "die", "plural": "die Karten", "indefinite": "eine Karte", "negation": "keine Karte", "meaning": "bản đồ; tấm thẻ", "category": "Phương hướng & Bản đồ", "rule": "Danh từ kết thúc bằng -e mang giống cái (die), số nhiều thêm -n: die Karten.", "example": "Auf der Karte siehst du Europa.", "example_vi": "Trên bản đồ bạn thấy châu Âu."},
        {"word": "Deutschkurs", "article": "der", "gender": "der", "plural": "die Deutschkurse", "indefinite": "ein Deutschkurs", "negation": "kein Deutschkurs", "meaning": "lớp / khóa tiếng Đức", "category": "Đồ dùng lớp học", "rule": "Danh từ ghép lấy giống theo der Kurs (der), số nhiều: die Deutschkurse.", "example": "Wir sind im Deutschkurs.", "example_vi": "Chúng tôi đang ở lớp tiếng Đức."},
        {"word": "Bar", "article": "die", "gender": "die", "plural": "die Bars", "indefinite": "eine Bar", "negation": "keine Bar", "meaning": "quán bar", "category": "Quốc gia & Ngôn ngữ", "rule": "Danh từ giống cái (die), số nhiều thêm -s: die Bars.", "example": "Gestern war ich in der Bar.", "example_vi": "Hôm qua tôi ở quán bar."},
        {"word": "Oper", "article": "die", "gender": "die", "plural": "die Opern", "indefinite": "eine Oper", "negation": "keine Oper", "meaning": "nhà hát opera", "category": "Quốc gia & Ngôn ngữ", "rule": "Danh từ giống cái (die), số nhiều thêm -n: die Opern.", "example": "Wir waren gestern in der Oper.", "example_vi": "Hôm qua chúng tôi ở nhà hát opera."}
    );
}

// =============================================================================
// BỔ SUNG 39 DANH TỪ MỚI BÀI 15 (§6+7) — BỎ QUA 'Sprache' & 'Tochter' ĐÃ CÓ TỪ BÀI TRƯỚC
// =============================================================================
if (typeof GERMAN_LEXIKON_DB !== 'undefined') {
    GERMAN_LEXIKON_DB.push(
        {"word": "Erdgeschoss", "article": "das", "gender": "das", "plural": "die Erdgeschosse", "indefinite": "ein Erdgeschoss", "negation": "kein Erdgeschoss", "meaning": "tầng trệt", "category": "Tòa nhà & Vị trí", "rule": "Danh từ giống trung (das); ở Dativ dùng im Erdgeschoss (= in dem Erdgeschoss).", "example": "Der Eingang liegt im Erdgeschoss.", "example_vi": "Lối vào nằm ở tầng trệt."},
        {"word": "Etage", "article": "die", "gender": "die", "plural": "die Etagen", "indefinite": "eine Etage", "negation": "keine Etage", "meaning": "tầng (từ tầng 2 VN trở lên)", "category": "Tòa nhà & Vị trí", "rule": "Danh từ đuôi -e mang giống cái (die), số nhiều thêm -n: die Etagen; die erste Etage = tầng 2 VN.", "example": "Das Büro liegt in der ersten Etage.", "example_vi": "Văn phòng nằm ở tầng một (tầng 2 theo cách đếm VN)."},
        {"word": "Eingang", "article": "der", "gender": "der", "plural": "die Eingänge", "indefinite": "ein Eingang", "negation": "kein Eingang", "meaning": "lối vào", "category": "Tòa nhà & Vị trí", "rule": "Danh từ giống đực (der), số nhiều biến âm a→ä và thêm -e: die Eingänge.", "example": "Der Eingang ist links.", "example_vi": "Lối vào ở bên trái."},
        {"word": "Ausgang", "article": "der", "gender": "der", "plural": "die Ausgänge", "indefinite": "ein Ausgang", "negation": "kein Ausgang", "meaning": "lối ra", "category": "Tòa nhà & Vị trí", "rule": "Danh từ giống đực (der), số nhiều biến âm a→ä và thêm -e: die Ausgänge.", "example": "Der Ausgang ist rechts.", "example_vi": "Lối ra ở bên phải."},
        {"word": "Toilette", "article": "die", "gender": "die", "plural": "die Toiletten", "indefinite": "eine Toilette", "negation": "keine Toilette", "meaning": "nhà vệ sinh", "category": "Tòa nhà & Vị trí", "rule": "Danh từ đuôi -e mang giống cái (die), số nhiều thêm -n: die Toiletten.", "example": "Wo ist die Toilette?", "example_vi": "Nhà vệ sinh ở đâu?"},
        {"word": "Bibliothek", "article": "die", "gender": "die", "plural": "die Bibliotheken", "indefinite": "eine Bibliothek", "negation": "keine Bibliothek", "meaning": "thư viện", "category": "Tòa nhà & Vị trí", "rule": "Danh từ giống cái (die), số nhiều thêm -en: die Bibliotheken.", "example": "Die Bibliothek ist sehr groß.", "example_vi": "Thư viện rất rộng."},
        {"word": "Lesesaal", "article": "der", "gender": "der", "plural": "die Lesesäle", "indefinite": "ein Lesesaal", "negation": "kein Lesesaal", "meaning": "phòng đọc", "category": "Tòa nhà & Vị trí", "rule": "Danh từ ghép theo der Saal (der), số nhiều: die Lesesäle.", "example": "Der Lesesaal liegt rechts.", "example_vi": "Phòng đọc nằm bên phải."},
        {"word": "Garderobe", "article": "die", "gender": "die", "plural": "die Garderoben", "indefinite": "eine Garderobe", "negation": "keine Garderobe", "meaning": "chỗ gửi / treo áo khoác", "category": "Tòa nhà & Vị trí", "rule": "Danh từ giống cái (die), số nhiều thêm -n: die Garderoben.", "example": "Meine Jacke hängt an der Garderobe.", "example_vi": "Áo khoác của tôi treo ở chỗ treo áo."},
        {"word": "Post", "article": "die", "gender": "die", "plural": "nur Sg.", "indefinite": "eine Post", "negation": "keine Post", "meaning": "bưu điện", "category": "Tòa nhà & Vị trí", "rule": "Danh từ giống cái (die), thường chỉ dùng ở số ít (nur Sg.).", "example": "Die Post liegt in der vierten Etage.", "example_vi": "Bưu điện nằm ở tầng bốn."},
        {"word": "Café", "article": "das", "gender": "das", "plural": "die Cafés", "indefinite": "ein Café", "negation": "kein Café", "meaning": "quán cà phê", "category": "Tòa nhà & Vị trí", "rule": "Danh từ giống trung (das), số nhiều thêm -s: die Cafés.", "example": "Wir trinken Kaffee im Café.", "example_vi": "Chúng tôi uống cà phê trong quán cà phê."},
        {"word": "Büro", "article": "das", "gender": "das", "plural": "die Büros", "indefinite": "ein Büro", "negation": "kein Büro", "meaning": "văn phòng", "category": "Tòa nhà & Vị trí", "rule": "Danh từ giống trung (das), số nhiều thêm -s: die Büros.", "example": "Mein Büro ist klein.", "example_vi": "Văn phòng của tôi nhỏ."},
        {"word": "Fernseher", "article": "der", "gender": "der", "plural": "die Fernseher", "indefinite": "ein Fernseher", "negation": "kein Fernseher", "meaning": "ti vi", "category": "Đồ vật & Vị trí", "rule": "Danh từ đuôi -er chỉ thiết bị mang giống đực (der), số nhiều giữ nguyên: die Fernseher.", "example": "Unser Fernseher ist neu.", "example_vi": "Ti vi của chúng tôi còn mới."},
        {"word": "Wand", "article": "die", "gender": "die", "plural": "die Wände", "indefinite": "eine Wand", "negation": "keine Wand", "meaning": "bức tường", "category": "Đồ vật & Vị trí", "rule": "Danh từ giống cái (die), số nhiều biến âm a→ä và thêm -e: die Wände.", "example": "Das Foto hängt an der Wand.", "example_vi": "Bức ảnh treo trên tường."},
        {"word": "Fenster", "article": "das", "gender": "das", "plural": "die Fenster", "indefinite": "ein Fenster", "negation": "kein Fenster", "meaning": "cửa sổ", "category": "Đồ vật & Vị trí", "rule": "Danh từ giống trung (das), số nhiều giữ nguyên: die Fenster.", "example": "Der Tisch steht am Fenster.", "example_vi": "Cái bàn đứng cạnh cửa sổ."},
        {"word": "Boden", "article": "der", "gender": "der", "plural": "die Böden", "indefinite": "ein Boden", "negation": "kein Boden", "meaning": "sàn nhà, mặt đất", "category": "Đồ vật & Vị trí", "rule": "Danh từ giống đực (der), số nhiều biến âm o→ö: die Böden.", "example": "Die Flasche liegt auf dem Boden.", "example_vi": "Cái chai nằm trên sàn."},
        {"word": "Flasche", "article": "die", "gender": "die", "plural": "die Flaschen", "indefinite": "eine Flasche", "negation": "keine Flasche", "meaning": "cái chai", "category": "Đồ vật & Vị trí", "rule": "Danh từ giống cái (die), số nhiều thêm -n: die Flaschen.", "example": "Der Wein ist in der Flasche.", "example_vi": "Rượu vang ở trong chai."},
        {"word": "Wein", "article": "der", "gender": "der", "plural": "die Weine", "indefinite": "ein Wein", "negation": "kein Wein", "meaning": "rượu vang", "category": "Đồ vật & Vị trí", "rule": "Danh từ giống đực (der), số nhiều: die Weine.", "example": "Wir trinken heute Wein.", "example_vi": "Hôm nay chúng tôi uống rượu vang."},
        {"word": "Becher", "article": "der", "gender": "der", "plural": "die Becher", "indefinite": "ein Becher", "negation": "kein Becher", "meaning": "cái cốc (không quai)", "category": "Đồ vật & Vị trí", "rule": "Danh từ giống đực (der), số nhiều giữ nguyên: die Becher.", "example": "Der Becher steht neben dem Glas.", "example_vi": "Cái cốc đứng cạnh cái ly."},
        {"word": "Glas", "article": "das", "gender": "das", "plural": "die Gläser", "indefinite": "ein Glas", "negation": "kein Glas", "meaning": "cái ly thủy tinh", "category": "Đồ vật & Vị trí", "rule": "Danh từ giống trung (das), số nhiều biến âm a→ä và thêm -er: die Gläser.", "example": "Das Glas steht neben der Flasche.", "example_vi": "Cái ly đứng cạnh cái chai."},
        {"word": "Aufzug", "article": "der", "gender": "der", "plural": "die Aufzüge", "indefinite": "ein Aufzug", "negation": "kein Aufzug", "meaning": "thang máy", "category": "Tòa nhà & Vị trí", "rule": "Danh từ giống đực (der), số nhiều biến âm u→ü và thêm -e: die Aufzüge.", "example": "Der Aufzug ist links.", "example_vi": "Thang máy ở bên trái."},
        {"word": "Geburtstag", "article": "der", "gender": "der", "plural": "die Geburtstage", "indefinite": "ein Geburtstag", "negation": "kein Geburtstag", "meaning": "sinh nhật, ngày sinh", "category": "Số, Ngày tháng & Gia đình", "rule": "Danh từ ghép theo der Tag (der), số nhiều thêm -e: die Geburtstage.", "example": "Mein Geburtstag ist am dritten März.", "example_vi": "Sinh nhật tôi vào ngày 3 tháng 3."},
        {"word": "Datum", "article": "das", "gender": "das", "plural": "die Daten", "indefinite": "ein Datum", "negation": "kein Datum", "meaning": "ngày tháng", "category": "Số, Ngày tháng & Gia đình", "rule": "Danh từ giống trung (das), số nhiều đặc biệt: die Daten.", "example": "Wie ist das Datum heute?", "example_vi": "Hôm nay là ngày bao nhiêu?"},
        {"word": "Jahr", "article": "das", "gender": "das", "plural": "die Jahre", "indefinite": "ein Jahr", "negation": "kein Jahr", "meaning": "năm", "category": "Số, Ngày tháng & Gia đình", "rule": "Danh từ giống trung (das), số nhiều thêm -e: die Jahre.", "example": "Ein Jahr hat zwölf Monate.", "example_vi": "Một năm có mười hai tháng."},
        {"word": "Monat", "article": "der", "gender": "der", "plural": "die Monate", "indefinite": "ein Monat", "negation": "kein Monat", "meaning": "tháng", "category": "Số, Ngày tháng & Gia đình", "rule": "Danh từ giống đực (der), số nhiều thêm -e: die Monate.", "example": "Der Dezember ist der zwölfte Monat.", "example_vi": "Tháng Mười hai là tháng thứ mười hai."},
        {"word": "Woche", "article": "die", "gender": "die", "plural": "die Wochen", "indefinite": "eine Woche", "negation": "keine Woche", "meaning": "tuần", "category": "Số, Ngày tháng & Gia đình", "rule": "Danh từ đuôi -e mang giống cái (die), số nhiều thêm -n: die Wochen.", "example": "Eine Woche hat sieben Tage.", "example_vi": "Một tuần có bảy ngày."},
        {"word": "Tag", "article": "der", "gender": "der", "plural": "die Tage", "indefinite": "ein Tag", "negation": "kein Tag", "meaning": "ngày", "category": "Số, Ngày tháng & Gia đình", "rule": "Danh từ giống đực (der), số nhiều thêm -e: die Tage.", "example": "Der erste Tag im Jahr ist der erste Januar.", "example_vi": "Ngày đầu tiên của năm là mùng 1 tháng 1."},
        {"word": "Wochenende", "article": "das", "gender": "das", "plural": "die Wochenenden", "indefinite": "ein Wochenende", "negation": "kein Wochenende", "meaning": "cuối tuần", "category": "Số, Ngày tháng & Gia đình", "rule": "Danh từ ghép theo das Ende (das), số nhiều thêm -n: die Wochenenden.", "example": "Am Wochenende muss ich nicht arbeiten.", "example_vi": "Cuối tuần tôi không phải làm việc."},
        {"word": "Lehrer", "article": "der", "gender": "der", "plural": "die Lehrer", "indefinite": "ein Lehrer", "negation": "kein Lehrer", "meaning": "thầy giáo", "category": "Số, Ngày tháng & Gia đình", "rule": "Danh từ chỉ nghề nam giống đực (der), số nhiều giữ nguyên: die Lehrer.", "example": "Unser Lehrer kommt um acht Uhr.", "example_vi": "Thầy giáo của chúng tôi đến lúc tám giờ."},
        {"word": "Lehrerin", "article": "die", "gender": "die", "plural": "die Lehrerinnen", "indefinite": "eine Lehrerin", "negation": "keine Lehrerin", "meaning": "cô giáo", "category": "Số, Ngày tháng & Gia đình", "rule": "Danh từ chỉ nghề nữ đuôi -in luôn giống cái (die), số nhiều thêm -nen: die Lehrerinnen.", "example": "Meine Tochter ist Lehrerin.", "example_vi": "Con gái tôi là giáo viên."},
        {"word": "Telefon", "article": "das", "gender": "das", "plural": "die Telefone", "indefinite": "ein Telefon", "negation": "kein Telefon", "meaning": "điện thoại bàn / cuộc gọi", "category": "Số, Ngày tháng & Gia đình", "rule": "Danh từ giống trung (das), số nhiều thêm -e: die Telefone.", "example": "Am Telefon muss ich freundlich sein.", "example_vi": "Khi nghe điện thoại tôi phải thân thiện."},
        {"word": "Reis", "article": "der", "gender": "der", "plural": "nur Sg.", "indefinite": "ein Reis", "negation": "kein Reis", "meaning": "cơm, gạo", "category": "Số, Ngày tháng & Gia đình", "rule": "Danh từ không đếm được giống đực (der), chỉ dùng số ít (nur Sg.).", "example": "Meine Tochter kocht gern Reis.", "example_vi": "Con gái tôi thích nấu cơm."},
        {"word": "Sohn", "article": "der", "gender": "der", "plural": "die Söhne", "indefinite": "ein Sohn", "negation": "kein Sohn", "meaning": "con trai", "category": "Số, Ngày tháng & Gia đình", "rule": "Danh từ giống đực (der), số nhiều biến âm o→ö và thêm -e: die Söhne.", "example": "Mein Sohn ist am vierten Juli geboren.", "example_vi": "Con trai tôi sinh ngày 4 tháng 7."},
        {"word": "Onkel", "article": "der", "gender": "der", "plural": "die Onkel", "indefinite": "ein Onkel", "negation": "kein Onkel", "meaning": "chú / bác / cậu", "category": "Số, Ngày tháng & Gia đình", "rule": "Danh từ giống đực (der), số nhiều giữ nguyên: die Onkel.", "example": "Mein Onkel wohnt in Hamburg.", "example_vi": "Chú tôi sống ở Hamburg."},
        {"word": "Preis", "article": "der", "gender": "der", "plural": "die Preise", "indefinite": "ein Preis", "negation": "kein Preis", "meaning": "giá", "category": "Số, Ngày tháng & Gia đình", "rule": "Danh từ giống đực (der), số nhiều thêm -e: die Preise.", "example": "Der Preis ist sehr gut.", "example_vi": "Giá rất tốt."},
        {"word": "Euro", "article": "der", "gender": "der", "plural": "die Euro", "indefinite": "ein Euro", "negation": "kein Euro", "meaning": "đồng euro", "category": "Số, Ngày tháng & Gia đình", "rule": "Danh từ giống đực (der), số nhiều dùng die Euro.", "example": "Das Buch kostet zwanzig Euro.", "example_vi": "Quyển sách giá hai mươi euro."},
        {"word": "Zahl", "article": "die", "gender": "die", "plural": "die Zahlen", "indefinite": "eine Zahl", "negation": "keine Zahl", "meaning": "con số", "category": "Số, Ngày tháng & Gia đình", "rule": "Danh từ giống cái (die), số nhiều thêm -en: die Zahlen.", "example": "Ich lerne die Zahlen von eins bis hundert.", "example_vi": "Tôi học các con số từ một đến một trăm."},
        {"word": "Nummer", "article": "die", "gender": "die", "plural": "die Nummern", "indefinite": "eine Nummer", "negation": "keine Nummer", "meaning": "số (thứ tự, số phòng)", "category": "Số, Ngày tháng & Gia đình", "rule": "Danh từ giống cái (die), số nhiều thêm -n: die Nummern.", "example": "Welche Nummer hat dein Zimmer?", "example_vi": "Phòng của bạn số mấy?"},
        {"word": "Kind", "article": "das", "gender": "das", "plural": "die Kinder", "indefinite": "ein Kind", "negation": "kein Kind", "meaning": "đứa trẻ", "category": "Số, Ngày tháng & Gia đình", "rule": "Danh từ giống trung (das), số nhiều thêm -er: die Kinder (Dativ: den Kindern).", "example": "Das Kind hat ein Fahrrad.", "example_vi": "Đứa trẻ có một chiếc xe đạp."}
    );
}


// =============================================================================
// BỔ SUNG 8 DANH TỪ MỚI BÀI 16 (§8+9) — BỎ QUA 32 TỪ ĐÃ CÓ TỪ BÀI TRƯỚC
// =============================================================================
if (typeof GERMAN_LEXIKON_DB !== 'undefined') {
    GERMAN_LEXIKON_DB.push(
        {"word": "Fischmarkt", "article": "der", "gender": "der", "plural": "die Fischmärkte", "indefinite": "ein Fischmarkt", "negation": "kein Fischmarkt", "meaning": "chợ cá", "category": "Chỉ đường & Địa điểm", "rule": "Danh từ ghép lấy giống theo der Markt (der), số nhiều biến âm a→ä: die Fischmärkte.", "example": "Der Fischmarkt ist gleich hier links.", "example_vi": "Chợ cá ở ngay bên trái đây."},
        {"word": "Weg", "article": "der", "gender": "der", "plural": "die Wege", "indefinite": "ein Weg", "negation": "kein Weg", "meaning": "con đường, lối đi", "category": "Chỉ đường & Địa điểm", "rule": "Danh từ giống đực (der), số nhiều thêm -e: die Wege.", "example": "Der Weg zum Bahnhof ist einfach.", "example_vi": "Đường đến nhà ga rất đơn giản."},
        {"word": "Prüfung", "article": "die", "gender": "die", "plural": "die Prüfungen", "indefinite": "eine Prüfung", "negation": "keine Prüfung", "meaning": "kỳ thi, bài thi", "category": "Học tập & Đời sống", "rule": "Danh từ kết thúc bằng -ung luôn mang giống cái (die), số nhiều thêm -en: die Prüfungen.", "example": "Morgen habe ich eine Prüfung.", "example_vi": "Ngày mai tôi có một kỳ thi."},
        {"word": "Test", "article": "der", "gender": "der", "plural": "die Tests", "indefinite": "ein Test", "negation": "kein Test", "meaning": "bài kiểm tra", "category": "Học tập & Đời sống", "rule": "Danh từ giống đực (der), số nhiều thêm -s: die Tests.", "example": "Hast du den Test schon geschrieben?", "example_vi": "Bạn đã làm bài kiểm tra chưa?"},
        {"word": "Blume", "article": "die", "gender": "die", "plural": "die Blumen", "indefinite": "eine Blume", "negation": "keine Blume", "meaning": "bông hoa", "category": "Học tập & Đời sống", "rule": "Danh từ đuôi -e mang giống cái (die), số nhiều thêm -n: die Blumen.", "example": "Sie hat die Blumen fotografiert.", "example_vi": "Cô ấy đã chụp ảnh những bông hoa."},
        {"word": "Schwester", "article": "die", "gender": "die", "plural": "die Schwestern", "indefinite": "eine Schwester", "negation": "keine Schwester", "meaning": "chị / em gái", "category": "Học tập & Đời sống", "rule": "Danh từ chỉ người nữ giới mang giống cái (die), số nhiều thêm -n: die Schwestern.", "example": "Meine Schwester will Deutsch lernen.", "example_vi": "Em gái tôi muốn học tiếng Đức."},
        {"word": "Mutter", "article": "die", "gender": "die", "plural": "die Mütter", "indefinite": "eine Mutter", "negation": "keine Mutter", "meaning": "mẹ", "category": "Học tập & Đời sống", "rule": "Danh từ giống cái (die), số nhiều biến âm u→ü: die Mütter.", "example": "Meine Mutter ist heute krank.", "example_vi": "Hôm nay mẹ tôi bị ốm."},
        {"word": "Hilfe", "article": "die", "gender": "die", "plural": "nur Sg.", "indefinite": "eine Hilfe", "negation": "keine Hilfe", "meaning": "sự giúp đỡ", "category": "Học tập & Đời sống", "rule": "Danh từ trừu tượng đuôi -e mang giống cái (die), thường chỉ dùng ở số ít (nur Sg.).", "example": "Ich brauche deine Hilfe.", "example_vi": "Tôi cần sự giúp đỡ của bạn."}
    );
}
// =============================================================================
// BỔ SUNG 9 DANH TỪ MỚI BÀI 17 (§10+11) — BỎ QUA 41 TỪ ĐÃ CÓ TỪ BÀI TRƯỚC
// =============================================================================
if (typeof GERMAN_LEXIKON_DB !== 'undefined') {
    GERMAN_LEXIKON_DB.push(
        {"word": "Ring", "article": "der", "gender": "der", "plural": "die Ringe", "indefinite": "ein Ring", "negation": "kein Ring", "meaning": "chiếc nhẫn", "category": "Quần áo & Phụ kiện", "rule": "Danh từ giống đực (der), số nhiều thêm -e: die Ringe.", "example": "Sie trägt einen kleinen Ring.", "example_vi": "Cô ấy đeo một chiếc nhẫn nhỏ."},
        {"word": "Kette", "article": "die", "gender": "die", "plural": "die Ketten", "indefinite": "eine Kette", "negation": "keine Kette", "meaning": "dây chuyền", "category": "Quần áo & Phụ kiện", "rule": "Danh từ đuôi -e mang giống cái (die), số nhiều thêm -n: die Ketten.", "example": "Welche Kette gefällt dir am meisten?", "example_vi": "Bạn thích sợi dây chuyền nào nhất?"},
        {"word": "Geschenk", "article": "das", "gender": "das", "plural": "die Geschenke", "indefinite": "ein Geschenk", "negation": "kein Geschenk", "meaning": "món quà", "category": "Quần áo & Phụ kiện", "rule": "Danh từ có tiền tố Ge- thường mang giống trung (das), số nhiều: die Geschenke.", "example": "Lena kauft ein schönes Geschenk.", "example_vi": "Lena mua một món quà đẹp."},
        {"word": "Kamillentee", "article": "der", "gender": "der", "plural": "nur Sg.", "indefinite": "ein Kamillentee", "negation": "kein Kamillentee", "meaning": "trà hoa cúc", "category": "Ẩm thực & Đời sống", "rule": "Danh từ ghép lấy giống theo der Tee (der), viết chuẩn với hai chữ l (Kamille + Tee).", "example": "Er trinkt am liebsten Kamillentee.", "example_vi": "Anh ấy thích uống trà hoa cúc nhất."},
        {"word": "Weißkohl", "article": "der", "gender": "der", "plural": "nur Sg.", "indefinite": "ein Weißkohl", "negation": "kein Weißkohl", "meaning": "bắp cải trắng", "category": "Ẩm thực & Đời sống", "rule": "Danh từ ghép lấy giống theo der Kohl (der), thường dùng ở số ít (nur Sg.).", "example": "Am meisten mag ich Weißkohl.", "example_vi": "Tôi thích ăn bắp cải trắng nhất."},
        {"word": "Traube", "article": "die", "gender": "die", "plural": "die Trauben", "indefinite": "eine Traube", "negation": "keine Traube", "meaning": "quả nho", "category": "Ẩm thực & Đời sống", "rule": "Danh từ đuôi -e mang giống cái (die), số nhiều thêm -n: die Trauben.", "example": "Meine Schwester isst gern Trauben.", "example_vi": "Chị gái tôi thích ăn nho."},
        {"word": "Comic", "article": "der", "gender": "der", "plural": "die Comics", "indefinite": "ein Comic", "negation": "kein Comic", "meaning": "truyện tranh", "category": "Giáo dục & Giải trí", "rule": "Danh từ mượn giống đực (der), số nhiều thêm -s: die Comics.", "example": "Ich lese lieber Bücher als Comics.", "example_vi": "Tôi thích đọc sách hơn truyện tranh."},
        {"word": "Klasse", "article": "die", "gender": "die", "plural": "die Klassen", "indefinite": "eine Klasse", "negation": "keine Klasse", "meaning": "lớp học", "category": "Giáo dục & Giải trí", "rule": "Danh từ đuôi -e mang giống cái (die), số nhiều thêm -n: die Klassen.", "example": "In meiner Klasse lernt Tam am besten.", "example_vi": "Trong lớp tôi thì Tâm học giỏi nhất."},
        {"word": "Katze", "article": "die", "gender": "die", "plural": "die Katzen", "indefinite": "eine Katze", "negation": "keine Katze", "meaning": "con mèo", "category": "Ẩm thực & Đời sống", "rule": "Danh từ đuôi -e mang giống cái (die), số nhiều thêm -n: die Katzen.", "example": "Wir haben eine kleine Katze.", "example_vi": "Chúng tôi có một con mèo nhỏ."}
    );
}
// =============================================================================
// BỔ SUNG 12 DANH TỪ MỚI BÀI 18 (§12) — BỎ QUA 38 TỪ ĐÃ CÓ TỪ BÀI TRƯỚC
// =============================================================================
if (typeof GERMAN_LEXIKON_DB !== 'undefined') {
    GERMAN_LEXIKON_DB.push(
        {"word": "Linie", "article": "die", "gender": "die", "plural": "die Linien", "indefinite": "eine Linie", "negation": "keine Linie", "meaning": "tuyến (xe buýt, tàu)", "category": "Nội quy & Giao thông", "rule": "Danh từ đuôi -e mang giống cái (die), số nhiều thêm -n: die Linien.", "example": "Die Linie drei fährt zum Zentrum.", "example_vi": "Tuyến số 3 chạy đến trung tâm."},
        {"word": "Verbot", "article": "das", "gender": "das", "plural": "die Verbote", "indefinite": "ein Verbot", "negation": "kein Verbot", "meaning": "lệnh cấm", "category": "Nội quy & Giao thông", "rule": "Danh từ giống trung (das), số nhiều thêm -e: die Verbote.", "example": "Hier gilt ein Rauchverbot. Das Verbot ist klar.", "example_vi": "Ở đây áp dụng lệnh cấm hút thuốc. Lệnh cấm rất rõ ràng."},
        {"word": "Regel", "article": "die", "gender": "die", "plural": "die Regeln", "indefinite": "eine Regel", "negation": "keine Regel", "meaning": "quy tắc, nội quy", "category": "Nội quy & Giao thông", "rule": "Danh từ giống cái (die), số nhiều thêm -n: die Regeln.", "example": "Alle müssen diese Regel beachten.", "example_vi": "Mọi người đều phải tuân thủ quy tắc này."},
        {"word": "Schild", "article": "das", "gender": "das", "plural": "die Schilder", "indefinite": "ein Schild", "negation": "kein Schild", "meaning": "biển báo", "category": "Nội quy & Giao thông", "rule": "Danh từ giống trung (das Schild = biển báo), số nhiều thêm -er: die Schilder.", "example": "Siehst du das Schild dort?", "example_vi": "Bạn có thấy tấm biển báo ở kia không?"},
        {"word": "Ausweis", "article": "der", "gender": "der", "plural": "die Ausweise", "indefinite": "ein Ausweis", "negation": "kein Ausweis", "meaning": "thẻ căn cước, giấy tờ tùy thân", "category": "Nội quy & Giao thông", "rule": "Danh từ giống đực (der), số nhiều thêm -e: die Ausweise.", "example": "Zeigen Sie bitte Ihren Ausweis!", "example_vi": "Ngài vui lòng xuất trình giấy tờ tùy thân!"},
        {"word": "Führerschein", "article": "der", "gender": "der", "plural": "die Führerscheine", "indefinite": "ein Führerschein", "negation": "kein Führerschein", "meaning": "bằng lái xe", "category": "Nội quy & Giao thông", "rule": "Danh từ ghép lấy giống theo der Schein (der), số nhiều: die Führerscheine.", "example": "Ohne Führerschein darf man nicht Auto fahren.", "example_vi": "Không có bằng lái xe người ta không được phép lái ô tô."},
        {"word": "Kamera", "article": "die", "gender": "die", "plural": "die Kameras", "indefinite": "eine Kamera", "negation": "keine Kamera", "meaning": "máy ảnh", "category": "Nội quy & Giao thông", "rule": "Danh từ giống cái (die), số nhiều thêm -s: die Kameras.", "example": "Vergiss deine Kamera nicht!", "example_vi": "Đừng quên máy ảnh của bạn nhé!"},
        {"word": "Müll", "article": "der", "gender": "der", "plural": "nur Sg.", "indefinite": "ein Müll", "negation": "kein Müll", "meaning": "rác thải", "category": "Nội quy & Giao thông", "rule": "Danh từ không đếm được giống đực (der), chỉ dùng ở số ít (nur Sg.).", "example": "Bring bitte den Müll raus!", "example_vi": "Làm ơn mang rác ra ngoài đổ nhé!"},
        {"word": "Ruhe", "article": "die", "gender": "die", "plural": "nur Sg.", "indefinite": "eine Ruhe", "negation": "keine Ruhe", "meaning": "sự yên tĩnh", "category": "Nội quy & Giao thông", "rule": "Danh từ trừu tượng đuôi -e mang giống cái (die), chỉ dùng ở số ít (nur Sg.).", "example": "Im Krankenhaus braucht man Ruhe.", "example_vi": "Trong bệnh viện người ta cần sự yên tĩnh."},
        {"word": "Abendessen", "article": "das", "gender": "das", "plural": "die Abendessen", "indefinite": "ein Abendessen", "negation": "kein Abendessen", "meaning": "bữa tối", "category": "Sức khỏe & Sinh hoạt", "rule": "Danh từ ghép theo das Essen (das), số nhiều giữ nguyên: die Abendessen.", "example": "Müssen wir das Abendessen kochen?", "example_vi": "Chúng ta có phải nấu bữa tối không?"},
        {"word": "Licht", "article": "das", "gender": "das", "plural": "die Lichter", "indefinite": "ein Licht", "negation": "kein Licht", "meaning": "ánh đèn", "category": "Sức khỏe & Sinh hoạt", "rule": "Danh từ giống trung (das), số nhiều thêm -er: die Lichter.", "example": "Mach bitte das Licht aus!", "example_vi": "Làm ơn tắt đèn đi nhé!"},
        {"word": "Schlüssel", "article": "der", "gender": "der", "plural": "die Schlüssel", "indefinite": "ein Schlüssel", "negation": "kein Schlüssel", "meaning": "chìa khóa", "category": "Sức khỏe & Sinh hoạt", "rule": "Danh từ đuôi -el giống đực (der), số nhiều giữ nguyên: die Schlüssel.", "example": "Vergiss deinen Schlüssel nicht!", "example_vi": "Đừng quên chìa khóa của bạn nhé!"}
    );
}
