'''Day 6: Library Book

Concepts: Object Creation

Problem:Create a Book class.
Attributes:
Title
Author
Price

Method:
Display Information'''


class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    def display_information(self):

        if self.price >= 0:
            print("Book Information")
            print("-"*20)
            print(f"Title  : {self.title}")
            print(f"Author : {self.author}")
            print(f"Price  : ₹{self.price:.2f}")

        else:
            print("Price should be a non-negative value.")


title = input("Enter the book title: ").strip()
author = input("Enter the author's name: ").strip()

if not title or not author:
    print("Title and Author cannot be empty.")

else:

    try:
        price = float(input("Enter the price of the book: "))
        book = Book(title, author, price)
        book.display_information()
    except ValueError:
        print("Invalid price! Please enter a valid number.")

    


