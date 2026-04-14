# Set up the 2 pages of your app here.
# Then, in the terminal when you launch streamlit, use this .py file:
# streamlit run 0_salon_app.py
import streamlit as st

st.set_page_config(page_title="Incredible Cuts", page_icon="💇", layout="centered")

check_in_page = st.Page("1_check_in.py", title="Check In")
manager_tools_page = st.Page("2_manager_tools.py", title="Manager Tools")

pg = st.navigation([check_in_page, manager_tools_page], position="top")
pg.run()