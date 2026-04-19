from typing import List
from functools import reduce

floats: List[float] = [12.3554, 4.02, 5.777, 2.12, 3.13, 4.44, 11.0001]
names: List[str] = ["Vanes", "Alen", "Jana", "William", "Richards", "Joy"]
numbers: List[int] = [22, 33, 10, 6894, 11, 2, 1]

new_float = list(map(lambda i: round(i ** 3, 3), floats))
print(new_float)

new_names = list(filter(lambda i: len(i) >= 5, names))
print(new_names)

new_numbers = reduce(lambda i, j: i*j, numbers)
print(new_numbers)