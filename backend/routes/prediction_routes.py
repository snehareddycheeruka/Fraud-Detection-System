# Importing APIRouter
from fastapi import APIRouter

# Importing schema
from backend.schemas.prediction_schema import (
    PredictionRequest
)

# Importing service
from backend.services.prediction_service import (
    analyze_transaction
)

# --------------------------------------------------
# Creating Router
# --------------------------------------------------

router = APIRouter()

# --------------------------------------------------
# Home Route
# --------------------------------------------------

@router.get("/")

def home():

    return {

        "message":
        "Fraud Detection Backend Running"
    }

# --------------------------------------------------
# Prediction Route
# --------------------------------------------------

@router.post("/predict")

def predict(
    payload: PredictionRequest
):

    result = analyze_transaction(
        payload
    )

    return result