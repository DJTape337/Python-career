from config import dbpassword
import psycopg
from psycopg.errors import DeadlockDetected
from decimal import Decimal
from time import sleep


def transfer_money(sender: str, recipient: str, amount: Decimal):
    success = False
    for i in range(3):
        if i > 0:
            sleep(0.5)
        with psycopg.connect(
                host="localhost",
                port=5432,
                dbname="sql_practice",
                user="app_user",
                password=dbpassword) as conn:

            try:
                with conn.cursor() as cursor:
                    cursor.execute("""UPDATE concurrency_test
                    SET balance = balance - %s
                    WHERE owner = %s;""", (amount, sender))
                    if cursor.rowcount != 1:
                        conn.rollback()
                        break
                    cursor.execute("""UPDATE concurrency_test
                    SET balance = balance + %s
                    WHERE owner = %s""", (amount, recipient))
                    if cursor.rowcount != 1:
                        conn.rollback()
                        break
            except DeadlockDetected:
                continue
            success = True
            break
    return success


def main():
    transfer_money("Alice", "Bob", Decimal(1000))


if __name__ == "__main__":
    main()

