
class Employee:

    def __init__(self, name, id_numb, depart, title):
        self.__name = name
        self.__id_numb = id_numb
        self.__depart = depart
        self.__title = title

    def set_name(self, name):
        self.__name = name

    def set_id_numb(self, id_numb):
        self.__id_numb = id_numb

    def set_depart(self, depart):
        self.__depart = depart

    def set_title(self, title):
        self.__title = title

    def get_name(self):
        return self.__name

    def get_id_num(self):
        return self.__id_numb

    def get_depart(self):
        return self.__depart

    def get_title(self):
        return self.__title