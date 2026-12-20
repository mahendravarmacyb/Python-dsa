def move_zeros():
    a = []
    n = int(input("enter the string : "))
    for i in range(n):
        num = int(input("enter element : "))
        a.append(num)
    b = []
    for i in a:
        if  i != 0:
            b.append(i)
    for i in a:
        if i == 0:
            b.append(i)
    print("original list : ",a)
    print("After moving : ",b)
move_zeros()