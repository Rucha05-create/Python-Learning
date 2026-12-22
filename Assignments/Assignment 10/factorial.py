def Factorial(Value):
    Result = 1
    if(Value<0):
        print("Number is negative")
    else:
        for i in range(Value,0,-1):
            Result = Result * i
    return Result

def main():
    No = int(input("Enter the number : "))

    Ans = Factorial(No)
    print("Factorial is : ",Ans)
    

if __name__ == "__main__":
    main()

