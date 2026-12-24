def Squre(No):
    Result  = 0
    Result = No * No
    return Result

def main():
    Value = int(input("Enter Number"))

    Ans = Squre(Value)
    print("Squre Root is : ",Ans)

if __name__ == "__main__":
    main()