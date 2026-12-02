"""Module: deposit.py  (CM1601 Tutorial Eight - Task 2a)

Contains exactly one function, deposit(balance).
"""

print("On second december i have created a github token")

def deposit(balance):
    """Ask for a deposit amount, add it to balance and return the updated balance."""
    amount  = None

    try:
        amount = float(input("Enter deposit amount: "))
    except ValueError:
        print("Invalid amount. Please enter a number.")


    else:
        if amount <= 0:
            print("Amount must be greater than zero.")

        else:
            balance += amount
            print(f"Deposited ${amount:.2f}.")


    return balance

