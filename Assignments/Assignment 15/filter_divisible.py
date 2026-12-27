Divisible = lambda No: (No % 3 == 0) and (No % 5 == 0)
       
def main():
    Data = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
    print("Input Data : ",Data)

    FData = list(filter(Divisible,Data))
    print("Numbers divisible by 3 and 5 : ",FData)

if __name__ == "__main__":
    main()