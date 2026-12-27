def Binary(Value):
    return bin(Value)


def main():
    No = int(input("Enter the number : "))

    Ans = Binary(No)
    print("Binary equivalent is : ", Ans)


if __name__ == "__main__":
    main()