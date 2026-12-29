from functools import reduce

Addition  = lambda No1,No2 : No1 + No2 

def main():
    Numbers = []

    Size = int(input("Enter Number of Elements you Want : "))

    for i in range(Size):
        No = int(input("Enter Number : "))
        Numbers.append(No)

    Result = reduce(Addition,Numbers)
    print("Addition is : ",Result)

if __name__ == "__main__":
    main()