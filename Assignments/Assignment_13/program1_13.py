def Area(Width,Length):
    Area = 0

    Area = Width * Length
    return Area

def main():
    Value1 = int(input("Enter Length"))
    Value2 = int(input("Enter Width"))

    Ans = Area(Value1,Value2)
    print("Area of Rectangle is :",Ans)

if __name__ == "__main__":
    main()
