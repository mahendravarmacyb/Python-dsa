def common():
    try :
        list1 = list(map(int,input("enter the first list : ").split()))
        list2 = list(map(int,input("enter the second list : ").split()))
        common_elements = list(set(list1)&set(list2))
        print("common list is : ",common_elements)
    except ValueError :
        print("invalid input only integers ")
common()