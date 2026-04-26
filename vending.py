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
    
    

# The machine will display available items and their prices
# Users will be asked to select an item

def display_items():
    items = {
        "soda": {"name": "Soda", "price": 1.50, "stock": 6},
        "chips": {"name": "Chips", "price": 1.00, "stock": 10},
        "candy": {"name": "Candy", "price": 0.75, "stock": 20},
        "water": {"name": "Water", "price": 1.00, "stock": 15},
        "pie": {"name": "Pie", "price": 2.00, "stock": 5}
    }
    
    
    selected_items = []
    while True:
        print("\n These are the available items: ")
        for item in items:
            print(f"{item['name']}: ${item['price']}:")
            
            select = input("Please what would you like to buy: ").strip().lower()
            if select == "done":
                print("Thank you for your purchase!")
                break
            elif select in selected_items:
                selected_items.append([select])
                print(f"You have selected {select}.")
            else:
                print(f"Sorry, we do not have {select} available.")
                
 
# User will be asked to insert money
# Machine will check if inserted money is enough for item
# If enough, mahcine will dispense item and update stock
# If not enough, machine will not dispense item and will ask for more money or cancel purchase
               
def payment():
    print("Please insert your money for purchase.")
    
    
    
    
    
vending_machine()