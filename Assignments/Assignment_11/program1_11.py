def chkPrime(No):
    i = 0
    iCnt = 0

    if(No <= 1):
        return False
    
    for i in range(1,No+1):
        if(No % i == 0):
            iCnt = iCnt + 1

    if(iCnt == 2):
        return True
    else:
        return False
            
def main():
    Value = int(input("Enter Number : "))
    Ans = chkPrime(Value)
    if(Ans == True):
        print("Number is Prime")
    else:
        print("Number is Not Prime")

if __name__ == "__main__":
    main()
