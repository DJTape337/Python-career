from config import dbpassword
import psycopg
from psycopg.errors import DeadlockDetected


def transfer_money(sender: str, recipient: str, amount: float):
    with psycopg.connect(
            host="localhost",
            port=5432,
            dbname="sql_practice",
            user="app_user",
            password=dbpassword) as conn:
        with conn.cursor() as cursor:
            sucess = False
            for _ in range(3):
                try:
                    cursor.execute("""UPDATE accounts
                    SET balance = balance - %s
                    WHERE owner = %s
                    RETURNING *;""", (amount, sender))
                    if cursor.rowcount != 1:
                        cursor.rollback()
                        break
                    cursor.execute("""UPDATE accounts
                    SET balance = balance + %s
                    WHERE owner = %s
                    RETURNING *;""", (amount, recipient))
                    if cursor.rowcount != 1:
                        cursor.rollback()
                        break
                    sucess = True
                    break
                except DeadlockDetected:
                    continue
            return sucess


def main():
    transfer_money("Alice", "Bob", 1000)


if __name__ == "__main__":
    main()

