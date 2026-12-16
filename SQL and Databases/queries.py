from config import dbpassword
import psycopg


def main():
    with psycopg.connect(
        host="localhost",
        port=5432,
        dbname="sql_practice",
        user="app_user",
        password=dbpassword
    ) as conn:
        with conn.cursor() as cursor:
            min_age = 15
            cursor.execute("""SELECT * FROM users
            WHERE age > %s;""", (min_age,))
            print(cursor.fetchall())


if __name__ == "__main__":
    main()

