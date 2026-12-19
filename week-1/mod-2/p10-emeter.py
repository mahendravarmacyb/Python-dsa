def calculate():
    while True:
        try :
            u = float(input("enter number of units : "))
            c = float(input("enter the cost per meter : "))
            if ( c < 0 or u < 0):
                print("there is error ")
                continue
            else :
                p = u * c
                print("the cost of the electric current this month is ",p)
                break
        except ValueError:
            print("invalid input ")

calculate()