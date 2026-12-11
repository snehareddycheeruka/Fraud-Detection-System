# Importing required libraries
import joblib
import pandas as pd

# --------------------------------------------------
# Loading saved trained model
# --------------------------------------------------

# The saved model is loaded once
# and reused for prediction.

model = joblib.load(
    r"C:\fraud-detection-system\ML_models\saved_models\final_model.pkl"
)

# --------------------------------------------------
# Prediction Function
# --------------------------------------------------

# This function accepts transaction details
# from frontend/backend and predicts whether
# the transaction is fraudulent or genuine.

def predict_transaction(
    step,
    transaction_type,
    amount,
    oldbalanceOrg,
    newbalanceOrig,
    oldbalanceDest,
    newbalanceDest
):

    # Creating input dataframe

    input_data = pd.DataFrame({

        "step": [step],

        "type": [transaction_type],

        "amount": [amount],

        "oldbalanceOrg": [oldbalanceOrg],

        "newbalanceOrig": [newbalanceOrig],

        "oldbalanceDest": [oldbalanceDest],

        "newbalanceDest": [newbalanceDest]

    })

    # Predicting transaction

    prediction = model.predict(input_data)

    # Returning prediction result

    if prediction[0] == 0:

        return "Genuine Transaction"

    else:

        return "Fraudulent Transaction"