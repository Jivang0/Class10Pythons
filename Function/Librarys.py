# num = 10
# def simple():
#     x = 20
#     print("This is the local scope",x+num)
# simple()
# print("This is the Global scope",num)

def add(a,b):
    sum = a + b
    return sum
result = add(2,3)
print("The sum of the two number is ")
print(result)
