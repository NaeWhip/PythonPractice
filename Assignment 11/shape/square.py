from shape import Shape

class Square(Shape):
    def __init__(self, name, side):
        self.__name = name
        self.__side = side

    def set_name(self, name):
        self.__name = name

    def set_side(self, side):
        self.__side = side

    def get_name(self, name):
        return self.__name

    def get_side(self):
        return self.__side

    def get_area(self):
        return self.__side * self.__side