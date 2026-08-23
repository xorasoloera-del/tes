import asyncio
from pyrogram import filters, enums
from fansx import *

__MODULE__ = "ᴀɴʜᴀᴘ"
__HELP__ = """
<b>『 ᴀɴᴛɪ-ʜᴀᴘᴜs (ᴀɴʜᴀᴘ) ᴠ𝟸 』</b>

  <b>• ᴄᴏᴍᴍᴀɴᴅ:</b> <code>.anhap on/off</code>
  <b>• ᴄᴏᴍᴍᴀɴᴅ:</b> <code>.anhap</code> (ᴄᴇᴋ sᴛᴀᴛᴜs)

<b>ɴᴏᴛᴇ:</b> ᴘᴇsᴀɴ ʜᴀɴʏᴀ ᴍᴀsᴜᴋ sᴀᴠᴇᴅ ᴍᴇssᴀɢᴇs ᴊɪᴋᴀ sɪ ᴘᴇɴɢɪʀɪᴍ ᴍᴇɴɢʜᴀᴘᴜs (ᴜɴsᴇɴᴅ).
"""

ANHAP_STATUS_CACHE = {}
# Memori sementara untuk pantau pesan {msg_id: message_object}
SHADOW_CACHE = {}

async def sync_anhap_status(user_id):
    status = await get_vars(user_id, "ANHAP_STATUS")
    ANHAP_STATUS_CACHE[user_id] = (status == "True")

@PY.UBOT("anhap")
@PY.TOP_CMD
async def anhap_manager(client, message):
    user_id = client.me.id
    args = message.command
    
    if len(args) < 2:
        if user_id not in ANHAP_STATUS_CACHE: await sync_anhap_status(user_id)
        is_on = ANHAP_STATUS_CACHE.get(user_id)
        status_text = "🟢 <code>ᴀᴋᴛɪғ</code>" if is_on else "🔴 <code>ᴍᴀᴛɪ</code>"
        return await message.reply_text(f"<b>ᴀɴᴛɪ-ʜᴀᴘᴜs sᴛᴀᴛᴜs:</b> {status_text}")

    cmd = args[1].lower()
    if cmd == "on":
        await set_vars(user_id, "ANHAP_STATUS", "True")
        res = "<b>┏━ [ ᴀɴᴛɪ-ʜᴀᴘᴜs ᴀᴄᴛɪᴠᴀᴛᴇᴅ ]</b>\n<b>┗━ [ sᴛᴀᴛᴜs: 🟢 ᴀᴋᴛɪғ ]</b>"
    else:
        await set_vars(user_id, "ANHAP_STATUS", "False")
        res = "<b>┏━ [ ᴀɴᴛɪ-ʜᴀᴘᴜs ᴅᴇᴀᴄᴛɪᴠᴀᴛᴇᴅ ]</b>\n<b>┗━ [ sᴛᴀᴛᴜs: 🔴 ᴍᴀᴛɪ ]</b>"
    
    await sync_anhap_status(user_id)
    await message.reply_text(res)

# --- DETEKTOR UNSEND (LOGIC) ---
async def monitor_unsend(client, message):
    """Fungsi untuk ngecek apakah pesan masih ada setelah beberapa detik"""
    await asyncio.sleep(5) # Tunggu 5 detik buat mastiin bukan delay chat
    
    try:
        # Cek apakah pesan masih bisa diakses di Telegram
        check = await client.get_messages(message.chat.id, message.id)
        
        # Jika pesan kosong atau tipenya empty, berarti dihapus (Unsend)
        if check.empty:
            user = message.from_user
            header = (
                f"<b>🗑️ ᴜɴsᴇɴᴅ ᴅᴇᴛᴇᴄᴛᴇᴅ!</b>\n"
                f"<b>━━━━━━━━━━━━━━━</b>\n"
                f"<b>👤 ғʀᴏᴍ:</b> {user.mention} (<code>{user.id}</code>)\n"
                f"<b>━━━━━━━━━━━━━━━</b>"
            )
            
            if message.text:
                await client.send_message("me", f"{header}\n<b>💬 ᴛᴇᴋs:</b>\n<code>{message.text}</code>")
            else:
                await message.copy("me", caption=f"{header}\n<b>🖼️ ᴍᴇᴅɪᴀ:</b> <code>{message.media}</code>")
                
    except Exception:
        pass

@ubot.on_message(filters.private & ~filters.me, group=30)
async def anhap_handler(client, message):
    user_id = client.me.id
    
    if user_id not in ANHAP_STATUS_CACHE:
        await sync_anhap_status(user_id)
        
    if not ANHAP_STATUS_CACHE.get(user_id):
        return

    # Jalankan monitor di background agar tidak mengganggu proses chat lain
    asyncio.create_task(monitor_unsend(client, message))
    