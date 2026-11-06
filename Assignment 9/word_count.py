# A program that counts the number of occurences of each word in a text file and displays the results in a dictionary format.

from pathlib import Path

def main():

    # Prompts the user to enter the name of the input file
    # Program will read file and count number of word occurrences
    # and display the results in a dictionary format
    filename = input("Enter the name of the input file: ")
    text_file = Path(__file__).resolve().parent / filename

    # Tries to open the file and read its contents
    # Error message displayed if the reading file if there is a problem/not found
    try:
        words = []
        with open(text_file, 'r') as file:
            for word_line in file:
                words.extend(word_line.strip().split())

        # Filters out duplicate words
        double_words = set(words)

        # Creates a dictionary to store 
        # and count the number of occurrences of each word
        word_count = {}
        for word in double_words:
            word_count[word] = words.count(word)

        # Displays the results in a dictionary format
        print(f"{'Word':<15}{'Occurences':<10}")
        print("-" * 26)

        words_printed = set()
        for word in words:
            if word not in words_printed:
                print(f"{word:<15}{word_count[word]:<10}")
                words_printed.add(word)

    except FileNotFoundError:
        print(f"Error: The file '{text_file}' could not be found.")
    except OSError:
        print(f"Error: Problem while reading or opening the file '{text_file}'.")

# Calls the main function
if __name__ == "__main__":
    main()
