import streamlit as st

st.title("🎈 My new app")
st.write(
    "Let's start building! For help and inspiration, head over to [docs.streamlit.io](https://docs.streamlit.io/)."
)

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import openai

# Set your OpenAI API key
openai.api_key = "YOUR_API_KEY"

# App Title
st.title("GrowthGrid - Your Growth Dashboard")

# Sidebar Navigation
menu = st.sidebar.radio("Menu", ["Dashboard", "Add Contact", "AI Assistant"])

# Sample Data
if "contacts" not in st.session_state:
    st.session_state.contacts = pd.DataFrame(columns=["Name", "Email", "Stage"])

# Dashboard
if menu == "Dashboard":
    st.subheader("Contacts Overview")
    st.dataframe(st.session_state.contacts)

    # Growth Chart
    st.subheader("Growth Chart")
    stages = st.session_state.contacts["Stage"].value_counts()
    fig, ax = plt.subplots()
    stages.plot(kind="bar", ax=ax)
    st.pyplot(fig)

# Add Contact
elif menu == "Add Contact":
    st.subheader("Add New Contact")
    name = st.text_input("Name")
    email = st.text_input("Email")
    stage = st.selectbox("Stage", ["Lead", "Prospect", "Customer"])
    if st.button("Save"):
        new_contact = pd.DataFrame([[name, email, stage]], columns=["Name", "Email", "Stage"])
        st.session_state.contacts = pd.concat([st.session_state.contacts, new_contact], ignore_index=True)
        st.success("Contact added!")

# AI Assistant
elif menu == "AI Assistant":
    st.subheader("Ask GrowthGrid AI")
    user_input = st.text_area("Enter your question:")
    if st.button("Get Answer"):
        if user_input:
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": user_input}]
            )
            st.write(response.choices[0].message["content"])
