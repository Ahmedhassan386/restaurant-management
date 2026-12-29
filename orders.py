import os
from datetime import datetime


from menu import menu, show_menu


def take_order():
    total = 0
    bill = []
    while True:
        show_menu()
        item = input("Item ka naam (bill ke liye 0): ").strip().title()

        if item == "0":
            break
        if item not in menu:
            print("Ye item menu mein nahi hai.")
            continue

        qty = input("Quantity: ")
        if not qty.isdecimal():
            print("Sirf number likhein.")
            continue

        amount = menu[item] * int(qty)
        total += amount
        bill.append(f"{item} x {qty} = Rs {amount}")
        print(item, "add ho gaya.")

    print("\n--- BILL ---")
    for line in bill:
        print(line)
    print("Total bill: Rs", total)

  
    
    
    if total > 0:
        folder = os.path.join(os.path.dirname(__file__), "data")
        path = os.path.join(folder, "sales.txt")
        with open(path, "a") as file:
            file.write(f"{datetime.now():%Y-%m-%d %H:%M} | Total: Rs {total}\n")
        print("Bill save ho gaya.")  