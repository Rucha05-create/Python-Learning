def Area(Radius,Pi):
    Result = None
    Result = Pi*Radius*Radius
    return Result
    

def main():
    Ans = Area(10.5,3.14) #positional
    print(Ans)

    Ans = Area(Pi=3.14,Radius=10.5) #keyword
    print(Ans)


if __name__ == "__main__":
    main()
