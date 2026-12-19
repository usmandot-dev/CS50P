
# This is the main function that controls the program.
def main():
    full_name=input("Enter your full name: ").strip().title()
    food_price=float(input("Enter the price of your food: "))
    drink_price=float(input("Enter the price of your drink: "))
    qnty_food=int(input("Enter quantity of food items: "))
    qnty_drink=int(input("Enter quantity of drink items: "))
    subtotal=calculate_total(food_price,drink_price,qnty_food,qnty_drink)
    disscount=calculate_discount(subtotal)
    final_amount=subtotal-disscount
    print_receipt(full_name,qnty_food,food_price,qnty_drink,drink_price,subtotal,disscount,final_amount)


# This function calculated the total amount
def calculate_total(food_price,drink_price,qnty_food,qnty_drink):
    return food_price*qnty_food + drink_price*qnty_drink
    
# This function calculated the disscount amount
def calculate_discount(subtotal):
    return subtotal*0.10

# This function prints the recipt of the customer
def print_receipt(full_name,qnty_food,food_price,qnty_drink,drink_price,subtotal,disscount,final_amount):
    print("_____________________________________________________")
    print("Café name: The Python Café")
    print("_____________________________________________________")
    print(f"Customer: {full_name}")
    print("Item                     Amount")
    print(f"Food (x{qnty_food})                ${food_price*qnty_food:,.2f}")
    print(f"Drinks (x{qnty_drink})                 ${drink_price*qnty_drink:,.2f}")
    print(f"Subtotal                 ${subtotal:,.2f}")
    print(f"Discount (10%)                 -${disscount:,.2f}")
    print("_____________________________________________________")
    print(f"Final Total                 ${final_amount:,.2f}")
    print("_____________________________________________________")
    print("Thank you for visiting!")
    

main()