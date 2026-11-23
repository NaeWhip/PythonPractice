from employee import Employee

class HourlyEmployee(Employee):

    def __init__(self, name, id_numb, depart, title, hour_rate, hour_worked):
        super().__init__(name, id_numb, depart, title)
        self.__hour_rate = hour_rate
        self.__hour_worked = hour_worked

    def get_pay(self):
        return self.__hour_rate * self.__hour_worked