def Minimum():
    No = int(input("Enter number of elements in list : "))
    print("Number of elements is : ",No)
    
    List = []
    for i in range(No):
        Value = int(input("Enter the element : "))
        List.append(Value)

    Max = List[0]
    for i in List:
        if(i < Max):
            Max = i

    return Max

Ans = Minimum()
print("Minimum element is : ",Ans)
