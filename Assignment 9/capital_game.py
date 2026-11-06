# This program is a game that allows the user to guess the capital of a country. 
# The user will be prompted to enter the name of a country, and the program will check if the user's guess is correct. 
# If the guess is correct, the program will display a congratulatory message. 
# If the guess is incorrect, the program will display the correct answer.


import random
# Global constants
CAPITALS = {
    "Alabama": "Montgomery",
    "Alaska": "Juneau",
    "Arizona": "Phoenix",
    "Arkansas": "Little Rock",
    "California": "Sacramento",
    "Colorado": "Denver",
    "Connecticut": "Hartford",
    "Delaware": "Dover",
    "Florida": "Tallahassee",
    "Georgia": "Atlanta",
    "Hawaii": "Honolulu",
    "Idaho": "Boise",
    "Illinois": "Springfield",
    "Indiana": "Indianapolis",
    "Minnesota": "Saint Paul",
    "Mississippi": "Jackson",
    "Missouri": "Jefferson City",
    "Montana": "Helena",
    "Nebraska": "Lincoln",
    "Nevada": "Carson City",
    "New Hampshire": "Concord",
    "Wyoming": "Cheyenne",
}

QUIT = 0
PLAY = 1

# Function to display the menu and get the user's choice
def get_menu_choice():
    """
    Displays the menu and prompts the user to enter a choice.
    Returns the user's choice as an integer.
    """
    print("Welcome to the Capital Game!")
    print("1. Play the game")
    print("0. Quit")

    # Loops until there is a valid input from the user
    while True:
        try:
            choice = int(input("Enter your choice (1 to play or 0 to quit): "))
            if choice in [PLAY, QUIT]:
                return choice
            else:
                print("Invalid choice. Please enter 1 to play or 0 to quit.")
        except ValueError:
            print("Invalid input. Please enter a number.")

def main():
    # Initialization of correct and incorrect answers
    correct_ans = 0
    incorrect_ans = 0

    # Prompts the user to play the game or quit
    choice = get_menu_choice()
    if choice == PLAY:
        print("Lets play the Capital Game!")
        print("You will be prompted to enter the name of a state, and you will have to guess the capital.")

    elif choice == QUIT:
        print("Thanks for playing the Capital Game!")
        return
        
    # Loops through the CAPITALS dictionary and prompts the 
    # user to guess the capital of each state
    for state, capital in CAPITALS.items():
        # Randomly selects a state from the CAPITALS
        state = random.choice(list(CAPITALS.keys()))
        capital = CAPITALS[state]
        
        # Prompts the user to guess the capital  
        capital_guess = input(f"What is the capital of {state}? (or enter '0' to quit): ").strip()

        if capital_guess == str(QUIT):
            break
        if capital_guess.lower() == capital.lower():
            print(f"You are Correct!")
            correct_ans += 1
        else:
            print(f"You are Incorrect. The capital of {state} is {capital}.")
            incorrect_ans += 1

    # Displays the score based on responses
    print("Thanks for playing the Capital Game!")
    print(f"You had {correct_ans} correct responses and {incorrect_ans} incorrect responses.")

# Calls the main function  
if __name__ == "__main__":
    main()