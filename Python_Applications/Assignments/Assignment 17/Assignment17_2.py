def Print():
    No = int(input("Enter the number : "))

    for j in range(1,No+1):
        for i in range(1,No+1):
            print(" * ",end = " ")
        print()

Print()