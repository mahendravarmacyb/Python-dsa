def is_prime():
    while True:
        try :
            n = int(input("enter a number : "))
            if n <= 1:
                print(n," it is not a prime number")
                continue
            i = 2
            prime = True
            while i * i <= n :
                if n % i == 0:
                    print(n," is not prime ")
                    prime = False
                    break
                i+=1
            if prime :
             print(n," is prime number")
            break

        except ValueError:
            print("invalid input")
is_prime()