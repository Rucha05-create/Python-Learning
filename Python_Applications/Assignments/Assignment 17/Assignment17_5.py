def Prime():
    No = int(input("Enter the number : "))

    Ans = False
    for i in range(2,No):
        if(No % i == 0):
            Ans = True

    if(Ans == False):
        print("Number is prime")
    else:
        print("Number is not prime")
            
Prime()