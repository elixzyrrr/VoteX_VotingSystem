import mysql.connector
from mysql.connector import Error

def connect_to_db():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="votex"
        )

        if conn.is_connected():
            print("Connected to the database")
        return conn
    except Error as e:
        print(f"Error: {e}")
        return None

    print("Connecting to database...")
    conn = connect_to_db()
    print("Connected:", conn)