def Addition(No1,No2):
    Result = 0
    Result = No1 + No2 #business logic
    return Result 

def Subtraction(No1,No2):
    Result = 0
    Result = No1 - No2 #business logic
    return Result 

def main():
    Value1 = int(input("Enter first number : "))
    Value2 = int(input("Enter second number : "))

    Ans = Addition(Value1,Value2) #business logic
    print("Addition is ",Ans)

    Ans = Subtraction(Value1,Value2) #business logic
    print("Subtraction is ",Ans)

if __name__ == "__main__":
    main()
