import os
from dataclasses import dataclass, fields


@dataclass
class Config:
    bot_token: ... = ""
    postgres_url: ... = "user=maozedong dbname=maozedong sslmode=disable"
    database_timeout: ... = 5.0
    run_migrations: ... = False
    pool_min: ... = 1
    pool_max: ... = 5
    bot_owner: ... = 0

    def __post_init__(self):
        for f in fields(self):
            value = os.getenv(f.name.upper())
            if value is None:
                continue
            setattr(self, f.name, self._parse_value(value, f.default))

        if self.bot_token == "":
            raise ValueError("bot token is required")

    def _parse_value(self, value, default):
        if isinstance(default, bool):
            return value.strip().lower() in {"1", "true", "yes", "y"}
        if isinstance(default, int):
            return int(value)
        if isinstance(default, float):
            return float(value)
        return value
