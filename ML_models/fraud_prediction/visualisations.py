# Importing required libraries

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# --------------------------------------------------
# STEP 1: Creating Visualisations Folder
# --------------------------------------------------

os.makedirs(

    r"C:\fraud-detection-system\Visualisations",

    exist_ok=True
)

# --------------------------------------------------
# STEP 2: Loading Dataset
# --------------------------------------------------

df = pd.read_csv(

    r"C:\fraud-detection-system\datasets\processed_data\fraud_detection_cleaned.csv"
)

# --------------------------------------------------
# STEP 3: Taking Sample Data
# --------------------------------------------------

# Using sample data because
# full dataset contains millions of rows.

sample_df = df.sample(

    n=50000,

    random_state=42
)

# --------------------------------------------------
# STEP 4: Fraud vs Genuine Pie Chart
# --------------------------------------------------

fraud_counts = df["isFraud"].value_counts()

plt.figure(figsize=(7, 7))

plt.pie(

    fraud_counts,

    labels=["Genuine", "Fraud"],

    autopct="%1.2f%%",

    startangle=90
)

plt.title(

    "Fraud vs Genuine Transactions"
)

plt.savefig(

    r"C:\fraud-detection-system\Visualisations\fraud_pie_chart.png"
)

plt.show()


# --------------------------------------------------
# STEP 6: Overall Transaction Type Distribution
# --------------------------------------------------

plt.figure(figsize=(10, 6))

sns.countplot(

    x=sample_df["type"].map({

        0: "Cash In",

        1: "Cash Out",

        2: "Payment",

        3: "Transfer",

        4: "Debit"
    })
)
plt.title(

    "Transaction Type Distribution"
)

plt.xlabel(

    "Transaction Type"
)

plt.ylabel(

    "Count"
)

plt.savefig(

    r"C:\fraud-detection-system\Visualisations\transaction_type_distribution.png"
)

plt.show()


# --------------------------------------------------
# STEP 8: Fraud vs Genuine Amount Comparison
# --------------------------------------------------

plt.figure(figsize=(10, 6))

sns.boxplot(

    x="isFraud",

    y=np.log1p(sample_df["amount"]),

    data=sample_df
)

plt.title(

    "Fraud vs Genuine Transaction Amounts"
)

plt.xlabel(

    "Fraud Status"
)

plt.ylabel(

    "Log(Transaction Amount)"
)

plt.savefig(

    r"C:\fraud-detection-system\Visualisations\fraud_amount_boxplot.png"
)

plt.show()

# --------------------------------------------------
# STEP 9: Correlation Heatmap
# --------------------------------------------------

plt.figure(figsize=(12, 8))

numeric_data = sample_df.select_dtypes(include=np.number)

correlation_matrix = numeric_data.corr()

sns.heatmap(

    correlation_matrix,

    cmap="coolwarm",

    annot=True
)

plt.title(

    "Feature Correlation Heatmap"
)

plt.savefig(

    r"C:\fraud-detection-system\Visualisations\correlation_heatmap.png"
)

plt.show()



# --------------------------------------------------
# STEP 11: Average Transaction Amount by Type
# --------------------------------------------------


sample_df = sample_df[
    sample_df["type"] != 4
]
# Replacing encoded values with
# actual transaction type names.

transaction_names = {

    0: "Cash In",

    1: "Cash Out",

    2: "Payment",

    3: "Transfer"
}

# Creating average transaction amounts

average_amount = sample_df.groupby(

    "type"
)["amount"].mean()

# Converting numeric labels to names

average_amount.index = average_amount.index.map(

    transaction_names
)

# Plotting graph

plt.figure(figsize=(10, 6))

average_amount.plot(

    kind="bar"
)

plt.title(

    "Average Transaction Amount by Type"
)

plt.xlabel(

    "Transaction Type"
)

plt.ylabel(

    "Average Amount"
)

plt.xticks(rotation=0)

plt.savefig(

    r"C:\fraud-detection-system\Visualisations\average_amount_by_type.png"
)

plt.show()

# --------------------------------------------------
# STEP 10: Scatter Plot for Outlier Detection
# --------------------------------------------------

# This scatter plot highlights
# extremely high transaction amounts
# and abnormal transaction behavior.

plt.figure(figsize=(12, 6))

# Using sample data for better visualization

scatter_sample = sample_df.sample(

    n=5000,

    random_state=42
)

sns.scatterplot(

    x=range(len(scatter_sample)),

    y=np.log1p(scatter_sample["amount"]),

    hue=scatter_sample["isFraud"],

    palette={

        0: "lightblue",

        1: "black"
    },

    alpha=0.7
)

plt.title(

    "Outlier Detection Using Transaction Amount"
)

plt.xlabel(

    "Sample Transaction Index"
)

plt.ylabel(

    "Log(Transaction Amount)"
)

from matplotlib.lines import Line2D

legend_elements = [

    Line2D(
        [0],
        [0],
        marker='o',
        color='w',
        label='Genuine',
        markerfacecolor='lightblue',
        markersize=10
    ),

    Line2D(
        [0],
        [0],
        marker='o',
        color='w',
        label='Fraud',
        markerfacecolor='black',
        markersize=10
    )
]

plt.legend(

    handles=legend_elements,

    title="Fraud Status"
)

plt.savefig(

    r"C:\fraud-detection-system\Visualisations\outlier_scatterplot.png"
)

plt.show()