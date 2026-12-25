def Area(Radius,PI = 3.14):
    Area = 0

    Area = PI * Radius*Radius
    return Area

def main():
    Value1 = float(input("Enter Radius"))

    Ans = Area(Value1)
    print("Area of Circle is :",Ans)

if __name__ == "__main__":
    main()