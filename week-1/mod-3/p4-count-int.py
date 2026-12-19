def count_int():
    while True :
        try :
            n = abs(int(input("enter your number : ")))
            if n == 0:
                print(1)
                break
            else :
                c = 0
                while True :
                    n //= 10
                    c += 1
                    if n == 0:
                        print(c)
                        break
            break
        except ValueError :
            print("enter only integer value")