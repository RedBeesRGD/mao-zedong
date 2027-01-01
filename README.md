# Mao Zedong

Mao Zedong is a Discord moderation bot, using discord.py and PostgreSQL. It aims to follow [12-factor app](https://12factor.net/) principles.

Mao Zedong requires the Message Content [privileged intent](https://support-dev.discord.com/hc/en-us/articles/6207308062871-What-are-Privileged-Intents) to perform his work for the People's Republic.

# Usage

These instructions require a systemd-based Linux system.

- Run `pip install .` in the project directory to install the package.
    - You will also need the PostgreSQL libraries to be installed. Depending on your OS, this may come in a package such as `postgresql-libs` or `libpq-dev`.
    - A C compiler is also necessary.
    - For development, you can instead run `pip install -e .[dev]` - this will make changes persist after the package is installed, as well as installing the development dependencies.

- Install [podman](https://podman.io/), and configure it for [rootless](https://github.com/podman-container-tools/podman/blob/main/docs/tutorials/rootless_tutorial.md) use.

- Create the `maozedong-database-password` secret within Podman, defining the database password you would like to use.
    - For example: `printf 'P@ssw0rd!' | podman secret create --replace maozedong-database-password -`

- Deploy the container at `deploy/maozedong-database.container`. 
    - This can be done by placing the container in `~/.config/containers/systemd`, then running `systemctl --user daemon-reload` to create the `maozedong-database` user service.
    - Then, start the service. It may take a couple minutes to download the PostgreSQL application image on the first run. Verify its status with `systemctl --user status maozedong-database`.

- [Configure](#config) the bot. `RUN_MIGRATIONS` should be set to `y` for the first run, to create the database schema.

- If desired, use the `add-privileged-user.py` script in `scripts` to add one or more [User IDs](https://support.discord.com/hc/en-us/articles/206346498-Where-can-I-find-my-User-Server-Message-ID) which are allowed to run privileged commands. The `BOT_OWNER` environment variable can also be set to define a bot owner user for error notifications.

- Then, run the bot with `mao-zedong`.

# Config

All config is stored in environment variables.

```
BOT_TOKEN=<token>
POSTGRES_URL=<PostgreSQL connection string - with the default container, use \
                                    postgresql://maozedong:<password>@localhost/maozedong>
RUN_MIGRATIONS=<y/n, default n>
DATABASE_TIMEOUT=<number, default 5>
BOT_OWNER=<snowflake, optional>
POOL_MIN=<number, default 1>
POOL_MAX=<number, default 5>
```

# Commands

All commands are registered as Discord slash commands. Type `/` followed by a command name for usage information.

```
tidy <count>
    Bulk-deletes <count> messages, if the user has the Manage Messages permission. Count must be 1-300.

ping (privileged)
    Verifies the bot's operation.
```
