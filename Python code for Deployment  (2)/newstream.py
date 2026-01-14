# -*- coding: utf-8 -*-
"""
Created on Thu Apr 25 09:12:12 2024

@author: gayal
"""
# newstream.py

import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import MinMaxScaler
from sklearn.impute import SimpleImputer
import joblib
import pickle
import streamlit as st
from utils import remove_columns
#pip install streamlit
#pip install utils

# Load the preprocessed pipeline
loaded_pipeline = joblib.load('preprocessing_pipeline.joblib')

# Load the trained SVM model
with open("best_svm_model.pkl", "rb") as file:
    model = pickle.load(file)

def predict(data):
    # Apply preprocessing pipeline to the input data
    processed_data = loaded_pipeline.transform(data)
    
    # Perform prediction using the loaded model
    predictions = model.predict(processed_data)
    return predictions

def main():  
    # Title and sidebar title
    st.title("Grid-connected PV System Faults (GPVS-Faults) Prediction")
    st.sidebar.title("Grid-connected PV System Faults (GPVS-Faults) Prediction")

    # Sidebar file uploader
    uploaded_file = st.sidebar.file_uploader("Upload CSV file", type=['csv'], key='file_uploader')

    if uploaded_file is not None:
        # Load the uploaded CSV file into a DataFrame
        df = pd.read_csv(uploaded_file)

        # Display the uploaded data
        st.subheader('Uploaded Data:')
        st.write(df)

        # Remove unnecessary columns
        df = remove_columns(df)

        # Perform prediction if button is clicked
        if st.sidebar.button('Predict'):
            # Make predictions using the model
            predictions = predict(df)
            
            # Display predictions
            st.subheader('Predictions:')
            st.write(predictions)
            
            # Connect to database (MySQL) and save predictions
            # engine = create_engine("mysql+pymysql://username:password@localhost/database_name")
            # predictions.to_sql('pv_system_faults_predictions', con=engine, if_exists='replace', index=False)
            # st.success('Predictions saved to database successfully.')

if __name__=='__main__':
    main()
