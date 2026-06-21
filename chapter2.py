import streamlit as st

st.title("Coffee maker app")
coffee_types = st.radio("Select your coffee: ", ['Americano', 'Latte', 'Espresso'])

flavour = st.selectbox("Select your flavour: ", ['Orange', 'Mango', 'Watermelon'])
st.write(f"{flavour} selected")

milk = st.checkbox("Extra Milk")
if milk:
    st.write("Extra Milk Added")

sugar = st.slider("Sugar level", 0, 10, 4)
st.write(f"{sugar} sugar cube added")

num_cups = st.number_input("How many cups: ", step=1, min_value=1, max_value=10)

name = st.text_input("Enter your name: ")

if st.button(f'Make {name} {coffee_types}'):
    if milk:
        if name:
            st.success(f"Hi, {name} your {num_cups} {flavour} {coffee_types} is being made with extra milk")
    
    else:
        st.success(f"Your {num_cups} {flavour} {coffee_types} is being made")

dob = st.date_input("Select your DOB: ")
st.write(f"Your DOB is {dob}")