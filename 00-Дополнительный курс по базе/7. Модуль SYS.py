"""Тут работаем через терминал"""

import sys
from array import array
print(sys.argv)
if len(sys.argv) > 2:
    array_file = sys.argv[1]
else:
    array_file = input('Введите путь файла bin: ')

new_array = array('i')
with open(array_file, 'rb') as file:
    new_array.fromfile(file, 4)
    print(new_array)

#
# file, user, password = sys.argv
#
# print(user, password)

