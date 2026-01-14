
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
from random import randint
import numpy as np

# Load the data
df = pd.read_csv(r"final_dataframe_cleaned.csv")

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

#--------------------------------------------------------------------------------------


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

# Define the parameter grid to search
param_grid = {
    'n_neighbors': range(1, 21),  # Number of neighbors to consider
    'weights': ['uniform', 'distance'],  # Weight function used in prediction
    'metric': ['euclidean', 'manhattan']  # Distance metric
}

# Create a KNN classifier
knn = KNeighborsClassifier()

# Create a grid search object
grid_search = GridSearchCV(estimator=knn, param_grid=param_grid, cv=5, scoring='accuracy')

# Perform grid search to find the best hyperparameters
grid_search.fit(X_train, y_train)

# Print the best hyperparameters
print("Best Hyperparameters:", grid_search.best_params_)

# Use the best estimator to make predictions
best_knn = grid_search.best_estimator_
y_pred_best_knn = best_knn.predict(X_test)

# Calculate accuracy
accuracy_best_knn = accuracy_score(y_test, y_pred_best_knn)
print("Accuracy after hyperparameter tuning:", accuracy_best_knn)

# Assessing for overfitting, underfitting, or right fit

# Train the model with the best hyperparameters on the entire training set
best_knn.fit(X_train, y_train)

# Predictions on training set
y_train_pred_knn = best_knn.predict(X_train)

# Calculate training accuracy
train_accuracy_knn = accuracy_score(y_train, y_train_pred_knn)

print("Training Accuracy:", train_accuracy_knn)
print("Testing Accuracy:", accuracy_best_knn)

# Diagnose the fit of the model
if train_accuracy_knn > accuracy_best_knn:
    print("The KNN model is overfitting.")
elif train_accuracy_knn < accuracy_best_knn:
    print("The KNN model is underfitting.")
else:
    print("The KNN model is a good fit.")
    
"""
Accuracy after hyperparameter tuning: 0.9396666666666667
Training Accuracy: 1.0
Testing Accuracy: 0.9396666666666667
The KNN model is overfitting.

"""    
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
train_accuracies = []
test_accuracies = []

best_accuracy = 0
best_C = None

# Loop through each regularization parameter
for C in C_values:
    # Initialize logistic regression classifier with the current C value
    logreg = LogisticRegression(C=C)
    
    # Train the model
    logreg.fit(X_train, y_train)
    
    # Make predictions on the training set
    y_train_pred = logreg.predict(X_train)
    
    # Calculate training accuracy
    train_accuracy = accuracy_score(y_train, y_train_pred)
    train_accuracies.append(train_accuracy)
    
    # Make predictions on the test set
    y_test_pred = logreg.predict(X_test)
    
    # Calculate testing accuracy
    test_accuracy = accuracy_score(y_test, y_test_pred)
    test_accuracies.append(test_accuracy)
    
    # Check if this model has the highest testing accuracy so far
    if test_accuracy > best_accuracy:
        best_accuracy = test_accuracy
        best_C = C

# Plot C values vs. training and testing accuracies
plt.plot(C_values, train_accuracies, marker='o', label='Training Accuracy')
plt.plot(C_values, test_accuracies, marker='o', label='Testing Accuracy')
plt.xlabel('C values')
plt.ylabel('Accuracy')
plt.title('Training and Testing Accuracy vs. C values')
plt.xscale('log')
plt.grid(True)
plt.legend()
plt.show()

print("Best Testing Accuracy:", best_accuracy)
print("Best C for Testing Accuracy:", best_C)

# Diagnose the fit of the model
if train_accuracies[-1] > test_accuracies[-1]:
    print("The model is overfitting.")
elif train_accuracies[-1] < test_accuracies[-1]:
    print("The model is underfitting.")
else:
    print("The model is a good fit.")

"""

Best Testing Accuracy: 0.8071666666666667
Best C for Testing Accuracy: 10
The model is underfitting.

"""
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

# Train the model with the best hyperparameters on the entire training set
best_dt.fit(X_train, y_train)

# Predictions on training set
y_train_pred_dt = best_dt.predict(X_train)

# Calculate training accuracy
train_accuracy_dt = accuracy_score(y_train, y_train_pred_dt)

print("Training Accuracy:", train_accuracy_dt)
print("Testing Accuracy:", accuracy_best_dt)

# Diagnose the fit of the model
if train_accuracy_dt > accuracy_best_dt:
    print("The Decision Tree model is overfitting.")
elif train_accuracy_dt < accuracy_best_dt:
    print("The Decision Tree model is underfitting.")
else:
    print("The Decision Tree model is a good fit.")
"""

Accuracy after hyperparameter tuning: 0.9566666666666667
Training Accuracy: 1.0
Testing Accuracy: 0.9566666666666667
The Decision Tree model is overfitting.

"""
#--RANDOM FOREST---------------------------------------------------------------------------------


# Define the hyperparameters grid
param_grid = {
    'n_estimators': [50, 100, 200],
    'max_depth': [None, 10, 20],
    'min_samples_split': [2, 5, 10],
    'min_samples_leaf': [1, 2, 4]
}

# Initialize the Random Forest classifier
rf = RandomForestClassifier(random_state=42)

# Initialize GridSearchCV
grid_search = GridSearchCV(estimator=rf, param_grid=param_grid, cv=5, scoring='accuracy', n_jobs=-1)

# Perform the grid search
grid_search.fit(X_train, y_train)

# Print the best parameters found
print("Best Parameters:", grid_search.best_params_)

# Get the best model
best_rf = grid_search.best_estimator_

# Evaluate the best model
y_pred_best_rf = best_rf.predict(X_test)
accuracy_best_rf = accuracy_score(y_test, y_pred_best_rf)
print("Best Random Forest Accuracy:", accuracy_best_rf)


# Train the model with the best hyperparameters on the entire training set
best_rf.fit(X_train, y_train)

# Predictions on training set
y_train_pred_rf = best_rf.predict(X_train)

# Calculate training accuracy
train_accuracy_rf = accuracy_score(y_train, y_train_pred_rf)

print("Training Accuracy:", train_accuracy_rf)
print("Testing Accuracy:", accuracy_best_rf)

# Diagnose the fit of the model
if train_accuracy_rf > accuracy_best_rf:
    print("The Random Forest model is overfitting.")
elif train_accuracy_rf < accuracy_best_rf:
    print("The Random Forest model is underfitting.")
else:
    print("The Random Forest model is a good fit.")
    
"""

Best Parameters: {'max_depth': None, 'min_samples_leaf': 1, 'min_samples_split': 2, 'n_estimators': 100}
Best Random Forest Accuracy: 0.9655
Training Accuracy: 1.0
Testing Accuracy: 0.9655
The Random Forest model is overfitting.

"""    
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
The SVM model is overfitting.

"""
# Naive Bayes doesn't have many hyperparameters to tune, so we'll skip hyperparameter tuning for this model.

# WE ACHEIVED ACCURACY ABOVE 95% IN RANDOM FOREST AND DECISION TREE

"""

In conclusion, the performance and generalization capabilities of four machine learning models were assessed: K-Nearest Neighbors (KNN), Decision Tree, Random Forest, and Support Vector Machine (SVM).

Firstly, the KNN model with k=1 achieved perfect accuracy on the training set, but its accuracy dropped significantly on the testing set, indicating potential overfitting. This suggests that the model may be too complex and fails to generalize well to unseen data.

Next, the Decision Tree model exhibited high accuracy on both the training and testing sets, although there was a slight drop in accuracy on the testing set compared to the training set. While this may indicate slight overfitting, the model still performed reasonably well overall.

The Random Forest model demonstrated exceptional performance on both the training and testing sets, with robust generalization capabilities. Although there might be some degree of overfitting, the model appeared to be a good fit for the dataset, achieving high accuracy on unseen data.

Lastly, the SVM model showed consistent performance on both the training and testing sets, suggesting good generalization without significant overfitting. This indicates that SVM is a suitable choice for the dataset, providing balanced accuracy on unseen data.

In summary, while each model exhibited varying degrees of performance and potential overfitting, the Random Forest and SVM models emerged as strong contenders due to their robust generalization capabilities and balanced accuracy on unseen data.


"""

#----------------------AUTO -- M--L----PART------------------------------------------------------

#----------autokeras-----------

from tpot import TPOTClassifier


# Define TPOT classifier
tpot = TPOTClassifier(generations=5, population_size=20, verbosity=2, random_state=42)

# Train TPOT model
tpot.fit(X_train, y_train)

# Evaluate TPOT model
y_pred = tpot.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print("TPOT Accuracy:", accuracy)

"""

tpot.fit(X_train, y_train)
Optimization Progress:   0%|          | 0/120 [00:00<?, ?pipeline/s]

Generation 1 - Current best internal CV score: 0.9695833333333332

Generation 2 - Current best internal CV score: 0.9695833333333332

Generation 3 - Current best internal CV score: 0.9695833333333332

Generation 4 - Current best internal CV score: 0.9702916666666667

Generation 5 - Current best internal CV score: 0.9722916666666668

Best pipeline: BernoulliNB(XGBClassifier(input_matrix, learning_rate=0.5, max_depth=9, min_child_weight=8, n_estimators=100, n_jobs=1, subsample=1.0, verbosity=0), alpha=10.0, fit_prior=False)
Out[18]: TPOTClassifier(generations=5, population_size=20, random_state=42, verbosity=2)

# Evaluate TPOT model

y_pred = tpot.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

print("TPOT Accuracy:", accuracy)
TPOT Accuracy: 0.9771666666666666


 The best pipeline consists of a combination of classifiers, including XGBClassifier and BernoulliNB.

The final accuracy of the TPOT model on the testing data is approximately 97.72%
"""

tpot.export('tpot_pipeline.py')

tpot.evaluated_individuals_

tpot.fitted_pipeline_.steps


#---H20.Ai-------------------------------------------------------------------------



import h2o
from h2o.automl import H2OAutoML

h2o.init()

data = h2o.import_file(r"final_dataframe_cleaned.csv")

train, test = data.split_frame(ratios=[0.8], seed=42)

automl = H2OAutoML(max_models=20, seed=42)

automl.train(x=data.columns[:-1], y=data.columns[-1], training_frame=train)

lb = automl.leaderboard
print(lb)

"""

AutoML progress: |                                                               |   0%
16:51:37.412: AutoML: XGBoost is not available; skipping it.
16:51:37.474: _train param, Dropping bad and constant columns: [Vdc]
16:51:37.474: _response param, We have detected that your response column has only 2 unique values (0/1). If you wish to train a binary model instead of a regression model, convert your target column to categorical before training.

AutoML progress: |█                                                              |   1%
16:51:39.561: _train param, Dropping bad and constant columns: [Vdc]
16:51:39.561: _response param, We have detected that your response column has only 2 unique values (0/1). If you wish to train a binary model instead of a regression model, convert your target column to categorical before training.

AutoML progress: |█████▋                                                         |   9%
16:51:55.346: _train param, Dropping bad and constant columns: [Vdc]
16:51:55.346: _response param, We have detected that your response column has only 2 unique values (0/1). If you wish to train a binary model instead of a regression model, convert your target column to categorical before training.

AutoML progress: |██████▊                                                        |  10%
16:52:00.626: _train param, Dropping bad and constant columns: [Vdc]
16:52:00.626: _response param, We have detected that your response column has only 2 unique values (0/1). If you wish to train a binary model instead of a regression model, convert your target column to categorical before training.

AutoML progress: |████████▎                                                      |  13%
16:52:07.321: _train param, Dropping bad and constant columns: [Vdc]
16:52:07.321: _response param, We have detected that your response column has only 2 unique values (0/1). If you wish to train a binary model instead of a regression model, convert your target column to categorical before training.

AutoML progress: |██████████▎                                                    |  16%
16:52:13.671: _train param, Dropping bad and constant columns: [Vdc]
16:52:13.671: _response param, We have detected that your response column has only 2 unique values (0/1). If you wish to train a binary model instead of a regression model, convert your target column to categorical before training.

AutoML progress: |███████████▊                                                   |  18%
16:52:20.247: _train param, Dropping bad and constant columns: [Vdc]
16:52:20.247: _response param, We have detected that your response column has only 2 unique values (0/1). If you wish to train a binary model instead of a regression model, convert your target column to categorical before training.

AutoML progress: |█████████████▌                                                 |  21%
16:52:25.478: _train param, Dropping bad and constant columns: [Vdc]
16:52:25.478: _response param, We have detected that your response column has only 2 unique values (0/1). If you wish to train a binary model instead of a regression model, convert your target column to categorical before training.

AutoML progress: |████████████████                                               |  25%
16:52:35.79: _train param, Dropping bad and constant columns: [Vdc]
16:52:35.79: _response param, We have detected that your response column has only 2 unique values (0/1). If you wish to train a binary model instead of a regression model, convert your target column to categorical before training.

AutoML progress: |██████████████████████████████████████████████████████████████▉| 100%
17:35:24.597: _train param, Dropping unused columns: [Vdc]
17:35:24.597: _response param, We have detected that your response column has only 2 unique values (0/1). If you wish to train a binary model instead of a regression model, convert your target column to categorical before training.
17:35:25.712: _train param, Dropping unused columns: [Vdc]
17:35:25.712: _response param, We have detected that your response column has only 2 unique values (0/1). If you wish to train a binary model instead of a regression model, convert your target column to categorical before training.

AutoML progress: |███████████████████████████████████████████████████████████████ (done)| 100%
Out[8]: 
Model Details
=============
H2OStackedEnsembleEstimator : Stacked Ensemble
Model Key: StackedEnsemble_AllModels_1_AutoML_1_20240424_165137


Model Summary for Stacked Ensemble: 
key                                        value
-----------------------------------------  ----------------
Stacking strategy                          cross_validation
Number of base models (used / total)       7/20
# GBM base models (used / total)           4/10
# DeepLearning base models (used / total)  3/7
# DRF base models (used / total)           0/2
# GLM base models (used / total)           0/1
Metalearner algorithm                      GLM
Metalearner fold assignment scheme         Random
Metalearner nfolds                         5
Metalearner fold_column
Custom metalearner hyperparameters         None

ModelMetricsRegressionGLM: stackedensemble
** Reported on train data. **

MSE: 0.010008473855317453
RMSE: 0.10004236030461024
MAE: 0.04542759619771804
RMSLE: 0.07241283000559517
Mean Residual Deviance: 0.010008473855317453
R^2: 0.9547821721960249
Null degrees of freedom: 10017
Residual degrees of freedom: 10010
Null deviance: 2217.4466482297044
Residual deviance: 100.26489108257024
AIC: -17678.256958425998

ModelMetricsRegressionGLM: stackedensemble
** Reported on cross-validation data. **

MSE: 0.017392284061299917
RMSE: 0.1318798091494673
MAE: 0.05576086462931325
RMSLE: 0.09283554633808049
Mean Residual Deviance: 0.017392284061299917
R^2: 0.9217395947256485
Null degrees of freedom: 24086
Residual degrees of freedom: 24080
Null deviance: 5353.5864748255435
Residual deviance: 418.92794618453115
AIC: -29222.04227174396

Cross-Validation Metrics Summary: 
                        mean       sd           cv_1_valid    cv_2_valid    cv_3_valid    cv_4_valid    cv_5_valid
----------------------  ---------  -----------  ------------  ------------  ------------  ------------  ------------
aic                     -5833.63   180.481      -5728.44      -5782.75      -5746.01      -6154.56      -5756.37
loglikelihood           0          0            0             0             0             0             0
mae                     0.0557436  0.000974059  0.0560831     0.0566288     0.0553571     0.0542301     0.056419
mean_residual_deviance  0.0173868  0.000666353  0.0178825     0.0172159     0.0178571     0.016295      0.0176833
mse                     0.0173868  0.000666353  0.0178825     0.0172159     0.0178571     0.016295      0.0176833
null_deviance           1070.72    15.3946      1071.37       1052.89       1077.34       1092.28       1059.72
r2                      0.92172    0.00373102   0.919124      0.922512      0.919543      0.927932      0.919486
residual_deviance       83.7663    3.53873      86.6407       81.5861       86.6784       78.6396       85.2867
rmse                    0.131839   0.00254932   0.133725      0.131209      0.13363       0.127652      0.132979
rmsle                   0.0928112  0.00175332   0.0946512     0.0921009     0.0940479     0.0902002     0.093056

[tips]
Use `model.explain()` to inspect the model.
--
Use `h2o.display.toggle_user_tips()` to switch on/off this section.
stty: 'standard input': Inappropriate ioctl for device


AutoML started with XGBoost but skipped it for some reason.
It detected a column named "Vdc" and decided to drop it due to potential issues.
It also detected that the response column (the target variable) has only two unique values (0/1), suggesting a binary classification problem.
The AutoML process continued, making progress until completion.
The final model appears to be a Stacked Ensemble model, which is a combination of several base models. The Stacked Ensemble has been trained on the provided dataset, and metrics such as MSE, RMSE, MAE, R^2, and others have been computed both on the training data and during cross-validation.

"""

best_model = automl.leader
predictions = best_model.predict(test)
"""

tacked Ensemble model based on the leaderboard you provided earlier. The predictions have been made on the test dataset, and the process is complete.

"""

h2o.shutdown()
