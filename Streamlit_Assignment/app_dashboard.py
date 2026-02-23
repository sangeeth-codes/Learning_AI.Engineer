'''Create a small dashboard with:

1- Title + Description
"Simple Sales Dashboard"

2- A selectbox with months:

months = ["January", "February", "March", "April"]

3- A static dictionary of monthly sales:

sales = {
    "January": 1200,
    "February": 1500,
    "March": 900,
    "April": 2000
}

4- Display selected month’s sales using:
st.metric() OR st.write()

5- Display a bar chart using:

st.bar_chart(list(sales.values()))

'''

import streamlit as st

# Title and Description
st.title("Simple Sales Dashboard")
st.write("Select a month to view sales data.")

# Months list
months = ["January", "February", "March", "April"]

# Sales dictionary
sales = {
    "January": 1200,
    "February": 1500,
    "March": 900,
    "April": 2000
}

# Selectbox
selected_month = st.selectbox("Select Month:", months)

# Display selected month's sales
st.metric(
    label=f"Sales for {selected_month}",
    value=sales[selected_month]
)

# Bar Chart
st.write("### Monthly Sales Overview")
st.bar_chart(list(sales.values()))