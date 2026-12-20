def accept():
    while True :
        try :
            n = int(input("enter the numbers : "))
            a = []
            if n <= 0:
                print("only positive numbers ")
                continue
            for i in range(1,n+1):
                a.append(i)
            print(a)
            break
        except ValueError:
            print("invalid input enter positive integers ")