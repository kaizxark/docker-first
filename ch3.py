import streamlit as st

st.title("Ramen Poll")

col1, col2, col3 = st.columns(3)

with col1:
    st.header("Ichiraku")
    st.image("images/img1.png", width=200)
    vote1 = st.button("VOTE Ichiraku")

with col2:
    st.header("Tonkotsu")
    st.image("images/img2.png", width=200)
    vote2 = st.button("VOTE Tonkotsu")

with col3:
    st.header("Miso")
    st.image("images/img3.png", width=200)
    vote3 = st.button("VOTE Miso")

if vote1:
    st.success("Thanks for voting Ichiraku")

elif vote2:
    st.success("Thanks for voting Tonkotsu")

elif vote3:
    st.success("Thanks for voting Miso")

name = st.sidebar.text_input("Enter your name: ")
ramen = st.sidebar.selectbox("Select your ramen", ['Ichiraku', 'Tonkotsu', 'Miso'])

st.write(f"Welcome {name}, your {ramen} ramen is getting ready")


with st.expander("Show ramen making instructions"):
    st.write('''
        1. Boil water
        2. Add vegetables
''')
    
st.markdown('### welcome to the ramen ordering app')
st.markdown('> Konnichiwa!')
