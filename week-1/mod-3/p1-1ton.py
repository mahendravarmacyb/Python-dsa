def n_numbers():
    while True:
        try :
            n = int(input("enter value of n : "))
            if(n < 0):
                print("value cannot be negative ")
                continue
            elif n == 0 :
                print(0)
                break
            else :
                for i in range(n):
                    print(i)
                break
        except ValueError:
            print("invalid input only numbers ")
