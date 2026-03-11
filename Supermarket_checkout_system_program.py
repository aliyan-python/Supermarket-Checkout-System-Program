# Supermarket Checkout System
# Objective: This program simulates a supermarket checkout system, The user selects items and enters quantities, and the program calculates the total bill.

print("Welcome To Supermarket Checkout System")
print("Available Items:")
print("1. Bread - 200")
print("2. Frozen Food - 500")
print("3. Butter - 600")
print("4. Dry Fruits - 800")
print("5. Cheese - 100")

total_bill = 0
choice = "y"

while choice == "y":

    item = int(input("Enter Item Number:"))

    if item == 1:
        price = 200
        print("Item Selected: Bread")

    elif item == 2:
        price = 500
        print("Item Selected: Frozen Food")

    elif item == 3:
        price = 600
        print("Item Selected: Butter")

    elif item == 4:
        price = 800
        print("Item Selected: Dry Fruits")

    elif item == 5:
        price = 100
        print("Item Selected: Cheese")

    quantity = int(input("Enter Item Quantity:"))

    cost = price * quantity
    total_bill = total_bill + cost

    print("Cost For This Item:", cost)

    choice = input("Add more items? (y/n): ")

print("Total Bill:", total_bill)
print("Thank you for shopping")
