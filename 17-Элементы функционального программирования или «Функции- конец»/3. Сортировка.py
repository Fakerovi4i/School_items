class Person:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age

    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self, age):
        self.__age = age

    def get_name(self):
        return self.__name

list_pers = [Person('Ваня', 30), Person("Женя", 40), Person("Инокентий", 19)]

sort_list = sorted(list_pers, key=lambda person: person.age)

for i_pers in sort_list:
    print(i_pers.get_name(), i_pers.age)
