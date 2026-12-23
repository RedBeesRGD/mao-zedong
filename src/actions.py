import discord

from discord.ext import commands
from discord.ext.commands import has_permissions

from cfg import cfgs
from db import is_user_privileged


class Actions(commands.Cog):
    @commands.command()
    @commands.has_permissions(manage_messages=True)
    async def tidy(self, ctx, number: int):
        if 1 <= number <= 300:
            await ctx.channel.purge(limit=number, bulk=True)
            await ctx.send(
                f":white_check_mark: **{number}** messages cleared. It's time for a Great Leap Forward."
            )
        else:
            await ctx.send("Please specify a number between 1 and 300.")

    @tidy.error
    async def tidy_error(self, ctx, error):
        if isinstance(error, commands.MissingPermissions):
            await ctx.send(":x: Try harder Hashimoto-san!")

    @commands.command()
    async def ping(self, ctx):
        if is_user_privileged(cfgs["url"], cfgs["timeout"], ctx.message.author.id):
            await ctx.send(":ping_pong:")
