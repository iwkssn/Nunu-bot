import discord
import os
from discord.ext import commands
from datetime import datetime
from zoneinfo import ZoneInfo

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"Bhai {bot.user} online hai!")

# 1. PING - KISI KA BHI PING
@bot.tree.command(name="ping", description="Tera ping bataega bhai")
async def ping(interaction: discord.Interaction):
    ms = round(bot.latency * 1000)
    await interaction.response.send_message(f"Bhai tera ping {ms}ms hai! Ekdum fast hai! 🔥")

# 2. MY TIME NOW
@bot.tree.command(name="mytime", description="Duniya ka time dekh")
async def mytime(interaction: discord.Interaction):
    india = datetime.now(ZoneInfo("Asia/Kolkata")).strftime("%I:%M %p")
    china = datetime.now(ZoneInfo("Asia/Shanghai")).strftime("%I:%M %p")
    usa = datetime.now(ZoneInfo("America/New_York")).strftime("%I:%M %p")
    germany = datetime.now(ZoneInfo("Europe/Berlin")).strftime("%I:%M %p")

    await interaction.response.send_message(
        f"**Bhai Time Dekh Le -**\n"
        f"🇮🇳 India: {india}\n"
        f"🇨🇳 China: {china}\n"
        f"🇺🇸 USA: {usa}\n"
        f"🇩🇪 Germany: {germany}"
    )

# 3. NANDINI WALA
@bot.tree.command(name="nandini", description="Mat puch bhai")
async def nandini(interaction: discord.Interaction):
    await interaction.response.send_message("she's mine go find yours eh 🔪")

# 4. HELLO / HI WALA FEATURE
@bot.event
async def on_message(message):
    if message.author.bot:
        return
    msg = message.content.lower()
    if msg in ["hello", "hi", "hey", "hii"]:
        await message.channel.send(f"Hello {message.author.mention}! Nunu Bot aa gaya! 😂")
    await bot.process_commands(message)

     bot.run(os.getenv("DISCORD_TOKEN"))
