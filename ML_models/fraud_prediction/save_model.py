# Importing joblib library
#
# joblib is used to save and load
# trained machine learning models.

import joblib

# Importing final selected model
from model_comparison import final_model

# --------------------------------------------------
# Saving trained model
# --------------------------------------------------

# The best performing model is saved
# as a .pkl file so that:
#
# - retraining is not required every time
# - backend can directly use the model
# - frontend predictions become faster
# - deployment becomes easier

joblib.dump(
    final_model,
    r"C:\fraud-detection-system\ML_models\saved_models\final_model.pkl"
)

print("\nFinal Model Saved Successfully.")