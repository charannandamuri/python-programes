# 28. Basic Class and Object
# Defines a `BankAccount` "blueprint" with methods (functions).
class BankAccount:
    # The constructor method, run when an object is created
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    # A method
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited ${amount}. New balance: ${self.balance}")
        else:
            print("Deposit amount must be positive.")

    # Another method
    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            print(f"Withdrew ${amount}. New balance: ${self.balance}")
        else:
            print("Invalid withdrawal amount or insufficient funds.")

# Create an "instance" (object) of the class
my_account = BankAccount("John Doe", 100)
my_account.deposit(50)
my_account.withdraw(75)
my_account.withdraw(100) # Fails