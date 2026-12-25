def SumDigit(No):
    Sum = 0
    Digit = 0

    if(No == 0):
        return -1
    if(No < 0):
        No = -No
        
    while(No != 0):
        Digit = No % 10
        Sum =  Sum + Digit
        No = No // 10
    return Sum

def main():
    Value = int(input("Enter Number : "))
    Ans = SumDigit(Value)
    print("Sum of Digits Are ",Ans)

if __name__ == "__main__":
    main()