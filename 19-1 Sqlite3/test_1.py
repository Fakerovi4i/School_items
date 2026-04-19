import sqlite3

# conn = sqlite3.connect('database.db')
# conn.close()

with sqlite3.connect('database.db') as conn:
    cursor = conn.cursor()

    # cursor.execute("DROP TABLE students")

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY,
            name TEXT,
            surname TEXT
        )
    ''')

    # cursor.execute("INSERT INTO students (name, surname) VALUES (?, ?)", ("Иван", 'Петров'))
    # cursor.execute("INSERT INTO students (name, surname) VALUES (?, ?)", ("Мария", "Иванова"))
    # conn.commit()

    cursor.execute("SELECT * FROM students;")
    print(cursor.fetchall())