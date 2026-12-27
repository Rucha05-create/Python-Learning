EvenCount = lambda No: (No % 2 == 0) 
       
def main():
    Data = [1,2,3,4,5,6,7,8,9,10]
    print("Input Data : ",Data)

    FData = list(filter(EvenCount,Data))
    print("Data after filtering : ",FData)
    print("Count of even elements : ",len(FData))

if __name__ == "__main__":
    main()