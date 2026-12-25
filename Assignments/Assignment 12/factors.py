def Factors(Value):
    Result = []
    for i in range(1,Value+1):
        if(Value % i == 0):
            Result.append(i)
    return Result
            
def main():
    No = int(input("Enter number : "))

    Ans = Factors(No)
    print("Factors are : ",Ans)

if __name__ == "__main__":
    main()
