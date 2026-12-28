def Print():
    No = int(input("Enter the number : "))

    for j in range(No,1,-1):
        for i in range(j):
            print(" * ",end = " ")
        print()

Print()