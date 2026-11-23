from employee import Employee

class CommissionEmployee(Employee):

    def __init__(self, name, id_numb, depart, title, base, sales, commission):
        super().__init__(name, id_numb, depart, title)
        self.__base = base
        self.__sales = sales
        self.__commission = commission

    def get_pay(self):
        return self.__base + (self.__sales * self.__commission)

    def get_base(self):
        return self.__base

    def get_commission(self):
        return self.__sales * self.__commission