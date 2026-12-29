Divisible = lambda No : No % 3 == 0 and No % 5 == 0

def main():
    Number = []

    Size = int(input("Enetr a Number of Elements You Want : "))

    for i in range(Size):
        No = int(input("Enter Number : "))
        Number.append(No)

    Ans = list(filter(Divisible,Number))
    print("Number which are divisible by 3 and 5 : ",Ans)

if __name__ == "__main__":
    main()