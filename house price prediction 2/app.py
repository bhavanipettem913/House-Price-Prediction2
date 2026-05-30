import streamlit as st
import pickle
import numpy as np
model=pickle.load(open("house_price_model.pkl","rb"))
st.title("HOUSE PRICE PREDICTION SYSTEM")
st.write("Enter House Details")
area=st.number_input("Area(sq ft)",min_value=500)
bedrooms=st.number_input("bedrooms",min_value=1)
bathrooms=st.number_input("bathrooms",min_value=1)
if st.button("predict price"):
    features=np.array([[area,bedrooms,bathrooms]])
    prediction=model.predict(features)
    st.success(f"PREDICTED HOUSE PRICE:{prediction[0]:,.2f}")