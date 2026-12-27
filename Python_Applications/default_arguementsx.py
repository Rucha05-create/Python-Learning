def Area(Radius,Pi=3.14): #default arguement of Pi is passed
    Result = None
    Result = Pi*Radius*Radius
    return Result
    

def main():
    Ans = Area(10.5) #default Pi value will be used
    print(Ans)

    Ans = Area(10.5,7.5) #positional
    print(Ans)

    Ans = Area(Pi=7.5,Radius=10.5) #keyword
    print(Ans)


if __name__ == "__main__":
    main()
