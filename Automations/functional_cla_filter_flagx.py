#python Demo.py --h
#python Demo.py --u
#python_demo.py 21 7

import sys
def main():
    if(len(sys.argv) == 1):
        print("Unable to procced")
        print("Use --h for getting help")
        print("Use --u for getting usage of automation script")
        return

    if(len(sys.argv) == 2):
        if(sys.argv[1] == "--h" or sys.argv[1] == "--H"):
            print("For division enter two numbers seperated by space")
            print("Example: python {sys.argv[0]} 21 7")
            return
        
        elif(sys.argv[1] == "--u" or sys.argv[1] == "--U"):
            print(f"Example: python {sys.argv[0]} 21 7")
            print("Type : Any interger")
            print("Type : Any interger")
            return
        
        else:
            print("Invalid Flag. Use either '--h' or '--u' ")

    if(len(sys.argv) != 3):
        print("Invalid number of arguemets")
        return


    print("-"*40)
    print("--------Marvellous Infosystems--------")
    print("-"*40)
    No1 = int(sys.argv[1])
    No2 = int(sys.argv[2])
    

    Ans = No1 / No2
    print("Division is : ",Ans)

    print("-"*40)
    print("--------------Thank You---------------")
    print("-"*40)

if __name__ == "__main__":
    main()