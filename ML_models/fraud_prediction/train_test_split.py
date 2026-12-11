# Importing train_test_split function
from sklearn.model_selection import train_test_split

# Importing already prepared features
# and target variable from feature_selection.py

from feature_selection import (
    selected_features,
    target_variable
)

# Splitting dataset into:
#
# 80% Training Data
# 20% Testing Data
#
# Training data is used for learning.
# Testing data is used for evaluation.

X_train, X_test, y_train, y_test = train_test_split(
    selected_features,
    target_variable,
    test_size=0.2,
    random_state=42
)

# Displaying dataset shapes helps verify
# successful dataset splitting

print("\nTraining Feature Shape:")
print(X_train.shape)

print("\nTesting Feature Shape:")
print(X_test.shape)

print("\nTraining Target Shape:")
print(y_train.shape)

print("\nTesting Target Shape:")
print(y_test.shape)

# Exporting split datasets
# for model training and evaluation

x_train_data = X_train
x_test_data = X_test

y_train_data = y_train
y_test_data = y_test

print("\nTrain-Test Split Completed Successfully.")