from collections import Counter

def count_unique_characters(text):
    text = text.lower().replace(' ', "")
    counter_sym_dict = Counter(text)
    res = list(filter(lambda i: i==1, counter_sym_dict.values()))
    print(counter_sym_dict)
    if res:
        return len(res)
    return None

if __name__ == "__main__":
    message = "Today is a beautiful day! The sun is shining and the birds are singing."
    unique_count = count_unique_characters(message)
    print("Количество уникальных символов в строке:", unique_count)


