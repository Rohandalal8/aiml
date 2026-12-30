# r => reading
# w => writing, truncates the file if it exists
# x => creates a new file, returns an error if the file exists and open for writing
# a => writing, appends to the end of the file if it exists
# b => binary mode
# t => text mode (default)
# + => open a disk file for updating (reading and writing)

# import os

# with open("sample.txt", "r") as f:
#     data = f.read()
#     print(len(data))

# data = f.read()
# print(data)

# data = f.readline()
# print(data)

# f.write("Text to overwrite \n the complete data.")

# os.remove("sample.txt")

# try:
#     x = int(input("Enter a number: "))
#     ans = 10 / x

# except ZeroDivisionError:
#     print("Division by zero is not allowed.")

# except ValueError:
#     print("Invalid input. Please enter a valid number.")

# else:
#     print("The answer is:", ans)

# finally:
#     print("Execution completed.")


sq = [i*i for i in range(6) if i % 2 != 0]
print(sq)
