# Building a vending machine (clear mental model)

# A machine that:

# - Displays items
# - Accepts user choice [Accept input. Validate it. Reject invalid choices]
# - Takes money [Ask: “Insert money”. Convert input to number. Compare with price]
# - Makes decisions [Enough money → dispense. Not enough → reject]
# - Updates internal state
# - Loops


def vending_machine():
    print("Welcome to the vending machine!")
    print("Select items you want to purchase. Enter 'done' when finished.")
    while True:
        display_items()
        choice = select_item()
        if choice == "done":
            print("Thank you for purchasing from vendy!")
            break
        
        item = get_choice(choice)
        if item is not None:
            print(f"Added {item['name']} to your cart.")
            
        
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
def select_item():
    choice = input("Please select an item by name: ").strip().lower()
    return choice

# User's choice will be validated against available items
def get_choice(choice):
    for item in items:
        if item["name"].lower() == choice:
            print(f"You selected {item['name']}.")
            return item    
    print("Sorry, that item is not available.")
    return None
            
            
vending_machine()