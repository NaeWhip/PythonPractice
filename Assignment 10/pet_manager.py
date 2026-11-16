import pet


def main():

    # Prompts user to enter the information of their pet   
    name = input("Enter the name of the pet: ")
    species = input("Enter the species of the pet: ")
    age = int(input("Enter the age of the pet: "))

    # Calls the method function of the class
    animal = pet.Pet(name, species, age)

    # Displays the pet information
    print("Here is the data you entered: ")
    print(f"Pet name: {animal.get_name()}")
    print(f"Animal type: {animal.get_pet()}")
    print(f"Age of pet: {animal.get_age()}")

# Calls the main function
if __name__ == "__main__":
    main()