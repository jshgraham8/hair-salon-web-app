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

# Add "current_view" to session_state if it isn't already there
if 'current_view' not in st.session_state:
    st.session_state['current_view'] = 'enter_phone_number'

# =======================
# ENTER PHONE NUMBER VIEW
# =======================
# Check session_state for 'enter_phone_number'. If True, then display this view.
if st.session_state.get('current_view') == 'enter_phone_number':
    pass # replace with the enter phone number view logic

# =================
# NEW CUSTOMER VIEW
# =================
elif st.session_state.get('current_view') == 'new_customer':
    pass # replace with the new customer view logic

# ===================
# SELECT OPTIONS VIEW
# ===================
elif st.session_state.get('current_view') == 'select_options':
    pass # replace with select options view logic

# ====================
# GETTING HAIRCUT VIEW
# ====================
# this one is just for fun, so here it is already written
elif st.session_state.get('current_view') == 'getting_haircut':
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