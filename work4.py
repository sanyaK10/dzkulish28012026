num1= int(input("Введіть перше число:"))
num2= int(input("Введіть друге число:"))
inter = int(input("Введіть інтервал"))
what = input("вам треба у прямому чи зворотному порядку:")
match what:
    case "у прямому":
        while num2 >= num1:
            num1 +=inter
            if num1 > num2:
                 break
            else:
                print(num1)
    case "у зворотньому":
            while num2 >= num1:
                 num2 -=inter
                 if num2 < num1:
                      break
                 else:
                    print(num2)
    case _:
          print("не треба так робити ,бо Бетмен не прийде на твій день народження")