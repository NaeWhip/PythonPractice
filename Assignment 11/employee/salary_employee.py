from employee import Employee

class SalaryEmployee(Employee):

    def __init__(self, name, id_numb, depart, title, salary):
        super().__init__(name, id_numb, depart, title)
        self.__salary = salary

    def get_pay(self):
        return self.__salary