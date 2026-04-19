from collections import Counter

def can_be_poly(text):
    return len(list(filter(lambda x: x % 2, Counter(text).values()))) <= 2
    # return len(list(filter(lambda x: x % 2, Counter(text).values()))) <= 2
print(can_be_poly('ababc'))

