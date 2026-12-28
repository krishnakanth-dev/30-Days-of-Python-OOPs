'''Day 5: Car Information System

Concepts: Constructor
Problem:Create a Car class.

Attributes:
Brand
Model
Price

Method:
Display Car Details'''

class Car:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price

    def display(self):
        if self.price > 0 :

            print("Car Details")
            print("-"*15)
            print(f'Car Brand : {self.brand} ')  
            print(f'Car Model : {self.model}')
            print(f'Car Price for selected Brand and Model is : ₹{self.price:,}')
        
        else: 
            print("Car Price should be Positive")


brand = input("Provide a Car Brand : ")
model = input("Provide the model you want : ")

try:
    price = int(input("Provide Price of the Car : "))
    car1 = Car(brand, model, price)
    car1.display()
except ValueError:
    print("Invalid price! Please enter a valid number.")

