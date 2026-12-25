def ReverseDigit(No):
    Digit = 0
    Reverse = 0

    if(No == 0):
        return -1
    if(No < 0):
        No = -No
        
    while(No != 0):
        Digit = No % 10
        Reverse = (Reverse*10) + Digit
        No = No // 10
    return Reverse

def main():
    Value = int(input("Enter Number : "))
    Ans = ReverseDigit(Value)
    print("Reverse of Digits Are ",Ans)

if __name__ == "__main__":
    main()