import discord

from .log import print_red
from .cfg import Config


async def notify_owner(self, *args, **kwargs):
    config = Config()
    try:
        if config.bot_owner == 0:
            raise ValueError
        user = await self.fetch_user(config.bot_owner)
    except ValueError:
        print_red("couldn't get bot owner")
    await user.send(*args, **kwargs)
