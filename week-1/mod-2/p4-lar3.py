def lar() :
    while True:
        try :
            n1=int(input("enter the first number : "))
            n2=int(input("enter second number : "))
            n3=int(input("enter third number : "))
            if n1>=n2 and n1>=n3 :
                print(n1,"Is largest")
            elif n2>=n1 and n2>=n3 :
                print(n2,"Is largest")
            elif n3>=n1 and n3>=n2:
                print(n3,"Is largest")
            else :
                print("all are equal")
            break
             
        except ValueError:
            print("invalid input")
lar()
            

