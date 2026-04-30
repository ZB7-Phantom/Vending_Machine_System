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
    selected_item = get_item()
    payment(selected_item)
    
        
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
    
    while True:
        select = input("Please what would you like to purchase: ").strip().lower()
        if select == "done":
            print("Thank you for using Vendy! Enjoy your purchase")
            break
        for item in items:
            if select.strip().lower() == item["name"].lower():
                print(f"{item['name']} has been added to your cart and the price is ${item['price']}.")
                break
        else:
            print("Sorry, item not available.")
            
    return item

# User will be asked to insert money
def payment(item):
    price = item["price"]
    
    while True:
        item_price = int(input("Please insert your money for purchase: "))
        if item_price == price:
            print(f"{item['name']} has been successfully purchased.")
            break
        else:
            print("Insuffient funds! Please enter the correct price.")
            
                    
            
vendy()
