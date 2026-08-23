import asyncio
import random
from datetime import datetime
from pyrogram import Client, filters
from fansx import *

__MODULE__ = "ᴛʀᴀɴsᴀᴋsɪ"
__HELP__ = """
<blockquote><b>「 🗒️ ʙᴀɴᴛᴜᴀɴ ᴜɴᴛᴜᴋ ᴛʀᴀɴsᴀᴋsɪ 」

⪩ ᴘᴇʀɪɴᴛᴀʜ : <code>.{0}proses</code> [ɪᴛᴇᴍ]
     | ғᴏʀᴍᴀᴛ ʀᴇᴄᴇɪᴘᴛ ᴍᴏᴅᴇʀɴ ᴘᴇsᴀɴᴀɴ ᴅɪᴘʀᴏsᴇs
     
⪩ ᴘᴇʀɪɴᴛᴀʜ : <code>.{0}done</code> [ɪᴛᴇᴍ],[ʜᴀʀɢᴀ],[ᴘᴇᴍʙᴀʏᴀʀᴀɴ]
     | ᴋᴏɴғɪʀᴍᴀsɪ ᴛʀᴀɴsᴀᴋsɪ ʙᴇʀʜᴀsɪʟ sᴇʟᴇsᴀɪ</b></blockquote>
"""

# Fungsi penentu emoji dinamis (Premium vs Biasa)
async def get_emojis_transaksi(client):
    if client.me.is_premium:
        return (
            await EMO.PROSES(client),   # prs
            await EMO.BERHASIL(client), # brhsl
            await EMO.GAGAL(client)     # ggl
        )
    else:
        return ("🔄", "✅", "❌")


@PY.UBOT("proses")
@PY.TOP_CMD
async def proses_handler(client, message):
    prs, brhsl, ggl = await get_emojis_transaksi(client)

    # Validasi Input
    if len(message.command) < 2:
        return await message.reply(f"<blockquote>{ggl} <b>缺陷 ғᴏʀᴍᴀᴛ:</b> <code>.proses ɴᴀᴍᴀ_ɪᴛᴇᴍ</code></blockquote>")

    wait = await message.reply(f"<blockquote>{prs} <b>ᴍᴇᴍᴘʀᴏsᴇs...</b></blockquote>")
    
    try:
        # Ambil nama item (semua teks setelah command)
        name_item = message.text.split(None, 1)[1]

        # Otomatisasi Data
        waktu = datetime.now().strftime("%H:%M WIB")
        order_id = "".join(random.choices("123456789ABCDEF", k=6))

        await asyncio.sleep(2)

        # Layout Modern Receipt
        text = (
            f"📦 <b>ᴘᴇsᴀɴᴀɴ ᴅɪᴘʀᴏsᴇs</b>\n"
            f"━━━━━━━━━━━━━━━━━━\n"
            f"<b>ɪᴛᴇᴍ   :</b> <code>{name_item}</code>\n"
            f"━━━━━━━━━━━━━━━━━━\n"
            f"<b>sᴛᴀᴛᴜs  :</b> ᴘʀᴏᴄᴇssɪɴɢ ▰▰▰▰▰▰▱▱▱\n"
            f"<b>ᴡᴀᴋᴛᴜ  :</b> <code>{waktu}</code>\n"
            f"<b>ɪᴅ      :</b> <code>#{order_id}</code>\n\n"
            f"ᴘʀᴏsᴇs ᴘᴇɴɢᴇʀᴊᴀᴀɴ sᴇᴅᴀɴɢ ʙᴇʀᴊᴀʟᴀɴ ᴍᴏʜᴏɴ ᴛɪᴅᴀᴋ ᴍᴇʟᴀᴋᴜᴋᴀɴ sᴘᴀᴍ\n"
            f"ᴛʜᴀɴᴋ ʏᴏᴜ, ᴡᴇ ʜᴏᴘᴇ ʏᴏᴜ ᴡɪʟʟ ʙᴇ ᴏᴜʀ ᴄᴜsᴛᴏᴍᴇʀ✨\n\n"
            f"<blockquote><b>ᴜsᴇʀʙᴏᴛ ʙʏ <a href='https://t.me/ubotpremxorsajobot'>𝑼𝑺𝑬𝑹𝑩𝑶𝑻 𝑿𝑶𝑹 𝑺𝑨𝑱𝑶</a></b></blockquote>"
        )

        await wait.edit(text, disable_web_page_preview=True)

    except Exception as e:
        await wait.edit(f"<blockquote>{ggl} <b>ᴛᴇʀᴊᴀᴅɪ ᴇʀʀᴏʀ:</b> <code>{str(e)}</code></blockquote>")


@PY.UBOT("done")
@PY.TOP_CMD
async def done_handler(client, message):
    prs, brhsl, ggl = await get_emojis_transaksi(client)
    
    wait = await message.reply(f"<blockquote>{prs} <b>ᴍᴇᴍᴘʀᴏsᴇs...</b></blockquote>")
    await asyncio.sleep(3)

    try:
        # Validasi jika tidak ada input sama sekali
        if len(message.command) < 2:
            return await wait.edit(f"<blockquote>{ggl} <b>ғᴏʀᴍᴀᴛ sᴀʟᴀʜ!</b> ɢᴜɴᴀᴋᴀɴ: <code>.done ɪᴛᴇᴍ,ʜᴀʀɢᴀ,ᴘᴇᴍʙᴀʏᴀʀᴀɴ</code></blockquote>")

        # Ambil input setelah command
        input_text = message.text.split(None, 1)[1]
        
        # Pisahkan berdasarkan koma (item, harga, pembayaran)
        parts = [x.strip() for x in input_text.split(",")]

        if len(parts) < 2:
            return await wait.edit(f"<blockquote>{ggl} <b>ғᴏʀᴍᴀᴛ sᴀʟᴀʜ!</b> ɢᴜɴᴀᴋᴀɴ: <code>.done ɪᴛᴇᴍ,ʜᴀʀɢᴀ,ᴘᴇᴍʙᴀʏᴀʀᴀɴ</code></blockquote>")

        name_item = parts[0]
        price = parts[1]
        # Jika pembayaran tidak diisi, default ke "Lainnya"
        payment = parts[2] if len(parts) > 2 else "<b>ʟᴀɪɴɴʏᴀ</b>"
        
        # Menggunakan datetime otomatis 2026
        time = datetime.now().strftime("%d %b 2026 | %H:%M WIB")

        # Layout Voucher Digital Final
        response = (
            f"✦ <b>ᴛʀᴀɴsᴀᴋsɪ sᴇʟᴇsᴀɪ</b> ✦\n"
            f"━━━━━━━━━━━━━━━━━━\n"
            f"📦 <b>ɪᴛᴇᴍ    :</b> <code>{name_item}</code>\n"
            f"💰 <b>ʜᴀʀɢᴀ   :</b> <code>{price}</code>\n"
            f"💳 <b>ᴍᴇᴛᴏᴅᴇ  :</b> <code>{payment}</code>\n"
            f"━━━━━━━━━━━━━━━━━━\n"
            f"<b>sᴛᴀᴛᴜs  :</b> sᴜᴄᴄᴇssғᴜʟʟʏ ᴘᴀɪᴅ\n"
            f"<b>...ᴅᴀᴛᴇ    :</b> <code>{time}</code>\n\n"
            f"ᴛʜᴀɴᴋ ʏᴏᴜ ғᴏʀ sʜᴏᴘᴘɪɴɢ ᴀᴛ ᴏᴜʀ sᴛᴏʀᴇ, ᴡᴇ ʜᴏᴘᴇ ʏᴏᴜ ᴡɪʟʟ ʙᴇᴄᴏᴍᴇ ᴀ ᴄᴜsᴛᴏᴍᴇʀ ✨\n"
            f"<blockquote><b>ᴜsᴇʀʙᴏᴛ ʙʏ <a href='https://t.me/ubotpremxorsajobot'>𝑼𝑺𝑬𝑹𝑩𝑶𝑻 𝑿𝑶𝑹 𝑺𝑨𝑱𝑶</a></b></blockquote>"
        )

        await wait.edit(response, disable_web_page_preview=True)

    except Exception as e:
        await wait.edit(f"<blockquote>{ggl} <b>ᴛᴇʀᴊᴀᴅɪ ᴇʀʀᴏʀ:</b> <code>{str(e)}</code></blockquote>")
