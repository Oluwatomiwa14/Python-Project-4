def display_menu():
    """Displays the menu options to the user."""
    print("Please select an option:")
    print("1. Software Development")
    print("2. Computing Skills")
    print("3. tech Stack")
    print("4. User Experience")
    print("5. Log out")

def get_user_choice():
    """
    Prompts the user for a choice and fully validates the input.
    Returns the valid choice as an integer.
    """
    while True:
        display_menu()
        user_input = input("Enter your choice (1-5): ")

        try:
            choice = int(user_input)
            # Check if the integer is within the valid range
            if 1 <= choice <= 5:
                print(f"You selected option {choice}.")
                return choice  # Exit the loop and return the valid choice
            else:
                print("Error: Your choice must be between 1 and 5. Please try again.")
        except ValueError:
            # Handle cases where the input is not a valid integer
            print("Error: Invalid input. Please enter a number between 1 and 5.")

# Main program execution
if __name__ == "__main__":
    user_selection = get_user_choice()
    print(f"Program finished. User chose option {user_selection}.")

