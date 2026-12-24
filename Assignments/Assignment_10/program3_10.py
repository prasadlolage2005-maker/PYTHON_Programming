def Factorial(No):
    fact = 1
    for i in range(1,No+1):
        fact = fact * i
    return fact

def main():
    Value = int(input("Enter Number : "))
    Ans = Factorial(Value)
    print("factorial is : ",Ans)

if __name__ == "__main__":
    main()