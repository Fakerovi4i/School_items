from peewee import SqliteDatabase, Model, CharField, IntegerField

db = SqliteDatabase("my_database.db")

class User(Model):
    # имя пользователя, CharField -- строка
    name = CharField()
    # возраст пользователя, IntegerField -- целое число
    age = IntegerField()

    # во внутреннем классе Meta указываем нашу базу данных
    class Meta:
        database = db

# создаём таблицу users в базе данных
db.create_tables([User])

# Добавим пользователей в базу данных:
user1 = User(name="Дима", age=25)
# user1.save()
user2 = User(name="Костя", age=30)
# user2.save()

# Выведем пользователей:
users = User.select() # получаем список пользователей
for user in users:
    print(user.name, user.age)
# Дима 25
# Костя 30
# Удалить модель можно с помощью метода .delete_instance:
user2.delete_instance()
user1.delete_instance()


