/**
 * DeutschMeister - CSDL Động từ tiếng Đức & Công cụ Tra cứu Chia động từ (Verb-Konjugator)
 * Chuẩn CEFR A1 - A2 với 35 động từ cốt lõi, phân nhóm quy tắc, highlight biến âm & giọng đọc bản xứ de-DE
 */

const GERMAN_VERBS_DB = [
    {
        infinitiv: "sein",
        meaning: "thì, là, ở",
        group: "Bất quy tắc & Khuyết thiếu (Unregelmäßig & Modalverben)",
        stem: "sei-",
        ending: "-n",
        forms: { ich: "bin", du: "bist", er_sie_es: "ist", wir: "sind", ihr: "seid", sie_Sie: "sind" },
        praeteritum: { ich: "war", du: "warst", er_sie_es: "war", wir: "waren", ihr: "wart", sie_Sie: "waren" },
        note: "Động từ bất quy tắc quan trọng nhất trong tiếng Đức, biến đổi hoàn toàn ở tất cả các ngôi ở cả Hiện tại (Präsens) và Quá khứ đơn (Präteritum).",
        example: "Ich bin im Deutschkurs. Gestern waren wir in Haiphong."
    },
    {
        infinitiv: "haben",
        meaning: "có, sở hữu",
        group: "Bất quy tắc & Khuyết thiếu (Unregelmäßig & Modalverben)",
        stem: "hab-",
        ending: "-en",
        forms: { ich: "habe", du: "hast", er_sie_es: "hat", wir: "haben", ihr: "habt", sie_Sie: "haben" },
        praeteritum: { ich: "hatte", du: "hattest", er_sie_es: "hatte", wir: "hatten", ihr: "hattet", sie_Sie: "hatten" },
        note: "Ngôi du và er/sie/es lược bỏ phụ âm -b- ở gốc (hast, hat). Quá khứ đơn dùng gốc hatt- (hatte, hattest).",
        example: "Ich habe Zeit. Gestern hatte ich keinen Deutschunterricht."
    },
    {
        infinitiv: "machen",
        meaning: "làm, thực hiện (Das macht... = Tổng cộng hết...)",
        group: "Quy tắc (Regelmäßig)",
        stem: "mach-",
        ending: "-en",
        forms: { ich: "mache", du: "machst", er_sie_es: "macht", wir: "machen", ihr: "macht", sie_Sie: "machen" },
        note: "Chia theo đúng công thức chuẩn: -e, -st, -t, -en, -t, -en.",
        example: "Das macht 3,99 Euro."
    },
    {
        infinitiv: "wohnen",
        meaning: "sống, cư trú",
        group: "Quy tắc (Regelmäßig)",
        stem: "wohn-",
        ending: "-en",
        forms: { ich: "wohne", du: "wohnst", er_sie_es: "wohnt", wir: "wohnen", ihr: "wohnt", sie_Sie: "wohnen" },
        note: "Thường đi với giới từ 'in' (wohnen in Berlin).",
        example: "Und wo wohnt ihr? Wir wohnen in Berlin."
    },
    {
        infinitiv: "kommen",
        meaning: "đến, xuất thân",
        group: "Quy tắc (Regelmäßig)",
        stem: "komm-",
        ending: "-en",
        forms: { ich: "komme", du: "kommst", er_sie_es: "kommt", wir: "kommen", ihr: "kommt", sie_Sie: "kommen" },
        note: "Thường đi với giới từ 'aus' chỉ quê quán nguồn gốc (kommen aus Vietnam).",
        example: "Mein Freund kommt aus Russland."
    },
    {
        infinitiv: "trinken",
        meaning: "uống",
        group: "Quy tắc (Regelmäßig)",
        stem: "trink-",
        ending: "-en",
        forms: { ich: "trinke", du: "trinkst", er_sie_es: "trinkt", wir: "trinken", ihr: "trinkt", sie_Sie: "trinken" },
        note: "Động từ có quy tắc thông dụng khi gọi đồ uống tại quán cà phê/nhà hàng.",
        example: "Ich trinke Kaffee mit viel Milch."
    },
    {
        infinitiv: "zahlen",
        meaning: "thanh toán, trả tiền",
        group: "Quy tắc (Regelmäßig)",
        stem: "zahl-",
        ending: "-en",
        forms: { ich: "zahle", du: "zahlst", er_sie_es: "zahlt", wir: "zahlen", ihr: "zahlt", sie_Sie: "zahlen" },
        note: "Động từ có quy tắc, thường đi cùng möchten: 'Wir möchten bitte zahlen.'",
        example: "Wir möchten bitte zahlen. Zusammen oder getrennt?"
    },
    {
        infinitiv: "lernen",
        meaning: "học, học tập",
        group: "Quy tắc (Regelmäßig)",
        stem: "lern-",
        ending: "-en",
        forms: { ich: "lerne", du: "lernst", er_sie_es: "lernt", wir: "lernen", ihr: "lernt", sie_Sie: "lernen" },
        note: "Quy tắc chuẩn hoàn toàn.",
        example: "Wir lernen Deutsch mit DeutschMeister."
    },
    {
        infinitiv: "hören",
        meaning: "nghe, lắng nghe",
        group: "Quy tắc (Regelmäßig)",
        stem: "hör-",
        ending: "-en",
        forms: { ich: "höre", du: "hörst", er_sie_es: "hört", wir: "hören", ihr: "hört", sie_Sie: "hören" },
        note: "Giữ nguyên nguyên âm Umlaut ö ở mọi ngôi khi chia.",
        example: "Ich höre gern Musik."
    },
    {
        infinitiv: "spielen",
        meaning: "chơi (thể thao, nhạc cụ, trò chơi)",
        group: "Quy tắc (Regelmäßig)",
        stem: "spiel-",
        ending: "-en",
        forms: { ich: "spiele", du: "spielst", er_sie_es: "spielt", wir: "spielen", ihr: "spielt", sie_Sie: "spielen" },
        note: "Quy tắc chuẩn hoàn toàn.",
        example: "Er spielt Fußball."
    },
    {
        infinitiv: "kaufen",
        meaning: "mua sắm",
        group: "Quy tắc (Regelmäßig)",
        stem: "kauf-",
        ending: "-en",
        forms: { ich: "kaufe", du: "kaufst", er_sie_es: "kauft", wir: "kaufen", ihr: "kauft", sie_Sie: "kaufen" },
        note: "Quy tắc chuẩn.",
        example: "Sie kauft Kaffee und Tee."
    },
    {
        infinitiv: "leben",
        meaning: "sống, sinh sống",
        group: "Quy tắc (Regelmäßig)",
        stem: "leb-",
        ending: "-en",
        forms: { ich: "lebe", du: "lebst", er_sie_es: "lebt", wir: "leben", ihr: "lebt", sie_Sie: "leben" },
        note: "Quy tắc chuẩn hoàn toàn.",
        example: "Meine Familie lebt in Vietnam."
    },
    {
        infinitiv: "fragen",
        meaning: "hỏi, đặt câu hỏi",
        group: "Quy tắc (Regelmäßig)",
        stem: "frag-",
        ending: "-en",
        forms: { ich: "frage", du: "fragst", er_sie_es: "fragt", wir: "fragen", ihr: "fragt", sie_Sie: "fragen" },
        note: "Quy tắc chuẩn.",
        example: "Der Kellner fragt: Was möchten Sie trinken?"
    },
    {
        infinitiv: "sagen",
        meaning: "nói, bảo",
        group: "Quy tắc (Regelmäßig)",
        stem: "sag-",
        ending: "-en",
        forms: { ich: "sage", du: "sagst", er_sie_es: "sagt", wir: "sagen", ihr: "sagt", sie_Sie: "sagen" },
        note: "Quy tắc chuẩn.",
        example: "Was sagt der Lehrer?"
    },
    {
        infinitiv: "heißen",
        meaning: "tên là, gọi là",
        group: "Gốc kết thúc bằng -s, -ß, -z",
        stem: "heiß-",
        ending: "-en",
        forms: { ich: "heiße", du: "heißt", er_sie_es: "heißt", wir: "heißen", ihr: "heißt", sie_Sie: "heißen" },
        note: "Gốc kết thúc bằng -ß nên ngôi 'du' chỉ thêm -t (du heißt), viết giống hệt ngôi er/sie/es và ihr.",
        example: "Guten Tag, wie heißen Sie? Ich heiße Dat."
    },
    {
        infinitiv: "tanzen",
        meaning: "khiêu vũ, nhảy múa",
        group: "Gốc kết thúc bằng -s, -ß, -z",
        stem: "tanz-",
        ending: "-en",
        forms: { ich: "tanze", du: "tanzt", er_sie_es: "tanzt", wir: "tanzen", ihr: "tanzt", sie_Sie: "tanzen" },
        note: "Gốc kết thúc bằng -z nên ngôi 'du' chỉ thêm -t (du tanzt).",
        example: "Tanzt du gern? Ja, ich tanze sehr gern."
    },
    {
        infinitiv: "reisen",
        meaning: "đi du lịch",
        group: "Gốc kết thúc bằng -s, -ß, -z",
        stem: "reis-",
        ending: "-en",
        forms: { ich: "reise", du: "reist", er_sie_es: "reist", wir: "reisen", ihr: "reist", sie_Sie: "reisen" },
        note: "Gốc kết thúc bằng -s nên ngôi 'du' chỉ thêm -t (du reist).",
        example: "Er reist nach Deutschland."
    },
    {
        infinitiv: "mieten",
        meaning: "thuê (nhà, căn hộ, xe)",
        group: "Gốc kết thúc bằng -t, -d",
        stem: "miet-",
        ending: "-en",
        forms: { ich: "miete", du: "mietest", er_sie_es: "mietet", wir: "mieten", ihr: "mietet", sie_Sie: "mieten" },
        note: "Gốc kết thúc bằng -t nên thêm -e- trước đuôi -st (du mietest) và -t (mietet) để phát âm dễ dàng.",
        example: "Er mietet eine Wohnung in München."
    },
    {
        infinitiv: "arbeiten",
        meaning: "làm việc",
        group: "Gốc kết thúc bằng -t, -d",
        stem: "arbeit-",
        ending: "-en",
        forms: { ich: "arbeite", du: "arbeitest", er_sie_es: "arbeitet", wir: "arbeiten", ihr: "arbeitet", sie_Sie: "arbeiten" },
        note: "Gốc kết thúc bằng -t nên thêm -e- ở ngôi du (arbeitest), er/sie/es (arbeitet) và ihr (arbeitet).",
        example: "Wo arbeitest du? Ich arbeite bei der Post."
    },
    {
        infinitiv: "antworten",
        meaning: "trả lời, hồi đáp",
        group: "Gốc kết thúc bằng -t, -d",
        stem: "antwort-",
        ending: "-en",
        forms: { ich: "antworte", du: "antwortest", er_sie_es: "antwortet", wir: "antworten", ihr: "antwortet", sie_Sie: "antworten" },
        note: "Gốc kết thúc bằng -t nên chèn thêm -e- ở ngôi du, er/sie/es và ihr.",
        example: "Er antwortet schnell auf die Frage."
    },
    {
        infinitiv: "finden",
        meaning: "tìm thấy; cảm thấy/đánh giá (+ Akkusativ + Tính từ)",
        group: "Gốc kết thúc bằng -t, -d",
        stem: "find-",
        ending: "-en",
        forms: { ich: "finde", du: "findest", er_sie_es: "findet", wir: "finden", ihr: "findet", sie_Sie: "finden" },
        note: "Gốc kết thúc bằng -d nên chèn thêm -e- ở ngôi du (findest) và er/sie/es (findet). Đi với tân ngữ Akkusativ (Cách 4): Ich finde den Garten sehr schön.",
        example: "Ich finde die Küche zu klein, aber den Garten sehr schön."
    },
    {
        infinitiv: "kosten",
        meaning: "có giá là, tốn bao nhiêu",
        group: "Gốc kết thúc bằng -t, -d",
        stem: "kost-",
        ending: "-en",
        forms: { ich: "koste", du: "kostest", er_sie_es: "kostet", wir: "kosten", ihr: "kostet", sie_Sie: "kosten" },
        note: "Gốc kết thúc bằng -t nên chèn thêm -e- (kostet). Thường dùng ở ngôi thứ 3 (es/das kostet).",
        example: "Wie viel kostet der Tee? Er kostet 2,99 Euro."
    },
    {
        infinitiv: "warten",
        meaning: "chờ đợi",
        group: "Gốc kết thúc bằng -t, -d",
        stem: "wart-",
        ending: "-en",
        forms: { ich: "warte", du: "wartest", er_sie_es: "wartet", wir: "warten", ihr: "wartet", sie_Sie: "warten" },
        note: "Gốc kết thúc bằng -t nên chèn thêm -e- (wartest, wartet).",
        example: "Wir warten auf den Kellner."
    },
    {
        infinitiv: "nehmen",
        meaning: "dùng, lấy, chọn (món ăn/đồ uống)",
        group: "Biến âm gốc (Vokalwechsel)",
        stem: "nehm-",
        ending: "-en",
        forms: { ich: "nehme", du: "nimmst", er_sie_es: "nimmt", wir: "nehmen", ihr: "nehmt", sie_Sie: "nehmen" },
        note: "Biến đổi gốc 'nehm-' thành 'nimm-' ở ngôi du (nimmst) và er/sie/es (nimmt). Ngôi ihr giữ nguyên (nehmt).",
        example: "Was nehmen Sie? Ich nehme Tee."
    },
    {
        infinitiv: "lesen",
        meaning: "đọc",
        group: "Biến âm gốc (Vokalwechsel)",
        stem: "les-",
        ending: "-en",
        forms: { ich: "lese", du: "liest", er_sie_es: "liest", wir: "lesen", ihr: "lest", sie_Sie: "lesen" },
        note: "Biến âm e -> ie ở ngôi du và er/sie/es. Vì gốc kết thúc bằng -s nên du và er/sie/es đều là 'liest'.",
        example: "Du liest ein Buch auf Deutsch."
    },
    {
        infinitiv: "sprechen",
        meaning: "nói chuyện, nói ngôn ngữ",
        group: "Biến âm gốc (Vokalwechsel)",
        stem: "sprech-",
        ending: "-en",
        forms: { ich: "spreche", du: "sprichst", er_sie_es: "spricht", wir: "sprechen", ihr: "sprecht", sie_Sie: "sprechen" },
        note: "Biến âm e -> i ở ngôi du (sprichst) và er/sie/es (spricht).",
        example: "Sprichst du Deutsch? Ja, ein bisschen."
    },
    {
        infinitiv: "sehen",
        meaning: "nhìn, xem",
        group: "Biến âm gốc (Vokalwechsel)",
        stem: "seh-",
        ending: "-en",
        forms: { ich: "sehe", du: "siehst", er_sie_es: "sieht", wir: "sehen", ihr: "seht", sie_Sie: "sehen" },
        note: "Biến âm e -> ie ở ngôi du (siehst) và er/sie/es (sieht).",
        example: "Siehst du das Café dort?"
    },
    {
        infinitiv: "essen",
        meaning: "ăn",
        group: "Biến âm gốc (Vokalwechsel)",
        stem: "ess-",
        ending: "-en",
        forms: { ich: "esse", du: "isst", er_sie_es: "isst", wir: "essen", ihr: "esst", sie_Sie: "essen" },
        note: "Biến âm e -> i ở ngôi du (isst) và er/sie/es (isst).",
        example: "Er isst ein Stück Kuchen."
    },
    {
        infinitiv: "geben",
        meaning: "cho, đưa (Es gibt = Có...)",
        group: "Biến âm gốc (Vokalwechsel)",
        stem: "geb-",
        ending: "-en",
        forms: { ich: "gebe", du: "gibst", er_sie_es: "gibt", wir: "geben", ihr: "gebt", sie_Sie: "geben" },
        note: "Biến âm e -> i ở ngôi du (gibst) và er/sie/es (gibt). Cụm 'Es gibt' nghĩa là 'có'.",
        example: "Es gibt hier guten Kaffee."
    },
    {
        infinitiv: "fahren",
        meaning: "lái xe, đi xe (tàu, buýt...)",
        group: "Biến âm gốc (Vokalwechsel) • Di chuyển & Định hướng (Bài 6)",
        stem: "fahr-",
        ending: "-en",
        forms: { ich: "fahre", du: "fährst", er_sie_es: "fährt", wir: "fahren", ihr: "fahrt", sie_Sie: "fahren" },
        note: "Biến âm a -> ä ở ngôi du (fährst) và er/sie/es (fährt). Ngôi ihr giữ nguyên (fahrt).",
        example: "Wir fahren nach Berlin."
    },
    {
        infinitiv: "schlafen",
        meaning: "ngủ",
        group: "Biến âm gốc (Vokalwechsel)",
        stem: "schlaf-",
        ending: "-en",
        forms: { ich: "schlafe", du: "schläfst", er_sie_es: "schläft", wir: "schlafen", ihr: "schlaft", sie_Sie: "schlafen" },
        note: "Biến âm a -> ä ở ngôi du (schläfst) và er/sie/es (schläft).",
        example: "Das Kind schläft gut."
    },
    {
        infinitiv: "möchten",
        meaning: "muốn (lịch sự, gọi món/yêu cầu)",
        group: "Bất quy tắc & Khuyết thiếu (Unregelmäßig & Modalverben)",
        stem: "möcht-",
        ending: "-en",
        forms: { ich: "möchte", du: "möchtest", er_sie_es: "möchte", wir: "möchten", ihr: "möchtet", sie_Sie: "möchten" },
        note: "Ngôi 'ich' và 'er/sie/es' chia giống hệt nhau (möchte - không có đuôi -t). Động từ chính đi kèm đẩy về cuối câu ở dạng nguyên mẫu.",
        example: "Was möchten Sie trinken? Wir möchten bitte zahlen."
    },
    {
        infinitiv: "können",
        meaning: "có thể, biết làm gì",
        group: "Bất quy tắc & Khuyết thiếu (Unregelmäßig & Modalverben)",
        stem: "könn-",
        ending: "-en",
        forms: { ich: "kann", du: "kannst", er_sie_es: "kann", wir: "können", ihr: "könnt", sie_Sie: "können" },
        note: "Động từ khuyết thiếu: ich và er/sie/es đều là 'kann' (bỏ Umlaut ö thành a, không có đuôi).",
        example: "Ich kann ein bisschen Deutsch sprechen."
    },
    {
        infinitiv: "müssen",
        meaning: "phải (bắt buộc)",
        group: "Bất quy tắc & Khuyết thiếu (Unregelmäßig & Modalverben)",
        stem: "müss-",
        ending: "-en",
        forms: { ich: "muss", du: "musst", er_sie_es: "muss", wir: "müssen", ihr: "müsst", sie_Sie: "müssen" },
        note: "Động từ khuyết thiếu: ich và er/sie/es đều là 'muss' (bỏ Umlaut ü thành u).",
        example: "Ich muss jetzt nach Hause gehen."
    },
    {
        infinitiv: "wollen",
        meaning: "muốn / định làm (kế hoạch, trực tiếp)",
        group: "Bất quy tắc & Khuyết thiếu (Unregelmäßig & Modalverben)",
        stem: "woll-",
        ending: "-en",
        forms: { ich: "will", du: "willst", er_sie_es: "will", wir: "wollen", ihr: "wollt", sie_Sie: "wollen" },
        note: "Động từ khuyết thiếu: ich và er/sie/es đều là 'will' (o đổi thành i).",
        example: "Wir wollen Deutsch lernen."
    },
    {
        infinitiv: "liegen",
        meaning: "nằm ở, tọa lạc ở (thành phố, địa danh trên bản đồ)",
        group: "Quy tắc (Regelmäßig)",
        stem: "lieg-",
        ending: "-en",
        forms: { ich: "liege", du: "liegst", er_sie_es: "liegt", wir: "liegen", ihr: "liegt", sie_Sie: "liegen" },
        praeteritum: { ich: "lag", du: "lagst", er_sie_es: "lag", wir: "lagen", ihr: "lagt", sie_Sie: "lagen" },
        note: "Đi với giới từ 'im + Phương hướng + von' hoặc 'Tính từ hướng (-lich) + von': Hanoi liegt im Norden von Vietnam.",
        example: "Hanoi liegt im Norden von Vietnam. Hai Phong liegt im Nordosten."
    },
    {
        infinitiv: "besuchen",
        meaning: "thăm, ghé thăm (địa danh, danh thắng, bạn bè)",
        group: "Quy tắc (Regelmäßig)",
        stem: "besuch-",
        ending: "-en",
        forms: { ich: "besuche", du: "besuchst", er_sie_es: "besucht", wir: "besuchen", ihr: "besucht", sie_Sie: "besuchen" },
        note: "Tiền tố không tách 'be-'. Ví dụ: Wir besuchen das Brandenburger Tor in Berlin.",
        example: "Wir besuchen das Brandenburger Tor in Berlin."
    },
    {
        infinitiv: "buchstabieren",
        meaning: "đánh vần từng chữ cái",
        group: "Quy tắc (Regelmäßig)",
        stem: "buchstabier-",
        ending: "-en",
        forms: { ich: "buchstabiere", du: "buchstabierst", er_sie_es: "buchstabiert", wir: "buchstabieren", ihr: "buchstabiert", sie_Sie: "buchstabieren" },
        note: "Đuôi -ieren nhấn trọng âm vào -ier-. Ví dụ: Können Sie das bitte buchstabieren?",
        example: "Können Sie Ihren Vornamen bitte buchstabieren?"
    },
    {
        infinitiv: "verstehen",
        meaning: "hiểu, nắm rõ ý nghĩa",
        group: "Bất quy tắc & Khuyết thiếu (Unregelmäßig & Modalverben)",
        stem: "versteh-",
        ending: "-en",
        forms: { ich: "verstehe", du: "verstehst", er_sie_es: "versteht", wir: "verstehen", ihr: "versteht", sie_Sie: "verstehen" },
        note: "Tiền tố không tách ver-. Ví dụ: Das verstehe ich nicht.",
        example: "Entschuldigung, wie bitte? Das verstehe ich leider nicht."
    },
    {
        infinitiv: "wiederholen",
        meaning: "nhắc lại, lặp lại lời nói",
        group: "Quy tắc (Regelmäßig)",
        stem: "wiederhol-",
        ending: "-en",
        forms: { ich: "wiederhole", du: "wiederholst", er_sie_es: "wiederholt", wir: "wiederholen", ihr: "wiederholt", sie_Sie: "wiederholen" },
        note: "Không tách khi mang nghĩa lặp lại lời nói. Ví dụ: Können Sie das bitte wiederholen?",
        example: "Können Sie die Frage bitte noch einmal wiederholen?"
    },
    {
        infinitiv: "schreiben",
        meaning: "viết",
        group: "Quy tắc (Regelmäßig)",
        stem: "schreib-",
        ending: "-en",
        forms: { ich: "schreibe", du: "schreibst", er_sie_es: "schreibt", wir: "schreiben", ihr: "schreibt", sie_Sie: "schreiben" },
        note: "Chia theo công thức chuẩn: -e, -st, -t, -en, -t, -en.",
        example: "Ich schreibe eine Postkarte an Anna."
    },
    {
        infinitiv: "helfen",
        meaning: "giúp đỡ, trợ giúp",
        group: "Biến âm gốc (nehmen, lesen) • Di chuyển & Định hướng (Bài 6)",
        stem: "helf- / hilf-",
        ending: "-en",
        forms: { ich: "helfe", du: "hilfst", er_sie_es: "hilft", wir: "helfen", ihr: "helft", sie_Sie: "helfen" },
        note: "Biến âm gốc e -> i ở ngôi du (hilfst) và er/sie/es (hilft).",
        example: "Können Sie mir bitte helfen?"
    },
    {
        infinitiv: "öffnen",
        meaning: "mở (sách, cửa sổ, phòng)",
        group: "Gốc -t, -d (mieten, arbeiten)",
        stem: "öffn-",
        ending: "-en",
        forms: { ich: "öffne", du: "öffnest", er_sie_es: "öffnet", wir: "öffnen", ihr: "öffnet", sie_Sie: "öffnen" },
        note: "Gốc kết thúc bằng -fn nên thêm âm đệm -e- ở ngôi du (-est) và er/sie/es (-et).",
        example: "Bitte öffnen Sie das Buch auf Seite zwanzig."
    },
    {
        infinitiv: "schließen",
        meaning: "đóng lại, khép lại",
        group: "Gốc -s, -ß, -z (heißen, tanzen)",
        stem: "schließ-",
        ending: "-en",
        forms: { ich: "schließe", du: "schließt", er_sie_es: "schließt", wir: "schließen", ihr: "schließt", sie_Sie: "schließen" },
        note: "Gốc kết thúc bằng -ß nên ngôi du chỉ thêm -t (du schließt = er/sie/es schließt).",
        example: "Schließen Sie bitte das Fenster!"
    },
    {
        infinitiv: "zeigen",
        meaning: "chỉ, cho xem (ảnh, tài liệu)",
        group: "Quy tắc (Regelmäßig)",
        stem: "zeig-",
        ending: "-en",
        forms: { ich: "zeige", du: "zeigst", er_sie_es: "zeigt", wir: "zeigen", ihr: "zeigt", sie_Sie: "zeigen" },
        note: "Chia theo công thức chuẩn: -e, -st, -t, -en, -t, -en.",
        example: "Paula zeigt Fotos von der Reise nach Hai Phong."
    },
    {
        infinitiv: "suchen",
        meaning: "tìm kiếm (+ Akkusativ)",
        group: "Quy tắc (Regelmäßig)",
        stem: "such-",
        ending: "-en",
        forms: { ich: "suche", du: "suchst", er_sie_es: "sucht", wir: "suchen", ihr: "sucht", sie_Sie: "suchen" },
        note: "Đòi hỏi tân ngữ Cách 4 (Akkusativ): Wir suchen eine neue Wohnung mit Garten.",
        example: "Wir suchen eine Wohnung mit 3 Zimmern und Balkon."
    },
    {
        infinitiv: "brauchen",
        meaning: "cần (+ Akkusativ)",
        group: "Quy tắc (Regelmäßig)",
        stem: "brauch-",
        ending: "-en",
        forms: { ich: "brauche", du: "brauchst", er_sie_es: "braucht", wir: "brauchen", ihr: "braucht", sie_Sie: "brauchen" },
        note: "Đòi hỏi tân ngữ Cách 4 (Akkusativ): Ich brauche einen Tisch und einen Stuhl.",
        example: "Mein Arbeitszimmer braucht einen Tisch und einen Stuhl."
    },
    // --- 12 ĐỘNG TỪ MỚI BÀI 5 (THỜI GIAN, LỊCH TRÌNH & ĐỘNG TỪ TÁCH) ---
    {
        infinitiv: "aufmachen",
        meaning: "mở (cửa, cửa sổ, sách...)",
        group: "Động từ tách (Trennbare Verben)",
        stem: "auf- / mach-",
        ending: "-en",
        forms: { ich: "mache ... auf", du: "machst ... auf", er_sie_es: "macht ... auf", wir: "machen ... auf", ihr: "macht ... auf", sie_Sie: "machen ... auf" },
        note: "Tiền tố tách 'auf-' đứng ở cuối câu trong câu đơn thì hiện tại. Ví dụ: Ich mache die Tür auf.",
        example: "Ich mache die Tür auf."
    },
    {
        infinitiv: "zumachen",
        meaning: "đóng lại (cửa, cửa sổ...)",
        group: "Động từ tách (Trennbare Verben)",
        stem: "zu- / mach-",
        ending: "-en",
        forms: { ich: "mache ... zu", du: "machst ... zu", er_sie_es: "macht ... zu", wir: "machen ... zu", ihr: "macht ... zu", sie_Sie: "machen ... zu" },
        note: "Tiền tố tách 'zu-' đứng ở cuối câu trong câu đơn thì hiện tại.",
        example: "Es ist kalt. Machst du bitte das Fenster zu?"
    },
    {
        infinitiv: "anmachen",
        meaning: "bật (đèn, tivi, thiết bị)",
        group: "Động từ tách (Trennbare Verben)",
        stem: "an- / mach-",
        ending: "-en",
        forms: { ich: "mache ... an", du: "machst ... an", er_sie_es: "macht ... an", wir: "machen ... an", ihr: "macht ... an", sie_Sie: "machen ... an" },
        note: "Tiền tố tách 'an-' đứng ở cuối câu trong câu đơn thì hiện tại.",
        example: "Am Abend mache ich die Lampe an."
    },
    {
        infinitiv: "ausmachen",
        meaning: "tắt (đèn, tivi, thiết bị)",
        group: "Động từ tách (Trennbare Verben)",
        stem: "aus- / mach-",
        ending: "-en",
        forms: { ich: "mache ... aus", du: "machst ... aus", er_sie_es: "macht ... aus", wir: "machen ... aus", ihr: "macht ... aus", sie_Sie: "machen ... aus" },
        note: "Tiền tố tách 'aus-' đứng ở cuối câu trong câu đơn thì hiện tại.",
        example: "Um 22 Uhr mache ich den Fernseher aus."
    },
    {
        infinitiv: "aufstehen",
        meaning: "thức dậy, đứng dậy",
        group: "Động từ tách (Trennbare Verben)",
        stem: "auf- / steh-",
        ending: "-en",
        forms: { ich: "stehe ... auf", du: "stehst ... auf", er_sie_es: "steht ... auf", wir: "stehen ... auf", ihr: "steht ... auf", sie_Sie: "stehen ... auf" },
        note: "Tiền tố tách 'auf-' đứng ở cuối câu. Đảo ngữ khi trạng từ thời gian đứng đầu: Am Sonntag stehe ich um 8 Uhr auf.",
        example: "Am Sonntag stehe ich um 8 Uhr auf."
    },
    {
        infinitiv: "ausgehen",
        meaning: "đi ra ngoài, đi chơi tối",
        group: "Động từ tách (Trennbare Verben)",
        stem: "aus- / geh-",
        ending: "-en",
        forms: { ich: "gehe ... aus", du: "gehst ... aus", er_sie_es: "geht ... aus", wir: "gehen ... aus", ihr: "geht ... aus", sie_Sie: "gehen ... aus" },
        note: "Tiền tố tách 'aus-' đứng ở cuối câu. Ví dụ: Am Freitag um 20 Uhr gehe ich aus.",
        example: "Am Freitag um 20 Uhr gehe ich aus."
    },
    {
        infinitiv: "einkaufen",
        meaning: "đi mua sắm",
        group: "Động từ tách (Trennbare Verben)",
        stem: "ein- / kauf-",
        ending: "-en",
        forms: { ich: "kaufe ... ein", du: "kaufst ... ein", er_sie_es: "kauft ... ein", wir: "kaufen ... ein", ihr: "kauft ... ein", sie_Sie: "kaufen ... ein" },
        note: "Tiền tố tách 'ein-' đứng ở cuối câu. Ví dụ: Am Samstag kaufen wir im Supermarkt ein.",
        example: "Am Samstag kaufen wir im Supermarkt ein."
    },
    {
        infinitiv: "anrufen",
        meaning: "gọi điện thoại (+ Akkusativ)",
        group: "Động từ tách (Trennbare Verben)",
        stem: "an- / ruf-",
        ending: "-en",
        forms: { ich: "rufe ... an", du: "rufst ... an", er_sie_es: "ruft ... an", wir: "rufen ... an", ihr: "ruft ... an", sie_Sie: "rufen ... an" },
        note: "Tiền tố tách 'an-' đứng ở cuối câu. Đi kèm tân ngữ Akkusativ (anrufen + Akk).",
        example: "Ich rufe dich am Nachmittag an."
    },
    {
        infinitiv: "fernsehen",
        meaning: "xem tivi (biến âm e → ie)",
        group: "Động từ tách (Trennbare Verben)",
        stem: "fern- / seh-",
        ending: "-en",
        forms: { ich: "sehe ... fern", du: "siehst ... fern", er_sie_es: "sieht ... fern", wir: "sehen ... fern", ihr: "seht ... fern", sie_Sie: "sehen ... fern" },
        note: "Vừa là động từ tách vừa biến âm nguyên âm gốc e -> ie ở ngôi du (siehst ... fern) và er/sie/es (sieht ... fern).",
        example: "Am Abend sieht mein Vater gern fern."
    },
    {
        infinitiv: "mitkommen",
        meaning: "đi cùng, tham gia cùng",
        group: "Động từ tách (Trennbare Verben)",
        stem: "mit- / komm-",
        ending: "-en",
        forms: { ich: "komme ... mit", du: "kommst ... mit", er_sie_es: "kommt ... mit", wir: "kommen ... mit", ihr: "kommt ... mit", sie_Sie: "kommen ... mit" },
        note: "Tiền tố tách 'mit-' đứng ở cuối câu. Ví dụ trong câu hỏi: Kommst du mit?",
        example: "Wir gehen ins Kino. Kommst du mit?"
    },
    {
        infinitiv: "vorbereiten",
        meaning: "chuẩn bị",
        group: "Động từ tách (Trennbare Verben)",
        stem: "vor- / bereit-",
        ending: "-en",
        forms: { ich: "bereite ... vor", du: "bereitest ... vor", er_sie_es: "bereitet ... vor", wir: "bereiten ... vor", ihr: "bereitet ... vor", sie_Sie: "bereiten ... vor" },
        note: "Động từ tách có gốc kết thúc bằng -t (bereit-) nên chèn thêm nguyên âm -e- trước đuôi chia ở các ngôi du, er/sie/es, ihr.",
        example: "Die Lehrerin bereitet den Deutschkurs vor."
    },
    {
        infinitiv: "frühstücken",
        meaning: "ăn sáng",
        group: "Quy tắc (Regelmäßig)",
        stem: "frühstück-",
        ending: "-en",
        forms: { ich: "frühstücke", du: "frühstückst", er_sie_es: "frühstückt", wir: "frühstücken", ihr: "frühstückt", sie_Sie: "frühstücken" },
        note: "Động từ quy tắc KHÔNG tách, chia đuôi chuẩn: -e, -st, -t, -en, -t, -en.",
        example: "Um 9 Uhr frühstücke ich."
    },
    {
        infinitiv: "fliegen",
        meaning: "bay, đi bằng máy bay",
        group: "Quy tắc (Regelmäßig) • Di chuyển & Định hướng (Bài 6)",
        stem: "flieg-",
        ending: "-en",
        forms: { ich: "fliege", du: "fliegst", er_sie_es: "fliegt", wir: "fliegen", ihr: "fliegt", sie_Sie: "fliegen" },
        note: "Động từ quy tắc diễn tả hành động di chuyển bằng máy bay (fliegen mit dem Flugzeug).",
        example: "Im August fliegen wir mit dem Flugzeug nach Deutschland."
    },
    {
        infinitiv: "abfahren",
        meaning: "khởi hành, xuất bến (tàu, xe)",
        group: "Động từ tách (Trennbare Verben) • Di chuyển & Định hướng (Bài 6)",
        stem: "ab- / fahr-",
        ending: "-en",
        forms: { ich: "fahre ... ab", du: "fährst ... ab", er_sie_es: "fährt ... ab", wir: "fahren ... ab", ihr: "fahrt ... ab", sie_Sie: "fahren ... ab" },
        note: "Động từ tách 'ab-'. Gốc 'fahren' biến âm a -> ä ở ngôi du (fährst ab) và er/sie/es (fährt ab).",
        example: "Der Zug fährt um acht Uhr am Bahnhof ab."
    },
    {
        infinitiv: "ankommen",
        meaning: "đến nơi (tàu, xe, người)",
        group: "Động từ tách (Trennbare Verben) • Di chuyển & Định hướng (Bài 6)",
        stem: "an- / komm-",
        ending: "-en",
        forms: { ich: "komme ... an", du: "kommst ... an", er_sie_es: "kommt ... an", wir: "kommen ... an", ihr: "kommt ... an", sie_Sie: "kommen ... an" },
        note: "Động từ tách 'an-'. Đi với trạm dừng: an der Haltestelle ankommen.",
        example: "Wann kommt der Bus an der Haltestelle an?"
    },
    {
        infinitiv: "umsteigen",
        meaning: "đổi tàu, chuyển tuyến xe",
        group: "Động từ tách (Trennbare Verben) • Di chuyển & Định hướng (Bài 6)",
        stem: "um- / steig-",
        ending: "-en",
        forms: { ich: "steige ... um", du: "steigst ... um", er_sie_es: "steigt ... um", wir: "steigen ... um", ihr: "steigt ... um", sie_Sie: "steigen ... um" },
        note: "Động từ tách 'um-'. Thường dùng khi chuyển tàu ở nhà ga: am Bahnhof umsteigen.",
        example: "Am Hauptbahnhof müssen die Fahrgäste umsteigen."
    },
    {
        infinitiv: "einsteigen",
        meaning: "lên tàu, lên xe",
        group: "Động từ tách (Trennbare Verben) • Di chuyển & Định hướng (Bài 6)",
        stem: "ein- / steig-",
        ending: "-en",
        forms: { ich: "steige ... ein", du: "steigst ... ein", er_sie_es: "steigt ... ein", wir: "steigen ... ein", ihr: "steigt ... ein", sie_Sie: "steigen ... ein" },
        note: "Động từ tách 'ein-'. Trái nghĩa với aussteigen.",
        example: "Bitte steigen Sie nhanh in den Bus ein!"
    },
    {
        infinitiv: "aussteigen",
        meaning: "xuống tàu, xuống xe",
        group: "Động từ tách (Trennbare Verben) • Di chuyển & Định hướng (Bài 6)",
        stem: "aus- / steig-",
        ending: "-en",
        forms: { ich: "steige ... aus", du: "steigst ... aus", er_sie_es: "steigt ... aus", wir: "steigen ... aus", ihr: "steigt ... aus", sie_Sie: "steigen ... aus" },
        note: "Động từ tách 'aus-'. Ví dụ: an der nächsten Haltestelle aussteigen.",
        example: "An der nächsten Haltestelle steige ich aus."
    },
    {
        infinitiv: "stehen",
        meaning: "đứng, nằm ở vị trí đứng (+ Dativ)",
        group: "Quy tắc (Regelmäßig) • Di chuyển & Định hướng (Bài 6)",
        stem: "steh-",
        ending: "-en",
        forms: { ich: "stehe", du: "stehst", er_sie_es: "steht", wir: "stehen", ihr: "steht", sie_Sie: "stehen" },
        note: "Diễn tả vị trí tĩnh thẳng đứng, câu hỏi Wo? + Cách 3 (Dativ). Ví dụ: auf dem Schreibtisch stehen.",
        example: "Der Drucker steht auf dem Schreibtisch neben dem Computer."
    },
    {
        infinitiv: "sitzen",
        meaning: "ngồi (+ Dativ)",
        group: "Gốc -s, -ß, -z • Di chuyển & Định hướng (Bài 6)",
        stem: "sitz-",
        ending: "-en",
        forms: { ich: "sitze", du: "sitzt", er_sie_es: "sitzt", wir: "sitzen", ihr: "sitzt", sie_Sie: "sitzen" },
        note: "Gốc kết thúc bằng -z nên ngôi du nhận đuôi -t (du sitzt). Vị trí tĩnh Wo? + Dativ.",
        example: "Die Studenten sitzen im Café vor der Universität."
    },
    {
        infinitiv: "hängen",
        meaning: "treo (+ Dativ)",
        group: "Quy tắc (Regelmäßig) • Di chuyển & Định hướng (Bài 6)",
        stem: "häng-",
        ending: "-en",
        forms: { ich: "hänge", du: "hängst", er_sie_es: "hängt", wir: "hängen", ihr: "hängt", sie_Sie: "hängen" },
        note: "Diễn tả vật được treo ở vị trí tĩnh, câu hỏi Wo? + Cách 3 (Dativ). Ví dụ: an der Wand hängen.",
        example: "Das Bild hängt an der Wand über dem Sofa."
    },
    {
        infinitiv: "gefallen",
        meaning: "làm ai thích / làm hài lòng (+ Dativ)",
        group: "Biến âm gốc (Vokalwechsel) • Di chuyển & Định hướng (Bài 6)",
        stem: "gefall-",
        ending: "-en",
        forms: { ich: "gefalle", du: "gefällst", er_sie_es: "gefällt", wir: "gefallen", ihr: "gefallt", sie_Sie: "gefallen" },
        note: "Biến âm a -> ä ở du (gefällst) và er/sie/es (gefällt). Đòi hỏi tân ngữ nhận ở Cách 3 Dativ (etwas gefällt jemandem).",
        example: "Die neue Wohnung im dritten Stock gefällt meinem Vater sehr."
    },
    {
        infinitiv: "müssen",
        meaning: "phải, bắt buộc phải làm gì",
        group: "Động từ khuyết thiếu (Modalverben) • Nghề nghiệp & Hoạt động (Bài 7)",
        stem: "müss- / muss-",
        ending: "-en",
        forms: { ich: "muss", du: "musst", er_sie_es: "muss", wir: "müssen", ihr: "müsst", sie_Sie: "müssen" },
        note: "Modalverb: đổi nguyên âm ü -> u ở số ít. Ngôi ich và er/sie/es chia giống nhau (muss, không có đuôi -t). Động từ chính đứng nguyên mẫu ở cuối câu.",
        example: "Um sechs Uhr fünfzehn muss Paula aufstehen."
    },
    {
        infinitiv: "können",
        meaning: "có thể, có khả năng / biết làm gì",
        group: "Động từ khuyết thiếu (Modalverben) • Nghề nghiệp & Hoạt động (Bài 7)",
        stem: "könn- / kann-",
        ending: "-en",
        forms: { ich: "kann", du: "kannst", er_sie_es: "kann", wir: "können", ihr: "könnt", sie_Sie: "können" },
        note: "Modalverb: đổi nguyên âm ö -> a ở số ít. Ngôi ich và er/sie/es chia giống nhau (kann, không có đuôi -t). Động từ chính đứng nguyên mẫu ở cuối câu.",
        example: "Mein Bruder kann sehr gut kochen und Autos reparieren."
    },
    {
        infinitiv: "wollen",
        meaning: "muốn (ý định mạnh mẽ, kế hoạch)",
        group: "Động từ khuyết thiếu (Modalverben) • Nghề nghiệp & Hoạt động (Bài 7)",
        stem: "woll- / will-",
        ending: "-en",
        forms: { ich: "will", du: "willst", er_sie_es: "will", wir: "wollen", ihr: "wollt", sie_Sie: "wollen" },
        note: "Modalverb: đổi nguyên âm o -> i ở số ít. Ngôi ich và er/sie/es chia giống nhau (will, không có đuôi -t).",
        example: "Nach dem Studium will mein Sohn als Programmierer arbeiten."
    },
    {
        infinitiv: "dürfen",
        meaning: "được phép làm gì",
        group: "Động từ khuyết thiếu (Modalverben) • Nghề nghiệp & Hoạt động (Bài 7)",
        stem: "dürf- / darf-",
        ending: "-en",
        forms: { ich: "darf", du: "darfst", er_sie_es: "darf", wir: "dürfen", ihr: "dürft", sie_Sie: "dürfen" },
        note: "Modalverb: đổi nguyên âm ü -> a ở số ít. Ngôi ich và er/sie/es chia giống nhau (darf, không có đuôi -t).",
        example: "Im Krankenhaus darf man nicht rauchen."
    },
    {
        infinitiv: "sollen",
        meaning: "nên, được giao nhiệm vụ làm gì",
        group: "Động từ khuyết thiếu (Modalverben) • Nghề nghiệp & Hoạt động (Bài 7)",
        stem: "soll-",
        ending: "-en",
        forms: { ich: "soll", du: "sollst", er_sie_es: "soll", wir: "sollen", ihr: "sollt", sie_Sie: "sollen" },
        note: "Modalverb: giữ nguyên nguyên âm o ở tất cả các ngôi. Ngôi ich và er/sie/es chia giống nhau (soll, không có đuôi -t).",
        example: "Die Sekretärin soll heute viele Kunden anrufen."
    },
    {
        infinitiv: "unterrichten",
        meaning: "giảng dạy, dạy học",
        group: "Gốc -t, -d • Nghề nghiệp & Hoạt động (Bài 7)",
        stem: "unterricht-",
        ending: "-en",
        forms: { ich: "unterrichte", du: "unterrichtest", er_sie_es: "unterrichtet", wir: "unterrichten", ihr: "unterrichtet", sie_Sie: "unterrichten" },
        note: "Gốc kết thúc bằng -t nên thêm -e- ở các ngôi du, er/sie/es, ihr. Tiền tố unter- không tách.",
        example: "Frau Weber unterrichtet Schüler an einer Schule in Berlin."
    },
    {
        infinitiv: "untersuchen",
        meaning: "khám bệnh, kiểm tra (+ Akkusativ)",
        group: "Quy tắc (Regelmäßig) • Nghề nghiệp & Hoạt động (Bài 7)",
        stem: "untersuch-",
        ending: "-en",
        forms: { ich: "untersuche", du: "untersuchst", er_sie_es: "untersucht", wir: "untersuchen", ihr: "untersucht", sie_Sie: "untersuchen" },
        note: "Động từ đi với tân ngữ trực tiếp Cách 4 (Akkusativ): den Patienten untersuchen. Tiền tố unter- không tách.",
        example: "Der Arzt untersucht jeden Tag viele Patienten im Krankenhaus."
    },
    {
        infinitiv: "reparieren",
        meaning: "sửa chữa (+ Akkusativ)",
        group: "Quy tắc đuôi -ieren • Nghề nghiệp & Hoạt động (Bài 7)",
        stem: "reparier-",
        ending: "-en",
        forms: { ich: "repariere", du: "reparierst", er_sie_es: "repariert", wir: "reparieren", ihr: "repariert", sie_Sie: "reparieren" },
        note: "Động từ mượn gốc tiếng Latinh kết thúc bằng -ieren, chia quy tắc, đi với Akkusativ (Autos reparieren).",
        example: "Der KFZ-Mechatroniker repariert das Auto in einer Werkstatt."
    },
    {
        infinitiv: "verkaufen",
        meaning: "bán hàng (+ Akkusativ)",
        group: "Quy tắc (Regelmäßig) • Nghề nghiệp & Hoạt động (Bài 7)",
        stem: "verkauf-",
        ending: "-en",
        forms: { ich: "verkaufe", du: "verkaufst", er_sie_es: "verkauft", wir: "verkaufen", ihr: "verkauft", sie_Sie: "verkaufen" },
        note: "Tiền tố ver- không bao giờ tách. Đi với tân ngữ trực tiếp Akkusativ (Schuhe verkaufen).",
        example: "Die Verkäuferin verkauft moderne Schuhe im Schuhgeschäft."
    },
    {
        infinitiv: "schneiden",
        meaning: "cắt (tóc, giấy, vải)",
        group: "Gốc -t, -d • Nghề nghiệp & Hoạt động (Bài 7)",
        stem: "schneid-",
        ending: "-en",
        forms: { ich: "schneide", du: "schneidest", er_sie_es: "schneidet", wir: "schneiden", ihr: "schneidet", sie_Sie: "schneiden" },
        note: "Gốc kết thúc bằng -d nên chèn thêm -e- ở du schneidest, er/sie/es schneidet, ihr schneidet.",
        example: "Der Friseur schneidet die Haare im Friseursalon."
    },
    {
        infinitiv: "brauchen",
        meaning: "cần cái gì (+ Akkusativ)",
        group: "Quy tắc (Regelmäßig) • Nghề nghiệp & Hoạt động (Bài 7)",
        stem: "brauch-",
        ending: "-en",
        forms: { ich: "brauche", du: "brauchst", er_sie_es: "braucht", wir: "brauchen", ihr: "braucht", sie_Sie: "brauchen" },
        note: "Luôn đòi hỏi tân ngữ trực tiếp ở Cách 4 (Akkusativ): einen Computer brauchen.",
        example: "Bei ihrer Arbeit braucht Petra einen schnellen Computer und einen großen Schreibtisch."
    },
    {
        infinitiv: "bringen",
        meaning: "mang, đưa, dẫn (ai/cái gì đi đâu)",
        group: "Quy tắc (Regelmäßig) • Nghề nghiệp & Hoạt động (Bài 7)",
        stem: "bring-",
        ending: "-en",
        forms: { ich: "bringe", du: "bringst", er_sie_es: "bringt", wir: "bringen", ihr: "bringt", sie_Sie: "bringen" },
        note: "Đưa ai/cái gì đến đâu thường đi với giới từ chỉ hướng Wohin? + Akkusativ: in den Kindergarten bringen, ins Bett bringen.",
        example: "Um acht Uhr dreißig muss Frank seine Tochter in den Kindergarten bringen."
    },
    {
        infinitiv: "abholen",
        meaning: "đón (ai), lấy (đồ)",
        group: "Động từ tách (Trennbare Verben) • Nghề nghiệp & Hoạt động (Bài 7)",
        stem: "ab-hol-",
        ending: "-en",
        forms: { ich: "hole ... ab", du: "holst ... ab", er_sie_es: "holt ... ab", wir: "holen ... ab", ihr: "holt ... ab", sie_Sie: "holen ... ab" },
        note: "Động từ tách: tiền tố ab- tách ra cuối câu ở thì hiện tại đơn. Khi có Modalverb, abholen đứng nguyên mẫu ở cuối câu.",
        example: "Am Nachmittag holt die Mutter ihren Sohn vom Kindergarten ab."
    },
    {
        infinitiv: "schlafen",
        meaning: "ngủ",
        group: "Biến âm gốc (Vokalwechsel) • Nghề nghiệp & Hoạt động (Bài 7)",
        stem: "schlaf- / schläf-",
        ending: "-en",
        forms: { ich: "schlafe", du: "schläfst", er_sie_es: "schläft", wir: "schlafen", ihr: "schlaft", sie_Sie: "schlafen" },
        note: "Biến âm a -> ä ở ngôi du (du schläfst) và er/sie/es (er schläft).",
        example: "Herr Müller hat heute Ferien, deshalb kann er bis sieben Uhr schlafen."
    },

    // =========================================================================
    // ĐỘNG TỪ BÀI 8: THÀNH PHỐ, CHỈ ĐƯỜNG & MODALVERB WOLLEN
    // =========================================================================
    {
        infinitiv: "wollen",
        meaning: "muốn / định làm (kế hoạch, trực tiếp; không dùng gọi món)",
        group: "Động từ khuyết thiếu (Modalverben) • Thành phố & Chỉ đường (Bài 8)",
        stem: "woll- / will-",
        ending: "-en",
        forms: { ich: "will", du: "willst", er_sie_es: "will", wir: "wollen", ihr: "wollt", sie_Sie: "wollen" },
        note: "wollen = muốn/định làm (trực tiếp, mạnh hơn möchten; không dùng khi gọi món hay nhờ người lạ, hãy dùng möchten). Đổi nguyên âm o -> i ở cả 3 ngôi số ít. Ngôi ich và er/sie/es bằng nhau và không có đuôi (ich will, er will).",
        example: "In Deutschland will ich an der Humboldt-Universität studieren."
    },
    {
        infinitiv: "bummeln",
        meaning: "đi dạo phố, tản bộ ngắm cảnh / mua sắm",
        group: "Quy tắc (Regelmäßig) • Thành phố & Chỉ đường (Bài 8)",
        stem: "bummel-",
        ending: "-n",
        forms: { ich: "bummle (bummele)", du: "bummelst", er_sie_es: "bummelt", wir: "bummeln", ihr: "bummelt", sie_Sie: "bummeln" },
        note: "Động từ có đuôi -eln. Ở ngôi ich thường lược bỏ nguyên âm e trước l (ich bummle).",
        example: "Anschließend wollen Maria und ich auf der Friedrichstraße bummeln."
    },
    {
        infinitiv: "vorbeigehen",
        meaning: "đi ngang qua (đi bộ)",
        group: "Động từ tách (Trennbare Verben) • Thành phố & Chỉ đường (Bài 8)",
        stem: "geh- (tiền tố vorbei-)",
        ending: "-en",
        forms: { ich: "gehe ... vorbei", du: "gehst ... vorbei", er_sie_es: "geht ... vorbei", wir: "gehen ... vorbei", ihr: "geht ... vorbei", sie_Sie: "gehen ... vorbei" },
        note: "Động từ tách với tiền tố vorbei-. Luôn kết hợp với giới từ an + Dativ + vorbei.",
        example: "Gehen Sie zuerst an der Bank und an der Kirche vorbei!"
    },
    {
        infinitiv: "vorbeifahren",
        meaning: "lái xe / đi xe ngang qua",
        group: "Động từ tách (Trennbare Verben) • Thành phố & Chỉ đường (Bài 8)",
        stem: "fahr- / fähr- (tiền tố vorbei-)",
        ending: "-en",
        forms: { ich: "fahre ... vorbei", du: "fährst ... vorbei", er_sie_es: "fährt ... vorbei", wir: "fahren ... vorbei", ihr: "fahrt ... vorbei", sie_Sie: "fahren ... vorbei" },
        note: "Động từ tách vừa biến âm a -> ä ở ngôi du/er/sie/es vừa tách tiền tố vorbei-. Đi với an + Dativ + vorbei.",
        example: "Der Sightseeing-Bus fährt am Bundeskanzleramt vorbei."
    },
    {
        infinitiv: "laufen",
        meaning: "đi bộ / chạy bộ",
        group: "Biến âm gốc (Vokalwechsel) • Thành phố & Chỉ đường (Bài 8)",
        stem: "lauf- / läuf-",
        ending: "-en",
        forms: { ich: "laufe", du: "läufst", er_sie_es: "läuft", wir: "laufen", ihr: "lauft", sie_Sie: "laufen" },
        note: "Biến âm đôi au -> äu ở ngôi du (du läufst) và er/sie/es (er läuft).",
        example: "Paula und Alex laufen über die Schlossbrücke."
    },
    {
        infinitiv: "sehen",
        meaning: "nhìn thấy, xem",
        group: "Biến âm gốc (Vokalwechsel) • Thành phố & Chỉ đường (Bài 8)",
        stem: "seh- / sieh-",
        ending: "-en",
        forms: { ich: "sehe", du: "siehst", er_sie_es: "sieht", wir: "sehen", ihr: "seht", sie_Sie: "sehen" },
        note: "Biến âm e -> ie ở ngôi du (du siehst) và er/sie/es (er sieht). Dùng chỉ đường: Rechts sehen Sie die Post.",
        example: "Rechts neben der Ampel sehen Sie die Post."
    },
    {
        infinitiv: "abbiegen",
        meaning: "rẽ, quẹo (trái / phải)",
        group: "Động từ tách (Trennbare Verben) • Thành phố & Chỉ đường (Bài 8)",
        stem: "bieg- (tiền tố ab-)",
        ending: "-en",
        forms: { ich: "biege ... ab", du: "biegst ... ab", er_sie_es: "biegt ... ab", wir: "biegen ... ab", ihr: "biegt ... ab", sie_Sie: "biegen ... ab" },
        note: "Động từ tách với tiền tố ab-. Thường đi kèm trạng từ chỉ hướng links (trái) hoặc rechts (phải).",
        example: "An der zweiten Kreuzung müssen Sie links abbiegen."
    },
    {
        infinitiv: "überqueren",
        meaning: "băng qua (đường, cầu, quảng trường)",
        group: "Quy tắc (Regelmäßig) • Thành phố & Chỉ đường (Bài 8)",
        stem: "überquer-",
        ending: "-en",
        forms: { ich: "überquere", du: "überquerst", er_sie_es: "überquert", wir: "überqueren", ihr: "überquert", sie_Sie: "überqueren" },
        note: "Tiền tố über- ở đây KHÔNG tách. Động từ đòi hỏi tân ngữ trực tiếp ở Cách 4 (Akkusativ).",
        example: "Bitte überqueren Sie die Straße an der Ampel!"
    },
    {
        infinitiv: "besichtigen",
        meaning: "tham quan, ngắm cảnh (danh lam thắng cảnh, bảo tàng)",
        group: "Quy tắc (Regelmäßig) • Thành phố & Chỉ đường (Bài 8)",
        stem: "besichtig-",
        ending: "-en",
        forms: { ich: "besichtige", du: "besichtigst", er_sie_es: "besichtigt", wir: "besichtigen", ihr: "besichtigt", sie_Sie: "besichtigen" },
        note: "Tiền tố không tách be-, đi với tân ngữ ở Cách 4 (Akkusativ).",
        example: "Die Touristen wollen heute den Reichstag und das Schloss Bellevue besichtigen."
    },
    {
        infinitiv: "studieren",
        meaning: "học đại học, nghiên cứu chuyên ngành",
        group: "Quy tắc đuôi -ieren • Thành phố & Chỉ đường (Bài 8)",
        stem: "studier-",
        ending: "-en",
        forms: { ich: "studiere", du: "studierst", er_sie_es: "studiert", wir: "studieren", ihr: "studiert", sie_Sie: "studieren" },
        note: "Động từ có đuôi -ieren, chia theo quy tắc chuẩn: -e, -st, -t, -en, -t, -en.",
        example: "Mein Cousin will nächstes Jahr in Berlin Architektur studieren."
    },
    {
        infinitiv: "hören",
        meaning: "nghe (nhạc, hòa nhạc)",
        group: "Quy tắc (Regelmäßig) • Thành phố & Chỉ đường (Bài 8)",
        stem: "hör-",
        ending: "-en",
        forms: { ich: "höre", du: "hörst", er_sie_es: "hört", wir: "hören", ihr: "hört", sie_Sie: "hören" },
        note: "Động từ quy tắc, giữ nguyên âm biến đổi ö ở tất cả các ngôi.",
        example: "Am Nachmittag gehen sie in den Berliner Dom und hören ein Orgelkonzert."
    },
    {
        infinitiv: "wenden",
        meaning: "quay đầu xe, quay đầu lại",
        group: "Gốc -t, -d • Thành phố & Chỉ đường (Bài 8)",
        stem: "wend-",
        ending: "-en",
        forms: { ich: "wende", du: "wendest", er_sie_es: "wendet", wir: "wenden", ihr: "wendet", sie_Sie: "wenden" },
        note: "Gốc kết thúc bằng -d nên các ngôi du, er/sie/es, ihr chèn thêm nguyên âm đệm -e- (du wendest, er wendet).",
        example: "Sie fahren in die falsche Richtung, bitte wenden Sie an der nächsten Kreuzung!"
    },

    {
        infinitiv: "übernachten",
        meaning: "qua đêm, ngủ lại",
        group: "Tiền tố không tách • Du lịch & Perfekt (Bài 9)",
        stem: "übernacht-",
        ending: "-en",
        forms: {"ich": "übernachte", "du": "übernachtest", "er_sie_es": "übernachtet", "wir": "übernachten", "ihr": "übernachtet", "sie_Sie": "übernachten"},
        perfekt: "hat übernachtet",
        note: "Tiền tố không tách über- + gốc đuôi -t nên chèn thêm nguyên âm đệm -e- (er übernachtet). Perfekt: hat übernachtet.",
        example: "Die Familie hat in einer kleinen Pension übernachtet."
    },
    {
        infinitiv: "fotografieren",
        meaning: "chụp ảnh",
        group: "Đuôi -ieren • Du lịch & Perfekt (Bài 9)",
        stem: "fotografier-",
        ending: "-en",
        forms: {"ich": "fotografiere", "du": "fotografierst", "er_sie_es": "fotografiert", "wir": "fotografieren", "ihr": "fotografiert", "sie_Sie": "fotografieren"},
        perfekt: "hat fotografiert",
        note: "Động từ có hậu tố ngoại lai -ieren thì Partizip II KHÔNG có tiền tố ge- (hat fotografiert).",
        example: "Er hat den Sonnenuntergang am Meer fotografiert."
    },
    {
        infinitiv: "erreichen",
        meaning: "đến được, đạt tới",
        group: "Tiền tố không tách • Du lịch & Perfekt (Bài 9)",
        stem: "erreich-",
        ending: "-en",
        forms: {"ich": "erreiche", "du": "erreichst", "er_sie_es": "erreicht", "wir": "erreichen", "ihr": "erreicht", "sie_Sie": "erreichen"},
        perfekt: "hat erreicht",
        note: "Tiền tố không tách er- -> Partizip II không có ge- (hat erreicht).",
        example: "Wir haben das Reiseziel am Abend erreicht."
    },
    {
        infinitiv: "wandern",
        meaning: "đi bộ đường dài",
        group: "Quy tắc di chuyển • Du lịch & Perfekt (Bài 9)",
        stem: "wander-",
        ending: "-n",
        forms: {"ich": "wandere", "du": "wanderst", "er_sie_es": "wandert", "wir": "wandern", "ihr": "wandert", "sie_Sie": "wandern"},
        perfekt: "ist gewandert",
        note: "Động từ chỉ chuyển động di chuyển đổi vị trí nên thì Perfekt bắt buộc dùng trợ động từ sein (ist gewandert).",
        example: "Mein Vater ist früher oft in den Bergen gewandert."
    },
    {
        infinitiv: "zelten",
        meaning: "cắm trại, dựng lều",
        group: "Gốc -t, -d • Du lịch & Perfekt (Bài 9)",
        stem: "zelt-",
        ending: "-en",
        forms: {"ich": "zelte", "du": "zeltest", "er_sie_es": "zeltet", "wir": "zelten", "ihr": "zeltet", "sie_Sie": "zelten"},
        perfekt: "hat gezeltet",
        note: "Gốc kết thúc bằng -t nên các ngôi du, er/sie/es, ihr chèn thêm -e- (er zeltet). Perfekt: hat gezeltet.",
        example: "Die Kinder haben im Garten gezeltet."
    },
    {
        infinitiv: "probieren",
        meaning: "thử (món ăn)",
        group: "Đuôi -ieren • Du lịch & Perfekt (Bài 9)",
        stem: "probier-",
        ending: "-en",
        forms: {"ich": "probiere", "du": "probierst", "er_sie_es": "probiert", "wir": "probieren", "ihr": "probiert", "sie_Sie": "probieren"},
        perfekt: "hat probiert",
        note: "Động từ đuôi -ieren không có ge- ở Partizip II (hat probiert).",
        example: "Hast du schon die Nudelsuppe probiert?"
    },
    {
        infinitiv: "passieren",
        meaning: "xảy ra",
        group: "Đuôi -ieren • Du lịch & Perfekt (Bài 9)",
        stem: "passier-",
        ending: "-en",
        forms: {"ich": "passiere", "du": "passierst", "er_sie_es": "passiert", "wir": "passieren", "ihr": "passiert", "sie_Sie": "passieren"},
        perfekt: "ist passiert",
        note: "Động từ chỉ sự việc/trạng thái xảy ra biến chuyển, luôn dùng trợ động từ sein và chủ yếu đi với ngôi es (es ist passiert).",
        example: "Im Urlaub ist etwas Lustiges passiert."
    },
    {
        infinitiv: "anschauen",
        meaning: "ngắm, xem",
        group: "Động từ tách • Du lịch & Perfekt (Bài 9)",
        stem: "schau- (an)",
        ending: "-en",
        forms: {"ich": "schaue ... an", "du": "schaust ... an", "er_sie_es": "schaut ... an", "wir": "schauen ... an", "ihr": "schaut ... an", "sie_Sie": "schauen ... an"},
        perfekt: "hat angeschaut",
        note: "Động từ tách tiền tố an- đứng cuối mệnh đề chính ở Präsens. Perfekt: ge chèn vào giữa (hat angeschaut).",
        example: "Die Touristen haben die Altstadt angeschaut."
    },
    {
        infinitiv: "planen",
        meaning: "lên kế hoạch",
        group: "Quy tắc • Du lịch & Perfekt (Bài 9)",
        stem: "plan-",
        ending: "-en",
        forms: {"ich": "plane", "du": "planst", "er_sie_es": "plant", "wir": "planen", "ihr": "plant", "sie_Sie": "planen"},
        perfekt: "hat geplant",
        note: "Động từ quy tắc chuẩn: ge + plan + t = geplant. Đi với tân ngữ Akkusativ nên dùng haben (hat geplant).",
        example: "Mein Onkel hat die Reise im Januar geplant."
    },
    {
        infinitiv: "regnen",
        meaning: "mưa",
        group: "Gốc -t, -d • Du lịch & Perfekt (Bài 9)",
        stem: "regn-",
        ending: "-en",
        forms: {"ich": "regne", "du": "regnest", "er_sie_es": "regnet", "wir": "regnen", "ihr": "regnet", "sie_Sie": "regnen"},
        perfekt: "hat geregnet",
        note: "Hiện tượng thời tiết, chủ ngữ giả 'es'. Gốc regn- thêm -et ở Partizip II (es hat geregnet).",
        example: "In den Alpen hat es drei Tage geregnet."
    },
    {
        infinitiv: "bleiben",
        meaning: "ở lại",
        group: "Bất quy tắc • Du lịch & Perfekt (Bài 9)",
        stem: "bleib-",
        ending: "-en",
        forms: {"ich": "bleibe", "du": "bleibst", "er_sie_es": "bleibt", "wir": "bleiben", "ihr": "bleibt", "sie_Sie": "bleiben"},
        perfekt: "ist geblieben",
        note: "Thuộc nhóm 3 động từ đặc biệt (sein, bleiben, werden) luôn chia với trợ động từ sein ở thì Perfekt (ist geblieben).",
        example: "Meine Freunde sind nur einen Tag in der Stadt geblieben."
    },
    {
        infinitiv: "schwimmen",
        meaning: "bơi",
        group: "Bất quy tắc • Du lịch & Perfekt (Bài 9)",
        stem: "schwimm-",
        ending: "-en",
        forms: {"ich": "schwimme", "du": "schwimmst", "er_sie_es": "schwimmt", "wir": "schwimmen", "ihr": "schwimmt", "sie_Sie": "schwimmen"},
        perfekt: "ist geschwommen",
        note: "Động từ di chuyển trong nước, thì Perfekt dùng trợ động từ sein (ist geschwommen).",
        example: "Die Kinder sind zur Insel geschwommen."
    },
    {
        infinitiv: "treffen",
        meaning: "gặp",
        group: "Biến âm • Du lịch & Perfekt (Bài 9)",
        stem: "treff-",
        ending: "-en",
        forms: {"ich": "treffe", "du": "triffst", "er_sie_es": "trifft", "wir": "treffen", "ihr": "trefft", "sie_Sie": "treffen"},
        perfekt: "hat getroffen",
        note: "Biến âm e -> i ở ngôi du và er/sie/es (triffst, trifft). Partizip II đổi nguyên âm thành -o- (hat getroffen).",
        example: "Am Strand habe ich eine Freundin getroffen."
    },
    {
        infinitiv: "buchen",
        meaning: "đặt (phòng, vé)",
        group: "Quy tắc • Du lịch & Perfekt (Bài 9)",
        stem: "buch-",
        ending: "-en",
        forms: {"ich": "buche", "du": "buchst", "er_sie_es": "bucht", "wir": "buchen", "ihr": "bucht", "sie_Sie": "buchen"},
        perfekt: "hat gebucht",
        note: "Động từ quy tắc: ge + buch + t = gebucht. Đi với tân ngữ buchen ein Hotel / ein Zimmer nên dùng haben (hat gebucht).",
        example: "Wir haben zwei Zimmer für drei Nächte gebucht."
    },
    // --- ĐỘNG TỪ BÀI 10: ESSEN UND TRINKEN (ẨM THỰC, SO SÁNH & MUA SẮM) ---
    {
        infinitiv: "mögen",
        meaning: "thích (thích một thứ cụ thể)",
        group: "Bất quy tắc & Khuyết thiếu (Unregelmäßig & Modalverben)",
        stem: "mög-",
        ending: "-en",
        forms: { ich: "mag", du: "magst", er_sie_es: "mag", wir: "mögen", ihr: "mögt", sie_Sie: "mögen" },
        note: "Động từ khuyết thiếu, đổi ö -> a ở số ít (mag, magst). Thường đi với danh từ chỉ món ăn, sở thích (Magst du Fisch?). Perfekt sẽ học ở A2.",
        example: "Magst du Fisch? – Ja, ich mag Fisch sehr."
    },
    {
        infinitiv: "wünschen",
        meaning: "mong muốn, cần (Was wünschen Sie, bitte?)",
        group: "Quy tắc • Ẩm thực & Mua sắm (Bài 10)",
        stem: "wünsch-",
        ending: "-en",
        forms: { ich: "wünsche", du: "wünschst", er_sie_es: "wünscht", wir: "wünschen", ihr: "wünscht", sie_Sie: "wünschen" },
        perfekt: "hat gewünscht",
        note: "Gốc kết thúc bằng -sch nên ngôi du vẫn thêm -st đầy đủ: du wünschst.",
        example: "Was wünschen Sie, bitte? – Ein Kilo Äpfel, bitte."
    },
    {
        infinitiv: "kochen",
        meaning: "nấu ăn",
        group: "Quy tắc • Ẩm thực & Mua sắm (Bài 10)",
        stem: "koch-",
        ending: "-en",
        forms: { ich: "koche", du: "kochst", er_sie_es: "kocht", wir: "kochen", ihr: "kocht", sie_Sie: "kochen" },
        perfekt: "hat gekocht",
        note: "Động từ quy tắc: ge + koch + t = gekocht. Dùng trợ động từ haben.",
        example: "Mein Vater kocht gern Fisch mit Reis."
    },
    {
        infinitiv: "backen",
        meaning: "nướng bánh",
        group: "Biến âm • Ẩm thực & Mua sắm (Bài 10)",
        stem: "back-",
        ending: "-en",
        forms: { ich: "backe", du: "bäckst", er_sie_es: "bäckt", wir: "backen", ihr: "backt", sie_Sie: "backen" },
        perfekt: "hat gebacken",
        note: "Biến âm a -> ä ở ngôi du và er/sie/es (bäckst, bäckt). Partizip II dạng ge-en: hat gebacken.",
        example: "Am Sonntag backe ich einen leckeren Kuchen."
    },
    {
        infinitiv: "braten",
        meaning: "chiên, rán",
        group: "Biến âm • Ẩm thực & Mua sắm (Bài 10)",
        stem: "brat-",
        ending: "-en",
        forms: { ich: "brate", du: "brätst", er_sie_es: "brät", wir: "braten", ihr: "bratet", sie_Sie: "braten" },
        perfekt: "hat gebraten",
        note: "Biến âm a -> ä ở ngôi du và er/sie/es (brätst, brät). Partizip II: hat gebraten.",
        example: "Er brät Fisch mit Zwiebeln in der Pfanne."
    },
    {
        infinitiv: "schmecken",
        meaning: "có vị, ngon (Das schmeckt gut)",
        group: "Quy tắc • Ẩm thực & Mua sắm (Bài 10)",
        stem: "schmeck-",
        ending: "-en",
        forms: { ich: "schmecke", du: "schmeckst", er_sie_es: "schmeckt", wir: "schmecken", ihr: "schmeckt", sie_Sie: "schmecken" },
        perfekt: "hat geschmeckt",
        note: "Thường dùng với ngôi es hoặc danh từ món ăn làm chủ ngữ: Die Suppe schmeckt sehr gut.",
        example: "Die Suppe schmeckt sehr gut."
    },
    {
        infinitiv: "bestellen",
        meaning: "gọi món, đặt hàng",
        group: "Quy tắc • Ẩm thực & Mua sắm (Bài 10)",
        stem: "bestell-",
        ending: "-en",
        forms: { ich: "bestelle", du: "bestellst", er_sie_es: "bestellt", wir: "bestellen", ihr: "bestellt", sie_Sie: "bestellen" },
        perfekt: "hat bestellt",
        note: "Tiền tố không tách be- nên Partizip II không có ge-: hat bestellt.",
        example: "Ich bestelle einen Salat und ein Mineralwasser."
    },
    {
        infinitiv: "bezahlen",
        meaning: "trả tiền, thanh toán",
        group: "Quy tắc • Ẩm thực & Mua sắm (Bài 10)",
        stem: "bezahl-",
        ending: "-en",
        forms: { ich: "bezahle", du: "bezahlst", er_sie_es: "bezahlt", wir: "bezahlen", ihr: "bezahlt", sie_Sie: "bezahlen" },
        perfekt: "hat bezahlt",
        note: "Tiền tố không tách be- nên Partizip II không có ge-: hat bezahlt.",
        example: "Wir bezahlen zusammen an der Kasse."
    },
    {
        infinitiv: "vergleichen",
        meaning: "so sánh (Preise vergleichen)",
        group: "Bất quy tắc • Ẩm thực & Mua sắm (Bài 10)",
        stem: "vergleich-",
        ending: "-en",
        forms: { ich: "vergleiche", du: "vergleichst", er_sie_es: "vergleicht", wir: "vergleichen", ihr: "vergleicht", sie_Sie: "vergleichen" },
        perfekt: "hat verglichen",
        note: "Präsens chia theo quy tắc. Partizip II đổi nguyên âm ei -> i và có tiền tố ver-: hat verglichen.",
        example: "Auf dem Markt vergleichen wir die Preise."
    },
    {
        infinitiv: "empfehlen",
        meaning: "giới thiệu, gợi ý món",
        group: "Biến âm • Ẩm thực & Mua sắm (Bài 10)",
        stem: "empfehl-",
        ending: "-en",
        forms: { ich: "empfehle", du: "empfiehlst", er_sie_es: "empfiehlt", wir: "empfehlen", ihr: "empfehlt", sie_Sie: "empfehlen" },
        perfekt: "hat empfohlen",
        note: "Biến âm e -> ie ở ngôi du và er/sie/es (empfiehlst, empfiehlt). Partizip II: hat empfohlen.",
        example: "Der Kellner hat uns den frischen Fisch empfohlen."
    },,
    // =========================================================================
    // ĐỘNG TỪ BÀI 11: TRANG PHỤC, MÀU SẮC, DIES- & THỜI TIẾT
    // =========================================================================
    {
        infinitiv: "tragen",
        meaning: "mặc, mang, đeo (+ Akk)",
        group: "Biến âm • Trang phục & Thời tiết (Bài 11)",
        stem: "trag-",
        ending: "-en",
        forms: { ich: "trage", du: "trägst", er_sie_es: "trägt", wir: "tragen", ihr: "tragt", sie_Sie: "tragen" },
        perfekt: "hat getragen",
        note: "Bất quy tắc biến âm a -> ä ở ngôi du và er/sie/es (trägst, trägt). Riêng ihr tragt không đổi âm. Đi với Akkusativ (+ Akk).",
        example: "Meine Schwester trägt gern Röcke."
    },
    {
        infinitiv: "anziehen",
        meaning: "mặc vào (+ Akk)",
        group: "Động từ tách • Trang phục (Bài 11)",
        stem: "zieh-",
        ending: "-en",
        forms: { ich: "ziehe an", du: "ziehst an", er_sie_es: "zieht an", wir: "ziehen an", ihr: "zieht an", sie_Sie: "ziehen an" },
        perfekt: "hat angezogen",
        note: "Động từ tách tiền tố an-. Đi với Akkusativ (+ Akk). Perfekt: hat angezogen.",
        example: "Zuerst ziehe ich die Hose an."
    },
    {
        infinitiv: "ausziehen",
        meaning: "cởi ra (+ Akk)",
        group: "Động từ tách • Trang phục (Bài 11)",
        stem: "zieh-",
        ending: "-en",
        forms: { ich: "ziehe aus", du: "ziehst aus", er_sie_es: "zieht aus", wir: "ziehen aus", ihr: "zieht aus", sie_Sie: "ziehen aus" },
        perfekt: "hat ausgezogen",
        note: "Động từ tách tiền tố aus-. Đi với Akkusativ (+ Akk). Perfekt: hat ausgezogen.",
        example: "Am Abend ziehe ich die Schuhe aus."
    },
    {
        infinitiv: "anprobieren",
        meaning: "thử quần áo (+ Akk)",
        group: "Động từ tách • Mua sắm (Bài 11)",
        stem: "probier-",
        ending: "-en",
        forms: { ich: "probiere an", du: "probierst an", er_sie_es: "probiert an", wir: "probieren an", ihr: "probiert an", sie_Sie: "probieren an" },
        perfekt: "hat anprobiert",
        note: "Động từ tách an- kết hợp hậu tố -ieren (Partizip II: hat anprobiert). Đi với Akkusativ (+ Akk).",
        example: "Ich probiere die Hose an."
    },
    {
        infinitiv: "passen",
        meaning: "vừa với (+ Dativ)",
        group: "Gốc -s, -ß, -z • Trang phục (Bài 11)",
        stem: "pass-",
        ending: "-en",
        forms: { ich: "passe", du: "passt", er_sie_es: "passt", wir: "passen", ihr: "passt", sie_Sie: "passen" },
        perfekt: "hat gepasst",
        note: "Đi với Dativ (+ Dativ). Món đồ là chủ ngữ (Nom), người cảm nhận ở Dativ. Ngôi du: du passt.",
        example: "Die Schuhe passen mir sehr gut."
    },
    {
        infinitiv: "gehören",
        meaning: "thuộc về, của (+ Dativ)",
        group: "Quy tắc • Sở hữu (Bài 11)",
        stem: "gehör-",
        ending: "-en",
        forms: { ich: "gehöre", du: "gehörst", er_sie_es: "gehört", wir: "gehören", ihr: "gehört", sie_Sie: "gehören" },
        perfekt: "hat gehört",
        note: "Tiền tố không tách ge- (Partizip II: hat gehört). Đi với Dativ (+ Dativ).",
        example: "Der Schal gehört meiner Mutter."
    },
    {
        infinitiv: "schenken",
        meaning: "tặng (+ Dat + Akk)",
        group: "Quy tắc • Quà tặng (Bài 11)",
        stem: "schenk-",
        ending: "-en",
        forms: { ich: "schenke", du: "schenkst", er_sie_es: "schenkt", wir: "schenken", ihr: "schenkt", sie_Sie: "schenken" },
        perfekt: "hat geschenkt",
        note: "Đi với cả 2 tân ngữ (+ Dativ người nhận + Akkusativ món quà): schenken + Dat + Akk.",
        example: "Ich schenke meinem Vater eine Krawatte."
    },
    {
        infinitiv: "mitnehmen",
        meaning: "mang theo (+ Akk)",
        group: "Động từ tách • Thời tiết (Bài 11)",
        stem: "nehm-",
        ending: "-en",
        forms: { ich: "nehme mit", du: "nimmst mit", er_sie_es: "nimmt mit", wir: "nehmen mit", ihr: "nehmt mit", sie_Sie: "nehmen mit" },
        perfekt: "hat mitgenommen",
        note: "Động từ tách mit- và đổi âm e -> i (du nimmst mit, er nimmt mit). Đi với Akkusativ (+ Akk).",
        example: "Bei Regen nehme ich einen Regenschirm mit."
    },
    {
        infinitiv: "aussehen",
        meaning: "trông có vẻ, nhìn bề ngoài",
        group: "Động từ tách • Nhận xét (Bài 11)",
        stem: "seh-",
        ending: "-en",
        forms: { ich: "sehe aus", du: "siehst aus", er_sie_es: "sieht aus", wir: "sehen aus", ihr: "seht aus", sie_Sie: "sehen aus" },
        perfekt: "hat ausgesehen",
        note: "Động từ tách aus- và biến âm e -> ie (du siehst aus, er sieht aus).",
        example: "Du siehst in dem Anzug gut aus."
    },
    {
        infinitiv: "schneien",
        meaning: "tuyết rơi (thời tiết)",
        group: "Thời tiết (Bài 11)",
        stem: "schnei-",
        ending: "-en",
        forms: { ich: "—", du: "—", er_sie_es: "es schneit", wir: "—", ihr: "—", sie_Sie: "—" },
        perfekt: "hat geschneit",
        note: "Động từ thời tiết vô nhân xưng, chỉ dùng với chủ ngữ es (es schneit). Perfekt: hat geschneit.",
        example: "Im Januar schneit es in den Alpen."
    },
    {
        infinitiv: "scheinen",
        meaning: "chiếu sáng (mặt trời)",
        group: "Thời tiết (Bài 11)",
        stem: "schein-",
        ending: "-en",
        forms: { ich: "scheine", du: "scheinst", er_sie_es: "scheint", wir: "scheinen", ihr: "scheint", sie_Sie: "scheinen" },
        perfekt: "hat geschienen",
        note: "Partizip II bất quy tắc: hat geschienen. Thường gặp: Die Sonne scheint.",
        example: "Heute scheint die Sonne."
    },
    {
        infinitiv: "gewittern",
        meaning: "có dông bão (thời tiết)",
        group: "Thời tiết (Bài 11)",
        stem: "gewitter-",
        ending: "-n",
        forms: { ich: "—", du: "—", er_sie_es: "es gewittert", wir: "—", ihr: "—", sie_Sie: "—" },
        perfekt: "hat gewittert",
        note: "Động từ thời tiết vô nhân xưng với chủ ngữ es: es gewittert. Perfekt: hat gewittert.",
        example: "Heute Nacht gewittert es."
    },
    {
        infinitiv: "frieren",
        meaning: "thấy lạnh, cảm thấy rét",
        group: "Bất quy tắc • Thời tiết (Bài 11)",
        stem: "frier-",
        ending: "-en",
        forms: { ich: "friere", du: "frierst", er_sie_es: "friert", wir: "frieren", ihr: "friert", sie_Sie: "frieren" },
        perfekt: "hat gefroren",
        note: "Partizip II bất quy tắc đổi ie -> o: hat gefroren. Nghĩa: bị lạnh, rét cóng.",
        example: "Ich friere ohne Handschuhe."
    },
    {
        infinitiv: "schwitzen",
        meaning: "đổ mồ hôi",
        group: "Gốc -s, -ß, -z • Thời tiết (Bài 11)",
        stem: "schwitz-",
        ending: "-en",
        forms: { ich: "schwitze", du: "schwitzt", er_sie_es: "schwitzt", wir: "schwitzen", ihr: "schwitzt", sie_Sie: "schwitzen" },
        perfekt: "hat geschwitzt",
        note: "Gốc -z nên ngôi du không thêm -s- mà chỉ thêm -t (du schwitzt).",
        example: "Bei Hitze schwitze ich viel."
    }

];

let currentVerbFilterGroup = "all";
let currentVerbSearchQuery = "";

/**
 * Hàm định dạng màu sắc cho dạng chia động từ
 */
function formatConjugatedForm(verb, personKey, value) {
    const vInf = verb.infinitiv;

    // 1. Trường hợp đặc biệt sein, haben
    if (vInf === "sein") {
        return `<span class="font-black text-indigo-700 bg-indigo-50 px-2 py-0.5 rounded-md border border-indigo-200">${value}</span>`;
    }
    if (vInf === "haben") {
        if (personKey === "du" || personKey === "er_sie_es") {
            return `<span class="font-black text-amber-700 bg-amber-50 px-2 py-0.5 rounded-md border border-amber-200">${value}</span>`;
        }
    }
    if (["möchten", "müssen", "können", "wollen", "dürfen", "sollen"].includes(vInf)) {
        if (personKey === "ich" || personKey === "er_sie_es") {
            return `<span class="font-black text-rose-700 bg-rose-50 px-2 py-0.5 rounded-md border border-rose-200">${value}</span>`;
        }
    }

    // 2. Trường hợp biến âm gốc
    if (verb.group.includes("Biến âm")) {
        if (personKey === "du" || personKey === "er_sie_es") {
            return `<span class="font-black text-amber-700 bg-amber-50 px-2 py-0.5 rounded-md border border-amber-200">${value}</span>`;
        }
    }

    // 3. Trường hợp gốc kết thúc -t, -d
    if (verb.group.includes("-t, -d")) {
        if (personKey === "du" || personKey === "er_sie_es" || personKey === "ihr") {
            return `<span class="font-black text-emerald-700 bg-emerald-50 px-2 py-0.5 rounded-md border border-emerald-200">${value}</span>`;
        }
    }

    // 4. Trường hợp -s, -ß, -z
    if (verb.group.includes("-s, -ß, -z")) {
        if (personKey === "du") {
            return `<span class="font-black text-purple-700 bg-purple-50 px-2 py-0.5 rounded-md border border-purple-200">${value}</span>`;
        }
    }

    // 5. Trường hợp Động từ tách (Trennbare Verben)
    if (verb.group.includes("tách") || verb.group.includes("Trennbare")) {
        return `<span class="font-black text-sky-800 bg-sky-50 px-1.5 py-0.5 rounded-md border border-sky-200">${value}</span>`;
    }

    // Mặc định: Highlight phần đuôi
    return `<span class="font-black text-slate-900">${value}</span>`;
}

/**
 * Đọc lần lượt 6 ngôi của động từ bằng giọng bản xứ de-DE
 */
function speakAllForms(verbInfinitiv) {
    const verb = GERMAN_VERBS_DB.find(v => v.infinitiv === verbInfinitiv);
    if (!verb) return;

    const list = [
        `ich ${verb.forms.ich}`,
        `du ${verb.forms.du}`,
        `er, sie, es ${verb.forms.er_sie_es}`,
        `wir ${verb.forms.wir}`,
        `ihr ${verb.forms.ihr}`,
        `sie und Sie ${verb.forms.sie_Sie}`
    ];

    let i = 0;
    function speakNext() {
        if (i < list.length) {
            if (typeof window.speakGerman === 'function') {
                window.speakGerman(list[i]);
            }
            i++;
            setTimeout(speakNext, 1100);
        }
    }
    speakNext();
}

/**
 * Đọc lần lượt 6 ngôi của thì Quá khứ đơn (Präteritum)
 */
function speakAllPraeteritumForms(verbInfinitiv) {
    const verb = GERMAN_VERBS_DB.find(v => v.infinitiv === verbInfinitiv);
    if (!verb || !verb.praeteritum) return;

    const list = [
        `ich ${verb.praeteritum.ich}`,
        `du ${verb.praeteritum.du}`,
        `er, sie, es ${verb.praeteritum.er_sie_es}`,
        `wir ${verb.praeteritum.wir}`,
        `ihr ${verb.praeteritum.ihr}`,
        `sie und Sie ${verb.praeteritum.sie_Sie}`
    ];

    let i = 0;
    function speakNext() {
        if (i < list.length) {
            if (typeof window.speakGerman === 'function') {
                window.speakGerman(list[i]);
            }
            i++;
            setTimeout(speakNext, 1100);
        }
    }
    speakNext();
}

const VERB_GROUPS = [
    { id: "all", label: "Tất cả" },
    { id: "Trang phục & Thời tiết", label: "👗 Trang phục & Thời tiết (Bài 11)" },
    { id: "Ẩm thực & Mua sắm", label: "🥦 Ẩm thực, So sánh & Mua sắm (Bài 10)" },
    { id: "Thành phố & Chỉ đường", label: "🏙️ Thành phố & Chỉ đường (Bài 8)" },
    { id: "Động từ khuyết thiếu", label: "⭐ Động từ khuyết thiếu & Nghề nghiệp (Bài 7)" },
    { id: "Di chuyển & Định hướng", label: "🚆 Di chuyển, Định hướng & Dativ (Bài 6)" },
    { id: "Động từ tách", label: "Động từ tách (Trennbare Verben)" },
    { id: "Quy tắc", label: "Quy tắc (Regelmäßig)" },
    { id: "-s, -ß, -z", label: "Gốc -s, -ß, -z (heißen, tanzen)" },
    { id: "-t, -d", label: "Gốc -t, -d (mieten, arbeiten)" },
    { id: "Biến âm", label: "Biến âm gốc (nehmen, lesen)" },
    { id: "Bất quy tắc", label: "Bất quy tắc & Khuyết thiếu (sein, möchten)" }
];

function updateVerbKonjugatorUI() {
    const cardsGrid = document.getElementById('verb-cards-grid');
    const filterPills = document.getElementById('verb-filter-pills');
    const clearWrap = document.getElementById('verb-clear-btn-wrap');
    if (!cardsGrid || !filterPills || !clearWrap) return;

    const q = (currentVerbSearchQuery || "").toLowerCase().trim();
    const filteredVerbs = GERMAN_VERBS_DB.filter(v => {
        const matchGroup = (currentVerbFilterGroup === "all") || v.group.toLowerCase().includes(currentVerbFilterGroup.toLowerCase());
        const matchSearch = !q ||
            v.infinitiv.toLowerCase().includes(q) ||
            v.meaning.toLowerCase().includes(q) ||
            Object.values(v.forms).some(f => f.toLowerCase().includes(q));
        return matchGroup && matchSearch;
    });

    clearWrap.innerHTML = currentVerbSearchQuery ? `
        <button onclick="clearVerbSearch()" class="px-4 py-3 rounded-2xl bg-white/10 hover:bg-white/20 text-white text-xs font-bold border border-white/20 transition cursor-pointer">
            ✕ Xóa tìm kiếm
        </button>
    ` : '';

    filterPills.innerHTML = VERB_GROUPS.map(g => {
        const count = g.id === "all"
            ? GERMAN_VERBS_DB.length
            : GERMAN_VERBS_DB.filter(v => v.group.toLowerCase().includes(g.id.toLowerCase())).length;
        const isActive = currentVerbFilterGroup === g.id;
        return `
            <button onclick="setVerbFilterGroup('${g.id}')" class="px-3.5 py-1.5 rounded-xl text-xs font-bold transition whitespace-nowrap shrink-0 cursor-pointer ${isActive ? 'bg-indigo-600 text-white shadow-sm' : 'bg-slate-100 hover:bg-slate-200 text-slate-700'}">
                ${g.label} (${count})
            </button>
        `;
    }).join('');

    if (filteredVerbs.length === 0) {
        cardsGrid.innerHTML = `
            <div class="col-span-full p-8 rounded-3xl bg-white border border-slate-200 text-center space-y-3">
                <div class="text-3xl">🔍</div>
                <h4 class="text-base font-bold text-slate-800">Không tìm thấy động từ nào phù hợp với từ khóa "${currentVerbSearchQuery}"</h4>
                <p class="text-xs text-slate-500">Hãy thử gõ từ nguyên mẫu như 'machen', 'sein', 'wohnen' hoặc nghĩa tiếng Việt như 'uống', 'sống', 'thuê'.</p>
                <button onclick="clearVerbSearch()" class="px-4 py-2 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white font-bold text-xs cursor-pointer">
                    Hiển thị toàn bộ ${GERMAN_VERBS_DB.length} động từ
                </button>
            </div>
        `;
        return;
    }

    cardsGrid.innerHTML = filteredVerbs.map(v => {
        let badgeColor = "bg-indigo-50 text-indigo-700 border-indigo-200";
        if (v.group.includes("Biến âm")) badgeColor = "bg-amber-50 text-amber-800 border-amber-300";
        else if (v.group.includes("-t, -d")) badgeColor = "bg-emerald-50 text-emerald-800 border-emerald-300";
        else if (v.group.includes("-s, -ß, -z")) badgeColor = "bg-purple-50 text-purple-800 border-purple-300";
        else if (v.group.includes("Bất quy tắc")) badgeColor = "bg-rose-50 text-rose-800 border-rose-300";
        else if (v.group.includes("tách")) badgeColor = "bg-sky-50 text-sky-800 border-sky-300";

        const safeExample = v.example.replace(/'/g, "\\'");

        const cleanSpeak = (person, val) => (person + ' ' + (val || '').replace(/\\.\\.\\./g, ' ')).replace(/\\s+/g, ' ').trim();

        return `
            <div class="p-5 sm:p-6 rounded-3xl bg-white border border-slate-200 shadow-sm hover:shadow-lg hover:border-indigo-300 transition-all flex flex-col justify-between space-y-4">
                <!-- Tiêu đề động từ & Nhóm -->
                <div>
                    <div class="flex items-start justify-between gap-3 flex-wrap">
                        <div class="flex items-baseline gap-2.5">
                            <h3 class="text-2xl font-black text-slate-900 tracking-tight">${v.infinitiv}</h3>
                            <button onclick="speakGerman('${v.infinitiv}')" class="w-8 h-8 rounded-xl bg-slate-100 hover:bg-indigo-600 text-slate-600 hover:text-white flex items-center justify-center text-xs transition shadow-xs cursor-pointer" title="Phát âm nguyên mẫu">
                                🔊
                            </button>
                        </div>
                        <span class="px-2.5 py-1 rounded-lg text-[11px] font-bold border ${badgeColor}">
                            ${v.group.split('(')[0].trim()}
                        </span>
                    </div>
                    <p class="text-sm font-bold text-indigo-600 mt-1">${v.meaning}</p>
                    
                    <!-- Phân tích gốc + đuôi -->
                    <div class="mt-2.5 flex items-center gap-2 text-xs">
                        <span class="px-2 py-0.5 rounded-md bg-slate-100 text-slate-600 font-semibold border border-slate-200">
                            Gốc: <b class="text-slate-900">${v.stem}</b>
                        </span>
                        <span class="px-2 py-0.5 rounded-md bg-slate-100 text-slate-600 font-semibold border border-slate-200">
                            Đuôi: <b class="text-slate-900">${v.ending}</b>
                        </span>
                    </div>

                    <p class="text-xs text-slate-500 mt-2 italic bg-slate-50 p-2.5 rounded-xl border border-slate-100">
                        💡 ${v.note}
                    </p>
                </div>

                <!-- Bảng chia 6 ngôi Hiện tại (Präsens) -->
                <div>
                    <div class="flex items-center justify-between mb-1.5 px-1">
                        <span class="text-[11px] font-bold text-slate-500 uppercase tracking-wider">Thì Hiện Tại (Präsens)</span>
                        <span class="text-[10px] text-indigo-600 font-semibold">🔊 Bấm ô để nghe</span>
                    </div>
                    <div class="grid grid-cols-2 gap-2 bg-slate-50/70 p-3 rounded-2xl border border-slate-200/80 text-xs">
                        <div onclick="speakGerman('${cleanSpeak('ich', v.forms.ich)}')" class="cursor-pointer p-2 rounded-xl bg-white border border-slate-200/80 hover:border-indigo-400 hover:shadow-xs transition flex items-center justify-between group">
                            <span class="text-slate-500 font-medium">ich:</span>
                            <div class="flex items-center gap-1">
                                ${formatConjugatedForm(v, 'ich', v.forms.ich)}
                                <span class="opacity-0 group-hover:opacity-100 transition text-[10px] text-indigo-600">🔊</span>
                            </div>
                        </div>
                        <div onclick="speakGerman('${cleanSpeak('wir', v.forms.wir)}')" class="cursor-pointer p-2 rounded-xl bg-white border border-slate-200/80 hover:border-indigo-400 hover:shadow-xs transition flex items-center justify-between group">
                            <span class="text-slate-500 font-medium">wir:</span>
                            <div class="flex items-center gap-1">
                                ${formatConjugatedForm(v, 'wir', v.forms.wir)}
                                <span class="opacity-0 group-hover:opacity-100 transition text-[10px] text-indigo-600">🔊</span>
                            </div>
                        </div>

                        <div onclick="speakGerman('${cleanSpeak('du', v.forms.du)}')" class="cursor-pointer p-2 rounded-xl bg-white border border-slate-200/80 hover:border-indigo-400 hover:shadow-xs transition flex items-center justify-between group">
                            <span class="text-slate-500 font-medium">du:</span>
                            <div class="flex items-center gap-1">
                                ${formatConjugatedForm(v, 'du', v.forms.du)}
                                <span class="opacity-0 group-hover:opacity-100 transition text-[10px] text-indigo-600">🔊</span>
                            </div>
                        </div>
                        <div onclick="speakGerman('${cleanSpeak('ihr', v.forms.ihr)}')" class="cursor-pointer p-2 rounded-xl bg-white border border-slate-200/80 hover:border-indigo-400 hover:shadow-xs transition flex items-center justify-between group">
                            <span class="text-slate-500 font-medium">ihr:</span>
                            <div class="flex items-center gap-1">
                                ${formatConjugatedForm(v, 'ihr', v.forms.ihr)}
                                <span class="opacity-0 group-hover:opacity-100 transition text-[10px] text-indigo-600">🔊</span>
                            </div>
                        </div>

                        <div onclick="speakGerman('${cleanSpeak('er', v.forms.er_sie_es)}')" class="cursor-pointer p-2 rounded-xl bg-white border border-slate-200/80 hover:border-indigo-400 hover:shadow-xs transition flex items-center justify-between group">
                            <span class="text-slate-500 font-medium">er/sie/es:</span>
                            <div class="flex items-center gap-1">
                                ${formatConjugatedForm(v, 'er_sie_es', v.forms.er_sie_es)}
                                <span class="opacity-0 group-hover:opacity-100 transition text-[10px] text-indigo-600">🔊</span>
                            </div>
                        </div>
                        <div onclick="speakGerman('${cleanSpeak('sie', v.forms.sie_Sie)}')" class="cursor-pointer p-2 rounded-xl bg-white border border-slate-200/80 hover:border-indigo-400 hover:shadow-xs transition flex items-center justify-between group">
                            <span class="text-slate-500 font-medium">sie/Sie:</span>
                            <div class="flex items-center gap-1">
                                ${formatConjugatedForm(v, 'sie_Sie', v.forms.sie_Sie)}
                                <span class="opacity-0 group-hover:opacity-100 transition text-[10px] text-indigo-600">🔊</span>
                            </div>
                        </div>
                    </div>
                </div>

                ${v.praeteritum ? `
                <!-- Bảng chia 6 ngôi Quá khứ đơn (Präteritum) -->
                <div>
                    <div class="flex items-center justify-between mb-1.5 px-1">
                        <span class="text-[11px] font-bold text-amber-700 uppercase tracking-wider">Thì Quá Khứ Đơn (Präteritum)</span>
                        <button onclick="speakAllPraeteritumForms('${v.infinitiv}')" class="text-[10px] text-amber-800 hover:text-amber-950 font-bold hover:underline cursor-pointer">
                            🔊 Đọc 6 ngôi Präteritum
                        </button>
                    </div>
                    <div class="grid grid-cols-2 gap-2 bg-amber-50/60 p-3 rounded-2xl border border-amber-200 text-xs">
                        <div onclick="speakGerman('ich ${v.praeteritum.ich}')" class="cursor-pointer p-2 rounded-xl bg-white border border-amber-200/80 hover:border-amber-400 hover:shadow-xs transition flex items-center justify-between group">
                            <span class="text-slate-500 font-medium">ich:</span>
                            <div class="flex items-center gap-1">
                                <span class="font-black text-amber-900">${v.praeteritum.ich}</span>
                                <span class="opacity-0 group-hover:opacity-100 transition text-[10px] text-amber-600">🔊</span>
                            </div>
                        </div>
                        <div onclick="speakGerman('wir ${v.praeteritum.wir}')" class="cursor-pointer p-2 rounded-xl bg-white border border-amber-200/80 hover:border-amber-400 hover:shadow-xs transition flex items-center justify-between group">
                            <span class="text-slate-500 font-medium">wir:</span>
                            <div class="flex items-center gap-1">
                                <span class="font-black text-amber-900">${v.praeteritum.wir}</span>
                                <span class="opacity-0 group-hover:opacity-100 transition text-[10px] text-amber-600">🔊</span>
                            </div>
                        </div>

                        <div onclick="speakGerman('du ${v.praeteritum.du}')" class="cursor-pointer p-2 rounded-xl bg-white border border-amber-200/80 hover:border-amber-400 hover:shadow-xs transition flex items-center justify-between group">
                            <span class="text-slate-500 font-medium">du:</span>
                            <div class="flex items-center gap-1">
                                <span class="font-black text-amber-900">${v.praeteritum.du}</span>
                                <span class="opacity-0 group-hover:opacity-100 transition text-[10px] text-amber-600">🔊</span>
                            </div>
                        </div>
                        <div onclick="speakGerman('ihr ${v.praeteritum.ihr}')" class="cursor-pointer p-2 rounded-xl bg-white border border-amber-200/80 hover:border-amber-400 hover:shadow-xs transition flex items-center justify-between group">
                            <span class="text-slate-500 font-medium">ihr:</span>
                            <div class="flex items-center gap-1">
                                <span class="font-black text-amber-900">${v.praeteritum.ihr}</span>
                                <span class="opacity-0 group-hover:opacity-100 transition text-[10px] text-amber-600">🔊</span>
                            </div>
                        </div>

                        <div onclick="speakGerman('er ${v.praeteritum.er_sie_es}')" class="cursor-pointer p-2 rounded-xl bg-white border border-amber-200/80 hover:border-amber-400 hover:shadow-xs transition flex items-center justify-between group">
                            <span class="text-slate-500 font-medium">er/sie/es:</span>
                            <div class="flex items-center gap-1">
                                <span class="font-black text-amber-900">${v.praeteritum.er_sie_es}</span>
                                <span class="opacity-0 group-hover:opacity-100 transition text-[10px] text-amber-600">🔊</span>
                            </div>
                        </div>
                        <div onclick="speakGerman('sie ${v.praeteritum.sie_Sie}')" class="cursor-pointer p-2 rounded-xl bg-white border border-amber-200/80 hover:border-amber-400 hover:shadow-xs transition flex items-center justify-between group">
                            <span class="text-slate-500 font-medium">sie/Sie:</span>
                            <div class="flex items-center gap-1">
                                <span class="font-black text-amber-900">${v.praeteritum.sie_Sie}</span>
                                <span class="opacity-0 group-hover:opacity-100 transition text-[10px] text-amber-600">🔊</span>
                            </div>
                        </div>
                    </div>
                </div>
                ` : ''}

                <!-- Ví dụ thực tế & Nút đọc toàn bộ bảng -->
                <div class="pt-2 border-t border-slate-100 space-y-2.5">
                    <div class="flex items-center justify-between gap-2 text-xs">
                        <span class="text-slate-600 italic truncate" title="${v.example}">"${v.example}"</span>
                        <button onclick="speakGerman('${safeExample}')" class="shrink-0 px-2 py-1 rounded-lg bg-indigo-50 hover:bg-indigo-100 text-indigo-700 font-bold transition cursor-pointer" title="Nghe câu ví dụ">
                            🔊 Ví dụ
                        </button>
                    </div>

                    <button onclick="speakAllForms('${v.infinitiv}')" class="w-full py-2 rounded-xl bg-slate-100 hover:bg-indigo-600 hover:text-white text-slate-700 text-xs font-bold transition flex items-center justify-center gap-1.5 shadow-2xs cursor-pointer">
                        🔊 Đọc toàn bộ bảng chia (6 ngôi)
                    </button>
                </div>
            </div>
        `;
    }).join('');
}

/**
 * Render giao diện Tra cứu & Chia động từ (Verb-Konjugator)
 */
function renderVerbKonjugator(containerId) {
    const container = document.getElementById(containerId);
    if (!container) return;

    if (!document.getElementById('verb-cards-grid')) {
        container.innerHTML = `
            <!-- Hero Banner của Tab Tra cứu động từ -->
            <div class="rounded-3xl bg-gradient-to-r from-slate-900 via-indigo-950 to-slate-900 text-white p-6 sm:p-8 shadow-xl border border-slate-800">
                <div class="flex flex-wrap items-center justify-between gap-4">
                    <div class="space-y-2 max-w-3xl">
                        <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-indigo-500/20 border border-indigo-400/30 text-indigo-300 text-xs font-bold">
                            📖 DeutschMeister Verb-Konjugator • Bảng Tra Cứu Chia Động Từ A1 - A2
                        </div>
                        <h2 class="text-2xl sm:text-3xl font-black tracking-tight text-white">
                            Tra Cứu & Luyện Phát Âm Chia Động Từ
                        </h2>
                        <p class="text-xs sm:text-sm text-slate-300 leading-relaxed">
                            Hệ thống tự động phân tách <b>Gốc động từ (Verbstamm)</b>, tô màu <b>Đuôi chia (-e, -st, -t, -en)</b>, cảnh báo biến âm (e → i/ie, a → ä) và hỗ trợ giọng đọc bản xứ <b>de-DE</b> cho từng ngôi nhân xưng.
                        </p>
                    </div>

                    <div class="shrink-0 text-right hidden sm:block">
                        <span class="px-4 py-2 rounded-2xl bg-white/10 border border-white/20 text-amber-400 font-extrabold text-sm flex items-center gap-2">
                            ⚡ ${GERMAN_VERBS_DB.length} Động từ cốt lõi
                        </span>
                    </div>
                </div>

                <!-- Thanh tìm kiếm thông minh (Giữ nguyên DOM để tránh nhảy chữ khi gõ bàn phím) -->
                <div class="mt-6 flex flex-wrap gap-3">
                    <div class="relative flex-1 min-w-[260px]">
                        <span class="absolute inset-y-0 left-0 pl-3.5 flex items-center pointer-events-none text-slate-400">
                            🔍
                        </span>
                        <input id="verb-search-input" value="${currentVerbSearchQuery}" oninput="onVerbSearchChange(this.value)" type="text" placeholder="Gõ động từ tiếng Đức (machen, sein, nehmen...) hoặc nghĩa tiếng Việt (làm, uống, muốn, thuê...)" class="w-full pl-10 pr-4 py-3 rounded-2xl bg-white/10 border border-white/20 text-white placeholder:text-slate-400 text-sm focus:outline-none focus:bg-white/20 focus:border-amber-400 transition" autocomplete="off" spellcheck="false">
                    </div>
                    <div id="verb-clear-btn-wrap"></div>
                </div>
            </div>

            <!-- Bộ lọc phân loại theo nhóm -->
            <div class="flex items-center gap-2 overflow-x-auto pb-1">
                <span class="text-xs font-bold text-slate-500 whitespace-nowrap">Bộ lọc:</span>
                <div id="verb-filter-pills" class="flex items-center gap-2 overflow-x-auto"></div>
            </div>

            <!-- Lưới thẻ động từ -->
            <div id="verb-cards-grid" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5"></div>
        `;
    }

    updateVerbKonjugatorUI();
}

function setVerbFilterGroup(groupId) {
    currentVerbFilterGroup = groupId;
    updateVerbKonjugatorUI();
}

function onVerbSearchChange(val) {
    currentVerbSearchQuery = val;
    updateVerbKonjugatorUI();
}

function clearVerbSearch() {
    currentVerbSearchQuery = "";
    currentVerbFilterGroup = "all";
    const input = document.getElementById('verb-search-input');
    if (input) {
        input.value = "";
        input.focus();
    }
    updateVerbKonjugatorUI();
}

if (typeof window !== 'undefined') {
    window.GERMAN_VERBS_DB = GERMAN_VERBS_DB;
    window.renderVerbKonjugator = renderVerbKonjugator;
    window.updateVerbKonjugatorUI = updateVerbKonjugatorUI;
    window.setVerbFilterGroup = setVerbFilterGroup;
    window.onVerbSearchChange = onVerbSearchChange;
    window.clearVerbSearch = clearVerbSearch;
    window.speakAllForms = speakAllForms;
    window.speakAllPraeteritumForms = speakAllPraeteritumForms;
}

// =============================================================================
// BỔ SUNG 15 ĐỘNG TỪ BÀI 12 (KÖRPER, GESUNDHEIT & IMPERATIV)
// =============================================================================
if (typeof GERMAN_VERBS_DB !== 'undefined') {
    GERMAN_VERBS_DB.push(
        {
            infinitiv: "wehtun",
            meaning: "làm đau, đau (+ Dativ)",
            group: "Động từ tách (Trennbare Verben)",
            stem: "tu- weh",
            ending: "-n",
            forms: { ich: "tue weh", du: "tust weh", er_sie_es: "tut weh", wir: "tun weh", ihr: "tut weh", sie_Sie: "tun weh" },
            imperativ: { du: "tu weh", ihr: "tut weh", Sie: "tun Sie weh" },
            note: "Động từ tách weh- đi kèm tân ngữ Dativ chỉ người đau: Mein Rücken tut mir weh.",
            example: "Mein Rücken tut mir sehr weh."
        },
        {
            infinitiv: "fehlen",
            meaning: "thiếu, có vấn đề (+ Dativ)",
            group: "Quy tắc (Regelmäßig)",
            stem: "fehl-",
            ending: "-en",
            forms: { ich: "fehle", du: "fehlst", er_sie_es: "fehlt", wir: "fehlen", ihr: "fehlt", sie_Sie: "fehlen" },
            imperativ: { du: "fehle", ihr: "fehlt", Sie: "fehlen Sie" },
            note: "Hỏi thăm bệnh nhân tại phòng mạch: Was fehlt Ihnen denn? (Ngài bị làm sao vậy?)",
            example: "Was fehlt Ihnen denn?"
        },
        {
            infinitiv: "husten",
            meaning: "ho",
            group: "Gốc -t, -d (mieten, arbeiten)",
            stem: "hust-",
            ending: "-en",
            forms: { ich: "huste", du: "hustest", er_sie_es: "hustet", wir: "husten", ihr: "hustet", sie_Sie: "husten" },
            imperativ: { du: "huste", ihr: "hustet", Sie: "husten Sie" },
            note: "Gốc kết thúc bằng -t nên ngôi du, er/sie/es và ihr thêm -e-.",
            example: "Der Patient hustet stark."
        },
        {
            infinitiv: "rauchen",
            meaning: "hút thuốc",
            group: "Quy tắc (Regelmäßig)",
            stem: "rauch-",
            ending: "-en",
            forms: { ich: "rauche", du: "rauchst", er_sie_es: "raucht", wir: "rauchen", ihr: "raucht", sie_Sie: "rauchen" },
            imperativ: { du: "rauch", ihr: "raucht", Sie: "rauchen Sie" },
            note: "Thường đi với modalverb dürfen ở dạng cấm đoán: Hier darf man nicht rauchen.",
            example: "Er raucht jeden Tag fünf Zigaretten."
        },
        {
            infinitiv: "ausruhen",
            meaning: "nghỉ ngơi (sich ausruhen)",
            group: "Động từ tách (Trennbare Verben)",
            stem: "ruh- aus",
            ending: "-en",
            forms: { ich: "ruhe mich aus", du: "ruhst dich aus", er_sie_es: "ruht sich aus", wir: "ruhen uns aus", ihr: "ruht euch aus", sie_Sie: "ruhen sich aus" },
            imperativ: { du: "ruh dich aus", ihr: "ruht euch aus", Sie: "ruhen Sie sich aus" },
            note: "Động từ phản thân và tách: sich ausruhen. Imperativ ngôi du: Ruh dich aus!",
            example: "Sie müssen sich viel ausruhen."
        },
        {
            infinitiv: "einreiben",
            meaning: "thoa, xoa bóp (thuốc)",
            group: "Động từ tách (Trennbare Verben)",
            stem: "reib- ein",
            ending: "-en",
            forms: { ich: "reibe ein", du: "reibst ein", er_sie_es: "reibt ein", wir: "reiben ein", ihr: "reibt ein", sie_Sie: "reiben ein" },
            imperativ: { du: "reib ein", ihr: "reibt ein", Sie: "reiben Sie ein" },
            note: "Tiền tố ein- tách đứng cuối câu.",
            example: "Reiben Sie den Fuß mit Salbe ein."
        },
        {
            infinitiv: "zunehmen",
            meaning: "tăng cân",
            group: "Biến âm gốc (nehmen, lesen)",
            stem: "nehm- zu",
            ending: "-en",
            forms: { ich: "nehme zu", du: "nimmst zu", er_sie_es: "nimmt zu", wir: "nehmen zu", ihr: "nehmt zu", sie_Sie: "nehmen zu" },
            imperativ: { du: "nimm zu", ihr: "nehmt zu", Sie: "nehmen Sie zu" },
            note: "Biến âm e->i ở ngôi du/er/sie/es và giữ biến âm ở Imperativ du: Nimm zu!",
            example: "Er hat im Urlaub viel zugenommen."
        },
        {
            infinitiv: "abnehmen",
            meaning: "giảm cân",
            group: "Biến âm gốc (nehmen, lesen)",
            stem: "nehm- ab",
            ending: "-en",
            forms: { ich: "nehme ab", du: "nimmst ab", er_sie_es: "nimmt ab", wir: "nehmen ab", ihr: "nehmt ab", sie_Sie: "nehmen ab" },
            imperativ: { du: "nimm ab", ihr: "nehmt ab", Sie: "nehmen Sie ab" },
            note: "Biến âm e->i và tiền tố ab- tách đứng cuối câu. Imperativ ngôi du: Nimm ab!",
            example: "Sie möchte fünf Kilo abnehmen."
        },
        {
            infinitiv: "verschreiben",
            meaning: "kê đơn thuốc (+ Dat + Akk)",
            group: "Quy tắc (Regelmäßig)",
            stem: "verschreib-",
            ending: "-en",
            forms: { ich: "verschreibe", du: "verschreibst", er_sie_es: "verschreibt", wir: "verschreiben", ihr: "verschreibt", sie_Sie: "verschreiben" },
            imperativ: { du: "verschreib", ihr: "verschreibt", Sie: "verschreiben Sie" },
            note: "Đi kèm cả Dativ (người nhận) và Akkusativ (thuốc): Der Arzt verschreibt mir ein Medikament.",
            example: "Der Arzt verschreibt mir ein Medikament."
        },
        {
            infinitiv: "krankschreiben",
            meaning: "viết giấy nghỉ ốm (+ Akk)",
            group: "Động từ tách (Trennbare Verben)",
            stem: "schreib- krank",
            ending: "-en",
            forms: { ich: "schreibe krank", du: "schreibst krank", er_sie_es: "schreibt krank", wir: "schreiben krank", ihr: "schreibt krank", sie_Sie: "schreiben krank" },
            imperativ: { du: "schreib krank", ihr: "schreibt krank", Sie: "schreiben Sie krank" },
            note: "Tiền tố krank- tách ra cuối câu: Die Ärztin schreibt mich für drei Tage krank.",
            example: "Die Ärztin schreibt mich für drei Tage krank."
        },
        {
            infinitiv: "klopfen",
            meaning: "đập, gõ (tim đập)",
            group: "Quy tắc (Regelmäßig)",
            stem: "klopf-",
            ending: "-en",
            forms: { ich: "klopfe", du: "klopfst", er_sie_es: "klopft", wir: "klopfen", ihr: "klopft", sie_Sie: "klopfen" },
            imperativ: { du: "klopf", ihr: "klopft", Sie: "klopfen Sie" },
            note: "Mein Herz klopft laut (Tim tôi đập thình thịch).",
            example: "Mein Herz klopft sehr laut."
        },
        {
            infinitiv: "atmen",
            meaning: "hít thở",
            group: "Gốc -t, -d (mieten, arbeiten)",
            stem: "atm-",
            ending: "-en",
            forms: { ich: "atme", du: "atmest", er_sie_es: "atmet", wir: "atmen", ihr: "atmet", sie_Sie: "atmen" },
            imperativ: { du: "atme", ihr: "atmet", Sie: "atmen Sie" },
            note: "Gốc kết thúc bằng -m sau phụ âm t nên thêm -e-: du atmest, er atmet. Imperativ du: Atme!",
            example: "Atmen Sie bitte tief ein und aus!"
        },
        {
            infinitiv: "lieben",
            meaning: "yêu (+ Akkusativ)",
            group: "Quy tắc (Regelmäßig)",
            stem: "lieb-",
            ending: "-en",
            forms: { ich: "liebe", du: "liebst", er_sie_es: "liebt", wir: "lieben", ihr: "liebt", sie_Sie: "lieben" },
            imperativ: { du: "liebe", ihr: "liebt", Sie: "lieben Sie" },
            note: "Luôn đòi hỏi tân ngữ Akkusativ trực tiếp: Ich liebe dich / ihn / sie.",
            example: "Ich liebe dich."
        },
        {
            infinitiv: "ansehen",
            meaning: "nhìn, ngắm (+ Akkusativ)",
            group: "Biến âm gốc (nehmen, lesen)",
            stem: "seh- an",
            ending: "-en",
            forms: { ich: "sehe an", du: "siehst an", er_sie_es: "sieht an", wir: "sehen an", ihr: "seht an", sie_Sie: "sehen an" },
            imperativ: { du: "sieh an", ihr: "seht an", Sie: "sehen Sie an" },
            note: "Biến âm e->ie ở ngôi du, er/sie/es và Imperativ ngôi du: Sieh an!",
            example: "Sieh mich bitte an!"
        },
        {
            infinitiv: "baden",
            meaning: "tắm",
            group: "Gốc -t, -d (mieten, arbeiten)",
            stem: "bad-",
            ending: "-en",
            forms: { ich: "bade", du: "badest", er_sie_es: "badet", wir: "baden", ihr: "badet", sie_Sie: "baden" },
            imperativ: { du: "bade", ihr: "badet", Sie: "baden Sie" },
            note: "Gốc kết thúc bằng -d nên thêm -e- ở các ngôi du, er/sie/es, ihr. Imperativ du: Bade!",
            example: "Ich bade jeden Abend warm."
        },
        {
            infinitiv: "aufräumen",
            meaning: "dọn dẹp (động từ tách)",
            group: "Động từ tách (Trennbare Verben)",
            stem: "räum- auf",
            ending: "-en",
            forms: { ich: "räume auf", du: "räumst auf", er_sie_es: "räumt auf", wir: "räumen auf", ihr: "räumt auf", sie_Sie: "räumen auf" },
            imperativ: { du: "räum auf", ihr: "räumt auf", Sie: "räumen Sie auf" },
            note: "Tiền tố auf- tách ra đứng ở cuối câu. Imperativ ihr: Räumt auf!",
            example: "Räumt eure Zimmer auf!"
        },
        {
            infinitiv: "vermissen",
            meaning: "nhớ, thiếu vắng (+ Akkusativ)",
            group: "Quy tắc (Regelmäßig)",
            stem: "vermiss-",
            ending: "-en",
            forms: { ich: "vermisse", du: "vermisst", er_sie_es: "vermisst", wir: "vermissen", ihr: "vermisst", sie_Sie: "vermissen" },
            imperativ: { du: "vermiss", ihr: "vermisst", Sie: "vermissen Sie" },
            note: "Đi kèm tân ngữ trực tiếp Akkusativ: Ich vermisse dich.",
            example: "Ich vermisse dich jeden Tag."
        }
    );
}

// =============================================================================
// BỔ SUNG ĐỘNG TỪ BÀI 13 (A1)
// =============================================================================
if (typeof GERMAN_VERBS_DB !== 'undefined') {
    GERMAN_VERBS_DB.push(
        {
            infinitiv: "grillen",
            meaning: "nướng BBQ",
            group: "Quy tắc (Regelmäßig)",
            stem: "grill-",
            ending: "-en",
            forms: { ich: "grille", du: "grillst", er_sie_es: "grillt", wir: "grillen", ihr: "grillt", sie_Sie: "grillen" },
            imperativ: { du: "grill", ihr: "grillt", Sie: "grillen Sie" },
            note: "Động từ có quy tắc, chia đều các ngôi.",
            example: "Mein Vater grillt am Sonntag das Fleisch und das Gemüse."
        }
    );
}

// =============================================================================
// BỔ SUNG 6 ĐỘNG TỪ TÁCH MỚI BÀI 14 (14 động từ khác đã có từ Bài 1->13)
// =============================================================================
if (typeof GERMAN_VERBS_DB !== 'undefined') {
    GERMAN_VERBS_DB.push(
        {
            infinitiv: "mitbringen",
            meaning: "mang theo",
            group: "Động từ tách (Trennbare Verben) • Ôn tập A1 (Bài 14)",
            stem: "mit-bring-",
            ending: "-en",
            forms: { ich: "bringe ... mit", du: "bringst ... mit", er_sie_es: "bringt ... mit", wir: "bringen ... mit", ihr: "bringt ... mit", sie_Sie: "bringen ... mit" },
            imperativ: { du: "bring mit", ihr: "bringt mit", Sie: "bringen Sie mit" },
            perfekt: "hat mitgebracht",
            note: "Động từ tách (mit + bringen). Tiền tố mit- đứng cuối câu ở hiện tại; Perfekt: hat mitgebracht.",
            example: "Bringst du einen Kuchen mit?"
        },
        {
            infinitiv: "anfangen",
            meaning: "bắt đầu",
            group: "Động từ tách (Trennbare Verben) • Biến âm (a → ä) • Ôn tập A1 (Bài 14)",
            stem: "an-fang- / an-fäng-",
            ending: "-en",
            forms: { ich: "fange ... an", du: "fängst ... an", er_sie_es: "fängt ... an", wir: "fangen ... an", ihr: "fangt ... an", sie_Sie: "fangen ... an" },
            imperativ: { du: "fang an", ihr: "fangt an", Sie: "fangen Sie an" },
            perfekt: "hat angefangen",
            note: "Động từ tách + bất quy tắc (a → ä ở ngôi du và er/sie/es; ngôi ihr không biến âm). Tiền tố an- ở cuối câu.",
            example: "Der Film fängt um acht Uhr an."
        },
        {
            infinitiv: "aufhören",
            meaning: "dừng, kết thúc",
            group: "Động từ tách (Trennbare Verben) • Ôn tập A1 (Bài 14)",
            stem: "auf-hör-",
            ending: "-en",
            forms: { ich: "höre ... auf", du: "hörst ... auf", er_sie_es: "hört ... auf", wir: "hören ... auf", ihr: "hört ... auf", sie_Sie: "hören ... auf" },
            imperativ: { du: "hör auf", ihr: "hört auf", Sie: "hören Sie auf" },
            perfekt: "hat aufgehört",
            note: "Động từ tách (auf + hören). Tiền tố auf- luôn bị đẩy xuống cuối câu chính.",
            example: "Das Konzert hört um elf Uhr auf."
        },
        {
            infinitiv: "einladen",
            meaning: "mời",
            group: "Động từ tách (Trennbare Verben) • Biến âm (a → ä) • Ôn tập A1 (Bài 14)",
            stem: "ein-lad- / ein-läd-",
            ending: "-en",
            forms: { ich: "lade ... ein", du: "lädst ... ein", er_sie_es: "lädt ... ein", wir: "laden ... ein", ihr: "ladet ... ein", sie_Sie: "laden ... ein" },
            imperativ: { du: "lad ein", ihr: "ladet ein", Sie: "laden Sie ein" },
            perfekt: "hat eingeladen",
            note: "Động từ tách + bất quy tắc (du lädst ... ein, er lädt ... ein; ngôi ihr ladet ... ein không biến âm).",
            example: "Wir laden unsere Freunde zur Party ein."
        },
        {
            infinitiv: "vorlesen",
            meaning: "đọc to cho ai nghe",
            group: "Động từ tách (Trennbare Verben) • Biến âm (e → ie) • Ôn tập A1 (Bài 14)",
            stem: "vor-les- / vor-lies-",
            ending: "-en",
            forms: { ich: "lese ... vor", du: "liest ... vor", er_sie_es: "liest ... vor", wir: "lesen ... vor", ihr: "lest ... vor", sie_Sie: "lesen ... vor" },
            imperativ: { du: "lies vor", ihr: "lest vor", Sie: "lesen Sie vor" },
            perfekt: "hat vorgelesen",
            note: "Động từ tách + biến âm e → ie ở du và er/sie/es (du/er liest ... vor); ngôi ihr lest ... vor không biến âm.",
            example: "Die Mutter liest ein Buch vor."
        },
        {
            infinitiv: "zurückkommen",
            meaning: "quay lại",
            group: "Động từ tách (Trennbare Verben) • Ôn tập A1 (Bài 14)",
            stem: "zurück-komm-",
            ending: "-en",
            forms: { ich: "komme ... zurück", du: "kommst ... zurück", er_sie_es: "kommt ... zurück", wir: "kommen ... zurück", ihr: "kommt ... zurück", sie_Sie: "kommen ... zurück" },
            imperativ: { du: "komm zurück", ihr: "kommt zurück", Sie: "kommen Sie zurück" },
            perfekt: "ist zurückgekommen",
            note: "Động từ tách chỉ sự di chuyển (zurück + kommen), dùng trợ động từ sein ở Perfekt (ist zurückgekommen).",
            example: "Mein Chef kommt um fünf Uhr zurück."
        }
    );
}

// =============================================================================
// BỔ SUNG ĐỘNG TỪ MỚI BÀI 13 (§2+3 - ÔN TẬP A1) - CHỈ THÊM, KHÔNG SỬA CŨ
// =============================================================================
if (typeof GERMAN_VERBS_DB !== 'undefined') {
    GERMAN_VERBS_DB.push(
        {
            infinitiv: "duzen",
            meaning: "xưng „du“",
            group: "Gốc -s, -ß, -z (heißen, tanzen)",
            stem: "duz-",
            ending: "-en",
            forms: { ich: "duze", du: "duzt", er_sie_es: "duzt", wir: "duzen", ihr: "duzt", sie_Sie: "duzen" },
            perfekt: "hat geduzt",
            note: "Gốc kết thúc bằng -z nên ngôi du chỉ thêm -t (du duzt). Dùng khi xưng hô thân mật với bạn bè, người thân, bạn cùng lớp.",
            example: "Wir duzen unsere Lehrerin.",
            example_vi: "Chúng tôi xưng „du“ với cô giáo."
        },
        {
            infinitiv: "siezen",
            meaning: "xưng „Sie“",
            group: "Gốc -s, -ß, -z (heißen, tanzen)",
            stem: "siez-",
            ending: "-en",
            forms: { ich: "sieze", du: "siezt", er_sie_es: "siezt", wir: "siezen", ihr: "siezt", sie_Sie: "siezen" },
            perfekt: "hat gesiezt",
            note: "Gốc kết thúc bằng -z nên ngôi du chỉ thêm -t (du siezt). Dùng khi xưng hô lịch sự với người lạ, cấp trên, người lớn tuổi.",
            example: "Der Chef siezt seine Kunden.",
            example_vi: "Ông chủ xưng „Sie“ với khách hàng."
        },
        {
            infinitiv: "übersetzen",
            meaning: "dịch",
            group: "Gốc -s, -ß, -z (heißen, tanzen)",
            stem: "übersetz-",
            ending: "-en",
            forms: { ich: "übersetze", du: "übersetzt", er_sie_es: "übersetzt", wir: "übersetzen", ihr: "übersetzt", sie_Sie: "übersetzen" },
            perfekt: "hat übersetzt",
            note: "Gốc kết thúc bằng -z nên ngôi du chỉ thêm -t (du übersetzt). Động từ không tách khi mang nghĩa 'dịch ngôn ngữ'.",
            example: "Sie übersetzt den Brief.",
            example_vi: "Cô ấy dịch bức thư."
        }
    );
}

// =============================================================================
// BỔ SUNG ĐỘNG TỪ MỚI BÀI 15 (§6+7 - ÔN TẬP A1) - CHỈ THÊM, KHÔNG SỬA CŨ
// (12 động từ khác: können, müssen, sprechen, kochen, arbeiten, kosten,
//  brauchen, essen, hängen, stehen, liegen, kaufen đã có ở bài trước -> bỏ qua)
// =============================================================================
if (typeof GERMAN_VERBS_DB !== 'undefined') {
    GERMAN_VERBS_DB.push(
        {
            infinitiv: "funktionieren",
            meaning: "hoạt động, chạy tốt",
            group: "Quy tắc (Regelmäßig) • Ôn tập A1 (Bài 15)",
            stem: "funktionier-",
            ending: "-en",
            forms: { ich: "funktioniere", du: "funktionierst", er_sie_es: "funktioniert", wir: "funktionieren", ihr: "funktioniert", sie_Sie: "funktionieren" },
            perfekt: "hat funktioniert",
            note: "Động từ có quy tắc, đuôi -ieren nên ở Perfekt không thêm ge- (hat funktioniert).",
            example: "Mein Handy funktioniert nicht.",
            example_vi: "Điện thoại của tôi không hoạt động."
        },
        {
            infinitiv: "feiern",
            meaning: "ăn mừng, tổ chức (tiệc)",
            group: "Quy tắc (Regelmäßig) • Ôn tập A1 (Bài 15)",
            stem: "feier-",
            ending: "-n",
            forms: { ich: "feiere", du: "feierst", er_sie_es: "feiert", wir: "feiern", ihr: "feiert", sie_Sie: "feiern" },
            perfekt: "hat gefeiert",
            note: "Động từ đuôi -ern; ngôi ich có thể dùng feiere hoặc feire, wir/sie/Sie chỉ thêm -n: feiern.",
            example: "Wir feiern am fünften Mai Geburtstag.",
            example_vi: "Chúng tôi mừng sinh nhật vào ngày 5 tháng 5."
        }
    );
}


// =============================================================================
// BỔ SUNG ĐỘNG TỪ MỚI BÀI 16 (§8+9 - ÔN TẬP A1) - CHỈ THÊM, KHÔNG SỬA CŨ
// (19 động từ khác: wollen, müssen, können, machen, arbeiten, lernen, hören,
//  fotografieren, studieren, wiederholen, fahren, laufen, kommen, essen, finden,
//  sprechen, lesen, schlafen, geben đã có ở bài trước -> bỏ qua)
// =============================================================================
if (typeof GERMAN_VERBS_DB !== 'undefined') {
    GERMAN_VERBS_DB.push(
        {
            infinitiv: "gehen",
            meaning: "đi (bộ)",
            group: "BQT (sein) • Ôn tập A1 (Bài 16)",
            stem: "geh-",
            ending: "-en",
            forms: { ich: "gehe", du: "gehst", er_sie_es: "geht", wir: "gehen", ihr: "geht", sie_Sie: "gehen" },
            perfekt: "ist gegangen",
            note: "Động từ chỉ sự di chuyển nên Perfekt dùng trợ động từ sein + Partizip II bất quy tắc gegangen.",
            example: "Ich bin gestern ins Kino gegangen.",
            example_vi: "Hôm qua tôi đã đi xem phim."
        }
    );
}
// =============================================================================
// BỔ SUNG ĐỘNG TỪ MỚI BÀI 17 (§10+11 - ÔN TẬP A1) - CHỈ THÊM, KHÔNG SỬA CŨ
// (18 động từ khác: tragen, kaufen, verkaufen, mieten, finden, nehmen, suchen,
//  besuchen, mögen, möchten, sprechen, probieren, anprobieren, vergleichen,
//  empfehlen, brauchen, bestellen, gefallen đã có ở bài trước -> bỏ qua)
// =============================================================================
if (typeof GERMAN_VERBS_DB !== 'undefined') {
    GERMAN_VERBS_DB.push(
        {
            infinitiv: "schauen",
            meaning: "xem, nhìn",
            group: "Quy tắc (Regelmäßig) • Ôn tập A1 (Bài 17)",
            stem: "schau-",
            ending: "-en",
            forms: { ich: "schaue", du: "schaust", er_sie_es: "schaut", wir: "schauen", ihr: "schaut", sie_Sie: "schauen" },
            perfekt: "hat geschaut",
            note: "Động từ có quy tắc, đi với tân ngữ Akkusativ khi mang nghĩa xem phim/chương trình (einen Film schauen).",
            example: "Welchen Film schaust du gern?",
            example_vi: "Bạn thích xem bộ phim nào?"
        },
        {
            infinitiv: "bevorzugen",
            meaning: "ưa chuộng hơn",
            group: "Không tách (be-) • Ôn tập A1 (Bài 17)",
            stem: "bevorzug-",
            ending: "-en",
            forms: { ich: "bevorzuge", du: "bevorzugst", er_sie_es: "bevorzugt", wir: "bevorzugen", ihr: "bevorzugt", sie_Sie: "bevorzugen" },
            perfekt: "hat bevorzugt",
            note: "Tiền tố không tách be- nên Partizip II không thêm ge- (hat bevorzugt); đi với Akkusativ.",
            example: "Mein Vater bevorzugt dunklen Kaffee.",
            example_vi: "Bố tôi ưa chuộng cà phê đậm hơn."
        }
    );
}
// =============================================================================
// BỔ SUNG ĐỘNG TỪ MỚI BÀI 18 (§12 - ÔN TẬP A1) - CHỈ THÊM, KHÔNG SỬA CŨ
// (14 động từ khác: dürfen, müssen, rauchen, fotografieren, aussteigen,
//  einsteigen, geben, fragen, helfen, aufräumen, warten, öffnen, schließen,
//  bleiben đã có ở bài trước -> bỏ qua)
// =============================================================================
if (typeof GERMAN_VERBS_DB !== 'undefined') {
    GERMAN_VERBS_DB.push(
        {
            infinitiv: "einnehmen",
            meaning: "uống (thuốc)",
            group: "Tách + BQT (e→i) • Ôn tập A1 (Bài 18)",
            stem: "nehm- ... ein",
            ending: "-en",
            forms: { ich: "nehme ein", du: "nimmst ein", er_sie_es: "nimmt ein", wir: "nehmen ein", ihr: "nehmt ein", sie_Sie: "nehmen ein" },
            perfekt: "hat eingenommen",
            note: "Động từ tách bất quy tắc (e→i ở du/er/sie/es). Imperativ: Nimm ... ein! / Nehmt ... ein! / Nehmen Sie ... ein!",
            example: "Nehmen Sie die Tabletten nach dem Essen ein!",
            example_vi: "Ngài hãy uống thuốc sau bữa ăn nhé!"
        },
        {
            infinitiv: "telefonieren",
            meaning: "gọi điện thoại",
            group: "Quy tắc (-ieren) • Ôn tập A1 (Bài 18)",
            stem: "telefonier-",
            ending: "-en",
            forms: { ich: "telefoniere", du: "telefonierst", er_sie_es: "telefoniert", wir: "telefonieren", ihr: "telefoniert", sie_Sie: "telefonieren" },
            perfekt: "hat telefoniert",
            note: "Động từ đuôi -ieren (Partizip II không có ge-). Imperativ: Telefonier! / Telefoniert! / Telefonieren Sie!",
            example: "Frau Meier, Sie dürfen hier nicht telefonieren.",
            example_vi: "Bà Meier, bà không được phép gọi điện ở đây."
        },
        {
            infinitiv: "parken",
            meaning: "đỗ xe, đậu xe",
            group: "Quy tắc (Regelmäßig) • Ôn tập A1 (Bài 18)",
            stem: "park-",
            ending: "-en",
            forms: { ich: "parke", du: "parkst", er_sie_es: "parkt", wir: "parken", ihr: "parkt", sie_Sie: "parken" },
            perfekt: "hat geparkt",
            note: "Động từ có quy tắc. Imperativ: Park! / Parkt! / Parken Sie!",
            example: "Hier darf man nicht parken.",
            example_vi: "Ở đây người ta không được phép đỗ xe."
        },
        {
            infinitiv: "waschen",
            meaning: "rửa, giặt",
            group: "BQT (a→ä) • Ôn tập A1 (Bài 18)",
            stem: "wasch-",
            ending: "-en",
            forms: { ich: "wasche", du: "wäschst", er_sie_es: "wäscht", wir: "waschen", ihr: "wascht", sie_Sie: "waschen" },
            perfekt: "hat gewaschen",
            note: "Đổi a→ä ở du/er/sie/es, nhưng Imperativ ngôi du BỎ Umlaut: Wasch! / Wascht! / Waschen Sie!",
            example: "Wascht euch die Hände vor dem Essen!",
            example_vi: "Các em hãy rửa tay trước khi ăn!"
        },
        {
            infinitiv: "spazieren gehen",
            meaning: "đi dạo",
            group: "Cụm ĐT (sein) • Ôn tập A1 (Bài 18)",
            stem: "geh- ... spazieren",
            ending: "-en",
            forms: { ich: "gehe spazieren", du: "gehst spazieren", er_sie_es: "geht spazieren", wir: "gehen spazieren", ihr: "geht spazieren", sie_Sie: "gehen spazieren" },
            perfekt: "ist spazieren gegangen",
            note: "Khi chia hoặc lập Imperativ, spazieren đứng ở cuối câu: Geh ... spazieren! / Geht ... spazieren! / Gehen Sie ... spazieren!",
            example: "Geht mit dem Hund spazieren!",
            example_vi: "Các bạn hãy dắt chó đi dạo đi!"
        },
        {
            infinitiv: "vergessen",
            meaning: "quên",
            group: "BQT (e→i, ver-) • Ôn tập A1 (Bài 18)",
            stem: "vergess-",
            ending: "-en",
            forms: { ich: "vergesse", du: "vergisst", er_sie_es: "vergisst", wir: "vergessen", ihr: "vergesst", sie_Sie: "vergessen" },
            perfekt: "hat vergessen",
            note: "Đổi e→i ở du/er/sie/es và giữ nguyên ở Imperativ ngôi du: Vergiss! / Vergesst! / Vergessen Sie!",
            example: "Vergiss deinen Regenschirm nicht!",
            example_vi: "Đừng quên chiếc ô của bạn nhé!"
        }
    );
}
