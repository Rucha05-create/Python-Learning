def Square(Value):
    Result = 0
    Result = Value * Value
    return Result


def main():
    No = int(input("Enter the number : "))

    Ans = Square(No)
    print("Square is : ",Ans)

if __name__ == "__main__":
    main()