import os
import psycopg
import sys
import math


def db_op(url, timeout, ids, op="set"):
    try:
        with psycopg.connect(url, connect_timeout=timeout) as conn:
            try:
                with conn.cursor() as cur:
                    if op == "set":
                        cur.executemany(
                            "INSERT INTO privileged_users (id) VALUES (%s)", ids
                        )
                        conn.commit()
                    cur.execute("SELECT id FROM privileged_users order by id")
                    for record in cur:
                        print(record[0])
            except (Exception, psycopg.DatabaseError) as error:
                print(error)
    except psycopg.OperationalError as exc:
        print(str(exc))


def is_valid_snowflake(snowflake):
    digits = int(math.log10(snowflake)) + 1
    if not 17 <= digits <= 19:
        raise ValueError


if len(sys.argv) < 2:
    print(f"usage: python {os.path.basename(__file__)} [--list-users] <ids>")
    sys.exit(1)

try:
    url = os.environ["POSTGRES_URL"]
except KeyError as e:
    print(f"Please set the environment variable {e}")
    sys.exit(1)

timeout = os.getenv("POSTGRES_CONN_TIMEOUT", "5")

ids = list()

if sys.argv[1] == "--list-users":
    db_op(url, float(timeout), ids, "list")
    sys.exit(0)

for i in sys.argv[1:]:
    try:
        i = int(i)
        is_valid_snowflake(i)
        ids.append([i])
    except ValueError:
        print(f"Skipping bad ID '{i}'")

db_op(url, timeout, ids)
