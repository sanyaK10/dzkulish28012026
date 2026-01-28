num1= int(input("Введіть перше число"))
numchyk = num1
numero = numchyk
num2= int(input("Введіть друге число"))
numerosso = num2
numino = numerosso
while num2 > num1:
    num1 += 1
    print(num1)
while num2 > numchyk:
    num2 -= 1
    print(num2)
while numerosso >= numchyk:
    numchyk += 1
    if numchyk % 7 == 0:
        print(numchyk)
contik = 0
while numino >= numero:
    if numero % 5 == 0:
        contik+= 1
    numero +=1
print(contik)