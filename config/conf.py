import os
from dotenv import find_dotenv, load_dotenv

if find_dotenv():
    load_dotenv()
else:
    raise EnvironmentError('Не найден файл окружения')

dbpassword = os.getenv('DBPASS')
