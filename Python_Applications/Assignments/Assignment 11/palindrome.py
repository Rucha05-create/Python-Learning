def Palindrome(Value):
    Result = 0

    while(Value != 0):
        Digit = Value % 10
        Result = (Result * 10) + Digit
        Value = Value // 10
    return Result

def main():
    No = int(input("Enter the number : "))

    Ans = Palindrome(No)
    if (Ans == No):
        print("Number is palindrome")
    else: 
        print("Number is not palindrome")

if __name__ == "__main__":
    main() 