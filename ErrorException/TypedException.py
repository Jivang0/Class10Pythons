
# # An exception is an unexpected event that occurs during program execution and interrupts the normal flow of the program.
# Common Types of Exceptions in Python

# ValueError – Occurs when a function gets an inappropriate value.
# age = int("abc")
try:
    num = int(input("Enter a number: "))
    print(num)

except ValueError:
    print("Please enter a valid number.")

finally:
    print("The program successfully executed")


# TypeError – Occurs when an operation is performed on an inappropriate data type.
# result = 10 + "5"
# try:
#     result = 10 + "5"
#     print(result)

# except TypeError:
#     print("Cannot add a number and a string.")

# finally:
#     print("The program successfully executed")

# # ZeroDivisionError – Occurs when a number is divided by zero.

# result = 10 / 0
# try:
#     result = 10 / 0
#     print(result)

# except ZeroDivisionError:
#     print("Cannot divide by zero.")
# finally:
#     print("The program successfully executed")
# # IndexError – Occurs when accessing an invalid list index.
# numbers = [10, 20, 30]
# print(numbers[5])
# try:
#     numbers = [10, 20, 30]
#     print(numbers[5])

# except IndexError:
#     print("Index does not exist.")

# finally:
#     print("The program successfully executed")

# # KeyError – Occurs when accessing a dictionary key that does not exist.

# student = {"name": "Ram"}
# print(student["age"])
# try:
#     student = {"name": "Ram", "age": 20}
#     print(student["address"])

# except KeyError:
#     print("Key does not exist.")

# finally:
#     print("The program successfully executed")

# # FileNotFoundError – Occurs when trying to open a file that does not exist.

# file = open("abc.txt")

# try:
#     file = open("abc.txt", "r")
#     print(file.read())
#     file.close()

# except FileNotFoundError:
#     print("File not found.")

# finally:
#     print("The program successfully executed")



