"""CM1601 - Programming Fundamentals
Tutorial Eight - Task 2b

main.py - module decomposition version (Task 2 only).

Imports every function from its own module using
`from filename import functionname` and contains the main program loop that
repeatedly displays the menu, accepts the user's choice and calls the
appropriate function until the user exits.
"""

from deposit import deposit
from display_balance import display_balance
from display_menu import display_menu
from withdraw import withdraw

print("=============WELCOME TO HNB==================")
def main():
    """Show the menu repeatedly and call the matching function until Exit."""
    balance = 0.0

    while True:
        display_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            balance = deposit(balance)
        elif choice == "2":
            balance = withdraw(balance)
        elif choice == "3":
            display_balance(balance)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1-4.")


if __name__ == "__main__":
    main()