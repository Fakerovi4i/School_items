import sqlite3

DB_NAME = 'db_sqlite.db'

#Чтение
with sqlite3.connect(DB_NAME) as connection_sqlite:
    sql_request = "SELECT * FROM courses WHERE id>=2"
    sql_cursor = connection_sqlite.execute(sql_request)
    for record in sql_cursor:
        print(record)
    # records = sql_cursor.fetchall()
    # print(records)




# # Записи
# courses_list = [
#     [0, 'C++', 20, 30],
#     [0, 'Java', 40, 10],
#     [0, 'SQLite', 10, 11]
# ]
#
# with sqlite3.connect(DB_NAME) as connection_sqlite:
#     sql_request = "INSERT INTO courses VALUES(?, ?, ?, ?)"
#     for index, data in courses_list:
#         connection_sqlite.execute(sql_request, data)
#     connection_sqlite.commit()


# create_table
# with sqlite3.connect(DB_NAME) as connection_sqlite:
#     sql_request = """CREATE TABLE IF NOT EXISTS courses (
#         id integer PRIMARY KEY,
#         title text NOT NULL,
#         students_qty integer,
#         reviews_qty integer
#     );"""
#     connection_sqlite.execute(sql_request)

