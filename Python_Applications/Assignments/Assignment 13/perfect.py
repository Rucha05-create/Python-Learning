def Perfect(Value):
    Result = 0

    for i in range(1, Value):
        if (Value % i == 0):
            Result = Result + i

    return Result


def main():
    No = int(input("Enter the number : "))

    Ans = Perfect(No)

    if (Ans == No):
        print("The number is perfect.")
    else:
        print("The number is not perfect.")


if __name__ == "__main__":
    main()