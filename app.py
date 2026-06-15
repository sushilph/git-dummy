# taco_dispenser_main.py
import time

def welcome_message():
    print("Welcome to the Automated Taco Dispenser 3000!")
    print("Initializing salsa streams...")
    time.sleep(1)

def dispense_taco(taco_type, quantity):
    if quantity <= 0:
        return "Error: You cannot order a negative amount of tacos. Physics won't allow it."
    
    print(f" Dispensing {quantity} {taco_type} taco(s)...")
    time.sleep(2)
    return "Order complete! Enjoy your digital crunch."

if __name__ == "__main__":
    welcome_message()
    # Dummy test run
    receipt = dispense_taco("Spicy Carne Asada", 3)
    print(receipt)