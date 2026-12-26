import streamlit as st
import numpy as np
import joblib
#-----------------------------------------
obj = joblib.load('california.joblib')
model = obj['model']
cols=obj['columns']
#----------------------------------------

st.title('California Prediction App')
In=[]
for i in cols:
    v = st.number_input(f'Enter {i} Values :')
    In.append(v)
if st.button('click'):
    #Input = np.array([In])
    out = model.predict([In])
    st.success(f"The Median House value is :{out}")