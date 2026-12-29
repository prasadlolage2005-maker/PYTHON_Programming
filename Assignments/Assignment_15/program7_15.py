Length = lambda ch : ch != " "

def main():
    str = input("Enter a String : ")

    Ans = len(list(filter(Length,str)))
    print("Length of the String is : ",Ans)

if __name__ == "__main__":
    main()