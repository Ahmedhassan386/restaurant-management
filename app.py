import json
import os
from datetime import datetime

import streamlit as st

from menu import menu, PATH as MENU_PATH
from tables import bookings, PATH as TABLES_PATH
from inventory import stock, PATH as STOCK_PATH
from staff import staff, PATH as STAFF_PATH

SALES = os.path.join(os.path.dirname(__file__), "data", "sales.txt")

os.makedirs(os.path.dirname(SALES), exist_ok=True)


def save(path, data):
    with open(path, "w") as file:
        json.dump(data, file)
    st.session_state.message = "Save ho gaya!"
    st.rerun()


st.title("🍔 Restaurant Management System")
page = st.sidebar.radio("Page", ["Order", "Menu", "Tables", "Stock", "Staff", "Sales"])

if "message" in st.session_state:
    st.success(st.session_state.pop("message"))

if page == "Order":
    total = 0
    for item, price in menu.items():
        total += price * st.number_input(f"{item} (Rs {price})", min_value=0, step=1)
    st.header(f"Total bill: Rs {total}")
    if st.button("Bill save karein") and total > 0:
        with open(SALES, "a") as file:
            file.write(f"{datetime.now():%Y-%m-%d %H:%M} | Total: Rs {total}\n")
        st.success("Bill save ho gaya!")

elif page == "Menu":
    st.table([{"Item": i, "Price": p} for i, p in menu.items()])
    name = st.text_input("Naya item").strip().title()
    price = st.number_input("Price", min_value=0, step=10)
    if st.button("Item add karein") and name and price > 0:
        menu[name] = price
        save(MENU_PATH, menu)
    old = st.selectbox("Delete karne wala item", list(menu))
    if st.button("Delete karein") and old:
        del menu[old]
        save(MENU_PATH, menu)

elif page == "Tables":
    st.table([{"Table": n, "Customer": bookings.get(n, "Khali")} for n in "12345"])
    number = st.selectbox("Table number", list("12345"))
    name = st.text_input("Customer ka naam").strip()
    if st.button("Book karein"):
        if number in bookings:
            st.warning("Table pehle se book hai.")
        elif name:
            bookings[number] = name
            save(TABLES_PATH, bookings)
    if st.button("Khali karein") and number in bookings:
        del bookings[number]
        save(TABLES_PATH, bookings)

elif page == "Stock":
    st.table([{"Cheez": i, "Stock": q, "Haalat": "KAM HAI" if q < 5 else "Theek"}
              for i, q in stock.items()])
    name = st.text_input("Cheez ka naam").strip().title()
    qty = st.number_input("Quantity", min_value=0, step=1)
    if st.button("Stock save karein") and name:
        stock[name] = qty
        save(STOCK_PATH, stock)

elif page == "Staff":
    st.table([{"Naam": n, "Kaam": s["job"], "Salary": s["salary"]}
              for n, s in staff.items()])
    name = st.text_input("Naam").strip().title()
    job = st.text_input("Kaam").strip().title()
    salary = st.number_input("Salary", min_value=0, step=1000)
    if st.button("Staff save karein") and name and job:
        staff[name] = {"job": job, "salary": salary}
        save(STAFF_PATH, staff)

elif page == "Sales":
    if os.path.exists(SALES):
        with open(SALES) as file:
            lines = file.readlines()
        st.text("".join(lines))
        total = sum(int(line.split("Rs")[1]) for line in lines if "Rs" in line)
        st.header(f"Kul sales: Rs {total}")
    else:
        st.info("Abhi koi sale nahi hui.")