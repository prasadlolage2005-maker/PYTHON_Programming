def Cube(No):
    Result  = 0
    Result = No * No * No
    return Result

def main():
    Value = int(input("Enter Number"))

    Ans = Cube(Value)
    print("Cube is : ",Ans)

if __name__ == "__main__":
    main()