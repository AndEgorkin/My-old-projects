from random import randint as r

print("*************")
print("*           *")
print("* Компьютер *")
print("*    1.0    *")
print("*************")
print("By Kuprisel")
print("--Начало--")
while True:
    print("-"*14)
    print("Главное меню:")
    print("1-таблица умножения")
    print("2-калькулятор")
    print("3-рандомайзер")
    print("0-выйти из программы")
    print("-"*14)
    a=input(">")
    if a=="1":
        while True:
            print("-"*14)
            print("меню таблицы умножения:")
            print("1-полный тест")
            print("2-повторение")
            print("3-тест по теме")
            print("0-выйти в главное меню")
            print("-"*14)
            a=input(">")
            if a=="1":
                print("Полный тест таблицы умножения")
                print("вернуться в главное меню-0 в ответе")
                v=1
                po=0
                no=0
                b=0
                while True:
                    print("-"*14)
                    print("Вопрос",v)
                    print("Правильных ответов",po)
                    print("Неправильных ответов",no)
                    print("Балл",b)
                    x=r(2,9)
                    y=r(2,9)
                    print(x,"*",y)
                    a=int(input(">"))
                    print("-"*5)
                    if a==x*y:
                        print("ВЕРНО")
                        v+=1
                        po+=1
                        b+=1
                    elif a==0:
                        print("Leave...")
                        break
                    else:
                        print("НЕВЕРНО")
                        print("Правильный ответ:",x*y)
                        v+=1
                        no+=1
                        b-=1
            elif a=="2":
                print("Повторение:")
                print("* * 02 03 04 05 06 07 08 09")
                print("* /------------------------")
                print("2 | 04 06 08 10 12 14 16 18")
                print("3 | 06 09 12 15 18 21 24 27")
                print("4 | 08 12 16 20 24 28 32 36")        
                print("5 | 10 15 20 25 30 35 40 45")
                print("6 | 12 18 24 30 36 42 48 54")
                print("7 | 14 21 28 35 42 79 56 63")
                print("8 | 16 24 32 40 48 56 64 72")
                print("9 | 18 27 36 45 54 63 72 81")
            elif a=="3":
                print("Тест по теме таблицы умножения")
                print("вернуться в главное меню-0 в ответе")
                print("Тема:")
                q=int(input("Таблица умножения на:"))
                v=1
                po=0
                no=0
                b=0
                while True:
                    print("-"*14)
                    print("Таблица умножения на",q)
                    print("Вопрос",v)
                    print("Правильных ответов",po)
                    print("Неправильных ответов",no)
                    print("Балл",b)
                    x=r(2,9)
                    y=q
                    print(x,"*",y)
                    a=int(input(">"))
                    print("-"*5)
                    if a==x*y:
                        print("ВЕРНО")
                        v+=1
                        po+=1
                        b+=1
                    elif a==0:
                        print("Leave...")
                        break
                    else:
                        print("НЕВЕРНО")
                        print("Правильный ответ:",x*y)
                        v+=1
                        no+=1
                        b-=1
            elif a=="0":                        
                print("Leave...")
                break
            else:
                print("Неизвестная команда")
    elif a=="2":
        print("Калькулятор:")
        print("Пишите действия так:(x (+,-,*,/) y) через пробел")
        print("сначало число потом знак потом второе число ,чисел")
        print("можно писать только 2 например:2 + 5. 0-в действии")
        print("чтобы выйти в главное меню.")
        while True:
            x,z,y=map(str,input(">").split())
            x=float(x)
            y=float(y)
            if z=="+":
                print("Ответ:",x+y)
            elif z=="-":
                print("Ответ:",x-y)
            elif z=="*":
                print("Ответ:",x*y)
            elif z=="/":
                print("Ответ:",x/y)
            elif z=="0":
                print("leave...")
                break
            else:
                print("Неизвестное действие")
            print("-"*14)
    elif a=="3":
        while True:
            print("Меню рандомайзера:")
            print("1-рандомное число")
            print("2-угадай число")
            print("0-в главное меню")
            a=input(">")
            if a=="1":
                print("Рандомное число")
                print("0-в мин и мах числе чтобы выйти в меню")
                while True:
                    print("-"*14)
                    x=int(input("Min число>"))
                    y=int(input("Max число>"))
                    if x==0 and y==0:
                        print("leave...")
                        break
                    else:
                        print("рандомное число:",r(x,y))
            elif a=="2":
                print("Угадай число")
                print("Число от 1 до скольки ты хочешь угадать?")
                a=int(input(">"))
                x=r(1,a)
                print("0-выйти в меню")
                print("Я загадал чичло от 1 до",a,"угадывай.")            
                print("Я буду давать подсказки")
                p=0
                while True:
                    p+=1
                    print("-"*14)
                    print("Попытка:",p)
                    a=int(input(">"))
                    if a==x:
                        print("Ты угадал за",p,"попыток")
                        break
                    elif a==0:
                        print("leave...")
                        break
                    elif a>x:
                        print("Мое число меньше")
                    elif a<x:
                        print("Мое число больше")
            elif a=="0":
                print("leave...")
                break
            else:
                print("Неизвестная команда")
    elif a=="0":
        print("leave...")
        break
    else:
        print("Неизвестная команда")
print("--Конец--")
    
