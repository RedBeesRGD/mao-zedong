import discord

from discord.ext import commands

class Events(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        
    @commands.Cog.listener()
    async def on_ready(self):
        assert self.bot.user is not None
        print(f'We have logged in as {self.bot.user}')
