def Prime(Value):
    if(Value<= 1):
        return False
    else:
        for i in range(2,Value):
            if(Value % i == 0):
                return False
        return True
       

def main():
    No = int(input("Enter the number : "))

    Ans = Prime(No)
    if(Ans == True):
        print("Yes, Number is prime.")
    else:
        print("No, Number is not prime.")

if __name__ == "__main__":
    main() 