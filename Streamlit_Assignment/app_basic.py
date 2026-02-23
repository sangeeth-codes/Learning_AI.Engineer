''' Create a basic Streamlit app that:

- Displays a title: "Welcome to Streamlit!"

- Shows a text input box for entering your name.

- When user clicks a button "Greet Me", display:'''


import streamlit as st

# Title
st.title("Welcome to Streamlit!")

# Text input
name = st.text_input("Enter your name:")

# Button
if st.button("Greet Me"):
    st.write(f"Hello, {name}!")