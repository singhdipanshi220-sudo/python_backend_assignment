import psycopg

from psycopg.rows import dict_row

 

URL = "postgresql://postgres:postgres@localhost/taskdb"

 

def get_conn():

    return psycopg.connect(URL, row_factory=dict_row)

 


# with get_conn() as conn:

#     conn.execute("""CREATE TABLE IF NOT EXISTS tasks (

#         id SERIAL PRIMARY KEY,

#         title VARCHAR(100) NOT NULL UNIQUE,

#         done BOOLEAN NOT NULL DEFAULT FALSE)""")

# print("table ready")

# sql = "INSERT INTO tasks (title, done) VALUES (%s, %s)"

# with get_conn() as conn:

#     conn.execute(sql, ("Buy milk1", False))

#     conn.execute(sql, ("Study SQL1", True))

# print("saved")


# with get_conn() as conn:

#     cur = conn.execute("SELECT * FROM tasks ORDER BY id")

#     rows = cur.fetchall()

#     print(rows)

# with get_conn() as conn:

#     sql = "SELECT * FROM tasks WHERE id = %s"

#     one = conn.execute(sql, (2,)).fetchone()

#     nobody = conn.execute(sql, (99,)).fetchone()

 

# print(one)

# print(nobody)

# create users

with get_conn() as conn:

    conn.execute("""

        CREATE TABLE IF NOT EXISTS users (

            id SERIAL PRIMARY KEY,

            email TEXT NOT NULL UNIQUE,

            password_hash TEXT NOT NULL

        )

    """)

print("users ready")