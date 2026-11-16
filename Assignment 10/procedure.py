class Procedure:

    def __init__(self, procedure_description, procedure_date, procedure_practitioner, charge):
        self.__procedure_description = procedure_description
        self.__procedure_date = procedure_date
        self.__procedure_practitioner = procedure_practitioner
        self.__charge = charge

    def set_procedure_description(self, procedure_description):
        self.__procedure_description = procedure_description

    def set_procedure_date(self, procedure_date):
        self.__procedure_date = procedure_date

    def set_procedure_practitioner(self, procedure_practitioner):
        self.__procedure_practitioner = procedure_practitioner

    def set_charge(self, charge):
        self.__charge = charge

    def get_procedure_description(self):
        return self.__procedure_description

    def get_procedure_date(self):
        return self.__procedure_date

    def get_procedure_practitioner(self):
        return self.__procedure_practitioner

    def get_charge(self):
        return self.__charge

    def __str__(self):
        return (f"Procedure: {self.__procedure_description}\n"
                f"Date: {self.__procedure_date}\n"
                f"Practitioner: {self.__procedure_practitioner}\n"
                f"Charge: {self.__charge:.2f}")
    