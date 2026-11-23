import math
from shape import Shape

class Circle(Shape):

    def __init__(self, name, radius):
        self.__name = name
        self.__radius = radius

    def set_name(self, name):
        self.__name = name

    def set_radius(self, radius):
        self.__radius = radius

    def get_name(self):
        return self.__name

    def get_radius(self):
        return self.__radius

    def get_area(self):
        return math.pi * self.__radius ** 2

    