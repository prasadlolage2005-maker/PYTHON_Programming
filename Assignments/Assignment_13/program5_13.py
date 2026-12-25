def ChkGrade(No):
    if(No >= 75):
        print("Distinction")
    elif(No >= 60 and No < 75):
        print("First class")
    elif(No >= 50 and No < 60):
        print("Second class")
    elif(No < 50):
        print("Fail")
    else:
        print("Invalid Marks")

def main():
    Value = int(input("Enter Number : "))

    ChkGrade(Value) 

if __name__ == "__main__":
    main()