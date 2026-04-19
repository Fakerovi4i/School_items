import re
import time


def validation_pass(user_pass):
    pass_pattern = re.compile(r'^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[^a-zA-Z0-9])\S{8,}$')
    if pass_pattern.match(user_pass):
        return True
    return False


if __name__ == '__main__':
    while True:
        passw = input('Введите пароль: ')
        if validation_pass(passw):
            print("Успех! Пароль создан!")
            print('Выход из программы!')
            time.sleep(2)
            break
        print('Неверно, попробуйте снова!')