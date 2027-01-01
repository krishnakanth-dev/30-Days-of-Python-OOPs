'''Day 8: Private Variables

Concept: Encapsulation

Problem:Create a Person class with private age.

Provide:
set_age()
get_age()'''

class Person:

    def set_age(self, age):
        if age < 0:
            print("Age cannot be negative")
            return

        self.__age = age
      
    def get_age(self):
        return f"Age of person is :{self.__age}"  #in getter method always use return not print

p1 = Person()
p1.set_age(18)
print(p1.get_age())


'''
# About private variables , getter and setter

class ATM :
    def __init__(self, name):
        self.name = name
        #self.balance = 23333  #If you initialize like this then the display() will access the balance

        self.__balance = 93333
# If you initialize like this then the display() will not access the balance and it shows error 
# bcz it is private


    @property     # Now by using this you can access the balance , @property for 'setter'
    def get_balance(self):
        return f"Balance updated : {self.__balance} "


    @get_balance.setter  # The name of setter should be same as the function name inside the @property
    def withdraw(self):
        if self.__balance < 50000 :
            print(f"Current Balance: {self.__balance}")

        else:
            self.__balance = 50000

    def display(self):
        print(f'Name : {self.name}')
        print(f'balance : {self.balance}')

    
p1 = ATM('ram')
#p1.display()
#print(p1.balance)  it will show error bcz balance is private
#print(p1.get_balance)  # for the get_balance we are not using () bcz we used a @property decorator
print(p1.withdraw)
'''