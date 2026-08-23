import random
import asyncio
import os
from io import BytesIO
from PIL import Image, ImageDraw, ImageFont
from datetime import datetime
from fansx import *

__MODULE__ = "ᴛʀᴀɴsғᴇʀ"
__HELP__ = """
<b>『 ғᴀᴋᴇ ᴛʀᴀɴsғᴇʀ v6 』</b>

<b>⌲ ᴘᴇʀɪɴᴛᴀʜ:</b> <code>{0}tf</code> [ɴᴏᴍɪɴᴀʟ] [ʀᴇᴘʟʏ]
<b>⌲ ᴘᴇɴᴊᴇʟᴀsᴀɴ:</b> ɢᴇɴᴇʀᴀᴛᴇ sᴛʀᴜᴋ ᴅᴀɴᴀ ᴍᴏᴅᴇʀɴ ᴀᴄᴀᴋ ɴᴏᴍᴏʀ.
"""

# PATH FONT SISTEM (Biar gak error di VPS lo)
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def format_nominal(text):
    if not text: return 100000
    text = str(text).lower().replace("rp", "").replace(".", "").replace(",", "")
    if 'k' in text:
        try: res = int(text.replace('k', '')) * 1000
        except: res = 100000
    else:
        try: res = int(text)
        except: res = random.randint(10000, 500000)
    return res

def create_dana_struk(nominal, nama_penerima, tgl_sekarang, ref_id):
    # Ukuran Canvas HD (1080x1500)
    width, height = 1080, 1500
    img = Image.new('RGB', (width, height), color='#E8EDF2') # BG Luar Soft Blue-Gray
    draw = ImageDraw.Draw(img)
    
    # --- LOGIKA NOMOR ACAK ---
    no_pengirim = f"0851••••{random.randint(1000, 9999)}"
    prefix_tujuan = random.choice(['52', '12', '53', '21', '59'])
    no_tujuan = f"08{prefix_tujuan}••••{random.randint(1000, 9999)}"

    try:
        f_header = ImageFont.truetype(FONT_BOLD, 55)
        f_nominal = ImageFont.truetype(FONT_BOLD, 95)
        f_title = ImageFont.truetype(FONT_BOLD, 45)
        f_label = ImageFont.truetype(FONT_REG, 40)
        f_value = ImageFont.truetype(FONT_BOLD, 40)
        f_footer = ImageFont.truetype(FONT_REG, 32)
        f_icon = ImageFont.truetype(FONT_BOLD, 65)
    except:
        f_header = f_nominal = f_title = f_label = f_value = f_footer = f_icon = ImageFont.load_default()
    
    # Warna Branding Modern
    DANA_BLUE, TEXT_BLACK, TEXT_GRAY, SUCCESS_GREEN = "#118EEA", "#31353B", "#6D7588", "#12B886"

    # 1. Base Card dengan Shadow & Rounded Corners
    draw.rounded_rectangle([55, 75, 1025, 1355], radius=35, fill="#D1D9E1") # Soft Shadow
    draw.rounded_rectangle([60, 80, 1020, 1350], radius=35, fill="white")
    
    # 2. Header (Biru DANA) - Rounded di atas, flat di bawah
    draw.rounded_rectangle([60, 80, 1020, 280], radius=35, fill=DANA_BLUE)
    draw.rectangle([60, 240, 1020, 280], fill=DANA_BLUE)
    
    draw.text((110, 120), "ᴛʀᴀɴsᴀᴋsɪ ʙᴇʀʜᴀsɪʟ", fill="white", font=f_header)
    draw.text((110, 200), f"ID: {no_pengirim}", fill="#D0E8FA", font=f_footer)

    # Ikon Checklist DANA di kanan atas
    draw.ellipse([870, 110, 970, 210], fill="white")
    ic_bbox = draw.textbbox((0, 0), "✓", font=f_icon)
    ic_w = ic_bbox[2] - ic_bbox[0]
    draw.text(((870 + 970 - ic_w) // 2, 125), "✓", fill=DANA_BLUE, font=f_icon)

    # 3. Nominal (Center Alignment)
    str_nominal = f"Rp{nominal:,}".replace(",", ".")
    nom_bbox = draw.textbbox((0, 0), str_nominal, font=f_nominal)
    w_nom = nom_bbox[2] - nom_bbox[0]
    draw.text(((width - w_nom) // 2, 350), str_nominal, fill=TEXT_BLACK, font=f_nominal)

    # Divider Line Halus
    draw.line([(110, 500), (970, 500)], fill="#E5E7E9", width=4)

    # Judul Rincian
    draw.text((110, 550), "ʀɪɴᴄɪᴀɴ ᴛʀᴀɴsᴀᴋsɪ", fill=TEXT_BLACK, font=f_title)

    # 4. Detail Transaksi (Rata Kanan-Kiri yang Presisi)
    y_pos = 650
    details = [
        ("ᴘᴇɴᴇʀɪᴍᴀ", nama_penerima.upper()),
        ("ɴᴏᴍᴏʀ ᴛᴜᴊᴜᴀɴ", no_tujuan),
        ("ɪᴅ ʀᴇғᴇʀᴇɴsɪ", ref_id),
        ("ᴡᴀᴋᴛᴜ", tgl_sekarang)
    ]

    for label, val in details:
        draw.text((110, y_pos), label, fill=TEXT_GRAY, font=f_label)
        v_bbox = draw.textbbox((0, 0), val, font=f_value)
        v_w = v_bbox[2] - v_bbox[0]
        draw.text((970 - v_w, y_pos), val, fill=TEXT_BLACK, font=f_value)
        y_pos += 105

    draw.line([(110, y_pos + 10), (970, y_pos + 10)], fill="#E5E7E9", width=4)
    y_pos += 60

    # Status
    draw.text((110, y_pos), "sᴛᴀᴛᴜs", fill=TEXT_GRAY, font=f_label)
    status_txt = "ʙᴇʀʜᴀsɪʟ ✓"
    s_bbox = draw.textbbox((0, 0), status_txt, font=f_value)
    s_w = s_bbox[2] - s_bbox[0]
    draw.text((970 - s_w, y_pos), status_txt, fill=SUCCESS_GREEN, font=f_value)

    # 5. Footer Branding (Soft Gray di bawah)
    draw.rounded_rectangle([60, 1250, 1020, 1350], radius=35, fill="#F8F9FA")
    draw.rectangle([60, 1250, 1020, 1300], fill="#F8F9FA") # Flat atasnya
    footer_txt = "ᴠᴇʀɪғɪᴇᴅ ʙʏ ᴀᴜʀᴏʀᴀ ᴘʀᴏᴊᴇᴄᴛ sʏsᴛᴇᴍ"
    f_bbox = draw.textbbox((0, 0), footer_txt, font=f_footer)
    f_w = f_bbox[2] - f_bbox[0]
    draw.text(((width - f_w) // 2, 1285), footer_txt, fill="#A0AAB2", font=f_footer)
    
    return img

@PY.UBOT("tf")
@PY.TOP_CMD
async def fake_tf(client, message):
    args = message.text.split()
    target = message.reply_to_message.from_user if message.reply_to_message else message.from_user
    
    nominal = format_nominal(args[1]) if len(args) > 1 else 100000
    tgl_sekarang = datetime.now().strftime("%d/%m/%Y %H:%M")
    
    ref_id = f"TRX{datetime.now().strftime('%Y%m%d')}{random.randint(100000, 999999)}"
    str_nominal = f"Rp{nominal:,}".replace(",", ".")
    
    nama_penerima = (target.first_name or "User").upper()
    if len(nama_penerima) > 20:
        nama_penerima = nama_penerima[:18] + ".."

    inf = await message.reply("<b>⏳ ɢᴇɴᴇʀᴀᴛɪɴɢ sᴛʀᴜᴋ ᴅᴀɴᴀ...</b>")

    try:
        img = await asyncio.get_event_loop().run_in_executor(
            None, 
            create_dana_struk,
            nominal, nama_penerima, tgl_sekarang, ref_id
        )
        
        output = BytesIO()
        output.name = "struk_aurora.jpg"
        img.save(output, "JPEG", quality=95)
        output.seek(0)

        caption = (
            f"<b>「 🗒️ sᴛʀᴜᴋ ᴛʀᴀɴsғᴇʀ ᴅᴀɴᴀ 」</b>\n\n"
            f"<blockquote>"
            f"<b>🕰️ ᴡᴀᴋᴛᴜ:</b> {tgl_sekarang}\n"
            f"<b>🎟️ ʀᴇғ:</b> <code>{ref_id}</code>\n"
            f"<b>📇 ᴘᴇɴᴇʀɪᴍᴀ:</b> {nama_penerima.lower()}\n"
            f"<b>💸 ɴᴏᴍɪɴᴀʟ:</b> {str_nominal.lower()}\n"
            f"<b>📊 sᴛᴀᴛᴜs:</b> ʙᴇʀʜᴀsɪʟ ✓\n"
            f"──────────────────\n"
            f"<b>©️ ʙʏ: 𝑼𝑺𝑬𝑹𝑩𝑶𝑻 𝑿𝑶𝑹 𝑺𝑨𝑱𝑶</b>"
            f"</blockquote>"
        )

        try:
            # Mencoba mengirim foto terlebih dahulu
            await client.send_photo(
                chat_id=message.chat.id,
                photo=output,
                caption=caption,
                reply_to_message_id=message.reply_to_message.id if message.reply_to_message else None
            )
        except Exception:
            # FIXED: Jika grup tidak mengizinkan media, otomatis fallback mengirim teks biasa
            await client.send_message(
                chat_id=message.chat.id,
                text=caption,
                reply_to_message_id=message.reply_to_message.id if message.reply_to_message else None
            )
        
        await inf.delete()
        try: await message.delete()
        except: pass

    except Exception as e:
        await inf.edit(f"<b>❌ ᴇʀʀᴏʀ:</b> <code>{str(e)}</code>")
