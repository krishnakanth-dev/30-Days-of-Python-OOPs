"""
Day 2: Employee Management
Concepts: Instance Variables, Methods

Create an Employee class with employee ID, name, and salary.
Add a method to display employee details.
"""


class Employee:
    def __init__(self, employee_id, name, salary):
        self.employee_id = employee_id
        self.name = name
        self.salary = salary

    def display(self):
        print("Employee Details:")
        print("-" * 30)
        print(f"Employee ID : {self.employee_id}")
        print(f"Name        : {self.name}")
        print(f"Salary      : {self.salary}")


emp1 = Employee(1, "Krishna", 45000)
emp1.display()