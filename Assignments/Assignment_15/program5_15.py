from functools import reduce

Maximum = lambda No1,No2 : No1 if(No1 > No2) else No2 

def main():

    Size = int(input("Enter Number of Elements You Want : "))
    
    Numbers = []

    for i in range(Size):
        No = int(input("Enter NUmber : "))
        Numbers.append(No)

    Result = reduce(Maximum,Numbers)
    print("Maximum is : ",Result)

if __name__ == "__main__":
    main()

