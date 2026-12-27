def Addition(Value1,Value2):
    return Value1 + Value2

def Subtraction(Value1,Value2):
    return Value1 - Value2

def Multiplication(Value1,Value2):
    return Value1 * Value2

def Division(Value1,Value2):
    return Value1 / Value2

def main():
    No1 =int(input("Enter the first number :"))
    No2 =int(input("Enter the second number :"))

    Ans = Addition(No1,No2)
    print("Addition is : ",Ans)

    Ans = Subtraction(No1,No2)
    print("Subtraction is : ",Ans)

    Ans = Multiplication(No1,No2)
    print("Multiplication is : ",Ans)

    Ans = Division(No1,No2)
    print("Division is : ",Ans)
    

if __name__ == "__main__":
    main()