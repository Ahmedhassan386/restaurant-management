import json
import os

PATH = os.path.join(os.path.dirname(__file__), "data", "tables.json")

bookings = {}

if os.path.exists(PATH):
    with open(PATH) as file:
        bookings = json.load(file)


def book_table():
    for number in "12345":
        print("Table", number, "-", bookings.get(number, "Khali"))

    number = input("Table number (1-5): ").strip()
    if number not in ["1", "2", "3", "4", "5"]:
        print("Ghalat table number.")
        return
    if number in bookings:
        print("Ye table pehle se book hai.")
        return

    name = input("Customer ka naam: ").strip()
    if not name:
        print("Naam likhna zaroori hai.")
        return

    bookings[number] = name
    with open(PATH, "w") as file:
        json.dump(bookings, file)
    print("Table", number, "book ho gaya.")


    

def free_table():
    if not bookings:
        print("Koi table book nahi hai.")
        return

    for number, name in bookings.items():
        print("Table", number, "-", name)

    number = input("Kaun si table khali karni hai: ").strip()
    if number not in bookings:
        print("Ye table book nahi hai.")
        return

    del bookings[number]
    with open(PATH, "w") as file:
        json.dump(bookings, file)
    print("Table", number, "khali ho gaya.")