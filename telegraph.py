from fansx import *
from telegraph import Telegraph
from pyrogram.enums import ParseMode

telegraph = Telegraph()
telegraph.create_account(short_name="FansX")

__MODULE__ = "ᴛᴇʟᴇɢʀᴀᴘʜ"
__HELP__ = """
<blockquote><b>「 🗒️ ʙᴀɴᴛᴜᴀɴ ᴜɴᴛᴜᴋ ᴛᴇʟᴇɢʀᴀᴘʜ 」

⪩ ᴘᴇʀɪɴᴛᴀʜ : <code>.{0}tg</code> | <code>.{0}telegraph</code> [ᴊᴜᴅᴜʟ] | [ᴛᴇxᴛ]
     | ᴍᴇᴍʙᴜᴀᴛ ʜᴀʟᴀᴍᴀɴ ᴀʀᴛɪᴋᴇʟ ᴛᴇʟᴇɢʀᴀᴘʜ ʙᴀʀᴜ

📝 ᴄᴏɴᴛᴏʜ ʟᴀɴɢsᴜɴɢ:
<code>.{0}tg ᴊᴜᴅᴜʟ ᴀʀᴛɪᴋᴇʟ | ɪsɪ ᴛᴇxᴛ ᴘᴀɴᴊᴀɴɢ ᴅɪ sɪɴɪ</code>

📝 ᴄᴏɴᴛᴏʜ ʀᴇᴘʟʏ ᴘᴇsᴀɴ:
<code>.{0}tg ᴊᴜᴅᴜʟ ᴀʀᴛɪᴋᴇʟ</code> (ʀᴇᴘʟʏ ᴋᴇ ᴛᴇxᴛ ʏᴀɴɢ ᴍᴀᴜ ᴅɪᴊᴀᴅɪᴋᴀɴ ɪsɪ)</b></blockquote>
"""

# Fungsi penentu emoji dinamis (Premium vs Biasa)
async def get_emojis_tg(client):
    if client.me.is_premium:
        return (
            await EMO.BERHASIL(client), # brhsl
            await EMO.GAGAL(client)     # ggl
        )
    else:
        return ("✅", "❌")


@PY.UBOT("tg|telegraph")
async def _(client, message):
    brhsl, ggl = await get_emojis_tg(client)
    title = "Untitled"
    content = None

    user = message.from_user
    author = (
        user.first_name
        if user and user.first_name
        else client.me.first_name
    )

    if message.reply_to_message and message.reply_to_message.text:
        content = message.reply_to_message.text
        if len(message.command) > 1:
            title = message.text.split(None, 1)[1]

    elif "|" in message.text:
        split = message.text.split("|", 1)
        title = split[0].replace(message.command[0], "").strip()
        # Membersihkan sisa karakter titik/prefix jika terbawa di judul
        if title.startswith("."):
            title = title[1:].strip()
        content = split[1].strip()

    if not content:
        return await message.reply(
            f"<blockquote><b>{ggl} ғᴏʀᴍᴀᴛ sᴀʟᴀʜ ᴛᴜᴀɴ!</b>\n\n"
            f"ɢᴜɴᴀᴋᴀɴ: <code>.tg ᴊᴜᴅᴜʟ | ɪsɪ ᴛᴇxᴛ</code> ᴀᴛᴀᴜ ʀᴇᴘʟʏ ᴘᴇsᴀɴ.</blockquote>",
            parse_mode=ParseMode.HTML
        )

    if len(content) > 39000:
        content = content[:39000] + "<br><br><b>[ᴅɪᴘᴀɴɢᴋᴀs ᴏᴛᴏᴍᴀᴛɪs]</b>"

    try:
        page = telegraph.create_page(
            title=title,
            author_name=author,
            html_content=content.replace("\n", "<br>")
        )

        link = f"https://telegra.ph/{page['path']}"

        await message.reply(
            f"<blockquote><b>{brhsl} ʙᴇʀʜᴀsɪʟ ᴅɪᴘᴜʙʟɪsʜ!</b>\n\n"
            f"📌 <b>ᴛɪᴛʟᴇ:</b> {title}\n"
            f"👤 <b>ᴀᴜᴛʜᴏʀ:</b> {author}\n"
            f"🔗 <a href='{link}'>ʙᴜᴋᴀ ᴛᴇʟᴇɢʀᴀᴘʜ</a> Base </b></blockquote>",
            parse_mode=ParseMode.HTML,
            disable_web_page_preview=True
        )

    except Exception as e:
        await message.reply(f"<blockquote><b>{ggl} ᴛᴇʀᴊᴀᴅɪ ᴋᴇsᴀʟᴀʜᴀɴ:\n<code>{e}</code></b></blockquote>")
