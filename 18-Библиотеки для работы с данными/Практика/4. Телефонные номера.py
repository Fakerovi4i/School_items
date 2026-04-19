import re

phone_list = ['9999999999', '999999-999',
              '99999x9999', "8999123902",
              '8999012ha1', '7999000999888',
              "89991119191919191", '8900000000']

template = r'^[89]\d{9}$'

for i in range(len(phone_list)):
    if re.match(template, phone_list[i]):
        print(f"{i+1}-й номер: Все в порядке;")
    else:
        print(f"{i+1}-й номер: Не подходит;")