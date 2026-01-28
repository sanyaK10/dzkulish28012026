num1= int(input("Введіть перше число"))
num2= int(input("Введіть друге число"))
while num2 > num1:
    num1 += 1
    if num1 % 3 == 0 and num1 % 5 == 0:
        print(f"{num1} Fizz Buzz")
    elif num1 % 3 == 0:
        print(f"{num1}Fizz")
    elif num1 % 5 == 0:
        print(f"{num1}Buzz")
    else :
        print(num1)