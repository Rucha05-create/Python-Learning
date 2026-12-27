#serial processing
def Add(A,B):
    Ans = A + B
    print("Addition is : ",Ans)

def Sub(A,B):
    Ans = A - B
    print("Subtraction is : ",Ans)

def main():
    print("main thread started")
    
    Add(10,11)
    Sub(10,11)

    print("main thread terminated")


if __name__ == "__main__":
    main()