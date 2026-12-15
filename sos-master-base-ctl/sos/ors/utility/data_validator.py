from operator import truediv


class DataValidator:
    @staticmethod
    def is_null(val):
        if (val == ''):
            return True

    @staticmethod
    def is_not_null(val):
        if val == None or val == '':
            return False
        else:
            return True