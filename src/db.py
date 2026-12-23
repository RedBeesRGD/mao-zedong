import psycopg
import sys


def schema_init(cur):
    cur.execute("""
        CREATE TABLE IF NOT EXISTS privileged_users (
            id bigint PRIMARY KEY)
        """)


def db_connect(url, timeout, run_migrations):
    try:
        with psycopg.connect(url, connect_timeout=timeout) as conn:
            try:
                with conn.cursor() as cur:
                    if run_migrations == "y":
                        schema_init(cur)
                    cur.execute("""
                        SELECT EXISTS (
                            SELECT FROM
                                pg_tables
                            WHERE
                                schemaname = 'public' AND
                                tablename = 'privileged_users'
                            );""")
                    if cur.fetchone()[0] == False:
                        print(
                            "The database schema has not been initialized. Please run the bot again with RUN_MIGRATIONS=y."
                        )
                        sys.exit(1)
            except (Exception, psycopg.DatabaseError) as error:
                print(error)
    except psycopg.OperationalError as exc:
        print(str(exc))
        sys.exit(1)


def is_user_privileged(url, timeout, id):
    try:
        with psycopg.connect(url, connect_timeout=timeout) as conn:
            try:
                with conn.cursor() as cur:
                    cur.execute(t"SELECT id FROM privileged_users WHERE id = {id}")
                    if cur.fetchone() == None:
                        return False
                    return True
            except (Exception, psycopg.DatabaseError) as error:
                print(error)
    except psycopg.OperationalError as exc:
        print(str(exc))
