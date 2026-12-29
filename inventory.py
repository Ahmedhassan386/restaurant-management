import json
import os

PATH = os.path.join(os.path.dirname(__file__), "data", "stock.json")

stock = {}

if os.path.exists(PATH):
    with open(PATH) as file:
        stock = json.load(file)


def show_stock():
    if not stock:
        print("Stock khali hai.")
        return

    print("\n--- STOCK ---")
    for item, qty in stock.items():
        alert = "  (KAM HAI!)" if qty < 5 else ""
        print(item, "-", qty, alert)


def update_stock():
    name = input("Cheez ka naam: ").strip().title()
    qty = input("Ab kitna stock hai: ").strip()

    if not name or not qty.isdecimal():
        print("Naam ya number ghalat hai.")
        return

    stock[name] = int(qty)
    with open(PATH, "w") as file:
        json.dump(stock, file)
    print("Stock save ho gaya.")