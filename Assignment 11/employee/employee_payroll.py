from employee import Employee
from hourly_employee import HourlyEmployee
from salary_employee import SalaryEmployee
from commission_employee import CommissionEmployee

def main():
    # Displays directory of each base type in each department
    employee_dct = {
        "Sales": [
            HourlyEmployee("Nick Delfaco", 1001, "Sales", "Sales Associate", 25, 40),
            CommissionEmployee("Applejack Johnson", 1002, "Sales", "Sales Representative", 20000, 30000, 0.08),
            SalaryEmployee("Mario Dubois", 1003, "Sales", "Sales Manager", 77200)
        ],

        "Engineering": [
            SalaryEmployee("Anthony Jo", 1004, "Engineering", "Engineer", 98000),
            HourlyEmployee("Stephanie Johnson", 1005, "Engineering", "Technician", 30, 40)   
        ],

        "Maintenance": [
            CommissionEmployee("Dominic Togo", 1006, "Maintenance", "Maintenance Sales", 20000, 45000, 0.6923),
            HourlyEmployee("Christina Gonzalez", 1007, "Maintenance", "Maintenance Technician", 19.80, 40),
        ],

        "HR": [
            HourlyEmployee("Geoffrey Dav", 1008, "HR", "HR Specialist", 65, 40)
        ] 
    }

    for depart, employees in employee_dct.items():

        print(f'\nDepartment: {depart}')

        total_pay = 0

        for employee in employees:

            pay = employee.get_pay()

            total_pay += pay

            # Determines the type of employee
            if isinstance(employee, HourlyEmployee):
                employee_type = "Hourly Employee"

            elif isinstance(employee, SalaryEmployee):
                employee_type = "Salary Employee"

            elif isinstance(employee, CommissionEmployee):
                employee_type = "Commission Employee"


            # Displays the information of the employees
            print (f'\t{employee.get_name()} ({employee_type}): ${pay:.2f}')

            # Outputs base pay and commission breakdown
            if isinstance(employee, CommissionEmployee):
                base_pay = employee.get_base()
                commission = employee.get_commission()
                commission_percent = (commission / pay) * 100
            
                print(f'\tBase: ${base_pay:.2f} + Commission: ${commission:.2f} ({commission_percent:.1f}% of earnings)')

        print(f'Total Payroll: ${total_pay:.2f}')
if __name__ == "__main__":
    main()