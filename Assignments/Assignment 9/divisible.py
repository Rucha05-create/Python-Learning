def Divisibility(Value):
    if((Value % 3 == 0) and (Value % 5 == 0)):
        return True
    else:
        return False

def main():
    No = int(input("Enter the number : "))

    Ans = Divisibility(No)
    if(Ans == True):
        print("Yes,the number is divisible by 3 and 5 both.")
    else:
        print("Nope,the number is not divisible by 3 and 5.")

if __name__ == "__main__":
    main()