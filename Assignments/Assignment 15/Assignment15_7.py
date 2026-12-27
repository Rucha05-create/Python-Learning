StringLength = lambda No: len(No)>5
       
def main():
    Data = ["Python","Soft","Marvellous","Add","Infosystems","And"]
    print("Input Data : ",Data)

    FData = list(filter(StringLength,Data))
    print("String length greater than 5 are : ",FData)

if __name__ == "__main__":
    main()