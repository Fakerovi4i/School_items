import time
from collections.abc import Iterator
from contextlib import contextmanager

@contextmanager
def timer() -> Iterator:
    print('Вход')
    start = time.time()
    try:
        yield
    except Exception as exc:
        print(exc)
    finally:
        print("Время работы:", time.time() - start)
        print('Выход')

with timer() as t:
    result = 0
    for _ in range(100):
        result += sum(i ** 200 for i in range(10000))
    print(result)
