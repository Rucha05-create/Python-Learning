Divisible = lambda Value : True if(Value % 5 == 0) else False
        
def main():
    No = int(input("Enter the first number : "))
   
    Ans = Divisible(No)
    if(Ans == True):
        print("Number is divisible by 5")
    else:
        print("Number is not divisible by 5")

if __name__ == "__main__":
    main()