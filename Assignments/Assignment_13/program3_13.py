def ChkPerfect(No):
    Sum = 0
    if(No <= 1):
        return False
    
    for i in range(1,No):
        if(No % i == 0):
            Sum = Sum + i

    if(No == Sum):
        return True
    else:
        return False
        

def main():
    Value1 = int(input("Enter Number"))

    Ans = ChkPerfect(Value1)
    if(Ans == True):
        print("Number is Perfect")
    else:
        print("Number is Not Perfect")

if __name__ == "__main__":
    main()