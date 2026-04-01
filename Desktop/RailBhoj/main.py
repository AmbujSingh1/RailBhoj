import streamlit as st
import database as db
import logic

# Initialize Database
db.init_db()

st.set_page_config(page_title="RailBhoj Login")

# Session State for Login
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.role = None
    st.session_state.user = None

if not st.session_state.logged_in:
    st.title("🚉 RailBhoj: Indian Railways")
    menu = ["Login", "Register"]
    choice = st.sidebar.selectbox("Menu", menu)

    if choice == "Register":
        st.subheader("Create Account")
        new_user = st.text_input("Username")
        new_pass = st.text_input("Password", type='password')
        role = st.selectbox("Role", ["Passenger", "Canteen"])
        if st.button("Signup"):
            if db.create_user(new_user, new_pass, role):
                st.success("Success! Please Login.")
            else:
                st.error("Username taken.")

    else:
        st.subheader("Login")
        user = st.text_input("Username")
        passw = st.text_input("Password", type='password')
        if st.button("Login"):
            role = db.login_user(user, passw)
            if role:
                st.session_state.logged_in = True
                st.session_state.role = role
                st.session_state.user = user
                st.rerun()
            else:
                st.error("Invalid credentials.")

else:
    # This is where the separation happens
    st.sidebar.button("Logout", on_click=lambda: st.session_state.update({"logged_in": False}))
    
    if st.session_state.role == "Passenger":
        logic.show_passenger_ui(st.session_state.user)
    elif st.session_state.role == "Canteen":
        logic.show_canteen_ui(st.session_state.user)