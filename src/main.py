import logging
import sys

from bot import bot_init
from cfg import cfg_init, cfgs


def main():
    handler = logging.StreamHandler(stream=sys.stdout)
    cfg_init()
    bot = bot_init()
    bot.run(cfgs["token"], log_handler=handler)


if __name__ == "__main__":
    main()
