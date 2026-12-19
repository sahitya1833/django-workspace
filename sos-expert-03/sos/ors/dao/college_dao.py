from .base_dao import BaseDao
from ..models import College
from ..utility.data_validator import DataValidator


class CollegeDAO(BaseDao):
    def get_unique_key(self):
        return "name"

    def get_model(self):
        return College

    def get_label(self):
        return "college Name"

    def get_where_clause(self, query, params):
        value = params.get("name", "")

        if DataValidator.is_not_null(value):
            query = query.filter(name__istartwith=value.strip())

        return query
