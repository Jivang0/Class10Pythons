num = int(input("Enter a number: "))

for i in range(1, num + 1):
    if i * i == num:
        print("Square root =", i)
        break
else:
    print("The number does not have a perfect square root.")
