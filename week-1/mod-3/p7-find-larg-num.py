def find_min_max():
    while True:
        try :
            n = int(input("enter a number : "))
            if n < 0:
                print("you cannot enter the negative number ")
                continue
            elif n == 0 :
                print(0,"is min and max")
                break
            else :
                mini = n
                maxi = 0
                temp = n
                x = 0
                while temp > 0 :
                    x = temp % 10
                    temp //= 10
                    if (x < mini):
                        mini = x
                    if (x > maxi):
                        maxi = x
                print("min in ",n," is ",mini)
                print("max in ",n," is ",maxi)
                break

        except ValueError:
            print("enter only integers")