def count_char():
    s = input("Enter a string: ")
    ch = input("Enter character to search: ")

    total = 0

    for char in s:
        if char == ch:
            total += 1
            
    print("Occurrences:", total)

count_char()