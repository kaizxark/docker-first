import streamlit as st

st.title("Hello World!")
st.subheader("This is my first streamlit application")
st.text("This is just a text")
st.write("This is also a text with different functions(hope so!)")

select = st.selectbox("Select something", ['This', 'That', 'Where', 'When'])

st.write(f"You chose {select}")
if select == 'Where':
    st.success("Your request is accepted!!")