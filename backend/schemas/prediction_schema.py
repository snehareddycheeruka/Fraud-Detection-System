# Importing BaseModel
from pydantic import BaseModel

# --------------------------------------------------
# Prediction Request Schema
# --------------------------------------------------

# This schema validates
# incoming frontend data.

class PredictionRequest(BaseModel):

    step: int

    transaction_type: int

    amount: float

    oldbalanceOrg: float

    newbalanceOrig: float

    oldbalanceDest: float

    newbalanceDest: float