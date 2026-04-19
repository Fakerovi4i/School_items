from typing import Callable
import functools

def repeat(num: int) -> Callable:
    def decor(func:Callable) -> Callable:
        @functools.wraps(func)
        def wrapped(*args, **kwargs) -> None:
            for _ in range(num):
                func(*args, **kwargs)
            return
        return wrapped
    return decor

@repeat(10)
def greeting(name: str) -> None:
    print('Привет, {name}!'.format(name=name))


greeting('Tom')

