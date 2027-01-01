Age = int(input("Enter Age : "))

if((Age >= 0) and (Age <= 10)):
    print("Tickeit Price : Free")
elif((Age >= 11) and (Age <= 40)):
    print("Tickeit is : 1000")
elif((Age >= 41) and (Age <= 65)):
    print("Tickeit is : 700")   
else:
    print("Tickeit is : 500")