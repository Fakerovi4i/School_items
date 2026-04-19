from typing import Callable, Any
import functools
import time

def delay(_func=None, *, sec=2) -> Callable:
    def delay_dekor(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapped(*args, **kwargs) -> Any:
            print('Ожидание сек...:', sec)
            time.sleep(sec)
            result = func(*args, **kwargs)
            return result
        return wrapped

    if _func is None:
        return delay_dekor
    return delay_dekor(_func)


@delay(sec=10)
def test():
    print('<Тут что-то происходит...>')

test()