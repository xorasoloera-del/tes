from fansx import *
from pyrogram.raw.functions.contacts import GetBlocked

__MODULE__ = "ʙʟᴏᴄᴋᴇᴅ"
__HELP__ = """
<blockquote><b>「 🗒️ ʙᴀɴᴛᴜᴀɴ ᴜɴᴛᴜᴋ ʙʟᴏᴄᴋᴇᴅ 」

⪩ ᴘᴇʀɪɴᴛᴀʜ : <code>.{0}unblockall</code>
     | ᴍᴇɴɢ-ᴜɴʙʟᴏᴄᴋ sᴇᴍᴜᴀ ᴜsᴇʀ ᴅɪ ᴅᴀғᴛᴀʀ ʙʟᴏᴄᴋ
⪩ ᴘᴇʀɪɴᴛᴀʜ : <code>.{0}getblock</code>
     | ᴍᴇʟɪʜᴀᴛ ᴊᴜᴍʟᴀʜ ᴜsᴇʀ ʏᴀɴɢ ᴅɪʙʟᴏᴋɪʀ</b></blockquote>
"""

async def get_emojis_blocked(client):
    if client.me.is_premium:
        return await EMO.BERHASIL(client), await EMO.PROSES(client)
    return "✅", "🔄"

@PY.UBOT("unblockall")
@PY.TOP_CMD
async def unblock_all_cmd(client, message):
    sks, prs = await get_emojis_blocked(client)
    _prs = await message.reply(f"<blockquote>{prs} <b>sᴇᴅᴀɴɢ ᴍᴇʟᴀᴋᴜᴋᴀɴ ᴜɴʙʟᴏᴄᴋᴀʟʟ...</b></blockquote>")
    
    try:
        blocked_users = await client.invoke(GetBlocked(offset=0, limit=100))
        user_ids = [entry.peer_id.user_id for entry in blocked_users.blocked]
        
        if not user_ids:
            return await _prs.edit(f"<blockquote>{sks} <b>ᴅᴀғᴛᴀʀ ʙʟᴏᴄᴋ ᴋᴏsᴏɴɢ.</b></blockquote>")
            
        for user_id in user_ids:
            try:
                await client.unblock_user(user_id)
            except Exception:
                continue
                
        await _prs.edit(f"<blockquote>{sks} <b>ʙᴇʀʜᴀsɪʟ ᴍᴇʟᴀᴋᴜᴋᴀɴ ᴜɴʙʟᴏᴄᴋᴀʟʟ {len(user_ids)} ᴜsᴇʀs.</b></blockquote>")
    except Exception as e:
        await _prs.edit(f"<blockquote>❌ <b>ᴇʀʀᴏʀ:</b> <code>{e}</code></blockquote>")

@PY.UBOT("getblock")
@PY.TOP_CMD
async def get_block_cmd(client, message):
    _, prs = await get_emojis_blocked(client)
    _prs = await message.reply(f"<blockquote>{prs} <b>sᴇᴅᴀɴɢ ᴍᴇɴɢᴇᴄᴇᴋ...</b></blockquote>")
    
    try:
        blocked_users = await client.invoke(GetBlocked(offset=0, limit=100))
        user_ids = [entry.peer_id.user_id for entry in blocked_users.blocked]
        count = len(user_ids)
        
        if count > 0:
            await _prs.edit(f"<blockquote>👤 <b>ᴋᴀᴍᴜ ᴍᴇᴍʙʟᴏᴋɪʀ:</b> <code>{count} ᴜsᴇʀs</code></blockquote>")
        else:
            await _prs.edit(f"<blockquote>{prs} <b>ᴛɪᴅᴀᴋ ᴀᴅᴀ ᴜsᴇʀ ʏᴀɴɢ ᴅɪʙʟᴏᴋɪʀ.</b></blockquote>")
    except Exception as e:
        await _prs.edit(f"<blockquote>❌ <b>ᴇʀʀᴏʀ:</b> <code>{e}</code></blockquote>")
