from discord.ext import commands

import log

class Events(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_ready(self):
        assert self.bot.user is not None
        log.print_blue(f"We have logged in as {self.bot.user}")
