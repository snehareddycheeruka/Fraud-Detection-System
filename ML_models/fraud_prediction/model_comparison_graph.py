# Importing libraries

import matplotlib.pyplot as plt

# --------------------------------------------------
# Model Names
# --------------------------------------------------

models = [

    "Logistic Regression",

    "Decision Tree",

    "Random Forest"
]

# --------------------------------------------------
# Accuracy Scores
# --------------------------------------------------

accuracies = [

    0.99917,

    0.99995,

    0.99996
]

# --------------------------------------------------
# Plotting Graph
# --------------------------------------------------

plt.figure(figsize=(10, 6))

bars = plt.bar(

    models,

    accuracies
)

# Adding accuracy values above bars

for bar in bars:

    height = bar.get_height()

    plt.text(

        bar.get_x() + bar.get_width() / 2,

        height,

        f"{height:.5f}",

        ha='center'
    )

plt.title(

    "Model Accuracy Comparison"
)

plt.xlabel(

    "Machine Learning Models"
)

plt.ylabel(

    "Accuracy"
)

plt.ylim(

    0.999,

    1.0
)

plt.savefig(

    r"C:\fraud-detection-system\Visualisations\model_accuracy_comparison.png"
)

plt.show()

print(

    "\nModel Comparison Graph Generated Successfully."
)