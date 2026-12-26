'''Day 3: Bank Account
Concepts: Methods
Problem:
Create a BankAccount class with:
Account Number
Holder Name
Balance

Methods:
Deposit
Withdraw
Display Balance'''


class BankAccount:


    def __init__(self, account_number, holder_name, balance):
        self.account_number = account_number
        self.holder_name = holder_name
        self.balance = balance


    def details(self):     # for clear information
        print("Customer details.")
        print("-"*15)
        print(f"Customer_name : {self.holder_name}")
        print(f'Customer Account_number : {self.account_number}')
        print(f'Account Balance : {self.balance}')
        print('-'*15,'\n')

    def deposit(self,deposit_amount):
        if deposit_amount > 0:
            self.balance += deposit_amount
            print(f"{deposit_amount} is deposited successfully.")
            self.display_balance()
        else:
            print("Deposit amount should be positive")

    def withdraw(self,withdraw_amount):
        if withdraw_amount < 1:
            print("Withdrawal amount must be positive.")

        elif withdraw_amount > self.balance :
            print("Insufficient balance.")

        else:
            self.balance -= withdraw_amount
            print(f"{withdraw_amount} is withdrawn successfully.")
            self.display_balance()       

    def display_balance(self):
        print(f"Available Balance: ₹{self.balance:,}")


account1 = BankAccount(987,'krishna',10000)

account1.details()
account1.deposit(1000)
account1.withdraw(1000)
account1.display_balance()


