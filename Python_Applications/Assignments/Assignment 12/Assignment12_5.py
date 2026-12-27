def ReverseSequence(Value):
    Result = []
    if(Value<1):
        return False
    else:
        for i in range(Value,1,-1):
            Result.append(i)
    return Result

def main():
    No = int(input("Enter the number : "))

    Ans = ReverseSequence(No)
    print("Sequence is : ",Ans)

if __name__ == "__main__":
    main()