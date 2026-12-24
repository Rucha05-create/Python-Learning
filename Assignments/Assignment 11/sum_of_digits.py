def Sum(Value):
    Result = 0
    while(Value!=0):
        Digit = Value % 10
        Result = Result + Digit
        Value = Value // 10
    return Result

def main():
    No = int(input("Enter the number : "))

    Ans = Sum(No)
    print("Sum of digits is : ",Ans)


if __name__ == "__main__":
    main()