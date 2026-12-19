def divisible() :
    while True:
        try :
            n = int(input("enter the number : "))
            if n == 0:
                print("0 is not possible")
                continue
            elif n % 5 == 0 and n % 11 == 0 :
                print(n,"divisible by 5 and 11")
            else :
                print("not divisible")
            break    
        except ValueError :
            print("invalid input")    
divisible()