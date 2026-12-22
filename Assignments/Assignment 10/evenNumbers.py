def evenNumbers(Value):
    Result = []
    for i in range(1,Value+1):
        if(i % 2 == 0):
            Result.append(i)
    return Result

def main():
    No = int(input("Enter the number : "))

    Ans = evenNumbers(No)
    print("Even Numbers are : ",Ans)

if __name__ == "__main__":
    main()