import random
from pyrogram.types import InputMediaPhoto
from fansx import *

__MODULE__ = "ʙɪɴɢ ɪᴍɢ"
__HELP__ = """
<blockquote><b>「 🗒️ ʙᴀɴᴛᴜᴀɴ ʙɪɴɢ ɪᴍᴀɢᴇ 」

⪩ ᴘᴇʀɪɴᴛᴀʜ : <code>.{0}pic</code> [ǫᴜᴇʀʏ]
     | ᴍᴇɴᴄᴀʀɪ sᴇᴋᴜᴍᴘᴜʟᴀɴ ғᴏᴛᴏ ʀᴀɴᴅᴏᴍ ᴅᴀʀɪ ɪɴʟɪɴᴇ sᴇᴀʀᴄʜ</b></blockquote>
"""

@PY.UBOT("pic")
@PY.TOP_CMD
async def pic_bing_cmd(client, message):
    prs = await EMO.PROSES(client) if client.me.is_premium else "⏳ "
    ggl = await EMO.GAGAL(client) if client.me.is_premium else "❌ "
    
    TM = await message.reply(f"<blockquote><b>{prs} ᴍᴇᴍᴘʀᴏsᴇs sᴇᴀʀᴄʜ...</b></blockquote>")
    
    if len(message.command) < 2:
        return await TM.edit(f"<blockquote><b>{ggl} ɢᴜɴᴀᴋᴀɴ ғᴏʀᴍᴀᴛ: <code>.{message.command[0]}</code> [ǫᴜᴇʀʏ]</b></blockquote>")
    
    query = message.text.split(None, 1)[1]
    
    try:
        # Menggunakan bot inline pencari gambar bawaan telegram (misal: @bing atau @pic)
        x = await client.get_inline_bot_results("bing", query)
    except Exception as e:
        return await TM.edit(f"<blockquote><b>{ggl} ɢᴀɢᴀʟ ᴍᴇɴɢᴀᴍʙɪʟ ᴅᴀᴛᴀ ɪɴʟɪɴᴇ:\n<code>{e}</code></b></blockquote>")

    if not x or not x.results:
        return await TM.edit(f"<blockquote><b>{ggl} ɪᴍᴀɢᴇ ᴘʜᴏᴛᴏ ᴛɪᴅᴀᴋ ᴅɪᴛᴇᴍᴜᴋᴀɴ!</b></blockquote>")

    get_media = []
    for X in range(4):
        try:
            # Mengambil hasil acak dari inline bot
            random_res = random.choice(x.results)
            saved = await client.send_inline_bot_result(
                client.me.id, x.query_id, random_res.id
            )
            
            # Ambil kembali pesan yang dikirim ke chat sendiri untuk ditarik file_id-nya
            msg_id = int(saved.updates[1].message.id)
            saved_msg = await client.get_messages(client.me.id, msg_id)
            
            if saved_msg.photo:
                get_media.append(InputMediaPhoto(saved_msg.photo.file_id))
            
            await saved_msg.delete()
        except:
            continue

    if len(get_media) == 0:
        return await TM.edit(f"<blockquote><b>{ggl} ɪᴍᴀɢᴇ ᴘʜᴏᴛᴏ ᴛɪᴅᴀᴋ ᴅɪᴛᴇᴍᴜᴋᴀɴ / ɢᴀɢᴀʟ ᴅɪ-ᴘᴀʀsᴇ!</b></blockquote>")
    
    try:
        await client.send_media_group(
            message.chat.id,
            get_media,
            reply_to_message_id=message.id,
        )
        await TM.delete()
    except Exception as e:
        await TM.edit(f"<blockquote><b>{ggl} ɢᴀɢᴀʟ ᴍᴇɴɢɪʀɪᴍ ᴍᴇᴅɪᴀ ɢʀᴏᴜᴘ:\n<code>{e}</code></b></blockquote>")
