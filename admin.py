import asyncio
import os
from pyrogram import Client, filters
from pyrogram.enums import *
from pyrogram.errors import ChatAdminRequired, ChatNotModified
from pyrogram.types import ChatPermissions, ChatPrivileges, Message

from fansx import *

__MODULE__ = "ᴀᴅᴍɪɴ"
__HELP__ = """
<blockquote><b>「 🗒️ ʙᴀɴᴛᴜᴀɴ ᴜɴᴛᴜᴋ ᴀᴅᴍɪɴ 」

⪩ ᴘᴇʀɪɴᴛᴀʜ : <code>.{0}kick</code> | <code>.{0}ban</code> | <code>.{0}mute</code>
     | <code>.{0}unmute</code> | <code>.{0}unban</code>

⪩ ᴘᴇʀɪɴᴛᴀʜ : <code>.{0}admin</code>
     | ᴍᴇɴɢᴀᴅᴍɪɴᴋᴀɴ ᴀɴɢɢᴏᴛᴀ ɢʀᴜᴘ
     
⪩ ᴘᴇʀɪɴᴛᴀʜ : <code>.{0}unadmin</code>
     | ᴍᴇɴᴄᴀʙᴜᴛ ᴊᴀʙᴀᴛᴀɴ ᴀᴅᴍɪɴ ᴀɴɢɢᴏᴛᴀ
     
⪩ ᴘᴇʀɪɴᴛᴀʜ : <code>.{0}fullakses</code>
     | ᴍᴇɴɢᴀᴅᴍɪɴᴋᴀɴ ᴀɴɢɢᴏᴛᴀ ᴅᴇɴɢᴀɴ ɪᴢɪɴ ᴘᴇɴᴜʜ

⪩ ᴘᴇʀɪɴᴛᴀʜ : <code>.{0}staff</code>
     | ᴍᴇɴɢᴀᴍʙɪʟ ɪɴғᴏʀᴍᴀsɪ sᴇʟᴜʀᴜʜ sᴛᴀғғ ɢʀᴜᴘ
     
⪩ ᴘᴇʀɪɴᴛᴀʜ : <code>.{0}zombies</code>
     | ᴋɪᴄᴋ sᴇᴍᴜᴀ ᴀᴋᴜɴ ᴛᴇʀʜᴀᴘᴜs ᴅᴀʀɪ ɢʀᴏᴜᴘ
     
⪩ ᴘᴇʀɪɴᴛᴀʜ : <code>.{0}getlink</code>
     | ᴍᴇɴɢᴀᴍʙɪʟ ᴛᴀᴜᴛᴀɴ ᴜɴᴅᴀɴɢᴀɴ ɢʀᴜᴘ

⪩ ᴘᴇʀɪɴᴛᴀʜ : <code>.{0}lock</code> | <code>.{0}unlock</code> | <code>.{0}locks</code>
📝 ᴇxᴀᴍᴘʟᴇ : <code>.{0}lock msg</code> | <code>.{0}lock media</code> | <code>.{0}lock pin</code></b></blockquote>
"""

data = {
    "msg": "can_send_messages",
    "stickers": "can_send_other_messages",
    "gifs": "can_send_other_messages",
    "media": "can_send_media_messages",
    "games": "can_send_other_messages",
    "inline": "can_send_other_messages",
    "url": "can_add_web_page_previews",
    "polls": "can_send_polls",
    "info": "can_change_info",
    "invite": "can_invite_users",
    "pin": "can_pin_messages",
}

# Fungsi penentu emoji dinamis
async def get_emojis_admin(client):
    if client.me.is_premium:
        return (
            await EMO.BERHASIL(client),   # brhsl
            await EMO.GAGAL(client),      # ggl
            await EMO.BROADCAST(client),  # bcs
            await EMO.BL_KETERANGAN(client), # ktrng
            await EMO.PROSES(client)      # prs
        )
    else:
        return ("✅", "❌", "📢", "📝", "🔄")


async def current_chat_permissions(client, chat_id):
    perms = []
    perm = (await client.get_chat(chat_id)).permissions
    if perm.can_send_messages:
        perms.append("can_send_messages")
    if perm.can_send_media_messages:
        perms.append("can_send_media_messages")
    if perm.can_send_other_messages:
        perms.append("can_send_other_messages")
    if perm.can_add_web_page_previews:
        perms.append("can_add_web_page_previews")
    if perm.can_send_polls:
        perms.append("can_send_polls")
    if perm.can_change_info:
        perms.append("can_change_info")
    if perm.can_invite_users:
        perms.append("can_invite_users")
    if perm.can_pin_messages:
        perms.append("can_pin_messages")
    return perms


async def tg_lock(client, message, parameter, permissions: list, perm: str, lock: bool):
    if lock:
        if perm not in permissions:
            return await message.reply(f"<blockquote><b><code>{parameter}</code> sᴜᴅᴀʜ ᴛᴇʀᴋᴜɴᴄɪ</b></blockquote>")
        permissions.remove(perm)
    else:
        if perm in permissions:
            return await message.reply(f"<blockquote><b><code>{parameter}</code> sᴜᴅᴀʜ ᴛᴇʀʙᴜᴋᴀ</b></blockquote>")
        permissions.append(perm)
    permissions = {perm: True for perm in set(permissions)}
    try:
        await client.set_chat_permissions(message.chat.id, ChatPermissions(**permissions))
    except ChatNotModified:
        return await message.reply(f"<blockquote><b>{message.text.split()[0]} [ᴛʏᴘᴇ]</b></blockquote>")
    except ChatAdminRequired:
        return await message.reply("<blockquote><b>ᴛɪᴅᴀᴋ ᴍᴇᴍᴘᴜɴʏᴀɪ ɪᴢɪɴ</b></blockquote>")
    
    status_text = "ᴛᴇʀᴋᴜɴᴄɪ" if lock else "ᴛᴇʀʙᴜᴋᴀ"
    await message.reply(f"<blockquote><b>{status_text} ᴜɴᴛᴜᴋ ɴᴏɴ-ᴀᴅᴍɪɴ!\nᴛɪᴘᴇ: {parameter}\nɢʀᴜᴘ: {message.chat.title}</b></blockquote>")


@PY.UBOT("lock|unlock")
@PY.TOP_CMD
@PY.GROUP
async def _(client, message):
    if len(message.command) != 2:
        return await message.reply(f"<blockquote><b>{message.text.split()[0]} [Alternative]</b></blockquote>")
    chat_id = message.chat.id
    parameter = message.text.strip().split(None, 1)[1].lower()
    state = message.command[0].lower()
    if parameter not in data and parameter != "all":
        return await message.reply("<blockquote><b>ᴘᴀʀᴀᴍᴇᴛᴇʀ sᴀʟᴀʜ</b></blockquote>")
    permissions = await current_chat_permissions(client, chat_id)
    if parameter in data:
        await tg_lock(client, message, parameter, permissions, data[parameter], bool(state == "lock"))
    elif parameter == "all" and state == "lock":
        try:
            await client.set_chat_permissions(chat_id, ChatPermissions())
            await message.reply(f"<blockquote><b>ᴛᴇʀᴋᴜɴᴄɪ ᴜɴᴛᴜᴋ ɴᴏɴ-ᴀᴅᴍɪɴ!\nᴛɪᴘᴇ: {parameter}\nɢʀᴜᴘ: {message.chat.title}</b></blockquote>")
        except ChatAdminRequired:
            return await message.reply("<blockquote><b>ᴛɪᴅᴀᴋ ᴍᴇᴍᴘᴜɴʏᴀɪ ɪᴢɪɴ</b></blockquote>")
        except ChatNotModified:
            return await message.reply(f"<blockquote><b>ᴛᴇʀᴋᴜɴᴄɪ ᴜɴᴛᴜᴋ ɴᴏɴ-ᴀᴅᴍɪɴ!\nᴛɪᴘᴇ: {parameter}\nɢʀᴜᴘ: {message.chat.title}</b></blockquote>")
    elif parameter == "all" and state == "unlock":
        try:
            await client.set_chat_permissions(
                chat_id,
                ChatPermissions(
                    can_send_messages=True,
                    can_send_media_messages=True,
                    can_send_other_messages=True,
                    can_add_web_page_previews=True,
                    can_send_polls=True,
                    can_change_info=False,
                    can_invite_users=True,
                    can_pin_messages=False,
                ),
            )
        except ChatAdminRequired:
            return await message.reply("<blockquote><b>ᴛɪᴅᴀᴋ ᴍᴇᴍᴘᴜɴʏᴀɪ ɪᴢɪɴ</b></blockquote>")
        await message.reply(f"<blockquote><b>ᴛᴇʀʙᴜᴋᴀ ᴜɴᴛᴜᴋ ɴᴏɴ-ᴀᴅᴍɪɴ!\nᴛɪᴘᴇ: {parameter}\nɢʀᴜᴘ: {message.chat.title}</b></blockquote>")


@PY.UBOT("locks")
@PY.TOP_CMD
@PY.GROUP
async def _(client, message):
    permissions = await current_chat_permissions(client, message.chat.id)
    if not permissions:
        return await message.reply("<blockquote><b>ᴛᴇʀᴋᴜɴᴄɪ ᴜɴᴛᴜᴋ sᴇᴍᴜᴀ</b></blockquote>")

    perms = "<blockquote><b>ʟɪsᴛ ᴘᴇʀᴍɪssɪᴏɴs:</b>\n" + "\n".join([f" ├ <code>{p}</code>" for p in permissions]) + "</blockquote>"
    await message.reply(perms)


@PY.UBOT("kick|ban|mute|unmute|unban")
@PY.TOP_CMD
@PY.GROUP
async def _(client, message):
    brhsl, ggl, bcs, ktrng, _ = await get_emojis_admin(client)
    cmd = message.command[0]
    
    if cmd in ("kick", "ban", "mute"):
        user_id, reason = await extract_user_and_reason(message)
        if not user_id:
            return await message.reply_text(f"<blockquote><b>{ggl} {message.text.split()[0]} [ᴜsᴇʀɴᴀᴍᴇ/ᴜsᴇʀ_ɪᴅ/ʀᴇᴘʟʏ]</b></blockquote>")
        if user_id == OWNER_ID:
            return await message.reply_text(f"<blockquote><b>{ggl} ᴀɴᴅᴀ ᴛɪᴅᴀᴋ ʙɪsᴀ ᴍᴇɴᴜʟɪs ᴛɪɴᴅᴀᴋᴀɴ ᴋᴇ ᴏᴡɴᴇʀ</b></blockquote>")
        if user_id in (await list_admins(message)):
            return await message.reply_text(f"<blockquote><b>{ggl} sᴀʏᴀ ᴛɪᴅᴀᴋ ʙɪsᴀ ᴍᴇɴɪɴᴅᴀᴋ ᴀᴅᴍɪɴ</b></blockquote>")
        
        try:
            user = await client.get_users(user_id)
            mention = f"<a href=tg://user?id={user.id}>{user.first_name}</a>"
        except Exception as error:
            return await message.reply(error)
            
        msg_action = f"<blockquote><b>{bcs} ᴡᴀʀɴɪɴɢ: {mention}</b>\n<b>ᴀᴅᴍɪɴ: {message.from_user.mention}</b>\n<b>{ktrng} ᴀʟᴀsᴀɴ: {reason}</b></blockquote>"
        
        try:
            if cmd == "kick":
                await message.chat.ban_member(user_id)
                await message.reply(msg_action)
                await asyncio.sleep(1)
                await message.chat.unban_member(user_id)
            elif cmd == "ban":
                await message.chat.ban_member(user_id)
                await message.reply(msg_action)
            elif cmd == "mute":
                await message.chat.restrict_member(user_id, ChatPermissions())
                await message.reply(msg_action)
        except Exception as error:
            await message.reply(error)
            
    elif cmd in ("unmute", "unban"):
        user_id = await extract_user(message)
        if not user_id:
            return await message.reply_text(f"<blockquote><b>{ggl} {message.text.split()[0]} [ᴜsᴇʀɴᴀᴍᴇ/ᴜsᴇʀ_ɪᴅ/ʀᴇᴘʟʏ]</b></blockquote>")
        try:
            user = await client.get_users(user_id)
            mention = f"<a href=tg://user?id={user.id}>{user.first_name}</a>"
            await message.chat.unban_member(user_id)
            status_reply = "sᴜᴅᴀʜ ʙɪsᴀ ᴄʜᴀᴛ ʟᴀɢɪ" if cmd == "unmute" else "sᴜᴅᴀʜ ʙɪsᴀ ᴊᴏɪɴ ʟᴀɢɪ"
            await message.reply(f"<blockquote><b>{brhsl} {mention} {status_reply}</b></blockquote>")
        except Exception as error:
            await message.reply(error)


@PY.UBOT("admin")
@PY.TOP_CMD
@PY.GROUP
async def promote_admin(client: Client, message: Message):
    brhsl, ggl, _, _, prs = await get_emojis_admin(client)
    user_id = await extract_user(message)
    anu = await eor(message, f"<blockquote><b>{prs} ᴘʀᴏᴄᴇssɪɴɢ...</b></blockquote>")
    if not user_id:
        return await anu.edit(f"<blockquote><b>{ggl} ᴘᴇɴɢɢᴜɴᴀ ᴛɪᴅᴀᴋ ᴅɪᴛᴇᴍᴜᴋᴀɴ.</b></blockquote>")
    
    try:
        await message.chat.promote_member(
            user_id,
            privileges=ChatPrivileges(
                can_manage_chat=True,
                can_delete_messages=True,
                can_manage_video_chats=True,
                can_restrict_members=True,
                can_change_info=False,
                can_invite_users=True,
                can_pin_messages=True,
                can_promote_members=False,
            ),
        )
        await asyncio.sleep(1)
        umention = (await client.get_users(user_id)).mention
        return await anu.edit(f"<blockquote><b>{brhsl} ʙᴇʀʜᴀsɪʟ ᴍᴇᴍᴘʀᴏᴍᴏsɪᴋᴀɴ: {umention} ᴍᴇɴᴊᴀᴅɪ ᴀᴅᴍɪɴ</b></blockquote>")
    except ChatAdminRequired:
        await anu.edit(f"<blockquote><b>{ggl} ᴀɴᴅᴀ ʙᴜᴋᴀɴ ᴀᴅᴍɪɴ ᴅɪ ɢʀᴏᴜᴘ ɪɴɪ!</b></blockquote>")


@PY.UBOT("fullakses")
@PY.TOP_CMD
@PY.GROUP
async def promote_full(client: Client, message: Message):
    brhsl, ggl, _, _, prs = await get_emojis_admin(client)
    user_id = await extract_user(message)
    anu = await eor(message, f"<blockquote><b>{prs} ᴘʀᴏᴄᴇssɪɴɢ...</b></blockquote>")
    if not user_id:
        return await anu.edit(f"<blockquote><b>{ggl} ᴘᴇɴɢɢᴜɴᴀ ᴛɪᴅᴀᴋ ᴅɪᴛᴇᴍᴜᴋᴀɴ.</b></blockquote>")
    
    try:
        await message.chat.promote_member(
            user_id,
            privileges=ChatPrivileges(
                can_manage_chat=True,
                can_delete_messages=True,
                can_manage_video_chats=True,
                can_restrict_members=True,
                can_change_info=True,
                can_invite_users=True,
                can_pin_messages=True,
                can_promote_members=True,
            ),
        )
        await asyncio.sleep(1)
        umention = (await client.get_users(user_id)).mention
        return await anu.edit(f"<blockquote><b>{brhsl} ʙᴇʀʜᴀsɪʟ ᴍᴇᴍᴘʀᴏᴍᴏsɪᴋᴀɴ: {umention} ᴍᴇɴᴊᴀᴅɪ ғᴜʟʟᴀᴋsᴇs (ᴄᴇᴏ)</b></blockquote>")
    except ChatAdminRequired:
        await anu.edit(f"<blockquote><b>{ggl} ᴀɴᴅᴀ ʙᴜᴋᴀɴ ᴀᴅᴍɪɴ ᴅɪ ɢʀᴏᴜᴘ ɪɴɪ!</b></blockquote>")


@PY.UBOT("unadmin")
@PY.TOP_CMD
@PY.GROUP
async def demote_admin(client: Client, message: Message):
    brhsl, ggl, _, _, prs = await get_emojis_admin(client)
    user_id = await extract_user(message)
    sempak = await eor(message, f"<blockquote><b>{prs} ᴘʀᴏᴄᴇssɪɴɢ...</b></blockquote>")
    if not user_id:
        return await sempak.edit(f"<blockquote><b>{ggl} ᴘᴇɴɢɢᴜɴᴀ ᴛɪᴅᴀᴋ ᴅɪᴛᴇᴍᴜᴋᴀɴ</b></blockquote>")
    if user_id == client.me.id:
        return await sempak.edit(f"<blockquote><b>{ggl} ᴛɪᴅᴀᴋ ʙɪsᴀ ᴅᴇᴍᴏᴛᴇ ᴅɪʀɪ sᴇɴᴅɪʀɪ.</b></blockquote>")
    
    try:
        await message.chat.promote_member(
            user_id,
            privileges=ChatPrivileges(
                can_manage_chat=False,
                can_delete_messages=False,
                can_manage_video_chats=False,
                can_restrict_members=False,
                can_change_info=False,
                can_invite_users=False,
                can_pin_messages=False,
                can_promote_members=False,
            ),
        )
        await asyncio.sleep(1)
        umention = (await client.get_users(user_id)).mention
        await sempak.edit(f"<blockquote><b>{brhsl} ᴜɴᴀᴅᴍɪɴɪsᴛʀᴀᴛᴇᴅ: {umention}</b></blockquote>")
    except ChatAdminRequired:
        await sempak.edit(f"<blockquote><b>{ggl} ᴀɴᴅᴀ ʙᴜᴋᴀɴ ᴀᴅᴍɪɴ ᴅɪ ɢʀᴏᴜᴘ ɪɴɪ!</b></blockquote>")


@PY.UBOT("staff")
@PY.TOP_CMD
@PY.GROUP
async def staff_cmd(client, message):
    chat_title = message.chat.title
    creator = []
    co_founder = []
    admin = []
    
    async for x in message.chat.get_members():
        mention = f"<a href=tg://user?id={x.user.id}>{x.user.first_name} {x.user.last_name or ''}</a>"
        if (
            x.status.value == "administrator"
            and x.privileges
            and x.privileges.can_promote_members
        ):
            if x.custom_title:
                co_founder.append(f" ┣ {mention} - {x.custom_title}")
            else:
                co_founder.append(f" ┣ {mention}")
        elif x.status.value == "administrator":
            if x.custom_title:
                admin.append(f" ┣ {mention} - {x.custom_title}")
            else:
                admin.append(f" ┣ {mention}")
        elif x.status.value == "owner":
            if x.custom_title:
                creator.append(f" ┗ {mention} - {x.custom_title}")
            else:
                creator.append(f" ┗ {mention}")
                
    if not co_founder and not admin:
        result = f"""<blockquote><b>sᴛᴀғғ ɢʀᴜᴘ</b>
<b>{chat_title}</b>

<emoji id=5803032306213982905>👑</emoji> <b>ᴏᴡɴᴇʀ:</b>
{creator[0]}</blockquote>"""
    elif not co_founder:
        adm = admin[-1].replace("┣", "┗")
        admin.pop(-1)
        admin.append(adm)
        result = f"""<blockquote><b>sᴛᴀғғ ɢʀᴜᴘ</b>
<b>{chat_title}</b>

<emoji id=5803032306213982905>👑</emoji> <b>ᴏᴡɴᴇʀ:</b>
{creator[0]}

<emoji id=5800942688660360834>👮</emoji> <b>ᴀᴅᴍɪɴ:</b>
""" + "\n".join(admin) + "</blockquote>"
    elif not admin:
        cof = co_founder[-1].replace(" ┣", " ┗")
        co_founder.pop(-1)
        co_founder.append(cof)
        result = f"""<blockquote><b>sᴛᴀғғ ɢʀᴜᴘ</b>
<b>{chat_title}</b>

<emoji id=5803032306213982905>👑</emoji> <b>ᴏᴡɴᴇʀ:</b>
{creator[0]}

<emoji id=5800942688660360834>👮</emoji> <b>ᴄᴏ-ғᴏᴜɴᴅᴇʀ:</b>
""" + "\n".join(co_founder) + "</blockquote>"
    else:
        adm = admin[-1].replace(" ┣", " ┗")
        admin.pop(-1)
        admin.append(adm)
        cof = co_founder[-1].replace(" ┣", " ┗")
        co_founder.pop(-1)
        co_founder.append(cof)
        result = (
            f"<blockquote><b>sᴛᴀғғ ɢʀᴜᴘ</b>\n"
            f"<b>{chat_title}</b>\n\n"
            f"<emoji id=5803032306213982905>👑</emoji> <b>ᴏᴡɴᴇʀ:</b>\n"
            f"{creator[0]}\n\n"
            f"<emoji id=5800942688660360834>👮</emoji> <b>ᴄᴏ-ғᴏᴜɴᴅᴇʀ:</b>\n"
            + "\n".join(co_founder)
            + "\n\n<emoji id=5800942688660360834>👮</emoji> <b>ᴀᴅᴍɪɴ:</b>\n"
            + "\n".join(admin)
            + "</blockquote>"
        )

    await message.reply(result)


@PY.UBOT("getlink")
@PY.TOP_CMD
@PY.GROUP
async def get_link(client, message):
    brhsl, ggl, _, _, _ = await get_emojis_admin(client)
    try:
        link = await client.export_chat_invite_link(message.chat.id)
        await message.reply_text(f"<blockquote><b>{brhsl} ɪɴɪ ʜᴀsɪʟɴʏᴀ ᴛᴜᴀɴ:\n⤞ {link}</b></blockquote>", disable_web_page_preview=True)
    except Exception as r:
        await message.reply_text(f"<blockquote><b>{ggl} ᴛᴇʀᴊᴀᴅɪ ᴇʀʀᴏʀ:\n<code>{r}</code></b></blockquote>")


@PY.UBOT("zombies")
@PY.TOP_CMD
@PY.GROUP
async def clean_zombies(client, message):
    brhsl, ggl, _, _, _ = await get_emojis_admin(client)
    chat_id = message.chat.id
    deleted_users = []
    banned_users = 0
    Tm = await message.reply("<blockquote><b>⌛ sᴇᴅᴀɴɢ ᴍᴇᴍᴇʀɪᴋsᴀ...</b></blockquote>")
    async for i in client.get_chat_members(chat_id):
        if i.user.is_deleted:
            deleted_users.append(i.user.id)
    if len(deleted_users) > 0:
        for deleted_user in deleted_users:
            try:
                banned_users += 1
                await message.chat.ban_member(deleted_user)
            except Exception:
                pass
        await Tm.edit(f"<blockquote><b>{brhsl} ʙᴇʀʜᴀsɪʟ ᴍᴇɴɢᴇʟᴜᴀʀᴋᴀɴ {banned_users} ᴀᴋᴜɴ ᴛᴇʀʜᴀᴘᴜs</b></blockquote>")
    else:
        await Tm.edit(f"<blockquote><b>{ggl} ᴛɪᴅᴀᴋ ᴀᴅᴀ ᴀᴋᴜɴ ᴛᴇʀʜᴀᴘᴜs ᴅɪ ɢʀᴏᴜᴘ ɪɴɪ</b></blockquote>")
