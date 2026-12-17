from config import dbpassword
import psycopg


def main():
    with psycopg.connect(
        host="localhost",
        port=5432,
        dbname="sql_practice",
        user="app_user",
        password=dbpassword) as conn:
        with conn.cursor() as cursor:
            name = "Alice"
            name2 = "Bob"
            cursor.execute("""UPDATE accounts
            SET balance = balance - 3000
            WHERE owner = %s;""", (name,))

            cursor.execute("""UPDATE accounts
            SET balance = balance + 3000
            WHERE owner = %s;""", (name2,))


if __name__ == "__main__":
    main()

