# single level inheritance
class Employee:
    start_time = "9 AM"
    end_time = "5 PM"

class Teacher(Employee):
    def __init__(self, subject):
        self.subject = subject

class AdminStaff(Employee):
    def __init__(self, role):
        self.role = role

teacher1 = Teacher("Mathematics")
staff1 = AdminStaff("Receptionist")
print(f"Teacher's subject: {teacher1.subject} starts at {teacher1.start_time} and ends at {teacher1.end_time}")
print(f"Admin Staff's role: {staff1.role} starts at {staff1.start_time} and ends at {staff1.end_time}")

# multi level inheritance
class Employee:
    start_time = "9 AM"
    end_time = "5 PM"

class AdminStaff(Employee):
    def __init__(self, role):
        self.role = role

class Accountant(AdminStaff):
    def __init__(self, salary, role):
        super().__init__(role)
        self.salary = salary

accountant1 = Accountant(50000, "CA")
print(f"Accountant's salary: {accountant1.salary} and role: {accountant1.role} starts at {accountant1.start_time} and ends at {accountant1.end_time}")

# multiple inheritance
class Teacher:
    def __init__(self, salary):
        self.salary = salary

class Student:
    def __init__(self, gpa):
        self.gpa = gpa

class TeachingAssistant(Teacher, Student):
    def __init__(self, salary, gpa, name):
        Teacher.__init__(self, salary)
        Student.__init__(self, gpa)
        self.name = name

ta1 = TeachingAssistant(30000, 3.8, "Alice")
print(f"Teaching Assistant's name: {ta1.name}, salary: {ta1.salary}, GPA: {ta1.gpa}")