# Importing evaluation metrics
from sklearn.metrics import (
    confusion_matrix,
    classification_report,
    precision_score,
    recall_score,
    f1_score
)

# Importing best model
from model_comparison import final_model

# Importing testing dataset
from train_test_split import (
    x_test_data,
    y_test_data
)

# --------------------------------------------------
# Predicting test dataset
# --------------------------------------------------

# The trained final model predicts whether
# transactions are fraudulent or genuine.

predictions = final_model.predict(x_test_data)

# --------------------------------------------------
# Confusion Matrix
# --------------------------------------------------

# Confusion Matrix helps analyze:
#
# True Positives  -> Correct fraud predictions
# True Negatives  -> Correct genuine predictions
# False Positives -> Genuine predicted as fraud
# False Negatives -> Fraud predicted as genuine

conf_matrix = confusion_matrix(
    y_test_data,
    predictions
)

print("\nConfusion Matrix:\n")
print(conf_matrix)

# --------------------------------------------------
# Precision Score
# --------------------------------------------------

# Precision measures:
#
# Out of all predicted fraud transactions,
# how many were actually fraud.

precision = precision_score(
    y_test_data,
    predictions
)

print("\nPrecision Score:")
print(precision)

# --------------------------------------------------
# Recall Score
# --------------------------------------------------

# Recall measures:
#
# Out of all actual fraud transactions,
# how many were correctly detected.

recall = recall_score(
    y_test_data,
    predictions
)

print("\nRecall Score:")
print(recall)

# --------------------------------------------------
# F1 Score
# --------------------------------------------------

# F1 Score balances both:
# - Precision
# - Recall
#
# It is very important for fraud detection
# because datasets are usually imbalanced.

f1 = f1_score(
    y_test_data,
    predictions
)

print("\nF1 Score:")
print(f1)

# --------------------------------------------------
# Classification Report
# --------------------------------------------------

# Classification report provides:
# - precision
# - recall
# - f1-score
# - support

report = classification_report(
    y_test_data,
    predictions
)

print("\nClassification Report:\n")
print(report)

print("\nModel Evaluation Completed Successfully.")