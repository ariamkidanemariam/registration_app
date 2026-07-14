from database import get_connection


def add_teacher(name, email, course, teacher_id):
    with get_connection() as connection:
        cursor = connection.execute(
            'INSERT INTO teachers (name, email, course, teacher_id) VALUES (?, ?, ?, ?)',
            (name, email, course, teacher_id)
        )
        
        return get_teacher_by_db_id(cursor.lastrowid)


def get_teachers():
    with get_connection() as connection:
        rows = connection.execute('SELECT * FROM teachers').fetchall()
        return [dict(row) for row in rows]


def get_teacher_by_db_id(db_id):
    with get_connection() as connection:
        row = connection.execute(
            'SELECT * FROM teachers WHERE id = ?', (db_id,)
        ).fetchone()
        return dict(row) if row else None


def get_teacher_by_teacher_id(teacher_id):
    with get_connection() as connection:
        row = connection.execute(
            'SELECT * FROM teachers WHERE teacher_id = ?', (teacher_id,)
        ).fetchone()
        return dict(row) if row else None


def update_teacher(teacher_id, name, email, course):
    with get_connection() as connection:
        connection.execute(
            'UPDATE teachers SET name = ?, email = ?, course = ? WHERE teacher_id = ?',
            (name, email, course, teacher_id)
        )
        return get_teacher_by_teacher_id(teacher_id)


def delete_teacher(teacher_id):
    with get_connection() as connection:
        cursor = connection.execute(
            'DELETE FROM teachers WHERE teacher_id = ?', (teacher_id,)
        )
        return cursor.rowcount > 0