from shape import Shape

class Rectangle(Shape):

    def __init__(self, name, length, width):
        self.__name = name
        self.__length = length
        self.__width = width

    def set_name(self, name):
        self.__name = name

    def set_length(self, length):
        self.__length = length

    def set_width(self, width):
        self.__width = width

    def get_name(self, name):
        return self.__name

    def get_length(self):
        return self.__length

    def get_width(self):
        return self.__width

    def get_area(self):
        return self.__length * self.__width