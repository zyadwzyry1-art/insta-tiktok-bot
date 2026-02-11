import os
from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton
import yt_dlp

API_ID = 36955891
API_HASH = "1b5293bd4087bae921735bb8dfc63e33"
BOT_TOKEN = "حط_التوكن_الجديد_هنا"

app = Client("mybot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

# تخزين ملفات الصوت مؤقتاً
user_audio = {}

@app.on_message(filters.text & filters.private)
async def download(client, message):
    url = message.text.strip()

    if not url.startswith("http"):
        await message.reply("❌ ابعت رابط صحيح يبدأ بـ https://")
        return

    await message.reply("⏳ جاري التحميل...")

    ydl_opts = {
        'format': 'best',
        'outtmpl': '%(id)s.%(ext)s',
        'quiet': True
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info)

        # استخراج الصوت
        audio_filename = f"{info['id']}.mp3"
        os.system(f'ffmpeg -i "{filename}" -q:a 0 -map a "{audio_filename}" -y')

        # حفظ اسم الصوت
        user_audio[message.from_user.id] = audio_filename

        # زر تحميل الصوت
        keyboard = InlineKeyboardMarkup(
            [[InlineKeyboardButton("تحميل الصوت 🎵", callback_data="audio")]]
        )

        await message.reply_video(
            filename,
            caption="زياد بيقلك صلي علي النبي 🌺",
            reply_markup=keyboard
        )

        os.remove(filename)

    except Exception:
        await message.reply("❌ الرابط غير مدعوم أو خاص")

@app.on_callback_query()
async def send_audio(client, callback_query):
    user_id = callback_query.from_user.id

    if user_id in user_audio:
        audio_file = user_audio[user_id]
        await callback_query.message.reply_audio(audio_file)
        os.remove(audio_file)
        del user_audio[user_id]
    else:
        await callback_query.message.reply("❌ الصوت غير متاح")

app.run()
