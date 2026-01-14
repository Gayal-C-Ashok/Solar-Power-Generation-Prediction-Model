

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


from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import FunctionTransformer, MinMaxScaler
from scipy.stats.mstats import winsorize
import joblib


# Custom function to remove specific columns
def remove_columns(X):
    return X.drop(columns=['Time', 'vf', 'if'])

# Define columns to winsorize
columns_to_winsorize = ['Ipv', 'Vpv', 'Vdc', 'ia', 'ib', 'ic', 'va', 'vb', 'vc', 'Iabc', 'Vabc']

# Custom function to apply winsorization
def apply_winsorization(X):
    for col in columns_to_winsorize:
        X[col] = winsorize(X[col], limits=(0.025, 0.975))
    return X

# Define the columns for min-max scaling
columns_to_scale = ['Ipv', 'Vpv', 'Vdc', 'ia', 'ib', 'ic', 'va', 'vb', 'vc', 'Iabc', 'Vabc']

# Create a pipeline for preprocessing
preprocessor = ColumnTransformer(
    transformers=[
        ('remove_columns', FunctionTransformer(remove_columns), ['Ipv', 'Vpv', 'Vdc', 'ia', 'ib', 'ic', 'va', 'vb', 'vc', 'Iabc', 'Vabc']),
        ('apply_winsorization', FunctionTransformer(apply_winsorization), ['Ipv', 'Vpv', 'Vdc', 'ia', 'ib', 'ic', 'va', 'vb', 'vc', 'Iabc', 'Vabc']),
        ('min_max_scaling', MinMaxScaler(), ['Ipv', 'Vpv', 'Vdc', 'ia', 'ib', 'ic', 'va', 'vb', 'vc', 'Iabc', 'Vabc'])
    ],
    remainder='passthrough'
)

# Define the pipeline
pipeline = Pipeline([
    ('preprocessor', preprocessor)
])

# Example usage:
# X_train_processed = pipeline.fit_transform(X_train)
# X_test_processed = pipeline.transform(X_test)

# Save the pipeline
joblib.dump(pipeline, 'preprocessing_pipeline.joblib')

# Load the pipeline
loaded_pipeline = joblib.load('preprocessing_pipeline.joblib')
