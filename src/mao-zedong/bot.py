import discord
import psycopg_pool
from discord.ext import commands

from actions import Actions
from db import db_check, db_init
from events import Events


class Bot(commands.Bot):
    config = None
    pool = None

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.config = kwargs.get("config")
        self.pool: psycopg_pool.AsyncConnectionPool | None = None

    async def setup_hook(self):
        try:
            self.pool = await db_init(self.config)
            await db_check(self.pool, self.config)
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
