from .student import router as student_router
from .teacher import router as teacher_router
from .course import router as course_router

__all__ = ["student_router", "teacher_router", "course_router"]