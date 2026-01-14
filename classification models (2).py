# -*- coding: utf-8 -*-
"""
Created on Fri Apr 19 18:23:53 2024

@author: Gayal
"""


import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import GridSearchCV

# Load the data
df = pd.read_csv(r"C:\Users\gayal\final_dataframe_cleaned.csv")

# Separate features and target variable
X = df.drop('Defective/Non Defective', axis=1)
y = df['Defective/Non Defective']

# Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Logistic Regression
logreg = LogisticRegression()
logreg.fit(X_train, y_train)
y_pred_logreg = logreg.predict(X_test)
accuracy_logreg = accuracy_score(y_test, y_pred_logreg)
print("Logistic Regression Accuracy:", accuracy_logreg)

# Decision Tree
dt = DecisionTreeClassifier()
dt.fit(X_train, y_train)
y_pred_dt = dt.predict(X_test)
accuracy_dt = accuracy_score(y_test, y_pred_dt)
print("Decision Tree Accuracy:", accuracy_dt)

# Random Forest
rf = RandomForestClassifier()
rf.fit(X_train, y_train)
y_pred_rf = rf.predict(X_test)
accuracy_rf = accuracy_score(y_test, y_pred_rf)
print("Random Forest Accuracy:", accuracy_rf)

# Support Vector Machines (SVM)
svm = SVC()
svm.fit(X_train, y_train)
y_pred_svm = svm.predict(X_test)
accuracy_svm = accuracy_score(y_test, y_pred_svm)
print("SVM Accuracy:", accuracy_svm)

# Naive Bayes
nb = GaussianNB()
nb.fit(X_train, y_train)
y_pred_nb = nb.predict(X_test)
accuracy_nb = accuracy_score(y_test, y_pred_nb)
print("Naive Bayes Accuracy:", accuracy_nb)


# Create KNN classifier


k_values = range(1, 21)  # Choose any range you want to explore

# Initialize lists to store accuracy scores
accuracies = []

# Iterate over each k value
for k in k_values:
    # Initialize and train KNN classifier
    knn = KNeighborsClassifier(n_neighbors=k)
    knn.fit(X_train, y_train)
    
    # Make predictions
    y_pred = knn.predict(X_test)
    
    # Calculate accuracy and store it
    accuracy = accuracy_score(y_test, y_pred)
    accuracies.append(accuracy)

# Plot the graph
plt.figure(figsize=(10, 6))
plt.plot(k_values, accuracies, marker='o', linestyle='-')
plt.title('Accuracy vs. K Value')
plt.xlabel('K Value')
plt.ylabel('Accuracy')
plt.xticks(k_values)
plt.grid(True)
plt.show()

# Initialize KNN classifier with k=3
knn = KNeighborsClassifier(n_neighbors=3)

# Train the model
knn.fit(X_train, y_train)

# Make predictions on the test set
y_pred_knn = knn.predict(X_test)

# Calculate accuracy
accuracy_knn = accuracy_score(y_test, y_pred_knn)
print("KNN Accuracy (k=3):", accuracy_knn)

#--------------------------------------------------------------------------------

#in logistic regression to find best c_value

# Lists to store C values and corresponding accuracies
C_values = [0.001, 0.01, 0.1, 1, 10, 100]
accuracies = []

best_accuracy = 0
best_C = None

# Loop through each regularization parameter
for C in C_values:
    # Initialize logistic regression classifier with the current C value
    logreg = LogisticRegression(C=C)
    
    # Train the model
    logreg.fit(X_train, y_train)
    
    # Make predictions on the test set
    y_pred = logreg.predict(X_test)
    
    # Calculate accuracy
    accuracy = accuracy_score(y_test, y_pred)
    
    # Append accuracy to the list
    accuracies.append(accuracy)
    
    # Check if this model has the highest accuracy so far
    if accuracy > best_accuracy:
        best_accuracy = accuracy
        best_C = C

# Plot C values vs. accuracies
plt.plot(C_values, accuracies, marker='o')
plt.xlabel('C values')
plt.ylabel('Accuracy')
plt.title('Accuracy vs. C values')
plt.xscale('log')
plt.grid(True)
plt.show()

print("Best Accuracy:", best_accuracy)
print("Best C:", best_C)


#------------------------------------------------------------------------------------------------

#-DECISION TREE--------------------------------------------------------------

# Define the parameter grid to search
param_grid = {
    'criterion': ['gini', 'entropy'],
    'max_depth': [None, 10, 20, 30],
    'min_samples_split': [2, 5, 10],
    'min_samples_leaf': [1, 2, 4],
    'max_features': ['sqrt', 'log2', None]
}

# Create a Decision Tree classifier
dt = DecisionTreeClassifier()

# Create a grid search object
grid_search = GridSearchCV(estimator=dt, param_grid=param_grid, cv=5, scoring='accuracy')

# Perform grid search to find the best hyperparameters
grid_search.fit(X_train, y_train)

# Print the best hyperparameters
print("Best Hyperparameters:", grid_search.best_params_)

# Use the best estimator to make predictions
best_dt = grid_search.best_estimator_
y_pred_best_dt = best_dt.predict(X_test)

# Calculate accuracy
accuracy_best_dt = accuracy_score(y_test, y_pred_best_dt)
print("Accuracy after hyperparameter tuning:", accuracy_best_dt)

#--RANDOM FOREST---------------------------------------------------------------------------------
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import RandomizedSearchCV
from random import randint


# Define the hyperparameter grid
param_dist = {
    'n_estimators': randint(10, 200),  # Number of trees in the forest
    'max_depth': [None] + list(randint.rvs(3, 20, size=5)),  # Maximum depth of the trees
    'min_samples_split': randint(2, 20),  # Minimum number of samples required to split an internal node
    'min_samples_leaf': randint(1, 20),  # Minimum number of samples required to be at a leaf node
    'max_features': ['auto', 'sqrt', 'log2', None],  # Number of features to consider for the best split
    'bootstrap': [True, False]  # Whether bootstrap samples are used when building trees
}

# Create a Random Forest classifier
rf = RandomForestClassifier()

# Create a random search object
random_search = RandomizedSearchCV(estimator=rf, param_distributions=param_dist, n_iter=100, cv=5, scoring='accuracy', random_state=42)

# Perform random search to find the best hyperparameters
random_search.fit(X_train, y_train)

# Print the best hyperparameters
print("Best Hyperparameters:", random_search.best_params_)

# Use the best estimator to make predictions
best_rf = random_search.best_estimator_
y_pred_best_rf = best_rf.predict(X_test)

# Calculate accuracy
accuracy_best_rf = accuracy_score(y_test, y_pred_best_rf)
print("Accuracy after hyperparameter tuning:", accuracy_best_rf)
#--SVM-------------------------------------------------------------------------------------

#For Support Vector Machine (SVM)


# Define the hyperparameters grid
param_grid_svm = {
    'C': [0.1, 1, 10, 100],
    'gamma': [1, 0.1, 0.01, 0.001],
    'kernel': ['linear', 'rbf']
}

# Initialize SVM classifier
svm = SVC()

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


# Naive Bayes doesn't have many hyperparameters to tune, so we'll skip hyperparameter tuning for this model.

# WE ACHEIVED ACCURACY ABOVE 95% IN RANDOM FOREST AND DECISION TREE