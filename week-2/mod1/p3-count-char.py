def count():
    s = input("enter the string : ")
    vowels = 0
    consonents = 0
    digits = 0
    spaces = 0
    for char in s:
        if char.lower() in "aeiou":
            vowels += 1
        elif char.isalpha():
            consonents += 1
        elif char.isdigit():
            digits += 1
        elif char == " ":
            spaces += 1
    print("vowels is ",vowels)
    print("consonents is ",consonents)
    print("digits is ",digits)
    print("spaces is ",spaces)
count()