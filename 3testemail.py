import random  # Для генерации кода подтверждения
import string # Для генерации кода подтверждения
import hashlib  # Для хеширования паролей
import os # Для работы с файловой системой
import json # Для хранения данных пользователей в формате JSON


USER_FILE = "users.txt" # Здесь мы храним данные тех ну кто зарегистрировался


def load_users():   # в данном случаи мы проверяем есть ли файл с пользователями и если есть то загружаем их  
    
    if not os.path.exists(USER_FILE):  # если на человеческий то это говорить если не существует файл с пользователями то возвращаем пустой словарь
        return {}
    with open(USER_FILE, "r") as f: # открываем файл с пользователями в режиме чтения
        try:
            data = json.load(f) # загружаем данные из файла в формате JSON( словарь)
            return data # возвращаем загруженные данные
        except json.JSONDecodeError:   # если файл пустой или поврежденный, возвращаем пустой словарь
            return {}


def save_users(users):  # сохраняем пользователей в файл
    with open(USER_FILE, "w") as f: # открываем файл с пользователями в режиме записи
        json.dump(users, f, indent=4)


users_database = load_users() # ПЕРЕМЕННАЯ КОТОРАЯ ХРАНИТ ВСЕХ ПОЛЬЗОВАТЕЛЕЙ КОТОРЫЕ ЗАГРУЖЕНЫ ИЗ ФАЙЛА

def generate_confirmation_code(): # генерируем код подтверждения из 6 цифр
    
    return ''.join(random.choices(string.digits, k=6)) # выбираем случайные 6 цифр из набора цифр


def hash_password(password): #Здесь мне помогли ( здесь используеться библиотека hashlib для хеширования паролей))
    
    return hashlib.sha256(password.encode()).hexdigest() # возвращаем хешированную версию пароля используя алгоритм sha256


def send_confirmation_email(receiver_email, confirmation_code): #  в данном блоке мы имитируем отправку соощения конечно можно  было и усложнить себе задачу и чтобы напрямую отравлять почту но там были проблемы )
    
    print("\n=== Письмо подтверждения ===")
    print(f"Кому: {receiver_email}")
    print(f"Тема: Подтверждение регистрации")
    print(f"Ваш код подтверждения: {confirmation_code}")
    print("============================\n")
    return True


def register_user(): #  в данном блоке тут видно что регистируем пользователя ну тут и так видно что происходит
    print("\n=== Регистрация пользователя ===")
    username = input("Введите имя пользователя: ")
    email = input("Введите email: ")
    password = input("Введите пароль: ")

    if email in users_database:  # если уж на человеческий то если email находиться в users то выводим сообщение что пользователь уже существует
        print("Пользователь с таким email уже существует.")
        return # и возвращаемся обратно

    confirmation_code = generate_confirmation_code()    # генерируем код подтверждения
    send_confirmation_email(email, confirmation_code)  # имитируем отправку письма с кодом подтверждения

    user_input_code = input("Введите код из письма: ") # здесь мы запрашиваем код у пользователя 

    if user_input_code == confirmation_code: # если введенный код похож на тот код который нам сгенерировали то регистирируем пользователя в ином случаи нам просто скажут что неверно код и придеться мучаться ))) шутка
        users_database[email] = {
            "username": username,
            "password": hash_password(password),
            "confirmed": True
        }
        save_users(users_database)
        print("Регистрация успешно завершена!")
    else:
        print("Неверный код подтверждения.")


def login_user(): # здесь происходит вход пользователя 
    print("\n=== Вход пользователя ===")
    email = input("Введите email: ")
    password = input("Введите пароль: ")

    if email not in users_database: # тут все просто если email нет в базе данных то просто говорим что пользователя такого нет и требуем чтобы он зарегестрировался путем что мы возвращаем его на регистрацию 
        print("Пользователь с таким email не найден.")
        return

    stored_hash = users_database[email]["password"]     # получаем хешированный пароль из базы данных
    if stored_hash == hash_password(password): # подходит значит все ок и выходим в ином случаи что неверный код
        print(f"Вход успешен! Привет, {users_database[email]['username']}!")
    else:
        print("Неверный пароль.")


if __name__ == "__main__": # тут у нас главный цикл программы по правда говоря это просто то что мы видим в консоли
    while True:
        print("\n1 — Зарегистрироваться")
        print("2 — Войти")
        print("3 — Выход")

        choice = input("Выберите действие: ")

        if choice == "1":
            register_user()
        elif choice == "2":
            login_user()
        elif choice == "3":
            print("Выход из системы.")
            break
        else:
            print("Неверный выбор.")
print(os.path.abspath(USER_FILE)) # выводим полный путь к файлу с пользователями и потом он поевляеться на компьютере с теми данными которые мы ввели ( Это конечно же не безопастно так как это похоже на фишинг)
