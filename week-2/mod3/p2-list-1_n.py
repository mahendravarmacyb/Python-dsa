def squares():
    try :
        n = int(input("enter the N value : "))
        list1 = list()
        for i in range(1,n+1,1):
            list1.append(i**2)
        print(list1)
    except ValueError:
        print("only integers please")
squares()