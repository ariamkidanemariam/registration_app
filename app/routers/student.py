from fastapi import APIRouter, HTTPException

from schemas.student import Student
from repositories.student import (
    add_student,
    get_student,
    get_students,
    update_student,
    delete_student,
)

router = APIRouter(prefix="/students", tags=["students"])


@router.get("")
def list_students():
    return get_students()


@router.post("", response_model=Student, status_code=201)
def register_student(student: Student):
    new_id = add_student(student.name, student.age, student.email, student.country, student.id_number)
    return get_student(new_id)


@router.get("/{student_id}", response_model=Student)
def student_detail(student_id: int):
    student = get_student(student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student


@router.put("/{student_id}", response_model=Student)
def replace_student(student_id: int, student: Student):
    existing = get_student(student_id)
    if not existing:
        raise HTTPException(status_code=404, detail="Student not found")
    updated = update_student(student_id, student.name, student.age, student.email, student.country, student.id_number)
    return updated


@router.delete("/{student_id}", status_code=204)
def remove_student(student_id: int):
    deleted = delete_student(student_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Student not found")
    return