from .base_service import BaseService
from ..dao.marksheet_dao import MarksheetDAO


class MarksheetService(BaseService):

    def get_dao(self):
        return MarksheetDAO()

