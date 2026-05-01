# Building a vending machine (clear mental model)

# A machine that:

# - Displays items
# - Accepts user choice [Accept input. Validate it. Reject invalid choices]
# - Takes money [Ask: “Insert money”. Convert input to number. Compare with price]
# - Makes decisions [Enough money → dispense. Not enough → reject]
# - Updates internal state
# - Loops


def  vendy():
    print("Welcome to Vendy!")
    display_items()
    cart = get_item()
    total = total_price(cart)
    payment(total)
    
    
    
        
# The machine will display available items and their prices

items = [
    {"name": "Soda", "price": 1.50, "stock": 6},
    {"name": "Chips", "price": 1.00, "stock": 10},
    {"name": "Candy", "price": 0.75, "stock": 20},
    {"name": "Water", "price": 1.00, "stock": 15},
    {"name": "Pie", "price": 2.00, "stock": 5}
]


def display_items():
    print("Available items: \n")
    # Tabular format
    print(f"{'Name':<8} {'Price':<8} {'Stock':<5}")
    print("-" * 25)


    for item in items:
        name = item["name"]
        price = item["price"]
        stock = item["stock"]
        print(f"{name:<8} ${price:<8} {stock:<5}")
    
    

# User will be asked to select an item
def get_item():
    print("Select an item from the available options")
    cart = []
    
    while True:
        select = input("Please what would you like to purchase: ").strip().lower()
        if select == "done":
            print("Thank you for using Vendy! Enjoy your purchase")
            break
        for item in items:
            if select.strip().lower() == item["name"].lower():
                print(f"{item['name']} has been added to your cart and the price is ${item['price']}.")
                cart.append(item)
                break
        else:
            print("Sorry, item not available.")
            

    return cart

# User will be asked to insert money
def payment(total):
    print(f"Your total price is ${total}.")
    trials = 3
    while trials > 0:
        money = float(input("Insert your money for purchase: "))
        
        if money == total:
            print("Purchase successful! Thank you for using Vendy.")
            return
        else: 
            trials -= 1
            print("Money is insufficient. Try again.")
            
    print("Purchase cancelled due to insuffienct funds.")
            

            

# Machine calculates total price of multiple items
def total_price(cart):
    
    total = 0
    for item in cart:
        total += item['price']
    return total

            
            
                    
            
vendy()
