import os

from menu import show_menu, add_item, delete_item
from orders import take_order 
from tables import book_table, free_table
from inventory import show_stock, update_stock
from staff import show_staff, add_staff


def show_sales():
    path = os.path.join(os.path.dirname(__file__), "data", "sales.txt")
    if not os.path.exists(path):
        print("Abhi koi sale nahi hui.")
        return

    print("\n--- SALES ---")
    with open(path) as file:
        print(file.read())


while True:
    print("\n=== Restaurant Management System ===")
    print("1. Menu dekhein")
    print("2. Order lein")
    print("3. Sales dekhein")
    print("4. Naya item add karein")
    print("5. Item delete karein")
    print("6. Table book karein")
    print("7. Table khali karein")
    print("8. Stock dekhein")
    print("9. Stock update karein")
    print("10. Staff dekhein")
    print("11. Staff add karein")
    print("0. Band karein")
    option = input("Option: ").strip()

    if option == "1":
        show_menu()
    elif option == "2":
        take_order()
    elif option == "3":
        show_sales()
    elif option == "4":
        add_item()
    elif option == "5":
        delete_item()
    elif option == "6":
        book_table()
    elif option == "7":
        free_table()
    elif option == "8":
        show_stock()
    elif option == "9":
        update_stock()
    elif option == "10":
        show_staff()
    elif option == "11":
        add_staff()
    elif option == "0":
        print("Allah Hafiz!")
        break
    else:
        print("Ghalat option.")