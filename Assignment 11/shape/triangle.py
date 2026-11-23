from shape import Shape

class Triangle(Shape):

    def __init__(self, name, base, height):
        self.__name = name
        self.__base = base
        self.__height = height

    def set_name(self, name):
        self.__name = name

    def set_base(self, base):
        self.__base = base

    def set_height(self, height):
        self.__height = height

    def get_name(self, name):
        return self.__name

    def get_base(self):
        return self.__base

    def get_height(self):
        return self.__height

    def get_area(self):
        return 1/2 * self.__base * self.__height