#main file which contain all file
import streamlit as st

from menu import show_menu
from billing import show_billing
from history import show_history
from database.database import create_table

st.set_page_config(page_title="🍔Food Ordering System")

# Create database
create_table()

st.title("🍔 Online Food Ordering System")
st.write("Welcome to our Restaurant!")

# Create cart
if "cart" not in st.session_state:
    st.session_state.cart = {}

# Select table
st.header("Select Your Table")

table_options = [
    "Table 1",
    "Table 2",
    "Table 3",
    "Table 4",
    "Table 5"
]

table_number = st.query_params.get("table", "1")

if table_number in ["1", "2", "3", "4", "5"]:
    default_table = int(table_number) - 1
else:
    default_table = 0

table = st.selectbox(
    "Choose your table",
    table_options,
    index=default_table
)

st.session_state.table = table

st.divider()

# Navigation
choice = st.radio(
    "Select Option",
    ["Menu", "Cart and Billing", "Order History"],
    horizontal=True
)

if choice == "Menu":
    show_menu()

elif choice == "Cart and Billing":
    show_billing()

elif choice == "Order History":
    show_history()
