from Arithematic import *

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))

    Ans=Add(No1,No2)
    print("Addition is : ",Ans)

    Ans=Sub(No1,No2)
    print("Subtraction is : ",Ans)

    Ans=Mul(No1,No2)
    print("Multiplication is : ",Ans)

    Ans=Div(No1,No2)
    print("Division is : ",Ans)

if __name__ == "__main__":
    main()