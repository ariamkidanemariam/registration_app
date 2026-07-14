from database import get_connection


def add_course(name, teacher_name, course_id):
    with get_connection() as connection:
        cursor = connection.execute(
            'INSERT INTO courses (name, teacher_name, course_id) VALUES (?, ?, ?)',
            (name, teacher_name, course_id)
        )
        return get_course(cursor.lastrowid)


def get_courses():
    with get_connection() as connection:
        rows = connection.execute('SELECT * FROM courses').fetchall()
        return [dict(row) for row in rows]


def get_course(course_id):
    with get_connection() as connection:
        row = connection.execute(
            'SELECT * FROM courses WHERE id = ?', (course_id,)
        ).fetchone()
        return dict(row) if row else None


def update_course(course_id, name, teacher_name, course_code):
    with get_connection() as connection:
        connection.execute(
            'UPDATE courses SET name = ?, teacher_name = ?, course_id = ? WHERE id = ?',
            (name, teacher_name, course_code, course_id)
        )
        return get_course(course_id)


def delete_course(course_id):
    with get_connection() as connection:
        cursor = connection.execute(
            'DELETE FROM courses WHERE id = ?', (course_id,)
        )
        return cursor.rowcount > 0
    
    
    
    
        


