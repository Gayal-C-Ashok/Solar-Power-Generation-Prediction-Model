# -*- coding: utf-8 -*-
"""
Created on Thu Apr 25 06:56:11 2024

@author: rasheeque raheem
"""

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score
from sklearn.model_selection import GridSearchCV
import pickle

# Load the data
df = pd.read_csv(r"final_dataframe_cleaned.csv")

# Separate features and target variable
X = df.drop('Defective/Non Defective', axis=1)
y = df['Defective/Non Defective']

# Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Support Vector Machines (SVM)
svm = SVC()
svm.fit(X_train, y_train)
y_pred_svm = svm.predict(X_test)
accuracy_svm = accuracy_score(y_test, y_pred_svm)
print("SVM Accuracy:", accuracy_svm)


#Hyper Para meter tuning Support Vector Machine (SVM)


# Define the hyperparameters grid
param_grid_svm = {
    'C': [0.1, 1, 10, 100],
    'gamma': [1, 0.1, 0.01, 0.001],
    'kernel': ['linear', 'rbf']
}

# Initialize GridSearchCV
grid_search_svm = GridSearchCV(estimator=svm, param_grid=param_grid_svm, cv=5, scoring='accuracy', n_jobs=-1)

# Perform the grid search
grid_search_svm.fit(X_train, y_train)

# Print the best parameters found
print("Best Parameters for SVM:", grid_search_svm.best_params_)

# Get the best model
best_svm = grid_search_svm.best_estimator_

# Evaluate the best model
y_pred_best_svm = best_svm.predict(X_test)
accuracy_best_svm = accuracy_score(y_test, y_pred_best_svm)
print("Best SVM Accuracy:", accuracy_best_svm)

# Train the model with the best hyperparameters on the entire training set
best_svm.fit(X_train, y_train)

# Predictions on training set
y_train_pred_svm = best_svm.predict(X_train)

# Calculate training accuracy
train_accuracy_svm = accuracy_score(y_train, y_train_pred_svm)

print("Training Accuracy:", train_accuracy_svm)
print("Testing Accuracy:", accuracy_best_svm)

# Diagnose the fit of the model
if train_accuracy_svm > accuracy_best_svm:
    print("The SVM model is overfitting.")
elif train_accuracy_svm < accuracy_best_svm:
    print("The SVM model is underfitting.")
else:
    print("The SVM model is a good fit.")
"""

Best Parameters for SVM: {'C': 100, 'gamma': 1, 'kernel': 'rbf'}
Best SVM Accuracy: 0.9473333333333334
Training Accuracy: 0.9477916666666667
Testing Accuracy: 0.9473333333333334
The SVM model is correct fit almost.

"""
# Assuming best_svm is your trained SVM model after hyperparameter tuning
# Save the trained SVM model using pickle
with open('best_svm_model.pkl', 'wb') as file:
    pickle.dump(best_svm, file)



import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler
import joblib

# Load your dataset
data = pd.read_csv(r"C:\Users\rasheeque raheem\Documents\360 assignments\1 st project\project doc\EDA\Cleaned Data\STREAMTEST.csv")

# Define columns to be removed
columns_to_remove = ['Vf', 'If', 'Time']

# Define columns for scaling
columns_to_scale = [col for col in data.columns if col not in columns_to_remove]

# Create a preprocessing pipeline with StandardScaler
preprocessing_pipeline = Pipeline([
    ('preprocessor', ColumnTransformer([
        ('remove', 'drop', columns_to_remove),  # Remove specified columns
        ('scale', StandardScaler(), columns_to_scale)  # Scale remaining columns using StandardScaler
    ]))
])

# Fit and transform the data (ensure data is DataFrame)
processed_data = preprocessing_pipeline.fit_transform(pd.DataFrame(data))

# Save the pipeline as a joblib file
joblib.dump(preprocessing_pipeline, 'preprocessing_pipeline.joblib')

# Now you can use the processed_data for further processing or modeling
