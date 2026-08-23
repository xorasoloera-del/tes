import asyncio
import random

import requests
from pyrogram import Client, filters
from pyrogram.errors.exceptions.flood_420 import FloodWait
from pyrogram.types import Message

from fansx import *

# Jika get_text tidak ada di fansx, pastikan fungsinya didefinisikan
# atau diimport dari tempat yang benar.

DEFAULTUSER = "Nay"

NOBLE = [
    "╲╲╲┏┓╭╮╱╱╱\n╲╲╲┗┓┏┛┃╭╮┃╱╱╱\n╲╲╲╲┃┃┏┫┃╭┻┻┓╱╱\n╱╱╱┏╯╰╯┃╰┫┏╯╱╱\n╱╱┏┻┳┳┻┫┗┓╱╱╱\n╱╱╰┓┃┃╲┏┫┏┛╲╲╲\n╱╱╱╱┃╰╯╲┃┃┗╮╲╲\n╱╱╱╱╰╯╰┛╲╲",
    "┏╮\n┃▔┃▂▂┏┓┏┳┓\n┃▂┣┻╮┃┃▂┃▂┏╯\n┃▔┃▔╭╮▔┃┃┃▔┃▔┗┓\n┃▂┃▂╰╯▂┃┗╯▂┃▂▂▂┃\n┃▔┗╮┃▔▔▔┃▔┏╯\n┃▂▂▂▂▂┣╯▂▂▂┃▂┗╮\n┗┻┻┛",
    "┏┓┏┳┳┳┓\n┃┗┫╋┣┓┃┏┫┻┫\n┗┻┛┗┛┗┛\n­­­­­­­­­YOU",
    "╦╔╗╗╔╔ \n║║║║║╠ \n╚═╚╝╚╝╚ \n╦╦╔╗╦╦   \n╚╦╝║║║║ \n╩╚╝╚╝",
    "╔══╗....<3 \n╚╗╔╝..('\\../') \n╔╝╚╗..( . ) \n╚══╝..(,,)(,,) \n╔╗╔═╦╦╦═╗ ╔╗╔╗ \n║╚╣║║║║╩╣ ║╚╝║ \n╚═╩═╩═╩═╝ ╚══╝",
    "░I░L░O░V░E░Y░U░",
    "┈┈╭╱▔▔▔▔╲╮┈┈┈\n┈┈╰╱╭▅╮╭▅╮╲╯┈┈┈\n╳┈┈▏╰┈▅▅┈╯▕┈┈┈┈\n┈┈┈╲┈╰╯┈╱┈┈╳┈\n┈┈┈╱╱▔╲╱▔╲╲┈┈┈┈\n┈╭╮▔▏┊┊▕▔╭╮┈╳\n┈┃┊┣▔╲┊┊╱▔┫┊┃┈┈\n┈╰╲╱╯┈╳",
    "╔ღ═╗╔╗\n╚╗╔╝║║ღ═╦╦╦═ღ\n╔╝╚╗ღ╚╣║║║║╠╣\n╚═ღ╝╚═╩═╩ღ╩═╝",
    "╔══╗ \n╚╗╔╝ \n╔╝(¯'v'¯) \n╚══'.¸./\n╔╗╔═╦╦╦═╗ ╔╗╔╗ \n║╚╣║║║║╩╣ ║╚╝║ \n╚═╩═╩═╩═╝ ╚══╝",
    "╔╗ \n║║╔═╦═╦═╦═╗ ╔╦╗ \n║╚╣╬╠╗║╔╣╩╣ ║║║ \n╚═╩═╝╚═╝╚═╝ ╚═╝ \n╔═╗ \n║═╬═╦╦╦═╦═╦═╦═╦═╗ \n║╔╣╬║╔╣╩╬╗║╔╣╩╣╔╝ \n╚╝╚═╩╝╚═╝╚═╝╚═╩╝",
    "╔══╗ \n╚╗╔╝ \n╔╝╚╗ \n╚══╝ \n╔╗ \n║║╔═╦╦╦═╗ \n║╚╣║║║║╚╣ \n╚═╩═╩═╩═╝ \n╔╗╔╗ ♥️ \n║╚╝╠═╦╦╗ \n╚╗╔╣║║║║ \n═╚╝╚═╩═╝",
    "╔══╗╔╗  ♡ \n╚╗╔╝║║╔═╦╦╦╔╗ \n╔╝╚╗║╚╣║║║║╔╣ \n╚══╝╚═╩═╩═╩═╝\n­­­­­­­­­­­­YOU",
    "╭╮╭╮╮╭╮╮╭╮╮╭╮╮ \n┃┃╰╮╯╰╮╯╰╮╯╰╮╯ \n┃┃╭┳┳╮╭┳╮ \n┃┃┃┃╭╮┣╮┃┃╭┫╭╮┃ \n┃╰╯┃╰╯┃┃╰╯┃┃╰┻┻╮ \n╰┻╯╰╯╰╯",
    "┊┊╭╮┊┊┊┊┊┊┊┊┊┊┊ \n╋╯┊┊┊┊┊┊┊┊┊┊┊ \n┊┊┃┊╭┳╮╭┓┊╭╮╭╮ \n╭╋╋╯┣╯┃┊┃╰╋╯ \n╰╯┊╰╯┊╰┛┊╰",
]

__MODULE__ = "ᴀɴɪᴍᴀꜱɪ"
__HELP__ = """
<blockquote><b>Bantuan Untuk Animasi

perintah :
    <code>{0}dino</code>
    <code>{0}awk</code>
    <code>{0}loveyou</code>
    <code>{0}ange</code>
    <code>{0}hmm</code>
    <code>{0}lipkol</code>
    <code>{0}kntl</code>
    <code>{0}ajg</code>
    <code>{0}kocok</code>
    <code>{0}heli</code>
    <code>{0}y</code>
    <code>{0}nakal</code>
    <code>{0}tank</code>
    <code>{0}nah</code>
    <code>{0}tembak</code>
    <code>{0}piss</code>
    <code>{0}bundir</code>
    <code>{0}bot</code>
    <code>{0}spongebob</code></b></blockquote>
"""

@PY.UBOT("loveyou")
@PY.TOP_CMD
async def lopeyo(client, message):
    noble = random.choice(NOBLE)
    await message.reply(noble)

@PY.UBOT("hmm")
@PY.TOP_CMD
async def hmmm(client, message):
    await message.reply(
        "┈┈╱▔▔▔▔▔╲┈┈┈HM┈HM\n┈╱┈┈╱▔╲╲╲▏┈┈┈HMMM\n╱┈┈╱╱▔▔▔▔▔╲╮┈┈\n▏┈▕┃▕╱▔╲╱▔╲▕╮┃┈┈\n▏┈▕╰▏▊▕▕▋▕▕╯┈┈\n╲┈┈╲╱▔╭╮▔▔┳╲╲┈┈┈\n┈╲┈┈▏╭╯▕▕┈┈┈\n┈┈╲┈╲▂▂▂▂▂▂╱╱┈┈┈\n┈┈┈┈▏┊┈┈┈┈┊┈┈┈╲\n┈┈┈┈▏┊┈┈┈┈┊▕╲┈┈╲\n┈╱▔╲▏┊┈┈┈┈┊▕╱▔╲▕\n┈▏┈┈┈╰┈┈┈┈╯┈┈┈▕▕\n┈╲┈┈┈╲┈┈┈┈╱┈┈┈╱┈╲\n┈┈╲┈┈▕▔▔▔▔▏┈┈╱╲╲╲▏\n┈╱▔┈┈▕┈┈┈┈▏┈┈▔╲▔▔\n┈╲▂▂▂╱┈┈┈┈╲▂▂▂╱┈ ",
    )

@PY.UBOT("kntl")
@PY.TOP_CMD
async def kntl(client, message):
    emoji = get_text(message)
    kontol = MEMES.GAMBAR_KONTOL
    if emoji:
        kontol = kontol.replace("⡀", emoji)
    await message.reply(kontol)

@PY.UBOT("penis")
@PY.TOP_CMD
async def pns(client, message):
    emoji = get_text(message)
    titid = MEMES.GAMBAR_TITIT
    if emoji:
        titid = titid.replace("😋", emoji)
    await message.reply(titid)

@PY.UBOT("heli")
@PY.TOP_CMD
async def helikopter(client, message):
    await message.reply(
        "▬▬▬.◙.▬▬▬ \n"
        "═▂▄▄▓▄▄▂ \n"
        "◢◤ █▀▀████▄▄▄▄◢◤ \n"
        "█▄ █ █▄ ███▀▀▀▀▀▀▀╬ \n"
        "◥█████◤ \n"
        "══╩══╩══ \n"
        "╬═╬ \n"
        "╬═╬ \n"
        "╬═╬ \n"
        "╬═╬ \n"
        "╬═╬ \n"
        "╬═╬ \n"
        "╬═╬ Hallo Semuanya :) \n"
        "╬═╬☻/ \n"
        "╬═╬/▌ \n"
        "╬═╬/ \\ \n",
    )

@PY.UBOT("tembak")
@PY.TOP_CMD
async def dornembak(client, message):
    await message.reply(
        "_/﹋\\_\n" "(҂`_´)\n" "<,︻╦╤ ҉\n" r"_/﹋\_" "\nMau Jadi Pacarku Gak?!",
    )

@PY.UBOT("bundir")
@PY.TOP_CMD
async def ngebundir(client, message):
    await message.reply(
        "`Dadah Semuanya...`          \n　　　　　|"
        "\n　　　　　| \n"
        "　　　　　| \n"
        "　　　　　| \n"
        "　　　　　| \n"
        "　　　　　| \n"
        "　　　　　| \n"
        "　　　　　| \n"
        "　／￣￣＼| \n"
        "＜ ´･ 　　 |＼ \n"
        "　|　３　 | 丶＼ \n"
        "＜ 、･　　|　　＼ \n"
        "　＼＿＿／∪ _ ∪) \n"
        "　　　　　 Ｕ Ｕ\n",
    )

@PY.UBOT("awk")
@PY.TOP_CMD
async def awikwok(client, message):
    await message.reply(
        "██▀▀▀██\n"
        "▄▀█▄▄▄▄▀█▄▄▄\n"
        "▄▀█▄▄██▄▄\n"
        "▄▄▄▀▀▄▄▄▄▀▀▄\n"
        "▀▀▀▀▀▀\n`Awkwokwokwok..`",
    )

@PY.UBOT("ya")
@PY.TOP_CMD
async def ysaja(client, message):
    await message.reply(
        "‡‡‡‡‡‡‡‡‡‡‡‡▄▄▄▄\n"
        "‡‡‡‡‡‡‡‡‡‡‡█‡‡‡‡█\n"
        "‡‡‡‡‡‡‡‡‡‡‡█‡‡‡‡█\n"
        "‡‡‡‡‡‡‡‡‡‡█‡‡‡‡‡█\n"
        "‡‡‡‡‡‡‡‡‡█‡‡‡‡‡‡█\n"
        "██████▄▄█‡‡‡‡‡‡████████▄\n"
        "▓▓▓▓▓▓█‡‡‡‡‡‡‡‡‡‡‡‡‡‡‡‡‡‡‡█\n"
        "▓▓▓▓▓▓█‡‡‡‡‡‡‡‡‡‡‡‡‡‡‡‡‡‡‡█\n"
        "▓▓▓▓▓▓█‡‡‡‡‡‡‡‡‡‡‡‡‡‡‡‡‡‡‡█\n"
        "▓▓▓▓▓▓█‡‡‡‡‡‡‡‡‡‡‡‡‡‡‡‡‡‡‡█\n"
        "▓▓▓▓▓▓█‡‡‡‡‡‡‡‡‡‡‡‡‡‡‡‡‡‡‡█\n"
        "▓▓▓▓▓▓█████‡‡‡‡‡‡‡‡‡‡‡‡██\n"
        "█████‡‡‡‡‡‡‡██████████\n",
    )

@PY.UBOT("bot")
@PY.TOP_CMD
async def bot(client, message):
    await message.reply(
       "╔╗╔╦══╦═╦═╦══╦═╦══╗\n"
       "║║║║══╣╦╣╬║╔╗║║╠╗╔╝\n"
       "║╚╝╠══║╩╣╗╣╔╗║║║║║\n"
       "╚══╩══╩═╩╩╩══╩═╝╚╝\n", 
    ) 

@PY.UBOT("tank")
async def tank(client, message):
    await message.reply(
        "█۞███████]▄▄▄▄▄▄▄▄▄▄▃ \n"
        "▂▄▅█████████▅▄▃▂…\n"
        "[███████████████████]\n"
        "◥⊙▲⊙▲⊙▲⊙▲⊙▲⊙▲⊙◤\n",
    )

@PY.UBOT("babi")
@PY.TOP_CMD
async def babi(client, message):
    await message.reply(
        "┈┈┏╮╭┓┈╭╮\n"
        "┈┈┃┏┗┛┓┃╭┫Ngok ┃\n"
        "┈┈╰┓▋▋┏╯╯╰╯\n"
        "┈╭┻╮╲┗╮╭╮┈\n"
        "┈┃▎▎┃╲╲╲╲╲╲┣╯┈\n"
        "┈╰┳┻▅╯╲╲╲╲┃┈┈┈\n"
        "┈┈┈╰┳┓┏┳┓┏╯┈┈┈\n"
        "┈┈┈┈┈┗┻┛┗┻┛┈┈┈┈\n",
    )

@PY.UBOT("ange")
@PY.TOP_CMD
async def piciieess(client, message):
    await message.edit("Ayanggg 😖")
    await asyncio.sleep(2)
    await message.edit("Aku Ange 😫")
    await asyncio.sleep(2)
    await message.edit("Ayuukk Picies Yang 🤤")

@PY.UBOT("lipkol")
@PY.TOP_CMD
async def lipkoll(client, message):
    await message.edit("Ayanggg 😖")
    await asyncio.sleep(2)
    await message.edit("Kangeeen 👉👈")
    await asyncio.sleep(2)
    await message.edit("Pingiinn Slipkool Yaaang 🥺👉👈")

@PY.UBOT("nakal")
@PY.TOP_CMD
async def nakall(client, message):
    await message.edit("Ayanggg ih🥺")
    await asyncio.sleep(2)
    await message.edit("Nakal Banget Dah Ayang 🥺")
    await asyncio.sleep(2)
    await message.edit("Aku Gak Like Ayang 😠")
    await asyncio.sleep(2)
    await message.edit("Pokoknya Aku Gak Like Ih 😠")

@PY.UBOT("piss")
@PY.TOP_CMD
async def peace(client, message):
    await message.reply(
        "┈┈┈┈PEACE MAN┈┈┈┈\n"
        "┈┈┈┈┈┈╭╮╭╮┈┈┈┈┈┈\n"
        "┈┈┈┈┈┈┃┃┃┃┈┈┈┈┈┈\n"
        "┈┈┈┈┈┈┃┃┃┃┈┈┈┈┈┈\n"
        "┈┈┈┈┈┈┃┗┛┣┳╮┈┈┈┈\n"
        "┈┈┈┈┈╭┻┓┃┃┈┈┈┈\n"
        "┈┈┈┈┈┃╲┏╯┻┫┈┈┈┈\n"
        "┈┈┈┈┈╰╮╯┊┊╭╯┈┈┈┈\n",
    )

@PY.UBOT("spongebob")
@PY.TOP_CMD
async def spongebobss(client, message):
    await message.reply(
        "╲┏┳┓╲╲\n"
        "╲┃◯┃╭┻┻╮╭┻┻╮┃╲╲\n"
        "╲┃╮┃┃╭╮┃┃╭╮┃┃╲╲\n"
        "╲┃╯┃┗┻┻┛┗┻┻┻┻╮╲\n"
        "╲┃◯┃╭╮╰╯┏┳╯╲\n"
        "╲┃╭┃╰┏┳┳┳┳┓◯┃╲╲\n"
        "╲┃╰┃◯╰┗┛┗┛╯╭┃╲╲\n",
    )

@PY.UBOT("kocok")
@PY.TOP_CMD
async def kocokk(client, message):
    await message.edit("KOCOKINNNN DONG SAYANKKKKK🤤🤤🥵🥵")
    frames = [
        "8✊====D", "8=✊===D", "8==✊==D", "8===✊=D", "8====✊D",
        "8===✊=D", "8==✊==D", "8=✊===D", "8✊====D"
    ]
    # Ulangi animasi beberapa kali
    for _ in range(2):
        for frame in frames:
            await message.edit(frame)
            await asyncio.sleep(0.1)
    
    # Bagian Crott
    crot_frames = [
        "8====✊D💦", "8===✊=D💦💦", "8==✊==D💦💦💦", 
        "8=✊===D💦💦💦💦", "8✊====D💦💦💦💦💦"
    ]
    for frame in crot_frames:
        await message.edit(frame)
        await asyncio.sleep(0.1)

    await message.edit("**CROOTTTT**")
    await asyncio.sleep(0.5)
    await message.edit("**CROOTTTT AAAHHH BASAHH.....**")
    await asyncio.sleep(0.5)
    await message.edit("**AHHH ENAKKKKK SAYANGGGG🤤🤤🥵🥵**")

@PY.UBOT("dino")
@PY.TOP_CMD
async def adadino(client, message):
    await message.edit("`DIN DINNN.....`")
    await asyncio.sleep(1)
    await message.edit("`DINOOOOSAURUSSSSS!!`")
    await asyncio.sleep(1)
    
    dino_frames = [
        "`🏃                        🦖`",
        "`🏃                       🦖`",
        "`🏃                      🦖`",
        "`🏃                     🦖`",
        "`🏃   `LARII`          🦖`",
        "`🏃                   🦖`",
        "`🏃                  🦖`",
        "`🏃                 🦖`",
        "`🏃                🦖`",
        "`🏃               🦖`",
        "`🏃              🦖`",
        "`🏃             🦖`",
        "`🏃            🦖`",
        "`🏃           🦖`",
        "`🏃WOARGH!   🦖`"
    ]
    for frame in dino_frames:
        await message.edit(frame)
        await asyncio.sleep(0.1)
        
    await message.edit("`DIA SEMAKIN MENDEKAT!!!`")
    await asyncio.sleep(1)
    await message.edit("`🏃    🦖`")
    await asyncio.sleep(0.5)
    await message.edit("`Dahlah Pasrah Aja`")
    await asyncio.sleep(1)
    await message.edit("`🧎🦖`")
    await asyncio.sleep(2)
    await message.edit("-TAMAT-")

@PY.UBOT("ajg")
@PY.TOP_CMD
async def anjg(client, message):
    await message.reply(
        "╥╭╮┳\n"
        "╢╭╮╭┫┃▋▋▅┣\n"
        "╢┃╰┫┈┈┈┈┈┃┃┈┈╰┫┣\n"
        "╢╰┫┈┈┈┈┈╰╯╰┳╯┣\n"
        "╢┊┊┃┏┳┳┓┏┳┫┊┊┣\n"
        "╨┗┛┗┛┗┛┗┛┻\n",
    )

@PY.UBOT("nah")
@PY.TOP_CMD
async def nahlove(client, message):
    msg = await message.reply("`\n(\\_/)`" "`\n(●_●)`" "`\n />💖 *Ini Buat Kamu`")
    await asyncio.sleep(2)
    await msg.edit("`\n(\\_/)`" "`\n(●_●)`" "`\n💖<\\  *Tapi Bo'ong`")
