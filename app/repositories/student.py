from database import get_connection


def add_student(name, age, email, country, id_number):
    with get_connection() as connection:
        cursor = connection.execute(
            'INSERT INTO students (name, age, email, country, id_number) VALUES (?, ?, ?, ?, ?)',
            (name, age, email, country, id_number)
        )
        return get_student(cursor.lastrowid)


def get_students():
    with get_connection() as connection:
        rows = connection.execute('SELECT * FROM students').fetchall()
        return [dict(row) for row in rows]


def get_student(student_id):
    with get_connection() as connection:
        row = connection.execute(
            'SELECT * FROM students WHERE id = ?', (student_id,)
        ).fetchone()
        return dict(row) if row else None


def update_student(student_id, name, age, email, country, id_number):
    with get_connection() as connection:
        connection.execute(
            'UPDATE students SET name = ?, age = ?, email = ?, country = ?, id_number = ? WHERE id = ?',
            (name, age, email, country, id_number, student_id)
        )
        return get_student(student_id)

def delete_student(student_id):
    with get_connection() as connection:
        cursor = connection.execute(
            'DELETE FROM students WHERE id = ?', (student_id,)
        )
        return cursor.rowcount > 0