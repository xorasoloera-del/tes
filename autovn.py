import os
import edge_tts
from fansx import *
from pyrogram import filters, handlers

__MODULE__ = "ᴀᴜᴛᴏ-ᴠɴ"
__HELP__ = """
<blockquote><b>「 🗒️ ʙᴀɴᴛᴜᴀɴ ᴀᴜᴛᴏ-ᴠɴ 」

⪩ ᴘᴇʀɪɴᴛᴀʜ : <code>.{0}vauto</code> [on/off]
     | ᴍᴇɴɢᴀᴋᴛɪғᴋᴀɴ ᴀᴛᴀᴜ ᴍᴇɴɢɴᴏɴᴀᴋᴛɪғᴋᴀɴ ᴍᴏᴅᴇ ᴏᴛᴏᴍᴀᴛɪs ᴠɴ

⪩ ᴘᴇʀɪɴᴛᴀʜ : <code>.{0}vset</code> [ɴᴏᴍᴏʀ]
     | ᴘɪʟɪʜ ᴊᴇɴɪs sᴜᴀʀᴀ (1-4)

🎭 ᴅᴀғᴛᴀʀ sᴜᴀʀᴀ:
 ├ 1. ᴀʀᴅɪ (ᴄᴏᴡᴏ ɪɴᴅᴏ)
 ├ 2. ɢᴀᴅɪs (ᴄᴇᴡᴇ ɪɴᴅᴏ)
 ├ 3. ɢᴜʏ (ᴄᴏᴡᴏ ᴇɴɢʟɪsʜ)
 └ 4. ᴊᴇɴɴʏ (ᴄᴇᴡᴇ ᴇɴɢʟɪsʜ)</b></blockquote>
"""

VA_STATUS = {}
VA_VOICE = {}

VOICE_LIST = {
    "1": "id-ID-ArdiNeural",
    "2": "id-ID-GadisNeural",
    "3": "en-US-GuyNeural",
    "4": "en-US-JennyNeural"
}

@PY.UBOT("vauto")
@PY.TOP_CMD
async def _(client, message):
    brh = await EMO.BERHASIL(client) if client.me.is_premium else "✅ "
    ggl = await EMO.GAGAL(client) if client.me.is_premium else "❌ "
    
    args = get_arg(message)
    if args.lower() == "on":
        VA_STATUS[client.me.id] = True
        await message.edit(f"<blockquote><b>{brh} ᴀᴜᴛᴏ-ᴠɴ ʙᴇʀʜᴀsɪʟ ᴅɪᴀᴋᴛɪғᴋᴀɴ!</b></blockquote>")
    elif args.lower() == "off":
        VA_STATUS[client.me.id] = False
        await message.edit(f"<blockquote><b>{ggl} ᴀᴜᴛᴏ-ᴠɴ ʙᴇʀʜᴀsɪʟ ᴅɪɴᴏɴᴀᴋᴛɪғᴋᴀɴ.</b></blockquote>")
    else:
        await message.edit(f"<blockquote><b>{ggl} ɢᴜɴᴀᴋᴀɴ ғᴏʀᴍᴀᴛ: <code>.vauto on/off</code></b></blockquote>")

@PY.UBOT("vset")
@PY.TOP_CMD
async def _(client, message):
    brh = await EMO.BERHASIL(client) if client.me.is_premium else "✅ "
    ggl = await EMO.GAGAL(client) if client.me.is_premium else "❌ "
    
    args = get_arg(message)
    if args in VOICE_LIST:
        VA_VOICE[client.me.id] = VOICE_LIST[args]
        await message.edit(f"<blockquote><b>{brh} sᴜᴀʀᴀ ʙᴇʀʜᴀsɪʟ ᴅɪᴀᴛᴜʀ ᴋᴇ:\n<code>{VOICE_LIST[args]}</code></b></blockquote>")
    else:
        await message.edit(f"<blockquote><b>{ggl} sɪʟᴀʜᴋᴀɴ ᴘɪʟɪʜ ɴᴏᴍᴏʀ sᴜᴀʀᴀ 1 sᴀᴍᴘᴀɪ 4!</b></blockquote>")

# Fungsi konversi VN otomatis
async def auto_voice_handler(client, message):
    if not VA_STATUS.get(client.me.id):
        return
    
    # Filter manual agar tidak bentrok dengan perintah userbot lainnya
    if not message.text or message.text.startswith((".", ",", "/", "!", "?")):
        return

    v_mode = VA_VOICE.get(client.me.id, "id-ID-GadisNeural")
    file_name = f"v_{message.id}.mp3"

    try:
        communicate = edge_tts.Communicate(message.text, v_mode)
        await communicate.save(file_name)
        await message.delete()
        await client.send_voice(chat_id=message.chat.id, voice=file_name)
    except:
        pass
    finally:
        if os.path.exists(file_name):
            os.remove(file_name)

# Registrasi handler otomatis ke seluruh client ubot yang aktif
if 'ubot' in globals() and hasattr(ubot, '_ubot'):
    for _ubot in ubot._ubot:
        _ubot.add_handler(handlers.MessageHandler(auto_voice_handler, filters.me & filters.text & ~filters.scheduled))
