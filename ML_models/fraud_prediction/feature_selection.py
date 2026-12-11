# Importing pandas library
import pandas as pd

# Loading cleaned dataset
#
# The cleaned dataset is used because:
# - missing values are removed
# - duplicate records are removed
# - outliers are handled
# - categorical values are encoded

df = pd.read_csv(
    r"C:\fraud-detection-system\datasets\processed_data\fraud_detection_cleaned.csv"
)

# Displaying all dataset columns helps identify:
# - useful features
# - unnecessary columns
# - target column

print("\nDataset Columns:\n")
print(df.columns)

# Removing unnecessary columns
#
# nameOrig and nameDest:
# - contain unique transaction IDs
# - do not help detect fraud patterns
# - increase unnecessary complexity
#
# isFlaggedFraud:
# - is system-generated information
# - may cause data leakage
# - can bias the model

df.drop(
    ["nameOrig", "nameDest", "isFlaggedFraud"],
    axis=1,
    inplace=True
)

# Features (X):
# Independent variables used for prediction

X = df.drop("isFraud", axis=1)

# Target variable (y):
#
# 0 -> Genuine Transaction
# 1 -> Fraudulent Transaction

y = df["isFraud"]

# Displaying selected features

print("\nSelected Features:\n")
print(X.columns)

print("\nTarget Column:")
print(y.name)

# Displaying dataset shape

print("\nFeature Dataset Shape:")
print(X.shape)

# Exporting variables for reuse
# in other modules

selected_features = X
target_variable = y

print("\nFeature Selection Completed Successfully.")