import psycopg_pool


async def schema_init(cur):
    await cur.execute("""
        CREATE TABLE IF NOT EXISTS privileged_users (
            id bigint PRIMARY KEY)
        """)


async def db_init(config):
    pool = psycopg_pool.AsyncConnectionPool(
        conninfo=config.postgres_url,
        min_size=int(config.pool_min),
        max_size=int(config.pool_max),
        open=False,
        check=psycopg_pool.AsyncConnectionPool.check_connection,
        timeout=float(config.database_timeout),
        kwargs={"autocommit": True},
    )
    await pool.open(wait=True, timeout=float(config.database_timeout))
    return pool


async def db_check(pool, config):
    async with pool.connection() as conn, conn.cursor() as cur:
        if config.run_migrations:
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
