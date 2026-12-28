def Count():
    No = int(input("Enter the number : "))

    Count = 0
    while(No != 0):
        No = No // 10
        Count = Count + 1
    print(Count)

Count()