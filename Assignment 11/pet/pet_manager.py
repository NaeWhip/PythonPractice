from dog import Dog
from cat import Cat
from bird import Bird
import pickle

# Global Constants
ADD_DOG = 1
ADD_CAT = 2
ADD_BIRD = 3
SHOW_ALL = 4
QUIT = 5

FILENAME = 'pet.dat'

def main(): 
    # Calls the file of the program and loads it to start 
    mypets = load_pets()

    choice = 0

    # Loops the choices until user quits
    while choice != QUIT:
        choice = get_menu_choice()

        if choice == ADD_DOG:
            add_dog(mypets)

        elif choice == ADD_CAT:
            add_cat(mypets)

        elif choice == ADD_BIRD:
            add_bird(mypets)

        elif choice == SHOW_ALL:
            show(mypets)

        elif choice == QUIT:
            print("Goodbye!")

    save_pets(mypets)

def load_pets():
    # Tries, opens, and reads the contents of the file
    # Empty list of there is nothing to display
    try:
        with open(FILENAME, 'rb') as input_file:
            mypets = pickle.load(input_file)

    except FileNotFoundError:
        mypets = []

    return mypets

def get_menu_choice():
    # Displays menu choices and prompts the user to enter their choice
    print()
    print("Pet Menu")
    print("1. Add Dog")
    print("2. Add Cat")
    print("3. Add Bird")
    print("4. Show All Pets")
    print("5. Exit")

    while True:

        try:
             choice = int(input("Enter your choice: "))
             if choice < ADD_DOG or choice > QUIT:
                 print("Invalid choice. Please enter a number between 1 and 5.")
                 choice = int(input("Enter a valid choice: "))
             else:
                 return choice

        except ValueError:
            print("Invalid input. Please enter a number between 1 and 5.")


# Prompts users to add a new pet name and saves it to directory
def add_dog(mypets):

    name = input("Enter the name of your dog: ")
    my_Dog = Dog(name)
    mypets.append(my_Dog)
    print(f'{name} the Dog has been added.')


def add_cat(mypets):

    name = input("Enter the name of your Cat: ")
    my_Cat = Cat(name)
    mypets.append(my_Cat)
    print(f'{name} the Cat has been added.')   

        
def add_bird(mypets):
         
    name = input("Enter the name of your Bird: ")
    my_Bird = Bird(name)
    mypets.append(my_Bird)
    print(f'{name} the Bird has been added.')

# Displays all pets that were added to directory
def show(mypets):

    if len(mypets) == 0:

        print("There is no pets to display.")

    else:
        print("\nYour Pets:")

        for pet in mypets:
            print(f'{pet.get_name()} the {pet.get_species()} says {pet.make_sound()}')


def save_pets(mypets):
    # Saves the pets information to a file using pickle
    with open(FILENAME, 'wb') as output_file:
        pickle.dump(mypets, output_file)


if __name__ == "__main__":
    main()

        

        
                        

