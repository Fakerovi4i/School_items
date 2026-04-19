

def counter(func):
    count = 0
    def wrapper(*args, **kwargs):
        nonlocal count
        count += 1
        print(f"Вызываем функцию {count}-й раз.")
        result = func(*args, **kwargs)
        return result
    return wrapper


@counter
def test():
    print('Привет!!')


@counter
def test_2():
    print("Пока!")

test()
test()
test_2()

for i in dir(test):
    print(i)

