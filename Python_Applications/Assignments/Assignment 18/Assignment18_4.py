def Search():
    No = int(input("Enter number of elements in list : "))
    print("Number of elements is : ",No)
    
    List = []
    for i in range(No):
        Value = int(input("Enter the element : "))
        List.append(Value)

    
    search = int(input("Enter elements to search : "))
    Count = 0
    for i in List:
        if(i == search):
            Count = Count + 1
    return Count
        
Ans = Search()
print("Element has appeared ",Ans," times.")
