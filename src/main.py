from dotenv import load_dotenv
import os


# Загружаем переменные из .env
load_dotenv()

def print_author():
    author = os.getenv('AUTHOR')
    print(f"Автор проекта: {author}")

# Вызываем функцию для проверки
print_author()



