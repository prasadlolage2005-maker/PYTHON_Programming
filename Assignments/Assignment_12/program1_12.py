def chkVowel(ch):
    if(ch == 'a' or ch == 'e' or ch == 'i' or ch == 'o' or ch == 'u' or ch == 'A' or ch == 'E' or ch == 'I' or ch == 'O' or ch == 'U'):
        return True
    else:
        return False

def main():
    char = (input("Enter A character"))

    Ans = chkVowel(char)
    if(Ans == True):
        print("Charcter is Vowel")
    else:
        print("charcter is Consonant")

if __name__ == "__main__":
    main()
