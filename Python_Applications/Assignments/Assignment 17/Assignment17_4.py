def Factors():
    No = int(input("Enter the number : "))

    Result = 0
    for i in range(1,No):
        if(No % i == 0):
            Result = Result + i
    print("Sum of all factors is : ",Result)

Factors()
