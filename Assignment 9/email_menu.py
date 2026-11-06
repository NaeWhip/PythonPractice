import os
import pickle

LOOK_UP = 1
ADD = 2
CHANGE = 3
DELETE = 4
QUIT = 5

# Always read/write email.dat next to this script, regardless of the
# folder the program is run from.
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
FILENAME = os.path.join(SCRIPT_DIR, 'email.dat')


def main():
    """Load the emails, run the menu loop, and save after each change."""
  
    # Load the emails from the file (or create an empty dictionary if the file doesn't exist)
    again = 'y'
    email_load = load_emails()
    choice = 0

    # Loops choices until the user chooses to quit

    while again.lower() == 'y':
        
                while choice != QUIT:
                    choice = get_user_choice()

                    if choice == LOOK_UP:
                        look_up(email_load)
                    elif choice == ADD:
                        add(email_load)
                    elif choice == CHANGE:
                        change(email_load)
                    elif choice == DELETE:
                        delete(email_load)
                    elif choice == QUIT:
                        break
                    else:
                        print("Invalid choice. Please enter a number between 1 and 5.")

                    again = input("Do you want to perform another operation? (y/n): ")

                    if again.lower() == 'n':
                        print("Thank you for using the Email Menu program. Goodbye!")
                        break



def load_emails():
    """Load and return the saved emails dictionary (or an empty one)."""
    # Tries to open the file and read its contents
    # Error message displayed if the reading file if there is a problem/not found
    try:
        with open(FILENAME, 'rb') as file:
            emails_data = pickle.load(file)
    except (FileNotFoundError, EOFError):
        emails_data = {}

    return emails_data



def get_user_choice():
    """Display the menu and return a validated choice."""

    # Displays the menu and prompts the user to enter a choice
    print("Menu")
    print("-" * 26)
    print("1. Look up an email address")
    print("2. Add a new name and email address")
    print("3. Change an existing email address")
    print("4. Delete a name and email address")
    print("5. Quit the program")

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

def look_up(emails):
    """Print the email address for a name the user enters, if found."""
   
    # Prompts user to enter the name of the email address to look up
    # Displays email address if found, otherwise displays "Email address not found."
    email = input("Enter the name to look up: ")
    print(emails.get(email, "Email address not found."))

def add(emails):
    """Add a new name/address pair if the name isn't already present."""
    
    # Prompts user to enter the name and email address to add
    # Displays message if name already exists in the email list
    email = input("Enter the name to add: ")
    address = input("Enter the email address: ")

    if email not in emails:
        emails[email] = address
        print("Name and email address have been added.")
    else:
        print("This name already exists in the email list.")

def change(emails):
    """Update the address for an existing name."""

    # Updates the email address of an existing name in the email list
    # Displays message if name does not exist in the email list
    email = input("Enter the name to change the email address for: ")

    if email in emails:
        address = input("Enter the new email address: ")
        emails[email] = address
        print("Information updated.")
    else:
        print("This name does not exist in the email list.")

def delete(emails):
    """Remove a name/address pair."""

    # Deletes a name and email address from the email list
    # Displays message if name does not exist in the email list
    email = input("Enter the name to delete: ")

    if email in emails:
        del emails[email]
        print(f"Information deleted.")
    else:
        print(f"The email for {email} was not found in the email list.")

def save_emails(emails):
    """Pickle the emails dictionary to FILENAME."""

    # Saves the emails dictionary to a file using pickle
    pickle.dump(emails, open(FILENAME, 'wb'))

if __name__ == '__main__':
    main()
