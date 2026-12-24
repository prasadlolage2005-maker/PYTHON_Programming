def Divisible(No):
    if((No % 3 == 0) and (No % 5 == 0)):
        return True
    else:
        False

def main():
    Value = int(input("Enter Number"))
    Ans = Divisible(Value)

    if(Ans == True):
        print("Number is Divisible by 3 and 5")
    else:
        print("Number is Not Divisible by 3 and 5")

if __name__ == "__main__":
    main()