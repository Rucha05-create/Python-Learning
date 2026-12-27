def AreaOfRectangle(Value1,Value2):
    return Value1 * Value2

def main():
    Length = int(input("Enter length : "))
    Width = int(input("Enter width : "))

    Ans = AreaOfRectangle(Length,Width)
    print("Area of Rectangle : ",Ans)

if __name__ == "__main__":
    main()