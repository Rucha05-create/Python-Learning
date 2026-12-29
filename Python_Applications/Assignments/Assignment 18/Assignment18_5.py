
from MarvellousNum import ChkPrime

def ListPrime():
    No = int(input("Enter number of elements : "))

    Values = []

    for i in range(No):
        Value = int(input("Enter the elements : "))
        Values.append(Value)

    Result = 0

    for i in Values:
        Ans = ChkPrime(i)

        if Ans == True:
            Result = Result + i

    return Result


Ans = ListPrime()
print("Addition of all prime numbers is : ", Ans)
