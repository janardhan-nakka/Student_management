import sqlite3

conn = sqlite3.connect("student.db", check_same_thread=False)
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT
)
""")

conn.commit()
cursor.execute("""
INSERT OR IGNORE INTO users(username,password)
VALUES(?,?)
""",("admin","1234"))

conn.commit()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    gender TEXT,
    course TEXT,
    phone TEXT,
    email TEXT,
    address TEXT
)
""")

conn.commit()


def add_student(name, age, gender, course, phone, email, address):
    cursor.execute("""
    INSERT INTO students(name,age,gender,course,phone,email,address)
    VALUES(?,?,?,?,?,?,?)
    """,(name,age,gender,course,phone,email,address))
    conn.commit()


def view_students():
    cursor.execute("SELECT * FROM students")
    return cursor.fetchall()


def update_student(id,name,age,gender,course,phone,email,address):
    cursor.execute("""
    UPDATE students
    SET name=?,age=?,gender=?,course=?,phone=?,email=?,address=?
    WHERE id=?
    """,(name,age,gender,course,phone,email,address,id))
    conn.commit()


def delete_student(id):
    cursor.execute("DELETE FROM students WHERE id=?",(id,))
    conn.commit()


def search_student(keyword):
    cursor.execute("""
    SELECT * FROM students
    WHERE name LIKE ?
    OR course LIKE ?
    OR email LIKE ?
    """,('%'+keyword+'%','%'+keyword+'%','%'+keyword+'%'))
    return cursor.fetchall()


def total_students():
    cursor.execute("SELECT COUNT(*) FROM students")
    return cursor.fetchone()[0]


def average_age():
    cursor.execute("SELECT AVG(age) FROM students")
    data = cursor.fetchone()[0]
    return round(data,2) if data else 0


def gender_count():
    cursor.execute("""
    SELECT gender,COUNT(*)
    FROM students
    GROUP BY gender
    """)
    return cursor.fetchall()


def course_count():
    cursor.execute("""
    SELECT course,COUNT(*)
    FROM students
    GROUP BY course
    """)
    return cursor.fetchall()
def login(username, password):

    cursor.execute("""
    SELECT * FROM users
    WHERE username=? AND password=?
    """,(username, password))

    return cursor.fetchone()