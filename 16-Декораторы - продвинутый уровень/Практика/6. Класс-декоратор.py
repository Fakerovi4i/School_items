import functools
import time

class LoggerDecorator:
    def __init__(self, func):
        functools.update_wrapper(self, func)
        self.func = func

    def __call__(self, *args, **kwargs):
        print('Вызов функции', self.func.__name__)
        print('Аргументы:', args, kwargs)
        start = time.time()
        result = self.func(*args, **kwargs)
        duration_time = time.time() - start
        print("Результат:", result)
        print('Время выполнения:', round(duration_time, 4))
        return result


@LoggerDecorator
def complex_algorithm(arg1, arg2):
    result = 0
    for i in range(arg1):
        for j in range(arg2):
            with open('test_2.txt', 'w', encoding='utf-8') as file:
                file.write(str(i + j))
                result += i + j
    return result


result = complex_algorithm(10, 50)