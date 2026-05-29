import streamlit as st
import pandas as pd
from send_email import send_email

st.header("Contact Ue")

df = pd.read_csv("topics.csv")
topics = df["topic"].tolist()

with st.form(key="email_forms"):
    user_email = st.text_input("Enter your email address")
    selected_topic = st.selectbox("What topic do you want to discuss?", topics)
    message = st.text_area("Your message here")
    message = f"""\
Subject: New email from {user_email} about {selected_topic}

From: {user_email}
Topic: {selected_topic}
{message}
"""
    button = st.form_submit_button()
    if button:
        send_email(message)
        st.info("Your email was sent successfully!")