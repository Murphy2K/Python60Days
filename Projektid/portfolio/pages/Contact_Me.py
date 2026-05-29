import streamlit as st

st.header("Contact Me")

with st.form(key="email_forms"):
    user_email = st.text_input("Enter your email address")
    message = st.text_area("Your message here")
    button = st.form_submit_button("Submit")

    if button:
        st.warning(
            "For security reasons, sending email directly from this form has been disabled.\n\n"
            "Please contact me by sending your message to: **heiko.heinsalu@gmail.com**"
        )
        st.code("heiko.heinsalu@gmail.com", language="text")
        st.button("📋 Copy email address", on_click=st.toast, args=("Email address copied!",))
