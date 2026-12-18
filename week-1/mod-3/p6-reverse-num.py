def palindrome():
    while True:
        try :
            n = int(input("enter a number : "))
            if n < 0 :
                print("please choose the positive integers")
                continue
            else :
                temp = n
                if temp // 10 == 0:
                    print(n," is palindrome")
                    break
                else :
                    reverse = 0
                    while True:
                       
                        if temp == 0:
                            break
                        else :
                            reverse = reverse * 10 +temp % 10
                            temp //= 10
                    if reverse == n :
                        print(n,"is palindrome")
                    else :
                        print(n,"is not palindrome")

        except ValueError:
            print("enter only integers ")