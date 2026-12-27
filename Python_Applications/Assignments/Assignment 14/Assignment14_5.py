Even = lambda Value1,Value2 : Value1 if(Value1 % 2 == 0) else Value2
        
def main():
    No1 = int(input("Enter the first number : "))
    No2 = int(input("Enter the second number : "))

    Ans = Even(No1,No2)
    print("Even is : ",Ans)

if __name__ == "__main__":
    main()