import os
from collections.abc import Iterator
from contextlib import contextmanager
@contextmanager
def in_dir(path) -> Iterator:
    orig_dir = os.getcwd()
    print('Запомнили текущий путь:', orig_dir)
    try:
        os.chdir(path)
        print('Перешли в:', path)
        print("Текущий путь:", os.getcwd())
        print('Выводим yield (То есть делаем основной код.)')
        yield
    except Exception as exc:
        print(f"{exc.__class__.__name__}: {exc}")
    finally:
        print('Обязательно возвращаемся в изначальную дирректироию')
        os.chdir(orig_dir)
        print(os.getcwd())


with in_dir('C:\\'):
    print(os.listdir())
