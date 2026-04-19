
class LRUCache:
    def __init__(self, capacity=10):
        self.__capacity = capacity
        self.__data = {}
        self.__order = []


    @property
    def cache(self):
        if self.__order:
            oldest_key = self.__order[0]
            return oldest_key, self.__data[oldest_key]
        return None

    @cache.setter
    def cache(self, key_value):
        key, value = key_value
        if key in self.__order:
            self.__order.remove(key)
            self.__order.append(key)
            self.__data[key] = value
        elif len(self.__order) < self.__capacity:
            self.__order.append(key)
            self.__data[key] = value
        else:
            oldest = self.__order[0]
            self.__data.pop(oldest)
            self.__order.remove(oldest)
            self.__order.append(key)
            self.__data[key] = value



    def get(self, key):
        if not (key in self.__order):
            return None
        self.__order.remove(key)
        self.__order.append(key)
        return self.__data[key]

    def print_cache(self):
        print("\nLRUCache:")
        for key in self.__order:
            print(f"{key}: {self.__data[key]}")




# Создаём экземпляр класса LRU Cache с capacity = 3
cache = LRUCache(3)
# Добавляем элементы в кэш
cache.cache = ("key1", "value1")
cache.cache = ("key2", "value2")
cache.cache = ("key3", "value3")
# # Выводим текущий кэш
cache.print_cache()  # key1 : value1, key2 : value2, key3 : value3
# Получаем значение по ключу
print(cache.get("key2"))  # value2
# Добавляем новый элемент, превышающий лимит capacity
cache.cache = ("key4", "value4")
# Выводим обновлённый кэш
cache.print_cache()  # key2 : value2, key3 : value3, key4 : value4
print(cache.cache)
cache.cache = "key5", 'Value5'
cache.print_cache()
print(cache.cache)
print(cache.get('key4'))
cache.print_cache()






# Ожидаемый
# вывод
# в
# консоли:
# LRU
# Cache:
# key1: value1
# key2: value2
# key3: value3
# value2
# LRU
# Cache:
# key3: value3
# key2: value2
# key4: value4
