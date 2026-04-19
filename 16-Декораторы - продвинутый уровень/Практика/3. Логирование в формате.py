from datetime import datetime
import functools
import time

def timer(cls, func, format_str):

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        format_local = format_str
        for i_sym in format_local:
            if i_sym.isalpha():
                format_local = format_local.replace(i_sym, "%" + i_sym)
        print(f"Запускаем {cls.__name__}.{func.__name__}. Дата и время запуска:"
              f"{datetime.now().strftime(format_local)}")
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f'Завершение {cls.__name__}.{func.__name__}. Время работы: {end-start}')

        return result
    return wrapper


def log_methods(format_str):
    def decorator(cls):
        for i_method_name in dir(cls):
            if i_method_name.startswith("__") is False:
                curr_method = getattr(cls, i_method_name)
                decorated_method = timer(cls, curr_method, format_str)
                setattr(cls, i_method_name, decorated_method)
        return cls
    return decorator


@log_methods("b d Y — H:M:S")
class A:
    def test_sum_1(self) -> int:
        print('test sum 1')
        number = 100
        result = 0
        for _ in range(number + 1):
            result += sum([i_num ** 2 for i_num in range(10000)])

        return result

@log_methods("b d Y - H:M:S")
class B(A):
    def test_sum_1(self):
        super().test_sum_1()
        print("Наследник test sum 1")


    def test_sum_2(self):
        print("test sum 2")
        number = 200
        result = 0
        for _ in range(number + 1):
            result += sum([i_num ** 2 for i_num in range(10000)])

        return result

my_obj = B()
my_obj.test_sum_1()
my_obj.test_sum_2()
