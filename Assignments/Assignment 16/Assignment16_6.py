def NumType():
    No = int(input("Enter the number : "))

    if(No == 0):
        print("Number is Zero.")
    elif (No > 0):
        print("Number is Positive.")
    else:
        print("Number is Negative.")
    
NumType()