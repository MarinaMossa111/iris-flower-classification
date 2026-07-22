from pathlib import Path
from enum import Enum
import json

import joblib
import numpy as np

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from database import (
    create_database,
    save_prediction,
    get_latest_prediction
)


# ======================================================
# FastAPI
# ======================================================

app = FastAPI(
    title="Iris Flower Classification API",
    description="Predict Iris flower species using multiple Machine Learning models.",
    version="1.0.0",
)


# Create database
create_database()



# ======================================================
# CORS
# ======================================================

app.add_middleware(
    CORSMiddleware,

    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],

    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



# ======================================================
# Paths
# ======================================================

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_DIR = BASE_DIR / "models"



# ======================================================
# Load Models
# ======================================================

models = {

    "logistic_regression": {

        "name": "Logistic Regression",

        "model": joblib.load(
            MODEL_DIR / "logistic_regression.pkl"
        )

    },


    "knn": {

        "name": "K-Nearest Neighbors",

        "model": joblib.load(
            MODEL_DIR / "knn.pkl"
        )

    },


    "decision_tree": {

        "name": "Decision Tree",

        "model": joblib.load(
            MODEL_DIR / "decision_tree.pkl"
        )

    },


    "random_forest": {

        "name": "Random Forest",

        "model": joblib.load(
            MODEL_DIR / "random_forest.pkl"
        )

    }

}



scaler = joblib.load(
    MODEL_DIR / "scaler.pkl"
)


label_encoder = joblib.load(
    MODEL_DIR / "label_encoder.pkl"
)



# ======================================================
# Load Model Results
# ======================================================

with open(
    MODEL_DIR / "model_results.json",
    "r"
) as file:

    model_results = json.load(file)



# ======================================================
# Model Enum
# ======================================================

class ModelType(str, Enum):

    logistic_regression = "logistic_regression"

    knn = "knn"

    decision_tree = "decision_tree"

    random_forest = "random_forest"



# ======================================================
# Request Model
# ======================================================

class IrisFeatures(BaseModel):

    model: ModelType = Field(
        default=ModelType.random_forest
    )

    sepal_length: float

    sepal_width: float

    petal_length: float

    petal_width: float



# ======================================================
# Response Model
# ======================================================

class PredictionResponse(BaseModel):

    selected_model: str

    prediction: str

    confidence: float



# ======================================================
# Home Endpoint
# ======================================================

@app.get("/")
def home():

    return {

        "message": "Welcome to the Iris Flower Classification API!",

        "available_models": [

            model["name"]

            for model in models.values()

        ],

        "endpoints": {

            "prediction": "/predict",

            "models_info": "/models",

            "latest_prediction": "/latest_prediction"

        }

    }



# ======================================================
# Models Endpoint
# ======================================================

@app.get("/models")
def get_models():

    results = []


    for name, info in model_results.items():

        results.append({

            "model": name,

            "accuracy":
            f"{info['accuracy'] * 100:.2f}%",

            "precision":
            f"{info['precision'] * 100:.2f}%",

            "recall":
            f"{info['recall'] * 100:.2f}%",

            "f1_score":
            f"{info['f1_score'] * 100:.2f}%"

        })


    return {

        "models": results

    }



# ======================================================
# Prediction Endpoint
# ======================================================

@app.post(
    "/predict",
    response_model=PredictionResponse
)
def predict(features: IrisFeatures):


    selected = models.get(
        features.model.value
    )


    if selected is None:

        raise HTTPException(

            status_code=400,

            detail="Model not available"

        )



    input_data = np.array([

        [

            features.sepal_length,

            features.sepal_width,

            features.petal_length,

            features.petal_width

        ]

    ])



    scaled_data = scaler.transform(
        input_data
    )



    model = selected["model"]



    prediction = model.predict(
        scaled_data
    )



    species = label_encoder.inverse_transform(
        prediction
    )[0]



    confidence = 100.0



    if hasattr(model, "predict_proba"):


        probabilities = model.predict_proba(
            scaled_data
        )[0]


        confidence = round(

            float(
                np.max(probabilities) * 100
            ),

            2

        )



    # ===============================
    # Save Prediction To Database
    # ===============================

    save_prediction(

        features.sepal_length,

        features.sepal_width,

        features.petal_length,

        features.petal_width,

        species

    )



    # ===============================
    # Return Result To Frontend
    # ===============================

    result = {

        "selected_model": selected["name"],

        "prediction": species,

        "confidence": confidence

    }


    return result





# ======================================================
# Latest Prediction Endpoint
# ======================================================

@app.get("/latest_prediction")
def latest_prediction():


    result = get_latest_prediction()



    if result is None:

        return {

            "message": "No predictions available"

        }



    return result