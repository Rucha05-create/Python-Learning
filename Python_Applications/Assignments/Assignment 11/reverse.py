def Reverse(Value):
    Result = 0

    while(Value != 0):
        Digit = Value % 10
        Result = (Result * 10) + Digit
        Value = Value // 10
    return Result


def main():
    No = int(input("Enter the number : "))

    Ans = Reverse(No)
    print("Reversed Number is : ",Ans)

if __name__ == "__main__":
    main() 