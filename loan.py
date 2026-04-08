import pandas as pd
import numpy as np
import streamlit as st
import joblib
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
# Load the trained model
model= joblib.load("loanmodel.joblib")
# Create a streamlit app for user input and prediction 
st.title("Loan Approval Prediction")
gender= st.selectbox("Gender", ["Male", "Female"])
married= st.selectbox("Married", ["Yes", "No"])
dependents= st.selectbox("Dependents", ["0", "1", "2", "3+"])
education= st.selectbox("Education", ["Graduate", "Not Graduate"])
self_employed= st.selectbox("Self Employed", ["Yes", "No"])
applicantincome= st.number_input("Applicant Income (150 - 81000)")
coapplicantincome= st.number_input("Coapplicant Income (0 - 34000)")
loanamount= st.number_input("Eligible Loan Amount (9 - 600)")
loan_amount_term= st.number_input("EligibleLoan Amount Term (36 - 480 days)")
credit_history= st.selectbox("Credit History", ["0", "1"])
property_area= st.selectbox("Property Area", ["Urban", "Semiurban", "Rural"])
# Encode inputs
gender= 1 if gender=="Male" else 0
married= 1 if married=="Yes" else 0
dependents= 0 if dependents=="0" else (1 if dependents=="1" else (2 if dependents=="2" else 3))
education= 1 if education=="Graduate" else 0
self_employed= 1 if self_employed=="Yes" else 0
credit_history= 1 if credit_history=="1" else 0
property_area= 0 if property_area=="Urban" else (1 if property_area=="Semiurban" else 2)
# Create a feature array for prediction
features= np.array([[gender, married, dependents, education, self_employed, applicantincome, coapplicantincome, loanamount, loan_amount_term, credit_history, property_area]])
# Make prediction button
if st.button("Predict"):
    prediction= model.predict(features)
    result= "Approved" if prediction[0]==1 else "Rejected"
    st.success(f"Loan Prediction: {result}")