# Importing pandas library for data handling
import pandas as pd

# --------------------------------------------------
# STEP 1: Load the raw fraud detection dataset
# --------------------------------------------------

# Reading CSV file from raw_data folder
df = pd.read_csv(
    "C:\\fraud-detection-system\\datasets\\raw_data\\fraud_detection_raw.csv"
)

# --------------------------------------------------
# STEP 2: Display first 5 rows of dataset
# --------------------------------------------------

# head() helps us quickly inspect the dataset
print("\nFirst 5 Rows of Dataset:\n")
print(df.head())

# --------------------------------------------------
# STEP 3: Display dataset information
# --------------------------------------------------

# info() shows:
# - column names
# - data types
# - null values
# - total entries
print("\nDataset Information:\n")
print(df.info())

# --------------------------------------------------
# STEP 4: Display dataset shape
# --------------------------------------------------

# shape gives:
# (number of rows, number of columns)
print("\nDataset Shape:\n")
print(df.shape)