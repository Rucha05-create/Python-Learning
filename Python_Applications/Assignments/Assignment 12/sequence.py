def Sequence(Value):
    Result = []
    if(Value<1):
        return False
    else:
        for i in range(1,Value+1):
            Result.append(i)
    return Result

def main():
    No = int(input("Enter the number : "))

    Ans = Sequence(No)
    print("Sequence is : ",Ans)

if __name__ == "__main__":
    main()