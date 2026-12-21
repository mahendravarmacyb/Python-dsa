def rotate():
    arr = list(map(int, input("Enter list elements: ").split()))
    k = int(input("Enter K: "))

    n = len(arr)
    k = k % n

    left = arr[k:] + arr[:k]
    right = arr[-k:] + arr[:-k] if k != 0 else arr

    print("Left Rotation:", left)
    print("Right Rotation:", right)


rotate()