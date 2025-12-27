def calc():
    num_1=float(input("Enter the first number: "))           # you can replace float() with int() , it's the same
    num_2=float(input("Enter the second number: "))
    operator=input("Choose an operator (+)(-)(*)(/):  ")
    if operator=="+":
        print(num_1+num_2)
    elif operator=="-":
        print(num_1-num_2)
    elif operator=="*":
        print(num_1*num_2)
    elif operator=="/":
        if num_2==0:
            print("Error!! , Diviation by zero is not allowed")
        else:
            print(num_1/num_2)
    else:
        print("Please enter a valid operator")


calc()

again=input("Do you want to Do another operation? (yes/no): ")
if again.lower() =="yes":
    calc()
else:
    print("Thank you for using our program")


