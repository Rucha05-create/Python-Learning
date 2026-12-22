def MultiplicationTable(Value):
    for i in range(1,11):
        print(Value," X ",i," = ",Value*i)

def main():
    No = int(input("Enter the number : "))
    MultiplicationTable(No)
    

if __name__ == "__main__":
    main()
