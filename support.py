from fansx import *
import asyncio
from pyrogram.types import InlineKeyboardButton, InlineKeyboardMarkup

SUPPORT = []

@PY.CALLBACK("^support")
async def support_callback(client, callback_query):
    user_id = int(callback_query.from_user.id)
    full_name = f"{callback_query.from_user.first_name} {callback_query.from_user.last_name or ''}"
    
    await callback_query.message.delete()
    if user_id not in SUPPORT:
        SUPPORT.append(user_id)
        
    try:
        button = [
            [InlineKeyboardButton("ʙᴀᴛᴀʟᴋᴀɴ", callback_data=f"batal {user_id}")]
        ]
        pesan = await client.ask(
            user_id,
            f"<b>ꜱɪʟᴀʜᴋᴀɴ ᴋɪʀɪᴍ ᴘᴇʀᴛᴀɴʏᴀᴀɴ ᴀɴᴅᴀ: {full_name}</b>",
            reply_markup=InlineKeyboardMarkup(button),
            timeout=90,
        )
    except asyncio.TimeoutError:
        if user_id in SUPPORT:
            SUPPORT.remove(user_id)
        return await client.send_message(user_id, "<b>ᴘᴇᴍʙᴀᴛᴀʟᴀɴ ᴏᴛᴏᴍᴀᴛɪꜱ (ᴛɪᴍᴇᴏᴜᴛ)</b>")

    if user_id not in SUPPORT:
        return

    try:
        buttons = [
            [
                InlineKeyboardButton("📇 ᴘʀᴏꜰɪʟ", callback_data=f"profil {user_id}"),
                InlineKeyboardButton("ᴊᴀᴡᴀʙ 🧾", callback_data=f"jawab_pesan {user_id}"),
            ],
        ]
        # Copy ke Owner
        await pesan.copy(OWNER_ID, reply_markup=InlineKeyboardMarkup(buttons))
        
        # Hapus ID dari list SEBELUM konfirmasi selesai
        if user_id in SUPPORT:
            SUPPORT.remove(user_id)
            
        # Kirim pesan baru, jangan edit request ask agar sesi benar-benar tutup
        return await client.send_message(user_id, f"<b>ᴘᴇʀᴛᴀɴʏᴀᴀɴ ᴀɴᴅᴀ ꜱᴜᴅᴀʜ ᴛᴇʀᴋɪʀɪᴍ : {full_name}</b>")
    except Exception as error:
        if user_id in SUPPORT:
            SUPPORT.remove(user_id)
        return await client.send_message(user_id, f"ᴇʀʀᴏʀ: {error}")


@PY.CALLBACK("^jawab_pesan")
async def jawab_pesan_callback(client, callback_query):
    # ID Admin yang klik tombol
    admin_id = int(callback_query.from_user.id)
    full_name_admin = f"{callback_query.from_user.first_name} {callback_query.from_user.last_name or ''}"
    
    # ID User yang mau dibalas (diambil dari callback data)
    target_user_id = int(callback_query.data.split()[1])
    
    if admin_id not in SUPPORT:
        SUPPORT.append(admin_id)
        
    try:
        button = [
            [InlineKeyboardButton("ʙᴀᴛᴀʟᴋᴀɴ", callback_data=f"batal {admin_id}")]
        ]
        pesan = await client.ask(
            admin_id,
            f"<b>ꜱɪʟᴀʜᴋᴀɴ ᴋɪʀɪᴍ ʙᴀʟᴀꜱᴀɴ ᴀɴᴅᴀ: {full_name_admin}</b>",
            reply_markup=InlineKeyboardMarkup(button),
            timeout=300,
        )
    except asyncio.TimeoutError:
        if admin_id in SUPPORT:
            SUPPORT.remove(admin_id)
        return await client.send_message(admin_id, "<b>ᴘᴇᴍʙᴀᴛᴀʟᴀɴ ᴏᴛᴏᴍᴀᴛɪꜱ (ᴛɪᴍᴇᴏᴜᴛ)</b>")

    if admin_id not in SUPPORT:
        return

    try:
        # Tombol agar user bisa membalas admin kembali
        buttons = [[InlineKeyboardButton("ᴊᴀᴡᴀʙ 🧾", callback_data=f"jawab_pesan {admin_id}")]]
        
        # Kirim jawaban ke user target
        await pesan.copy(target_user_id, reply_markup=InlineKeyboardMarkup(buttons))
        
        if admin_id in SUPPORT:
            SUPPORT.remove(admin_id)
            
        # Gunakan send_message baru agar sesi ask tidak ter-trigger ulang
        return await client.send_message(admin_id, f"<b>ʙᴀʟᴀꜱᴀɴ ᴀɴᴅᴀ ᴛᴇʟᴀʜ ᴛᴇʀᴋɪʀɪᴍ : {full_name_admin}</b>")
    except Exception as error:
        if admin_id in SUPPORT:
            SUPPORT.remove(admin_id)
        return await client.send_message(admin_id, f"ᴇʀʀᴏʀ: {error}")


@PY.CALLBACK("^profil")
async def profil_callback(client, callback_query):
    user_id = int(callback_query.data.split()[1])
    try:
        get = await client.get_users(user_id)
        full_name = f"{get.first_name} {get.last_name or ''}"
        msg = (
            f"<b>👤 <a href=tg://user?id={get.id}>{full_name}</a></b>\n"
            f"<b> ┣ ɪᴅ ᴘᴇɴɢɢᴜɴᴀ:</b> <code>{get.id}</code>\n"
            f"<b> ┣ ɴᴀᴍᴀ ᴅᴇᴘᴀɴ:</b> {get.first_name}\n"
        )
        if get.last_name:
            msg += f"<b> ┣ ɴᴀᴍᴀ ʙᴇʟᴀᴋᴀɴɢɴʏᴀ:</b> {get.last_name}\n"
        if get.username:
            msg += f"<b> ┣ ᴜꜱᴇʀɴᴀᴍᴇ:</b> @{get.username}\n"
        msg += f"<b> ┗ ʙᴏᴛ: {client.me.mention}</b>"
        
        buttons = [[InlineKeyboardButton(f"{full_name}", url=f"tg://openmessage?user_id={get.id}")]]
        await callback_query.message.reply_text(msg, reply_markup=InlineKeyboardMarkup(buttons))
    except Exception as why:
        await callback_query.message.reply_text(str(why))


@PY.CALLBACK("^batal")
async def batal_callback(client, callback_query):
    user_id = int(callback_query.data.split()[1])
    if user_id in SUPPORT:
        try:
            SUPPORT.remove(user_id)
            await callback_query.message.delete()
            buttons = BTN.START(callback_query)
            return await client.send_message(
                user_id,
                MSG.START(callback_query),
                reply_markup=InlineKeyboardMarkup(buttons),
            )
        except Exception as why:
            await callback_query.message.delete()
            await client.send_message(user_id, f"<b>ɢᴀɢᴀʟ ᴅɪ ʙᴀᴛᴀʟᴋᴀɴ! {why}</b>")
