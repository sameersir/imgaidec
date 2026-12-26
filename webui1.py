import streamlit as st
#all apps need to be .py format
# jupyter notebook ---.ipynb format

st.title('My first app')
st.header('hello')
st.text('its exciting')
st.write('streamlit is a UI application')
st.text_input('Enter the name:')
st.number_input('Enter the age:')
st.button('Click')
st.slider('value',0,100)
st.selectbox('Choose',['India','USA','uk'])