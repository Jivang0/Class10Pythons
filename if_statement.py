# # if_statement
number = int(input("Enter a number:"))
if number < 0:
    print("The number is negative.")
    if number >0:
        print("The number is positive")
    else:
        print("The number is zero")
else:
    print("Please enter a valid number")
    
number = int(input("Enter a number:"))
if number < 0:
    print("The number is negative.")
else:
    print("The number is positive.")

# Grade Calculator
marks = int(input("Enter your marks: "))
if marks >= 80:
    print("Grade: A")
elif marks >= 70:
    print("Grade: B")
elif marks >= 60:
    print("Grade: C")
else:
    print("Grade: Fail")

# # # if-elif-else example
number = int(input("Enter a number: "))
if number > 0:
    print("The number is positive.")
elif number < 0:
    print("The number is negative.")
else:
    print("The number is zero.")

#Odd or Even Number Checker
num = int(input("Enter a number:"))
if num % 2 == 0:
    print("The number is even.")
else:
    print("The number is odd.") 

num = 5
print(num % 2)
print(num // 2)
print(num / 2) # 5 



age = int(input("Enter your age: "))
if age >= 16:
    print("You are eligible for citizenship.")
    if age >= 18:
        print("You are eligible to cast a vote.")
    else:
        print("You are not eligible to cast vote.")
print("You are a minor.")



user_number = int(input("Enter a number: ")) 
if user_number > 0:
    print("Positive.")
    if user_number % 2 == 0:
        print("The number is even.")
    else:
        print("The number is odd.")
elif user_number == 0:
    print("Zero.")
elif user_number < 0:
    print("Negative.")
else:
    print("Please provide a valid number.")




# x= (5>3) and (4<5)
# print(x)
