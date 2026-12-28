def Print():
    No = int(input("Enter the number : "))

    for j in range(1,No+2):
        for i in range(1,j):
            print(i,end = " ")
        print()

Print()