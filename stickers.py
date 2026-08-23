import asyncio
import os
from PIL import Image
from pyrogram.raw.functions.messages import DeleteHistory, GetStickerSet
from pyrogram.raw.types import InputStickerSetShortName
from fansx import *

__MODULE__ = "ꜱᴛɪᴄᴋᴇʀ"
__HELP__ = """
<blockquote><b>「 🗒️ ʙᴀɴᴛᴜᴀɴ ꜱᴛɪᴄᴋᴇʀ 」

⪩ ᴘᴇʀɪɴᴛᴀʜ : <code>{0}kang</code> [ᴇᴍᴏᴊɪ/ɴᴜᴍʙᴇʀ]
     | ᴍᴇɴɢᴀᴍʙɪʟ ꜱᴛɪᴄᴋᴇʀ/ꜰᴏᴛᴏ/ᴠɪᴅᴇᴏ ᴋᴇ ᴘᴀᴄᴋ ᴀɴᴅᴀ
     
⪩ ᴘᴇʀɪɴᴛᴀʜ : <code>{0}q</code> [ᴄᴏᴜɴᴛ/ᴄᴏʟᴏʀ]
     | ᴍᴇʀᴜʙᴀʜ ᴛᴇxᴛ ᴍᴇɴᴊᴀᴅɪ ꜱᴛɪᴄᴋᴇʀ ᴠɪᴀ ǫᴜᴏᴛʟʏ</b></blockquote>
"""

# Fungsi pembantu untuk cek status premium user secara realtime
async def dapatkan_emoji(client):
    if client.me.is_premium:
        prs = await EMO.PROSES(client)
        brhsl = await EMO.BERHASIL(client)
        ggl = await EMO.GAGAL(client)
    else:
        prs = "⏳ "
        brhsl = "✅ "
        ggl = "❌ "
    return prs, brhsl, ggl

@PY.UBOT("kang")
@PY.TOP_CMD
async def _(client, message):
    prs, brhsl, ggl = await dapatkan_emoji(client)
    
    replied = message.reply_to_message
    if not replied or not (replied.sticker or replied.photo or replied.document or replied.video):
        return await message.reply(f"<blockquote><b>{ggl} ʙᴀʟᴀꜱ ᴋᴇ ꜱᴛɪᴄᴋᴇʀ, ꜰᴏᴛᴏ, ᴀᴛᴀᴜ ᴠɪᴅᴇᴏ!</b></blockquote>")

    Tm = await message.reply(f"<blockquote><b>{prs} ᴍᴇᴍᴘʀᴏꜱᴇꜱ...</b></blockquote>")
    
    u_id = message.from_user.id
    args = message.command[1:]
    pack_num = 1
    emoji_ = "✨"

    if len(args) > 0:
        if args[0].isnumeric():
            pack_num = int(args[0])
            emoji_ = args[1] if len(args) > 1 else "✨"
        else:
            emoji_ = args[0]

    if replied.sticker and not args:
        emoji_ = replied.sticker.emoji or "✨"

    u_name = client.me.username or f"u{u_id}"
    
    media_ = await client.download_media(replied)
    stkr_file = None
    is_video = False
    
    if (replied.sticker and (replied.sticker.is_video or replied.sticker.is_animated)) or \
       (replied.video or (replied.document and replied.document.mime_type.startswith("video/"))):
        is_video = True
        stkr_file = media_
    else:
        stkr_file = f"kang_{u_id}.png"
        try:
            img = Image.open(media_)
            img.thumbnail((512, 512))
            canvas = Image.new("RGBA", (512, 512))
            canvas.paste(img, ((512 - img.size[0]) // 2, (512 - img.size[1]) // 2))
            canvas.save(stkr_file, "PNG")
        except Exception as e:
            if os.path.exists(media_): os.remove(media_)
            return await Tm.edit(f"<blockquote><b>{ggl}ᴇʀʀᴏʀ ᴘʀᴏꜱᴇꜱ: {e}</b></blockquote>")

    pack_type = "video" if is_video else "static"
    packname = f"a{u_id}_{pack_num}_{pack_type}_by_{u_name}"
    packtitle = f"xora {'Video ' if is_video else ''}Vol.{pack_num} (@{u_name})"

    try:
        await client.unblock_user("stickers")
        try:
            await client.invoke(GetStickerSet(stickerset=InputStickerSetShortName(short_name=packname), hash=0))
            exists = True
        except:
            exists = False

        if not exists:
            cmd_awal = "/newvideo" if is_video else "/newpack"
            await client.send_message("stickers", cmd_awal)
            await asyncio.sleep(1)
            await client.send_message("stickers", packtitle)
            await asyncio.sleep(1)
            await client.send_document("stickers", stkr_file)
            await asyncio.sleep(2)
            await client.send_message("stickers", emoji_)
            await asyncio.sleep(1)
            await client.send_message("stickers", "/publish")
            await asyncio.sleep(1)
            await client.send_message("stickers", "/skip")
            await asyncio.sleep(1)
            await client.send_message("stickers", packname)
        else:
            await client.send_message("stickers", "/addsticker")
            await asyncio.sleep(1)
            await client.send_message("stickers", packname)
            await asyncio.sleep(1)
            await client.send_document("stickers", stkr_file)
            await asyncio.sleep(2)
            await client.send_message("stickers", emoji_)
            await asyncio.sleep(1)
            await client.send_message("stickers", "/done")

        await Tm.edit(f"<blockquote><b>{brhsl}ꜱᴛɪᴋᴇʀ ʙᴇʀʜᴀꜱɪʟ ᴅɪ ʙᴜᴀᴛ</b>\n\n<b>ᴘᴀᴄᴋ:</b> <a href='https://t.me/addstickers/{packname}'>{packtitle}</a></blockquote>")

    except Exception as e:
        await Tm.edit(f"<blockquote><b>{ggl}ᴇʀʀᴏʀ: {str(e)}</b></blockquote>")
    finally:
        for f in [media_, stkr_file]:
            if f and os.path.exists(f):
                try: os.remove(f)
                except: pass
        peer = await client.resolve_peer("stickers")
        await client.invoke(DeleteHistory(peer=peer, max_id=0, revoke=True))

@PY.UBOT("q")
@PY.TOP_CMD
async def _(client, message):
    prs, brhsl, ggl = await dapatkan_emoji(client)
    info = await message.reply(f"<blockquote><b>{prs}ᴘʀᴏᴄᴇꜱꜱɪɴɢ...</b></blockquote>", quote=True)
    
    count = 1 
    await client.unblock_user("@QuotLyBot")
    
    if message.reply_to_message:
        if len(message.command) >= 2:
            try:
                count = int(message.command[1])
            except:
                count = 1
        
        msg = [
            i for i in await client.get_messages(
                chat_id=message.chat.id,
                message_ids=range(message.reply_to_message.id, message.reply_to_message.id + count),
                replies=-1,
            )
        ]
        
        try:
            for x in msg:
                await x.forward("@QuotLyBot")
        except:
            pass
            
        await asyncio.sleep(8)
        async for quotly in client.get_chat_history("@QuotLyBot", limit=1):
            if not quotly.sticker:
                await info.edit(f"<blockquote><b>@QuotLyBot {ggl} ᴛɪᴅᴀᴋ ᴅᴀᴘᴀᴛ ᴍᴇʀᴇꜱᴘᴏɴ ᴘᴇʀᴍɪɴᴛᴀᴀɴ</b></blockquote>")
            else:
                sticker = await client.download_media(quotly)
                await message.reply_sticker(sticker, quote=True)
                await info.delete()
                if os.path.exists(sticker): os.remove(sticker)
    else:
        if len(message.command) < 2:
            return await info.edit(f"<blockquote><b>{ggl} ʀᴇᴘʟʏ ᴛᴏ ᴛᴇxᴛ/ᴍᴇᴅɪᴀ</b></blockquote>")
        else:
            await client.send_message("@QuotLyBot", f"/qcolor {message.command[1]}")
            await asyncio.sleep(2)
            async for get in client.get_chat_history("@QuotLyBot", limit=1):
                await info.edit(f"<blockquote><b>{brhsl} ᴡᴀʀɴᴀ ʟᴀᴛᴀʀ ʙᴇʟᴀᴋᴀɴɢ ᴅɪꜱᴇᴛᴇʟ ᴋᴇ: {get.text.split(':')[1]}</b></blockquote>")
    
    user_info = await client.resolve_peer("@QuotLyBot")
    return await client.invoke(DeleteHistory(peer=user_info, max_id=0, revoke=True))
