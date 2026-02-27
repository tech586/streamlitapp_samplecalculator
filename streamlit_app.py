import streamlit as st

st.title("simple marks calci")

name = st.text_input("student name")
m1 = st.number_input("Maths marks:",0,100)
m2 = st.number_input("Science marks:",0,100)
m3 = st.number_input("English marks:",0,100)

if st.button("calculate"):
    total=m1+m2+m3
    avg = total/3

    st.success(f"Total Marks:{total}")
    st.info(f"Average:{avg}")

    if avg>80:
        st.balloons()

