def Count(Value):
    count = 0

    if(Value == 0):
        return 1

    while(Value!=0):
        Value = Value // 10
        count = count + 1
    return count
            
def main():
    No = int(input("Enter the number : "))

    Ans = Count(No)
    print("NUmber of digits are : ",Ans)

if __name__ == "__main__":
    main()