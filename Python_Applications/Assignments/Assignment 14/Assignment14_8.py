Add = lambda Value1,Value2 : Value1 + Value2
        
def main():
    No1 = int(input("Enter the first number : "))
    No2 = int(input("Enter the second number : "))

    Ans = Add(No1,No2)
    print("Addition is : ",Ans)

if __name__ == "__main__":
    main()