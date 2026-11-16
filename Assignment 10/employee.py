class Employee:

    def __init__(self, name, id_num, 
                 department, title):
        self.__name = name
        self.__id_num = id_num
        self.__department = department
        self.__title = title

    def set_name(self, name):
        self.__name = name

    def set_id_num(self, id_num):
        self.__id_num = id_num

    def set_department(self, department):
        self.__department = department

    def set_title(self, title):
        self.__title = title

    def get_name(self):
        return self.__name

    def get_id_num(self):
        return self.__id_num

    def get_department(self):
        return self.__department

    def get_title(self):
        return self.__title

    def __str__(self):
        return (f"Name: {self.__name}\n"
                f"ID number: {self.__id_num}\n"
                f"Department: {self.__department}\n"
                f"Title: {self.__title}")
    
