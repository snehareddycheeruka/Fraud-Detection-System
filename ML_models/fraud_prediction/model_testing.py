# Importing accuracy score
from sklearn.metrics import accuracy_score

# Importing trained models
from model_training import (
    trained_logistic_model,
    trained_decision_tree_model,
    trained_random_forest_model
)

# Importing testing dataset
from train_test_split import (
    x_test_data,
    y_test_data
)

# --------------------------------------------------
# Logistic Regression Testing Accuracy
# --------------------------------------------------

# Predicting testing dataset

logistic_test_predictions = (
    trained_logistic_model.predict(x_test_data)
)

# Calculating testing accuracy

logistic_test_accuracy = accuracy_score(
    y_test_data,
    logistic_test_predictions
)

print("\nLogistic Regression Testing Accuracy:")
print(logistic_test_accuracy)

# --------------------------------------------------
# Decision Tree Testing Accuracy
# --------------------------------------------------

decision_tree_test_predictions = (
    trained_decision_tree_model.predict(x_test_data)
)

decision_tree_test_accuracy = accuracy_score(
    y_test_data,
    decision_tree_test_predictions
)

print("\nDecision Tree Testing Accuracy:")
print(decision_tree_test_accuracy)

# --------------------------------------------------
# Random Forest Testing Accuracy
# --------------------------------------------------

random_forest_test_predictions = (
    trained_random_forest_model.predict(x_test_data)
)

random_forest_test_accuracy = accuracy_score(
    y_test_data,
    random_forest_test_predictions
)

print("\nRandom Forest Testing Accuracy:")
print(random_forest_test_accuracy)

# --------------------------------------------------
# Selecting Best Model
# --------------------------------------------------

model_accuracies = {

    "Logistic Regression":
    logistic_test_accuracy,

    "Decision Tree":
    decision_tree_test_accuracy,

    "Random Forest":
    random_forest_test_accuracy
}

best_model = max(
    model_accuracies,
    key=model_accuracies.get
)

print("\nBest Performing Model:")
print(best_model)

# --------------------------------------------------
# Exporting Best Model
# --------------------------------------------------

if best_model == "Logistic Regression":

    final_model = trained_logistic_model

elif best_model == "Decision Tree":

    final_model = trained_decision_tree_model

else:

    final_model = trained_random_forest_model

print("\nModel Testing Completed Successfully.")
