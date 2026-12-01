"""Module: withdraw.py  (CM1601 Tutorial Eight - Task 2a)

Contains exactly one function, withdraw(balance).
"""
import withdrawerrors as x

def withdraw(balance):
    amount = int(input("Enter amount: "))
    try:
        amount = float(amount)
        if (amount > balance):
            raise x.InsufficientBalanceError("Balance not enough.")

        balance = balance - float(amount)
        print('withdra Done')
    except ValueError:
        print('error')
    except x.InsufficientBalanceError:
        print("You have no money to withdraw that amount.")



def withdraw(balance):
    """Ask for a withdrawal amount, subtract it if funds allow, return the balance."""
    try:
        amount = float(input("Enter withdrawal amount: "))
    except ValueError:
        print("Invalid amount. Please enter a number.")


    if amount <= 0:
        print("Amount must be greater than zero.")


    if amount > balance:
        print("Insufficient funds. Withdrawal cancelled.")


    balance -= amount
    print(f"Withdrew ${amount:.2f}.")
    return balance


