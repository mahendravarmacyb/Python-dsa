def sum_product():
    while True :
        try :
            n = int(input("enter the number : "))
            if n < 0:
                print("please enter positive numbers ")
                continue
            elif n == 0 :
                print(0)
                break
            else :
                sum = 0
                temp = 0
                product = 1
                x = n
                while True :
                 if n == 0 :
                    break    
                 temp = n % 10
                 sum += temp
                 product *= temp
                 n //= 10
                print("the sum of ",x," is ",sum)
                print("the product of ",x, " is ",product)
                break
        except ValueError:
            print("enter only integers")
                
                
