'''
Build a simple price calculator app that:

Takes product price (number input)

Takes discount percentage (slider from 0 to 50%)

On button click, calculates discounted price

Shows result using st.success()

Example:
Original Price: 1000
Discount: 10%
Final Price: 900

Extra (optional): Show comparison in a small table:
Before | After
(Use st.table() with a simple list of lists.)
'''

import streamlit as st

st.title("Price Calculator")


price = st.number_input("Enter Product Price:", min_value=0.0)
discount = st.slider("Select Discount Percentage:", 0, 50)


if st.button("Calculate Final Price"):
    final_price = price - (price * discount / 100)

    st.success(f"Final Price: {final_price}")

    
    st.write("Price Comparison:")
    table_data = [
        ["Original Price", price],
        ["Final Price", final_price]
    ]
    st.table(table_data)