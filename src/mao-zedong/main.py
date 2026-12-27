import logging
import sys
import discord

import log

from bot import Bot
from cfg import Config

COMMAND_PREFIX = "?"


def main():
    try:
        config = Config()
    except ValueError as e:
        log.error(f"{e}")

    intents = discord.Intents.default()
    intents.message_content = True

    bot = Bot(command_prefix=COMMAND_PREFIX, config=config, intents=intents)
    bot.run(config.bot_token, log_handler=logging.StreamHandler(stream=sys.stdout))

if __name__ == "__main__":
    main()
