class Field:
    __value = None
    def __init__(self):
        self.__value = None

    def get_value(self):
        """Return the current value of the field"""
        return self.__value

    def set_value(self, value):
        """Set the field to a new value"""
        self.__value = value

