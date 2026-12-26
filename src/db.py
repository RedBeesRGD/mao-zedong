import psycopg_pool

from cfg import cfgs


async def schema_init(cur):
    await cur.execute("""
        CREATE TABLE IF NOT EXISTS privileged_users (
            id bigint PRIMARY KEY)
        """)


async def db_init():
    pool = psycopg_pool.AsyncConnectionPool(
        conninfo=cfgs["url"],
        min_size=int(cfgs["pool_min"]),
        max_size=int(cfgs["pool_max"]),
        open=False,
        check=psycopg_pool.AsyncConnectionPool.check_connection,
        timeout=float(cfgs["timeout"]),
        kwargs={"autocommit": True},
    )
    await pool.open(wait=True, timeout=float(cfgs["timeout"]))
    return pool


async def db_check(pool):
    async with pool.connection() as conn, conn.cursor() as cur:
        if cfgs["run_migrations"] == "y":
            await schema_init(cur)
        await cur.execute("""
            SELECT to_regclass('public.privileged_users')""")
        if (await cur.fetchone())[0] is None:
            raise RuntimeError(
                "The database schema has not been initialized. Please run the bot again with RUN_MIGRATIONS=y."
            )


async def is_user_privileged(pool, user_id):
    async with pool.connection() as conn, conn.cursor() as cur:
        await cur.execute(t"SELECT 1 FROM privileged_users WHERE id = {user_id}")
        return await cur.fetchone() is not None
