Odd = lambda No : No % 2 != 0

def main():
    Numbers = []

    Size = int(input(("Enter Number of Elements You Want ")))

    for i in range(Size):
        No = int(input("Enter Numbers "))
        Numbers.append(No)

    Result = list(filter(Odd,Numbers))
    print("Odd Numbers is : ",Result)

if __name__ == "__main__":
    main()