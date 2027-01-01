import discord
from discord import app_commands
from discord.ext import commands
from psycopg import DatabaseError, InterfaceError

from .db import is_user_privileged
from .log import print_red
from .notify import notify_owner


class Actions(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @staticmethod
    async def _respond(interaction, content):
        if interaction.response.is_done():
            await interaction.followup.send(content, ephemeral=True)
        else:
            await interaction.response.send_message(content, ephemeral=True)

    async def cog_app_command_error(self, interaction, error):
        error = getattr(error, "original", error)
        if isinstance(error, (InterfaceError, DatabaseError)):
            await self._respond(interaction, ":x: A database error has occurred.")
            print_red(
                f"db error in {interaction.command}: {type(error).__name__}: {error}"
            )
            await notify_owner(
                self.bot,
                f"db error in {interaction.command}: {type(error).__name__}: {error}",
            )
        elif isinstance(error, app_commands.BotMissingPermissions):
            await self._respond(
                interaction,
                ":x: The bot lacks the needed permissions to perform this command.",
            )
        elif isinstance(error, app_commands.MissingPermissions):
            await self._respond(interaction, ":x: Try harder Hashimoto-san!")
        elif isinstance(error, discord.Forbidden):
            await self._respond(
                interaction,
                ":x: The bot lacks the needed permissions to perform this command.",
            )
        else:
            print_red(f"unhandled error in {interaction.command}: {error!r}")
            await notify_owner(
                self.bot, f"db error in {interaction.command}: {error!r}"
            )
            await self._respond(interaction, ":x: Something went wrong.")

    @app_commands.command()
    @app_commands.checks.has_permissions(manage_messages=True)
    @app_commands.checks.bot_has_permissions(
        manage_messages=True, read_message_history=True
    )
    async def tidy(self, interaction, number: app_commands.Range[int, 1, 300]):
        """Mass-deletes messages."""
        await interaction.response.defer(ephemeral=True, thinking=True)

        await interaction.channel.purge(limit=number, bulk=True)
        await interaction.channel.send(
            f":white_check_mark: **{number}** messages cleared. It's time for a Great Leap Forward."
        )
        try:
            await interaction.delete_original_response()
        except discord.NotFound:
            pass

    @app_commands.command()
    async def ping(self, interaction):
        """Checks the bot's operation."""
        if await is_user_privileged(self.bot.pool, interaction.user.id):
            await interaction.response.send_message(":ping_pong:")
        else:
            raise app_commands.MissingPermissions(["privileged"])
