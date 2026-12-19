def is_vowel():
    while True:
            c = input("enter your character : ")
            ch = c.lower()
            if (ch.isalpha() and len(ch) == 1):
                if(ch in "aeiou"):
                    print(ch," is vowel")
                else :
                    print(ch," not vowel")
            else :
                print("input must be single character and alphabets only  ")
                continue
            break
is_vowel()