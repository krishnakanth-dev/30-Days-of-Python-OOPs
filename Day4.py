'''Day 4: Rectangle Calculator
Concepts: Object Methods
Problem:Create a Rectangle class.
Methods:
Area
Perimeter'''


class Rectangle:
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth


    def area(self):
        if self.length < 0:
            return "Length of Rectangle should be positive" 
        elif self.breadth <0:
             return "Breadth of Rectangle should be positive"
        else:
             return f"Area of Rectangle is : {self.length * self.breadth}"
             

    def perimeter(self):
        
        if self.length < 0:
            return "Length of Rectangle should be positive" 
        elif self.breadth <0:
             return "Breadth of Rectangle should be positive"
        else:
             return f"Perimeter of Rectangle is : {2 *(self.length + self.breadth)}"


rectangle1 = Rectangle(10,5)

print("Rectangle Calculator")
print("-"*25)
print(rectangle1.area())
print(rectangle1.perimeter())
