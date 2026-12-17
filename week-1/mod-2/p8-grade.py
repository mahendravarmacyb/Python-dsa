def calculate_grade():
    while True:
        try:
            n = int(input("enter number of subjects : "))
            if n <= 0:
                print(n," subjects cannot be zero and negative ")
                continue
            marks = []
            total = 0
            for i in range(n) :
                while True:
                    print("enter marks of subject ",i," : ")
                    mark = int(input(" "))
                    if mark < 0 or mark >100:
                        print("marks should range in between 0 and 100")
                        continue
                    marks.append(mark)
                    total +=marks[i]
                    break
            avg = total/n
            print("grade = ",avg)
            break
        except ValueError:
            print("invalid input ")
calculate_grade()
