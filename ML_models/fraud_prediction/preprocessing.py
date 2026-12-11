# Importing required libraries
import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder

# --------------------------------------------------
# STEP 1: Load raw dataset
# --------------------------------------------------

# Reading original fraud detection dataset
df = pd.read_csv(
    "C:\\fraud-detection-system\\datasets\\raw_data\\fraud_detection_raw.csv"
)

# --------------------------------------------------
# STEP 2: Display initial dataset shape
# --------------------------------------------------

print("\nInitial Dataset Shape:")
print(df.shape)

# --------------------------------------------------
# STEP 3: Check missing values
# --------------------------------------------------

# Missing values can reduce model accuracy
# and create incorrect predictions
print("\nMissing Values Before Cleaning:\n")
print(df.isnull().sum())

# --------------------------------------------------
# STEP 4: Remove missing values
# --------------------------------------------------

# Removing rows containing null values
# to improve data quality
df.dropna(inplace=True)

# --------------------------------------------------
# STEP 5: Remove duplicate values
# --------------------------------------------------

# Duplicate records may bias the model
# and affect prediction performance
duplicate_count = df.duplicated().sum()

print("\nDuplicate Rows:")
print(duplicate_count)

# Removing duplicate rows
df.drop_duplicates(inplace=True)

# --------------------------------------------------
# STEP 6: Convert categorical values to numerical
# --------------------------------------------------

# Machine Learning models cannot understand
# text/categorical values directly.
# Therefore Label Encoding is performed.

label_encoder = LabelEncoder()

# Encoding transaction type column
df["type"] = label_encoder.fit_transform(df["type"])

print("\nCategorical Values Encoded Successfully")

# Displaying encoded transaction type values

transaction_mapping = dict(
    zip(
        label_encoder.classes_,
        label_encoder.transform(label_encoder.classes_)
    )
)

print("\nTransaction Type Encoding:\n")
print(transaction_mapping)


"""
# --------------------------------------------------
# STEP 7: Outlier Detection and Removal
# --------------------------------------------------

# Outliers are abnormal extreme values
# that can negatively affect model training

# Selecting numerical columns
numerical_columns = [
    "amount",
    "oldbalanceOrg",
    "newbalanceOrig",
    "oldbalanceDest",
    "newbalanceDest"
]

# Using IQR method for outlier removal
for column in numerical_columns:

    # Calculating Q1 and Q3
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)

    # Calculating Interquartile Range
    IQR = Q3 - Q1

    # Defining lower and upper limits
    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    # Removing outliers
    df = df[
        (df[column] >= lower_limit) &
        (df[column] <= upper_limit)
    ]
"""
# --------------------------------------------------
# STEP 8: Check data types
# --------------------------------------------------

# Displaying datatypes helps identify
# numerical features after preprocessing
print("\nDataset Data Types:\n")
print(df.dtypes)

# --------------------------------------------------
# STEP 9: Display final dataset shape
# --------------------------------------------------

print("\nFinal Dataset Shape After Cleaning:")
print(df.shape)

# --------------------------------------------------
# STEP 10: Save cleaned dataset
# --------------------------------------------------

# Saving cleaned dataset separately
# while preserving original raw dataset
df.to_csv(
    r"C:\fraud-detection-system\datasets\processed_data\fraud_detection_cleaned.csv",
    index=False
)

print("\nCleaned dataset saved successfully.")