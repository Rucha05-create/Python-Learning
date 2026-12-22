import marvellous_list

def main():
    Data = [] #Data = list() we can declare like this also
    
    size = int(input("Enter number of elements : "))

    print("Please enter the elements")
    
    for i in range(size):
        No = int(input())
        Data.append(No)

    Answer = marvellous_list.Summation(Data)
    print("Summation is : ",Answer)

if __name__ == "__main__":
    main()
