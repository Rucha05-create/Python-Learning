def Vowel(Letter):
    if((Letter == "a") or (Letter == "A") or 
        (Letter == "e") or (Letter == "E") or 
        (Letter == "i") or (Letter =="I") or
        (Letter =="o") or (Letter == "O") or
        (Letter =="u") or (Letter =="U")):
        return True
    else: 
        return False


def main():
    Alphabet =input("Enter the character :")

    Ans = Vowel(Alphabet)
    if(Ans == True):
        print("Vowel")
    else:
        print("Not Vowel")

if __name__ == "__main__":
    main()