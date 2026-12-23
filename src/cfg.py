import os
import sys

cfgs = {}


def cfg_init():
    try:
        cfgs["url"] = os.environ["POSTGRES_URL"]
        cfgs["token"] = os.environ["BOT_TOKEN"]
    except KeyError as e:
        print(f"Please set the environment variable {e}")
        sys.exit(1)

    cfgs["timeout"] = os.getenv("POSTGRES_CONN_TIMEOUT", 5)
    cfgs["run_migrations"] = os.getenv("RUN_MIGRATIONS", "n")
