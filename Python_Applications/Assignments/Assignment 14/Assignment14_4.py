Minimum = lambda Value1,Value2 : Value1 if(Value1<Value2) else Value2
        
def main():
    No1 = int(input("Enter the first number : "))
    No2 = int(input("Enter the second number : "))

    Ans = Minimum(No1,No2)
    print("Minimum is : ",Ans)

if __name__ == "__main__":
    main()