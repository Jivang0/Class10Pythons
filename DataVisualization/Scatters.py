import matplotlib.pyplot as plt
x = [1,2,3,4,5,6]
y = [40,50,60,70,77,88]
plt.scatter(x,y)
plt.title("Scatter Plot")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.show()

import matplotlib.pyplot as plt
classes = ["Class 6", "Class 7", "Class 8", "Class 9"]
students = [30, 35, 28, 40]
plt.bar(classes, students)
plt.xlabel("Classes")
plt.ylabel("Number of Students")
plt.title("Students by Class")
plt.show()



import seaborn as sns
# import matplotlib.pyplot as plt
days = [1, 2, 3, 4, 5]
temperature = [25, 27, 26, 29, 31]
sns.lineplot(x=days, y=temperature)
plt.xlabel("Day")
plt.ylabel("Temperature")
plt.title("Temperature Over 5 Days")
plt.show()



import plotly.express as px
days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
sales = [100, 150, 120, 180, 200]
fig = px.line(x=days, y=sales, title="Weekly Sales")
fig.show()



# 3. Data Visualization

# Assume the DataFrame is named df and contains:

# Month
# Category
# Sales
# First, import the required libraries
import pandas as pd
import matplotlib.pyplot as plt
# a) Line chart — Total sales trend over the months

# Steps:

# Group the data by Month.
# Add the sales of all categories for each month.
# Plot the monthly totals using a line chart.
# monthly_sales = df.groupby('Month')['Sales'].sum()

plt.figure(figsize=(10, 5))
plt.plot(monthly_sales.index, monthly_sales.values, marker='o')

plt.title('Monthly Total Sales Trend')
plt.xlabel('Month')
plt.ylabel('Total Sales')
plt.xticks(rotation=45)
plt.grid(True)
plt.show()

# This shows how overall sales changed month by month.

# b) Bar graph — Total sales by product category

# Steps:

# Group the data by Category.
# Calculate the total sales for each category.
# Display the results using a bar graph.
# category_sales = df.groupby('Category')['Sales'].sum()

plt.figure(figsize=(8, 5))
plt.bar(category_sales.index, category_sales.values)

plt.title('Total Sales by Product Category')
plt.xlabel('Category')
plt.ylabel('Total Sales')
plt.xticks(rotation=45)
plt.show()

# This allows us to compare the yearly sales of different categories.

# c) Pie plot — Percentage contribution of each category

# Steps:

# Calculate total sales for each category.
# Use the category totals to create a pie chart.
# Display the percentage contribution.
# category_sales = df.groupby('Category')['Sales'].sum()

plt.figure(figsize=(8, 8))
plt.pie(
    category_sales.values,
    labels=category_sales.index,
    autopct='%1.1f%%',
    startangle=90
)

plt.title('Percentage Contribution of Each Product Category')
plt.show()

# The autopct='%1.1f%%' displays the percentage of total sales contributed by each category.

# 4. Practical Questions
# i. Program to calculate sum, difference, product, and quotient
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("Sum:", num1 + num2)
print("Difference:", num1 - num2)
print("Product:", num1 * num2)

if num2 != 0:
    print("Quotient:", num1 / num2)
else:
    print("Quotient: Cannot divide by zero")
# ii. Program to take user's name and print a greeting
name = input("Enter your name: ")

print("Hello", name, "Welcome to Python programming!")

# Example output:

# Enter your name: Jivan
# Hello Jivan Welcome to Python programming!

# iii. Check whether a number is positive, negative, or zero
num = int(input("Enter an integer: "))

if num > 0:
    print("The number is positive.")
elif num < 0:
    print("The number is negative.")
else:
    print("The number is zero.")

# iv. Swap two numbers without using a third variable
# Python allows us to swap values directly.

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Before swapping:")
print("a =", a)
print("b =", b)

a, b = b, a

print("After swapping:")
print("a =", a)
print("b =", b)

# For example, if a = 10 and b = 20, after swapping:

a = 20
b = 10
# v. Count the number of vowels in a sentence
sentence = input("Enter a sentence: ")

count = 0

for char in sentence:
    if char.lower() in "aeiou":
        count += 1

print("Number of vowels:", count)

# Example:

# Enter a sentence: Python is easy
# Number of vowels: 4