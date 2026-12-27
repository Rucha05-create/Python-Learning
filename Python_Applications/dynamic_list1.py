def main():
    Data = [] #Data = list() we can declare like this also
    
    size = int(input("Enter number of elements : "))

    print("Please enter the elements")
    
    for i in range(size):
        No = int(input())
        Data.append(No)

    print("User Entered : ",Data)



if __name__ == "__main__":
    main()
