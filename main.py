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
    "You're the reason the instructions say 'do not eat'.",
    "Your comebacks are so slow, they need a loading screen.",
    "If laziness was an Olympic sport, you'd win gold without moving.",
    "You're like a software update, nobody asked for you but here you are.",
    "Your brain has 2 tabs open and both are frozen.",
    "You're proof that even Google can't find everything.",
    "You bring everyone so much joy... when you leave the VC.",
    "Your gaming skills are like my grandma's driving, scary and slow.",
    "You're the human version of '404 Not Found'.",
    "Bro, you have the IQ of a loading bar stuck at 1%.",
    "Your aura is so low, even your shadow left you.",
    "Your jokes are so dry, Sahara is jealous.",
    "You're the reason we have a mute button.",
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
    "Bhai tu hai hi isliye ki logon ko hasi aaye... tujhpe!",
    "Bhai tu itna slow hai, kachua bhi tujhe overtake kar de.",
    "Bhai tera dimag to charger ke bina phone jaisa hai, kabhi on hi nahi hota.",
    "Bhai teri awaaz sun ke to padosi bhi ghar chhod de.",
    "Bhai tu exam me bhi copy kar ke
