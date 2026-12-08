/**
 * DeutschMeister - Hệ thống phát âm chuẩn tiếng Đức (TTS Engine)
 * Tối ưu hóa đặc biệt cho Safari / macOS / iOS / Chrome
 * Tự động khóa giọng bản xứ de-DE & bảng ánh xạ từ vựng dễ phát âm nhầm
 */

const GERMAN_ALPHABET_AUDIO_MAP = {
    "A": "/static/audio/alphabet/a.mp3",
    "B": "/static/audio/alphabet/b.mp3",
    "C": "/static/audio/alphabet/c.mp3",
    "D": "/static/audio/alphabet/d.mp3",
    "E": "/static/audio/alphabet/e.mp3",
    "F": "/static/audio/alphabet/f.mp3",
    "G": "/static/audio/alphabet/g.mp3",
    "H": "/static/audio/alphabet/h.mp3",
    "I": "/static/audio/alphabet/i.mp3",
    "J": "/static/audio/alphabet/j.mp3",
    "K": "/static/audio/alphabet/k.mp3",
    "L": "/static/audio/alphabet/l.mp3",
    "M": "/static/audio/alphabet/m.mp3",
    "N": "/static/audio/alphabet/n.mp3",
    "O": "/static/audio/alphabet/o.mp3",
    "P": "/static/audio/alphabet/p.mp3",
    "Q": "/static/audio/alphabet/q.mp3",
    "R": "/static/audio/alphabet/r.mp3",
    "S": "/static/audio/alphabet/s.mp3",
    "T": "/static/audio/alphabet/t.mp3",
    "U": "/static/audio/alphabet/u.mp3",
    "V": "/static/audio/alphabet/v.mp3",
    "W": "/static/audio/alphabet/w.mp3",
    "X": "/static/audio/alphabet/x.mp3",
    "Y": "/static/audio/alphabet/y.mp3",
    "Z": "/static/audio/alphabet/z.mp3",
    "Ä": "/static/audio/alphabet/ae.mp3",
    "Ö": "/static/audio/alphabet/oe.mp3",
    "Ü": "/static/audio/alphabet/ue.mp3",
    "ß": "/static/audio/alphabet/eszett.mp3",
    "Eszett": "/static/audio/alphabet/eszett.mp3"
};

function parseAlphabetAudioSequence(textTrimmed) {
    if (!textTrimmed) return null;
    if (GERMAN_ALPHABET_AUDIO_MAP[textTrimmed]) {
        return [GERMAN_ALPHABET_AUDIO_MAP[textTrimmed]];
    }
    if (textTrimmed.includes(',')) {
        const parts = textTrimmed.split(',').map(p => p.trim()).filter(Boolean);
        if (parts.length > 1 && parts.every(p => Boolean(GERMAN_ALPHABET_AUDIO_MAP[p]))) {
            return parts.map(p => GERMAN_ALPHABET_AUDIO_MAP[p]);
        }
    }
    return null;
}

function playAlphabetAudioSequence(urls, playbackRate = 1.0) {
    if (typeof window === 'undefined' || !Array.isArray(urls) || urls.length === 0) return false;
    stopSpeaking();
    const token = (window._dmAlphabetSeqToken || 0) + 1;
    window._dmAlphabetSeqToken = token;

    let idx = 0;
    const playNext = () => {
        if (window._dmAlphabetSeqToken !== token || idx >= urls.length) return;
        const audio = new Audio(urls[idx]);
        audio.playbackRate = Math.min(1.2, Math.max(0.75, playbackRate || 1.0));
        window._dmCurrentTtsAudio = audio;
        audio.onended = () => {
            if (window._dmAlphabetSeqToken !== token) return;
            idx += 1;
            if (idx < urls.length) {
                window._dmAlphabetSeqTimer = setTimeout(playNext, 160);
            }
        };
        audio.onerror = () => {
            if (window._dmAlphabetSeqToken !== token) return;
            idx += 1;
            if (idx < urls.length) {
                window._dmAlphabetSeqTimer = setTimeout(playNext, 80);
            }
        };
        audio.play().catch(err => console.warn('Alphabet audio playback blocked:', err));
    };
    playNext();
    return true;
}

const GERMAN_PRONUNCIATION_MAP = {
    // Chữ cái đặc biệt ß đọc đúng tên "Eszett" (26 chữ Latinh & Ä, Ö, Ü giữ nguyên ký tự gốc để giọng de-DE phát âm chuẩn thống nhất với bảng chữ cái)
    "ß": "Eszett",
    // Các từ ngắn dễ bị trình duyệt nhận diện nhầm sang tiếng Anh
    "die": "die.",
    "der": "der.",
    "das": "das.",
    "Tschüss": "Tschüüs!",
    "Tschüss!": "Tschüüs!",
    "Hi": "Hi!",
    "das Bier": "das Bier.",
    "das Tier": "das Tier.",
    "das Tor": "das Tor.",
    "das Rad": "das Rad.",
    "das Spiel": "das Spiel.",
    "die Tür": "die Tür.",
    "die Küche": "die Küche.",
    // Từ vựng Bài 1 (P2): Gọi đồ uống, giá tiền & chia động từ
    "Café": "Café",
    "Kakao": "Kakao.",
    "Euro": "Euro.",
    "Cent": "Cent.",
    "möchte": "möchte.",
    "möchten": "möchten.",
    "liest": "liest.",
    "nimmt": "nimmt.",
    "heißt": "heißt.",
    "zahlen": "zahlen.",
    "Kaffee": "Kaffee.",
    "Tee": "Tee.",
    "Milch": "Milch.",
    "Zucker": "Zucker.",
    "getrennt": "getrennt.",
    "zusammen": "zusammen.",
    // Từ vựng Bài 2: Đồ dùng lớp học & Giống der/die/das
    "ein": "ein.",
    "eine": "eine.",
    "kein": "kein.",
    "keine": "keine.",
    "Kuli": "Kuli.",
    "Brille": "Brille.",
    "Wörterbuch": "Wörterbuch.",
    "Handy": "Händy.",
    "Stühle": "Stühle.",
    "Bücher": "Bücher.",
    "Brötchen": "Brötchen.",
    "Mäppchen": "Mäppchen.",
    "buchstabieren": "buchstabieren.",
    "wiederholen": "wiederholen.",
    "verstehen": "verstehen.",
    "anschreiben": "anschreiben.",
    // Từ vựng Bài 3: Địa danh, Phương hướng & Präteritum
    "Österreich": "Österreich.",
    "Griechenland": "Griechenland.",
    "Tschechien": "Tschechien.",
    "Frankreich": "Frankreich.",
    "Großbritannien": "Großbritannien.",
    "Spanien": "Spanien.",
    "Italien": "Italien.",
    "Russland": "Russland.",
    "Polen": "Polen.",
    "Schweiz": "Schweiz.",
    "Türkei": "Türkei.",
    "Slowakei": "Slowakei.",
    "Iran": "Iran.",
    "USA": "USA.",
    "Niederlande": "Niederlande.",
    "Französisch": "Französisch.",
    "Griechisch": "Griechisch.",
    "Italienisch": "Italienisch.",
    "Spanisch": "Spanisch.",
    "Russisch": "Russisch.",
    "Polnisch": "Polnisch.",
    "Tschechisch": "Tschechisch.",
    "Persisch": "Persisch.",
    "Türkisch": "Türkisch.",
    "Sehenswürdigkeiten": "Sehenswürdigkeiten.",
    "Sehenswürdigkeit": "Sehenswürdigkeit.",
    "Eiffelturm": "Eiffelturm.",
    "Akropolis": "Akropolis.",
    "Big Ben": "Big Ben.",
    "Schiefe Turm": "Schiefe Turm.",
    "Prater": "Prater.",
    "Brandenburger Tor": "Brandenburger Tor.",
    "Rote Platz": "Rote Platz.",
    "Norden": "Norden.",
    "Süden": "Süden.",
    "Osten": "Osten.",
    "Westen": "Westen.",
    "Nordosten": "Nordosten.",
    "Südosten": "Südosten.",
    "Nordwesten": "Nordwesten.",
    "Südwesten": "Südwesten.",
    "Mitte": "Mitte.",
    "nördlich": "nördlich.",
    "südlich": "südlich.",
    "östlich": "östlich.",
    "westlich": "westlich.",
    "nordöstlich": "nordöstlich.",
    "südöstlich": "südöstlich.",
    "nordwestlich": "nordwestlich.",
    "südwestlich": "südwestlich.",
    "Präteritum": "Präteritum.",
    "gestern": "gestern.",
    "vorgestern": "vorgestern.",
    "heute": "heute.",
    "war": "war.",
    "warst": "warst.",
    "waren": "waren.",
    "wart": "wart.",
    "hatte": "hatte.",
    "hattest": "hattest.",
    "hatten": "hatten.",
    "hattet": "hattet.",
    // Từ vựng Bài 4: Nhà ở, Nội thất, Mạo từ sở hữu & Akkusativ
    "Wohnung": "Wohnung.",
    "Wohnungen": "Wohnungen.",
    "Küche": "Küche.",
    "Küchen": "Küchen.",
    "Garten": "Garten.",
    "Gärten": "Gärten.",
    "Balkon": "Balkon.",
    "Balkone": "Balkone.",
    "Zimmer": "Zimmer.",
    "Wohnzimmer": "Wohnzimmer.",
    "Schlafzimmer": "Schlafzimmer.",
    "Badezimmer": "Badezimmer.",
    "Arbeitszimmer": "Arbeitszimmer.",
    "Esszimmer": "Esszimmer.",
    "Kinderzimmer": "Kinderzimmer.",
    "Flur": "Flur.",
    "Keller": "Keller.",
    "Garage": "Garage.",
    "Terrasse": "Terrasse.",
    "Fenster": "Fenster.",
    "Schrank": "Schrank.",
    "Schränke": "Schränke.",
    "Kühlschrank": "Kühlschrank.",
    "Kühlschränke": "Kühlschränke.",
    "Teppich": "Teppich.",
    "Spiegel": "Spiegel.",
    "Fernseher": "Fernseher.",
    "Lampe": "Lampe.",
    "Spüle": "Spüle.",
    "Bett": "Bett.",
    "Betten": "Betten.",
    "Regal": "Regal.",
    "Bücherregal": "Bücherregal.",
    "gemütlich": "gemütlich.",
    "hässlich": "hässlich.",
    "dunkel": "dunkel.",
    "leise": "leise.",
    "teuer": "teuer.",
    "billig": "billig.",
    "groß": "groß.",
    "klein": "klein.",
    "hell": "hell.",
    "modern": "modern.",
    "einen": "einen.",
    "keinen": "keinen.",
    "meinen": "meinen.",
    "deinen": "deinen.",
    "seinen": "seinen.",
    "ihren": "ihren.",
    "unseren": "unseren.",
    "euren": "euren.",
    "Ihren": "Ihren.",
    "eure": "eure."
};

let bestGermanVoice = null;
let isVoicesLoaded = false;

function getBestGermanVoice() {
    if (!('speechSynthesis' in window)) return null;
    const voices = window.speechSynthesis.getVoices();
    if (!voices || voices.length === 0) return null;

    // Lọc các giọng có ngôn ngữ de-DE hoặc tiếng Đức
    const deVoices = voices.filter(v => {
        const lang = (v.lang || '').toLowerCase().replace('_', '-');
        return lang === 'de-de' || lang.startsWith('de');
    });

    if (deVoices.length === 0) return null;

    // Thứ tự ưu tiên các giọng Đức chất lượng cao (macOS/iOS: Anna, Helena, Petra, Markus; Google Deutsch, Katja)
    const preferredNames = [
        'Anna', 'Helena', 'Petra', 'Markus', 'Yannick',
        'Google Deutsch', 'Microsoft Katja', 'Hedda', 'Stefan', 'Martin'
    ];

    for (const name of preferredNames) {
        const found = deVoices.find(v => v.name && v.name.toLowerCase().includes(name.toLowerCase()));
        if (found) {
            bestGermanVoice = found;
            return bestGermanVoice;
        }
    }

    bestGermanVoice = deVoices[0];
    return bestGermanVoice;
}

// Khởi tạo và lắng nghe sự kiện nạp danh sách giọng của trình duyệt
if (typeof window !== 'undefined' && 'speechSynthesis' in window) {
    const _refreshVoices = () => {
        bestGermanVoice = getBestGermanVoice();
        isVoicesLoaded = true;
    };
    if (typeof window.speechSynthesis.addEventListener === 'function') {
        window.speechSynthesis.addEventListener('voiceschanged', _refreshVoices);
    } else {
        window.speechSynthesis.onvoiceschanged = _refreshVoices;
    }
    // Gọi ngay lần đầu
    bestGermanVoice = getBestGermanVoice();
}

/**
 * Hàm phát âm chuẩn tiếng Đức với khóa giọng de-DE và cơ chế dự phòng
 * @param {string} rawText Chuỗi tiếng Đức cần phát âm
 * @param {number} rate Tốc độ đọc (mặc định 0.9 cho chuẩn âm)
 */
function speakGerman(rawText, rate = 0.9) {
    if (!rawText) return;
    const textTrimmed = String(rawText).trim();

    // 0. Ưu tiên phát file audio bản xứ chuẩn xác cho 30 chữ cái bảng chữ cái tiếng Đức (đồng nhất 100% giữa từng chữ và đọc cả bảng / đánh vần từng chữ)
    const alphaUrls = parseAlphabetAudioSequence(textTrimmed);
    if (alphaUrls) {
        playAlphabetAudioSequence(alphaUrls, 1.0);
        return;
    }

    // 1. Chuẩn hóa qua từ điển GERMAN_PRONUNCIATION_MAP
    let textToSpeak = GERMAN_PRONUNCIATION_MAP[textTrimmed] || textTrimmed;

    // Không thêm dấu chấm vào chữ cái đơn (A–Z, Ä, Ö, Ü, Eszett) để tránh TTS hiểu nhầm là chữ viết tắt (vd: S. = Seite, B. = Beispiel)
    const isSingleAlphabetLetter = /^[A-ZÄÖÜ]$/.test(textToSpeak) || textToSpeak === 'Eszett';
    if (!isSingleAlphabetLetter && !/[.!?]$/.test(textToSpeak) && textToSpeak.length <= 15) {
        textToSpeak += '.';
    }

    // Dừng mọi audio đang phát (nếu có) để tránh chồng giọng khác nhau
    if (typeof window !== 'undefined') {
        window._dmAlphabetSeqToken = (window._dmAlphabetSeqToken || 0) + 1;
        if (window._dmAlphabetSeqTimer) {
            clearTimeout(window._dmAlphabetSeqTimer);
            window._dmAlphabetSeqTimer = null;
        }
        if (window._dmCurrentTtsAudio) {
            try {
                window._dmCurrentTtsAudio.pause();
                window._dmCurrentTtsAudio.currentTime = 0;
            } catch (e) {}
            window._dmCurrentTtsAudio = null;
        }
    }

    // 2. Phát âm bằng Web Speech API nếu khả dụng
    if ('speechSynthesis' in window) {
        try {
            window.speechSynthesis.cancel(); // Dừng câu trước đó nếu đang đọc

            // Nếu là đoạn văn dài (nhiều câu), tách thành từng câu và xếp hàng đợi (queue)
            // Giúp trình duyệt đọc trọn vẹn từ đầu đến cuối không bao giờ bị ngắt giữa chừng
            const sentences = textToSpeak.match(/[^.!?:]+[.!?:]+|\S+/g) || [textToSpeak];
            if (sentences.length > 1 && textToSpeak.length > 120) {
                const voice = bestGermanVoice || getBestGermanVoice();
                sentences.forEach(s => {
                    const st = s.trim();
                    if (!st) return;
                    const u = new SpeechSynthesisUtterance(st);
                    u.lang = 'de-DE';
                    u.rate = rate || 0.9;
                    u.pitch = 1.0;
                    if (voice) u.voice = voice;
                    window.speechSynthesis.speak(u);
                });
                return;
            }

            const utterance = new SpeechSynthesisUtterance(textToSpeak);
            utterance.lang = 'de-DE';
            utterance.rate = rate || 0.9;
            utterance.pitch = 1.0;

            const voice = bestGermanVoice || getBestGermanVoice();
            if (voice) {
                utterance.voice = voice;
            }

            utterance.onerror = (e) => {
                // Bỏ qua sự kiện interrupted/canceled khi người dùng bấm chuyển sang thẻ khác (tránh kích hoạt nhầm giọng /api/tts)
                if (e && (e.error === 'interrupted' || e.error === 'canceled')) return;
                console.warn('SpeechSynthesis error, falling back to /api/tts:', e);
                playFallbackAudio(textToSpeak);
            };

            window.speechSynthesis.speak(utterance);
            return;
        } catch (err) {
            console.warn('SpeechSynthesis exception:', err);
        }
    }

    // 3. Fallback: Nếu trình duyệt không hỗ trợ hoặc không có giọng Đức
    playFallbackAudio(textToSpeak);
}

/**
 * Phát âm tiếng Việt bằng giọng vi-VN chuẩn cho các ô giao diện/tình huống tiếng Việt
 * @param {string} rawText Chuỗi tiếng Việt
 * @param {number} rate Tốc độ đọc (mặc định 0.95)
 */
function speakVietnamese(rawText, rate = 0.95) {
    if (!rawText || typeof window === 'undefined') return;
    const textTrimmed = String(rawText).trim();
    if ('speechSynthesis' in window) {
        try {
            window.speechSynthesis.cancel();
            const u = new SpeechSynthesisUtterance(textTrimmed);
            u.lang = 'vi-VN';
            u.rate = rate || 0.95;
            u.pitch = 1.0;
            window.speechSynthesis.speak(u);
        } catch (e) {
            console.warn('SpeechSynthesis VI err:', e);
        }
    }
}

/**
 * Phát âm thanh dự phòng qua endpoint Google German TTS trên máy chủ Flask
 */
function playFallbackAudio(text) {
    try {
        if (typeof window !== 'undefined' && window._dmCurrentTtsAudio) {
            try {
                window._dmCurrentTtsAudio.pause();
                window._dmCurrentTtsAudio.currentTime = 0;
            } catch (e) {}
        }
        const audio = new Audio('/api/tts?text=' + encodeURIComponent(text));
        if (typeof window !== 'undefined') window._dmCurrentTtsAudio = audio;
        audio.play().catch(e => {
            console.warn('Fallback audio playback was blocked or failed:', e);
        });
    } catch (e) {
        console.error('Lỗi khi phát audio dự phòng:', e);
    }
}

/**
 * Dừng mọi âm thanh đang phát (hủy hàng đợi speech)
 */
function stopSpeaking() {
    if (typeof window !== 'undefined') {
        window._dmAlphabetSeqToken = (window._dmAlphabetSeqToken || 0) + 1;
        if (window._dmAlphabetSeqTimer) {
            clearTimeout(window._dmAlphabetSeqTimer);
            window._dmAlphabetSeqTimer = null;
        }
        if (window._dmCurrentTtsAudio) {
            try {
                window._dmCurrentTtsAudio.pause();
                window._dmCurrentTtsAudio.currentTime = 0;
            } catch (e) {}
            window._dmCurrentTtsAudio = null;
        }
    }
    if (typeof window !== 'undefined' && 'speechSynthesis' in window) {
        window.speechSynthesis.cancel();
    }
}

if (typeof window !== 'undefined') {
    window.speakGerman = speakGerman;
    window.speakVietnamese = speakVietnamese;
    window.stopSpeaking = stopSpeaking;
    window.getBestGermanVoice = getBestGermanVoice;
    window.playFallbackAudio = playFallbackAudio;
    window.GERMAN_PRONUNCIATION_MAP = GERMAN_PRONUNCIATION_MAP;
    window.GERMAN_ALPHABET_AUDIO_MAP = GERMAN_ALPHABET_AUDIO_MAP;
    window.parseAlphabetAudioSequence = parseAlphabetAudioSequence;
    window.playAlphabetAudioSequence = playAlphabetAudioSequence;
}
