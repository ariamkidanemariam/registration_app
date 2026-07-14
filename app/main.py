from fastapi import FastAPI

from .routers import student_router, teacher_router, course_router
from .models import create_table

app = FastAPI()

create_table()

app.include_router(student_router)
app.include_router(teacher_router)
app.include_router(course_router)

