num = 10 # Global Scope
def simple():
    x = 20 # Local Scope
    print("This is the local scope ", x + num)
simple()
print("This is the global scope", num)
    
# positional argument 