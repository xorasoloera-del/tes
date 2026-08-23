from PIL import Image, ImageDraw, ImageFont
from io import BytesIO
import textwrap, os, random
from datetime import datetime
from fansx import *
from pyrogram import *

__MODULE__ = "ᴛᴡᴇᴇᴛ"
__HELP__ = """
<blockquote><b>「 𝕏 ʙᴀɴᴛᴜᴀɴ ᴜɴᴛᴜᴋ ᴛᴡᴇᴇᴛ 」

⪩ ᴘᴇʀɪɴᴛᴀʜ : <code>.{0}tweet</code> [ᴛᴇᴋs / ʀᴇᴘʟʏ]
     | sᴛᴀᴛɪsᴛɪᴋ (ʟɪᴋᴇ/ʀᴛ/ᴠɪᴇᴡs) ᴅɪᴀᴄᴀᴋ ᴏᴛᴏᴍᴀᴛɪs ᴀɢᴀʀ ʀᴇᴀʟ.</b></blockquote>
"""

# ===== CONFIG =====
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

if not os.path.exists(FONT_BOLD):
    FONT_BOLD = FONT_REG = "arial.ttf"

BG = "#000000"
WHITE = "#E7E9EA"
GRAY = "#71767B"
LINE = "#2F3336"
WIDTH = 1600

def format_number(num):
    if num >= 1000000:
        return f"{num/1000000:.1f}M"
    elif num >= 1000:
        return f"{num/1000:.1f}K"
    return str(num)

def circle_avatar(img):
    mask = Image.new("L", img.size, 0)
    d = ImageDraw.Draw(mask)
    d.ellipse((0, 0, img.size[0], img.size[1]), fill=255)
    img.putalpha(mask)
    return img

# Fungsi pembantu emoji dinamis agar sinkron dengan database premium/biasa
async def get_tweet_emojis(client):
    if client.me.is_premium:
        return (
            await EMO.BERHASIL(client), 
            await EMO.PROSES(client), 
            await EMO.GAGAL(client)
        )
    else:
        return ("✅", "🔄", "❌")


@PY.UBOT("tweet")
@PY.TOP_CMD
async def tweet_handler(c, m):
    sks, prs, ggl = await get_tweet_emojis(c)
    
    # Logika Support Reply
    if m.reply_to_message:
        text = m.reply_to_message.text or m.reply_to_message.caption
        user = m.reply_to_message.from_user
    else:
        if len(m.command) < 2:
            return await m.reply(f"<blockquote>{ggl} <b>ʙᴇʀɪᴋᴀɴ ᴛᴇᴋs ᴀᴛᴀᴜ ʀᴇᴘʟʏ ᴋᴇ ᴘᴇsᴀɴ!</b></blockquote>")
        text = m.text.split(None, 1)[1]
        user = m.from_user

    if not text:
        return await m.reply(f"<blockquote>{ggl} <b>ᴛᴇᴋs ᴛɪᴅᴀᴋ ᴅɪᴛᴇᴍᴜᴋᴀɴ.</b></blockquote>")

    msg = await m.reply(f"<blockquote>{prs} <b>ɢᴇɴᴇʀᴀᴛɪɴɢ ᴠɪʀᴀʟ ᴛᴡᴇᴇᴛ...</b></blockquote>")

    # ===== Avatar =====
    try:
        if user and user.photo:
            ava_path = await c.download_media(user.photo.big_file_id)
            avatar = Image.open(ava_path).convert("RGBA").resize((90, 90))
            os.remove(ava_path)
        else:
            avatar = Image.new("RGBA", (90, 90), "#444444")
    except:
        avatar = Image.new("RGBA", (90, 90), "#444444")

    avatar = circle_avatar(avatar)

    # ===== Canvas =====
    base = Image.new("RGB", (WIDTH, 1200), BG)
    draw = ImageDraw.Draw(base)

    try:
        bold = ImageFont.truetype(FONT_BOLD, 46)
        reg = ImageFont.truetype(FONT_REG, 42)
        small = ImageFont.truetype(FONT_REG, 30)
    except:
        bold = reg = small = ImageFont.load_default()

    # paste avatar
    base.paste(avatar, (80, 60), avatar)

    # name & username
    name = (user.first_name if user else "User") or "Telegram User"
    username = (user.username if user else "anonymous") or "anonymous"

    draw.text((200, 60), name, font=bold, fill=WHITE)
    name_w = draw.textlength(name, font=bold)
    draw.text((200 + name_w + 10, 62), "✔", font=bold, fill="#1D9BF0") # Verified badge
    draw.text((200, 110), f"@{username}", font=reg, fill=GRAY)

    # tweet text wrap
    y = 200
    for line in textwrap.wrap(text, 50):
        draw.text((80, y), line, font=reg, fill=WHITE)
        y += 58

    # Random Stats Generator
    views = f"{random.randint(100, 999)}.{random.randint(100, 999)} Views"
    retweets = f"{random.randint(1, 50)}.{random.randint(100, 999)}"
    quotes = f"{random.randint(10, 999)}"
    likes = f"{random.randint(50, 999)}.{random.randint(100, 999)}"
    bookmarks = f"{random.randint(100, 999)}"

    # Time format real-time
    now = datetime.now()
    time_str = now.strftime("%I:%M %p · %d %b %Y")

    # Draw Time & Views
    draw.text((80, y + 30), f"{time_str} · ", font=small, fill=GRAY)
    time_w = draw.textlength(f"{time_str} · ", font=small)
    draw.text((80 + time_w, y + 30), views, font=small, fill=WHITE)

    # Divider
    y_div = y + 80
    draw.line((80, y_div, WIDTH - 80, y_div), fill=LINE, width=2)

    # Draw Stats
    y_stat = y_div + 40
    draw.text((80, y_stat), f"{retweets} Retweets", font=small, fill=WHITE)
    draw.text((400, y_stat), f"{quotes} Quotes", font=small, fill=WHITE)
    draw.text((650, y_stat), f"{likes} Likes", font=small, fill=WHITE)
    draw.text((900, y_stat), f"{bookmarks} Bookmarks", font=small, fill=WHITE)

    # Final Crop
    final = base.crop((0, 0, WIDTH, y_stat + 90))
    path = f"tweet_{m.id}.png"
    final.save(path, "PNG")

    await msg.delete()
    await c.send_photo(
        m.chat.id,
        photo=path,
        reply_to_message_id=m.reply_to_message.id if m.reply_to_message else m.id
    )
    
    if os.path.exists(path):
        os.remove(path)
