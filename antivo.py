"""
 𝘐𝘕𝘐 𝘊𝘖𝘋𝘌 𝘎𝘜𝘌 𝘚𝘌𝘕𝘋𝘐𝘙𝘐 𝘔𝘌𝘒!! 𝘕𝘎𝘈𝘒𝘜 𝘕𝘎𝘈𝘒𝘜? 𝘙𝘌𝘡𝘌𝘒𝘐 𝘒𝘌𝘛𝘜𝘙𝘜𝘕𝘈𝘕 𝘓𝘖 𝘎𝘈 𝘉𝘌𝘙𝘍𝘈𝘌𝘋𝘈𝘏 1000 𝘛𝘈𝘏𝘜𝘕!!
 𝘊𝘙𝘌𝘋𝘐𝘛𝘚 𝘉𝘠 : @maklocuki
"""
import os
from fansx import *
from pyrogram import filters

__MODULE__ = "ᴀɴᴛɪ-ᴠᴏ"
__HELP__ = f"""
<blockquote><b>ᴀɴᴛɪ-ᴠɪᴇᴡ ᴏɴᴄᴇ (ᴏɴ/ᴏꜰꜰ)</b>

<b>ᴘᴇʀɪɴᴛᴀʜ:</b>
• <code>.antivo</code> [ᴏɴ/ᴏꜰꜰ] - ᴀᴋᴛɪꜰᴋᴀɴ/ᴍᴀᴛɪᴋᴀɴ ᴘᴇɴʏɪᴍᴘᴀɴ ᴍᴇᴅɪᴀ ᴠɪᴇᴡ ᴏɴᴄᴇ.

<i>ᴊɪᴋᴀ ᴀᴋᴛɪꜰ, ꜰᴏᴛᴏ/ᴠɪᴅᴇᴏ "ʟɪʜᴀᴛ ꜱᴇᴋᴀʟɪ" ᴀᴋᴀɴ ᴏᴛᴏᴍᴀᴛɪꜱ ᴅɪᴋɪʀɪᴍ ᴋᴇ ꜱᴀᴠᴇᴅ ᴍᴇꜱꜱᴀɢᴇꜱ ᴀɴᴅᴀ.</i></blockquote>
"""

@PY.UBOT("antivo")
@PY.TOP_CMD
async def _(client, message):
    brhsl = await EMO.BERHASIL(client)
    ggl = await EMO.GAGAL(client)
    args = get_arg(message)
    user_id = client.me.id

    if not args:
        status_db = await get_vars(user_id, "ANTIVO")
        status = "ᴏɴ" if status_db == "True" else "ᴏꜰꜰ"
        return await message.edit(f"❓ ꜱᴛᴀᴛᴜꜱ ᴀɴᴛɪ-ᴠᴏ: `{status}`\nɢᴜɴᴀᴋᴀɴ: `.{message.command[0]} ᴏɴ/ᴏꜰꜰ`")

    if args.lower() == "on":
        await set_vars(user_id, "ANTIVO", "True")
        await message.edit(f"{brhsl} ᴀɴᴛɪ-ᴠɪᴇᴡ ᴏɴᴄᴇ: ᴏɴ")
    elif args.lower() == "off":
        await set_vars(user_id, "ANTIVO", "False")
        await message.edit(f"{ggl} ᴀɴᴛɪ-ᴠɪᴇᴡ ᴏɴᴄᴇ: ᴏꜰꜰ")

@ubot.on_message(filters.incoming & (filters.photo | filters.video), group=11)
async def _(client, message):
    user_id = client.me.id
    if not await get_vars(user_id, "ANTIVO") == "True":
        return

    is_vo = (message.photo and message.photo.ttl_seconds) or (message.video and message.video.ttl_seconds)
    if not is_vo:
        return

    try:
        media = await message.download()
        
        e_robot = await EMO.ROBOT(client)
        e_user = await EMO.MENTION(client)
        e_id = await EMO.UBOT(client)
        e_msg = await EMO.PESAN(client)

        sender_id = message.from_user.id if message.from_user else "Tidak Diketahui"
        nama = message.from_user.first_name if message.from_user else "Anonim"
        username = f"@{message.from_user.username}" if message.from_user.username else "ɴᴏɴᴇ"
        
        # Laporan polosan tanpa bold (bintang 2)
        caption = (
            f"──「 ᴀɴᴛɪ-ᴠɪᴇᴡ ᴏɴᴄᴇ 」──\n\n"
            f"{e_user} ꜰʀᴏᴍ: {nama}\n"
            f"{e_msg} ᴜꜱᴇʀɴᴀᴍᴇ: {username}\n"
            f"{e_id} ɪᴅ: `{sender_id}`\n\n"
            f"──「 {e_robot} Xor sajo 」──"
        )

        if message.photo:
            await client.send_photo("me", photo=media, caption=caption)
        elif message.video:
            await client.send_video("me", video=media, caption=caption)

        if os.path.exists(media):
            os.remove(media)

    except Exception as e:
        print(f"Error VO: {e}")
