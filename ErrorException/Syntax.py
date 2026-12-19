# # Syntax error # violates syntax
# print("Hiii") # misssing the double quotes

# for i in range(1,10):
#     print(i)    


# # # Runtime error - impossible action to preformed 1/0 
# # print(1/0)
# a = int(input("Enter a numer"))
# b = int(input("Enter a numer"))
# Result = a/b
# print(f"The result is {Result}")

# # # Syntax error - run the code syntax and runtime error free but your code not give a expected result
# # print("The resulr is {Result}")


# a = int(input("Enter a number"))
# b = int(input("Enter a number"))
# try:
#     res = a / b
# except ZeroDivisionError:
#     print("You can't division by zero")
# except ValueError:
#     print("Enter a valid number")
# else:
#     print("The result is", res)
# finally:
#     print("Exception Complete")


# try:
#    num = int("abc")
# except ValueError:
#    print("Invalid input!")
# except ZeroDivisionError:
#    print("Division by zero!")

# try:
#     # This will cause ValueError
#     x = int("str") 
#     inv = 1 / x   # Inverse calculation
    
# except ValueError:
#     print("Not Valid!")
    
# except ZeroDivisionError:
#     print("Zero has no inverse!")

# try:
#     # Risky operation: dividing string by number
#     res = "100" / 20 
    
# except ArithmeticError:
#     print("Arithmetic problem.")
    
# except:
#     print("Something went wrong!")


# employee = {
#     "Simbriddhi":30,
#     "Sanskar":20
# }
# for name, age in employee.items():
#     print(f"{name.capitalize()} is {age} year's old")

# name ="jivan"
# print(name.capitalize())
# print(name.upper())


try:
    num = int("10")
    result = 100 / num
    print("Operation successful!")

except ValueError as e:
    print(f"Error: {e}")

except ZeroDivisionError as e:
    print(f"Error: {e}")

finally:
    print("Execution complete.")


# i = 1
# for n in "PYTHON":
#     print(i*n)
#     i+=1
