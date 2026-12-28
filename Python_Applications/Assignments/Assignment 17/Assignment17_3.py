def Factorial():
    No = int(input("Enter the number : "))

    Result = 1
    for i in range(No,1,-1):
        Result = Result * i
    print("Factorial is : ",Result)

Factorial()
