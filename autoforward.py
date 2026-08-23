import asyncio
import random
from pyrogram.enums import ChatType
from pyrogram.errors import FloodWait, RPCError
from fansx import *

__MODULE__ = "ᴀᴜᴛᴏ ғᴡᴅ"
__HELP__ = """
<blockquote><b>「 🗒️ ʙᴀɴᴛᴜᴀɴ ᴀᴜᴛᴏ ғᴡᴅ 」

⪩ ᴘᴇʀɪɴᴛᴀʜ : <code>.{0}autofwd on/off</code>
     | ᴍᴇɴɢᴀᴋᴛɪғᴋᴀɴ/ᴍᴇᴍᴀᴛɪᴋᴀɴ ᴀᴜᴛᴏ ғᴡᴅ
⪩ ᴘᴇʀɪɴᴛᴀʜ : <code>.{0}autofwd set</code> [ʀᴇᴘʟʏ ᴋᴇ ᴘᴇsᴀɴ]
     | ᴍᴇɴʏɪᴍᴘᴀɴ ᴘᴇsᴀɴ ᴜɴᴛᴜᴋ ᴅɪғᴏʀᴡᴀʀᴅ
⪩ ᴘᴇʀɪɴᴛᴀʜ : <code>.{0}autofwd delay</code> [ᴍᴇɴɪᴛ]
     | sᴇᴛ ᴊᴇᴅᴀ ᴡᴀᴋᴛᴜ ᴘᴇʀ ᴘᴜᴛᴀʀᴀɴ
⪩ ᴘᴇʀɪɴᴛᴀʜ : <code>.{0}autofwd remove</code> [ᴀɴɢᴋᴀ/ᴀʟʟ]
     | ᴍᴇɴɢʜᴀᴘᴜs ᴅᴀғᴛᴀʀ ᴘᴇsᴀɴ
⪩ ᴘᴇʀɪɴᴛᴀʜ : <code>.{0}autofwd list</code>
     | ᴍᴇʟɪʜᴀᴛ ᴅᴀғᴛᴀʀ ᴘᴇsᴀɴ ᴀᴜᴛᴏ ғᴡᴅ</b></blockquote>
"""

AF = []
TASKS = {}

async def get_emojis_autofwd(client):
    if client.me.is_premium:
        return await EMO.PROSES(client), await EMO.BERHASIL(client), await EMO.GAGAL(client), await EMO.BROADCAST(client), await EMO.MENUNGGU(client)
    return "🔄", "✅", "❌", "📢", "⏳"

async def run_autofwd(client, message, user_id):
    putaran = 0
    _, brh, ggl, bcs, mng = await get_emojis_autofwd(client)
    while user_id in AF:
        try:
            group_targets = [d.chat.id async for d in client.get_dialogs(limit=300) if d.chat.type in (ChatType.GROUP, ChatType.SUPERGROUP)]
            bl_ids = [int(i) for i in (await get_list_from_vars(user_id, "BL_ID") or [])]
            delay_vars = int(await get_vars(user_id, "AUTO_GCAST_DELAY") or 1)
            auto_fwd_vars = await get_vars(user_id, "AUTO_GCAST_FWD")

            if not auto_fwd_vars:
                if user_id in AF: AF.remove(user_id)
                break

            sukses, gagal = 0, 0
            fwd_data = random.choice(auto_fwd_vars)
            from_chat_id, msg_id = map(int, fwd_data.split("|"))

            for chat_id in group_targets:
                if user_id not in AF: break
                if chat_id in bl_ids: continue
                try:
                    await asyncio.wait_for(client.forward_messages(chat_id, from_chat_id, msg_id), timeout=15)
                    sukses += 1
                    await asyncio.sleep(2) 
                except FloodWait as e:
                    await asyncio.sleep(e.value)
                except: gagal += 1

            putaran += 1
            await client.send_message(message.chat.id, f"<blockquote><b>{bcs} ᴀᴜᴛᴏ ғᴡᴅ ᴘᴜᴛᴀʀᴀɴ ᴋᴇ-{putaran}\n\n├ {brh} sᴜᴋsᴇs : <code>{sukses} ɢʀᴜᴘ</code>\n├ {ggl} ɢᴀɢᴀʟ : <code>{gagal} ɢʀᴜᴘ</code>\n└ {mng} ᴡᴀɪᴛ : <code>{delay_vars} ᴍᴇɴɪᴛ</code></b></blockquote>")
            
            for _ in range(delay_vars * 60):
                if user_id not in AF: break
                await asyncio.sleep(1)
        except Exception as e:
            await asyncio.sleep(30) 
    if user_id in TASKS: del TASKS[user_id]

@PY.UBOT("autofwd")
@PY.TOP_CMD
async def _(client, message):
    user_id = client.me.id
    prs, brh, ggl, bcs, _ = await get_emojis_autofwd(client)
    query, value = extract_type_and_text(message)
    msg = await message.reply(f"<blockquote><b>{prs} ᴘʀᴏᴄᴇssɪɴɢ...</b></blockquote>")

    if query == "on":
        if not await get_vars(user_id, "AUTO_GCAST_FWD"): return await msg.edit(f"<blockquote><b>{ggl} ʜᴀʀᴀᴘ sᴇᴛᴛɪɴɢ ᴘᴇsᴀɴ ᴛᴇʀʟᴇʙɪʜ ᴅᴀʜᴜʟᴜ!</b></blockquote>")
        if user_id in AF: return await msg.edit(f"<blockquote><b>{ggl} ᴀᴜᴛᴏ ғᴡᴅ sᴜᴅᴀʜ ᴀᴋᴛɪғ!</b></blockquote>")
        AF.append(user_id)
        TASKS[user_id] = asyncio.create_task(run_autofwd(client, message, user_id))
        await msg.edit(f"<blockquote><b>{brh} ᴀᴜᴛᴏ ғᴡᴅ ᴅɪᴀᴋᴛɪғᴋᴀɴ!</b></blockquote>")

    elif query == "off":
        if user_id in AF: AF.remove(user_id)
        if user_id in TASKS:
            TASKS[user_id].cancel()
            try: del TASKS[user_id]
            except: pass
            return await msg.edit(f"<blockquote><b>{brh} ᴀᴜᴛᴏ ғᴡᴅ ᴅɪɴᴏɴᴀᴋᴛɪғᴋᴀɴ!</b></blockquote>")
        return await msg.edit(f"<blockquote><b>{ggl} ᴀᴜᴛᴏ ғᴡᴅ ᴛɪᴅᴀᴋ ᴀᴋᴛɪғ!</b></blockquote>")

    elif query == "set":
        if not message.reply_to_message: return await msg.edit(f"<blockquote><b>{ggl} ʀᴇᴘʟʏ ᴋᴇ ᴘᴇsᴀɴ ᴜɴᴛᴜᴋ ᴅɪ-ғᴏʀᴡᴀʀᴅ!</b></blockquote>")
        await add_auto_fwd_data(client, f"{message.chat.id}|{message.reply_to_message.id}")
        await msg.edit(f"<blockquote><b>{brh} ᴘᴇsᴀɴ ʙᴇʀʜᴀsɪʟ ᴅɪsɪᴍᴘᴀɴ!</b></blockquote>")

    elif query == "delay":
        if not value or not value.isdigit(): return await msg.edit(f"<blockquote><b>{ggl} ᴄᴏɴᴛᴏʜ : <code>.autofwd delay 5</code></b></blockquote>")
        await set_vars(user_id, "AUTO_GCAST_DELAY", value)
        await msg.edit(f"<blockquote><b>{brh} ᴅᴇʟᴀʏ ᴅɪsᴇᴛ ᴋᴇ {value} ᴍᴇɴɪᴛ!</b></blockquote>")

    elif query == "remove":
        data = await get_vars(user_id, "AUTO_GCAST_FWD")
        if not data: return await msg.edit(f"<blockquote><b>{ggl} ᴅᴀғᴛᴀʀ ᴀᴜᴛᴏ ғᴡᴅ ᴋᴏsᴏɴɢ!</b></blockquote>")
        if value == "all":
            await set_vars(user_id, "AUTO_GCAST_FWD", [])
            return await msg.edit(f"<blockquote><b>{brh} sᴇᴍᴜᴀ ᴘᴇsᴀɴ ᴅɪʜᴀᴘᴜs!</b></blockquote>")
        try:
            data.pop(int(value) - 1)
            await set_vars(user_id, "AUTO_GCAST_FWD", data)
            await msg.edit(f"<blockquote><b>{brh} ᴘᴇsᴀɴ ᴋᴇ-{value} ᴅɪʜᴀᴘᴜs!</b></blockquote>")
        except: await msg.edit(f"<blockquote><b>{ggl} ɪɴᴅᴇx ᴛɪᴅᴀᴋ ᴠᴀʟɪᴅ!</b></blockquote>")

    elif query == "list":
        data = await get_vars(user_id, "AUTO_GCAST_FWD")
        if not data: return await msg.edit(f"<blockquote><b>{ggl} ᴅᴀғᴛᴀʀ ᴀᴜᴛᴏ ғᴡᴅ ᴋᴏsᴏɴɢ!</b></blockquote>")
        txt = f"<blockquote><b>{bcs} ᴅᴀғᴛᴀʀ ᴀᴜᴛᴏ ғᴡᴅ\n\n"
        for no, x in enumerate(data, 1): txt += f"├ {no}. <code>MSG_ID: {x.split('|')[1]}</code>\n"
        await msg.edit(txt + "└ ʜᴀᴘᴜs : <code>.autofwd remove [ᴀɴɢᴋᴀ]</code></b></blockquote>")
