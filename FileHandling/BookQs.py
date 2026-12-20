import pandas as pd

data = pd.read_csv("student_data.csv")
print(data)


import pandas as pd
# a. Read the CSV file into a DataFrame
df = pd.read_csv("student_data.csv")

# b. Print the first 5 rows
print("First 5 rows:")
print(df.head(5))

# c. Calculate the average age
average_age = df["Age"].mean()
print("Average age:", average_age)

# d. Create a new DataFrame containing only Grade A students
grade_a_students = df[df["Grade"] == "A"]

print("Students with Grade A:")
print(grade_a_students)