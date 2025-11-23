import os
import psycopg2
from tabulate import tabulate


DB_HOST = os.getenv("DB_HOST")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_PORT = os.getenv("DB_PORT")


if not all([DB_HOST, DB_NAME, DB_USER, DB_PASSWORD, DB_PORT]):
    print("Error: Missing one or more environment variables.")
    exit(1)


DB_PORT = int(DB_PORT)

conn = None
cur = None

try:
   
    conn = psycopg2.connect(
        host=DB_HOST,
        port=DB_PORT,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD
    )
    cur = conn.cursor()

  
    create_table_query = """
    CREATE TABLE IF NOT EXISTS employees (
        id SERIAL PRIMARY KEY,
        name TEXT NOT NULL,
        department TEXT NOT NULL
    );
    """
    cur.execute(create_table_query)
    conn.commit()

    
    name = input("Name: ")
    department = input("Department: ")

    insert_query = 'INSERT INTO employees (name, department) VALUES (%s, %s)'
    cur.execute(insert_query, (name, department))
    conn.commit()

    
    cur.execute('SELECT * FROM employees')
    rows = cur.fetchall()

    print("\nEmployee added successfully!\n")
    headers = ["ID", "Name", "Department"]
    print(tabulate(rows, headers=headers, tablefmt="grid"))

except Exception as error:
    print("Error:", error)

finally:
    if cur is not None:
        cur.close()
    if conn is not None:
        conn.close()