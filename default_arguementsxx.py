def Area(Pi=3.14,Radius): #default arguement should be declared at the end (error)
    Result = None
    Result = Pi*Radius*Radius
    return Result
    

def main():
    Ans = Area(10.5) 
    print(Ans)

    Ans = Area(10.5,7.5) 
    print(Ans)

    Ans = Area(Pi=7.5,Radius=10.5) 
    print(Ans)


if __name__ == "__main__":
    main()
