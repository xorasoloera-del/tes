"""
 𝘐𝘕𝘐 𝘊𝘖𝘋𝘌 𝘎𝘜𝘌 𝘚𝘌𝘕𝘋𝘐𝘙𝘐 𝘔𝘌𝘒!! 𝘕𝘎𝘈𝘒𝘜 𝘕𝘎𝘈𝘒𝘜? 𝘙𝘌𝘡𝘌𝘒𝘐 𝘒𝘌𝘛𝘜𝘙𝘜𝘕𝘈𝘕 𝘓𝘖 𝘎𝘈 𝘉𝘌𝘙𝘍𝘈𝘌𝘋𝘈𝘏 1000 𝘛𝘈𝘏𝘜𝘕!!
 𝘊𝘙𝘌𝘋𝘐𝘛𝘚 𝘉𝘠 : @drugssynthetic
"""
import asyncio
import importlib
from datetime import datetime

from pyrogram.enums import SentCodeType
from pyrogram.errors import *
from pyrogram.types import *
from pyrogram.raw import functions

from fansx import *


@PY.BOT("start")
@PY.START
@PY.PRIVATE
async def _(client, message):
    user_id = message.from_user.id
    buttons = BTN.START(message)
    msg = MSG.START(message)
    pantek = "https://files.catbox.moe/2x4op7.jpg"

    await bot.send_photo(
        user_id, 
        pantek, 
        caption=msg, 
        reply_markup=InlineKeyboardMarkup(buttons) if buttons else None
    )


@PY.CALLBACK("bahan")
async def _(client, callback_query):
    user_id = callback_query.from_user.id
    if user_id in ubot._get_my_id:
        buttons = [
            [InlineKeyboardButton("🔃 ʀᴇꜱᴛᴀʀᴛ", callback_data=f"ress_ubot_user")],
            [InlineKeyboardButton("ᴋᴇᴍʙᴀʟɪ", callback_data=f"home {user_id}")],
        ]
        return await callback_query.edit_message_text(
            f"""
<blockquote><b>anda sudah membuat userbot. Jika userbot anda tidak bisa digunakan silakan tekan tombol restart pada bot</b></blockquote>
""",
            disable_web_page_preview=True,
            reply_markup=InlineKeyboardMarkup(buttons),
        )
    elif len(ubot._ubot) + 1 > MAX_BOT:
        buttons = [
            [InlineKeyboardButton("◀️ ᴋᴇᴍʙᴀʟɪ", callback_data=f"home {user_id}")],
        ]
        return await callback_query.edit_message_text(
            f"""
<blockquote><b><b>❌ tidak bisa membuat userbot</b>

<b>📚 karena maksimal userbot adalah {Fonts.smallcap(str(len(ubot._ubot)))} telah tercapai</b>

<b>☎️ silakan hubungi : <a href=tg://openmessage?user_id={OWNER_ID}>admin</a>Jika mau dibuatkan userbot seperti saya</b></blockquote>
""",
            disable_web_page_preview=True,
            reply_markup=InlineKeyboardMarkup(buttons),
        )
    premium_users, ultra_premium_users = await get_list_from_vars(client.me.id, "PREM_USERS"), await get_list_from_vars(client.me.id, "ULTRA_PREM")
    if user_id not in premium_users and user_id not in ultra_premium_users:
        buttons = [
            [InlineKeyboardButton("✅ ʟᴀɴᴊᴜᴛᴋᴀɴ", callback_data="bayar_dulu")],
            [InlineKeyboardButton("◀️ ᴋᴇᴍʙᴀʟɪ", callback_data=f"home {user_id}")],
        ]
        return await callback_query.edit_message_text(
            MSG.POLICY(),
            disable_web_page_preview=True,
            reply_markup=InlineKeyboardMarkup(buttons),
        )
    else:
        buttons = [[InlineKeyboardButton("✅ ʟᴀɴᴊᴜᴛᴋᴀɴ", callback_data="buat_ubot")]]
        return await callback_query.edit_message_text(
            """
<blockquote><b>anda telah membeli userbot silakan tekan tombol lanjutkan untuk membuat userbot</b></blockquote>
""",
            disable_web_page_preview=True,
            reply_markup=InlineKeyboardMarkup(buttons),
        )


@PY.CALLBACK("status")
async def _(client, callback_query):
    user_id = callback_query.from_user.id
    if user_id in ubot._get_my_id:
        buttons = [
            [InlineKeyboardButton("✅ ᴋᴇᴍʙᴀʟɪ", callback_data=f"home {user_id}")],
        ]
        exp = await get_expired_date(user_id)
        prefix = await get_pref(user_id)
        waktu = exp.strftime("%d-%m-%Y") if exp else "None"
        return await callback_query.edit_message_text(
            f"""
<blockquote>sᴛᴀᴛᴜs ᴜsᴇʀʙᴏᴛ
  📊 ꜱᴛᴀᴛᴜꜱ : ᴘʀᴇᴍɪᴜᴍ
  🧩 ᴘʀᴇꜰɪxᴇꜱ : {prefix[0]}
  🕰️ ᴇxᴘɪʀᴇᴅ_ᴏɴ : {waktu}</b></blockquote>
""",
            disable_web_page_preview=True,
            reply_markup=InlineKeyboardMarkup(buttons),
        )
    else:
        buttons = [
            [InlineKeyboardButton("⭐ ʙᴇʟɪ ᴘʀᴇᴍɪᴜᴍ", callback_data=f"bahan")],
            [InlineKeyboardButton("◀️ ᴋᴇᴍʙᴀʟɪ", callback_data=f"home {user_id}")],
        ]
        return await callback_query.edit_message_text(
            f"""
<blockquote><b>❌ ᴍᴀᴀꜰ ᴀɴᴅᴀ ʙᴇʟᴜᴍ ᴍᴇᴍʙᴇʟɪ ᴜꜱᴇʀʙᴏᴛ, ꜱɪʟᴀᴋᴀɴ ᴍᴇᴍʙᴇʟɪ ᴛᴇʀʟᴇʙɪʜ ᴅᴀʜᴜʟᴜ.</b></blockquote>
""",
            disable_web_page_preview=True,
            reply_markup=InlineKeyboardMarkup(buttons),
    )


# =========================================================
# HANDLER PENGATURAN DAN INLINE STATUS INTEGRASI
# =========================================================

@PY.CALLBACK("pengaturan")
async def _(client, callback_query):
    user_id = callback_query.from_user.id
    
    # DI SINI TANPA LARANGAN: Siapa pun bisa klik tanpa dimarahi
    exp = await get_expired_date(user_id)
    prefix = await get_pref(user_id)
    waktu = exp.strftime("%d-%m-%Y") if exp else "None"
    current_prefix = prefix[0] if prefix else "."

    buttons = [
        [
            InlineKeyboardButton("⚙️ ᴄᴜsᴛᴏᴍ ᴘʀᴇғɪx", callback_data="custom_prefix"),
            InlineKeyboardButton("🔄 ʀᴇsᴇᴛ ᴘʀᴇғɪx", callback_data="reset_prefix")
        ],
        [
            InlineKeyboardButton("🔃 ʀᴇꜱᴛᴀʀᴛ ᴜʙᴏᴛ", callback_data="ress_ubot_user")
        ],
        [InlineKeyboardButton("◀️ ᴋᴇᴍʙᴀʟɪ", callback_data=f"home {user_id}")]
    ]
    
    return await callback_query.edit_message_text(
        f"""
<blockquote><b>⚙️ ᴘᴇɴɢᴀᴛᴜʀᴀɴ & sᴛᴀᴛᴜs ᴜsᴇʀʙᴏᴛ</b>

📊 <b>sᴛᴀᴛᴜs:</b> {"ᴘʀᴇᴍɪᴜᴍ" if user_id in ubot._get_my_id else "ᴛɪᴅᴀᴋ ᴀᴋᴛɪғ"}
🧩 <b>ᴘʀᴇꜰɪxᴇs:</b> <code>{current_prefix}</code>
🕰️ <b>ᴇxᴘɪʀᴇᴅ_ᴏɴ:</b> <code>{waktu}</code>

<i>Silakan pilih menu di bawah untuk mengubah prefix atau merestart Userbot Anda.</i></blockquote>
""",
        disable_web_page_preview=True,
        reply_markup=InlineKeyboardMarkup(buttons),
    )


@PY.CALLBACK("custom_prefix")
async def _(client, callback_query):
    user_id = callback_query.from_user.id
    
    # Tombol ini memarahi user jika tidak punya akses
    if user_id not in ubot._get_my_id:
        return await callback_query.answer("LO GADA AKSES KNTL, BELI USERBOT DULU!", True)
        
    try:
        await callback_query.message.delete()
        ask_prefix = await bot.ask(
            user_id,
            "<blockquote><b>Silakan kirim prefix custom yang ingin Anda gunakan.</b>\n\nContoh: <code>.</code> atau <code>!</code></blockquote>",
            timeout=60
        )
    except asyncio.TimeoutError:
        return await bot.send_message(user_id, "<blockquote>⚠️ Waktu habis, silakan coba lagi.</blockquote>")
        
    if ask_prefix.text:
        new_pref = ask_prefix.text.strip()
        await set_pref(user_id, [new_pref])
        await bot.send_message(
            user_id, 
            f"<blockquote><b>✅ Berhasil mengubah prefix menjadi: <code>{new_pref}</code>\nSilakan lakukan /restart ubot agar sinkron.</b></blockquote>"
        )


@PY.CALLBACK("reset_prefix")
async def _(client, callback_query):
    user_id = callback_query.from_user.id
    
    # Tombol ini memarahi user jika tidak punya akses
    if user_id not in ubot._get_my_id:
        return await callback_query.answer("LO GADA AKSES KNTL, GAUSAH SOK-SOKAN RESET!", True)
        
    await set_pref(user_id, ["."])
    await callback_query.answer("✅ Prefix berhasil direset ke default (.)", True)
    
    exp = await get_expired_date(user_id)
    waktu = exp.strftime("%d-%m-%Y") if exp else "None"
    
    buttons = [
        [
            InlineKeyboardButton("⚙️ ᴄᴜsᴛᴏᴍ ᴘʀᴇғɪx", callback_data="custom_prefix"),
            InlineKeyboardButton("🔄 ʀᴇsᴇᴛ ᴘʀᴇғɪx", callback_data="reset_prefix")
        ],
        [InlineKeyboardButton("🔃 ʀᴇꜱᴛᴀʀᴛ ᴜʙᴏᴛ", callback_data="ress_ubot_user")],
        [InlineKeyboardButton("◀️ ᴋᴇᴍʙᴀʟɪ", callback_data=f"home {user_id}")]
    ]
    
    await callback_query.edit_message_text(
        f"""
<blockquote><b>⚙️ ᴘᴇɴɢᴀᴛᴜʀᴀɴ & sᴛᴀᴛᴜs ᴜsᴇʀʙᴏᴛ</b>

📊 <b>sᴛᴀᴛᴜs:</b> ᴘʀᴇᴍɪᴜᴍ
🧩 <b>ᴘʀᴇꜰɪxᴇs:</b> <code>.</code>
🕰️ <b>ᴇxᴘɪʀᴇᴅ_ᴏɴ:</b> <code>{waktu}</code>

<i>Silakan pilih menu di bawah untuk mengubah prefix atau merestart Userbot Anda.</i></blockquote>
""",
        disable_web_page_preview=True,
        reply_markup=InlineKeyboardMarkup(buttons),
    )


@PY.CALLBACK("ress_ubot_user")
async def _(client, callback_query):
    user_id = callback_query.from_user.id
    
    # Tombol ini memarahi user jika tidak punya akses
    if user_id not in ubot._get_my_id:
        return await callback_query.answer("LO GADA AKSES BEGO, APA YANG MAU DI RESTART?!", True)
        
    for X in ubot._ubot:
        if user_id == X.me.id:
            for _ubot_ in await get_userbots():
                if X.me.id == int(_ubot_["name"]):
                    try:
                        ubot._ubot.remove(X)
                        ubot._get_my_id.remove(X.me.id)
                        UB = Ubot(**_ubot_)
                        await UB.start()
                        for mod in loadModule():
                            importlib.reload(importlib.import_module(f"fansx.modules.{mod}"))
                        return await callback_query.edit_message_text(
                            f"✅ ʀᴇꜱᴛᴀʀᴛ ʙᴇʀʜᴀꜱɪʟ ᴅɪʟᴀᴋᴜᴋᴀɴ !\n\n ɴᴀᴍᴇ: {UB.me.first_name} {UB.me.last_name or ''} | {UB.me.id}"
                        )
                    except Exception as error:
                        return await callback_query.edit_message_text(f"{error}")

# =========================================================


@PY.CALLBACK("buat_ubot")
async def _(client, callback_query):
    user_id = callback_query.from_user.id
    if user_id in ubot._get_my_id:
        buttons = [
            [InlineKeyboardButton("⚙️ ʀᴇꜱᴛᴀʀᴛ", callback_data=f"ress_ubot_user")],
            [InlineKeyboardButton("◀️ ᴋᴇᴍʙᴀʟɪ", callback_data=f"home {user_id}")],
        ]
        return await callback_query.edit_message_text(
            f"""
<blockquote><b>anda sudah membuat userbot. Jika userbot anda tidak bisa digunakan silakan tekan tombol restart pada bot</b></blockquote>
""",
            disable_web_page_preview=True,
            reply_markup=InlineKeyboardMarkup(buttons),
        )
    elif len(ubot._ubot) + 1 > MAX_BOT:
        buttons = [
            [InlineKeyboardButton("◀️ ᴋᴇᴍʙᴀʟɪ", callback_data=f"home {user_id}")],
        ]
        return await callback_query.edit_message_text(
            f"""
<blockquote><b><b>❌ ᴛɪᴅᴀᴋ ʙɪsᴀ ᴍᴇᴍᴜʙᴜᴀᴛ ᴜsᴇʀʙᴏᴛ!</b>

<b>📚 karena maksimal userbot adalah {Fonts.smallcap(str(len(ubot._ubot)))} telah tercapai</b>

<b>☎️ silakan hubungi : <a href=tg://openmessage?user_id={OWNER_ID}>admin</a>Jika mau dibuatkan userbot</b></blockquote>
""",
            disable_web_page_preview=True,
            reply_markup=InlineKeyboardMarkup(buttons),
        )
    premium_users, ultra_premium_users = await get_list_from_vars(client.me.id, "PREM_USERS"), await get_list_from_vars(client.me.id, "ULTRA_PREM")
    if user_id not in premium_users and user_id not in ultra_premium_users:
        buttons = [
            [InlineKeyboardButton("⭐ ʙᴇʟɪ ᴘʀᴇᴍɪᴜᴍ", callback_data="bahan")],
            [InlineKeyboardButton("◀️ ᴋᴇᴍʙᴀʟɪ", callback_data=f"home {user_id}")],
        ]
        return await callback_query.edit_message_text(
            f"""
<blockquote><b>❌ ᴍᴀᴀꜰ ᴀɴᴅᴀ ʙᴇʟᴜᴍ ᴍᴇᴍʙᴇʟɪ ᴜꜱᴇʀʙᴏᴛ, ꜱɪʟᴀᴋᴀɴ ᴍᴇᴍʙᴇʟɪ ᴛᴇʀʟᴇʙɪʜ ᴅᴀʜᴜʟᴜ</b></blockquote>
""",
            disable_web_page_preview=True,
            reply_markup=InlineKeyboardMarkup(buttons),
        )
    else:
        buttons = [[InlineKeyboardButton("✅ ʟᴀɴᴊᴜᴛᴋᴀɴ", callback_data="add_ubot")]]
        return await callback_query.edit_message_text(
            """
<blockquote><b>☑️ sɪʟᴀʜᴋᴀɴ ᴋʟɪᴋ ᴛᴏᴍʙᴏɪ ᴅɪʙᴀᴡᴀʜ</b></blockquote>
""",
            disable_web_page_preview=True,
            reply_markup=InlineKeyboardMarkup(buttons),
        )

@PY.CALLBACK("bayar_dulu")
async def _(client, callback_query):
    user_id = callback_query.from_user.id
    buttons = BTN.PLUS_MINUS(1, user_id)
    return await callback_query.edit_message_text(
        MSG.TEXT_PAYMENT(20, 20, 1),
        disable_web_page_preview=True,
        reply_markup=InlineKeyboardMarkup(buttons),
    )


@PY.CALLBACK("add_ubot")
async def _(client, callback_query):
    user_id = callback_query.from_user.id
    await callback_query.message.delete()
    
    buttons_kontak = ReplyKeyboardMarkup(
        [[KeyboardButton("📱 ᴋɪʀɪᴍ ᴋᴏɴᴛᴀᴋ ꜱᴀʏᴀ", request_contact=True)]],
        resize_keyboard=True,
        one_time_keyboard=True
    )

    try:
        phone = await bot.ask(
            user_id,
            (
                "<blockquote><b>sɪʟᴀʜᴋᴀɴ ᴋʟɪᴋ ᴛᴏᴍʙᴏʟ ᴅɪ ʙᴀᴡᴀʜ ɪɴɪ ᴜɴᴛᴜᴋ ᴍᴇᴍʙᴀɢɪᴋᴀɴ ɴᴏᴍᴏʀ ᴛᴇʟᴇᴘᴏɴ ᴛᴇʟᴇɢʀᴀᴍ ᴀɴᴅᴀ.\n"
                "\nɢᴜɴᴀᴋᴀɴ /cancel ᴜɴᴛᴜᴋ ᴍᴇᴍʙᴀᴛᴀʟᴋᴀɴ ᴘʀᴏsᴇs ᴍᴇᴍʙᴜᴀᴛ ᴜsᴇʀʙᴏᴛ</b></blockquote>"
            ),
            reply_markup=buttons_kontak,
            timeout=300,
        )
    except asyncio.TimeoutError:
        return await bot.send_message(user_id, "<blockquote>ᴘᴇᴍʙᴀᴛᴀʟᴀɴ ᴏᴛᴏᴍᴀᴛɪꜱ!\nɴɢᴜɴᴀᴋᴀɴ /start ᴜɴᴛᴜᴋ ᴍᴇᴍᴜʟᴀɪ ᴜʟᴀɴɢ</blockquote>", reply_markup=ReplyKeyboardRemove())

    if await is_cancel(callback_query, phone.text):
        return await bot.send_message(user_id, "<blockquote>ᴘᴇᴍʙᴀᴛᴀʟᴀɴ ᴏᴛᴏᴍᴀᴛɪꜱ!</blockquote>", reply_markup=ReplyKeyboardRemove())

    phone_number = phone.contact.phone_number if phone.contact else phone.text
    
    msg_otp = Fonts.smallcap("ᴍᴇɴɢɪʀɪᴍ ᴋᴏᴅᴇ ᴏᴛᴘ...")
    await bot.send_message(user_id, f"<blockquote><b>{msg_otp}</b></blockquote>", reply_markup=ReplyKeyboardRemove())

    new_client = Ubot(
        name=str(callback_query.id),
        api_id=API_ID,
        api_hash=API_HASH,
        in_memory=False,
    )
    
    await new_client.connect()
    try:
        code = await new_client.send_code(phone_number.strip())
    except ApiIdInvalid as AID:
        await new_client.disconnect()
        return await bot.send_message(user_id, AID)
    except PhoneNumberInvalid as PNI:
        await new_client.disconnect()
        return await bot.send_message(user_id, PNI)
    except PhoneNumberFlood as PNF:
        await new_client.disconnect()
        return await bot.send_message(user_id, PNF)
    except PhoneNumberBanned as PNB:
        await new_client.disconnect()
        return await bot.send_message(user_id, PNB)
    except PhoneNumberUnoccupied as PNU:
        await new_client.disconnect()
        return await bot.send_message(user_id, PNU)
    except Exception as error:
        await new_client.disconnect()
        return await bot.send_message(user_id, f"ERROR: {error}")
    
    try:
        otp = await bot.ask(
            user_id,
            (
                "<blockquote><b>sɪʟᴀᴋᴀɴ ᴘᴇʀɪᴋsᴀ ᴋᴏᴅᴇ ᴏᴛᴘ ᴅᴀʀɪ ᴀᴋᴜɴ ʀᴇꜱᴍɪ ᴛᴇʟᴇɢʀᴀᴍ. ᴋɪʀɪᴍ ᴋᴏᴅᴇ ᴏᴛᴘ ᴋᴇ sɪɴɪ sᴇᴛᴇʟᴀʜ ᴍᴇᴍʙᴀᴄᴀ ꜰᴏʀᴍᴀᴛ ᴅɪ ʙᴀᴡᴀʜ ɪɴɪ.</b>\n"
                "\nᴊɪᴋᴀ ᴋᴏᴅᴇ ᴏᴛᴘ ᴀᴅᴀʟᴀʜ <ᴄᴏᴅᴇ>12345</ᴄᴏᴅᴇ> ᴛᴏʟᴏɴɢ <b>[ ᴛᴀᴍʙᴀʜᴋᴀɴ sᴘᴀsɪ ]</b> ᴋɪʀɪᴍᴋᴀɴ sᴇᴘᴇʀᴛɪ ɪɴɪ <code>1 2 3 4 5</code>\n"
                "\n<b>ɢᴜɴᴀᴋᴀɴ /cancel ᴜɴᴛᴜᴋ ᴍᴇᴍʙᴀᴛᴀʟᴋᴀɴ ᴘʀᴏsᴇs ᴍᴇᴍʙᴜᴀᴛ ᴜsᴇʀʙᴏᴛ</b></blockquote>"
            ),
            timeout=400,
        )
    except asyncio.TimeoutError:
        await new_client.disconnect()
        return await bot.send_message(user_id, "<blockquote>ᴘᴇᴍʙᴀᴛᴀʟᴀɴ ᴏᴛᴏᴍᴀᴛɪꜱ!\nɴɢᴜɴᴀᴋᴀɴ /start ᴜɴᴛᴜᴋ ᴍᴇᴍᴜʟᴀɪ ᴜʟᴀɴɢ</blockquote>")
    
    if await is_cancel(callback_query, otp.text):
        await new_client.disconnect()
        return
    
    otp_code = (otp.text or "").replace(" ", "")
    if not otp_code:
        await new_client.disconnect()
        return await bot.send_message(user_id, "<blockquote>❌ OTP tidak valid, silakan coba lagi.</blockquote>")

    try:
        await new_client.sign_in(
            phone_number.strip(),
            code.phone_code_hash,
            phone_code=otp_code,
        )
        try:
            await otp.delete()
        except Exception:
            pass
    except PhoneCodeInvalid as PCI:
        await new_client.disconnect()
        return await bot.send_message(user_id, PCI)
    except PhoneCodeExpired as PCE:
        await new_client.disconnect()
        return await bot.send_message(user_id, PCE)
    except BadRequest as error:
        await new_client.disconnect()
        return await bot.send_message(user_id, f"ERROR: {error}")
    except SessionPasswordNeeded:
        try:
            two_step_code = await bot.ask(
                user_id,
                "ᴀᴋᴜɴ ᴀɴᴅᴀ ᴛᴇʟᴀʜ ᴍᴇɴɢᴀᴋᴛɪꜰᴋᴀɴ ᴠᴇʀɪꜰɪᴋᴀsɪ ᴅᴜᴀ ʟᴀɴɢᴋᴀʜ. sɪʟᴀʜᴋᴀɴ ᴋɪʀɪᴍᴋᴀɴ ᴘᴀssᴡᴏʀᴅɴʏᴀ.\n\nɢᴜɴᴀᴋᴀɴ /cancel ᴜɴᴛᴜᴋ ᴍᴇᴍʙᴀᴛᴀʟᴋᴀɴ ᴘʀᴏsᴇs ᴍᴇᴍʙᴜᴀᴛ ᴜsᴇʀʙᴏᴛ</b>",
                timeout=400,
            )
        except asyncio.TimeoutError:
            await new_client.disconnect()
            return await bot.send_message(user_id, "<blockquote>⚠️ ᴘᴇᴍʙᴀᴛᴀʟᴀɴ ᴏᴛᴏᴍᴀᴛɪꜱ!\nɴɢᴜɴᴀᴋᴀɴ /start ᴜɴᴛᴜᴋ ᴍᴇᴍᴜʟᴀɪ ᴜʟᴀɴɢ</blockquote>")
        if await is_cancel(callback_query, two_step_code.text):
            await new_client.disconnect()
            return
        new_code = two_step_code.text
        try:
            await new_client.check_password(new_code)
            await set_two_factor(user_id, new_code)
        except Exception as error:
            await new_client.disconnect()
            return await bot.send_message(user_id, f"ERROR: {error}")
            
    session_string = await new_client.export_session_string()
    await new_client.disconnect()
    new_client.storage.session_string = session_string
    new_client.in_memory = False
    bot_msg = await bot.send_message(
        user_id,
        "⏳ sᴇᴅᴀɴɢ ᴍᴇᴍᴘʀᴏsᴇs....\n\nsɪʟᴀʜᴋᴀɴ ᴛᴜɴɢɢᴜ sᴇʙᴇɴᴛᴀʀ",
        disable_web_page_preview=True,
    )
    await new_client.start()
    if not user_id == new_client.me.id:
        if new_client in ubot._ubot:
            ubot._ubot.remove(new_client)
        try:
            await new_client.stop()
        except Exception:
            pass
        return await bot_msg.edit(
            "<blockquote><b>⚠️ ʜᴀʀᴀᴘ ɢᴜɴᴀᴋᴀɴ ɴᴏᴍᴇʀ ᴛᴇʟᴇɢʀᴀᴍ ᴀɴᴅᴀ ᴅɪ ᴀᴋᴜɴ ᴀɴᴅᴀ sᴀᴀᴛ ɪɴɪ ᴅᴀɴ ʙᴜᴋᴀɴ ɴᴏᴍᴇʀ ᴛᴇʟᴇɢʀᴀᴍ ᴅᴀʀɪ ᴀᴋᴜɴ ʟᴀɪɴ</b></blockquote>"
        )
    await add_ubot(
        user_id=int(new_client.me.id),
        api_id=API_ID,
        api_hash=API_HASH,
        session_string=session_string,
    )
    for mod in loadModule():
        importlib.reload(importlib.import_module(f"fansx.modules.{mod}"))
    SH = await ubot.get_prefix(new_client.me.id)
    buttons = [
            [InlineKeyboardButton("◀️ ᴋᴇᴍʙᴀʟɪ", callback_data=f"home {user_id}")],
        ]
    text_done = f"""
<blockquote><b>✅ ʙᴇʀʜᴀꜱɪʟ ᴅɪᴀᴋᴛɪꜰᴋᴀɴ 
📇 ɴᴀᴍᴇ : <a href=tg://user?id={new_client.me.id}>{new_client.me.first_name} {new_client.me.last_name or ''}</a>
📍 ɪᴅ : {new_client.me.id}
📚 ᴘʀᴇꜰɪxᴇꜱ : {' '.join(SH)}
ᴊɪᴋᴀ ʙᴏᴛ ᴛɪᴅᴀᴋ ʀᴇꜱᴘᴏɴ, ᴋᴇᴛɪᴋ /restart</b></blockquote>
        """
    await bot_msg.edit(text_done, disable_web_page_preview=True,
            reply_markup=InlineKeyboardMarkup(buttons))
    await bash("rm -rf *session*")
    await install_my_peer(new_client)
    try:
        await new_client.join_chat("https://t.me/xorainfo")  
        await new_client.join_chat("https://t.me/xorabukti")
        await new_client.join_chat("https://t.me/xorabukti")
    except UserAlreadyParticipant:
        pass

    return await bot.send_message(
        LOGS_MAKER_UBOT,
        f"""
<b>❏ ᴜsᴇʀʙᴏᴛ ᴅɪᴀᴋᴛɪғᴋᴀɴ </b>
<b>├ ᴀᴋᴜɴ:</b> <a href=tg://user?id={new_client.me.id}>{new_client.me.first_name} {new_client.me.last_name or ''}</a> 
<b>╰ ɪᴅ:</b> <code>{new_client.me.id}</code>
""",
        reply_markup=InlineKeyboardMarkup(
            [
                [
                    InlineKeyboardButton(
                        "🕰️ ᴄᴇᴋ ᴍᴀsᴀ ᴀᴋᴛɪғ",
                        callback_data=f"cek_masa_aktif {new_client.me.id}",
                    )
                ],
            ]
        ),
        disable_web_page_preview=True,
)

async def is_cancel(callback_query, text):
    if text and str(text).startswith("/cancel"):
        await bot.send_message(
            callback_query.from_user.id, "<blockquote>ᴘᴇᴍʙᴀᴛᴀʟᴀɴ ᴏᴛᴏᴍᴀᴛɪꜱ!\nɴɢᴜɴᴀᴋᴀɴ /ꜱᴛᴀʀᴛ ᴜɴᴛᴜᴋ ᴍᴇᴍᴜʟᴀɪ ᴜʟᴀɴɢ</blockquote>"
        )
        return True
    return False
    

@PY.BOT("control")
async def _(client, message):
    buttons = [
            [InlineKeyboardButton("ʀᴇꜱᴛᴀʀᴛ", callback_data=f"ress_ubot_user")],
        ]
    await message.reply(
            f"""
<blockquote><b>ᴀɴᴅᴀ ᴀᴋᴀɴ ᴍᴇʟᴀᴋᴜᴋᴀɴ ʀᴇꜱᴛᴀʀᴛ?!\n ᴊɪᴋᴀ ɪʏᴀ ᴘᴇɴᴄᴇᴛ ᴛᴏᴍʙᴏʟ ᴅɪ ʙᴀᴡᴀʜ ɪɴɪ</b></blockquote>
""",
            disable_web_page_preview=True,
            reply_markup=InlineKeyboardMarkup(buttons),
        )

@PY.CALLBACK("ress_ubot")
async def _(client, callback_query):
    if callback_query.from_user.id not in ubot._get_my_id:
        return await callback_query.answer(
            f"LU GADA AKSES BEGO",
            True,
        )
    for X in ubot._ubot:
        if callback_query.from_user.id == X.me.id:
            for _ubot_ in await get_userbots():
                if X.me.id == int(_ubot_["name"]):
                    try:
                        ubot._ubot.remove(X)
                        ubot._get_my_id.remove(X.me.id)
                        UB = Ubot(**_ubot_)
                        await UB.start()
                        for mod in loadModule():
                            importlib.reload(
                                importlib.import_module(f"fansx.modules.{mod}")
                            )
                        return await callback_query.edit_message_text(
                            f"✅ ʀᴇꜱᴛᴀʀᴛ ʙᴇʀʜᴀꜱɪʟ ᴅɪʟᴀᴋᴜᴋᴀɴ !\n\n ɴᴀᴍᴇ: {UB.me.first_name} {UB.me.last_name or ''} | {UB.me.id}"
                        )
                    except Exception as error:
                        return await callback_query.edit_message_text(f"{error}")

@PY.BOT("restart")
async def _(client, message):
    msg = await message.reply("<b>ᴛᴜɴɢɢᴜ sᴇʙᴇɴᴛᴀʀ</b>")
    if message.from_user.id not in ubot._get_my_id:
        return await msg.edit(
            f"LO GADA AKSES BEGO",
            True,
        )
    for X in ubot._ubot:
        if message.from_user.id == X.me.id:
            for _ubot_ in await get_userbots():
                if X.me.id == int(_ubot_["name"]):
                    try:
                        ubot._ubot.remove(X)
                        ubot._get_my_id.remove(X.me.id)
                        UB = Ubot(**_ubot_)
                        await UB.start()
                        for mod in loadModule():
                            importlib.reload(
                                importlib.import_module(f"fansx.modules.{mod}")
                            )
                        return await msg.edit(
                            f"✅ ʀᴇꜱᴛᴀʀᴛ ʙᴇʀʜᴀꜱɪʟ ᴅɪʟᴀᴋᴜᴋᴀɴ !\n\n ɴᴀᴍᴇ: {UB.me.first_name} {UB.me.last_name or ''} | `{UB.me.id}`"
                        )
                    except Exception as error:
                        return await msg.edit(f"{error}")

@PY.CALLBACK("cek_ubot")
@PY.BOT("getubot")
@PY.ADMIN
async def _(client, callback_query):
    user_id = callback_query.from_user.id if hasattr(callback_query, "from_user") else callback_query.from_user.id
    if not ubot._ubot:
        return await bot.send_message(user_id, "❌ Tidak ada userbot aktif.")
    
    await bot.send_message(
        user_id,
        await MSG.UBOT(0),
        reply_markup=InlineKeyboardMarkup(BTN.UBOT(ubot._ubot[0].me.id, 0)),
    )

@PY.CALLBACK("cek_masa_aktif")
async def _(client, callback_query):
    user_id = int(callback_query.data.split()[1])
    expired = await get_expired_date(user_id)
    try:
        xxxx = (expired - datetime.now()).days
        return await callback_query.answer(f"🕰️ ᴛɪɴɢɢᴀʟ {xxxx} ʜᴀʀɪ ʟᴀɢɪ", True)
    except:
        return await callback_query.answer("✅ sᴜᴅᴀʜ ᴛɪᴅᴀᴋ ᴀᴋᴛɪғ", True)

@PY.CALLBACK("del_ubot")
async def _(client, callback_query):
    user_id = callback_query.from_user.id
    if user_id not in await get_list_from_vars(client.me.id, "ADMIN_USERS"):
        return await callback_query.answer(
            f"❌ ᴛᴏᴍʙᴏʟ ɪɴɪ ʙᴜᴋᴀɴ ᴜɴᴛᴜᴋ ᴍᴜ {callback_query.from_user.first_name}",
            True,
        )
    
    target_id = int(callback_query.data.split()[1])
    current_index = 0
    for i, x in enumerate(ubot._ubot):
        if x.me.id == target_id:
            current_index = i
            break

    for X in ubot._ubot:
        if target_id == X.me.id:
            try:
                await bot.send_message(X.me.id, MSG.EXP_MSG_UBOT(X), reply_markup=InlineKeyboardMarkup(BTN.EXP_UBOT()))
                await bot.send_message(LOGS_MAKER_UBOT, MSG.LOG_EXPIRED(X), disable_web_page_preview=True)
            except Exception:
                pass

            await remove_ubot(X.me.id)
            if X.me.id in ubot._get_my_id: ubot._get_my_id.remove(X.me.id)
            ubot._ubot.remove(X)
            try: await X.log_out()
            except: pass
            
            await callback_query.answer(f"✅ {target_id} ʙᴇʀʜᴀsɪʟ ᴅɪʜᴀᴘᴜs", True)

            if not ubot._ubot:
                return await callback_query.edit_message_text("<b>Semua userbot telah dihapus.</b>")

            if current_index >= len(ubot._ubot):
                current_index = len(ubot._ubot) - 1

            return await callback_query.edit_message_text(
                await MSG.UBOT(current_index),
                reply_markup=InlineKeyboardMarkup(
                    BTN.UBOT(ubot._ubot[current_index].me.id, current_index)
                ),
            )

@PY.CALLBACK("^(p_ub|n_ub)")
async def _(client, callback_query):
    query = callback_query.data.split()
    count = int(query[1])
    
    # --- AUTO CLEANUP KEDEAK ---
    if count < len(ubot._ubot):
        X = ubot._ubot[count]
        try:
            await X.get_me()
        except Exception:
            await remove_ubot(X.me.id)
            if X.me.id in ubot._get_my_id: ubot._get_my_id.remove(X.me.id)
            ubot._ubot.remove(X)
            return await callback_query.edit_message_text(
                "<b>⚠️ AKUN TERDETEKSI MATI</b>\nSistem telah membersihkan daftar.",
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔄 Refresh Daftar", callback_data="cek_ubot")]])
            )

    if query[0] == "n_ub":
        count = 0 if count == len(ubot._ubot) - 1 else count + 1
    elif query[0] == "p_ub":
        count = len(ubot._ubot) - 1 if count == 0 else count - 1

    await callback_query.edit_message_text(
        await MSG.UBOT(count),
        reply_markup=InlineKeyboardMarkup(
            BTN.UBOT(ubot._ubot[count].me.id, count)
        ),
    )

@PY.CALLBACK("^(get_otp|get_phone|get_faktor|ub_deak|deak_akun)")
async def tools_userbot(client, callback_query):
    user_id = callback_query.from_user.id
    query = callback_query.data.split()
    if not user_id == OWNER_ID:
        return await callback_query.answer("BUKAN OWNER", True)
    
    index_ubot = int(query[1])
    if index_ubot >= len(ubot._ubot):
        return await callback_query.answer("Data Error", True)
        
    X = ubot._ubot[index_ubot]
    
    # --- AUTO CLEANUP KEDEAK ---
    try:
        await X.get_me()
    except Exception:
        await remove_ubot(X.me.id)
        if X.me.id in ubot._get_my_id: ubot._get_my_id.remove(X.me.id)
        ubot._ubot.remove(X)
        return await callback_query.edit_message_text(
            "<b>⚠️ AKUN TERDETEKSI MATI</b>\nSistem telah membersihkan daftar.",
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔄 Refresh Daftar", callback_data="cek_ubot")]])
        )

    if query[0] == "get_otp":
        await callback_query.answer("🔎 Memeriksa OTP...", False)
        async for otp in X.search_messages(777000, limit=1):
            if otp.text:
                return await callback_query.edit_message_text(
                    f"<b>📩 ᴛᴇʟᴇɢʀᴀ̆ᴍ ᴏꜰꜰɪᴄɪᴀʟ ᴏᴛᴘ</b>\n━━━━━━━━━━━━━━━━━━━━\n<blockquote>{otp.text}</blockquote>\n━━━━━━━━━━━━━━━━━━━━\n✨ <i>ᴋʟɪᴋ ᴘᴀᴅᴀ ᴋᴏᴅᴇ ᴜɴᴛᴜᴋ sᴀʟɪɴ</i>",
                    reply_markup=InlineKeyboardMarkup(BTN.UBOT(X.me.id, index_ubot))
                )
        return await callback_query.answer("❌ Tidak ada OTP", True)

    elif query[0] == "get_phone":
        return await callback_query.edit_message_text(
            f"<b>📱 ᴅᴇᴛᴀɪʟ ɴᴏᴍᴏʀ ᴛᴇʟᴇᴘᴏɴ</b>\n━━━━━━━━━━━━━━━━━━━━\n<b>ɴᴏᴍᴏʀ:</b> <code>+{X.me.phone_number}</code>\n━━━━━━━━━━━━━━━━━━━━\n✨ <i>ᴋʟɪᴋ ᴘᴀᴅᴀ ɴᴏᴍᴏʀ ᴜɴᴛᴜᴋ sᴀʟɪɴ</i>",
            reply_markup=InlineKeyboardMarkup(BTN.UBOT(X.me.id, index_ubot))
        )

    elif query[0] == "get_faktor":
        pw = await get_two_factor(X.me.id)
        res_pw = f"<code>{pw}</code>" if pw else "<i>Tidak Ada</i>"
        return await callback_query.edit_message_text(
            f"<b>🔐 ᴠᴇʀɪꜰɪᴋᴀsɪ ᴅᴜᴀ ʟᴀɴɢᴋᴀʜ</b>\n━━━━━━━━━━━━━━━━━━━━\n<b>ᴘᴀssᴡᴏʀᴅ:</b> {res_pw}\n━━━━━━━━━━━━━━━━━━━━\n✨ <i>ᴋʟɪᴋ ᴘᴀᴅᴀ ᴘᴀssᴡᴏʀᴅ ᴜɴᴛᴜᴋ sᴀʟɪɴ</i>",
            reply_markup=InlineKeyboardMarkup(BTN.UBOT(X.me.id, index_ubot))
        )

    elif query[0] == "ub_deak":
        return await callback_query.edit_message_text(
            f"<b>⚠️ ᴄᴏɴꜰɪʀᴍᴀᴛɪᴏɴ ᴅᴇᴀᴋ ᴀᴋᴜɴ</b>\n━━━━━━━━━━━━━━━━━━━━\nApakah Anda yakin ingin menghapus akun <b>{X.me.first_name}</b> secara permanen?\n━━━━━━━━━━━━━━━━━━━━",
            reply_markup=InlineKeyboardMarkup(
                [
                    [
                        InlineKeyboardButton("✅ ʏᴀ, ʜᴀᴘᴜs", callback_data=f"deak_akun {query[1]}"),
                        InlineKeyboardButton("❌ ʙᴀᴛᴀʟ", callback_data=f"home {user_id}"),
                    ]
                ]
            ),
        )
        
    elif query[0] == "deak_akun":
        try:
            await X.delete_account("Bye")
            await remove_ubot(X.me.id)
            if X.me.id in ubot._get_my_id: ubot._get_my_id.remove(X.me.id)
            ubot._ubot.remove(X)
            return await callback_query.edit_message_text("<b>✅ ʙᴇʀʜᴀsɪʟ ᴅᴇᴀᴋ ᴀᴋᴜɴ</b>\nAkun telah dihapus permanen.", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Kembali", callback_data="cek_ubot")]]))
        except Exception as e:
            return await callback_query.edit_message_text(f"❌ Gagal: <code>{str(e)}</code>")
