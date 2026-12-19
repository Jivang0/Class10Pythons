
def multiple_value(x,y):
    return x*y,x+y,x**y
v1,v2,v3 = multiple_value(2,4)
print(v1,v2,v3)

def square(x,y,z):
    return x*x,y*y,z*z
result = square(2,3,4)
print(result)
print(type(result))
