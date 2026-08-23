import asyncio
import os
import cv2
from fansx import *

__MODULE__ = "ʙʟᴜʀ"
__HELP__ = """
<blockquote><b>「 🗒️ ʙᴀɴᴛᴜᴀɴ ʙʟᴜʀ 」

⪩ ᴘᴇʀɪɴᴛᴀʜ : <code>.{0}blur</code>
     | ʙʟᴜʀ ɢᴀᴍʙᴀʀ ʏᴀɴɢ ᴅɪʙᴀʟᴀs</b></blockquote>
"""

@PY.UBOT("blur")
@PY.TOP_CMD
async def blur_cmd(client, message):
    reply = message.reply_to_message
    if not reply or not (reply.photo or reply.document):
        return await message.reply("<blockquote>❌ <b>ʙᴀʟᴀs ᴋᴇ ɢᴀᴍʙᴀʀ ᴜɴᴛᴜᴋ ᴅɪʙʟᴜʀ.</b></blockquote>")

    msg = await message.reply("<blockquote>⏳ <b>sᴇᴅᴀɴɢ ᴍᴇᴍᴘʀᴏsᴇs...</b></blockquote>")
    
    try:
        # Download media
        path = await client.download_media(reply, file_name="./downloads/")
        if not path:
            return await msg.edit("<blockquote>❌ <b>ɢᴀɢᴀʟ ᴍᴇɴᴅᴏᴡɴʟᴏᴀᴅ ɢᴀᴍʙᴀʀ.</b></blockquote>")

        # Proses OpenCV
        img = cv2.imread(path)
        if img is None:
            return await msg.edit("<blockquote>❌ <b>ɢᴀɢᴀʟ ᴍᴇᴍʙᴀᴄᴀ ɢᴀᴍʙᴀʀ.</b></blockquote>")

        # Gaussian Blur (Nilai 35,35 bisa disesuaikan)
        blurred_img = cv2.GaussianBlur(img, (35, 35), 0)
        
        output_path = "blurred.jpg"
        cv2.imwrite(output_path, blurred_img)

        # Kirim hasil
        await client.send_photo(
            message.chat.id,
            photo=output_path,
            reply_to_message_id=message.id
        )
        
        await msg.delete()
    except Exception as e:
        await msg.edit(f"<blockquote>❌ <b>ᴇʀʀᴏʀ:</b> <code>{str(e)}</code></blockquote>")
    finally:
        # Cleanup (hapus file sampah)
        if os.path.exists(path):
            os.remove(path)
        if 'output_path' in locals() and os.path.exists(output_path):
            os.remove(output_path)
