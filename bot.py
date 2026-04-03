import os
from keepalive import keepalive

keepalive()

import asyncio
import discord
from discord.ext import commands

TOKEN = os.getenv("TOKEN")  # wklej swój token
WELCOME_CHANNEL_ID = 1489417113574834297  # Twój kanał powitalny

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

# Tworzymy pętlę zdarzeń ręcznie, bo w Python 3.14 w Windows nie ma domyślnej
loop = asyncio.new_event_loop()
asyncio.set_event_loop(loop)

bot = commands.Bot(command_prefix="!", intents=intents, loop=loop)

# ================= POWITANIE =================
@bot.event
async def on_member_join(member):
    channel = bot.get_channel(WELCOME_CHANNEL_ID)
    if not channel:
        return

    embed = discord.Embed(
        description=(
            "⏔⏔⏔ ꒰ ᧔ෆ᧓ ꒱ ⏔⏔⏔\n"
            f" ᴡɪᴛᴀᴊ, {member.mention}\n"
            "ᴍᴀᴍʏ ɴᴀᴅᴢɪᴇᴊᴇ ᴢᴇ ᴍɪʟᴏ ꜱᴘᴇᴅᴢɪꜱᴢ ᴄᴢᴀꜱ\n"
            "ɴᴀ ɴᴀꜱᴢʏᴍ ꜱᴇʀᴡᴇʀᴢᴇ\n"
            "ᴘʀᴢᴇᴄᴢʏᴛᴀᴊ ᴢᴀꜱᴀᴅʏ, ᴢᴏʙᴀᴄᴢ ɪᴘ\n"
            "ɪ ᴡᴄʜᴏᴅź ᴅᴏ ɴᴀꜱ!\n"
            "⫘⫘⫘⫘⫘⫘⫘"
        ),
        color=discord.Color.blue()
    )
    embed.set_thumbnail(url=member.avatar.url)
    await channel.send(embed=embed)

# ================= KOMENDA !avatar =================
@bot.command()
async def avatar(ctx, member: discord.Member = None):
    member = member or ctx.author
    embed = discord.Embed(
        description=f"Avatar użytkownika {member.display_name}",
        color=discord.Color.green()
    )
    embed.set_image(url=member.avatar.url)
    await ctx.send(embed=embed)

# ================= KOMENDA !server =================
@bot.command()
async def server(ctx):
    guild = ctx.guild
    embed = discord.Embed(
        description=(
            f"⌗ ɴᴀᴢᴡᴀ ꜱᴇʀᴡᴇʀᴀ: {guild.name}\n"
            f"⋮ ʟɪᴄᴢʙᴀ ᴜżʏᴛᴋᴏᴡɴɪᴋóᴡ: {guild.member_count}\n"
            f"┆ ɪᴅ ꜱᴇʀᴡᴇʀᴀ: {guild.id}"
        ),
        color=discord.Color.purple()
    )
    await ctx.send(embed=embed)

# ================= KOMENDA !info =================
@bot.command()
async def info(ctx, member: discord.Member = None):
    member = member or ctx.author
    roles = [role.name for role in member.roles if role.name != "@everyone"]
    roles_text = ", ".join(roles) if roles else "Brak"

    embed = discord.Embed(
        description=(
            f"ɴᴀᴢᴡᴀ: {member.display_name}\n"
            f"ᴅᴀᴛᴀ ᴢᴀʟᴏᴢᴇɴɪᴀ ᴋᴏɴᴛᴀ: {member.created_at.strftime('%d.%m.%Y')}\n"
            f"ᴘᴏꜱɪᴀᴅᴀɴᴇ ʀᴏʟᴇ: {roles_text}\n"
            f"ɪᴅ: {member.id}\n"
            f"{member.avatar.url}"
        ),
        color=discord.Color.orange()
    )
    embed.set_thumbnail(url=member.avatar.url)
    await ctx.send(embed=embed)

# ================= URUCHOMIENIE BOTA =================
bot.run(TOKEN)

