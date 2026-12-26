import streamlit as st
import joblib
import warnings
warnings.filterwarnings("ignore")
st.header("House Price Prediction")
medinc=st.number_input("enter the value of medinc:")
houseage=st.number_input("enter the age:")
averooms=st.number_input("enter the averooms:")
avebedrms=st.number_input("enter the avebedrms:")
population=st.number_input("enter the value of population")
aveoccup=st.number_input("Enter the aveoccup:")
latitude=st.number_input("enter the latitude:")
longitude=st.number_input("enter value of :")
btn=st.button("Predict!")
if btn:
    hpp=joblib.load("hpp.pkl")
    res=hpp.predict([[medinc,houseage,averooms,avebedrms,population,aveoccup,latitude,longitude]])[0].round(2)
    res=res*100000
    st.success(f"Predicted Price:{res}")
