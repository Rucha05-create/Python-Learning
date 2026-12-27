def Summation(values):
    print("Values from Summation function : ",values)

def main():
    Data = [] #Data = list() we can declare like this also
    
    size = int(input("Enter number of elements : "))

    print("Please enter the elements")
    
    for i in range(size):
        No = int(input())
        Data.append(No)

    Summation(Data)

if __name__ == "__main__":
    main()
