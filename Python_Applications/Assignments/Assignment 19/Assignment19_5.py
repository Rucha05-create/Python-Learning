from functools import reduce

def Prime(No):
    if(No <= 1):
        return False

    for i in range(2,No):
        if(No % i == 0):
            return False
    
    return True

def Multiply(No):
    return No * 2

def Maximum(No1,No2):
    return No1 if No1 > No2 else No2
           
def main():
    No = int(input("Enter how many elements you want in list : "))

    Data = []
    Values = input("Enter the elements : ").split()
    for i in Values:
        Data.append(int(i))
        

    print("The list is : ",Data)

    FData = list(filter(Prime,Data))
    print("Data after filter : ",FData)

    MData = list(map(Multiply,FData))
    print("Data after map : ",MData)

    RData = reduce(Maximum,MData)
    print("Data after reducing : ",RData)
    


if __name__ == "__main__":
    main()