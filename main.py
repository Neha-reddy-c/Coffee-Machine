import art

MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "milk": 0,
            "coffee": 18,
        },
    "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

RESOURCES = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
    "money": 0,
} 

print(art.open)
machine = True

def on():
    print(art.menu)
    order = input("What would you like? ").lower()

    if order == "report":
        for i in RESOURCES:
            print(f"{i}: {RESOURCES[i]}")
        return
    elif order == "off":
        global machine 
        machine = False
        return
    elif order not in MENU:
        print("Please choose something from the MENU.")
        return


    def check_resources(order):
        if MENU[order]["ingredients"]["water"] < RESOURCES["water"] and MENU[order]["ingredients"]["milk"] < RESOURCES["milk"] and MENU[order]["ingredients"]["coffee"] < RESOURCES["coffee"]:
            return True
        else:
            return False

    def collect_money(order):
        due = float(MENU[order]["cost"])
        print(f"Your total is: ${due}")
        print("Enter the number of coins you would like to insert for each:")
        total = (
            float(input("Quarters: ")) * 0.25 +
            float(input("Dimes: ")) * 0.10 +
            float(input("Nickels: ")) * 0.05 +
            float(input("Pennies: ")) * 0.01
        )
        change = total - due
        if total >= due: 
            RESOURCES["water"] -= MENU[order]["ingredients"]["water"]
            RESOURCES["milk"] -= MENU[order]["ingredients"]["milk"]
            RESOURCES["coffee"] -= MENU[order]["ingredients"]["coffee"]
            RESOURCES["money"] += due
            print(f"Here is ${change:.2f} in change. Here is your drink! Have a nice day :)" )
        else:
            print("Not enough money!")



    if check_resources(order) == True:
        collect_money(order)
    else:
        missing = []
        if MENU[order]["ingredients"]["water"] > RESOURCES["water"]:
            missing.append("water")
        if MENU[order]["ingredients"]["milk"] > RESOURCES["milk"]:
            missing.append("milk")
        if MENU[order]["ingredients"]["coffee"] > RESOURCES["coffee"]:
            missing.append("coffee")
        out = ", ".join(missing)
        print(f"Sorry, we do not have enough of {out}")


while machine == True:
    on()

print("We are currently closed! Hope to catch you next time :D")
print(art.close)

