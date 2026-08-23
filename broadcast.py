import asyncio
import random
import string
from pyrogram import filters
from pyrogram.errors import FloodWait, RPCError
from fansx import *

__MODULE__ = "ʙʀᴏᴀᴅᴄᴀꜱᴛ"
__HELP__ = """
<blockquote><b>「 ʙᴀɴᴛᴜᴀɴ ʙʀᴏᴀᴅᴄᴀsᴛ 」

⪩ ᴘᴇʀɪɴᴛᴀʜ : <code>{0}gcast</code>
    ↝ ʙʀᴏᴀᴅᴄᴀsᴛ ᴋᴇ ɢʀᴏᴜᴘ (ᴛᴇxᴛ / ʀᴇᴘʟʏ)

⪩ ᴘᴇʀɪɴᴛᴀʜ : <code>{0}ucast</code>
    ↝ ʙʀᴏᴀᴅᴄᴀsᴛ ᴋᴇ ᴜsᴇʀ (ᴛᴇxᴛ / ʀᴇᴘʟʏ)

⪩ ᴘᴇʀɪɴᴛᴀʜ : <code>{0}cancel</code> [ɪᴅ]
    ↝ ʜᴇɴᴛɪᴋᴀɴ ʙʀᴏᴀᴅᴄᴀsᴛ ʏᴀɴɢ ᴊᴀʟᴀɴ

⪩ ᴘᴇʀɪɴᴛᴀʜ : <code>{0}addbl</code> | <code>{0}unbl</code> | <code>{0}listbl</code>
    ↝ ᴍᴀɴᴀᴊᴇᴍᴇɴ ʙʟᴀᴄᴋʟɪsᴛ</b></blockquote>
"""

active_tasks = {}

def gen_id():
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=5))

async def send_safe(client, chat_id, text, reply):
    try:
        if reply:
            await text.copy(chat_id)
        else:
            await client.send_message(chat_id, text)
        return True
    except FloodWait as e:
        await asyncio.sleep(e.value)
        try:
            if reply: await text.copy(chat_id)
            else: await client.send_message(chat_id, text)
            return True
        except: return False
    except:
        return False

# Fungsi buat nentuin emoji (Premium vs Biasa)
async def get_emojis(client):
    if client.me.is_premium:
        return (
            await EMO.ROBOT(client), await EMO.CENTANG(client),
            await EMO.PESAN(client), await EMO.SILANG(client),
            await EMO.PROSES(client), await EMO.BL_KETERANGAN(client),
            await EMO.BERHASIL(client), await EMO.BL_GROUP(client)
        )
    else:
        # Balikin emoji biasa kalau ubotnya gak premium
        return ("🤖", "✅", "✉️", "❌", "⏳", "📝", "✨", "👥")

# =======================
# HANDLER CANCEL
# =======================
@PY.UBOT("cancel")
@PY.TOP_CMD
async def cancel_handler(client, message):
    _, _, _, silang, _, _, brhsl, _ = await get_emojis(client)
    if len(message.command) < 2:
        return await message.reply(f"<blockquote>{silang} **ᴍᴀsᴜᴋᴋᴀɴ ɪᴅ ᴛᴀsᴋ!**</blockquote>")
    
    tid = message.command[1].upper()
    if tid in active_tasks:
        active_tasks[tid].cancel()
        await message.reply(f"<blockquote>{brhsl} **ᴛᴜɢᴀs #**<code>{tid}</code> **ʙᴇʀʜᴀsɪʟ ᴅɪʜᴇɴᴛɪᴋᴀɴ!**</blockquote>")
    else:
        await message.reply(f"<blockquote>{silang} **ɪᴅ ᴛᴀsᴋ ᴛɪᴅᴀᴋ ᴅɪᴛᴇᴍᴜᴋᴀɴ.**</blockquote>")

# =======================
# HANDLER GCAST & UCAST
# =======================
@PY.UBOT("gcast|ucast")
@PY.TOP_CMD
async def broadcast_handler(client, message):
    robot, centang, pesan, silang, prs, ktrn, _, _ = await get_emojis(client)
    
    # Mengambil prefix yang sedang digunakan oleh akun ini
    prefix = message.text[0] if message.text else "."
    
    cmd = message.command[0].lower()
    is_group = cmd == "gcast"
    type_txt = "ɢʀᴏᴜᴘ" if is_group else "ᴜsᴇʀs"
    tid = gen_id()
    
    if not message.reply_to_message and len(message.command) < 2:
        return await message.reply(f"<blockquote>{silang} **ɢᴜɴᴀᴋᴀɴ: {prefix}{cmd} [ᴛᴇᴋs/ʀᴇᴘʟʏ]**</blockquote>")

    text = message.reply_to_message or message.text.split(None, 1)[1]
    
    status_msg = await message.reply(
        f"<blockquote>{prs} **Task gcast running #**<code>{tid}</code>\n"
        f"**Clik untuk salin:** <code>{prefix}cancel {tid}</code></blockquote>"
    )

    try:
        chats = await get_data_id(client, "group" if is_group else "users")
        blacklist = await get_list_from_vars(client.me.id, "BL_ID")
        done, failed = 0, 0

        async def worker_logic():
            nonlocal done, failed
            for chat_id in chats:
                if chat_id in blacklist: continue
                ok = await send_safe(client, chat_id, text, message.reply_to_message)
                if ok: done += 1
                else: failed += 1
                await asyncio.sleep(0.1)

        task = asyncio.create_task(worker_logic())
        active_tasks[tid] = task
        await task

        report = (
            f"<blockquote>{robot} **ʙʀᴏᴀᴅᴄᴀsᴛ sᴜᴋsᴇs ᴛᴜᴀɴ**\n"
            f"{centang} **sᴜᴄᴄᴇss :** <code>{done}</code>\n"
            f"{silang} **ғᴀɪʟᴇᴅ :** <code>{failed}</code>\n"
            f"{pesan} **ᴛʏᴘᴇ :** <code>{type_txt}</code>\n"
            f"{ktrn} **ɪᴅ ᴛᴀsᴋ :** #<code>{tid}</code></blockquote>"
        )
        try:
            await status_msg.edit(report)
        except RPCError:
            await client.send_message(message.chat.id, report)

    except asyncio.CancelledError:
        stop_txt = f"<blockquote>{silang} **ʙʀᴏᴀᴅᴄᴀsᴛ ᴅɪʜᴇntɪᴋᴀɴ (#**<code>{tid}</code>**)**</blockquote>"
        try:
            await status_msg.edit(stop_txt)
        except RPCError:
            await client.send_message(message.chat.id, stop_txt)
            
    except Exception as e:
        err_txt = f"<b>ᴇʀʀᴏʀ:</b> <code>{str(e)}</code>"
        try:
            await status_msg.edit(err_txt)
        except RPCError:
            try:
                await client.send_message(message.chat.id, err_txt)
            except:
                pass # Total pasrah jika chat-nya sendiri hilang/tidak bisa diakses
                
    finally:
        active_tasks.pop(tid, None)

# =======================
# BLACKLIST MANAGEMENT
# =======================
@PY.UBOT("addbl")
@PY.TOP_CMD
async def addbl_handler(client, message):
    _, _, _, _, prs, ktrn, _, grp = await get_emojis(client)
    msg = await message.reply(f"<blockquote>{prs} **ᴘʀᴏᴄᴇssɪɴɢ...**</blockquote>")
    chat_id = message.chat.id
    blacklist = await get_list_from_vars(client.me.id, "BL_ID")
    if chat_id in blacklist:
        return await msg.edit(f"<blockquote>{grp} **ɪᴅ :** <code>{chat_id}</code>\n{ktrn} **sᴜᴅᴀʜ ᴀᴅᴀ ᴅɪ ʙʟᴀᴄᴋʟɪsᴛ**</blockquote>")
    await add_to_vars(client.me.id, "BL_ID", chat_id)
    await msg.edit(f"<blockquote>{grp} **ɪᴅ :** <code>{chat_id}</code>\n{ktrn} **ʙᴇʀʜᴀsɪʟ ᴅɪᴛᴀᴍʙᴀʜᴋᴀɴ**</blockquote>")

@PY.UBOT("unbl")
@PY.TOP_CMD
async def unbl_handler(client, message):
    _, _, _, _, prs, ktrn, _, grp = await get_emojis(client)
    msg = await message.reply(f"<blockquote>{prs} **ᴘʀᴏᴄᴇssɪɴɢ...**</blockquote>")
    chat_id = get_arg(message) or message.chat.id
    blacklist = await get_list_from_vars(client.me.id, "BL_ID")
    if chat_id not in blacklist:
        return await msg.edit(f"<blockquote>{grp} **ɪᴅ :** <code>{chat_id}</code>\n{ktrn} **ᴛɪᴅᴀᴋ ᴀᴅᴀ ᴅɪ ʙʟᴀᴄᴋʟɪsᴛ**</blockquote>")
    await remove_from_vars(client.me.id, "BL_ID", chat_id)
    await msg.edit(f"<blockquote>{grp} **ɪᴅ :** <code>{chat_id}</code>\n{ktrn} **ʙᴇʀʜᴀsɪʟ ᴅɪʜᴀᴘᴜs**</blockquote>")

@PY.UBOT("listbl")
@PY.TOP_CMD
async def listbl_handler(client, message):
    _, _, _, _, prs, ktrng, brhsl, _ = await get_emojis(client)
    msg = await message.reply(f"<blockquote>{prs} **ᴘʀᴏᴄᴇssɪɴɢ...**</blockquote>")
    blacklist = await get_list_from_vars(client.me.id, "BL_ID")
    if not blacklist:
        return await msg.edit(f"<blockquote>{ktrng} **ʙʟᴀᴄᴋʟɪsᴛ ᴋᴏsᴏɴɢ**</blockquote>")
    txt = f"<blockquote>{brhsl} **ᴅᴀғᴛᴀʀ ʙʟᴀᴄᴋʟɪsᴛ ᴛᴜᴀɴ**\n"
    for chat_id in blacklist:
        try:
            chat = await client.get_chat(chat_id)
            txt += f" ├ {chat.title or chat.first_name} | {chat_id}\n"
        except:
            txt += f" ├ {chat_id}\n"
    txt += f"{ktrng} **ᴛᴏᴛᴀʟ ʙʟᴀᴄᴋʟɪsᴛ :** <code>{len(blacklist)}</code></blockquote>"
    await msg.edit(txt)
