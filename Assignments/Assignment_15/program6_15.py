from functools import reduce

Minimum = lambda No1,No2 : No1 if(No1 < No2) else No2 

def main():

    Size = int(input("Enter Number of Elements You Want : "))
    
    Numbers = []

    for i in range(Size):
        No = int(input("Enter NUmber : "))
        Numbers.append(No)

    Result = reduce(Minimum,Numbers)
    print("Minimum is : ",Result)

if __name__ == "__main__":
    main()

