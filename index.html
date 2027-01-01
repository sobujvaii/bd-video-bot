<!DOCTYPE html>
<html lang="bn">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>BD Video New Bot Hub</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <script src="https://telegram.org/js/telegram-web-app.js"></script>
    <style>
        .rainbow-border {
            background: linear-gradient(60deg, #f7931a, #ff007f, #7928ca, #00dfd8);
            padding: 2px;
            border-radius: 1rem;
        }
        #splash-screen {
            position: fixed;
            top: 0; left: 0; width: 100%; height: 100%;
            background-color: #0f172a;
            display: flex; flex-direction: column; align-items: center; justify-content: center;
            z-index: 9999; transition: opacity 0.4s ease;
        }
    </style>
</head>
<body class="bg-[#0f172a] text-white min-h-screen font-sans pb-10">

    <div id="splash-screen">
        <img src="https://files.catbox.moe/ltjvrt.png" class="w-24 h-24 rounded-full object-cover border-2 border-orange-500 shadow-2xl animate-pulse">
        <h2 class="text-orange-500 font-bold text-lg mt-3">BD Video New Bot Hub</h2>
        <p id="splash-loading-text" class="text-xs text-slate-400 mt-1">লোড হচ্ছে, একটু অপেক্ষা করুন...</p>
    </div>

    <div id="lang-popup-modal" class="fixed inset-0 bg-black/85 flex items-center justify-center p-4 hidden z-[9998]">
        <div class="bg-[#1e293b] w-full max-w-sm rounded-2xl p-5 border border-slate-700 text-center relative shadow-2xl">
            <h3 id="lang-popup-title" class="font-bold text-base text-yellow-400 mb-1.5">🌐 ভাষা নির্বাচন করুন</h3>
            <p id="lang-popup-desc" class="text-xs text-slate-300 mb-4 leading-relaxed">আপনি যে ভাষা সিলেক্ট করবেন, বট ও ভিডিওর ক্যাপশন সেই ভাষায় থাকবে।</p>
            <div class="grid grid-cols-2 gap-2.5">
                <button type="button" onclick="selectLanguageFromPopup('bn')" class="bg-emerald-600 hover:bg-emerald-700 text-white font-semibold py-2.5 px-3 rounded-xl text-xs transition shadow">🇧🇩 বাংলা</button>
                <button type="button" onclick="selectLanguageFromPopup('en')" class="bg-blue-600 hover:bg-blue-700 text-white font-semibold py-2.5 px-3 rounded-xl text-xs transition shadow">🇺🇸 English</button>
                <button type="button" onclick="selectLanguageFromPopup('ru')" class="bg-purple-600 hover:bg-purple-700 text-white font-semibold py-2.5 px-3 rounded-xl text-xs transition shadow">🇷🇺 Русский</button>
                <button type="button" onclick="selectLanguageFromPopup('ko')" class="bg-amber-500 hover:bg-amber-600 text-slate-950 font-bold py-2.5 px-3 rounded-xl text-xs transition shadow">🇰🇷 한국어</button>
            </div>
        </div>
    </div>

    <header class="flex items-center justify-between px-4 py-3 bg-[#1e293b] border-b border-slate-800 sticky top-0 z-50">
        <span class="text-orange-500 font-bold text-lg">🔥 BD Video New Bot</span>
        <div class="flex items-center space-x-2">
            <button type="button" onclick="openLanguagePopup(true)" class="bg-slate-700 hover:bg-slate-600 px-2.5 h-8 rounded-lg text-slate-200 transition flex items-center justify-center text-xs font-semibold">🌐 <span id="header-lang-badge" class="ml-1">BN</span></button>
            <button onclick="checkAdminAccess()" class="bg-slate-700 hover:bg-slate-600 w-8 h-8 rounded-lg text-slate-200 transition flex items-center justify-center text-sm">⚙️</button>
        </div>
    </header>

    <main class="p-4 max-w-md mx-auto space-y-4">
        <div class="flex items-center justify-between text-yellow-400 font-semibold text-sm">
            <div class="flex items-center space-x-1"><span>⚡</span><span id="recent-added-label">Recent Added</span></div>
        </div>
        <div id="video-container" class="space-y-4">
            <p id="video-loading-text" class="text-center text-xs text-slate-500 py-10">ভিডিও লোড হচ্ছে...</p>
        </div>
        <div id="pagination-container" class="flex justify-center items-center space-x-3 py-4 hidden">
            <button id="prev-btn" onclick="changePage(-1)" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-slate-200 text-xs rounded-lg border border-slate-700 transition disabled:opacity-40">&lt; Prev</button>
            <span id="page-info" class="text-xs text-yellow-400 font-bold">Page 1</span>
            <button id="next-btn" onclick="changePage(1)" class="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-slate-200 text-xs rounded-lg border border-slate-700 transition disabled:opacity-40">Next &gt;</button>
        </div>
    </main>

    <div id="shared-post-modal" class="fixed inset-0 bg-black/85 flex items-center justify-center p-4 hidden z-50">
        <div class="bg-[#1e293b] w-full max-w-sm rounded-2xl p-4 border border-slate-700 relative shadow-2xl">
            <button onclick="closeSharedPostModal()" class="absolute top-3 right-3 text-slate-400 hover:text-white font-bold text-lg bg-slate-800 w-7 h-7 rounded-full flex items-center justify-center z-10">✕</button>
            <div id="shared-post-content"></div>
        </div>
    </div>

    <div id="admin-modal" class="fixed inset-0 bg-black/80 flex items-center justify-center p-4 hidden z-50">
        <div class="bg-[#1e293b] w-full max-w-sm rounded-2xl p-5 border border-slate-700 relative shadow-2xl max-h-[90vh] overflow-y-auto">
            <button onclick="closeAdminModal()" class="absolute top-3 right-3 text-slate-400 hover:text-white font-bold text-lg">✕</button>
            <div id="admin-login-box">
                <h3 class="font-bold text-sm text-yellow-400 mb-3">🔐 অ্যাডমিন প্যানেল লগইন</h3>
                <input type="password" id="admin-pass" placeholder="পাসওয়ার্ড দিন" class="w-full bg-slate-900 border border-slate-700 rounded-lg p-2.5 text-xs text-white mb-3 focus:outline-none focus:border-orange-500">
                <button onclick="checkAdminPassword()" class="w-full bg-orange-600 hover:bg-orange-700 text-white font-medium py-2 rounded-lg text-xs transition">লগইন করুন</button>
            </div>
            <div id="admin-panel-box" class="hidden space-y-4">
                <div class="bg-slate-900 p-3 rounded-xl border border-slate-700 space-y-2">
                    <h3 class="font-bold text-xs text-yellow-400 mb-2">📢 ইউজারের কাছে ব্রডকাস্ট নোটিশ</h3>
                    <input type="text" id="broadcast-photo" placeholder="থাম্বনেইল বা ছবির লিঙ্ক / File ID (ঐচ্ছিক)" class="w-full bg-slate-800 border border-slate-700 rounded-lg p-2 text-xs text-white">
                    <textarea id="broadcast-msg" rows="3" placeholder="আপনার ঘোষণা বা টেক্সট লিখুন..." class="w-full bg-slate-800 border border-slate-700 rounded-lg p-2 text-xs text-white"></textarea>
                    <button id="broadcast-send-btn" type="button" onclick="sendBroadcast()" class="w-full bg-cyan-600 hover:bg-cyan-500 text-white font-medium py-2 rounded-lg text-xs transition">সবার কাছে পাঠান 🚀</button>
                    <p id="broadcast-status" class="text-center text-[11px] mt-1 text-red-400"></p>
                </div>

                <div class="bg-slate-900 p-3 rounded-xl border border-slate-700 space-y-1.5">
                    <h3 class="font-bold text-xs text-yellow-400 mb-2">📊 বটের লাইভ স্ট্যাটিস্টিক্স</h3>
                    <div class="flex justify-between text-xs text-slate-300">
                        <span>মোট স্টার্ট: <strong id="stat-total-users" class="text-emerald-400">0</strong></span>
                        <span>লাইভ ইউজার: <strong id="stat-live-users" class="text-cyan-400">0</strong></span>
                    </div>
                    <div class="text-xs text-slate-300 pt-1 border-t border-slate-800">
                        <span>মোট ভিডিও: <strong id="stat-total-videos" class="text-orange-400">0</strong></span>
                    </div>
                </div>

                <hr class="border-slate-700">

                <h3 class="font-bold text-sm text-emerald-400 mb-2">🛠️ নতুন ভিডিও আপলোড করুন</h3>
                <textarea id="inp-thumb" rows="2" placeholder="Telegram Photo File ID বা https:// লিংক (১–৫টি)" class="w-full bg-slate-900 border border-slate-700 rounded-lg p-2 text-xs text-white"></textarea>
                <input type="text" id="inp-caption" placeholder="ভিডিওর ক্যাপশন..." class="w-full bg-slate-900 border border-slate-700 rounded-lg p-2 text-xs text-white">
                <input type="text" id="inp-videourl" placeholder="Telegram Video File ID (BAACAg...)" class="w-full bg-slate-900 border border-slate-700 rounded-lg p-2 text-xs text-white">
                <input type="text" id="inp-adurl" placeholder="অ্যাডমিন পোস্ট লিংক / Sponsor URL (ঐচ্ছিক)" class="w-full bg-slate-900 border border-slate-700 rounded-lg p-2 text-xs text-white">
                <input type="text" id="inp-parts" value="2 Parts" class="w-full bg-slate-900 border border-slate-700 rounded-lg p-2 text-xs text-white">
                <button onclick="addNewVideo()" class="w-full bg-emerald-600 hover:bg-emerald-700 text-white font-medium py-2.5 rounded-lg text-xs transition shadow-md">সংরক্ষণ করুন (Publish)</button>

                <div class="bg-slate-900 p-3 rounded-xl border border-slate-700 space-y-2">
                    <h3 class="font-bold text-xs text-cyan-400">📣 চ্যানেল / গ্রুপ পোস্ট সেটিংস</h3>
                    <input type="text" id="target-channel-id" placeholder="@channel_username অথবা -1001234567890" class="w-full bg-slate-800 border border-slate-700 rounded-lg p-2 text-xs text-white">
                    <p id="channel-post-status" class="text-[11px] text-slate-400"></p>
                </div>

                <h3 class="font-bold text-xs text-red-400 mb-2">🗑️ ভিডিও ম্যানেজমেন্ট</h3>
                <div id="admin-video-list" class="space-y-2 max-h-48 overflow-y-auto pr-1"></div>
            </div>
        </div>
    </div>

    <div id="unlock-modal" class="fixed inset-0 bg-black/80 flex items-center justify-center p-4 hidden z-50">
        <div class="bg-[#1e293b] w-full max-w-sm rounded-2xl p-4 border border-slate-700 relative shadow-2xl">
            <button onclick="closeModal()" class="absolute top-3 right-3 text-slate-400 hover:text-white font-bold text-lg bg-slate-800 w-7 h-7 rounded-full flex items-center justify-center">✕</button>
            <h3 id="unlock-modal-title" class="font-bold text-sm text-yellow-400 mb-2">🔒 Select Quality / Part</h3>
            <p id="unlock-modal-steps" class="text-xs text-slate-300 mb-4">1. Select any quality or part below.<br>2. Watch 10 seconds ad completely.<br>3. Get your video instantly in inbox!</p>
            <div id="modal-content"></div>
        </div>
    </div>

    <div id="ad-timer-modal" class="fixed inset-0 bg-black/85 flex items-center justify-center p-4 hidden z-50">
        <div class="bg-[#1e293b] w-full max-w-sm rounded-2xl p-5 border border-slate-700 text-center relative shadow-2xl">
            <button onclick="closeAdModalEarly()" class="absolute top-3 right-3 text-slate-400 hover:text-white font-bold text-lg">✕</button>
            <h3 id="ad-timer-title" class="font-bold text-sm text-yellow-400 mb-2">⏳ Unlock Video</h3>
            <div class="bg-slate-900 p-3 rounded-xl border border-slate-800 my-3 text-left text-xs text-slate-300">
                <p id="ad-timer-heading" class="text-orange-400 font-bold mb-1">⏰ বাধ্যতামূলক ১০ সেকেন্ড বিজ্ঞাপন দেখুন।</p>
                <p id="ad-timer-note" class="text-[11px] text-slate-400">• বিজ্ঞাপন পেজে যাওয়ার পর পুরো ১০ সেকেন্ড অপেক্ষা করুন।</p>
            </div>
            <a href="#" id="ad-link-btn" target="_blank" onclick="startAdTimer()" class="block w-full bg-red-600 hover:bg-red-700 text-white font-bold py-3 rounded-xl text-xs transition mb-3 shadow-lg">📢 বিজ্ঞাপন দেখুন</a>
            <div id="timer-status" class="text-xs text-yellow-400 font-semibold">⚠️ ১০ সেকেন্ডের বিজ্ঞাপন পেজে অপেক্ষা করুন!</div>
        </div>
    </div>

    <div id="success-modal" class="fixed inset-0 bg-black/80 flex items-center justify-center p-4 hidden z-50">
        <div class="bg-white text-slate-900 w-full max-w-sm rounded-3xl p-6 relative shadow-2xl text-center">
            <button onclick="closeSuccessModal()" class="absolute top-3 right-3 text-slate-400 hover:text-slate-800 font-bold text-lg bg-slate-100 w-7 h-7 rounded-full flex items-center justify-center">✕</button>
            <div class="w-16 h-16 bg-emerald-100 text-emerald-600 rounded-full flex items-center justify-center text-2xl mx-auto mb-4 font-bold">✓</div>
            <h3 id="success-modal-title" class="font-bold text-lg text-slate-800 mb-2">আনলক সম্পন্ন হয়েছে!</h3>
            <p id="success-modal-desc" class="text-xs text-slate-600 mb-6 leading-relaxed">নিচের বাটনটি ক্লিক করলে ভিডিওটি সরাসরি আপনার টেলিগ্রাম ইনবক্সে চলে যাবে।</p>
            <button onclick="sendToTelegramInbox()" class="w-full bg-emerald-500 hover:bg-emerald-600 text-white font-bold py-3 rounded-2xl text-sm transition shadow-lg">
                <span id="send-inbox-btn-text">📥 ইনবক্সে পাঠান</span>
            </button>
        </div>
    </div>

    <script>
        const tg = window.Telegram.WebApp;
        try { tg.expand(); } catch (e) {}

        const BOT_USERNAME = "bd_video_new_bot";
        const API_BASE = "https://bd-video-bot.onrender.com";
        const ADMIN_TELEGRAM_IDS = [8326665891, 8518594452];
        const DEFAULT_THUMB_URL = "https://files.catbox.moe/ltjvrt.png";

        const SUPPORTED_LANGS = ["bn", "en", "ru", "ko"];
        const UI_TRANSLATIONS = {
            bn: { badge: "BN", splashLoading: "লোড হচ্ছে, একটু অপেক্ষা করুন...", popupTitle: "🌐 ভাষা নির্বাচন করুন", popupDesc: "আপনি যে ভাষা সিলেক্ট করবেন, বট ও ভিডিওর ক্যাপশন সেই ভাষায় থাকবে।", recentAdded: "Recent Added", videoLoading: "ভিডিও লোড হচ্ছে...", emptyVideos: "কোনো ভিডিও নেই।", fetchErr: "সার্ভার থেকে ডেটা লোড করতে সমস্যা হয়েছে!", pageLabel: "Page", prevBtn: "< Prev", nextBtn: "Next >", defaultCaption: "ভিডিও পোস্ট", watchBtn: "WATCH / DOWNLOAD NOW", partBtn: "Video Part [HD]", unlockTitle: "🔒 Select Quality / Part", unlockSteps: "1. Select any quality or part below.<br>2. Watch 10 seconds ad completely.<br>3. Get your video instantly in inbox!", adTitle: "⏳ Unlock Video", adHeading: "⏰ বাধ্যতামূলক ১০ সেকেন্ড বিজ্ঞাপন দেখুন।", adNote: "• বিজ্ঞাপন পেজে যাওয়ার পর পুরো ১০ সেকেন্ড অপেক্ষা করুন।", adBtn: "📢 বিজ্ঞাপন দেখুন", adWaitStatus: "⚠️ ১০ সেকেন্ডের বিজ্ঞাপন পেজে অপেক্ষা করুন!", adCountdown: "⏳ অপেক্ষা করুন: {sec} সেকেন্ড", adDone: "✅ ১০ সেকেন্ড পূর্ণ হয়েছে!", adShortAlert: "আপনি ১০ সেকেন্ড অপেক্ষা করেন নি।", successTitle: "আনলক সম্পন্ন হয়েছে!", successDesc: "নিচের বাটনটি ক্লিক করলে ভিডিওটি ইনবক্সে যাবে।", inboxBtn: "📥 ইনবক্সে পাঠান" },
            en: { badge: "EN", splashLoading: "Loading...", popupTitle: "🌐 Select Language", popupDesc: "All bot texts and captions will match your choice.", recentAdded: "Recent Added", videoLoading: "Loading videos...", emptyVideos: "No videos available.", fetchErr: "Failed to load data!", pageLabel: "Page", prevBtn: "< Prev", nextBtn: "Next >", defaultCaption: "Video Post", watchBtn: "WATCH / DOWNLOAD NOW", partBtn: "Video Part [HD]", unlockTitle: "🔒 Select Quality / Part", unlockSteps: "1. Select any quality or part below.<br>2. Watch 10 seconds ad completely.<br>3. Get your video instantly in inbox!", adTitle: "⏳ Unlock Video", adHeading: "⏰ Watch the 10-second ad completely.", adNote: "• Stay on the ad page for 10 seconds.", adBtn: "📢 Watch Ad", adWaitStatus: "⚠️ Wait 10 seconds on the ad page!", adCountdown: "⏳ Wait: {sec}s", adDone: "✅ 10 seconds completed!", adShortAlert: "Please wait 10 seconds.", successTitle: "Unlocked!", successDesc: "Tap below to send the video to your inbox.", inboxBtn: "📥 Send to Inbox" },
            ru: { badge: "RU", splashLoading: "Загрузка...", popupTitle: "🌐 Выберите язык", popupDesc: "Текст бота будет на выбранном языке.", recentAdded: "Recent Added", videoLoading: "Загрузка...", emptyVideos: "Нет видео.", fetchErr: "Ошибка загрузки!", pageLabel: "Page", prevBtn: "< Prev", nextBtn: "Next >", defaultCaption: "Видеопост", watchBtn: "WATCH / DOWNLOAD NOW", partBtn: "Video Part [HD]", unlockTitle: "🔒 Select Quality / Part", unlockSteps: "1. Select quality.<br>2. Watch 10s.<br>3. Get video.", adTitle: "⏳ Unlock Video", adHeading: "⏰ Подождите 10 секунд.", adNote: "• Оставайтесь на странице 10 секунд.", adBtn: "📢 Смотреть", adWaitStatus: "⚠️ Подождите 10 секунд!", adCountdown: "⏳ {sec} сек.", adDone: "✅ Готово!", adShortAlert: "Подождите 10 секунд.", successTitle: "Готово!", successDesc: "Отправить видео в личку.", inboxBtn: "📥 Отправить" },
            ko: { badge: "KO", splashLoading: "로딩 중...", popupTitle: "🌐 언어 선택", popupDesc: "선택한 언어로 표시됩니다.", recentAdded: "Recent Added", videoLoading: "로딩 중...", emptyVideos: "영상이 없습니다.", fetchErr: "불러오기 실패!", pageLabel: "Page", prevBtn: "< Prev", nextBtn: "Next >", defaultCaption: "영상 게시물", watchBtn: "WATCH / DOWNLOAD NOW", partBtn: "Video Part [HD]", unlockTitle: "🔒 Select Quality / Part", unlockSteps: "1. Select quality.<br>2. Watch 10s.<br>3. Get video.", adTitle: "⏳ Unlock Video", adHeading: "⏰ 10초 동안 기다려 주세요.", adNote: "• 10초를 기다려 주세요.", adBtn: "📢 보기", adWaitStatus: "⚠️ 10초 기다려 주세요!", adCountdown: "⏳ {sec}초", adDone: "✅ 완료!", adShortAlert: "10초를 기다려 주세요.", successTitle: "완료!", successDesc: "메시지로 받기.", inboxBtn: "📥 받기" }
        };

        const captionTranslationCache = JSON.parse(localStorage.getItem('bd_video_new_bot_caption_cache') || '{}');
        const imageUrlCache = JSON.parse(localStorage.getItem('bd_video_new_bot_image_cache') || '{}');
        let isSendingBroadcast = false, isPageLoading = false;
        let videosData = [], videoViews = JSON.parse(localStorage.getItem('bd_video_new_bot_views') || '{}');
        let currentUnlockedVideoId = null, currentAdUrl = "", timerInterval = null, adStartTime = 0, isWaitingForAd = false;
        let currentPage = 1, totalPages = 1, hasOpenedDeepLinkPost = false;

        function normalizeImageInput(rawVal) {
            const s = String(rawVal || "").trim();
            if (!s) return "";
            if (s.startsWith("http://") || s.startsWith("https://")) return s;
            if (s.startsWith("files.catbox.moe/") || s.startsWith("i.ibb.co/") || s.startsWith("i.postimg.cc/")) return "https://" + s.replace(/^\/+/, "");
            return s;
        }

        function persistImageUrlCache() {
            try {
                const keys = Object.keys(imageUrlCache);
                if (keys.length > 300) keys.slice(0, keys.length - 300).forEach(k => delete imageUrlCache[k]);
                localStorage.setItem('bd_video_new_bot_image_cache', JSON.stringify(imageUrlCache));
            } catch (e) {}
        }

        function clearAllPageCaches() {
            try { Object.keys(localStorage).forEach(k => { if (k.startsWith('bd_video_new_bot_cached_videos')) localStorage.removeItem(k); }); } catch (e) {}
        }

        function parseThumbList(video) {
            if (Array.isArray(video.thumbs) && video.thumbs.length > 0) return video.thumbs.map(normalizeImageInput).filter(Boolean).slice(0, 5);
            const raw = String(video.thumb_link || video.thumbnail || "").trim();
            return raw ? raw.split(/[\n,]+/).map(normalizeImageInput).filter(Boolean).slice(0, 5) : [];
        }

        function getSavedLanguage() {
            const urlLang = (new URLSearchParams(window.location.search).get("lang") || "").trim().toLowerCase();
            const storedLang = (localStorage.getItem('bd_video_new_bot_lang') || "").trim().toLowerCase();
            return SUPPORTED_LANGS.includes(storedLang) ? storedLang : (SUPPORTED_LANGS.includes(urlLang) ? urlLang : null);
        }

        function getActiveLang() { return getSavedLanguage() || "bn"; }

        function getUiText(key, params = {}) {
            const dict = UI_TRANSLATIONS[getActiveLang()] || UI_TRANSLATIONS.bn;
            let str = dict[key] !== undefined ? dict[key] : (UI_TRANSLATIONS.bn[key] || "");
            Object.keys(params).forEach(k => { str = str.replace(`{${k}}`, params[k]); });
            return str;
        }

        function applyStaticTranslations() {
            const map = {
                'header-lang-badge': 'badge', 'splash-loading-text': 'splashLoading', 'lang-popup-title': 'popupTitle',
                'lang-popup-desc': 'popupDesc', 'recent-added-label': 'recentAdded', 'unlock-modal-title': 'unlockTitle',
                'ad-timer-title': 'adTitle', 'ad-timer-heading': 'adHeading', 'ad-timer-note': 'adNote',
                'ad-link-btn': 'adBtn', 'success-modal-title': 'successTitle', 'success-modal-desc': 'successDesc',
                'send-inbox-btn-text': 'inboxBtn'
            };
            Object.entries(map).forEach(([id, key]) => { const el = document.getElementById(id); if (el) el.innerText = getUiText(key); });
            const stepsEl = document.getElementById('unlock-modal-steps');
            if (stepsEl) stepsEl.innerHTML = getUiText('unlockSteps');
        }

        async function translateCaptionForLang(rawCaption, targetLang) {
            const text = (rawCaption || "").trim();
            if (!text) return getUiText('defaultCaption');
            const cacheKey = `${targetLang}::${text}`;
            if (captionTranslationCache[cacheKey]) return captionTranslationCache[cacheKey];
            try {
                const controller = new AbortController();
                const t = setTimeout(() => controller.abort(), 2000);
                const resp = await fetch(`https://translate.googleapis.com/translate_a/single?client=gtx&sl=auto&tl=${encodeURIComponent(targetLang)}&dt=t&q=${encodeURIComponent(text)}`, { signal: controller.signal });
                clearTimeout(t);
                const data = await resp.json();
                if (Array.isArray(data) && Array.isArray(data[0])) {
                    const translated = data[0].map(p => p[0]).join("").trim();
                    if (translated) {
                        captionTranslationCache[cacheKey] = translated;
                        localStorage.setItem('bd_video_new_bot_caption_cache', JSON.stringify(captionTranslationCache));
                        return translated;
                    }
                }
            } catch (e) {}
            return text;
        }

        async function prepareLocalizedVideos(list) {
            const activeLang = getActiveLang();
            await Promise.all(list.map(async (item) => {
                if (!item._originalCaption) item._originalCaption = item.caption || getUiText('defaultCaption');
                const cacheKey = `${activeLang}::${item._originalCaption.trim()}`;
                item.caption = captionTranslationCache[cacheKey] || item._originalCaption;
                if (!captionTranslationCache[cacheKey]) {
                    translateCaptionForLang(item._originalCaption, activeLang).then(trText => { if (trText) item.caption = trText; });
                }
            }));
        }

        function openLanguagePopup(forceShow = false) {
            applyStaticTranslations();
            if (!forceShow && getSavedLanguage()) return;
            document.getElementById('lang-popup-modal').classList.remove('hidden');
        }

        async function selectLanguageFromPopup(langCode) {
            if (!SUPPORTED_LANGS.includes(langCode)) return;
            localStorage.setItem('bd_video_new_bot_lang', langCode);
            document.getElementById('lang-popup-modal').classList.add('hidden');
            applyStaticTranslations();
            try {
                const uid = tg?.initDataUnsafe?.user?.id;
                if (uid) await fetch(`${API_BASE}/api/set-user-lang`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ user_id: uid, lang: langCode }) });
            } catch (e) {}
            if (videosData.length > 0) {
                await prepareLocalizedVideos(videosData);
                await renderVideos(false);
                renderPagination();
                renderAdminVideoList();
            }
        }

        function getSavedChannelId() { return localStorage.getItem('bd_video_new_bot_channel') || '@bd_video_new_bot'; }
        function saveChannelInputValue() {
            const el = document.getElementById('target-channel-id');
            if (el && el.value.trim()) { localStorage.setItem('bd_video_new_bot_channel', el.value.trim()); return el.value.trim(); }
            return getSavedChannelId();
        }

        function getDeepLinkVideoId() {
            let s = tg?.initDataUnsafe?.start_param || "";
            if (!s) {
                const p = new URLSearchParams(window.location.search);
                s = p.get("tgWebAppStartParam") || p.get("startapp") || p.get("start") || "";
            }
            return s.trim() || null;
        }

        async function resolveSingleThumb(thumbInput, forceFresh = false) {
            const cleanInput = normalizeImageInput(thumbInput);
            if (!cleanInput) return DEFAULT_THUMB_URL;
            if (cleanInput.startsWith("http://") || cleanInput.startsWith("https://")) return cleanInput;
            const cached = imageUrlCache[cleanInput];
            if (!forceFresh && cached && (Date.now() - (cached.ts || 0) < 3600000) && cached.url && cached.url !== DEFAULT_THUMB_URL) {
                return cached.url;
            }
            try {
                const controller = new AbortController();
                const t = setTimeout(() => controller.abort(), 8000);
                const res = await fetch(`${API_BASE}/api/get-image/${encodeURIComponent(cleanInput)}`, { cache: 'no-store', signal: controller.signal });
                clearTimeout(t);
                const data = await res.json();
                if (data?.status === "success" && data.url && data.url !== DEFAULT_THUMB_URL) {
                    imageUrlCache[cleanInput] = { url: data.url, ts: Date.now() };
                    persistImageUrlCache();
                    return data.url;
                }
            } catch (e) {}
            return DEFAULT_THUMB_URL;
        }

        async function resolveAllThumbs(video, forceFresh = false) {
            const thumbs = parseThumbList(video);
            if (thumbs.length === 0) return [DEFAULT_THUMB_URL];
            return Promise.all(thumbs.map(t => resolveSingleThumb(t, forceFresh)));
        }

        function handleThumbImgError(imgEl, rawSource) {
            if (!imgEl) return;
            const cleanRaw = normalizeImageInput(rawSource);
            if (cleanRaw && !cleanRaw.startsWith("http") && imgEl.dataset.retried !== "1") {
                imgEl.dataset.retried = "1";
                delete imageUrlCache[cleanRaw];
                resolveSingleThumb(cleanRaw, true).then(url => { imgEl.src = url || DEFAULT_THUMB_URL; });
                return;
            }
            if (imgEl.src !== DEFAULT_THUMB_URL) imgEl.src = DEFAULT_THUMB_URL;
        }

        function buildThumbGalleryHtml(imgList, rawList = []) {
            const validList = (imgList || []).filter(Boolean).slice(0, 5);
            if (validList.length === 0) return `<img src="${DEFAULT_THUMB_URL}" loading="eager" decoding="async" class="w-full h-full object-cover block">`;
            if (validList.length === 1) {
                const raw0 = encodeURIComponent(rawList[0] || "");
                return `<img src="${validList[0]}" loading="eager" decoding="async" class="w-full h-full object-cover block" onerror="handleThumbImgError(this, decodeURIComponent('${raw0}'))">`;
            }
            const itemsHtml = validList.slice(0, 4).map((src, idx) => {
                const rawItem = encodeURIComponent(rawList[idx] || "");
                return `<img src="${src}" loading="eager" decoding="async" class="w-full h-full object-cover block border border-slate-900/50" onerror="handleThumbImgError(this, decodeURIComponent('${rawItem}'))">`;
            }).join("");
            const extraBadge = validList.length > 4 ? `<div class="absolute bottom-2 right-2 bg-black/80 text-white text-[10px] font-bold px-2 py-0.5 rounded z-10">+${validList.length - 4}</div>` : "";
            return `<div class="grid grid-cols-2 w-full h-full gap-0.5">${itemsHtml}</div>${extraBadge}`;
        }

        async function openSharedPostById(targetId) {
            if (!targetId || hasOpenedDeepLinkPost) return;
            let matchedVideo = videosData.find(v => String(v.id) === String(targetId));
            if (!matchedVideo) {
                try {
                    const res = await fetch(`${API_BASE}/api/get-videos?page=1&limit=100`, { cache: 'no-store' });
                    const data = await res.json();
                    const allList = Array.isArray(data.videos) ? data.videos : [];
                    matchedVideo = allList.find(v => String(v.id) === String(targetId));
                    if (matchedVideo) {
                        matchedVideo._originalCaption = matchedVideo.caption || getUiText('defaultCaption');
                        matchedVideo.caption = await translateCaptionForLang(matchedVideo._originalCaption, getActiveLang());
                    }
                } catch (e) {}
            }
            if (matchedVideo) {
                hasOpenedDeepLinkPost = true;
                if (videoViews[matchedVideo.id] === undefined) videoViews[matchedVideo.id] = Math.floor(Math.random() * 200) + 300;
                const totalViews = videoViews[matchedVideo.id];
                const formattedViews = totalViews > 1000 ? (totalViews / 1000).toFixed(1) + 'k' : totalViews;
                const allImgs = await resolveAllThumbs(matchedVideo);
                document.getElementById('shared-post-content').innerHTML = `
                    <div class="pt-1">
                        <div class="relative rounded-xl overflow-hidden bg-slate-800 h-52 mb-3">
                            <div class="absolute top-2 left-2 bg-black/75 text-yellow-400 px-2 py-0.5 rounded text-[10px] font-bold z-10">${matchedVideo.parts || '2 Parts'}</div>
                            ${buildThumbGalleryHtml(allImgs, parseThumbList(matchedVideo))}
                            <div class="absolute bottom-2 left-2 bg-black/75 px-2 py-0.5 rounded-md text-[11px] text-slate-200 z-10">👁️ ${formattedViews}</div>
                        </div>
                        <p class="text-xs font-semibold text-slate-100 leading-relaxed mb-4">${matchedVideo.caption || getUiText('defaultCaption')}</p>
                        <button onclick="closeSharedPostModal(); openModal('${matchedVideo.id}');" class="w-full bg-cyan-500 hover:bg-cyan-600 text-slate-950 font-bold py-3 rounded-xl text-xs transition shadow-lg">▶ ${getUiText('watchBtn')}</button>
                    </div>
                `;
                document.getElementById('shared-post-modal').classList.remove('hidden');
            }
        }

        function closeSharedPostModal() { document.getElementById('shared-post-modal').classList.add('hidden'); }

        function shareVideoPost(videoId, encodedCaption) {
            const deepLink = `https://t.me/${BOT_USERNAME}?startapp=${videoId}`;
            const captionText = decodeURIComponent(encodedCaption || "");
            const telegramShareUrl = `https://t.me/share/url?url=${encodeURIComponent(deepLink)}&text=${encodeURIComponent(captionText || "এই ভিডিও পোস্টটি দেখুন:")}`;
            if (tg?.openTelegramLink) { tg.openTelegramLink(telegramShareUrl); return; }
            if (navigator.clipboard) navigator.clipboard.writeText(`${captionText}\n\n${deepLink}`);
        }

        function renderCachedVideosImmediately(page = 1) {
            try {
                const cachedRaw = JSON.parse(localStorage.getItem(`bd_video_new_bot_cached_videos_p${page}`) || '[]');
                const cachedPages = parseInt(localStorage.getItem('bd_video_new_bot_cached_total_pages') || '1', 10);
                if (Array.isArray(cachedRaw) && cachedRaw.length > 0) {
                    videosData = cachedRaw;
                    totalPages = cachedPages > 0 ? cachedPages : 1;
                    renderVideos(false);
                    renderPagination();
                    hideSplashScreen();
                    return true;
                }
            } catch (e) {}
            return false;
        }

        async function fetchVideosFromBackend(page = 1) {
            const targetPage = Math.max(1, parseInt(page, 10) || 1);
            const controller = new AbortController();
            const t = setTimeout(() => controller.abort(), 9000);
            try {
                const res = await fetch(`${API_BASE}/api/get-videos?page=${targetPage}&lang=${encodeURIComponent(getActiveLang())}`, { cache: 'no-store', signal: controller.signal });
                clearTimeout(t);
                const data = await res.json();
                currentPage = parseInt(data.current_page, 10) || targetPage;
                totalPages = parseInt(data.total_pages, 10) || 1;
                videosData = Array.isArray(data.videos) ? data.videos : [];
                await prepareLocalizedVideos(videosData);
                await renderVideos(true);
                renderPagination();
                renderAdminVideoList();
                if (videosData.length > 0) {
                    const cachePayload = videosData.map(v => ({ ...v, thumbs: v._resolvedThumbs?.length ? v._resolvedThumbs : parseThumbList(v) }));
                    localStorage.setItem(`bd_video_new_bot_cached_videos_p${currentPage}`, JSON.stringify(cachePayload));
                    localStorage.setItem('bd_video_new_bot_cached_total_pages', String(totalPages));
                }
                const deepLinkId = getDeepLinkVideoId();
                if (deepLinkId && !hasOpenedDeepLinkPost) await openSharedPostById(deepLinkId);
            } catch (e) {
                clearTimeout(t);
                if (!renderCachedVideosImmediately(targetPage) && videosData.length === 0) {
                    document.getElementById('video-container').innerHTML = `<div class="text-center py-8 space-y-2"><p class="text-xs text-red-400">${getUiText('fetchErr')}</p><button type="button" onclick="fetchVideosFromBackend(${targetPage})" class="bg-slate-800 text-yellow-400 text-xs px-3 py-1.5 rounded-lg border border-slate-700">Retry</button></div>`;
                }
            } finally {
                hideSplashScreen();
                openLanguagePopup(false);
            }
        }

        async function fetchBotStats() {
            try {
                const stats = await (await fetch(`${API_BASE}/api/bot-stats`, { cache: 'no-store' })).json();
                document.getElementById('stat-total-users').innerText = (stats.total_users || 0) + " জন";
                document.getElementById('stat-live-users').innerText = (stats.live_users || 0) + " জন";
                document.getElementById('stat-total-videos').innerText = (stats.total_videos || 0);
            } catch (e) {}
        }

        applyStaticTranslations();
        renderCachedVideosImmediately(1);
        fetchVideosFromBackend(currentPage);
        setTimeout(() => { hideSplashScreen(); openLanguagePopup(false); }, 2500);

        function hideSplashScreen() {
            const splash = document.getElementById('splash-screen');
            if (splash && splash.style.display !== 'none') {
                splash.style.opacity = '0';
                setTimeout(() => splash.style.display = 'none', 400);
            }
        }

        async function renderVideos(resolveRemoteThumbs = true) {
            const container = document.getElementById('video-container');
            container.innerHTML = '';
            if (videosData.length === 0) {
                container.innerHTML = `<p class="text-center text-xs text-slate-500 py-10">${getUiText('emptyVideos')}</p>`;
                return;
            }
            const resolvedList = await Promise.all(videosData.map(async (video) => {
                if (videoViews[video.id] === undefined) videoViews[video.id] = Math.floor(Math.random() * 200) + 300;
                const rawThumbs = parseThumbList(video);
                const imgList = resolveRemoteThumbs
                    ? await resolveAllThumbs(video)
                    : (video._resolvedThumbs?.length ? video._resolvedThumbs : (rawThumbs.length ? rawThumbs : [DEFAULT_THUMB_URL]));
                if (resolveRemoteThumbs) video._resolvedThumbs = imgList;
                return { video, imgList, rawThumbs };
            }));

            resolvedList.forEach(({ video, imgList, rawThumbs }) => {
                const totalViews = videoViews[video.id];
                const formattedViews = totalViews > 1000 ? (totalViews / 1000).toFixed(1) + 'k' : totalViews;
                const safeCaption = encodeURIComponent(video.caption || "");
                const card = document.createElement('div');
                card.className = "rainbow-border shadow-xl";
                card.innerHTML = `
                    <div class="bg-[#1e293b] rounded-2xl p-3">
                        <div class="relative cursor-pointer rounded-xl overflow-hidden bg-slate-800 h-48" onclick="openModal('${video.id}')">
                            <div class="absolute top-2 right-2 bg-black/70 text-yellow-400 px-2 py-0.5 rounded text-[10px] font-bold z-10">${video.parts || '2 Parts'}</div>
                            ${buildThumbGalleryHtml(imgList, rawThumbs)}
                            <div class="absolute bottom-2 left-2 bg-black/70 px-2 py-0.5 rounded-md text-[11px] text-slate-200 z-10">👁️ ${formattedViews}</div>
                        </div>
                        <div class="flex items-center justify-between mt-3">
                            <div class="flex items-center space-x-2 flex-1 mr-2 cursor-pointer" onclick="openModal('${video.id}')">
                                <div class="w-6 h-6 rounded-full bg-orange-600 flex items-center justify-center font-bold text-[10px] shrink-0">BD</div>
                                <p class="text-xs font-medium text-slate-200 leading-relaxed">${video.caption}</p>
                            </div>
                            <div class="flex items-center space-x-1.5 shrink-0">
                                <button type="button" onclick="event.stopPropagation(); shareVideoPost('${video.id}', '${safeCaption}')" class="bg-slate-800 hover:bg-slate-700 text-cyan-400 w-7 h-7 rounded-full flex items-center justify-center text-xs border border-slate-700">📤</button>
                                <button type="button" onclick="event.stopPropagation(); openModal('${video.id}')" class="bg-red-600 hover:bg-red-700 w-7 h-7 rounded-full flex items-center justify-center text-white text-xs">▶</button>
                            </div>
                        </div>
                    </div>
                `;
                container.appendChild(card);
            });
            localStorage.setItem('bd_video_new_bot_views', JSON.stringify(videoViews));
        }

        function renderPagination() {
            const p = document.getElementById('pagination-container');
            if (totalPages <= 1) { p.classList.add('hidden'); return; }
            p.classList.remove('hidden');
            document.getElementById('page-info').innerText = `${getUiText('pageLabel')} ${currentPage} / ${totalPages}`;
            document.getElementById('prev-btn').innerText = getUiText('prevBtn');
            document.getElementById('next-btn').innerText = getUiText('nextBtn');
            document.getElementById('prev-btn').disabled = isPageLoading || currentPage <= 1;
            document.getElementById('next-btn').disabled = isPageLoading || currentPage >= totalPages;
        }

        async function changePage(direction) {
            if (isPageLoading) return;
            const newPage = currentPage + direction;
            if (newPage >= 1 && newPage <= totalPages) {
                isPageLoading = true; currentPage = newPage; renderPagination();
                window.scrollTo({ top: 0, behavior: 'smooth' });
                try { await fetchVideosFromBackend(newPage); } finally { isPageLoading = false; renderPagination(); }
            }
        }

        function checkAdminAccess() {
            const uid = tg?.initDataUnsafe?.user?.id;
            if (ADMIN_TELEGRAM_IDS.length > 0 && uid && !ADMIN_TELEGRAM_IDS.includes(uid)) return;
            document.getElementById('admin-modal').classList.remove('hidden');
            document.getElementById('admin-login-box').classList.remove('hidden');
            document.getElementById('admin-panel-box').classList.add('hidden');
            document.getElementById('admin-pass').value = '';
        }
        function closeAdminModal() { document.getElementById('admin-modal').classList.add('hidden'); }

        function checkAdminPassword() {
            if (document.getElementById('admin-pass').value === "17906780Ss") {
                document.getElementById('admin-login-box').classList.add('hidden');
                document.getElementById('admin-panel-box').classList.remove('hidden');
                const ch = document.getElementById('target-channel-id');
                if (ch) { ch.value = getSavedChannelId(); ch.onchange = saveChannelInputValue; }
                fetchBotStats();
                renderAdminVideoList();
            } else alert("ভুল পাসওয়ার্ড!");
        }

        async function postVideoToChannel(videoId, btnElement = null) {
            const channelId = saveChannelInputValue();
            const statusEl = document.getElementById('channel-post-status');
            if (!channelId) { alert("চ্যানেল ID দিন!"); return; }
            if (btnElement) { btnElement.disabled = true; btnElement.innerText = "Posting..."; }
            try {
                const res = await fetch(`${API_BASE}/api/post-to-channel`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ video_id: String(videoId), channel_id: channelId }) });
                const data = await res.json();
                if (res.ok && data.status === "success") {
                    if (statusEl) statusEl.innerText = `✅ ${channelId}-এ পোস্ট সফল হয়েছে!`;
                    alert(`✅ ${channelId}-এ পোস্ট পাঠানো হয়েছে!`);
                } else alert(`❌ ${data.message || "পোস্ট পাঠানো যায়নি!"}`);
            } catch (e) { alert("❌ সার্ভারের সাথে সংযোগ করা যায়নি!"); }
            finally { if (btnElement) { btnElement.disabled = false; btnElement.innerText = "Post to Channel"; } }
        }

        async function sendBroadcast() {
            if (isSendingBroadcast) return;
            const photoUrl = normalizeImageInput(document.getElementById('broadcast-photo').value);
            const message = document.getElementById('broadcast-msg').value.trim();
            const statusEl = document.getElementById('broadcast-status');
            const btnEl = document.getElementById('broadcast-send-btn');
            if (!message) { statusEl.innerText = "ঘোষণা লিখুন!"; return; }
            isSendingBroadcast = true;
            if (btnEl) { btnEl.disabled = true; btnEl.innerText = "পাঠানো হচ্ছে..."; }
            try {
                const res = await fetch(`${API_BASE}/api/broadcast`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ message, photo_url: photoUrl, broadcast_id: "bc_" + Date.now() }) });
                const data = await res.json();
                if (res.ok && data.status === "success") {
                    statusEl.innerText = `✅ ${data.sent || 0} জনের কাছে পাঠানো হয়েছে!`;
                    statusEl.className = "text-center text-[11px] mt-1 text-emerald-400";
                    document.getElementById('broadcast-msg').value = '';
                    document.getElementById('broadcast-photo').value = '';
                } else statusEl.innerText = data.message || "ত্রুটি!";
            } catch (e) { statusEl.innerText = "সার্ভারের সাথে সংযোগ যায়নি!"; }
            finally { isSendingBroadcast = false; if (btnEl) { btnEl.disabled = false; btnEl.innerText = "সবার কাছে পাঠান 🚀"; } }
        }

        async function addNewVideo() {
            const thumbList = document.getElementById('inp-thumb').value.trim().split(/[\n,]+/).map(normalizeImageInput).filter(Boolean).slice(0, 5);
            const caption = document.getElementById('inp-caption').value.trim();
            const fileId = document.getElementById('inp-videourl').value.trim();
            const adUrl = document.getElementById('inp-adurl').value.trim();
            const parts = document.getElementById('inp-parts').value.trim();
            if (!fileId) { alert("Telegram Video File ID দিন!"); return; }
            const finalThumbs = thumbList.length ? thumbList : [DEFAULT_THUMB_URL];
            try {
                const res = await fetch(`${API_BASE}/api/save-video`, {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({
                        id: Date.now().toString(), parts: parts || "2 Parts",
                        thumbnail: finalThumbs[0], thumbs: finalThumbs, thumb_link: finalThumbs[0],
                        caption: caption || "নিউ ভিডিও 🔥", file_id: fileId, video_file_id: fileId, ad_link: adUrl
                    })
                });
                const data = await res.json();
                if (res.ok && data.status === "success") {
                    alert("সফলভাবে ভিডিও যুক্ত হয়েছে!");
                    ['inp-thumb', 'inp-caption', 'inp-videourl', 'inp-adurl'].forEach(id => document.getElementById(id).value = '');
                    clearAllPageCaches();
                    await fetchVideosFromBackend(1);
                    await fetchBotStats();
                } else alert("ব্যর্থ: " + (data.message || res.status));
            } catch (e) { alert("সার্ভারের সাথে সংযোগ যায়নি!"); }
        }

        function renderAdminVideoList() {
            const listContainer = document.getElementById('admin-video-list');
            listContainer.innerHTML = '';
            if (!videosData.length) { listContainer.innerHTML = `<p class="text-[11px] text-slate-500">কোনো ভিডিও নেই।</p>`; return; }
            videosData.forEach(video => {
                const thumbs = parseThumbList(video);
                const cached = imageUrlCache[thumbs[0]]?.url;
                const listImg = (thumbs[0]?.startsWith("http")) ? thumbs[0] : (cached || DEFAULT_THUMB_URL);
                const item = document.createElement('div');
                item.className = "flex items-center justify-between bg-slate-900 p-2 rounded-lg border border-slate-800 gap-2";
                item.innerHTML = `
                    <div class="flex items-center space-x-2 overflow-hidden flex-1">
                        <img src="${listImg}" class="w-8 h-8 rounded object-cover shrink-0" onerror="this.src='${DEFAULT_THUMB_URL}'">
                        <p class="text-[11px] text-slate-300 truncate">${video._originalCaption || video.caption}</p>
                    </div>
                    <div class="flex items-center space-x-1 shrink-0">
                        <button type="button" onclick="postVideoToChannel('${video.id}', this)" class="bg-cyan-600 hover:bg-cyan-700 text-white px-2 py-1 rounded text-[10px]">Post to Channel</button>
                        <button type="button" onclick="deleteVideo('${video.id}')" class="bg-red-600 hover:bg-red-700 text-white px-2 py-1 rounded text-[10px]">ডিলিট</button>
                    </div>
                `;
                listContainer.appendChild(item);
            });
        }

        async function deleteVideo(id) {
            if (!confirm("ডিলিট করতে চান?")) return;
            try {
                const res = await fetch(`${API_BASE}/api/delete-video/${encodeURIComponent(id)}`, { method: 'DELETE' });
                const data = await res.json();
                if (res.ok && data.status === "success") {
                    videosData = videosData.filter(v => String(v.id) !== String(id));
                    clearAllPageCaches();
                    await renderVideos(false);
                    renderAdminVideoList();
                    await fetchBotStats();
                }
            } catch (e) { alert("ডিলিট করা যায়নি!"); }
        }

        function openModal(id) {
            applyStaticTranslations();
            currentUnlockedVideoId = id;
            videoViews[id] = (videoViews[id] !== undefined) ? videoViews[id] + 1 : 300;
            localStorage.setItem('bd_video_new_bot_views', JSON.stringify(videoViews));
            const video = videosData.find(v => String(v.id) === String(id));
            currentAdUrl = (video?.ad_link || "").trim() || `https://t.me/${BOT_USERNAME}?start=${id}`;
            document.getElementById('modal-content').innerHTML = `
                <button onclick="openAdTimerModal()" class="w-full bg-slate-800 hover:bg-slate-700 border border-slate-600 p-3 rounded-xl flex items-center justify-between text-xs text-white transition">
                    <span>📥 ${getUiText('partBtn')}</span>
                    <span class="bg-emerald-600/30 text-emerald-400 p-1 rounded">🔒</span>
                </button>
            `;
            document.getElementById('unlock-modal').classList.remove('hidden');
        }

        function closeModal() { document.getElementById('unlock-modal').classList.add('hidden'); }
        function openAdTimerModal() {
            applyStaticTranslations();
            document.getElementById('unlock-modal').classList.add('hidden');
            document.getElementById('ad-link-btn').href = currentAdUrl;
            document.getElementById('timer-status').innerText = getUiText('adWaitStatus');
            document.getElementById('ad-timer-modal').classList.remove('hidden');
        }

        function startAdTimer() {
            window.open(currentAdUrl, '_blank');
            adStartTime = Date.now(); isWaitingForAd = true;
            let timeLeft = 10;
            const statusBox = document.getElementById('timer-status');
            if (timerInterval) clearInterval(timerInterval);
            timerInterval = setInterval(() => {
                timeLeft--;
                statusBox.innerText = timeLeft > 0 ? getUiText('adCountdown', { sec: timeLeft }) : getUiText('adDone');
                if (timeLeft <= 0) clearInterval(timerInterval);
            }, 1000);
        }

        document.addEventListener("visibilitychange", () => {
            if (!document.hidden && isWaitingForAd) {
                const elapsed = (Date.now() - adStartTime) / 1000;
                if (timerInterval) clearInterval(timerInterval);
                isWaitingForAd = false;
                document.getElementById('ad-timer-modal').classList.add('hidden');
                if (elapsed < 10) { alert(getUiText('adShortAlert')); document.getElementById('unlock-modal').classList.remove('hidden'); }
                else document.getElementById('success-modal').classList.remove('hidden');
            }
        });

        function closeAdModalEarly() { if (timerInterval) clearInterval(timerInterval); isWaitingForAd = false; document.getElementById('ad-timer-modal').classList.add('hidden'); }
        function closeSuccessModal() { document.getElementById('success-modal').classList.add('hidden'); }

        function sendToTelegramInbox() {
            const videoId = currentUnlockedVideoId || (videosData[0]?.id ?? "");
            const targetUrl = `https://t.me/${BOT_USERNAME}?start=${videoId}`;
            ['success-modal', 'unlock-modal', 'ad-timer-modal'].forEach(id => document.getElementById(id).classList.add('hidden'));
            if (tg?.openTelegramLink) { tg.openTelegramLink(targetUrl); tg.close(); }
            else window.location.href = targetUrl;
        }
    </script>
</body>
</html>
