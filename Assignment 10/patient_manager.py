from patient import Patient
from procedure import Procedure


def create_patient():
    """Prompt for name, address, and phone, and return a new Patient."""

    name = input("First Name: ")
    mid_name = input("Middle Name: ")
    last_name = input("Last Name: ")
    pat_address = input("Address: ")
    pat_city = input("City: ")
    pat_state = input("State: ")
    pat_zip_code = int(input("ZIP: "))
    pat_phone_number = (input("Phone: "))
    emer_contact = input("Emergency Contact: ")
    emer_number = (input("Emergency Phone: "))

    return Patient(name, mid_name, last_name, pat_address,
                   pat_city, pat_state, pat_phone_number, 
                   pat_zip_code, emer_contact, emer_number)




def create_procedure():
    # Prompts for procedure details and returns a new procedure
    procedure_description = input("Procedure: ")
    procedure_date = input("Date: ")
    procedure_practitioner = input("Practitioner: ")

    # Loop that keeps occuring until the user enters
    # a number greater than 0
    while True:
        try:
            charge = float(input("Procedure charge: "))

            if charge > 0:
                break

            else: 
                print("Charge needs to be greater than 0.")
            

        except ValueError:
            print("Invalid input. Please enter a valid number.")

    procedure = Procedure(procedure_description, procedure_date, procedure_practitioner, charge)
    return procedure

def main():
    patient = create_patient()

    procedures = []
    print("\nAdd one or more procedures (enter 'n' to stop).")

   # Loop that allows a user to add 0 to multiple procedures
   # for the patient
    while True:
        choice = input("Would you like to add another procedure? (y/n) ")

        if choice.lower() == "n":
            break

        procedure = create_procedure()
        procedures.append(procedure)

    print("\nPatient and Procedure Information:")

    print(patient)

    # Adds the cost of all procedures and displays the cost
    total_cost = 0

    for procedure in procedures:
        print(procedure)
        total_cost += procedure.get_charge()

    print(f"\nHere is your total charge: ${total_cost:.2f}")

if __name__ == "__main__":
    main()