import asyncio
import discord
import os
import psycopg
import sys

from discord.ext import commands
from actions import Actions
from events import Events

try:
    url = os.environ["POSTGRES_URL"]
    token = os.environ["BOT_TOKEN"]
except KeyError as e:
    print(f"Please set the environment variable {e}")
    sys.exit(1)

timeout = os.getenv("POSTGRES_CONN_TIMEOUT", 5)

try:
    with psycopg.connect(url, connect_timeout=timeout) as conn:
        try:
            with conn.cursor() as cur:
                cur.execute("SELECT version()")
                single_row = cur.fetchone()
                print(f"{single_row}")
        except (Exception, psycopg.DatabaseError) as error:
            print(error)
except psycopg.OperationalError as exc:
    print(str(exc))
    sys.exit(1)

intents = discord.Intents.default()
intents.message_content = True

description = """A Discord moderation bot."""

bot = commands.Bot(command_prefix="?", description=description, intents=intents)


async def init_cogs():
    await bot.add_cog(Actions(bot))
    await bot.add_cog(Events(bot))


asyncio.run(init_cogs())

bot.run(token)
