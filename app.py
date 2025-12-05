import time
import psycopg2


time.sleep(5)  # wait for DB container

try:
    conn = psycopg2.connect(
        host="my-postgres",
        database="mydb",
        user="user",
        password="pass"
    )
    cursor = conn.cursor()

    print("Connected to PostgreSQL!")

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS people (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100)
        );
    """)
    conn.commit()
    print("Table created!")

    cursor.execute("INSERT INTO people (name) VALUES ('Vamsi') RETURNING id;")
    new_id = cursor.fetchone()[0]
    conn.commit()
    print("Inserted ID:", new_id)

    cursor.execute("SELECT * FROM people;")
    rows = cursor.fetchall()
    print("Fetched rows:", rows)

    cursor.close()
    conn.close()

except Exception as e:
    print("Error:", e)