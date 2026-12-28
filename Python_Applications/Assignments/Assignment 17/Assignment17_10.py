def Count():
    No = int(input("Enter the number : "))

    Count = 0
    while(No != 0):
        Digit = No % 10
        Count = Count + Digit
        No = No // 10

    print("Addition of digits is : ", Count)

Count()