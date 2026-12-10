from config import dbpassword
import psycopg


def main():
    conn = psycopg.connect(
        host="localhost",
        port=5432,
        dbname="sql_practice",
        user="app_user",
        password=dbpassword
    )
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users;")
    print(cursor.fetchall())
    conn.close()

if __name__ == "__main__":
    main()

