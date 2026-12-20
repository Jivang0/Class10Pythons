f = open("notes.txt","w")
f.write("Hii this is file handling chapter\n")
f.write("This is the line two of the file handling\n")
f.close()
print("File Saved")

f = open("notes.txt","r")
print(f.read())
content = f.read()
print(content)
f.close()


f = open("notes.txt","a")
f.write("\n Computer Science Class 10")
f.close()


with open("notes.txt","r") as file:
    print(file.read())
 
file = open("notes.txt","r")
print(file.read())
file.close()

np = open("notes.txt","r")
print(np.readline())
print(np.readlines())
print(np.read())
print(np.read(10))


# Extra topics
# w+ 
# w means write.
# + means read and write.
# If the file does not exist, Python creates it.
# If the file already exists, its old content is deleted (truncated).
# After writing, the file pointer is at the end of the file.
# To read the newly written content, use seek(0) to move the pointer back to the beginning.
# file = open("notes.txt", "w+")
# file.write("Hello Class10B \n")
# file.write("Hiii  k gardi ho r temi hru \n")
# file.write("Simple Nothing\n")
# file.seek(0)
# data = file.read()
# print(data)
# file.close()

# file = open("simples.txt", "r+")
# data = file.read()
# print("Old content:")
# print(data)
# file.write("\nThis is new content.")
# file.close()


# r+ Mode — Read and Write

# r+ opens an existing file for both reading and writing.

# File must already exist.
# It does not delete existing content.
# Writing starts from the current cursor position (initially at the beginning).

# file = open("simples.txt", "r+")
# data = file.read()
# print("Old content:")
# print(data)
# file.write("\nThis is new content.")
# file.close()


# a+ Mode — Append and Read

# a+ opens a file for both appending and reading.

# Creates the file if it does not exist.
# Existing content is not deleted.
# Writing always happens at the end of the file.
# After writing, use seek(0) to read from the beginning
# file = open("simples.txt", "a+")
# file.write("\nThis is appended content.")
# file.seek(0)
# data = file.read()
# print(data)
# file.close()



# Read() function
file = open("Basic.txt","w")
file.write("Hii Python Programming")
file.write("\nWelcome to File Handling")
file.write("\nThis is a text file")
file.close()
print("File is Created")


file = open("Basic.txt","r")
# print(file.read())
# print(file.readline())
print(file.readlines())
# Returns a list of strings, where each string represents one line.
# print(file.read(10))
file.close()

print("Hii")
print("\nuib")
print("\\n")



import csv
with open("students.csv", "w", newline="") as f: #Without newline="", especially on Windows, you may sometimes get an empty line between each row:
    writer = csv.writer(f)
    writer.writerow(["Name", "Marks"])    # header row
    writer.writerow(["Ram", 80])
    writer.writerow(["Sita", 95])
print("CSV written.")


import csv
with open("students.csv", "r") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)




# Out of topic this 
# import os

# folder = r"D:\Photos&Thumb"

# files = os.listdir(folder)

# for file in files:
#     print(file)


# from PIL import Image
# from IPython.display import display
# import os

# folder = r"D:\Photos&Thumb"

# for file in os.listdir(folder):
#     if file.lower().endswith((".jpg", ".jpeg", ".png")):
#         image = Image.open(os.path.join(folder, file))
#         display(image)

# from PIL import Image
# from IPython.display import display

# image = Image.open(r"D:\Photos&Thumb\Downfall.jpg")

# display(image)