''' Task 3: Product Form (app_product_form.py)

Create a simple form UI:

Use Streamlit sidebar to enter:

Product Name

Category (selectbox with 3–5 options)

Price

When user clicks "Add Product", show:

A success message

The product details in a clean format

Use components:

st.sidebar.text_input

st.sidebar.selectbox

st.sidebar.number_input

st.sidebar.button '''

import streamlit as st

st.title("Product Form")

# Sidebar Inputs
product_name = st.sidebar.text_input("Product Name")
category = st.sidebar.selectbox(
    "Category",
    ["Electronics", "Clothing", "Books", "Home", "Other"]
)
price = st.sidebar.number_input("Price", min_value=0.0)

# Button
if st.sidebar.button("Add Product"):
    st.success("Product Added Successfully!")

    st.write("### Product Details")
    st.write(f"**Name:** {product_name}")
    st.write(f"**Category:** {category}")
    st.write(f"**Price:** {price}")