# 🌸 Iris Flower Classification API

## 📌 Overview

The Iris Flower Classification API is a RESTful backend service built with **FastAPI** that predicts the species of an Iris flower using multiple machine learning models.

The API receives four flower measurements, preprocesses the input using a saved scaler, performs inference with the selected trained model, and returns the predicted species along with the prediction confidence.

---

## 🚀 Features

- RESTful API built with FastAPI
- Multiple machine learning models
  - Logistic Regression
  - K-Nearest Neighbors
  - Decision Tree
  - Random Forest
- Automatic input validation using Pydantic
- Prediction confidence scores
- Interactive Swagger API documentation
- Automatic OpenAPI specification
- Model serialization with Joblib
- Clean and modular project structure

---

## 🛠️ Technologies Used

- Python
- FastAPI
- Pydantic
- Scikit-learn
- NumPy
- Joblib
- Uvicorn

---

## 📂 Project Structure

```text
backend/
│
├── main.py
├── requirements.txt
└── README.md

models/
├── logistic_regression.pkl
├── knn.pkl
├── decision_tree.pkl
├── random_forest.pkl
├── scaler.pkl
└── label_encoder.pkl
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd Iris-Flower-Classification
```

### 2. Create a virtual environment

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS**

```bash
python3 -m venv venv
source venv/bin/activate
```

---

### 3. Install dependencies

```bash
pip install -r backend/requirements.txt
```

---

## ▶️ Run the API

From the project root:

```bash
uvicorn backend.main:app --reload
```

The API will be available at:

```
http://127.0.0.1:8000
```

Swagger Documentation:

```
http://127.0.0.1:8000/docs
```

ReDoc Documentation:

```
http://127.0.0.1:8000/redoc
```

---

## 📌 API Endpoints

### GET /

Returns API information.

Example response:

```json
{
  "message": "Welcome to the Iris Flower Classification API!",
  "available_models": [
    "Logistic Regression",
    "K-Nearest Neighbors",
    "Decision Tree",
    "Random Forest"
  ],
  "default_model": "Random Forest",
  "documentation": "/docs"
}
```

---

### POST /predict

Predicts the Iris flower species.

Example request:

```json
{
  "model": "random_forest",
  "sepal_length": 5.1,
  "sepal_width": 3.5,
  "petal_length": 1.4,
  "petal_width": 0.2
}
```

Example response:

```json
{
  "selected_model": "Random Forest",
  "prediction": "Setosa",
  "confidence": 100.0
}
```

---

## 🤖 Available Models

| Model | Description |
|--------|-------------|
| Logistic Regression | Linear classification model |
| K-Nearest Neighbors | Distance-based classifier |
| Decision Tree | Tree-based classification model |
| Random Forest | Ensemble learning classifier |

---

## 📊 Prediction Workflow

1. Receive user input.
2. Validate request data.
3. Select the requested machine learning model.
4. Scale the input features.
5. Generate the prediction.
6. Convert the predicted label into the corresponding Iris species.
7. Return the prediction and confidence score.

---

## 📖 Interactive API Documentation

FastAPI automatically generates interactive documentation.

- Swagger UI: `/docs`
- ReDoc: `/redoc`

These interfaces allow testing all endpoints directly from the browser without additional tools.

---

## 📄 License

This project was developed for educational and portfolio purposes.