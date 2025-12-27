user_name=input("Enter your name: ")
print("Hello",user_name)
total_price=0
while True:
    product_name=input("Enter product name: ")
    price=int(input("Enter price: "))
    Quantity=int(input("Enter quantity: "))
    total_price = total_price + price * Quantity
    another=input("Do you want to buy another product? (yes/no): ")
    if another =="no":
        break
print("Total price is: ",total_price)
print("Thanks for using our program ",user_name,"!")


