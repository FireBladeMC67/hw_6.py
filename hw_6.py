import sqlite3

class Database:
    def __init__(self, db_name="school.db"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                age INTEGER,
                grade TEXT
            )
        ''')
        self.conn.commit()

    def close(self):
        self.conn.close()

class Student(Database):
    def __init__(self, name=None, age=None, grade=None):
        super().__init__()
        self.name = name
        self.age = age
        self.grade = grade

    # CREATE
    def save(self):
        self.cursor.execute(
            "INSERT INTO students (name, age, grade) VALUES (?, ?, ?)",
            (self.name, self.age, self.grade)
        )
        self.conn.commit()
        print(f"✅ Добавлен студент: {self.name}")
        self.close()

    # READ 
    @classmethod
    def all(cls):
        db = cls()
        db.cursor.execute("SELECT * FROM students")
        result = db.cursor.fetchall()
        db.close()
        return result

    # READ 
    @classmethod
    def find_by_name(cls, name):
        db = cls()
        db.cursor.execute("SELECT * FROM students WHERE name = ?", (name,))
        result = db.cursor.fetchall()
        db.close()
        return result

    # UPDATE
    @classmethod
    def update_grade(cls, student_id, new_grade):
        db = cls()
        db.cursor.execute(
            "UPDATE students SET grade = ? WHERE id = ?",
            (new_grade, student_id)
        )
        db.conn.commit()
        db.close()
        print(f"✏️ Обновлён класс у студента ID {student_id}")

    # DELETE
    @classmethod
    def delete(cls, student_id):
        db = cls()
        db.cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))
        db.conn.commit()
        db.close()
        print(f"🗑️ Студент ID {student_id} удалён")

    #ADDITIONAL
    @classmethod
    def older_than(cls, age):
        db = cls()
        db.cursor.execute("SELECT * FROM students WHERE age > ?", (age,))
        result = db.cursor.fetchall()
        db.close()
        return result

    @classmethod
    def count(cls):
        db = cls()
        db.cursor.execute("SELECT COUNT(*) FROM students")
        count = db.cursor.fetchone()[0]
        db.close()
        return count

    @classmethod
    def update_name(cls, student_id, new_name):
        db = cls()
        db.cursor.execute(
            "UPDATE students SET name = ? WHERE id = ?",
            (new_name, student_id)
        )
        db.conn.commit()
        db.close()
        print(f"✏️ Имя студента ID {student_id} обновлено на {new_name}")

if __name__ == "__main__":

    s1 = Student("Алия", 15, "9A")
    s2 = Student("Марат", 16, "10B")
    s3 = Student("Алия", 14, "8A")
    s4 = Student("Дина", 17, "11A")
    s5 = Student("Рустам", 16, "10A")

    for s in [s1, s2, s3, s4, s5]:
        s.save()

    print("\nВсе студенты:")
    print(Student.all())

    print("\nНайти студентов по имени 'Алия':")
    print(Student.find_by_name("Алия"))

    print("\nОбновим класс студента ID 2:")
    Student.update_grade(2, "11B")
    print(Student.all())

    print("\nУдалим студента ID 3:")
    Student.delete(3)
    print(Student.all())

    print("\nСтуденты старше 15 лет:")
    print(Student.older_than(15))

    print("\nКоличество студентов в базе:")
    print(Student.count())

    print("\nОбновим имя студента ID 1:")
    Student.update_name(1, "Алия К.")
    print(Student.all())
