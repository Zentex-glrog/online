import discord
from discord.ext import commands
from discord import app_commands
import os
import asyncio
import yt_dlp

intents = discord.Intents.all()

class MyBot(commands.Bot):
    def __init__(self):
        super().__init__(command_prefix='!', intents=intents)
    
    async def setup_hook(self):
        await self.tree.sync()

bot = MyBot()
user_levels = {}

@bot.event
async def on_ready():
    await bot.change_presence(activity=discord.Activity(type=discord.ActivityType.listening, name="/help"))

@bot.tree.command(name="say")
async def say(interaction: discord.Interaction, message: str):
    await interaction.channel.send(message)
    await interaction.response.send_message("Done", ephemeral=True)

@bot.tree.command(name="kick")
@app_commands.checks.has_permissions(kick_members=True)
async def kick(interaction: discord.Interaction, member: discord.Member, reason: str = "None"):
    await member.kick(reason=reason)
    await interaction.response.send_message(f"✅ {member.name} kicked.")

@bot.tree.command(name="ban")
@app_commands.checks.has_permissions(ban_members=True)
async def ban(interaction: discord.Interaction, member: discord.Member, reason: str = "None"):
    await member.ban(reason=reason)
    await interaction.response.send_message(f"🚫 {member.name} banned.")

@bot.tree.command(name="timeout")
@app_commands.checks.has_permissions(moderate_members=True)
async def timeout(interaction: discord.Interaction, member: discord.Member, minutes: int):
    duration = discord.utils.utcnow() + asyncio.timedelta(minutes=minutes)
    await member.timeout(duration)
    await interaction.response.send_message(f"🔇 {member.mention} muted for {minutes}m.")

@bot.event
async def on_message(message):
    if message.author.bot: return
    user_id = str(message.author.id)
    user_levels[user_id] = user_levels.get(user_id, 0) + 1
    if user_levels[user_id] % 50 == 0:
        await message.channel.send(f"Level Up {message.author.mention}! Level: {user_levels[user_id]//50}")
    await bot.process_commands(message)

@bot.tree.command(name="play")
async def play(interaction: discord.Interaction, url: str):
    await interaction.response.defer()
    if not interaction.user.voice:
        return await interaction.followup.send("Connect to voice!")
    
    vc = interaction.guild.voice_client
    if not vc:
        vc = await interaction.user.voice.channel.connect()

    ydl_opts = {'format': 'bestaudio', 'noplaylist': True}
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)
        url2 = info['url']
    
    vc.play(discord.FFmpegPCMAudio(url2, before_options="-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5"))
    await interaction.followup.send(f"🎶 Playing: {info['title']}")

token = os.environ.get('MTQ2MzE0MDQ1NDU2NzUxMDA2Nw.GjdfSd.lghB28e9J_PoHhH8nL1ePchnITe4Wyp7c510fI')
bot.run(TOKEN)
