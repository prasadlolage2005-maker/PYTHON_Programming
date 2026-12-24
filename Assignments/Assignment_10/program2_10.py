def Summation(No):
    Sum = 0
    for i in range(1,No+1):
        Sum = Sum + i
    return Sum

def main():
    Value = int(input("Enter Number : "))
    Ans = Summation(Value)
    print("Summmation is : ",Ans)

if __name__ == "__main__":
    main()