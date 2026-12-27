def Square():

    

def main():
    Data = list(int(input("Enter the numbers : ")))

    MData = (map(Square,Data))
    print("Numbers after squaring : ",MData)

if __name__ == "__main__":
    main()