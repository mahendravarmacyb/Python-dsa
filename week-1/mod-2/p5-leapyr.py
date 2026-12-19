def leap_year():
    while True:
        try:
            n1 = int(input("enter year : "))
            if n1 == 0 :
                print("0 is not year")
                continue
            elif (n1 % 4 == 0 and n1 % 100 != 0) or (n1 % 400 == 0 ) :
                print(n1,"Leap year")
            else :
                print(n1," not leap year")
            break
        except ValueError:
            print("you entered the invalid input  string")
leap_year()