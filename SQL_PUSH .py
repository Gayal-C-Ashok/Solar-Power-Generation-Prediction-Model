# -*- coding: utf-8 -*-
"""
Created on Tue Apr  9 23:00:51 2024

@author: gayal
"""

import pandas as pd

# MySQL Database connection

from sqlalchemy import create_engine

df = pd.read_excel(r"C:\Users\gayal\Downloads\Solar Power Generation Prediction Model\Solar Power Generation Prediction Model\GPVS-Faults.xlsx")

# Remove trailing space from column name
df.rename(columns={'Defective/Non Defective ': 'Defective/Non Defective'}, inplace=True)


# Creating engine which connect to MySQL
user = 'root' # user name
pw = 'root' # password
db = 'solar_project' # database

# creating engine to connect database
engine = create_engine(f"mysql+pymysql://{user}:{pw}@localhost/{db}")

# Dumping data into database 
df.to_sql('gpvs_faults', con=engine, if_exists='replace', chunksize=1000, index=False)

# Loading data from database
sql = 'SELECT * FROM gpvs_faults'

datadf = pd.read_sql_query(sql, con=engine)

print(datadf)
