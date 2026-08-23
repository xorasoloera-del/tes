from gc import get_objects
from pyrogram.types import (
    InlineQueryResultArticle, 
    InputTextMessageContent, 
    InlineKeyboardMarkup, 
    InlineKeyboardButton
)
from fansx import *

__MODULE__ = "ʙᴜᴛᴛᴏɴ"
__HELP__ = """
<blockquote><b>「 🗒️ ʙᴀɴᴛᴜᴀɴ ᴜɴᴛᴜᴋ ʙᴜᴛᴛᴏɴ 」

⪩ ᴘᴇʀɪɴᴛᴀʜ : <code>.{0}button</code> [ᴛᴇxᴛ] -/ [ʙᴜᴛᴛᴏɴ_ᴛᴇxᴛ]:[ʙᴜᴛᴛᴏɴ_ʟɪɴᴋ]
     | ᴜɴᴛᴜᴋ ᴍᴇᴍʙᴜᴀᴛ ᴛᴏᴍʙᴏʟ ɪɴʟɪɴᴇ (sᴜᴘᴘᴏʀᴛ ʙᴀɴʏᴀᴋ ᴛᴏᴍʙᴏʟ)

📝 ᴄᴏɴᴛᴏʜ sᴀᴍᴘɪɴɢ-sᴀᴍᴘɪɴɢᴀɴ:
<code>.{0}button ᴛᴇxᴛ -/ ᴛᴏᴍʙᴏʟ1:ʟɪɴᴋ1 | ᴛᴏᴍʙᴏʟ2:ʟɪɴᴋ2</code>

📝 ᴄᴏɴᴛᴏʜ ᴀᴛᴀs-ʙᴀᴡᴀʜ (ɢᴜɴᴀᴋᴀɴ ᴇɴᴛᴇʀ):
<code>.{0}button ᴛᴇxᴛ -/ ᴛᴏᴍʙᴏʟ1:ʟɪɴᴋ1
ᴛᴏᴍʙᴏʟ2:ʟɪɴᴋ2</code></b></blockquote>
"""

# Fungsi penentu emoji dinamis (Premium vs Biasa)
async def get_emojis_btn(client):
    if client.me.is_premium:
        return (await EMO.GAGAL(client),)
    else:
        return ("❌",)


# FUNGSI PARSER UNTUK COCOK DENGAN BANYAK TOMBOL (MULTI-BUTTON)
async def create_button(m):
    # Memisahkan teks utama dengan teks tombol menggunakan pembatas "-/"
    get_text = m.text.split(None, 1)[1]
    text_message, button_string = get_text.split("-/", 1)
    
    keyboard = []
    # Mengurai tombol per baris (jika user menekan Enter/baris baru)
    for row in button_string.strip().split("\n"):
        row_buttons = []
        # Mengurai tombol dalam satu baris (jika dipisah menggunakan tanda '|')
        for button in row.split("|"):
            if ":" in button:
                name, url = button.split(":", 1)
                row_buttons.append(
                    InlineKeyboardButton(
                        text=name.strip(), 
                        url=url.strip()
                    )
                )
        if row_buttons:
            keyboard.append(row_buttons)
            
    return InlineKeyboardMarkup(keyboard), text_message.strip()


@PY.UBOT("button")
async def cmd_button(client, message):
    ggl, = await get_emojis_btn(client)

    if len(message.command) < 2:
        return await message.reply(
            f"<blockquote><b>{ggl} ᴘᴇʀɪɴᴛᴀʜ sᴀʟᴀʜ!\nɢᴜɴᴀᴋᴀɴ: <code>{message.text} ᴛᴇxᴛ -/ ʙᴜᴛᴛᴏɴ_ɴᴀᴍᴇ:ʟɪɴᴋ_ᴜʀʟ</code></b></blockquote>"
        )
    
    if "-/" not in message.text:
        return await message.reply(
            f"<blockquote><b>{ggl} sɪʟᴀʜᴋᴀɴ ᴋᴇᴛɪᴋ <code>.help button</code> ᴜɴᴛᴜᴋ ᴍᴇʟɪʜᴀᴛ ᴄᴀʀᴀ ᴍᴇɴɢɢᴜɴᴀᴋᴀɴ ᴘᴇʀɪɴᴛᴀʜ ɪɴɪ</b></blockquote>"
        )
        
    await message.delete()
    try:
        x = await client.get_inline_bot_results(
            bot.me.username, f"get_button {id(message)}"
        )
        msg = message.reply_to_message or message
        await client.send_inline_bot_result(
            message.chat.id, x.query_id, x.results[0].id, reply_to_message_id=msg.id
        )
    except Exception as error:
        await message.reply(f"<blockquote><b>{ggl} ᴛᴇʀᴊᴀᴅɪ ᴋᴇsᴀʟᴀʜᴀɴ:\n<code>{error}</code></b></blockquote>")


@PY.INLINE("^get_button")
async def inline_button(client, inline_query):
    get_id = int(inline_query.query.split(None, 1)[1])
    m = [obj for obj in get_objects() if id(obj) == get_id][0]
    
    # Memproses susunan multi-button dan mengambil teks bersihnya
    buttons, text = await create_button(m)
    
    await client.answer_inline_query(
        inline_query.id,
        cache_time=0,
        results=[
            (
                InlineQueryResultArticle(
                    title="ɢᴇᴛ ʙᴜᴛᴛᴏɴ!",
                    reply_markup=buttons,
                    input_message_content=InputTextMessageContent(text),
                )
            )
        ],
    )
