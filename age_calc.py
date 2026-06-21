import streamlit as st
from datetime import date

st.title("Age Calculator")
current_date = date.today()

dob = st.date_input("Enter your DOB: ")
age = current_date.year - dob.year

st.write(f"Your Age is {age}")