import streamlit as st
import datetime

from frankfurter import get_currencies_list, get_latest_rates, get_historical_rate
from currency import reverse_rate, round_rate, format_output

# Display Streamlit App Title
st.title("Currency Converter")

# Get the list of available currencies from Frankfurter
currencies = get_currencies_list()

# If the list of available currencies is None, display an error message in Streamlit App
if currencies is None:
    st.error("Error: Unable to fetch currency list from API")
    st.stop()

# Add input fields for capturing amount, from and to currencies
st.header("Currency Conversion")

amount = st.number_input("Amount to convert:", min_value=0.01, value=100.0, step=0.01)

col1, col2 = st.columns(2)

with col1:
    from_currency = st.selectbox("From Currency:", currencies)

with col2:
    to_currency = st.selectbox("To Currency:", currencies)

# Add a button to get and display the latest rate for selected currencies and amount
if st.button("Get Latest Rate"):
    if from_currency == to_currency:
        st.warning("Please select different currencies")
    else:
        with st.spinner("Fetching latest rate..."):
            date, rate = get_latest_rates(from_currency, to_currency, amount)
            
            if date and rate:
                # Round the rate
                rounded_rate = round_rate(rate)
                
                # Format and display the output
                output_text = format_output(date, from_currency, to_currency, rounded_rate, amount)
                st.success(output_text)
            else:
                st.error("Error: Unable to fetch latest rate")

# Add a date selector (calendar)
st.header("Historical Conversion")
selected_date = st.date_input("Select a date:", value=datetime.date.today() - datetime.timedelta(days=1), max_value=datetime.date.today())

# Add a button to get and display the historical rate for selected date, currencies and amount
if st.button("Get Historical Rate"):
    if from_currency == to_currency:
        st.warning("Please select different currencies")
    else:
        with st.spinner("Fetching historical rate..."):
            rate = get_historical_rate(from_currency, to_currency, selected_date.strftime("%Y-%m-%d"), amount)
            
            if rate:
                # Round the rate
                rounded_rate = round_rate(rate)
                
                # Format and display the output
                output_text = format_output(selected_date.strftime("%Y-%m-%d"), from_currency, to_currency, rounded_rate, amount)
                st.success(output_text)
            else:
                st.error("Error: Unable to fetch historical rate")