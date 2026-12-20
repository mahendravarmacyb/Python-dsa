def palindrome():
    s = input("enter a string : ")
    s = s.lower().replace(" ","")
    rev = ""
    for char in s:
        rev = char + rev
    if rev == s :
        print(rev," it is palindrome")
    else :
        print(rev,"not a palindrome") 
palindrome()