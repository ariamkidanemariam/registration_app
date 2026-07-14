from fastapi import APIRouter, HTTPException

from schemas.teacher import Teacher
from repositories.teacher import (
    add_teacher,
    get_teacher,
    get_teachers,
    update_teacher,
    delete_teacher,
)

router = APIRouter(prefix="/teachers", tags=["teachers"])


@router.get("")
def list_teachers():
    return get_teachers()


@router.post("", response_model=Teacher, status_code=201)
def register_teacher(teacher: Teacher):
    new_id = add_teacher(teacher.name, teacher.email, teacher.course, teacher.teacher_id)
    return get_teacher(new_id)


@router.get("/{teacher_id}", response_model=Teacher)
def teacher_detail(teacher_id: int):
    teacher = get_teacher(teacher_id)
    if not teacher:
        raise HTTPException(status_code=404, detail="Teacher not found")
    return teacher


@router.put("/{teacher_id}", response_model=Teacher)
def replace_teacher(teacher_id: int, teacher: Teacher):
    existing = get_teacher(teacher_id)
    if not existing:
        raise HTTPException(status_code=404, detail="Teacher not found")
    updated = update_teacher(teacher_id, teacher.name, teacher.email, teacher.course, teacher.teacher_id)
    return updated


@router.delete("/{teacher_id}", status_code=204)
def remove_teacher(teacher_id: int):
    deleted = delete_teacher(teacher_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Teacher not found")
    return