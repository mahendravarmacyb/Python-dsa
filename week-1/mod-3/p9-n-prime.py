def n_prime():
    while True :
        try :
            st = int(input("enter the start number : "))
            ed = int(input("enter the end number : "))
            if st < 0 or ed < 0 :
                print("only positive numbers ")
                continue
            elif st > ed :
                print(" starting number cannot be greater than ending number")
                break
            else :
                for num in range(st,ed+1):
                    if num > 1 :
                        i = 2
                        while  i * i <= num:
                            if num % i == 0:
                                break
                            i += 1
                        else:
                            print(num)
                break

        except ValueError:
            print("invalid input only integer")
n_prime()
