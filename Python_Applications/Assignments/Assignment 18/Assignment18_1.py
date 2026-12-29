def Add():
    No = int(input("Enter number of elements in list : "))
    print("Number of elements is : ",No)
    
    List = []
    for i in range(No):
        Value = int(input("Enter the element : "))
        List.append(Value)

    Result = 0
    for i in List:
        Result = Result + i
    return Result

Ans = Add()
print("Addition of elements is : ",Ans)
