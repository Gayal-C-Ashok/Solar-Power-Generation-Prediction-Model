

import numpy as np
import pickle
import pandas as pd
#from flasgger import Swagger
import streamlit as st 

pip install streamlit

#app=Flask(__name__)
#Swagger(app)

pickle_in = open("best_svm_model.pkl","rb")
model=pickle.load(pickle_in)


def welcome():
    return "Welcome All"

def predict(data):
    # Perform prediction using the loaded model
    predictions = model.predict(data)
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

        # Perform prediction if button is clicked
        if st.sidebar.button('Predict'):
            # Make predictions using the model
            predictions = predict(df)
            
            # Display predictions
            st.subheader('Predictions:')
            st.write(predictions)
            
            # Connect to database (MySQL) and save predictions
            engine = create_engine("mysql+pymysql://username:password@localhost/database_name")
            predictions.to_sql('pv_system_faults_predictions', con=engine, if_exists='replace', index=False)
            st.success('Predictions saved to database successfully.')


if __name__=='__main__':
    main()
    