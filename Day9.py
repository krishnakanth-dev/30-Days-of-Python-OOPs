'''Day 9: ATM Machine

Concept: Data Hiding

Problem:Balance should be private.

Methods:
Deposit
Withdraw
Check Balance'''


class ATM:
    def __init__(self,name):
        self.name = name
        self.__balance = 1000

    
    def deposit(self,amount):
        if amount <= 0:
            print("Deposit amount must be greater than zero.")
            return
        
        self.__balance += amount
        print(f"₹{amount} is Deposited successfully")
        
    
    def withdraw(self,amount):
        if amount <= 0:
            print("Withdraw amount must be greater than zero.")
            return

        if amount > self.__balance:
            print("Insufficient Balance..")
            return
        
        self.__balance -= amount
        print(f"₹{amount} is withdrawn successfully.")


    def check_balance(self):
        print(f"Avaliable Balance is : ₹{self.__balance}")

person1 = ATM('ram')
person1.deposit(1000)
person1.withdraw(500)
person1.check_balance()