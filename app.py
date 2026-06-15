# taco_dispenser_main.py
import time

def welcome_message():
    print("Welcome to the Automated Taco Dispenser 3000!")
    print("Initializing salsa streams...")
    time.sleep(1)

def dispense_taco(taco_type, quantity, is_vip=False):
    if quantity <= 0:
        return "Error: You cannot order a negative amount of tacos."
    
    # New Loyalty Feature
    price_per_taco = 500  # RS
    total_cost = price_per_taco * quantity
    
    if is_vip:
        total_cost = total_cost * 0.9 # 10% VIP discount
        print("✨ VIP Member Detected! Applying 10% discount. ✨")
        
    print(f" Dispensing {quantity} {taco_type} taco(s)... Total: RS {total_cost}")
    time.sleep(2)
    return "Order complete! Enjoy your digital crunch."

if __name__ == "__main__":
    welcome_message()
    # Testing our new VIP loyalty feature
    receipt = dispense_taco("Spicy Carne Asada", 3, is_vip=True)
    print(receipt)