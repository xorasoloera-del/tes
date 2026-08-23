import asyncio
import pytz
from datetime import datetime
from fansx import *
from pyrogram import Client, filters
from pyrogram.types import (
    InlineKeyboardMarkup, 
    InlineQueryResultArticle,                            
    InputTextMessageContent, 
    InlineKeyboardButton
)

# Menggunakan dictionary berbasis chat_id agar absen antar grup tidak tercampur
absen_data = {}

def get_hadir_list(chat_id):
    if chat_id not in absen_data or not absen_data[chat_id]:
        return "<blockquote><b>ʙᴇʟᴜᴍ ᴀᴅᴀ ʏᴀɴɢ ᴀʙsᴇɴ</b></blockquote>"
    
    return "\n".join([
        f"<blockquote><b>👤 {user['mention']} ⤞ <code>{user['jam']}</code></b></blockquote>" 
        for user in absen_data[chat_id]
    ])

__MODULE__ = "ᴀʙsᴇɴ"
__HELP__ = """
<blockquote><b>「 ʙᴀɴᴛᴜᴀɴ ᴜɴᴛᴜᴋ ᴀʙsᴇɴ 」

⪩ ᴘᴇʀɪɴᴛᴀʜ : <code>{0}absen</code>
    ↝ ᴍᴜʟᴀɪ ᴀʙsᴇɴ ᴠɪᴀ ɪɴʟɪɴᴇ ʙᴏᴛ

⪩ ᴘᴇʀɪɴᴛᴀʜ : <code>{0}delabsen</code>
    ↝ ʙᴇʀsɪʜᴋᴀɴ sᴇᴍᴜᴀ ᴅᴀғᴛᴀʀ ᴀʙsᴇɴ</b></blockquote>
"""

@PY.UBOT("absen")
@PY.TOP_CMD
async def absen_command(c, m):
    ggl = await EMO.GAGAL(c)
    chat_id = m.chat.id
    
    # Reset atau buat room absen baru untuk grup ini saat perintah diketik
    absen_data[chat_id] = []
    
    try:
        # Mengirimkan ID chat sebagai query inline agar bot tahu grup mana yang sedang absen
        x = await c.get_inline_bot_results(bot.me.username, f"absen_in_{chat_id}")
        if x.results:
            await m.reply_inline_bot_result(x.query_id, x.results[0].id)
        else:
            await m.reply(f"<blockquote><b>{ggl}ᴛɪᴅᴀᴋ ᴀᴅᴀ ʜᴀsɪʟ ɪɴʟɪɴᴇ ʙᴏᴛ</b></blockquote>")
    except asyncio.TimeoutError:
        await m.reply(f"<blockquote><b>{ggl}ᴡᴀᴋᴛᴜ ʜᴀʙɪs ᴅᴀʟᴀᴍ ᴍᴇɴɢᴀᴍʙɪʟ ʜᴀsɪʟ ɪɴʟɪɴᴇ</b></blockquote>")
    except Exception as e:
        await m.reply(f"<blockquote><b>{ggl}ᴛᴇʀᴊᴀᴅɪ ᴋᴇsᴀʟᴀʜᴀɴ: {e}</b></blockquote>")

@PY.UBOT("delabsen")
@PY.TOP_CMD
async def clear_absen_command(c, m):
    chat_id = m.chat.id
    sks = await EMO.BERHASIL(c)
    
    if chat_id in absen_data:
        absen_data[chat_id].clear()
        
    await m.reply(f"<blockquote><b>{sks}sᴇᴍᴜᴀ ᴅᴀғᴛᴀʀ ᴀʙsᴇɴ ɢʀᴜᴘ ɪɴɪ ʙᴇʀʜᴀsɪʟ ᴅɪʜᴀᴘᴜs</b></blockquote>")


@PY.INLINE("^absen_in_")
async def absen_query(c, iq):
    # Mengambil chat_id dari query string
    try:
        chat_id = int(iq.query.split("_")[-1])
    except ValueError:
        return

    user_id = iq.from_user.id
    mention = iq.from_user.mention
    tz = pytz.timezone('Asia/Jakarta')
    timestamp = datetime.now(tz).strftime("%d-%m-%Y")
    jam = datetime.now(tz).strftime("%H:%M:%S")
    
    # Otomatis masukkan pembuat absen di list grup terkait jika belum ada
    if chat_id not in absen_data:
        absen_data[chat_id] = []
        
    if not any(user['user_id'] == user_id for user in absen_data[chat_id]):
        absen_data[chat_id].append({"user_id": user_id, "mention": mention, "jam": jam})
        
    hadir_text = get_hadir_list(chat_id)

    text = (
        f"<blockquote><b>📅 ᴛᴀɴɢɢᴀʟ ᴀʙsᴇɴ :\n⤞ <code>{timestamp}</code>\n\n"
        f"📝 ᴅᴀғᴛᴀʀ ʜᴀᴅɪʀ :\n{hadir_text}</b></blockquote>"
    )
    
    # Callback data membawa chat_id agar tombol tahu grup mana yang di-update
    buttons = [[InlineKeyboardButton("ʜᴀᴅɪʀ", callback_data=f"absen_hadir_{chat_id}")]]
    keyboard = InlineKeyboardMarkup(buttons)
    
    await c.answer_inline_query(
        iq.id,
        cache_time=0,
        results=[
            InlineQueryResultArticle(
                title="ᴀʙsᴇɴ sᴛᴀʀᴛ",
                input_message_content=InputTextMessageContent(text),
                reply_markup=keyboard
            )
        ],
    )

@PY.CALLBACK("^absen_hadir_")
async def hadir_callback(c, cq):
    chat_id = int(cq.data.split("_")[-1])
    user_id = cq.from_user.id
    mention = cq.from_user.mention
    tz = pytz.timezone('Asia/Jakarta')
    timestamp = datetime.now(tz).strftime("%d-%m-%Y")
    jam = datetime.now(tz).strftime("%H:%M:%S")
    
    if chat_id not in absen_data:
        absen_data[chat_id] = []
    
    # Validasi duplikasi absen
    if any(user['user_id'] == user_id for user in absen_data[chat_id]):
        await cq.answer("⚠️ ᴀɴᴅᴀ sᴜᴅᴀʜ ᴀʙsᴇɴ sᴇʙᴇʟᴜᴍɴʏᴀ!", show_alert=True)
    else:
        absen_data[chat_id].append({"user_id": user_id, "mention": mention, "jam": jam})
        hadir_text = get_hadir_list(chat_id)
        
        text = (
            f"<blockquote><b>📅 ᴛᴀɴɢɢᴀʟ ᴀʙsᴇɴ :\n⤞ <code>{timestamp}</code>\n\n"
            f"📝 ᴅᴀғᴛᴀʀ ʜᴀᴅɪʀ :\n{hadir_text}</b></blockquote>"
        )
        
        buttons = [[InlineKeyboardButton("ʜᴀᴅɪʀ", callback_data=f"absen_hadir_{chat_id}")]]
        keyboard = InlineKeyboardMarkup(buttons)
        
        try:
            await cq.edit_message_text(text, reply_markup=keyboard)
            await cq.answer("✅ ʙᴇʀʜᴀsɪʟ ᴀʙsᴇɴ!")
        except Exception:
            # Mengantisipasi error jika user pencet terlalu cepat (FloodWait / MessageNotModified)
            pass
