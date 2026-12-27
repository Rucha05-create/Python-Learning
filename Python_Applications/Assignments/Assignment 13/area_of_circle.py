def AreaOfCircle(Value1):
    return 3.16 * Value1 * Value1

def main():
    Radius = int(input("Enter radius : "))
    
    Ans = AreaOfCircle(Radius)
    print("Area of Circle : ",Ans)

if __name__ == "__main__":
    main()