'''Day 1: Create a Student Class
Concepts: Class, Object, Constructor
Create 3 student objects and display their details.
'''

class Student:
    def __init__(self, name, age, course):
        self.name = name 
        self.age = age
        self.course = course


std1 = Student('Ravi', 21, "Ai")
std2 = Student('Ram', 16, 'CS')
std3 = Student('Naveen',18,'Agri')


print("Student 1")
print("Name:", std1.name)
print("Age:", std1.age)
print("Course:", std1.course)

print("\nStudent 2")
print("Name:", std2.name)
print("Age:", std2.age)
print("Course:", std2.course)

print("\nStudent 3")
print("Name:", std3.name)
print("Age:", std3.age)
print("Course:", std3.course)
        
        