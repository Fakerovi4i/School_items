import functools
from datetime import datetime

def createtime(cls):
    """Декоратор"""
    @functools.wraps(cls)
    def wrapper(*args, **kwargs):
        instanse = cls(*args, **kwargs)
        print('Время создания инстанса:', datetime.now())
        print('Методы класса', cls.__name__)
        for i_metod_name in dir(instanse):
            if i_metod_name.startswith('__') is False:
                attr = getattr(instanse, i_metod_name)
                if callable(attr):
                    print(i_metod_name)
        return instanse
    return wrapper

@createtime
class Dog:
    def __init__(self, name):
        self.name = name

    def sound(self):
        print('Woof')

    def game(self):
        print('Играет')

    def get_name(self):
        return self.name

dog = Dog('Дуняша')