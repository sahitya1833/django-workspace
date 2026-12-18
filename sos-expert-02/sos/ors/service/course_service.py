from .base_service import BaseService
from ..dao.course_dao import CourseDAO


class CourseService(BaseService):
    def get_dao(self):
        return CourseDAO()

