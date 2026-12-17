def lar():
   while True : 
    try :
     n1 = int(input("enter the first number : "))
     n2 = int(input("enter the second number : "))
    
     
     if n1>n2 :
        print("first is larger")
     elif n2>n1 :
        print("second is larger")
     else: 
        print("both are equal")
     break 
    except ValueError:
       print("invalid input")
lar()