import asyncio
import discord
import os

from discord.ext import commands
from actions import Actions
from events import Events

try:
    token = os.environ['BOT_TOKEN']
except KeyError:
    print("Please set the environment variable BOT_TOKEN")
    sys.exit(1)

intents = discord.Intents.all()

description = """A dummy description."""

bot = commands.Bot(command_prefix='?', description=description, intents=intents)

async def init_cogs():
    await bot.add_cog(Actions(bot))
    await bot.add_cog(Events(bot))

asyncio.run(init_cogs())

bot.run(token)
