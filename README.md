Dockerize app :
1. Create project folder
mkdir docker-postgres-app
cd docker-postgres-app
First, we create a new directory named docker-postgres-app to store all our project files in one place.
Then, we move into this directory so that every file we create will belong to this project.
This step prepares a clean workspace where we will write our Python code, Dockerfile, and configuration files.




3. Create app.py
Create a file named app.py and add:
import psycopg2
import time
import os

time.sleep(5)

DB_HOST = os.getenv("DB_HOST", "my-postgres")
DB_NAME = os.getenv("DB_NAME", "mydb")
DB_USER = os.getenv("DB_USER", "user")
DB_PASSWORD = os.getenv("DB_PASSWORD", "pass")

def main():
    print("Connecting to PostgreSQL...")
    conn = psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD
    )
    print("Connected to PostgreSQL.")

    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100)
        );
    """)
    conn.commit()
    print("Table 'students' created or already exists.")

    cur.execute("INSERT INTO students (name) VALUES ('Yaswanth');")
    conn.commit()
    print("Inserted one row.")

    cur.execute("SELECT * FROM students;")
    rows = cur.fetchall()

    print("Data from DB:")
    for row in rows:
        print(row)

    cur.close()
    conn.close()
    print("Process complete.")

if __name__ == "__main__":
    main()


3. Create Dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

CMD ["python", "app.py"]

4. Create custom Docker network
docker network create mynetwork
This network allows the Python container and PostgreSQL container to communicate by name.
 
Here are the same five points rewritten in a simple, human-friendly way:
We create a custom Docker network called mynetwork so our containers can talk to each other easily.
When both containers join this network, they can connect using names instead of remembering IP addresses.
This makes the setup cleaner, because Docker automatically handles the internal connection between them.
Our Python app will simply use the name my-postgres to reach the PostgreSQL container on this network.
Using a separate network also keeps everything organized and avoids conflicts with other containers running on the system.
5. Run PostgreSQL container
PowerShell (one single line using ^)
docker run -d ^
  --name my-postgres ^
  --network mynetwork ^
  -e POSTGRES_USER=user ^
  -e POSTGRES_PASSWORD=pass ^
  -e POSTGRES_DB=mydb ^
  -p 5432:5432 ^
  postgres:16
Check if running:
docker ps

6. Build Docker image for Python app
docker build -t my-python-app .
<img width="894" height="433" alt="Screenshot 2025-12-05 154336" src="https://github.com/user-attachments/assets/a0112bd8-9191-4056-9bf4-1e2822491938" />

 

7. Run the Python app container on the same network
docker run --rm --name my-python-app --network mynetwork my-python-app
This connects the Python container to PostgreSQL through the custom network.

<img width="658" height="99" alt="image" src="https://github.com/user-attachments/assets/84522bb7-1ec6-4795-bc60-e4bf469f97d3" />



8. Expected Output
You should see something like:
Connecting to PostgreSQL...
Connected to PostgreSQL.
Table 'students' created or already exists.
Inserted one row.
Data from DB:
(1, 'Yaswanth')
Process complete.
<img width="870" height="212" alt="Screenshot 2025-12-05 140026" src="https://github.com/user-attachments/assets/3a1289c7-34d8-4129-a01a-d44a509c24b9" />
<img width="836" height="101" alt="image" src="https://github.com/user-attachments/assets/c79c3b88-cb9b-4681-9fba-461a52f52562" />



 
