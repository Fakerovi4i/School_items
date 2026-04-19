import os

if not os.path.exists('file'):
    os.mkdir('file')

first_path = os.path.join('file', 'first.txt')
second_path = os.path.join('file', 'second.txt')

for path in (first_path, second_path):
    with open(path, 'w') as file:
        file.write(f'first_str\nsecond_str\nthird_str\n{os.path.abspath(path)}')


with open(first_path, 'r') as file:
    print(file.read())

with open(second_path, 'r') as file:
    for i_line in file:
        print(i_line.strip())

for i_path in first_path, second_path:
    if os.path.exists(i_path):
        os.remove(i_path)

if os.path.exists('file'):
    os.rmdir('file')

