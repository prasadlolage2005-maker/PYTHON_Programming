def CountDigit(No):
    iCount = 0

    if(No == 0):
        return -1
    if(No < 0):
        No = -No

    while(No != 0):
        No = No // 10
        iCount = iCount + 1
    return iCount

def main():
    Value = int(input("Enter Number : "))
    Ans = CountDigit(Value)
    print("Number of Digits Are ",Ans)

if __name__ == "__main__":
    main()