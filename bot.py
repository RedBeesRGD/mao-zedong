import asyncio
import discord
import os

from discord.ext import commands
from discord.ext.commands import has_permissions

try:
    token = os.environ['BOT_TOKEN']
except KeyError:
    print("Please set the environment variable BOT_TOKEN")
    sys.exit(1)

intents = discord.Intents.all()

description = """A dummy description."""

bot = commands.Bot(command_prefix='?', description=description, intents=intents)

@bot.event
async def on_ready():
    assert bot.user is not None

    print(f'We have logged in as {bot.user}')

@bot.command(pass_context = True)
@commands.has_permissions(manage_messages=True)
async def tidy(ctx, number: int):
    if 1 <= number <= 300:
        await ctx.channel.purge(limit=number, bulk=True)
        await ctx.send(f':white_check_mark: **{number}** messages cleared. It\'s time for a Great Leap Forward.')
    else:
        await ctx.send('Please specify a number between 1 and 300.')

@tidy.error
async def tidy_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send(':x: Try harder Hashimoto-san!')

bot.run(token)

