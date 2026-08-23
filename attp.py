import os
import textwrap
from PIL import Image, ImageDraw, ImageFont
from pilmoji import Pilmoji
from fansx import *

__MODULE__ = "ᴀᴛᴛᴘ"
__HELP__ = """
<blockquote><b>「 🗒️ ʙᴀɴᴛᴜᴀɴ ᴜɴᴛᴜᴋ ᴀᴛᴛᴘ 」

⪩ ᴘᴇʀɪɴᴛᴀʜ : <code>.{0}attp</code> [ᴛᴇᴋs]
     | ᴍᴇᴍʙᴜᴀᴛ sᴛɪᴋᴇʀ ᴛᴇᴋs default
⪩ ᴘᴇʀɪɴᴛᴀʜ : <code>.{0}attp</code> [ᴛᴇᴋs] | [ᴡᴀʀɴᴀ]
     | ᴍᴇᴍʙᴜᴀᴛ sᴛɪᴋᴇʀ ᴄᴜsᴛᴏᴍ ᴡᴀʀɴᴀ ᴛᴇᴋs
⪩ ᴘᴇʀɪɴᴛᴀʜ : <code>.{0}attp</code> [ᴛᴇᴋs] | [ᴡᴀʀɴᴀ] | [sᴛʀᴏᴋᴇ]
     | ᴄᴜsᴛᴏᴍ ᴡᴀʀɴᴀ ᴛᴇᴋs ᴅᴀɴ ᴡᴀʀɴᴀ ᴘɪɴɢɢɪʀᴀɴ

📝 Contoh: <code>.attp 𝑼𝑺𝑬𝑹𝑩𝑶𝑻 𝑿𝑶𝑹 𝑺𝑨𝑱𝑶 | yellow | black</code></b></blockquote>
"""

# Fungsi penentu emoji dinamis (Premium vs Biasa)
async def get_emojis_attp(client):
    if client.me.is_premium:
        return (
            await EMO.PROSES(client),   # prs
            await EMO.GAGAL(client)     # ggl
        )
    else:
        return ("🔄", "❌")

def create_attp_layer(text, text_color="#FF007F", stroke_color="white", size=512):
    # Buat kanvas transparan (RGBA)
    img = Image.new("RGBA", (size, size), color=(0, 0, 0, 0))
    
    font_paths = [
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/freefont/FreeSansBold.ttf",
        "arial.ttf"
    ]
    
    font_path = next((p for p in font_paths if os.path.exists(p)), None)

    # Otomatis bungkus teks panjang biar rapi ke bawah
    lines = textwrap.wrap(text, width=12)
    wrapped_text = "\n".join(lines)
    num_lines = len(lines)

    # Kalkulasi ukuran font dinamis biar teks sepanjang apapun gak tabrakan/keluar kanvas
    total_chars = len(text)
    if total_chars < 6:
        font_size = 110
    elif num_lines == 1:
        font_size = 85
    elif num_lines <= 3:
        font_size = 65
    elif num_lines <= 5:
        font_size = 45
    else:
        font_size = 32
    
    try:
        font = ImageFont.truetype(font_path, font_size) if font_path else ImageFont.load_default()
    except:
        font = ImageFont.load_default()

    with Pilmoji(img) as pilmoji:
        pilmoji.text(
            (size / 2, size / 2), 
            wrapped_text, 
            font=font, 
            fill=text_color, 
            align="center", 
            anchor="mm",
            stroke_width=4,
            stroke_fill=stroke_color
        )
        
    return img

@PY.UBOT("attp")
@PY.TOP_CMD
async def attp_handler(client, message):
    prs, ggl = await get_emojis_attp(client)

    if len(message.command) < 2:
        return await message.reply(f"<blockquote><b>{ggl} ᴋᴇᴛɪᴋ ᴛᴇxᴛɴʏᴀ ᴛᴜᴀɴ!</b></blockquote>")

    raw_text = message.text.split(None, 1)[1]
    
    # Set warna bawaan (default)
    t_color = "#FF007F"
    s_color = "white"
    
    # Logika pemisah request warna menggunakan karakter "|"
    if "|" in raw_text:
        parts = [p.strip() for p in raw_text.split("|")]
        text = parts[0]
        if len(parts) > 1 and parts[1]:
            t_color = parts[1]
        if len(parts) > 2 and parts[2]:
            s_color = parts[2]
    else:
        text = raw_text

    path = f"attp_{message.from_user.id}.webp"
    pro = await message.reply(f"<blockquote><b>{prs} ᴍᴇᴍʙᴜᴀᴛ sᴛɪᴋᴇʀ ᴀᴛᴛᴘ...</b></blockquote>")
    
    try:
        img = create_attp_layer(text, text_color=t_color, stroke_color=s_color)
        img.save(path, "WEBP")
        
        await client.send_sticker(message.chat.id, sticker=path)
        await pro.delete()
    except Exception as e:
        await pro.edit(f"<blockquote><b>{ggl} ᴛᴇʀᴊᴀᴅɪ ᴋᴇsᴀʟᴀʜᴀɴ / ᴡᴀʀɴᴀ ᴛɪᴅᴀᴋ ᴠᴀʟɪᴅ:\n<code>{e}</code></b></blockquote>")
    finally:
        if os.path.exists(path): 
            os.remove(path)
        await message.delete()
