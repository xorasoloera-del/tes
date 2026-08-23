import asyncio
from pyrogram import Client, filters
from pyrogram.enums import ParseMode
from pyrogram.types import Message
from fansx.core.helpers.msg_type import ReplyCheck
from fansx.core.database import get_list_from_vars
from fansx import *

# Fungsi penentu emoji dinamis (Premium vs Biasa)
async def get_emojis_bc(client):
    if client.me.is_premium:
        return (
            await EMO.PROSES(client),   # prs
            await EMO.BERHASIL(client), # brhsl
            await EMO.GAGAL(client)     # ggl
        )
    else:
        return ("🔄", "✅", "❌")


@ubot.on_message(filters.command("unprem") & filters.me)
async def jwbsalamlngkp(client: Client, message: Message):
    await asyncio.gather(
        message.delete(),
        client.send_message(
            message.chat.id,
            "<blockquote><b>ᴍᴀsᴜᴋᴀɴ ɪᴅ / ᴜsᴇʀɴᴀᴍᴇ ᴘᴇɴɢɢᴜɴᴀ</b></blockquote>",
            reply_to_message_id=ReplyCheck(message),
        ),
    )


@PY.BOT("bc")
@PY.OWNER
async def broadcast_bot(client, message):
    prs, brhsl, ggl = await get_emojis_bc(client)
    
    msg = await message.reply(
        f"<blockquote><b>{prs} ᴍᴇᴍᴜʟᴀɪ ᴘᴇɴʏɪᴀʀᴀɴ...</b></blockquote>",
        quote=True
    )

    if not message.reply_to_message:
        return await msg.edit(f"<blockquote><b>{ggl} ᴍᴏʜᴏɴ ʙᴀʟᴀs ᴋᴇ ᴘᴇsᴀɴ ᴛᴜᴀɴ</b></blockquote>")

    done = 0
    failed = 0

    users = await get_list_from_vars(client.me.id, "SAVED_USERS")

    for user_id in users:
        try:
            await message.reply_to_message.forward(user_id)
            done += 1
        except Exception:
            failed += 1

    return await msg.edit(
        f"<blockquote><b>🗒️ ʙʀᴏᴀᴅᴄᴀsᴛ sᴇʟᴇsᴀɪ</b>\n"
        f"<b>{brhsl} ᴛᴇʀᴋɪʀIM :</b> <code>{done}</code>\n"
        f"<b>{ggl} ɢᴀɢᴀʟ :</b> <code>{failed}</code></blockquote>",
        parse_mode=ParseMode.HTML
    )
