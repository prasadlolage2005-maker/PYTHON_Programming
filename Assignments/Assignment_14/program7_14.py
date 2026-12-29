Divisible = lambda No : (No % 5 == 0)

def main():
    Value1 = int(input("Enter Number"))

    Ans = Divisible(Value1)
    print(Ans)
   
if __name__ == "__main__":
    main()