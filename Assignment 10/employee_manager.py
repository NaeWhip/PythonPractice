from employee import Employee
import pickle

# Global Constants
LOOK_UP = 1
ADD = 2
CHANGE = 3
DELETE = 4
QUIT = 5

# File of the employee.py program
FILENAME = 'employee.dat'

def main():
    # Calls the file of the program and loads it to start
    myemployee = load_employees()

    # Loops choices until the user chooses to quit
    choice = 0
    while choice != QUIT:
        choice = get_menu_choice()

        if choice == LOOK_UP:
            look_up(myemployee)
        elif choice == ADD:
            add(myemployee)
        elif choice == CHANGE:
            change(myemployee)
        elif choice == DELETE:
            delete(myemployee)

    save_employee(myemployee)


def load_employees():

    # Tries, opens, and reads the contents of the file
    # Error message is displayed if there's a problem/not found
    try:
        with open(FILENAME, 'rb') as input_file:
            employee_dct = pickle.load(input_file)

    except FileNotFoundError:
        employee_dct = {}

    return employee_dct

def get_menu_choice():

    # Displays the menu choices and prompts user to enter their choice
    print()
    print("Menu")
    print('-' * 26)
    print("1. Look up an employee")
    print("2. Add a new employee")
    print("3. Change an existing employee")
    print("4. Delete an employee")
    print("Quit the program")

    while True:
        try:
            choice = int(input("Enter your choice: "))
            if choice < LOOK_UP or choice > QUIT:
                print("Invalid choice. Please enter a number between 1 and 5.")
                choice = int(input("Enter a valid choice: "))
            else:
                return choice
                
        except ValueError:
            print("Invalid input. Please enter a number between 1 and 5.")

def look_up(myemployee):

    # Prompts user to enter the employee ID number
    # Displays if ID number is found, otherwise displays that it's not found
    id_num = input("Enter an employee ID number: ")
    print(myemployee.get(id_num, "That specified ID number was not found."))

def add(myemployee):

    # Prompts user to add a new employee into the database
    # Displays message if ID already exists in the employee database
    name = input("Enter employee name: ")
    id_num = input("Enter employee ID number: ")
    department = input("Enter employee department: ")
    title = input("Enter employee title: ")

    if id_num not in myemployee:
        employee = Employee(name, id_num, department, title)
        myemployee[id_num] = employee
        print("The new employee has been added.")
    else:
        print("This employee already exists in the employee database.")


def change(myemployee):

    # Updates the employee ID with information of new changes
    # Displays message if ID is not found in the employee database
    id_num = input("Enter an employee ID number: ")

    if id_num in myemployee:
        name = input("Enter the new employee name: ")
        department = input("Enter the new department: ")
        title = input("Enter the new title: ")

        myemployee[id_num].set_name(name)
        myemployee[id_num].set_department(department)
        myemployee[id_num].set_title(title)

        print("Employee information updated.")
    else:
        print("The employee ID number is not found.")


def delete(myemployee):

    # Deletes the ID number from the employee database
    # Displays message if ID number does not exist
    id_num = input("Enter an employee ID number: ")

    if id_num in myemployee:
        del myemployee[id_num]
        print("Employee information deleted.")
    else:
        print("That employee ID number is not found.")


def save_employee(myemployee):
    
    # Saves the employee information to a file using pickle
    with open(FILENAME, 'wb') as output_file:
        pickle.dump(myemployee, output_file)

if __name__ == '__main__':
    main()

