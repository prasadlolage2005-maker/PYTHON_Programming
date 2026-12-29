Odd = lambda No : (No % 2 != 0)

def main():
    Value1 = int(input("Enter Number"))

    Ans = Odd(Value1)
    print(Ans)
   
if __name__ == "__main__":
    main()