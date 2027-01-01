import logging
import sys

import discord

from .bot import Bot
from .cfg import Config
from .log import error

COMMAND_PREFIX = "?"


def main():
    try:
        config = Config()
    except ValueError as e:
        error(f"{e}")

    intents = discord.Intents.default()
    intents.message_content = True

    description = """A Discord moderation bot."""

    bot = Bot(
        command_prefix=COMMAND_PREFIX,
        config=config,
        description=description,
        intents=intents,
    )
    bot.run(config.bot_token, log_handler=logging.StreamHandler(stream=sys.stdout))


if __name__ == "__main__":
    main()
