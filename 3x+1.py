print("************")
print("*          *")
print("*   3x+1   *")
print("*          *")
print("************")
while True:
    print("By Kuprisel")
    print("1 - auto mode")
    print("2 - your number")
    print("3 - auto mode 2.0")
    print("4 - your number 2.0")
    a=int(input(">"))
    if a==1:
        print("Auto mode:")
        n=1
        while True:
            q=n
            print("number:",n)
            while q!=1:
                if q%2==0:
                    q=q/2
                elif q%2==1:
                    q=q*3+1
                print(q)
            print("************")
            print("*          *")
            print("*   DONE   *")
            print("*          *")
            print("************")
            n+=1
    elif a==3:
        print("Auto mode 2.0:")
        n=1
        while True:
            q=n
            print(n)
            while q!=1:
                if q%2==0:
                    q=q/2
                elif q%2==1:
                    q=q*3+1
            n+=1
    elif a==2:
        q=int(input("number>"))
        print("number:",q)
        while q!=1:
            if q%2==0:
                q=q/2
            elif q%2==1:
                q=q*3+1
            print(q)
        print("************")
        print("*          *")
        print("*   DONE   *")
        print("*          *")
        print("************")
    elif a==4:
        q=int(input("number 2.0>"))
        print("number:",q)
        while q!=1:
            if q%2==0:
                q=q//2
            elif q%2==1:
                q=q*3+1
        print("************")
        print("*          *")
        print("*   DONE   *")
        print("*          *")
        print("************")
    
            
                
    

