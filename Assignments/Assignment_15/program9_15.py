from functools import reduce

Product = lambda No1, No2 : No1*No2

def main():
    Number = []

    Size = int(input("Enter a Number of Elements You Want : "))

    for i in range(Size):
        No = int(input("Enter Number : "))
        Number.append(No)

    Ans = (reduce(Product,Number))
    print("Multiplication of Number is : ",Ans)

if __name__ == "__main__":
    main()