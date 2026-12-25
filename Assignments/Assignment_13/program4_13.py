def Binary(No):
    Digit = 0
    Binary = 0
    i = 1

    while(No != 0):
        Digit = No % 2
        Binary = Binary + (Digit * i)
        No = No // 2
        i = i * 10

    return Binary


def main():
    Value = int(input("Enter Number : "))

    Ans = Binary(Value)

    print("Binary Equivalent is :", Ans)


if __name__ == "__main__":
    main()