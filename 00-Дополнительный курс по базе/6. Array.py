from array import array

my_in_array = array('i',  [1, 2, 3, 10])

# with open('my_array.bin', 'wb') as file:
#     my_in_array.tofile(file)

new_array = array('i')

with open('my_array.bin', 'rb') as file:
    new_array.fromfile(file, 4)
    print(new_array)