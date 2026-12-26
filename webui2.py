import streamlit as st
st.title('Calculator')

a=st.number_input('Enter a number1:')
b=st.number_input('Enter a number2:')

if st.button('click'):
    st.write(f'The addition of {a} and {b} is :{a+b}')