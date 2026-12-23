import asyncio
import discord
import os
import psycopg
import sys

from discord.ext import commands
from actions import Actions
from events import Events
from cfg import cfg_init, cfgs
from db import db_connect

cfg_init()

db_connect(cfgs["url"], cfgs["timeout"], cfgs["run_migrations"])

intents = discord.Intents.default()
intents.message_content = True

description = """A Discord moderation bot."""

bot = commands.Bot(command_prefix="?", description=description, intents=intents)


async def init_cogs():
    await bot.add_cog(Actions(bot))
    await bot.add_cog(Events(bot))


asyncio.run(init_cogs())

bot.run(cfgs["token"])
