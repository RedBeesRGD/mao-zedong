import discord
import psycopg_pool
from discord.ext import commands

from actions import Actions
from db import db_check, db_init
from events import Events


class Bot(commands.Bot):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.pool: psycopg_pool.AsyncConnectionPool | None = None

    async def setup_hook(self):
        try:
            self.pool = await db_init()
            await db_check(self.pool)
            await self.add_cog(Actions(self))
            await self.add_cog(Events(self))
        except BaseException:
            if self.pool is not None:
                await self.pool.close()
            raise

    async def close(self):
        try:
            await super().close()
        finally:
            if self.pool is not None:
                await self.pool.close()


def bot_init():
    intents = discord.Intents.default()
    intents.message_content = True
    description = """A Discord moderation bot."""

    return Bot(command_prefix="?", description=description, intents=intents)
