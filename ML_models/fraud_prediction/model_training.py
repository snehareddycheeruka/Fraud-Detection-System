# Importing machine learning models
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

# Importing training and testing datasets
from train_test_split import (
    x_train_data,
    x_test_data,
    y_train_data,
    y_test_data
)

# --------------------------------------------------
# Logistic Regression Model
# --------------------------------------------------

# Logistic Regression is a simple and efficient
# classification algorithm commonly used for
# binary prediction problems.

logistic_model = LogisticRegression(max_iter=1000, class_weight="balanced")

# Training Logistic Regression model
logistic_model.fit(x_train_data, y_train_data)

print("\nLogistic Regression Model Trained Successfully.")

# --------------------------------------------------
# Decision Tree Model
# --------------------------------------------------

# Decision Tree creates rule-based decision paths
# for classification and prediction.

decision_tree_model = DecisionTreeClassifier(
    random_state=42,
    class_weight="balanced"
)

# Training Decision Tree model
decision_tree_model.fit(x_train_data, y_train_data)

print("\nDecision Tree Model Trained Successfully.")

# --------------------------------------------------
# Random Forest Model
# --------------------------------------------------

# Random Forest combines multiple decision trees
# to improve prediction accuracy and reduce overfitting.

random_forest_model = RandomForestClassifier(
    n_estimators=10,
    random_state=42,
    class_weight="balanced",
    n_jobs=-1
)

# Training Random Forest model
random_forest_model.fit(x_train_data, y_train_data)

print("\nRandom Forest Model Trained Successfully.")

# --------------------------------------------------
# Exporting trained models
# --------------------------------------------------

# These trained models are exported for:
# - model comparison
# - evaluation
# - prediction
# - saving models

trained_logistic_model = logistic_model
trained_decision_tree_model = decision_tree_model
trained_random_forest_model = random_forest_model

print("\nAll Models Trained Successfully.")