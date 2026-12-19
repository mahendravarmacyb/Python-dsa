def fact():
    while True:
        try :
            n = int(input("enter a number : "))
            if n < 0:
                print("please select postive numbers ")
                continue
            elif n == 0:
                print(1)
                break
            else :
                tot = 1
                for i in range(n,0,-1) :
                    tot *= i
                print(tot)
                break       
 
        except ValueError :
            print("invalid input only numbers ")