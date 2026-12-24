import json
import os
import threading
import time
import urllib.parse
from datetime import datetime, timedelta
from pathlib import Path
import telebot
from telebot import types
from flask import Flask, request, jsonify
from flask_cors import CORS

try:
    from pymongo import MongoClient
except Exception:
    MongoClient = None

try:
    from deep_translator import GoogleTranslator
except Exception:
    GoogleTranslator = None

app = Flask(__name__)
CORS(app)

BOT_TOKEN = os.environ.get("BOT_TOKEN", "9154423566:AAFgRc_9aSNXg_BcbXA3a8mMURDQBMDADpg")
BOT_USERNAME = os.environ.get("BOT_USERNAME", "bd_video_new_bot").lstrip("@")
ADMIN_TELEGRAM_IDS = [5449404721, 8326665891]
WEB_APP_URL = os.environ.get("WEB_APP_URL", "https://sobujvai770.github.io/My-_ideo_bot-/")

bot = telebot.TeleBot(BOT_TOKEN, threaded=True, num_threads=16)

# Optional MongoDB with local JSON fallback (for GitHub + Render without Atlas)
MONGO_URI = os.environ.get("MONGO_URI", "").strip()
DATA_FILE = Path(os.environ.get("LOCAL_DB_PATH", "local_bot_data.json"))
_FILE_LOCK = threading.Lock()

use_mongo = False
videos_collection = None
users_collection = None
broadcast_logs_collection = None
channel_settings_collection = None

if MONGO_URI and MongoClient is not None:
    try:
        client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000, connectTimeoutMS=5000)
        client.admin.command("ping")
        db = client["my_video_bot_db"]
        videos_collection = db["videos"]
        users_collection = db["users"]
        broadcast_logs_collection = db["broadcast_logs"]
        channel_settings_collection = db["channel_settings"]
        use_mongo = True
    except Exception as e:
        print(f"MongoDB disabled, using local fallback: {e}")


def _load_local_db():
    with _FILE_LOCK:
        if not DATA_FILE.exists():
            return {"videos": [], "users": {}, "broadcast_logs": {}, "channel_settings": {}}
        try:
            return json.loads(DATA_FILE.read_text(encoding="utf-8"))
        except Exception:
            return {"videos": [], "users": {}, "broadcast_logs": {}, "channel_settings": {}}


def _save_local_db(data):
    with _FILE_LOCK:
        DATA_FILE.write_text(json.dumps(data, ensure_ascii=False, default=str), encoding="utf-8")


DEFAULT_THUMB_URL = "https://files.catbox.moe/ltjvrt.png"

SUPPORTED_LANGS = {
    "bn": "🇧🇩 বাংলা",
    "en": "🇺🇸 English",
    "ru": "🇷🇺 Русский",
    "ko": "🇰🇷 한국어",
}
DEFAULT_LANG = "bn"

UI_TEXT = {
    "bn": {
        "choose_lang": "🌐 স্বাগতম! অনুগ্রহ করে আপনার পছন্দের ভাষা সিলেক্ট করুন:\n\nআপনি যে ভাষা সিলেক্ট করবেন, বটের সমস্ত লেখা ও ভিডিওর ক্যাপশন সেই ভাষায় থাকবে।",
        "lang_saved": "✅ আপনার ভাষা **বাংলা** হিসেবে সেভ করা হয়েছে।",
        "welcome": (
            "🔥 স্বাগতম প্রিমিয়াম এক্সক্লুসিভ জোনে! 🔥\n\n"
            "🤫 আপনার কাঙ্ক্ষিত ভিডিওগুলোর আনলিমিটেড অ্যাক্সেস এখন আপনার হাতের মুঠোয়!\n\n"
            "👇 দেরি না করে নিচের মেনু থেকে অ্যাপটি ওপেন করুন! 👇"
        ),
        "watch_web_app": "🎬 Watch Now (Web App)",
        "change_lang": "🌐 ভাষা পরিবর্তন (Language)",
        "watch_full_ad": "🎬 Watch Full Video / Sponsor",
        "main_channel": "📢 Main Channel",
        "channel_alert": "📢 এটি আমাদের অফিসিয়াল চ্যানেল!",
        "auto_delete_note": "⏳ ১৫ মিনিট পর আপনার ইনবক্স থেকে ভিডিওটি অটোমেটিক ডিলিট হয়ে যাবে।",
        "default_caption": "🔥 প্রিমিয়াম ভিডিও!",
        "send_err": "⚠️ ভিডিও পাঠাতে সমস্যা হয়েছে: {err}",
        "not_found": "⚠️ দুঃখিত! এই ভিডিওটির ডেটা সার্ভারে পাওয়া যায়নি।",
        "invalid_lang": "⚠️ ভুল ভাষা নির্বাচন করা হয়েছে।",
    },
    "en": {
        "choose_lang": "🌐 Welcome! Please select your preferred language:\n\nAll bot messages, buttons, and video captions will stay in the language you choose.",
        "lang_saved": "✅ Your language has been set to **English**.",
        "welcome": (
            "🔥 Welcome to the Premium Exclusive Zone! 🔥\n\n"
            "🤫 Unlimited access to your desired videos is now right at your fingertips!\n\n"
            "👇 Open the app from the menu below without delay! 👇"
        ),
        "watch_web_app": "🎬 Watch Now (Web App)",
        "change_lang": "🌐 Change Language",
        "watch_full_ad": "🎬 Watch Full Video / Sponsor",
        "main_channel": "📢 Main Channel",
        "channel_alert": "📢 This is our official channel!",
        "auto_delete_note": "⏳ This video will be automatically deleted from your inbox after 15 minutes.",
        "default_caption": "🔥 Premium Video!",
        "send_err": "⚠️ Failed to send video: {err}",
        "not_found": "⚠️ Sorry! Data for this video was not found on the server.",
        "invalid_lang": "⚠️ Invalid language selection.",
    },
    "ru": {
        "choose_lang": "🌐 Добро пожаловать! Выберите предпочитаемый язык:\n\nВсе сообщения, кнопки и подписи к видео в боте будут на выбранном вами языке.",
        "lang_saved": "✅ Язык изменён на **Русский**.",
        "welcome": (
            "🔥 Добро пожаловать в премиум-зону! 🔥\n\n"
            "🤫 Неограниченный доступ к нужным видео теперь всегда под рукой!\n\n"
            "👇 Откройте приложение через меню ниже! 👇"
        ),
        "watch_web_app": "🎬 Watch Now (Web App)",
        "change_lang": "🌐 Сменить язык",
        "watch_full_ad": "🎬 Watch Full Video / Sponsor",
        "main_channel": "📢 Main Channel",
        "channel_alert": "📢 Это наш официальный канал!",
        "auto_delete_note": "⏳ Через 15 минут видео будет автоматически удалено из вашего чата.",
        "default_caption": "🔥 Премиум-видео!",
        "send_err": "⚠️ Не удалось отправить видео: {err}",
        "not_found": "⚠️ Извините! Данные этого видео не найдены на сервере.",
        "invalid_lang": "⚠️ Неверный выбор языка.",
    },
    "ko": {
        "choose_lang": "🌐 환영합니다! 선호하는 언어를 선택해 주세요:\n\n선택한 언어로 봇의 모든 안내와 영상 캡션이 동일하게 표시됩니다.",
        "lang_saved": "✅ 언어가 **한국어**로 설정되었습니다.",
        "welcome": (
            "🔥 프리미엄 전용 공간에 오신 것을 환영합니다! 🔥\n\n"
            "🤫 원하는 영상들을 이제 언제든 제한 없이 만나보세요!\n\n"
            "👇 아래 메뉴에서 앱을 바로 열어보세요! 👇"
        ),
        "watch_web_app": "🎬 Watch Now (Web App)",
        "change_lang": "🌐 언어 변경",
        "watch_full_ad": "🎬 Watch Full Video / Sponsor",
        "main_channel": "📢 Main Channel",
        "channel_alert": "📢 공식 채널입니다!",
        "auto_delete_note": "⏳ 15분 후에 받은 메시지함에서 영상이 자동으로 삭제됩니다.",
        "default_caption": "🔥 프리미엄 영상!",
        "send_err": "⚠️ 영상 전송 중 오류가 발생했습니다: {err}",
        "not_found": "⚠️ 죄송합니다! 서버에서 해당 영상 데이터를 찾을 수 없습니다.",
        "invalid_lang": "⚠️ 잘못된 언어 선택입니다.",
    },
}

_CAPTION_MEM_CACHE = {}
_IMAGE_URL_CACHE = {}
_BROADCAST_LOCK = threading.Lock()
_ACTIVE_BROADCAST_KEYS = set()


def get_lang(lang_code):
    return lang_code if lang_code in SUPPORTED_LANGS else DEFAULT_LANG


def tr(lang_code, key, **kwargs):
    lang = get_lang(lang_code)
    text = UI_TEXT.get(lang, UI_TEXT[DEFAULT_LANG]).get(key, "")
    return text.format(**kwargs) if kwargs else text


def db_touch_user(user_id, lang=None):
    uid_str = str(user_id)
    now_iso = datetime.utcnow().isoformat()
    if use_mongo:
        update_doc = {"$set": {"user_id": int(user_id), "last_active": datetime.utcnow()}}
        if lang in SUPPORTED_LANGS:
            update_doc["$set"]["lang"] = lang
        users_collection.update_one({"user_id": int(user_id)}, update_doc, upsert=True)
        return
    data = _load_local_db()
    row = data["users"].get(uid_str, {"user_id": int(user_id)})
    row["last_active"] = now_iso
    if lang in SUPPORTED_LANGS:
        row["lang"] = lang
    data["users"][uid_str] = row
    _save_local_db(data)


def get_user_lang(user_id):
    if use_mongo:
        doc = users_collection.find_one({"user_id": int(user_id)}, {"lang": 1})
        if doc and doc.get("lang") in SUPPORTED_LANGS:
            return doc["lang"]
        return None
    data = _load_local_db()
    row = data["users"].get(str(user_id)) or {}
    return row.get("lang") if row.get("lang") in SUPPORTED_LANGS else None


def set_user_lang(user_id, lang_code):
    lang = get_lang(lang_code)
    db_touch_user(user_id, lang=lang)
    return lang


def db_save_video(video_doc):
    if use_mongo:
        videos_collection.update_one({"id": video_doc["id"]}, {"$set": video_doc}, upsert=True)
        return
    data = _load_local_db()
    videos = [v for v in data["videos"] if str(v.get("id")) != str(video_doc["id"])]
    videos.insert(0, video_doc)
    data["videos"] = videos
    _save_local_db(data)


def db_get_video(vid_key):
    if use_mongo:
        return (
            videos_collection.find_one({"id": vid_key})
            or videos_collection.find_one({"video_file_id": vid_key})
            or videos_collection.find_one({"file_id": vid_key})
        )
    data = _load_local_db()
    for v in data["videos"]:
        if vid_key in (str(v.get("id")), str(v.get("video_file_id")), str(v.get("file_id"))):
            return v
    return None


def db_list_videos():
    if use_mongo:
        return list(videos_collection.find({}, {"_id": 0}).sort("_id", -1))
    return list(_load_local_db()["videos"])


def db_delete_video(video_id):
    if use_mongo:
        res = videos_collection.delete_one({"id": video_id})
        if res.deleted_count == 0 and video_id.isdigit():
            res = videos_collection.delete_one({"id": int(video_id)})
        return res.deleted_count > 0
    data = _load_local_db()
    before = len(data["videos"])
    data["videos"] = [v for v in data["videos"] if str(v.get("id")) != str(video_id)]
    _save_local_db(data)
    return len(data["videos"]) < before


def db_all_user_ids():
    if use_mongo:
        return users_collection.distinct("user_id")
    return [int(k) for k in _load_local_db()["users"].keys() if str(k).isdigit()]


def db_stats():
    now = datetime.utcnow()
    ten_min_ago = now - timedelta(minutes=10)
    if use_mongo:
        total_users = len(users_collection.distinct("user_id"))
        total_videos = videos_collection.count_documents({})
        live_users = len(users_collection.distinct("user_id", {"last_active": {"$gte": ten_min_ago}}))
        return total_users, live_users, total_videos
    data = _load_local_db()
    users = data["users"].values()
    live_count = 0
    for u in users:
        try:
            dt = datetime.fromisoformat(str(u.get("last_active", "")))
            if dt >= ten_min_ago:
                live_count += 1
        except Exception:
            pass
    return len(data["users"]), live_count, len(data["videos"])


def get_localized_video_caption(video_doc, lang_code):
    lang = get_lang(lang_code)
    raw_caption = (video_doc or {}).get("caption") or tr(lang, "default_caption")
    if lang == "bn":
        return raw_caption
    cached_map = (video_doc or {}).get("translated_captions") or {}
    if lang in cached_map and cached_map[lang]:
        return cached_map[lang]
    mem_key = f"{lang}:{raw_caption}"
    if mem_key in _CAPTION_MEM_CACHE:
        return _CAPTION_MEM_CACHE[mem_key]
    if GoogleTranslator is None:
        return raw_caption
    try:
        translated = GoogleTranslator(source="auto", target=lang).translate(raw_caption)
        if translated and translated.strip():
            final_caption = translated.strip()
            _CAPTION_MEM_CACHE[mem_key] = final_caption
            return final_caption
    except Exception:
        pass
    return raw_caption


def normalize_url_or_id(raw_val):
    s = str(raw_val or "").strip()
    if s.startswith(("http://", "https://")):
        return s
    if s.startswith(("t.me/", "www.", "files.catbox.moe/")):
        return "https://" + s.lstrip("/")
    return s


def resolve_media_input(media_val, fallback_url=DEFAULT_THUMB_URL):
    raw = normalize_url_or_id(media_val)
    if not raw:
        return fallback_url
    if raw.startswith(("http://", "https://")):
        return raw
    if raw in _IMAGE_URL_CACHE:
        return _IMAGE_URL_CACHE[raw]
    try:
        file_info = bot.get_file(raw)
        if file_info and getattr(file_info, "file_path", None):
            resolved = f"https://api.telegram.org/file/bot{BOT_TOKEN}/{file_info.file_path}"
            _IMAGE_URL_CACHE[raw] = resolved
            return resolved
    except Exception:
        pass
    return raw


def _extract_thumbs_list(req_data, video_doc=None):
    raw_list = (req_data or {}).get("thumbs")
    if isinstance(raw_list, list) and raw_list:
        cleaned = [normalize_url_or_id(x) for x in raw_list if str(x or "").strip()]
        if cleaned:
            return cleaned[:5]
    raw_single = (
        (req_data or {}).get("thumb_link")
        or (req_data or {}).get("thumbnail")
        or (video_doc or {}).get("thumb_link")
        or (video_doc or {}).get("thumbnail")
        or ""
    )
    parts = [normalize_url_or_id(p) for p in str(raw_single).replace("\n", ",").split(",") if p.strip()]
    return parts[:5] if parts else [DEFAULT_THUMB_URL]


def normalize_target_chat(raw_chat):
    s = str(raw_chat or "").strip()
    if not s:
        return ""
    if s.startswith(("https://", "http://")):
        parsed = urllib.parse.urlparse(s)
        path = (parsed.path or "").strip("/")
        if path.startswith("c/"):
            parts = path.split("/")
            if len(parts) >= 2 and parts[1].isdigit():
                return int(f"-100{parts[1]}")
        if path and not path.startswith("+"):
            return "@" + path.split("/")[0].lstrip("@")
    if s.startswith("@"):
        return "@" + s[1:].strip()
    if s.lstrip("-").isdigit():
        num_val = int(s)
        return int(f"-100{num_val}") if num_val > 0 and len(s) >= 10 else num_val
    return "@" + s.lstrip("@")


def prepare_and_verify_chat(raw_target):
    normalized = normalize_target_chat(raw_target)
    if not normalized:
        raise ValueError("চ্যানেল বা গ্রুপের @username, t.me লিংক অথবা Chat ID দিন!")
    chat_obj = bot.get_chat(normalized)
    return getattr(chat_obj, "id", normalized), chat_obj


def build_language_keyboard():
    markup = types.InlineKeyboardMarkup(row_width=2)
    buttons = [types.InlineKeyboardButton(label, callback_data=f"set_lang:{code}") for code, label in SUPPORTED_LANGS.items()]
    markup.add(*buttons)
    return markup


def build_main_menu_keyboard(lang_code):
    lang = get_lang(lang_code)
    web_app_url_with_lang = f"{WEB_APP_URL}?lang={lang}"
    markup = types.InlineKeyboardMarkup(row_width=1)
    markup.add(types.InlineKeyboardButton(tr(lang, "watch_web_app"), web_app=types.WebAppInfo(url=web_app_url_with_lang)))
    markup.add(types.InlineKeyboardButton(tr(lang, "change_lang"), callback_data="change_lang_menu"))
    return markup


def _run_unique_broadcast(broadcast_text, photo_input, broadcast_id):
    dedup_key = f"{broadcast_id}:{broadcast_text.strip()}"
    with _BROADCAST_LOCK:
        if dedup_key in _ACTIVE_BROADCAST_KEYS:
            return 0, 0
        _ACTIVE_BROADCAST_KEYS.add(dedup_key)
    try:
        unique_uids = []
        seen = set()
        for raw_uid in db_all_user_ids():
            try:
                uid = int(raw_uid)
                if uid not in seen:
                    seen.add(uid)
                    unique_uids.append(uid)
            except Exception:
                pass
        sent = 0
        failed = 0
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("🎬 Open Video / Watch Now", web_app=types.WebAppInfo(url=WEB_APP_URL)))
        for uid in unique_uids:
            try:
                clean_photo = normalize_url_or_id(photo_input)
                if clean_photo:
                    bot.send_photo(uid, photo=clean_photo, caption=broadcast_text, reply_markup=markup)
                else:
                    bot.send_message(uid, broadcast_text, reply_markup=markup)
                sent += 1
                time.sleep(0.03)
            except Exception:
                failed += 1
        return sent, failed
    finally:
        with _BROADCAST_LOCK:
            _ACTIVE_BROADCAST_KEYS.discard(dedup_key)


def deliver_video_to_user(chat_id, user_lang, vid_key):
    lang = get_lang(user_lang)
    v_data = db_get_video(vid_key)
    if not v_data:
        bot.send_message(chat_id, tr(lang, "not_found"))
        return

    localized_caption = get_localized_video_caption(v_data, lang)
    full_caption = f"{localized_caption}\n\n{tr(lang, 'auto_delete_note')}"

    markup = types.InlineKeyboardMarkup()
    markup.row(types.InlineKeyboardButton(tr(lang, "watch_web_app"), web_app=types.WebAppInfo(url=f"{WEB_APP_URL}?lang={lang}&video={vid_key}")))
    markup.row(types.InlineKeyboardButton(tr(lang, "main_channel"), callback_data="main_channel_info"))

    try:
        file_to_send = v_data.get("video_file_id") or v_data.get("file_id")
        sent_msg = bot.send_video(chat_id, file_to_send, caption=full_caption, reply_markup=markup)

        def delete_later(target_chat_id, msg_id):
            time.sleep(900)
            try:
                bot.delete_message(target_chat_id, msg_id)
            except Exception:
                pass

        threading.Thread(target=delete_later, args=(chat_id, sent_msg.message_id), daemon=True).start()
    except Exception as e:
        bot.send_message(chat_id, tr(lang, "send_err", err=str(e)))


@app.route("/")
def home():
    return "BD Video Bot API is running!"


@app.route("/api/bot-stats", methods=["GET"])
def bot_stats():
    total_users, live_users, total_videos = db_stats()
    res = jsonify({"total_users": total_users, "live_users": live_users, "total_videos": total_videos})
    res.headers.add("Access-Control-Allow-Origin", "*")
    return res, 200


@app.route("/api/get-videos", methods=["GET"])
def get_videos():
    page = int(request.args.get("page", 1))
    req_lang = get_lang(request.args.get("lang", "bn"))
    per_page = 20
    all_videos = db_list_videos()
    total_videos = len(all_videos)
    total_pages = (total_videos + per_page - 1) // per_page if total_videos > 0 else 1
    start = (page - 1) * per_page
    end = start + per_page
    current_videos = []
    for v in all_videos[start:end]:
        v_copy = dict(v)
        v_copy["caption"] = get_localized_video_caption(v_copy, req_lang)
        current_videos.append(v_copy)
    res = jsonify({
        "videos": current_videos,
        "current_page": page,
        "total_pages": total_pages,
        "total_videos": total_videos,
        "lang": req_lang,
    })
    res.headers.add("Access-Control-Allow-Origin", "*")
    return res, 200


@app.route("/api/set-user-lang", methods=["POST", "OPTIONS"])
def api_set_user_lang():
    if request.method == "OPTIONS":
        r = jsonify({"status": "OK"})
        r.headers.add("Access-Control-Allow-Origin", "*")
        r.headers.add("Access-Control-Allow-Headers", "Content-Type")
        r.headers.add("Access-Control-Allow-Methods", "POST")
        return r
    req_data = request.get_json(silent=True) or {}
    raw_uid = req_data.get("user_id")
    lang_code = str(req_data.get("lang") or "").strip().lower()
    if not raw_uid or lang_code not in SUPPORTED_LANGS:
        r = jsonify({"status": "error", "message": "Invalid user_id or lang"})
        r.headers.add("Access-Control-Allow-Origin", "*")
        return r, 400
    saved = set_user_lang(int(raw_uid), lang_code)
    r = jsonify({"status": "success", "user_id": int(raw_uid), "lang": saved})
    r.headers.add("Access-Control-Allow-Origin", "*")
    return r, 200


@app.route("/api/save-video", methods=["POST", "OPTIONS"])
def save_video():
    if request.method == "OPTIONS":
        r = jsonify({"status": "OK"})
        r.headers.add("Access-Control-Allow-Origin", "*")
        r.headers.add("Access-Control-Allow-Headers", "Content-Type")
        r.headers.add("Access-Control-Allow-Methods", "POST, DELETE")
        return r
    req_data = request.get_json(silent=True) or {}
    video_id = str(req_data.get("id") or int(time.time() * 1000)).strip()
    file_id = str(req_data.get("file_id") or req_data.get("video_file_id") or "").strip()
    if not file_id:
        r = jsonify({"status": "error", "message": "Telegram Video File ID দিন!"})
        r.headers.add("Access-Control-Allow-Origin", "*")
        return r, 400
    thumbs_list = _extract_thumbs_list(req_data)
    doc = {
        "id": video_id,
        "file_id": file_id,
        "video_file_id": file_id,
        "caption": str(req_data.get("caption") or "🔥 প্রিমিয়াম ভিডিও!").strip(),
        "thumb_link": thumbs_list[0],
        "thumbs": thumbs_list,
        "parts": str(req_data.get("parts") or "2 Parts").strip(),
        "created_at": datetime.utcnow().isoformat(),
    }
    db_save_video(doc)
    r = jsonify({"status": "success", "id": video_id, "message": "Video saved!"})
    r.headers.add("Access-Control-Allow-Origin", "*")
    return r, 200


@app.route("/api/delete-video/<path:video_id>", methods=["DELETE", "OPTIONS"])
def delete_video(video_id):
    if request.method == "OPTIONS":
        r = jsonify({"status": "OK"})
        r.headers.add("Access-Control-Allow-Origin", "*")
        r.headers.add("Access-Control-Allow-Headers", "Content-Type")
        r.headers.add("Access-Control-Allow-Methods", "DELETE, OPTIONS")
        return r
    clean_id = urllib.parse.unquote(str(video_id or "")).strip()
    ok = db_delete_video(clean_id)
    r = jsonify({"status": "success" if ok else "error", "message": "Deleted" if ok else "Not found"})
    r.headers.add("Access-Control-Allow-Origin", "*")
    return r, 200


@app.route("/api/broadcast", methods=["POST", "OPTIONS"])
def broadcast_api():
    if request.method == "OPTIONS":
        r = jsonify({"status": "OK"})
        r.headers.add("Access-Control-Allow-Origin", "*")
        r.headers.add("Access-Control-Allow-Headers", "Content-Type")
        r.headers.add("Access-Control-Allow-Methods", "POST")
        return r
    req_data = request.get_json(silent=True) or {}
    msg = str(req_data.get("message") or "").strip()
    if not msg:
        r = jsonify({"status": "error", "message": "Message is required!"})
        r.headers.add("Access-Control-Allow-Origin", "*")
        return r, 400
    sent, failed = _run_unique_broadcast(msg, str(req_data.get("photo_url") or ""), str(req_data.get("broadcast_id") or int(time.time())))
    r = jsonify({"status": "success", "sent": sent, "failed": failed})
    r.headers.add("Access-Control-Allow-Origin", "*")
    return r, 200


@app.route("/api/post-to-channel", methods=["POST", "OPTIONS"])
def post_to_channel():
    if request.method == "OPTIONS":
        r = jsonify({"status": "OK"})
        r.headers.add("Access-Control-Allow-Origin", "*")
        r.headers.add("Access-Control-Allow-Headers", "Content-Type")
        r.headers.add("Access-Control-Allow-Methods", "POST")
        return r
    req_data = request.get_json(silent=True) or {}
    video_id = str(req_data.get("video_id") or "").strip()
    raw_target = req_data.get("channel_id") or os.environ.get("CHANNEL_ID") or ""
    if not video_id:
        r = jsonify({"status": "error", "message": "Video ID is required!"})
        r.headers.add("Access-Control-Allow-Origin", "*")
        return r, 400
    try:
        resolved_chat_id, _ = prepare_and_verify_chat(raw_target)
        v_doc = db_get_video(video_id) or {}
        caption = str(req_data.get("caption") or v_doc.get("caption") or "🔥 প্রিমিয়াম ভিডিও!").strip()
        photo = resolve_media_input(_extract_thumbs_list(req_data, v_doc)[0], DEFAULT_THUMB_URL)
        deep_link = f"https://t.me/{BOT_USERNAME}?startapp={video_id}"
        markup = types.InlineKeyboardMarkup()
        markup.row(types.InlineKeyboardButton("🎬 Watch Now", url=deep_link))
        bot.send_photo(resolved_chat_id, photo=photo, caption=caption, reply_markup=markup)
        r = jsonify({"status": "success", "message": f"{resolved_chat_id}-এ পোস্ট পাঠানো হয়েছে!"})
        r.headers.add("Access-Control-Allow-Origin", "*")
        return r, 200
    except Exception as e:
        r = jsonify({"status": "error", "message": str(e)})
        r.headers.add("Access-Control-Allow-Origin", "*")
        return r, 500


@app.route("/api/get-image/<path:file_id>", methods=["GET"])
def get_telegram_image(file_id):
    clean_fid = normalize_url_or_id(urllib.parse.unquote(str(file_id or "")).strip())
    url = resolve_media_input(clean_fid, DEFAULT_THUMB_URL)
    r = jsonify({"status": "success", "url": url})
    r.headers.add("Access-Control-Allow-Origin", "*")
    return r, 200


@bot.message_handler(commands=["start"])
def send_welcome(message):
    user_id = message.from_user.id
    parts = message.text.split()
    vid_key = str(parts[1]).strip() if len(parts) > 1 else None
    db_touch_user(user_id)
    saved_lang = get_user_lang(user_id)

    if not saved_lang:
        prompt = tr(DEFAULT_LANG, "choose_lang")
        if vid_key:
            prompt += f"\n\n⏳ [vid:{vid_key}]"
        bot.send_message(message.chat.id, prompt, reply_markup=build_language_keyboard())
        return

    if vid_key:
        deliver_video_to_user(message.chat.id, saved_lang, vid_key)
        return

    bot.send_message(message.chat.id, tr(saved_lang, "welcome"), reply_markup=build_main_menu_keyboard(saved_lang))


@bot.message_handler(content_types=["web_app_data"])
def handle_webapp_unlock(message):
    user_id = message.from_user.id
    lang = get_user_lang(user_id) or DEFAULT_LANG
    try:
        payload = json.loads(message.web_app_data.data or "{}")
    except Exception:
        payload = {}

    if payload.get("action") == "unlock_video" and payload.get("unlocked"):
        vid_key = str(payload.get("video_id") or "").strip()
        if vid_key:
            deliver_video_to_user(message.chat.id, lang, vid_key)
        else:
            bot.send_message(message.chat.id, tr(lang, "not_found"))


@bot.callback_query_handler(func=lambda call: call.data == "change_lang_menu")
def callback_change_lang_menu(call):
    current_lang = get_user_lang(call.from_user.id) or DEFAULT_LANG
    bot.answer_callback_query(call.id)
    bot.edit_message_text(tr(current_lang, "choose_lang"), call.message.chat.id, call.message.message_id, reply_markup=build_language_keyboard())


@bot.callback_query_handler(func=lambda call: call.data.startswith("set_lang:"))
def callback_set_lang(call):
    chosen = call.data.split(":", 1)[1].strip()
    if chosen not in SUPPORTED_LANGS:
        bot.answer_callback_query(call.id, tr(DEFAULT_LANG, "invalid_lang"), show_alert=True)
        return
    saved_lang = set_user_lang(call.from_user.id, chosen)
    msg_text = (call.message.text or "") + "\n" + (call.message.caption or "")
    pending_vid_key = None
    if "[vid:" in msg_text and "]" in msg_text:
        s_idx = msg_text.index("[vid:") + 5
        e_idx = msg_text.index("]", s_idx)
        pending_vid_key = msg_text[s_idx:e_idx].strip()

    bot.answer_callback_query(call.id, tr(saved_lang, "lang_saved"))
    bot.send_message(call.message.chat.id, f"{tr(saved_lang, 'lang_saved')}\n\n{tr(saved_lang, 'welcome')}", reply_markup=build_main_menu_keyboard(saved_lang))
    if pending_vid_key:
        deliver_video_to_user(call.message.chat.id, saved_lang, pending_vid_key)


@bot.message_handler(commands=["broadcast"])
def broadcast_message(message):
    if message.from_user.id not in ADMIN_TELEGRAM_IDS:
        bot.reply_to(message, "⚠️ আপনার ব্রডকাস্ট করার অনুমতি নেই!")
        return
    parts = message.text.split(maxsplit=1)
    if len(parts) < 2 or not parts[1].strip():
        bot.reply_to(message, "⚠️ ব্যবহার: `/broadcast ঘোষণা`", parse_mode="Markdown")
        return
    sent, failed = _run_unique_broadcast(parts[1].strip(), "", f"cmd_{message.chat.id}_{message.message_id}")
    bot.reply_to(message, f"✅ ব্রডকাস্ট সম্পন্ন!\nসফল: {sent} জন | ব্যর্থ: {failed} জন")


@bot.callback_query_handler(func=lambda call: call.data == "main_channel_info")
def callback_main_channel(call):
    lang = get_user_lang(call.from_user.id) or DEFAULT_LANG
    bot.answer_callback_query(call.id, tr(lang, "channel_alert"), show_alert=True)


@bot.message_handler(content_types=["video", "document", "photo"])
def get_file_id(message):
    file_id = None
    label = "ফাইল"
    if message.video:
        file_id, label = message.video.file_id, "ভিডিওর"
    elif message.document and "video" in (message.document.mime_type or ""):
        file_id, label = message.document.file_id, "ভিডিওর"
    elif message.photo:
        file_id, label = message.photo[-1].file_id, "ছবির (Thumbnail)"
    if file_id:
        bot.reply_to(message, f"✅ এই {label} File ID:\n\n`{file_id}`", parse_mode="Markdown")


def run_web():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)


def run_bot():
    while True:
        try:
            bot.infinity_polling(skip_pending=True, timeout=30, long_polling_timeout=20)
        except Exception as e:
            print(f"Polling error: {e}")
            time.sleep(2)


if __name__ == "__main__":
    threading.Thread(target=run_web, daemon=True).start()
    run_bot()
