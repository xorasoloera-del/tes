from fansx.core.helpers.tools import get_data_id
from fansx import *

__MODULE__ = "ᴀʀᴄʜɪᴠᴇ"
__HELP__ = """
<blockquote><b>「 🗒️ ʙᴀɴᴛᴜᴀɴ ᴜɴᴛᴜᴋ ᴀʀᴄʜɪᴠᴇ 」

⪩ ᴘᴇʀɪɴᴛᴀʜ : <code>.{0}arch</code> [all / users / group]
     | ᴍᴇɴɢᴀʀᴄʜɪᴠᴇᴋᴀɴ ᴄʜᴀᴛ ʙᴇʀᴅᴀsᴀʀᴋᴀɴ ᴋᴀᴛᴇɢᴏʀɪ ʏᴀɴɢ ᴅɪᴘɪʟɪʜ

⪩ ᴘᴇʀɪɴᴛᴀʜ : <code>.{0}unarch</code> [all / users / group]
     | ᴍᴇɴɢᴜɴᴀʀᴄʜɪᴠᴇᴋᴀɴ ᴄʜᴀᴛ ʙᴇʀᴅᴀsᴀʀᴋᴀɴ ᴋᴀᴛᴇɢᴏʀɪ ʏᴀɴɢ ᴅɪᴘɪʟɪʜ</b></blockquote>
"""

@PY.UBOT("arch")
@PY.TOP_CMD
async def archive_user(client, message):
    prs = await EMO.PROSES(client)
    brhsl = await EMO.BERHASIL(client)
    ggl = await EMO.GAGAL(client)
    
    if len(message.command) < 2:
        return await message.reply(f"<blockquote><b>{ggl} ᴍᴏʜᴏɴ ɢᴜɴᴀᴋᴀɴ: <code>.arch all</code>, <code>users</code>, ᴀᴛᴀᴜ <code>group</code></b></blockquote>")
    
    anjai = await message.reply(f"<blockquote><b>{prs} ᴘʀᴏᴄᴇssɪɴɢ...</b></blockquote>")
    anjir = message.command[1]
    xx = await get_data_id(client, anjir)
    
    for anu in xx:
        await client.archive_chats(anu)
    
    await anjai.edit(f"<blockquote><b>{brhsl} ʙᴇʀʜᴀsɪʟ ᴍᴇɴɢᴀʀᴄʜɪᴠᴇᴋᴀɴ sᴇᴍᴜᴀ {anjir}!</b></blockquote>")

@PY.UBOT("unarch")
@PY.TOP_CMD
async def unarchive_user(client, message):
    prs = await EMO.PROSES(client)
    brhsl = await EMO.BERHASIL(client)
    ggl = await EMO.GAGAL(client)
    
    if len(message.command) < 2:
        return await message.reply(f"<blockquote><b>{ggl} ᴍᴏʜᴏɴ ɢᴜɴᴀᴋᴀɴ: <code>.unarch all</code>, <code>users</code>, ᴀᴛᴀᴜ <code>group</code></b></blockquote>")
    
    anjai = await message.reply(f"<blockquote><b>{prs} ᴘʀᴏᴄᴇssɪɴɢ...</b></blockquote>")
    anjir = message.command[1]
    xx = await get_data_id(client, anjir)
    
    for anu in xx:
        await client.unarchive_chats(anu)
        
    await anjai.edit(f"<blockquote><b>{brhsl} ʙᴇʀʜᴀsɪʟ ᴍᴇɴɢᴜɴᴀʀᴄʜɪᴠᴇᴋᴀɴ sᴇᴍᴜᴀ {anjir}!</b></blockquote>")
