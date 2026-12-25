Odd = lambda Value1,Value2 : Value1 if(Value1 % 2 != 0) else Value2
        
def main():
    No1 = int(input("Enter the first number : "))
    No2 = int(input("Enter the second number : "))

    Ans = Odd(No1,No2)
    print("Odd is : ",Ans)

if __name__ == "__main__":
    main()