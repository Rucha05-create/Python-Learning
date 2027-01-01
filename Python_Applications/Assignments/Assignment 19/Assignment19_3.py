from functools import reduce

def Greater(No):
    return (No>70) and (No<90)

def Increment(No):
    return No + 10

def Sum(No1,No2):
    return No1 + No2
           
def main():
    No = int(input("Enter how many elements you want in list : "))

    Data = []
    Values = input("Enter the elements : ").split()
    for i in Values:
        Data.append(int(i))
        

    print("The list is : ",Data)

    FData = list(filter(Greater,Data))
    print("Data after filter : ",FData)

    MData = list(map(Increment,FData))
    print("Data after map : ",MData)

    RData = reduce(Sum,MData)
    print("Data after reducing : ",RData)
    


if __name__ == "__main__":
    main()