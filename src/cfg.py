import os
import sys

from lib import log

cfgs = {}


def cfg_init():
    try:
        cfgs["url"] = os.environ["POSTGRES_URL"]
        cfgs["token"] = os.environ["BOT_TOKEN"]
    except KeyError as e:
        log.print_red(f"Please set the environment variable {e}")
        sys.exit(1)

    cfgs["timeout"] = float(os.getenv("POSTGRES_CONN_TIMEOUT", "5"))
    cfgs["run_migrations"] = os.getenv("RUN_MIGRATIONS", "n").strip().lower()
    cfgs["pool_min"] = os.getenv("POOL_MIN", "1")
    cfgs["pool_max"] = os.getenv("POOL_MAX", "5")
