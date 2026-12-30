'''Day 7: Mini Project

Student Management System

Features:
Add student
Display students
Search student'''


class StudentManagementSystem:

    def __init__(self):
        self.students = {}

    def add_student(self):
        try:
            roll_no = int(input("Enter the roll number of the Student : "))
        except ValueError:
            print("Invalid input ! Please enter a Number.")
            return True

        if roll_no <= 0:
            print("Roll number should be positive.")
            return
        
        if roll_no in self.students:
            print(f"The Student with roll number : {roll_no} is already exits.")
            return True
        
        name = input("Enter the name of the Student : ").strip()
        branch = input("Enter the Branch of the Student : ").strip()

        if not name or not branch:
            print("Name and Branch cannot be empty.")
            return
        
        self.students[roll_no] = {'name':name,
                                  'branch':branch
}
        
        print(f"The Student with roll number {roll_no} is added Successfully.")


    def display_student(self):
        if not self.students:
            print("NO Student is available.")
            return
        

        for roll_no, details in self.students.items():
            print('\n')
            print("Student Details ")
            print("-"*20)
            print(f"Roll number : {roll_no}")
            print(f"Name        : {details['name']}")
            print(f"Course      : {details['branch']}")
            print("-"*20)


    def search_student(self):
        try:
            find = int(input("Enter the Roll number of the Student you want : "))
        except valueError:
            print("Invalid input ! Please enter a valid roll number.")
            return 
        
        if find not in self.students:
            print("Student not found.")
            return

        #Here we no need else bcz we already used return   
        details = self.students[find]

        print("The Student you are searching for is..")
        print("Student Details ")
        print("-"*20)
        print(f"Roll number : {find}")
        print(f"Name        : {details['name']}")
        print(f"Course      : {details['branch']}")
        print("-"*20)

    def choose(self):
        print("\nStudent Management System")
        print("="*20)
        print('1. Add Student')
        print('2. Display Student')
        print('3. Search Student')
        print('4. Exit')
   
        try:
            choice = int(input("Enter your choice (1-4) :"))
        except ValueError:
            print("Invalid input ! Please enter a Number.")
            return True


        if choice == 1:
            self.add_student()
            return True
   
        elif choice == 2:
            self.display_student()
            return True

        elif choice == 3:
            self.search_student()
            return True

        elif choice == 4:
            print("Exiting Student Management System...")
            return False

        else:
            print("Choose a valid option (1-4)")
            return True
            
        
student1 = StudentManagementSystem()

while student1.choose():  
    pass

