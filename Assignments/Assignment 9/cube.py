def Cube(Value):
    Result = 0
    Result = Value * Value * Value
    return Result


def main():
    No = int(input("Enter the number : "))

    Ans = Cube(No)
    print("Cube is : ",Ans)

if __name__ == "__main__":
    main()