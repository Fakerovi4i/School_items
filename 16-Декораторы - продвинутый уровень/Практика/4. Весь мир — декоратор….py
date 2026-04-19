def decorator_with_args_for_any_decorator(enhance_decorator):
    def decorator_maker(*args, **kwargs):
        def decorator_wrapper(func):
            return enhance_decorator(func, *args, **kwargs)
        return decorator_wrapper
    return decorator_maker

@decorator_with_args_for_any_decorator
def decorated_decorator(func, *dec_args, **dec_kwargs): # отсюда уже сами!
    def wrapper(*func_args, **func_kwargs):
        print('Переданные арги и кварги:', dec_args, dec_kwargs)
        return func(*func_args, **func_kwargs)
    return wrapper



@decorated_decorator(100, 'рублей', 200, 'друзей')
def decorated_function(text: str, num: int) -> None:
    print("Привет,", text, num)

decorated_function("Юзер", 101)
# Результат:
# Переданные арги и кварги в декоратор: (100, 'рублей', 200, 'друзей') {}
# Привет, Юзер 101

# decorator_with_args_for_any_decorator
# └── принимает: decorated_decorator
#     └── возвращает: decorator_maker
#
# decorator_maker
#     └── принимает: 100, 'рублей', 200, 'друзей'
#         └── возвращает: decorator_wrapper
#
# decorator_wrapper
#     └── принимает: decorated_function
#         └── вызывает: decorated_decorator(decorated_function, 100, 'рублей', 200, 'друзей')
#             └── возвращает: wrapper
#
# wrapper
#     └── принимает: "Юзер", 101
#         └── печатает: "Переданные арги и кварги: (100, 'рублей', 200, 'друзей') {}"
#         └── вызывает: decorated_function("Юзер", 101)
#             └── печатает: "Привет, Юзер 101"
# ЦЕПОЧКА ВЫЗОВОВ
# decorator_with_args_for_any_decorator(decorated_decorator)
#
# decorator_maker(100, 'рублей', 200, 'друзей')
#
# decorator_wrapper(decorated_function)
#
# decorated_decorator(decorated_function, 100, 'рублей', 200, 'друзей')
#
# wrapper("Юзер", 101)
#
# decorated_function("Юзер", 101)