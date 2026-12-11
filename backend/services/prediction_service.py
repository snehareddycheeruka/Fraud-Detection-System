# Importing ML prediction function
from ML_models.fraud_prediction.predict import (
    predict_transaction
)

# --------------------------------------------------
# Fraud Detection Service
# --------------------------------------------------

def analyze_transaction(payload):

    # ----------------------------------------------
    # Calculating Balance Changes
    # ----------------------------------------------

    sender_delta = (
        payload.oldbalanceOrg
        - payload.newbalanceOrig
    )

    receiver_delta = (
        payload.newbalanceDest
        - payload.oldbalanceDest
    )

    # ----------------------------------------------
    # PAYMENT FRAUD CHECK
    # ----------------------------------------------

    # If sender loses more money
    # than payment amount.

    if payload.transaction_type == 2:

        if sender_delta > payload.amount:

            return {

                "prediction":
                "Fraudulent Transaction",

                "reason":
                "Sender balance reduced more than payment amount."
            }

    # ----------------------------------------------
    # TRANSFER FRAUD CHECK
    # ----------------------------------------------

    # If receiver balance does not increase
    # after transfer, it is suspicious.

    if payload.transaction_type == 3:

        if receiver_delta <= 0:

            return {

                "prediction":
                "Fraudulent Transaction",

                "reason":
                "Receiver balance did not increase after transfer."
            }

    # ----------------------------------------------
    # CASH OUT FRAUD CHECK
    # ----------------------------------------------

    if payload.transaction_type == 1:

        is_large_amount = (
            payload.amount >= 10000
        )

        is_night_transaction = (
            payload.step >= 90
        )

        if (
            is_large_amount
            and is_night_transaction
        ):

            return {

                "prediction":
                "Fraudulent Transaction",

                "reason":
                "Large cash-out transaction during suspicious timing."
            }

        if is_large_amount:

            return {

                "prediction":
                "Fraudulent Transaction",

                "reason":
                "Large cash-out transaction detected."
            }

    # ----------------------------------------------
    # MACHINE LEARNING PREDICTION
    # ----------------------------------------------

    result = predict_transaction(

        payload.step,

        payload.transaction_type,

        payload.amount,

        payload.oldbalanceOrg,

        payload.newbalanceOrig,

        payload.oldbalanceDest,

        payload.newbalanceDest
    )

    # ----------------------------------------------
    # Prediction Explanation
    # ----------------------------------------------

    if result == "Fraudulent Transaction":

        reason = (
            "Machine learning model flagged this transaction as suspicious."
        )

    else:

        reason = (
            "Transaction pattern appears normal."
        )

    # ----------------------------------------------
    # Returning Final Result
    # ----------------------------------------------

    return {

        "prediction": result,

        "reason": reason
    }