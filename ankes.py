"""
 𝘐𝘕𝘐 𝘊𝘖𝘋𝘌 𝘎𝘜𝘌 𝘚𝘌𝘕𝘋𝘐𝘙𝘐 𝘔𝘌𝘒!! 𝘕𝘎𝘈𝘒𝘜 𝘕𝘎𝘈𝘒𝘜? 𝘙𝘌𝘡𝘌𝘒𝘐 𝘒𝘌𝘛𝘜𝘙𝘜𝘕𝘈𝘕 𝘓𝘖 𝘎𝘈 𝘉𝘌𝘙𝘍𝘈𝘌𝘋𝘈𝘏 1000 𝘛𝘈𝘏𝘜𝘕!!
 𝘊𝘙𝘌𝘋𝘐𝘛𝘚 𝘉𝘠 : @drugssynthetic
"""
import asyncio
from pyrogram import filters, enums
from fansx import *

__MODULE__ = "ᴀɴᴋᴇs"
__HELP__ = """
<b>『 ᴀɴᴛɪ-ᴋᴀᴛᴀ (ᴀɴᴋᴇs) 』</b>

  <b>• ᴄᴏᴍᴍᴀɴᴅ:</b> <code>.ankes</code>
  <b>• ᴄᴏᴍᴍᴀɴᴅ:</b> <code>.ankes on/off</code>
  <b>• ᴄᴏᴍᴍᴀɴᴅ:</b> <code>.addankes [kata]</code>
  <b>• ᴄᴏᴍᴍᴀɴᴅ:</b> <code>.delankes [kata]</code>
  <b>• ᴄᴏᴍᴍᴀɴᴅ:</b> <code>.listankes</code>

<b>ɴᴏᴛᴇ:</b> ᴘʀɪᴠᴀᴛᴇ ᴘᴇʀ ᴀᴋᴜɴ. ᴏᴛᴏᴍᴀᴛɪs ʜᴀᴘᴜs ᴘᴇsᴀɴ ᴛᴇʀʟᴀʀᴀɴɢ + ᴘᴇʀɪɴɢᴀᴛᴀɴ.
"""

# Cache local agar performa gacor di grup ramai
ANKES_WORDS_CACHE = {}  # {user_id: [list_kata]}
ANKES_STATUS_CACHE = {} # {user_id_chat_id: status_bool}

async def sync_ankes_private(user_id):
    """Sinkronisasi daftar kata terlarang khusus milik akun ini"""
    var_name = f"ANKES_LIST_{user_id}"
    data = await get_vars(user_id, var_name)
    ANKES_WORDS_CACHE[user_id] = [x.strip().lower() for x in data.split(",") if x.strip()] if data else []

async def sync_ankes_status(user_id, chat_id):
    """Sinkronisasi status aktif fitur di grup tertentu"""
    var_name = f"ANKES_STATUS_{user_id}_{chat_id}"
    status = await get_vars(user_id, var_name)
    ANKES_STATUS_CACHE[f"{user_id}_{chat_id}"] = (status == "True")

# ================= MANAGER COMMANDS =================

@PY.UBOT("ankes")
@PY.TOP_CMD
async def ankes_manager(client, message):
    user_id = client.me.id
    chat_id = message.chat.id
    args = message.command
    var_name = f"ANKES_STATUS_{user_id}_{chat_id}"

    # Jika cuma ngetik .ankes (tanpa on/off) tampilkan status
    if len(args) < 2:
        if f"{user_id}_{chat_id}" not in ANKES_STATUS_CACHE:
            await sync_ankes_status(user_id, chat_id)
        
        is_on = ANKES_STATUS_CACHE.get(f"{user_id}_{chat_id}")
        status_text = "🟢 <code>ᴀᴋᴛɪғ</code>" if is_on else "🔴 <code>ᴍᴀᴛɪ</code>"
        return await message.reply_text(
            f"<b>┏━ [ ᴀɴᴛɪ-ᴋᴀᴛᴀ sᴛᴀᴛᴜs ]</b>\n"
            f"<b>┃ ᴄʜᴀᴛ:</b> <code>{chat_id}</code>\n"
            f"<b>┃ sᴛᴀᴛᴜs:</b> {status_text}\n"
            f"<b>┗━━━━━━━━━━━━━━━</b>"
        )

    cmd = args[1].lower()
    if cmd == "on":
        await set_vars(user_id, var_name, "True")
        res = "<b>┏━ [ ᴀɴᴛɪ-ᴋᴀᴛᴀ ᴀᴄᴛɪᴠᴀᴛᴇᴅ ]</b>\n<b>┗━ [ sᴛᴀᴛᴜs: 🟢 ᴀᴋᴛɪғ ]</b>"
    elif cmd == "off":
        await set_vars(user_id, var_name, "False")
        res = "<b>┏━ [ ᴀɴᴛɪ-ᴋᴀᴛᴀ ᴅᴇᴀᴄᴛɪᴠᴀᴛᴇᴅ ]</b>\n<b>┗━ [ sᴛᴀᴛᴜs: 🔴 ᴍᴀᴛɪ ]</b>"
    else:
        return await message.reply_text("<b>ɢᴜɴᴀᴋᴀɴ:</b> <code>.ankes on/off</code>")
    
    await sync_ankes_status(user_id, chat_id)
    await message.reply_text(res)

@PY.UBOT("addankes")
@PY.TOP_CMD
async def add_ankes_cmd(client, message):
    user_id = client.me.id
    if len(message.command) < 2: 
        return await message.reply_text("<b>ᴍᴀsᴜᴋᴋᴀɴ ᴋᴀᴛᴀ ʏᴀɴɢ ᴍᴀᴜ ᴅɪʙʟᴏᴋ.</b>")
    
    word_to_add = message.text.split(None, 1)[1].lower()
    var_name = f"ANKES_LIST_{user_id}"
    
    data = await get_vars(user_id, var_name)
    current_words = data.split(",") if data else []
    
    if word_to_add not in current_words:
        current_words.append(word_to_add)
        await set_vars(user_id, var_name, ",".join(current_words))
        await sync_ankes_private(user_id)
        await message.reply_text(f"<b>✅ ʙᴇʀʜᴀsɪʟ ᴍᴇɴᴀᴍʙᴀʜᴋᴀɴ ᴋᴀᴛᴀ:</b> <code>{word_to_add}</code>")
    else:
        await message.reply_text("<b>⚠️ ᴋᴀᴛᴀ sᴜᴅᴀʜ ᴀᴅᴀ ᴅɪ ᴅᴀғᴛᴀʀ ᴀᴋᴜɴ ɪɴɪ.</b>")

@PY.UBOT("delankes")
@PY.TOP_CMD
async def del_ankes_cmd(client, message):
    user_id = client.me.id
    if len(message.command) < 2: 
        return await message.reply_text("<b>ᴍᴀsᴜᴋᴋᴀɴ ᴋᴀᴛᴀ ʏᴀɴɢ ᴍᴀᴜ ᴅɪʜᴀᴘᴜs.</b>")
    
    word_to_del = message.text.split(None, 1)[1].lower()
    var_name = f"ANKES_LIST_{user_id}"
    
    data = await get_vars(user_id, var_name)
    if not data: 
        return await message.reply_text("<b>ᴅᴀғᴛᴀʀ ᴀᴋᴜɴ ɪɴɪ ᴋᴏsᴏɴɢ.</b>")
    
    current_words = data.split(",")
    if word_to_del in current_words:
        current_words.remove(word_to_del)
        if current_words:
            await set_vars(user_id, var_name, ",".join(current_words))
        else:
            await remove_vars(user_id, var_name)
        await sync_ankes_private(user_id)
        await message.reply_text(f"<b>❌ ʙᴇʀʜᴀsɪʟ ᴍᴇɴɢʜᴀᴘᴜs ᴋᴀᴛᴀ:</b> <code>{word_to_del}</code>")
    else:
        await message.reply_text("<b>⚠️ ᴋᴀᴛᴀ ᴛɪᴅᴀᴋ ᴅɪᴛᴇᴍᴜᴋᴀɴ.</b>")

@PY.UBOT("listankes")
@PY.TOP_CMD
async def list_ankes_cmd(client, message):
    user_id = client.me.id
    if user_id not in ANKES_WORDS_CACHE: 
        await sync_ankes_private(user_id)
    
    words = ANKES_WORDS_CACHE.get(user_id, [])
    if not words: 
        return await message.reply_text("<b>📭 ʙʟᴀᴄᴋʟɪsᴛ ᴀᴋᴜɴ ɪɴɪ ᴋᴏsᴏɴɢ.</b>")
    
    msg = f"<b>📋 ᴅᴀғᴛᴀʀ ᴋᴀᴛᴀ ᴛᴇʀʟᴀʀᴀɴɢ (ᴀᴋᴜɴ: {user_id}):</b>\n"
    for w in words:
        msg += f"• <code>{w}</code>\n"
    await message.reply_text(msg)

# ================= CORE HANDLER (AUTO DELETE) =================

@ubot.on_message(filters.group & filters.text & ~filters.me, group=20)
async def ankes_handler(client, message):
    user_id = client.me.id
    chat_id = message.chat.id
    status_key = f"{user_id}_{chat_id}"

    # 1. Cek status aktif (per akun per grup)
    if status_key not in ANKES_STATUS_CACHE:
        await sync_ankes_status(user_id, chat_id)
    if not ANKES_STATUS_CACHE.get(status_key):
        return

    # 2. Cek daftar kata terlarang milik akun ini
    if user_id not in ANKES_WORDS_CACHE:
        await sync_ankes_private(user_id)
    
    forbidden_words = ANKES_WORDS_CACHE.get(user_id, [])
    if not forbidden_words:
        return

    # 3. Eksekusi jika ada kata terlarang
    text_lower = message.text.lower()
    if any(word in text_lower for word in forbidden_words):
        try:
            # Hapus pesan target
            await message.delete()
            
            # Kirim Peringatan Premium (Blockquote)
            warn_text = (
                "<blockquote><b>ⓘ ᴘᴇsᴀɴ ʟᴜ ᴊᴇʟᴇᴋ ᴋɴᴛʟ ɢᴜᴀ ʜᴀᴘᴜs!</b>\n"
                "© ᴘᴏᴡᴇʀᴇᴅ ʙʏ @ubotpremxorsajobot</𝑼𝑺𝑬𝑹𝑩𝑶𝑻 𝑿𝑶𝑹 𝑺𝑨𝑱𝑶>"
            )
            warn_msg = await client.send_message(chat_id, warn_text)
            
            # Tunggu 1 detik lalu hapus peringatan agar grup bersih
            await asyncio.sleep(2)
            await warn_msg.delete()
            
        except Exception:
            pass
            