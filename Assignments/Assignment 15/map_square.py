Square = lambda No: (No ** 2)

def main():
    Data = [1,2,3,4,5,6,7,8,9,10]
    print("Input Data is : ",Data)

    MData = list((map(Square,Data)))
    print("Numbers after squaring : ",MData)

if __name__ == "__main__":
    main()