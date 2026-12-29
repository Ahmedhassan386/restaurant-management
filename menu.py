import json
import os

PATH = os.path.join(os.path.dirname(__file__), "data", "menu.json")

menu = {"Burger": 350, "Pizza": 900, "Chai": 80}

if os.path.exists(PATH):
    with open(PATH) as file:
        menu = json.load(file)


def show_menu():
    print("\n--- MENU ---")
    for item, price in menu.items():
        print(item, "- Rs", price)


def add_item():
    name = input("Item ka naam: ").strip().title()
    price = input("Price: ").strip()

    if not name or not price.isdecimal() or int(price) == 0:
        print("Naam ya price ghalat hai.")
        return

    menu[name] = int(price)
    with open(PATH, "w") as file:
        json.dump(menu, file, indent=4)
    print(name, "menu mein save ho gaya.")



    

def delete_item():
    show_menu()
    name = input("Kis item ko delete karna hai: ").strip().title()

    if name not in menu:
        print("Ye item menu mein nahi hai.")
        return

    del menu[name]
    with open(PATH, "w") as file:
        json.dump(menu, file, indent=4)
    print(name, "delete ho gaya.")