import discord
import os
import random
from discord.ext import commands
from discord import app_commands
from datetime import datetime
from zoneinfo import ZoneInfo

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

ROASTS_ENGLISH = [
    "Bro, your WiFi is faster than your brain.",
    "You are the reason instructions say do not eat.",
    "Your comebacks are so slow, they need a loading screen.",
    "If laziness was a sport, you would win gold without moving.",
    "You are like a software update, nobody asked for you.",
    "Your brain has 2 tabs open and both are frozen.",
    "You are proof that even Google cannot find everything.",
    "You bring joy when you leave the VC.",
    "Your gaming skills are like my grandma driving, scary and slow.",
    "You are the human version of 404 Not Found.",
    "Bro, you have the IQ of a loading bar stuck at 1 percent.",
    "Your aura is so low, even your shadow left you.",
    "Your jokes are so dry, Sahara is jealous.",
    "You are the reason we have a mute button.",
    "Your rank is so low, even bots feel bad for you.",
    "You talk so much, even your mic wants to mute itself.",
]

ROASTS_HINDI = [
    "Bhai tera dimag to 2G network se bhi slow hai.",
    "Bhai tu itna lazy hai, aalsi bhi tujhse haar maan jaye.",
    "Bhai teri shakal dekh ke to WiFi bhi disconnect ho jaye.",
    "Bhai tu VC me aata hai to sab mute kar dete hai.",
    "Bhai teri game dekh ke bot bhi sharma jaye.",
    "Bhai tu itna bakwas joke marta hai, Alexa bhi chup ho jati hai.",
    "Bhai tera aura to minus me chal raha hai.",
    "Bhai tu chala jaye to sab khush ho jate hai.",
    "Bhai teri English sun ke dictionary bhi ro pade.",
    "Bhai tu hai hi isliye ki logon ko hasi aaye tujhpe!",
    "Bhai tu itna slow hai, kachua bhi tujhe overtake kar de.",
    "Bhai tera dimag to bina charger wale phone jaisa hai.",
    "Bhai teri awaaz sun ke to padosi bhi ghar chhod de.",
    "Bhai tu exam me bhi fail hota hai.",
    "Bhai teri photo dekh ke to camera bhi blur ho jaye.",
    "Bhai tu itna kanjus hai, kanjusi bhi tujhse paise maange.",
]

@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"Bhai {bot.user} online hai!")

@bot.tree.command(name="ping", description="Tera ping bataega / Check your ping")
async def ping(interaction: discord.Interaction):
    ms = round(bot.latency * 1000)
    await interaction.response.send_message(f"Bhai tera ping {ms}ms hai! Bro your ping is {ms}ms! Ekdum fast hai! 🔥")

@bot.tree.command(name="mytime", description="Duniya ka time / World time")
async def mytime(interaction: discord.Interaction):
    india = datetime.now(ZoneInfo("Asia/Kolkata")).strftime("%I:%M %p")
    china = datetime.now(ZoneInfo("Asia/Shanghai")).strftime("%I:%M %p")
    usa = datetime.now(ZoneInfo("America/New_York")).strftime("%I:%M %p")
    germany = datetime.now(ZoneInfo("Europe/Berlin")).strftime("%I:%M %p")
    await interaction.response.send_message(
        f"**Bhai Time Dekh Le / Check The Time Bro -**\n"
        f"🇮🇳 India: {india}\n"
        f"🇨🇳 China: {china}\n"
        f"🇺🇸 USA: {usa}\n"
        f"🇩🇪 Germany: {germany}"
    )

@bot.tree.command(name="nandini", description="Mat puch bhai / Don't ask bro")
async def nandini(interaction: discord.Interaction):
    await interaction.response.send_message("she's mine go find yours eh 🔪")

@bot.tree.command(name="roast", description="Roast someone / Kisi ko roast kar")
@app_commands.describe(user="Kisko roast karna hai?", language="Hindi ya English?")
@app_commands.choices(language=[
    app_commands.Choice(name="hindi", value="hindi"),
    app_commands.Choice(name="english", value="english"),
])
async def roast(interaction: discord.Interaction, user: discord.Member = None, language: str = "hindi"):
    target = user.mention if user else interaction.user.mention
    if language == "english":
        roast_text = random.choice(ROASTS_ENGLISH)
    else:
        roast_text = random.choice(ROASTS_HINDI)
    await interaction.response.send_message(f"{target} {roast_text} 💀")

@bot.event
async def on_message(message):
    if message.author.bot:
        return
    msg = message.content.lower()
    if msg in ["hello", "hi", "hey", "hii"]:
        await message.channel.send(f"Hello {message.author.mention}! Nunu Bot aa gaya! / Nunu Bot is here! 😂")
    await bot.process_commands(message)

bot.run(os.getenv("DISCORD_TOKEN"))
