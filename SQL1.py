import sqlite3

#connect to database(creates if doesnt work)
conn = sqlite3.connect('students.db')

cursor = conn.cursor()
cursor.execute('''
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY,
    name TEXT,
    age INTEGER,grade TEXT
 )
''')
cursor.execute("INSERT INTO students(name , age , grade) VALUES (?,?,?)",('Alice',14,'9th'))
conn.commit()

cursor.execute('SELECT * FROM students')
rows = cursor.fetchcall()