string = "qWe456rtY"

new_str = filter(lambda sym: sym.isalpha() and sym.islower(), string)

print(list(new_str))


# Введите строку: qWe456rtY
# ['q', 'e', 'r', 't']
