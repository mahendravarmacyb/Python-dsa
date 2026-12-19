def sum_even():
    while True:
        try :
            n = int(input("enter the number : "))
            tot = 0
            if n < 0 :
                print("only positive numbers ")
                continue
            elif n == 0:
                print(0)
                break
            else :
                for i in range(0,n,2):
                    print(i)
                    tot += i
                print("the sum of even numbers is ",tot)
                break


        except ValueError:
            print("invalid input only numbers")