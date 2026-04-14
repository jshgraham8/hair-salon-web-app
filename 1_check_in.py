import streamlit as st
from datetime import datetime
from db_setup_and_helpers import (
    clean_phone_number,
    get_customer_if_exists,
    get_all_stylists,
    get_index_of_most_recent_stylist,
    pretend_to_get_a_haircut,
    hairstyles_dict,
    Appointment,
    Customer,
)

st.title("Check In")

if "current_view" not in st.session_state:
    st.session_state["current_view"] = "enter_phone_number"

if st.session_state.get("current_view") == "enter_phone_number":
    st.header("Welcome to Incredible Cuts! Please enter your phone number to check in")

    with st.form("phone_form"):
        phone_input = st.text_input("Enter your phone number. It must be 10 digits long")
        submitted = st.form_submit_button("Continue")

    if submitted:
        cleaned_phone = clean_phone_number(phone_input)

        if cleaned_phone is None:
            st.warning("That wasn't a 10 digit number, try again")
        else:
            customer_obj = get_customer_if_exists(cleaned_phone)

            if customer_obj is None:
                st.session_state["customer_phone_number"] = cleaned_phone
                st.session_state["current_view"] = "new_customer"
                st.rerun()
            else:
                st.session_state["customer_obj"] = customer_obj
                st.session_state["current_view"] = "select_options"
                st.rerun()

elif st.session_state.get("current_view") == "new_customer":
    st.header("Welcome! Fill out your information so we can serve you better:")

    with st.form("new_customer_form"):
        first_name = st.text_input("First name")
        last_name = st.text_input("Last name")
        gender = st.selectbox("Gender", ["M", "F"])
        submitted = st.form_submit_button("Continue")

    if submitted:
        customer_obj = Customer.create(
            c_first_name=first_name,
            c_last_name=last_name,
            c_phone_number=st.session_state.get("customer_phone_number"),
            c_gender=gender
        )

        st.session_state["customer_obj"] = customer_obj
        st.session_state["current_view"] = "select_options"
        st.rerun()

elif st.session_state.get("current_view") == "select_options":
    customer_obj = st.session_state.get("customer_obj")

    st.markdown(customer_obj.get_customer_message())

    list_of_stylists = get_all_stylists()
    list_of_haircuts = list(hairstyles_dict.keys())
    appt_obj = customer_obj.get_most_recent_appointment()

    with st.form("select_options_form"):
        if appt_obj is not None:
            st.markdown("### We've pre-selected the stylist and hairstyle you got last time, but feel free to choose any other if you'd like:")
            stylist_index = get_index_of_most_recent_stylist(appt_obj)
            hairstyle_index = list_of_haircuts.index(appt_obj.a_haircut_type)

            chosen_stylist = st.selectbox(
                "Choose a stylist",
                list_of_stylists,
                index=stylist_index,
                format_func=lambda stylist: f"{stylist.s_first_name} {stylist.s_last_name}"
            )

            chosen_hairstyle = st.selectbox(
                "Choose a hairstyle",
                list_of_haircuts,
                index=hairstyle_index
            )

        else:
            st.markdown("### Choose your preferred stylist and hairstyle:")

            chosen_stylist = st.selectbox(
                "Choose a stylist",
                list_of_stylists,
                index=None,
                placeholder="Select a stylist",
                format_func=lambda stylist: f"{stylist.s_first_name} {stylist.s_last_name}"
            )

            chosen_hairstyle = st.selectbox(
                "Choose a hairstyle",
                list_of_haircuts,
                index=None,
                placeholder="Select a hairstyle"
            )

        submitted = st.form_submit_button("Start haircut")

    if submitted:
        if chosen_stylist is None or chosen_hairstyle is None:
            st.warning("Please choose both a stylist and a hairstyle.")
        else:
            st.session_state["chosen_stylist"] = chosen_stylist
            st.session_state["chosen_hairstyle"] = chosen_hairstyle
            st.session_state["current_view"] = "getting_haircut"
            st.rerun()

elif st.session_state.get("current_view") == "getting_haircut":
    pretend_to_get_a_haircut()
    st.session_state["current_view"] = "check_out"
    st.rerun()

elif st.session_state.get("current_view") == "check_out":
    customer_obj = st.session_state.get("customer_obj")

    st.markdown(f"## Thank you for choosing Incredible Cuts, {customer_obj.c_first_name}")

    with st.form("checkout_form"):
        satisfied_choice = st.selectbox(
            "Were you satisfied with your haircut?",
            ["Yes", "No"]
        )
        submitted = st.form_submit_button("Finish")

    if submitted:
        satisfaction = True if satisfied_choice == "Yes" else False

        Appointment.create(
            a_haircut_type=st.session_state.get("chosen_hairstyle"),
            a_date_time=datetime.today(),
            a_payment=hairstyles_dict.get(st.session_state.get("chosen_hairstyle")),
            a_satisfied=satisfaction,
            c_id=customer_obj.c_id,
            s_id=st.session_state["chosen_stylist"].s_id
        )

        for key in ["customer_obj", "customer_phone_number", "chosen_stylist", "chosen_hairstyle"]:
            if key in st.session_state:
                del st.session_state[key]

        st.session_state["current_view"] = "enter_phone_number"
        st.rerun()