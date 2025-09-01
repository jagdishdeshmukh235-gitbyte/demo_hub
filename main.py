import streamlit as st

name = st.text_input("Enter your name :")
cname = st.text_input("enter your college name :")
adr =  st.text_area("Enter your text: ")
classyear  = st.selectbox("Enter your class :",(1,2,3,4))

button = st.button("Done")
if button:
    st.markdown("""
    Name : {name}
    College : {cname}
    Address: {adr}
    classyear: {classyear}""")

