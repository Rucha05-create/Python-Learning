import time
def SumEven(No):
    Sum = 0
    for i in range(2,No,2):
        Sum = Sum + i
    
    print("Sum of Even Elements : ",Sum)
    
def SumOdd(No):
    Sum = 0
    for i in range(1,No,2):
        Sum = Sum + i

    print("Sum of Odd Elements : ",Sum)
    
def main():
    start_time = time.perf_counter()
    SumEven(9000000)
    SumOdd(90000000)
    end_time = time.perf_counter()

    print(f"Time required : {end_time-start_time:.4f}")

if __name__  == "__main__":
    main()