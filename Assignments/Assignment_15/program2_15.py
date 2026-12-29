Even = lambda No : No % 2 == 0

def main():
    Numbers = []

    Size = int(input("Enter Number of Elements"))

    for i in range(Size):
        No = int(input("Enter Number : "))
        Numbers.append(No)

    Result = list(filter(Even,Numbers))
    print("Even Numbers is : ",Result)

if __name__ == "__main__":
    main()