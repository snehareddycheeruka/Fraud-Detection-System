# Importing joblib
import joblib

# --------------------------------------------------
# Loading Saved Machine Learning Model
# --------------------------------------------------

# The trained Random Forest model
# is loaded once when backend starts.

model = joblib.load(

    r"C:\fraud-detection-system\ML_models\saved_models\final_model.pkl"
)