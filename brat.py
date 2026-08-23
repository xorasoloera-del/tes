import os
import cv2
import numpy as np
import textwrap
import asyncio
from PIL import Image, ImageDraw, ImageFont
from pilmoji import Pilmoji 
from fansx import *

__MODULE__ = "ʙʀᴀᴛ"
__HELP__ = """
<blockquote><b>「 🗒️ ʙᴀɴᴛᴜᴀɴ ᴜɴᴛᴜᴋ ʙʀᴀᴛ 」

⪩ ᴘᴇʀɪɴᴛᴀʜ : <code>.{0}brat</code> [ᴛᴇᴋs]
     | ᴍᴇᴍʙᴜᴀᴛ sᴛɪᴋᴇʀ ʙʀᴀᴛ ᴄᴇɴᴛᴇʀ + ᴇᴍᴏᴊɪ

⪩ ᴘᴇʀɪɴᴛᴀʜ : <code>.{0}vbrat</code> [ᴛᴇᴋs]
     | ᴍᴇᴍʙᴜᴀᴛ sᴛɪᴋᴇʀ ᴠɪᴅᴇᴏ ʙʀᴀᴛ ᴀɴɪᴍᴀsɪ</b></blockquote>
"""

def create_brat_layer(text, size=512):
    img = Image.new("RGB", (size, size), color="white")
    
    font_paths = [
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/freefont/FreeSansBold.ttf",
        "arial.ttf"
    ]
    
    font_path = next((p for p in font_paths if os.path.exists(p)), None)

    lines = textwrap.wrap(text, width=10)
    wrapped_text = "\n".join(lines)

    num_lines = len(lines)
    if num_lines <= 1:
        font_size = 100 if len(text) < 5 else 80
    elif num_lines <= 3:
        font_size = 65
    else:
        font_size = 45
    
    try:
        font = ImageFont.truetype(font_path, font_size) if font_path else ImageFont.load_default()
    except:
        font = ImageFont.load_default()

    with Pilmoji(img) as pilmoji:
        pilmoji.text(
            (size / 2, size / 2), 
            wrapped_text, 
            font=font, 
            fill="black", 
            align="center", 
            anchor="mm"
        )
        
    return img

@PY.UBOT("brat")
@PY.TOP_CMD
async def brat_handler(client, message):
    if len(message.command) < 2:
        return await message.reply("Ketik teksnya, Bos!")

    text = message.text.split(None, 1)[1]
    path = f"brat_{message.from_user.id}.webp"
    
    try:
        img = create_brat_layer(text)
        img.save(path, "WEBP")
        await client.send_sticker(message.chat.id, sticker=path)
    except Exception as e:
        await message.reply(f"Error: {e}")
    finally:
        if os.path.exists(path): os.remove(path)
        await message.delete()

@PY.UBOT("vbrat")
@PY.TOP_CMD
async def vbrat_handler(client, message):
    if len(message.command) < 2:
        return await message.reply("Teks buat video mana?")

    text = message.text.split(None, 1)[1]
    raw_video_path = f"vbrat_raw_{message.from_user.id}.mp4"
    video_path = f"vbrat_{message.from_user.id}.mp4"
    pro = await message.reply("<code>🎬 Memproses Video Brat...</code>")

    fps = 30
    fourcc = cv2.VideoWriter_fourcc(*'mp4v') 
    out = cv2.VideoWriter(raw_video_path, fourcc, fps, (512, 512))

    chars = list(text)
    full_text = ""
    
    max_frames = 85 
    typing_frames = min(len(chars) * 2, 45)
    hold_frames = max_frames - typing_frames

    for i, char in enumerate(chars):
        if i >= typing_frames // 2: break 
        full_text += char
        pil_img = create_brat_layer(full_text)
        cv_frame = cv2.cvtColor(np.array(pil_img), cv2.COLOR_RGB2BGR)
        for _ in range(2): 
            out.write(cv_frame)

    last_frame = cv2.cvtColor(np.array(create_brat_layer(text)), cv2.COLOR_RGB2BGR)
    for _ in range(hold_frames):
        out.write(last_frame)
        
    out.release()

    if os.path.exists(raw_video_path):
        cmd = f"ffmpeg -y -i {raw_video_path} -an -vcodec libx264 -pix_fmt yuv420p {video_path}"
        proc = await asyncio.create_subprocess_shell(
            cmd, stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE
        )
        await proc.communicate()
        if os.path.exists(raw_video_path): os.remove(raw_video_path)

    try:
        await client.send_video(message.chat.id, video=video_path)
        await pro.delete()
    except Exception as e:
        await pro.edit(f"Gagal kirim vbrat: {e}\nPastikan ffmpeg terinstall di VPS.")
    finally:
        if os.path.exists(video_path): os.remove(video_path)
        await message.delete()
