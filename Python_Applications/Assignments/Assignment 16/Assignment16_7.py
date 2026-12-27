def Divisible():
    No = int(input("Enter the number : "))
    
    if(No % 5 == 0):
        return True
    else:
        return False

Ans = Divisible()
print(Ans)