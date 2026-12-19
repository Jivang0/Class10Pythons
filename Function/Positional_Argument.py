#Positional Argument 
# Values are passed according to the position/order of parameters. 
# 
# Arguments are assigned according to their position.



# The order of arguments matters.
# The number of arguments must match the required parameters (unless defaults or variable-length parameters are used).
# Python does not automatically check whether the data type matches the parameter's intended meaning. 

def student(name,age,address):
    print(name,age,address)
student("Ram",20,"Palpa")


def add(a,b):
    return a + b
print("The sum of the number:",add(2,3))

# Keyword Argument
# Values are passed using the parameter name.
# Even though the order is changed, Python knows where each value belongs because we use the parameter names.
# Keyword argument = parameter=value

def students(name,age):
    print(name,age)
students(age=20,name="Hanumana") 

# Default Argument
# A parameter is given a default value when the function is defined. If the caller doesn't provide a value, the default is used.

def studentss(name,age=20):
    print(name,age)
studentss("Ram")

