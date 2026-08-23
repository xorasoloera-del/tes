import asyncio
from time import time
from pyrogram import filters, enums
from pyrogram.errors import ChatSendPhotosForbidden, ChatWriteForbidden, FloodWait
from fansx import *

__MODULE__ = "ᴀꜰᴋ"
__HELP__ = """
<blockquote><b>ʙᴀɴᴛᴜᴀɴ ᴜɴᴛᴜᴋ ᴀꜰᴋ</b>

ᴘᴇʀɪɴᴛᴀʜ : <code>{0}ᴀғᴋ</code> [ᴀʟᴀsᴀɴ]
   ᴜɴᴛᴜᴋ ᴍᴇɴɢᴀᴋᴛɪғᴋᴀɴ ᴀғᴋ (ʙɪsᴀ sᴀᴍʙɪʟ ʀᴇᴘʟʏ ғᴏᴛᴏ)

ᴘᴇʀɪɴᴛᴀʜ : <code>{0}ᴜɴᴀғᴋ</code>
   ᴜɴᴛᴜᴋ ᴍᴇɴᴏɴᴀᴋᴛɪғᴋᴀɴ ᴀғᴋ

ᴘᴇʀɪɴᴛᴀʜ : <code>{0}ᴅᴇʟᴀғᴋᴘɪᴄ</code>
   ᴜɴᴛᴜᴋ ᴍᴇɴᴄᴏᴘᴏᴛ ғᴏᴛᴏ ᴀғᴋ ᴛᴀɴᴘᴀ ᴍᴇʀɪsᴇᴛ sᴛᴀᴛᴜs ᴀғᴋ
</blockquote>
"""

# Fungsi pembantu untuk memisahkan emoji premium dan non-premium
async def get_emojis_afk(client):
    if client.me.is_premium:
        return (
            await EMO.AEFKA(client),     # Emoji AFK
            await EMO.ALASAN(client),    # Emoji Alasan
            await EMO.WAKTU(client)      # Emoji Waktu / Runtime
        )
    else:
        return ("🤖 ", "📝 ", "🕒 ")

@PY.UBOT("afk")
@PY.TOP_CMD
async def _(client, message):
    tion, ktrng, _ = await get_emojis_afk(client)
    reason = get_arg(message)
    
    photo_id = None
    if message.reply_to_message and message.reply_to_message.photo:
        photo_id = message.reply_to_message.photo.file_id
        
    await set_vars(client.me.id, "AFK", {"time": time(), "reason": reason, "photo": photo_id})
    
    msg_afk = (
        f"<blockquote><b>{tion}sᴇᴅᴀɴɢ ᴀғᴋ\n{ktrng}ᴀʟᴀsᴀɴ: {reason}</b></blockquote>"
        if reason else f"<blockquote><b>{tion}sᴇᴅᴀɴɢ ᴀғᴋ</b></blockquote>"
    )
    
    if photo_id:
        try:
            await message.reply_photo(photo_id, caption=msg_afk)
        except ChatSendPhotosForbidden:
            # Kalau grup melarang kirim foto, otomatis kirim teks aja
            await message.reply(msg_afk)
        except Exception:
            await message.reply(msg_afk)
    else:
        await message.reply(msg_afk)

@PY.NO_CMD_UBOT("AFK", ubot)
async def _(client, message):
    # Biar ga memicu diri sendiri saat ketik .unafk
    if message.from_user and message.from_user.id == client.me.id:
        return

    vars = await get_vars(client.me.id, "AFK")
    if vars:
        tion, ktrng, mng = await get_emojis_afk(client)
        afk_runtime = await get_time(time() - vars.get("time"))
        reason = vars.get("reason")
        photo_id = vars.get("photo")
        
        if reason:
            afk_text = f"<blockquote><b>{tion}sᴇᴅᴀɴɢ ᴀғᴋ\n{mng}ᴡᴀᴋᴛᴜ: {afk_runtime}\n{ktrng}ᴀʟᴀsᴀɴ: {reason}</b></blockquote>"
        else:
            rpk = f"[{message.from_user.first_name}](tg://user?id={message.from_user.id})"
            afk_text = f"<blockquote><b>ʜᴇʟʟᴏ {rpk}\nᴛᴜᴀɴ sᴀʏᴀ sᴇᴅᴀɴɢ ᴀғᴋ sᴇʟᴀᴍᴀ: {afk_runtime}\nᴍᴏʜᴏɴ ᴛᴜɴɢɢᴜ ʙᴇʙᴇʀᴀᴘᴀ ᴡᴀᴋᴛᴜ</b></blockquote>"
            
        # Penanganan Anti-Crash & Anti-Flood saat otomatis membalas pesan orang lain
        try:
            if photo_id:
                try:
                    return await message.reply_photo(photo_id, caption=afk_text)
                except ChatSendPhotosForbidden:
                    return await message.reply(afk_text)
            else:
                return await message.reply(afk_text)
        except FloodWait as e:
            # Jika kena batasan limit spam Telegram, ubot otomatis tidur sejenak
            await asyncio.sleep(e.value)
        except Exception:
            # Mencegah ubot mati jika ada error internal/server telegram lainnya
            pass

@PY.UBOT("unafk")
@PY.TOP_CMD
async def _(client, message):
    vars = await get_vars(client.me.id, "AFK")
    if vars:
        tion, _, mng = await get_emojis_afk(client)
        afk_runtime = await get_time(time() - vars.get("time"))
        await message.reply(f"<blockquote><b>{tion}ᴋᴇᴍʙᴀʟɪ ᴏɴʟɪɴᴇ\n{mng}ᴀғᴋ sᴇʟᴀᴍᴀ: {afk_runtime}</b></blockquote>")
        return await remove_vars(client.me.id, "AFK")

@PY.UBOT("delafkpic")
@PY.TOP_CMD
async def _(client, message):
    vars = await get_vars(client.me.id, "AFK")
    if not vars:
        return await message.reply("<blockquote><b>⚠️ ʟᴜ ʟᴀɢɪ ɢᴀᴋ ᴅᴀʟᴀᴍ ᴋᴏɴᴅɪsɪ ᴀғᴋ.</b></blockquote>")
    if not vars.get("photo"):
        return await message.reply("<blockquote><b>⚠️ ᴍᴇᴍᴀɴɢ ᴛɪᴅᴀᴋ ᴀᴅᴀ ғᴏᴛᴏ ʏᴀɴɢ ᴛᴇʀᴘᴀsᴀɴɢ ᴅɪ ᴀғᴋ ʟᴜ sᴀɪᴛ ɪɴɪ.</b></blockquote>")
    
    await set_vars(client.me.id, "AFK", {"time": vars.get("time"), "reason": vars.get("reason"), "photo": None})
    await message.reply("<blockquote><b>🗑️ ғᴏᴛᴏ ᴀғᴋ ʙᴇʀʜᴀsɪʟ ᴅɪᴄᴏᴘᴏᴛ! sɪsᴀ ᴡᴀᴋᴛᴜ ᴅᴀɴ ᴀʟᴀsᴀɴ ᴛᴇᴛᴇᴘ ᴊᴀʟᴀɴ ᴘᴀᴋᴇ ᴛᴇxᴛ.</b></blockquote>")
