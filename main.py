import streamlit as st

def main():
    st.header("this is title")
    name = st.text_input("Enter your name:")
    if st.button('hi',type='primary',key='btn1',width=100):
        print('hi',name)

    if st.button('bye',type='secondary',key='btn2'):
        print('bye',name)
main()