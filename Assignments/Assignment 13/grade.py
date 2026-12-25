def Grade(Value):
    if(Value>=75):
        return "Distinction"
    elif(Value>=60):
        return "First Class"
    elif(Value>=50):
        return "Second Class"
    else:
        return "Fail"

def main():
    Marks = int(input("Enter Marks : "))

    Ans = Grade(Marks)
    print("Grade is : ",Ans)

if __name__ == "__main__":
    main()

