import discord
from discord.ext import commands
from psycopg import Error as PGError

from db import is_user_privileged


class Actions(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    async def cog_command_error(self, ctx, error):
        error = getattr(error, "original", error)
        if isinstance(error, PGError):
            await ctx.send(":x: A database error has occurred.")
            raise error
        elif isinstance(error, commands.BotMissingPermissions):
            await ctx.send(
                    ":x: The bot lacks the needed permissions to perform this command."
            )
        elif isinstance(error, commands.MissingPermissions):
            await ctx.send(":x: Try harder Hashimoto-san!")
        elif isinstance(error, commands.MissingRequiredArgument):
            pass
        elif isinstance(error, commands.BadArgument):
            pass
        elif isinstance(error, discord.Forbidden):
            await ctx.send(
                ":x: The bot lacks the needed permissions to perform this command."
            )
        else:
            raise error

    @commands.command()
    @commands.has_permissions(manage_messages=True)
    @commands.bot_has_permissions(manage_messages=True, read_message_history=True)
    async def tidy(self, ctx, number: int):
        if 1 <= number <= 300:
            await ctx.channel.purge(limit=number, bulk=True)
            await ctx.send(
                f":white_check_mark: **{number}** messages cleared. It's time for a Great Leap Forward."
            )
        else:
            await ctx.send("Please specify a number between 1 and 300.")

    @commands.command()
    async def ping(self, ctx):
        if await is_user_privileged(self.bot.pool, ctx.author.id):
            await ctx.send(":ping_pong:")
