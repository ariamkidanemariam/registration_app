from fastapi import FastAPI
from pydantic import BaseModel
import database

class Student(BaseModel):
    name: str
    age: int
    email: str
    country: str
    id_number: int

class Teacher(BaseModel):
    name: str
    email: str
    course: str
    teacher_id: int

class Course(BaseModel):
    name: str
    teacher_name: str
    course_id: str



app = FastAPI()

database.create_table()

@app.get("/")
def home():
    return {"message":"Welcome to my API server"}


@app.get("/students")
def list_students():
    return database.get_students()

@app.post("/students")
def register_student(student:Student):
    database.add_student(student.name, student.age, student.email, student.country, student.id_number)
    return{"message": "Student registered successfully", "student": student}

@app.get("/students/{id}")
def student_detail(id:int):
    student = database.get_student(id)
    return student

@app.put("/students/{id}")
def replace_student(student:Student,id:int):
    updated = database.update_student(id,student.name,student.age,student.email,student.country,student.id_number)
    return{"message": "Student record updated successfully", "student": updated}

@app.delete("/students/{id}")
def remove_student(id:int):
    database.delete_student(id)
    return {"message":"Student record deleted successfully"}

#TEACHERS API
@app.get("/teachers")
def list_teachers():
    return database.get_teachers()

@app.post("/teachers")
def register_teacher(teacher:Teacher):
    database.add_teacher(teacher.name, teacher.email, teacher.course, teacher.teacher_id)
    return{"message": "Teacher registered successfully", "teacher": teacher}

@app.get("/teachers/{id}")
def teacher_detail(id:int):
    eacher = database.get_teacher(id)
    return teacher

@app.put("/teachers/{id}")
def replace_teacher(teacher:Teacher,id:int):
    updated = database.update_teacher(id, teacher.name, teacher.email, teacher.course, teacher.teacher_id)
    return{"message": "Teacher record updated successfully", "teacher": updated}

@app.delete("/teachers/{id}")
def remove_teacher(id:int):
    database.delete_teacher(id)
    return {"message":"Teacher record deleted successfully"}

#COURSES API
@app.get("/courses")
def list_courses():
    return database.get_courses()

@app.post("/courses")
def register_courses(course:Course):
    database.add_course(course.name, course.teacher_name, course.course_id)
    return{"message": "Course registered successfully", "course": course}

@app.get("/courses/{id}")
def course_detail(id:int):
    course = database.get_course(id)
    return course

@app.put("/courses/{id}")
def replace_course(course:Course,id:int):
    updated = database.update_course(id, course.name, course.teacher_name, course.course_id)
    return{"message": "Course record updated successfully", "course": updated}

@app.delete("/courses/{id}")
def remove_course(id:int):
    database.delete_course(id)
    return {"message":"Course record deleted successfully"}