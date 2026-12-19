def is_vote():
    while True:
        try:
            a = int(input("enter your age : "))
            if a < 0:
                print("age cannot be negative, retry")
                continue
            elif a >= 18:
                print(a," you can vote ")
            else :
                print(a,"you cannot vote")
            break
        except ValueError:
            print("input error")
is_vote()