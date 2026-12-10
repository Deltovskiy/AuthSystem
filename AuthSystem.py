# Регистрация
name = input("Придумайте логин: ")
password = input("Придумайте пароль: ")
# Авторизация
login = input("Введите логин: ")
if login == name:
    newPassword = input("Введите пароль: ")
    if newPassword == password:
        print("Авторизовано")
    else:
        while newPassword != password:
            newPassword = input("Введите пароль: ")
            if newPassword == password:
                print("Авторизовано")
else:
    while login != name:
        login = input("Введите логин: ")
        if login == name:
            newPassword = input("Введите пароль: ")
    if newPassword == password:
        print("Авторизовано")
    else:
        while newPassword != password:
            newPassword = input("Введите пароль: ")
            if newPassword == password:
                print("Авторизовано")