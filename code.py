# print("Hello world")

# nums = [1, 2, 3, 10, 4]
# x = 10
# idx = 0

# for num in nums:
#     if num == x:
#         print(f"Found {x} at index {idx}!")
#         break
#     idx += 1

# class Student:
#     subject = "Python"
#     def __init__(self, name, cgpa):
#         self.name = name
#         self.cgpa = cgpa

# stu1 = Student("Rohan", 9.1)
# print(stu1.name)
# print(stu1.cgpa)
# print(stu1.subject)

# class Laptop:
#     storage_type = "SSD"

#     def __init__(self, brand, ram):
#         self.brand = brand
#         self.ram = ram

#     @classmethod
#     def get_storage_type(cls):
#         print(f"Storage type is {cls.storage_type}")    

#     def get_info(self):
#         print(f"{self.brand} laptop with {self.ram}GB RAM and {self.storage_type} storage.")

#     @staticmethod
#     def calc_discount(price, discount):
#         final_price = price - (price * discount / 100)
#         print(f"Final price after {discount}% discount is: {final_price}")

# laptop1 = Laptop("Dell", 16)
# laptop1.get_info()
# laptop1.calc_discount(40_000, 10)

# class Product:
#     count = 0
    
#     print(f"Total products created: {count}")
    
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price
#         Product.count += 1

#     def get_info(self):
#         print(f"Product: {self.name}, Price: {self.price}")
        
#     @classmethod
#     def get_total_products(cls):
#         print(f"Total products created: {cls.count}")

# product1 = Product("Smartphone", 299.99)
# product2 = Product("Laptop", 799.99)
# product3 = Product("Headphones", 99.99)

# Product.get_total_products()

# class BankAccount:
#     def __init__(self, name, balance):
#         self.name = name
#         self.__balance = balance #private attribute

#     def get_balance(self): #getter method
#             return self.__balance
        
#     def set_balance(self, newBalance): #setter method
#             self.__balance = newBalance

# account = BankAccount("Alice", 1000)
# # print(account.__balance) # This will raise an AttributeError
# print(account.name, account.get_balance())  # Accessing balance using getter method
# account.set_balance(1500)  # Modifying balance using setter method
# print(account.name, account.get_balance())  # Accessing updated balance using getter method
# print(account._BankAccount__balance)  # Accessing private attribute using name mangling

# class Employee:
#     start_time = "9 AM"
#     end_time = "6 PM"

# class adminStaff(Employee):
#     def __init__(self, role):
#         self.role = role

# class Accountant(adminStaff):
#     def __init__(self, name, role):
#         super().__init__(role)
#         self.name = name

# accountant1 = Accountant("Bob", "Accountant")

# print(f"{accountant1.name} works from {accountant1.start_time} to {accountant1.end_time} as an {accountant1.role}.")

# class Teacher:
#     def __init__(self, salary):
#         self.salary = salary

# class Student:
#     def __init__(self, cgpa):
#         self.cgpa = cgpa

# class TA(Teacher, Student):
#     def __init__(self, name, salary, cgpa):
#         super().__init__(salary)
#         Student.__init__(self, cgpa)
#         self.name = name


# ta1 = TA("Charlie", 50000, 8.5)
# print(f"{ta1.name} has a salary of {ta1.salary} and a CGPA of {ta1.cgpa}.")

# data = True
# count = 0
# word = "store"
# with open("sample.txt", "r") as f:    
#     while data:
#        data = f.readline()
#        count += 1
#        if (word in data):
#            print(f"Found '{word}' in line {count}: {data.strip()}")
#     print(data)
#     f.write("Text to overwrite \n the complete data.")

# import os
# os.remove("sample.txt")