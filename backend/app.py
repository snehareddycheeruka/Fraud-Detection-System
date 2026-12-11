# Importing FastAPI
from fastapi import FastAPI

# Importing CORS middleware
from fastapi.middleware.cors import (
    CORSMiddleware
)

# Importing prediction routes
from backend.routes.prediction_routes import (
    router
)

# --------------------------------------------------
# Creating FastAPI Application
# --------------------------------------------------

app = FastAPI()

# --------------------------------------------------
# CORS Configuration
# --------------------------------------------------

app.add_middleware(

    CORSMiddleware,

    allow_origins=[

        "http://localhost:5173",

        "http://127.0.0.1:5173"
    ],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"]
)

# --------------------------------------------------
# Registering Routes
# --------------------------------------------------

app.include_router(router)