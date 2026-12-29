import json
import os

PATH = os.path.join(os.path.dirname(__file__), "data", "staff.json")

staff = {}

if os.path.exists(PATH):
    with open(PATH) as file:
        staff = json.load(file)


def show_staff():
    if not staff:
        print("Koi staff nahi hai.")
        return

    print("\n--- STAFF ---")
    for name, info in staff.items():
        print(name, "-", info["job"], "- Rs", info["salary"])


def add_staff():
    name = input("Employee ka naam: ").strip().title()
    job = input("Kaam (Waiter, Chef waghera): ").strip().title()
    salary = input("Salary: ").strip()

    if not name or not job or not salary.isdecimal():
        print("Maloomat ghalat hain.")
        return

    staff[name] = {"job": job, "salary": int(salary)}
    with open(PATH, "w") as file:
        json.dump(staff, file)
    print(name, "ka record save ho gaya.")