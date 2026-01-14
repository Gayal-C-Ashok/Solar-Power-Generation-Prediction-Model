# -*- coding: utf-8 -*-
"""
Created on Fri Apr 19 18:23:53 2024

@author: gayal
"""

import pandas as pd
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
accuracy_train_logreg = accuracy_score(y_train, logreg.predict(X_train))
print("Logistic Regression Accuracy:", accuracy_logreg)
print("Logistic Regression Training Set Accuracy:", accuracy_train_logreg)

# Decision Tree
dt = DecisionTreeClassifier()
dt.fit(X_train, y_train)
y_pred_dt = dt.predict(X_test)
accuracy_dt = accuracy_score(y_test, y_pred_dt)
accuracy_train_dt = accuracy_score(y_train, dt.predict(X_train))
print("Decision Tree Accuracy:", accuracy_dt)
print("Decision Tree Training Set Accuracy:", accuracy_train_dt)

# Random Forest
rf = RandomForestClassifier()
rf.fit(X_train, y_train)
y_pred_rf = rf.predict(X_test)
accuracy_rf = accuracy_score(y_test, y_pred_rf)
accuracy_train_rf = accuracy_score(y_train, rf.predict(X_train))
print("Random Forest Accuracy:", accuracy_rf)
print("Random Forest Training Set Accuracy:", accuracy_train_rf)

# Support Vector Machines (SVM)
svm = SVC()
svm.fit(X_train, y_train)
y_pred_svm = svm.predict(X_test)
accuracy_svm = accuracy_score(y_test, y_pred_svm)
accuracy_train_svm = accuracy_score(y_train, svm.predict(X_train))
print("SVM Accuracy:", accuracy_svm)
print("SVM Training Set Accuracy:", accuracy_train_svm)

# Naive Bayes
nb = GaussianNB()
nb.fit(X_train, y_train)
y_pred_nb = nb.predict(X_test)
accuracy_nb = accuracy_score(y_test, y_pred_nb)
accuracy_train_nb = accuracy_score(y_train, nb.predict(X_train))
print("Naive Bayes Accuracy:", accuracy_nb)
print("Naive Bayes Training Set Accuracy:", accuracy_train_nb)

# K-Nearest Neighbors (KNN)
k_values = range(1, 21)  # Choose any range you want to explore
accuracies = []

# Loop through different k values for KNN
for k in k_values:
    # Initialize KNN classifier with current k value
    knn = KNeighborsClassifier(n_neighbors=k)
    # Train the KNN model
    knn.fit(X_train, y_train)
    # Make predictions on the test set
    y_pred = knn.predict(X_test)
    # Calculate accuracy and store it
    accuracy = accuracy_score(y_test, y_pred)
    accuracies.append(accuracy)

# Plot the accuracy vs. k value graph
import matplotlib.pyplot as plt
plt.figure(figsize=(10, 6))
plt.plot(k_values, accuracies, marker='o', linestyle='-')
plt.title('Accuracy vs. K Value')
plt.xlabel('K Value')
plt.ylabel('Accuracy')
plt.xticks(k_values)
plt.grid(True)
plt.show()

# Select the best k value with the highest accuracy
best_k = k_values[accuracies.index(max(accuracies))]
# Initialize KNN classifier with the best k value
knn = KNeighborsClassifier(n_neighbors=best_k)
# Train the KNN model
knn.fit(X_train, y_train)
# Make predictions on the test set
y_pred_knn = knn.predict(X_test)
# Calculate accuracy
accuracy_knn = accuracy_score(y_test, y_pred_knn)
# Calculate training set accuracy
accuracy_train_knn = accuracy_score(y_train, knn.predict(X_train))
print("KNN Accuracy (k={}):".format(best_k), accuracy_knn)
print("KNN Training Set Accuracy (k={}):".format(best_k), accuracy_train_knn)

# Perform hyperparameter tuning for Decision Tree
param_grid_dt = {
    'criterion': ['gini', 'entropy'],
    'max_depth': [None, 10, 20, 30],
    'min_samples_split': [2, 5, 10],
    'min_samples_leaf': [1, 2, 4],
    'max_features': ['sqrt', 'log2', None]
}
dt = DecisionTreeClassifier()
grid_search_dt = GridSearchCV(estimator=dt, param_grid=param_grid_dt, cv=5, scoring='accuracy')
grid_search_dt.fit(X_train, y_train)
best_dt = grid_search_dt.best_estimator_
y_pred_best_dt = best_dt.predict(X_test)
accuracy_best_dt = accuracy_score(y_test, y_pred_best_dt)
accuracy_train_best_dt = accuracy_score(y_train, best_dt.predict(X_train))
print("Best Decision Tree Accuracy:", accuracy_best_dt)
print("Decision Tree Training Set Accuracy for Best Model:", accuracy_train_best_dt)

# Perform hyperparameter tuning for Random Forest
param_grid_rf = {
    'n_estimators': [50, 100, 200],
    'max_depth': [None, 10, 20],
    'min_samples_split': [2, 5, 10],
    'min_samples_leaf': [1, 2, 4]
}
rf = RandomForestClassifier(random_state=42)
grid_search_rf = GridSearchCV(estimator=rf, param_grid=param_grid_rf, cv=5, scoring='accuracy', n_jobs=-1)
grid_search_rf.fit(X_train, y_train)
best_rf = grid_search_rf.best_estimator_
y_pred_best_rf = best_rf.predict(X_test)
accuracy_best_rf = accuracy_score(y_test, y_pred_best_rf)
accuracy_train_best_rf = accuracy_score(y_train, best_rf.predict(X_train))
print("Best Random Forest Accuracy:", accuracy_best_rf)
print("Random Forest Training Set Accuracy for Best Model:", accuracy_train_best_rf)

# Perform hyperparameter tuning for SVM
param_grid_svm = {
    'C': [0.1, 1, 10, 100],
    'gamma': [1, 0.1, 0.01, 0.001],
    'kernel': ['linear', 'rbf']
}
svm = SVC()
grid_search_svm = GridSearchCV(estimator=svm, param_grid=param_grid_svm, cv=5, scoring='accuracy', n_jobs=-1)
grid_search_svm.fit(X_train, y_train)
best_svm = grid_search_svm.best_estimator_
y_pred_best_svm = best_svm.predict(X_test)
accuracy_best_svm = accuracy_score(y_test, y_pred_best_svm)
accuracy_train_best_svm = accuracy_score(y_train, best_svm.predict(X_train))
print("Best SVM Accuracy:", accuracy_best_svm)
print("SVM Training Set Accuracy for Best Model:", accuracy_train_best_svm)

# Naive Bayes doesn't require hyperparameter tuning



'''*K-Nearest Neighbors (KNN):*
- *Accuracy (k=1):* The model correctly predicts 92.3% of the test data, but it's perfect on the training data (100% accuracy).
- *Evaluation:* This suggests the model may be memorizing the training data too well (overfitting) and might not perform as well on new data.

*Decision Tree:*
- *Best Accuracy:* The model correctly predicts 95.6% of the test data and is perfect on the training data (100% accuracy).
- *Evaluation:* While it may be slightly overfitting, it still performs reasonably well on new data.

*Random Forest:*
- *Best Accuracy:* The model correctly predicts 96.55% of the test data and is perfect on the training data (100% accuracy).
- *Evaluation:* Similar to Decision Tree, it may be slightly overfitting, but it's performing well on new data.

*Support Vector Machine (SVM):*
- *Best Accuracy:* The model correctly predicts 94.73% of the test data and is close on the training data (94.78% accuracy).
- *Evaluation:* Both training and testing accuracies are similar, suggesting it's not overfitting. SVM seems to be a good fit for the data.'''