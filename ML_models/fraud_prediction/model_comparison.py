# Importing accuracy score function
from sklearn.metrics import accuracy_score

# Importing trained models
from model_training import (
    trained_logistic_model,
    trained_decision_tree_model,
    trained_random_forest_model
)

# Importing testing datasets
from train_test_split import (
    x_test_data,
    y_test_data
)

# --------------------------------------------------
# Logistic Regression Accuracy
# --------------------------------------------------

# Predicting test data using Logistic Regression

logistic_predictions = trained_logistic_model.predict(
    x_test_data
)

# Calculating accuracy score

logistic_accuracy = accuracy_score(
    y_test_data,
    logistic_predictions
)

print("\nLogistic Regression Accuracy:")
print(logistic_accuracy)

# --------------------------------------------------
# Decision Tree Accuracy
# --------------------------------------------------

# Predicting test data using Decision Tree

decision_tree_predictions = (
    trained_decision_tree_model.predict(
        x_test_data
    )
)

# Calculating accuracy score

decision_tree_accuracy = accuracy_score(
    y_test_data,
    decision_tree_predictions
)

print("\nDecision Tree Accuracy:")
print(decision_tree_accuracy)

# --------------------------------------------------
# Random Forest Accuracy
# --------------------------------------------------

# Predicting test data using Random Forest

random_forest_predictions = (
    trained_random_forest_model.predict(
        x_test_data
    )
)

# Calculating accuracy score

random_forest_accuracy = accuracy_score(
    y_test_data,
    random_forest_predictions
)

print("\nRandom Forest Accuracy:")
print(random_forest_accuracy)

# --------------------------------------------------
# Selecting Best Model
# --------------------------------------------------

# Creating dictionary of model accuracies

model_accuracies = {
    "Logistic Regression": logistic_accuracy,
    "Decision Tree": decision_tree_accuracy,
    "Random Forest": random_forest_accuracy
}

# Finding best performing model

best_model = max(
    model_accuracies,
    key=model_accuracies.get
)

print("\nBest Performing Model:")
print(best_model)

# --------------------------------------------------
# Exporting best model
# --------------------------------------------------

if best_model == "Logistic Regression":
    final_model = trained_logistic_model

elif best_model == "Decision Tree":
    final_model = trained_decision_tree_model

else:
    final_model = trained_random_forest_model

print("\nModel Comparison Completed Successfully.")