import functools
from typing import Any

def loging(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("Название метода:",  func.__name__)
        print("Аргументы args:", [int(i) for i in args[1:]])
        print('Аргументы kwargs:', kwargs)
        print("Документация:", func.__doc__)
        return func(*args, **kwargs)
    return wrapper

def loging_decorator(cls):
    for i_metod_name in dir(cls):
        if i_metod_name.startswith('__') is False:
            cur_metod = getattr(cls, i_metod_name)
            setattr(cls, i_metod_name, loging(cur_metod))
    return cls

@loging_decorator
class MyClass:
    """"Класс тест"""
    def up(self, arg: Any, n) -> None:
        """
        Тест метод!
        :param arg: Any
        :param n: Any
        :return: None
        """
        print('UpUpUp', arg)

    def down(self):
        print("DownDownDown")

m = MyClass()

m.up(10, n=20)