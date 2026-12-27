Largest = lambda Value1,Value2,Value3 : Value1 if (Value1 > Value2 and Value1 > Value3) else (Value2 if Value2 > Value3 else Value3)

def main():
    No1 = int(input("Enter the first number : "))
    No2 = int(input("Enter the second number : "))
    No3 = int(input("Enter the third number : "))

    Ans = Largest(No1,No2,No3)
    print("Largest is : ",Ans)

if __name__ == "__main__":
    main()