import time
import multiprocessing

def SumEven(No):
    Sum = 0
    print("SumEven Thread Started")
    for i in range(2,No,2):
        Sum = Sum + i
    
    print("Sum of Even Elements : ",Sum)
    
def SumOdd(No):
    print("SumOdd Thread Started")
    Sum = 0
    for i in range(1,No,2):
        Sum = Sum + i

    print("Sum of Odd Elements : ",Sum)
    
def main():
    print("main thread started...")
    start_time = time.perf_counter()

    t1 = multiprocessing.Process(target=SumEven,args=(9000000,))
    t2 = multiprocessing.Process(target=SumOdd,args=(9000000,))

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    end_time = time.perf_counter()

    print(f"Time required : {end_time-start_time:.4f}") # f after print means we want formatted text
    # .4f means just diplay first for decimal numbers 

    print("main thread terminated...")

if __name__  == "__main__":
    main()