def remove_duplicates():
    a = []

    n = int(input("Enter the number of elements: "))

    for i in range(n):
        num = int(input("Enter element: "))
        a.append(num)

    b = []

    for i in a:
        if i not in b:
            b.append(i)

    print("Original list:", a)

remove_duplicates()