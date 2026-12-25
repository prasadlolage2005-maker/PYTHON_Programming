def Palindrome(No):
    Digit = 0
    Reverse = 0

    if(No == 0):
        return -1
    
    if(No < 0):
        No = -No

    Temp = No
        
    while(No != 0):
        Digit = No % 10
        Reverse = (Reverse*10) + Digit
        No = No // 10
    if (Reverse == Temp):
        return True
    else:
        return False;

def main():
    Value = int(input("Enter Number : "))
    Ans = Palindrome(Value)
    if(Ans == True):
        print("it is a Palindrome")
    else:
        print("it is not a Palindrome")

if __name__ == "__main__":
    main()