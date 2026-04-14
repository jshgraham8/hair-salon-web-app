import streamlit as st
from db_setup_and_helpers import get_manager_tools_df, get_all_stylists
import time

st.title("Manager Tools")
st.write("Choose an option:")

option = st.selectbox(
    "Manager options",
    ["View satisfaction rate by stylist", "Terminate a stylist"],
    index=None,
    placeholder="Select an option"
)

if option == "View satisfaction rate by stylist":
    df = get_manager_tools_df()
    st.dataframe(df, use_container_width=True)

elif option == "Terminate a stylist":
    stylists = get_all_stylists()

    with st.form("terminate_form"):
        chosen_stylist = st.selectbox(
            "Choose a stylist to terminate",
            stylists,
            format_func=lambda stylist: f"{stylist.s_first_name} {stylist.s_last_name}"
        )
        submitted = st.form_submit_button("Terminate stylist")

    if submitted:
        st.write(f"You have terminated {chosen_stylist.s_first_name} {chosen_stylist.s_last_name}")
        chosen_stylist.delete_instance()
        time.sleep(1.5)
        st.rerun()