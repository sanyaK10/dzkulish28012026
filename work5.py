num1= int(input("Введіть перше число:"))
num2= int(input("Введіть друге число:"))
numchyk = num2
mnozh = 1
if num1 > num2:
    num2 = num1
    num1 = numchyk
else:
    pass
while num2 > num1:
    num1 +=1
    if num1 % 4 == 0 and num1 % 6 != 0:
        mnozh *=num1
if mnozh ==1:
    print('ну що можу сказати друже,тут немає чисел які ділться на 4 і не діляться на 6 ')
else:
    print(mnozh)