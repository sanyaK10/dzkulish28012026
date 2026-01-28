num1= int(input("Введіть перше число"))
num2= int(input("Введіть друге число"))
while num2 >= num1:
    num1 += 1
    if num1 % 7 == 0:
        print(num1)