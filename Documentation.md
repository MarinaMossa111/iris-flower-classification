# 🌸 Iris Flower Classification: An End-to-End Machine Learning Application

## 📌 Project Overview

This project implements a complete end-to-end Machine Learning application for classifying Iris flower species based on flower measurements.

The system covers the full Machine Learning lifecycle:

- Data preprocessing
- Feature scaling
- Training multiple classification models
- Model evaluation and comparison
- Saving trained models
- Deploying models using FastAPI
- Building an interactive frontend interface
- Connecting frontend and backend for real-time predictions

Users can enter Iris flower measurements, select a Machine Learning model, and receive a prediction with a confidence score through a web interface.

---

# 🎯 Project Objectives

The main objectives of this project are:

- Build and compare different Machine Learning classification algorithms
- Understand the complete ML workflow from training to deployment
- Deploy trained models through a REST API
- Create an interactive interface for real-time predictions
- Demonstrate communication between frontend, backend, and ML models

---

# 🏗️ System Architecture

```
                    User
                     |
                     |
            Frontend Interface
          (HTML + JavaScript)
                     |
                     |
              FastAPI Backend
                     |
        -----------------------------
        |            |              |
     Scaler      ML Models     Label Encoder
                     |
        -----------------------------
                     |
              Prediction Result
```

---

# 📂 Project Structure

```
Iris-Flower-Classification/

│
├── backend/
│   │
│   ├── main.py
│   ├── requirements.txt
│   └── README.md
│
│
├── frontend/
│   │
│   ├── index.html
│   ├── script.js
│   └── README.md
│
│
├── models/
│   │
│   ├── logistic_regression.pkl
│   ├── knn.pkl
│   ├── decision_tree.pkl
│   ├── random_forest.pkl
│   ├── scaler.pkl
│   ├── label_encoder.pkl
│   └── model_results.json
│
│
├── notebooks/
│   └── iris_classification.ipynb
│
├── requirements.txt
│
└── README.md
```

---

# ▶️ How to Run the Project

Follow these steps to run the complete application locally.

---

# 1. Clone the Repository

```bash
git clone <repository-url>

cd Iris-Flower-Classification
```

---

# 2. Backend Setup (FastAPI)

The backend is responsible for loading Machine Learning models and providing prediction APIs.

## Create Virtual Environment

Windows:

```powershell
python -m venv venv
```

Activate:

```powershell
venv\Scripts\activate
```

---

## Install Dependencies

```bash
pip install -r backend/requirements.txt
```

---

## Start FastAPI Server

Run:

```bash
uvicorn backend.main:app --reload
```

Backend will run at:

```
http://127.0.0.1:8000
```

API documentation:

```
http://127.0.0.1:8000/docs
```

---

# 3. Frontend Setup

The frontend provides the user interface for interacting with the Machine Learning models.

Open:

```
frontend/index.html
```

You can run it using:

- VS Code Live Server extension
- Any local web server

Example:

```
http://127.0.0.1:5500/frontend/index.html
```

---

# 4. Make Predictions

1. Open the frontend interface.

2. Select a Machine Learning model:

- Logistic Regression
- K-Nearest Neighbors
- Decision Tree
- Random Forest

3. Enter flower measurements:

Example:

```
Sepal Length: 6.0
Sepal Width: 2.9
Petal Length: 4.5
Petal Width: 1.5
```

4. Click:

```
Predict
```

5. The application displays:

```
Prediction:
Versicolor

Selected Model:
Logistic Regression

Confidence:
75.94%
```

---

# 5. Test API Directly (Optional)

Swagger documentation:

```
http://127.0.0.1:8000/docs
```

Example request:

```json
{
  "model": "logistic_regression",
  "sepal_length": 6.0,
  "sepal_width": 2.9,
  "petal_length": 4.5,
  "petal_width": 1.5
}
```

Example response:

```json
{
  "selected_model": "Logistic Regression",
  "prediction": "Versicolor",
  "confidence": 75.94
}
```

---

# 📊 Dataset

The project uses the famous Iris dataset.

The dataset contains flower measurements from three species:

- Iris Setosa
- Iris Versicolor
- Iris Virginica

## Features

| Feature | Description |
|---|---|
| Sepal Length | Length of the sepal in centimeters |
| Sepal Width | Width of the sepal in centimeters |
| Petal Length | Length of the petal in centimeters |
| Petal Width | Width of the petal in centimeters |

## Target Classes

```
Setosa
Versicolor
Virginica
```

---

# ⚙️ Machine Learning Pipeline

## 1. Data Preparation

Steps:

- Load dataset
- Separate features and labels
- Split data into training and testing sets

---

## 2. Data Preprocessing

### Feature Scaling

StandardScaler was used to normalize numerical features before training.

---

## 3. Model Training

The following classification models were trained:

---

## Logistic Regression

A linear classification algorithm that predicts class probabilities.

---

## K-Nearest Neighbors (KNN)

A distance-based algorithm that classifies samples based on nearby examples.

---

## Decision Tree

A tree-based model that learns decision rules from data.

---

## Random Forest

An ensemble learning method that combines multiple decision trees.

---

# 📈 Model Evaluation

Models were evaluated using:

- Accuracy
- Precision
- Recall
- F1 Score

## Results

| Model | Accuracy | Precision | Recall | F1 Score |
|---|---|---|---|---|
| Logistic Regression | 93.33% | 93.33% | 93.33% | 93.33% |
| K-Nearest Neighbors | 93.33% | 94.44% | 93.33% | 93.27% |
| Decision Tree | 93.33% | 93.33% | 93.33% | 93.33% |
| Random Forest | 90.00% | 90.24% | 90.00% | 89.97% |

---

# 🤖 Backend API

The backend was developed using:

- FastAPI
- Python
- Scikit-learn
- Joblib

The API loads saved Machine Learning models and performs real-time predictions.

---

# 🔗 API Endpoints

## GET /

Returns API information and available models.

Example:

```json
{
  "message": "Welcome to the Iris Flower Classification API!",
  "available_models": [
    "Logistic Regression",
    "K-Nearest Neighbors",
    "Decision Tree",
    "Random Forest"
  ]
}
```

---

## GET /models

Returns model evaluation metrics.

Example:

```json
{
  "model": "Logistic Regression",
  "accuracy": "93.33%",
  "precision": "93.33%",
  "recall": "93.33%",
  "f1_score": "93.33%"
}
```

---

## POST /predict

Predicts the Iris flower species.

Request:

```json
{
  "model": "logistic_regression",
  "sepal_length": 6.0,
  "sepal_width": 2.9,
  "petal_length": 4.5,
  "petal_width": 1.5
}
```

Response:

```json
{
  "selected_model": "Logistic Regression",
  "prediction": "Versicolor",
  "confidence": 75.94
}
```

---

# 🎨 Frontend Application

The frontend provides a simple and interactive interface.

## Technologies Used

- HTML5
- JavaScript
- Tailwind CSS

---

# Frontend Features

Users can:

- Select different Machine Learning models
- Enter flower measurements
- Send prediction requests
- View predicted species
- View confidence score

---

# 🔄 Application Workflow

```
User Input

↓

Frontend creates JSON request

↓

FastAPI receives request

↓

Selected ML model processes data

↓

Prediction generated

↓

Result displayed to user
```

---

# 🛠️ Technologies Used

## Programming Languages

- Python
- JavaScript

## Machine Learning

- Scikit-learn
- NumPy
- Pandas

## Backend

- FastAPI
- Uvicorn

## Frontend

- HTML5
- JavaScript
- Tailwind CSS

## Deployment Tools

- Joblib
- REST API

## Development Tools

- Jupyter Notebook
- VS Code
- Git & GitHub

---

# 🔍 Key Learning Outcomes

This project demonstrates:

- Machine Learning model development
- Data preprocessing
- Model comparison
- Model persistence
- REST API development
- Frontend-backend integration
- ML model deployment

---

# 🔮 Future Improvements

Possible improvements:

- Deploy frontend and backend online
- Add Docker support
- Add CI/CD pipeline
- Add prediction history
- Add interactive visualization dashboard
- Add user authentication
- Add automated model retraining pipeline

---

# 👨‍💻 Author

Developed as an end-to-end Machine Learning deployment project demonstrating the complete workflow from data preparation to a user-facing application.

---

# ⭐ Project Highlights

✅ Multiple Machine Learning models  
✅ Model evaluation and comparison  
✅ Saved trained models  
✅ FastAPI deployment  
✅ Interactive frontend  
✅ Real-time predictions  
✅ Complete Machine Learning application workflow

====================================

# 🌸 Iris Flower Classification: An End-to-End Machine Learning Pipeline

<p align="center">

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML-orange?logo=scikitlearn)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?logo=sqlite)
![HTML5](https://img.shields.io/badge/HTML5-Frontend-E34F26?logo=html5)
![CSS3](https://img.shields.io/badge/CSS3-Styling-1572B6?logo=css3)
![JavaScript](https://img.shields.io/badge/JavaScript-Interactive-F7DF1E?logo=javascript)
![License](https://img.shields.io/badge/License-MIT-green)

</p>

---

## 📖 Project Overview

This project demonstrates an **end-to-end Machine Learning application** that classifies Iris flowers into one of three species:

- Iris Setosa
- Iris Versicolor
- Iris Virginica

Rather than focusing solely on model training, the project implements the complete lifecycle of a Machine Learning solution—from data preprocessing and model evaluation to backend API development, database integration, and a responsive web interface.

The application enables users to enter four flower measurements through a web interface. These inputs are sent to a FastAPI backend, where a trained Machine Learning model predicts the flower species. Every prediction is also stored in an SQLite database, allowing prediction history to be tracked and managed.

This project demonstrates how Machine Learning models can be transformed from research notebooks into fully deployable web applications.

---

## 🎯 Project Objectives

The primary goals of this project are to:

- Build and compare multiple Machine Learning classification models.
- Evaluate model performance using appropriate metrics.
- Deploy the best-performing model using FastAPI.
- Design a clean and responsive frontend for user interaction.
- Store prediction history in an SQLite database.
- Provide interactive API documentation using Swagger UI.
- Demonstrate a complete Machine Learning deployment workflow suitable for real-world applications.

---

## ✨ Key Features

- 🌸 Iris flower species prediction
- 🤖 Multiple Machine Learning classification models
- 📊 Model evaluation and comparison
- ⚡ FastAPI REST API
- 📄 Automatic Swagger API documentation
- 🎨 Responsive frontend using HTML, CSS, and JavaScript
- 🗄 SQLite database for prediction history
- 🔄 Real-time prediction responses
- 📱 Mobile-friendly user interface
- 🧩 Modular project structure
- 🚀 Easy local deployment
- 📚 Clean and well-documented source code

---

---

# 🏗️ Project Architecture

The Iris Flower Classification application follows a modular architecture that separates the Machine Learning pipeline, backend API, database, and frontend into independent components. This layered design improves readability, maintainability, scalability, and makes future enhancements easier to implement.

The overall prediction workflow is illustrated below:

```text
                                User
                                  │
                                  ▼
                  ┌────────────────────────────────┐
                  │        Web Frontend            │
                  │ HTML • CSS • JavaScript        │
                  └───────────────┬────────────────┘
                                  │
                         HTTP POST Request
                                  │
                                  ▼
                  ┌────────────────────────────────┐
                  │        FastAPI Backend         │
                  │  Request Validation & Routing  │
                  └───────────────┬────────────────┘
                                  │
                 Loads Selected Machine Learning Model
                                  │
                                  ▼
          ┌──────────────────────────────────────────────┐
          │            Machine Learning Models           │
          │                                              │
          │  • Logistic Regression                       │
          │  • Decision Tree                             │
          │  • Random Forest                             │
          │  • K-Nearest Neighbors (KNN)                 │
          └───────────────┬──────────────────────────────┘
                                  │
                          Predict Flower Species
                                  │
                                  ▼
                  ┌────────────────────────────────┐
                  │       SQLite Database          │
                  │     Store Prediction History   │
                  └───────────────┬────────────────┘
                                  │
                           JSON API Response
                                  │
                                  ▼
                  ┌────────────────────────────────┐
                  │      Display Prediction        │
                  └────────────────────────────────┘
```

---

# 🔄 Application Workflow

The complete prediction process consists of the following steps:

1. The user opens the web application.
2. The user selects one of the available Machine Learning models.
3. The user enters the four Iris flower measurements:
   - Sepal Length
   - Sepal Width
   - Petal Length
   - Petal Width
4. JavaScript validates the user input.
5. The frontend sends an HTTP POST request to the FastAPI backend.
6. FastAPI validates the incoming request using Pydantic.
7. The backend loads the selected Machine Learning model.
8. The model predicts the Iris flower species.
9. The prediction, selected model, and input values are stored in the SQLite database.
10. The backend returns the prediction as a JSON response.
11. The frontend displays the prediction instantly without refreshing the page.

---

# 📁 Project Structure

```text
Iris-Flower-Classification/
│
├── backend/
│   ├── main.py
│   ├── requirements.txt
│   ├── iris.db
│   │
│   ├── models/
│   │   ├── logistic_regression.pkl
│   │   ├── decision_tree.pkl
│   │   ├── random_forest.pkl
│   │   ├── knn.pkl
│   │   └── label_encoder.pkl
│   │
│   └── database/
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   ├── script.js
│   └── assets/
│
├── notebooks/
│   └── iris_classification.ipynb
│
├── screenshots/
│   ├── frontend.png
│   ├── swagger.png
│   ├── prediction_result.png
│   └── database.png
│
├── README.md
├── LICENSE
└── .gitignore
```

> **Note:** Update the directory structure if your repository uses different folder names.

---

# 📂 Project Components

## 📁 backend/

The backend contains the FastAPI application responsible for processing prediction requests, loading Machine Learning models, communicating with the database, and returning prediction results.

### **main.py**

The entry point of the FastAPI application.

Responsibilities include:

- Initializing the FastAPI server
- Loading trained Machine Learning models
- Validating incoming requests using Pydantic
- Selecting the requested classification model
- Running predictions
- Returning JSON responses
- Saving prediction history into SQLite

---

### **models/**

Stores all serialized Machine Learning models used by the application.

Available models:

- Logistic Regression
- Decision Tree
- Random Forest
- K-Nearest Neighbors (KNN)

Each model is serialized using **Joblib**, allowing the backend to load the selected classifier dynamically at runtime.

---

### **iris.db**

SQLite database used to store prediction history.

Each prediction record includes:

- Selected Machine Learning model
- Sepal Length
- Sepal Width
- Petal Length
- Petal Width
- Predicted Iris species

Saving prediction history allows previous predictions to be reviewed and analyzed without requiring an external database server.

---

### **requirements.txt**

Lists all Python dependencies required to run the backend.

Key packages include:

- FastAPI
- Uvicorn
- Scikit-learn
- Pandas
- NumPy
- Joblib
- Pydantic

---

## 📁 frontend/

Contains the complete client-side web application.

### **index.html**

Defines the structure of the user interface.

Responsibilities include:

- Displaying the prediction form
- Allowing users to select a Machine Learning model
- Collecting flower measurements
- Displaying prediction results

---

### **style.css**

Provides the application's visual design.

Features include:

- Responsive layout
- Modern user interface
- Mobile-friendly design
- Styled forms and buttons
- Interactive hover effects
- Clean typography

---

### **script.js**

Implements all client-side functionality.

Responsibilities include:

- Reading user inputs
- Reading the selected Machine Learning model
- Validating input values
- Sending asynchronous API requests
- Processing API responses
- Displaying prediction results
- Handling validation and connection errors

---

## 📁 notebooks/

Contains the Jupyter Notebook used during the Machine Learning development process.

The notebook documents the complete workflow, including:

- Loading the Iris dataset
- Exploratory Data Analysis (EDA)
- Data preprocessing
- Feature selection
- Model training
- Model evaluation
- Model serialization

---

## 📁 screenshots/

Stores images used throughout the GitHub README.

Recommended screenshots include:

- Homepage
- Swagger API documentation
- Prediction result
- SQLite database viewer

---

# 🛠️ Technology Stack

| Category | Technology |
|-----------|------------|
| Programming Language | Python |
| Machine Learning | Scikit-learn |
| Backend Framework | FastAPI |
| API Documentation | Swagger UI (OpenAPI) |
| Frontend | HTML5 |
| Styling | CSS3 |
| Client-side Scripting | JavaScript |
| Database | SQLite |
| Model Serialization | Joblib |
| Data Analysis | Pandas |
| Numerical Computing | NumPy |
| Data Validation | Pydantic |
| Development Environment | Visual Studio Code |
| Version Control | Git |
| Repository Hosting | GitHub |

---

# 🏛️ Software Architecture

The application follows a layered architecture that separates responsibilities into independent components.

### Presentation Layer

The frontend provides a responsive web interface where users can:

- Select a Machine Learning model
- Enter flower measurements
- Submit prediction requests
- View prediction results

---

### API Layer

The FastAPI backend serves as the communication layer between the frontend and the Machine Learning models.

Its responsibilities include:

- Request validation
- API routing
- Model selection
- Prediction generation
- Database operations
- JSON response generation

---

### Machine Learning Layer

This layer contains four trained Scikit-learn classification models capable of predicting Iris flower species.

Users can select among:

- Logistic Regression
- Decision Tree
- Random Forest
- K-Nearest Neighbors (KNN)

The backend dynamically loads the selected model, allowing users to compare predictions generated by different algorithms.

---

### Data Layer

SQLite provides lightweight persistent storage for prediction history.

Every successful prediction is automatically recorded, making it possible to review previous predictions without relying on external database servers.

---

# 🎯 Why This Architecture?

This modular architecture provides several advantages:

- Clear separation of responsibilities
- Improved code readability
- Easier maintenance and debugging
- Scalable project structure
- Reusable Machine Learning models
- Dynamic model selection
- Efficient local database storage
- Simplified deployment
- Easy integration of additional features and classification models
- Clean separation between frontend, backend, and Machine Learning components

---

# 🌸 Iris Dataset

The project uses the **Iris Flower Dataset**, one of the most widely used benchmark datasets for supervised Machine Learning classification tasks. Introduced by British statistician and biologist **Ronald A. Fisher** in 1936, the dataset is commonly used to evaluate and compare classification algorithms.

The dataset contains measurements of iris flowers belonging to three different species. Based on four numerical features, the objective is to correctly classify each flower into its corresponding species.

## Dataset Summary

| Property | Value |
|----------|-------|
| Dataset Name | Iris Flower Dataset |
| Number of Samples | 150 |
| Number of Features | 4 |
| Number of Classes | 3 |
| Learning Type | Supervised Classification |
| Missing Values | None |

---

# 🌼 Target Classes

The classification task predicts one of the following species:

- Iris Setosa
- Iris Versicolor
- Iris Virginica

Each class contains **50 samples**, resulting in a perfectly balanced dataset.

---

# 📏 Input Features

Each flower is represented by four numerical measurements.

| Feature | Description | Unit |
|----------|-------------|------|
| Sepal Length | Length of the sepal | cm |
| Sepal Width | Width of the sepal | cm |
| Petal Length | Length of the petal | cm |
| Petal Width | Width of the petal | cm |

These four features are provided by the user through the web interface and used by the selected Machine Learning model to predict the flower species.

---

# 📊 Exploratory Data Analysis (EDA)

Before training the models, the dataset was explored to better understand its characteristics.

The exploratory analysis included:

- Dataset overview
- Feature inspection
- Class distribution analysis
- Summary statistics
- Correlation analysis
- Data visualization
- Duplicate checking
- Missing value inspection

The Iris dataset is clean and well-structured, requiring minimal preprocessing before model training.

---

# 🔍 Data Quality Assessment

The dataset was inspected to ensure its suitability for Machine Learning.

The following checks were performed:

- No missing values
- No corrupted records
- Balanced class distribution
- Numeric features only
- Consistent feature ranges

Because of its high quality, the dataset required very little cleaning before training.

---

# 🧹 Data Preprocessing

Several preprocessing steps were completed before model training.

## Feature Selection

The following input features were selected:

- Sepal Length
- Sepal Width
- Petal Length
- Petal Width

The target variable represents the flower species.

---

## Feature Matrix and Target Variable

The dataset was separated into:

- **X** → Input features
- **y** → Target labels

Where:

- **X** contains the four flower measurements.
- **y** contains the corresponding Iris species.

---

## Label Encoding

The target labels were encoded into numerical values suitable for Machine Learning algorithms.

Example:

| Species | Encoded Value |
|----------|---------------|
| Setosa | 0 |
| Versicolor | 1 |
| Virginica | 2 |

The trained Label Encoder was saved using Joblib to ensure consistent decoding during prediction.

---

## Train-Test Split

The dataset was divided into training and testing subsets.

| Dataset | Purpose |
|----------|----------|
| Training Set | Train Machine Learning models |
| Testing Set | Evaluate model performance |

A fixed random state was used to ensure reproducible results.

---

# 🤖 Machine Learning Models

Multiple classification algorithms were trained and evaluated.

The project includes the following models:

| Model | Description |
|---------|-------------|
| Logistic Regression | Linear classification baseline |
| Decision Tree | Tree-based classifier |
| Random Forest | Ensemble learning classifier |
| K-Nearest Neighbors (KNN) | Instance-based learning algorithm |
| Support Vector Machine (SVM) | Maximum-margin classifier |

Training multiple algorithms allows objective comparison and demonstrates different approaches to solving the same classification problem.

---

---

# 📈 Model Evaluation

To assess the performance of each Machine Learning algorithm, the trained models were evaluated on the testing dataset using several standard classification metrics.

The evaluation metrics include:

- **Accuracy** – Measures the overall percentage of correctly classified samples.
- **Precision** – Indicates how many predicted instances of a class are actually correct.
- **Recall** – Measures the model's ability to correctly identify instances of each class.
- **F1-Score** – The harmonic mean of Precision and Recall, providing a balanced evaluation metric.

Using multiple evaluation metrics provides a more comprehensive assessment than relying solely on accuracy.

---

# 📊 Model Performance Comparison

The following table summarizes the performance of each trained classification model.

| Model | Accuracy | Precision | Recall | F1-Score |
|--------|:--------:|:---------:|:------:|:--------:|
| Logistic Regression | **93.33%** | **93.33%** | **93.33%** | **93.33%** |
| K-Nearest Neighbors (KNN) | **93.33%** | **94.44%** | **93.33%** | **93.27%** |
| Decision Tree | **93.33%** | **93.33%** | **93.33%** | **93.33%** |
| Random Forest | **90.00%** | **90.24%** | **90.00%** | **89.97%** |

---

# 🔍 Performance Analysis

The evaluation results demonstrate that all implemented models achieved excellent classification performance on the Iris dataset.

Key observations include:

- **Logistic Regression** achieved consistently strong performance across all evaluation metrics.
- **Decision Tree** matched the overall accuracy of Logistic Regression while providing an interpretable rule-based classification approach.
- **K-Nearest Neighbors (KNN)** achieved the highest Precision (**94.44%**), making it the most precise classifier among the evaluated models.
- **Random Forest** also performed well, achieving **90.00%** accuracy despite slightly lower overall metrics compared to the other models.

Because the Iris dataset is relatively small, balanced, and well-structured, multiple algorithms achieved very similar classification performance.

---

# 🏆 Model Selection

Instead of deploying a single classifier, this project allows users to select from multiple trained Machine Learning models through the web interface.

This approach enables users to:

- Compare predictions generated by different algorithms.
- Explore how various classifiers perform on the same input.
- Understand the strengths of different Machine Learning techniques.
- Experiment with multiple classification models using a unified application.

The FastAPI backend dynamically loads the selected model at runtime, making the application flexible and easily extensible for future models.

---

# 💾 Model Serialization

After training, each Machine Learning model was serialized using **Joblib**.

Model serialization eliminates the need for retraining whenever the application starts, enabling fast and efficient deployment.

The serialized models included in the project are:

- Logistic Regression
- Decision Tree
- Random Forest
- K-Nearest Neighbors (KNN)
- Support Vector Machine (SVM)
- Label Encoder

The FastAPI backend loads the requested model dynamically based on the user's selection in the frontend.

---

# 🚀 Machine Learning Workflow

The complete Machine Learning pipeline implemented in this project is illustrated below.

```text
Load Iris Dataset
        │
        ▼
Exploratory Data Analysis (EDA)
        │
        ▼
Data Preprocessing
        │
        ▼
Label Encoding
        │
        ▼
Train-Test Split
        │
        ▼
Train Multiple Classification Models
        │
        ▼
Evaluate Model Performance
        │
        ▼
Compare Results
        │
        ▼
Serialize Models (Joblib)
        │
        ▼
Deploy Models with FastAPI
        │
        ▼
Interactive Web Application
```

---

# 📌 Key Takeaways

This project demonstrates the complete lifecycle of a Machine Learning classification system, beginning with data exploration and preprocessing, followed by model training, evaluation, serialization, deployment, and user interaction.

By integrating multiple Scikit-learn classification models into a FastAPI-powered REST API, a responsive web frontend, and an SQLite database for prediction history, the project showcases both Machine Learning expertise and practical full-stack deployment skills.

The modular architecture allows additional Machine Learning models or application features to be integrated with minimal changes, making the project scalable, maintainable, and suitable as a foundation for more advanced AI-powered applications.
---

# ⚡ FastAPI Backend

The backend of the Iris Flower Classification application is built using **FastAPI**, a modern Python web framework designed for building high-performance RESTful APIs.

FastAPI serves as the communication layer between the web frontend, Machine Learning models, and SQLite database. It receives user input, validates incoming data, performs predictions using the selected Machine Learning model, stores prediction history, and returns structured JSON responses.

---

# 🎯 Backend Responsibilities

The FastAPI backend is responsible for:

- Loading trained Machine Learning models at application startup
- Validating incoming requests using Pydantic
- Allowing users to select different classification models
- Preprocessing input features using the trained scaler
- Performing species prediction
- Calculating prediction confidence (when supported)
- Saving prediction history into SQLite
- Returning structured JSON responses
- Providing interactive API documentation through Swagger UI

---

# 🗂 Backend Components

The backend is organized into modular components that separate different responsibilities.

| Component | Purpose |
|-----------|---------|
| `main.py` | FastAPI application and API endpoints |
| `database.py` | Database creation and prediction history management |
| `models/` | Serialized Machine Learning models |
| `requirements.txt` | Python dependencies |

---

# 🚀 API Architecture

The backend follows a RESTful architecture.

```text
                Client (Frontend)

                       │

               HTTP POST / GET

                       │

                       ▼

              FastAPI REST API

                       │

        ┌──────────────┼──────────────┐

        ▼              ▼              ▼

 Machine Learning   SQLite DB   Swagger Docs

        │

        ▼

 JSON Response
```

---

# 🧠 Machine Learning Model Loading

When the application starts, all trained Machine Learning models are loaded into memory using **Joblib**.

Available models include:

- Logistic Regression
- Decision Tree
- Random Forest
- K-Nearest Neighbors (KNN)

The backend dynamically selects the requested model based on the user's input, eliminating the need to restart the application when switching between classifiers.

In addition to the trained models, the backend also loads:

- Feature Scaler
- Label Encoder
- Model evaluation results (`model_results.json`)

---

# 📝 Request Validation

FastAPI uses **Pydantic** models to validate incoming requests before processing them.

The request body contains:

| Field | Type | Description |
|--------|------|-------------|
| model | Enum | Selected Machine Learning model |
| sepal_length | Float | Sepal length (cm) |
| sepal_width | Float | Sepal width (cm) |
| petal_length | Float | Petal length (cm) |
| petal_width | Float | Petal width (cm) |

Using Pydantic ensures that invalid or malformed requests are rejected before reaching the prediction pipeline.

---

# 🌐 API Endpoints

The backend exposes four REST API endpoints.

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/` | Returns API information and available endpoints |
| GET | `/models` | Returns evaluation metrics for all available Machine Learning models |
| POST | `/predict` | Predicts the Iris flower species |
| GET | `/latest_prediction` | Retrieves the most recent prediction stored in the database |

---

# 🏠 Home Endpoint

Returns basic information about the API.

### Endpoint

```http
GET /
```

### Example Response

```json
{
    "message": "Welcome to the Iris Flower Classification API!",
    "available_models": [
        "Logistic Regression",
        "K-Nearest Neighbors",
        "Decision Tree",
        "Random Forest"
    ],
    "endpoints": {
        "prediction": "/predict",
        "models_info": "/models",
        "latest_prediction": "/latest_prediction"
    }
}
```

---

# 📊 Models Endpoint

Returns the evaluation metrics for each trained Machine Learning model.

### Endpoint

```http
GET /models
```

### Example Response

```json
{
    "models": [
        {
            "model": "logistic_regression",
            "accuracy": "93.33%",
            "precision": "93.33%",
            "recall": "93.33%",
            "f1_score": "93.33%"
        }
    ]
}
```

This endpoint allows users to compare the performance of all available classifiers before selecting one for prediction.

---

# 🌸 Prediction Endpoint

The prediction endpoint performs Iris flower classification.

### Endpoint

```http
POST /predict
```

### Example Request

```json
{
    "model": "random_forest",
    "sepal_length": 5.1,
    "sepal_width": 3.5,
    "petal_length": 1.4,
    "petal_width": 0.2
}
```

### Example Response

```json
{
    "selected_model": "Random Forest",
    "prediction": "setosa",
    "confidence": 100.0
}
```

---

# 📈 Prediction Pipeline

Each prediction follows the workflow below.

```text
Receive Request

       │

       ▼

Validate Input

       │

       ▼

Select Machine Learning Model

       │

       ▼

Scale Input Features

       │

       ▼

Predict Flower Species

       │

       ▼

Calculate Confidence Score

       │

       ▼

Save Prediction to SQLite

       │

       ▼

Return JSON Response
```

---

# 🎯 Confidence Score

For models that support probability estimation (`predict_proba`), the backend calculates a confidence score representing the probability assigned to the predicted class.

If the selected model does not support probability estimation, a default confidence value is returned.

This provides users with additional insight into the certainty of each prediction.

---

# 🗄 Database Integration

Every successful prediction is automatically stored in the SQLite database.

Stored information includes:

- Sepal Length
- Sepal Width
- Petal Length
- Petal Width
- Predicted Species

This allows prediction history to persist between application sessions.

---

# 📋 Latest Prediction Endpoint

Returns the most recently stored prediction.

### Endpoint

```http
GET /latest_prediction
```

If no prediction exists, the API returns a message indicating that the database is empty.

This endpoint demonstrates simple database retrieval using SQLite.

---

# 📖 Interactive API Documentation

FastAPI automatically generates interactive API documentation based on the application's routes and Pydantic models.

Available documentation includes:

- Swagger UI
- OpenAPI Specification

Developers can:

- Explore all endpoints
- Submit test requests
- View request schemas
- Inspect response models
- Test the API directly from the browser

---

# 🛡 Error Handling

The backend includes built-in validation and exception handling.

Examples include:

- Invalid Machine Learning model selection
- Missing required fields
- Incorrect data types
- Invalid request format

FastAPI automatically returns meaningful HTTP status codes and descriptive error messages when validation fails.

---

# ⚙ Cross-Origin Resource Sharing (CORS)

To enable communication between the frontend and backend during development, the API is configured with Cross-Origin Resource Sharing (CORS).

This allows requests from the local frontend while preventing unauthorized origins from accessing the API.

---

# 📌 Backend Highlights

- FastAPI REST API
- Multiple Machine Learning model selection
- Automatic request validation using Pydantic
- Feature scaling before prediction
- Confidence score calculation
- SQLite prediction history
- Interactive Swagger documentation
- RESTful architecture
- Modular backend design
- Structured JSON responses
- Automatic API documentation
- Easy integration with frontend applications

---

# 🎨 Frontend

The frontend provides an intuitive and responsive interface that allows users to interact with the Machine Learning models without requiring any programming knowledge.

Built using **HTML5**, **CSS3**, and **JavaScript**, the interface communicates with the FastAPI backend through asynchronous HTTP requests, providing real-time predictions without reloading the page.

The frontend was designed with simplicity, responsiveness, and usability in mind, making the application accessible across desktop and mobile devices.

---

# 🎯 Frontend Features

The web interface includes:

- Responsive user interface
- Machine Learning model selection
- Interactive prediction form
- Real-time API communication
- Client-side input validation
- Prediction confidence display
- Error handling
- Modern card-based layout
- Mobile-friendly design

---

# 🖥 User Interface

The application consists of a clean prediction form where users can:

- Select a Machine Learning model
- Enter Sepal Length
- Enter Sepal Width
- Enter Petal Length
- Enter Petal Width
- Submit the prediction request
- View the predicted Iris species
- View the prediction confidence score

The interface is designed to minimize user effort while providing immediate feedback.

---

# 📄 HTML Structure

The user interface is implemented using semantic HTML5 elements.

The page includes:

- Application title
- Project description
- Machine Learning model selector
- Input fields for flower measurements
- Predict button
- Prediction result card

The HTML structure provides a clear separation between content and presentation, improving maintainability and accessibility.

---

# 🎨 CSS Styling

The visual appearance of the application is created using CSS3.

Key styling features include:

- Responsive layout
- Flexbox positioning
- Modern typography
- Card-based design
- Rounded corners
- Hover animations
- Custom buttons
- Input focus effects
- Consistent spacing
- Professional color palette

The responsive design ensures the application works smoothly across different screen sizes.

---

# ⚡ JavaScript Functionality

JavaScript provides all client-side interactivity.

Its responsibilities include:

- Reading form inputs
- Detecting the selected Machine Learning model
- Validating user input
- Preventing invalid submissions
- Sending asynchronous requests to the FastAPI backend
- Processing JSON responses
- Updating the prediction result dynamically
- Displaying error messages when necessary

Using asynchronous requests allows users to receive predictions instantly without refreshing the page.

---

# 🔄 Frontend Workflow

The frontend follows the workflow below.

```text
Open Application
        │
        ▼
Select Machine Learning Model
        │
        ▼
Enter Flower Measurements
        │
        ▼
Validate User Input
        │
        ▼
Send HTTP POST Request
        │
        ▼
Receive JSON Response
        │
        ▼
Display Prediction
        │
        ▼
Display Confidence Score
```

---

# 📤 Sending Prediction Requests

The frontend communicates with the FastAPI backend using the Fetch API.

The submitted request contains:

```json
{
    "model": "random_forest",
    "sepal_length": 5.1,
    "sepal_width": 3.5,
    "petal_length": 1.4,
    "petal_width": 0.2
}
```

The request is sent asynchronously, allowing the interface to remain responsive while waiting for the prediction.

---

# 📥 Receiving Prediction Results

After the backend processes the request, the frontend receives a JSON response.

Example response:

```json
{
    "selected_model": "Random Forest",
    "prediction": "setosa",
    "confidence": 100.0
}
```

JavaScript parses the response and updates the interface dynamically, displaying:

- Selected Machine Learning model
- Predicted Iris species
- Prediction confidence

---

# ✅ Client-Side Validation

Before sending a request, JavaScript validates user input to improve the user experience.

Validation includes:

- Required fields
- Numeric input validation
- Empty field detection
- Invalid value prevention

Client-side validation reduces unnecessary API requests while complementing FastAPI's server-side validation.

---

# 📱 Responsive Design

The interface was designed using responsive web design principles.

It automatically adapts to different screen sizes, including:

- Desktop computers
- Laptops
- Tablets
- Mobile phones

This ensures a consistent user experience across multiple devices.

---

# ⚠ Error Handling

The frontend gracefully handles different error scenarios.

Examples include:

- Invalid input values
- Missing required fields
- Backend connection errors
- Server-side validation errors
- Unexpected API responses

Meaningful feedback is presented to the user whenever an error occurs.

---

# 🎯 User Experience

The interface emphasizes simplicity and usability.

Users can perform predictions in only a few steps:

1. Select a Machine Learning model.
2. Enter the flower measurements.
3. Click the **Predict** button.
4. Instantly view the predicted Iris species and confidence score.

The streamlined workflow makes the application easy to use for both technical and non-technical users.

---

# 📌 Frontend Highlights

- Responsive web application
- HTML5, CSS3, and JavaScript
- Machine Learning model selection
- Asynchronous API communication
- Dynamic prediction updates
- Client-side validation
- Confidence score visualization
- Mobile-friendly interface
- Clean and modern user experience
- Seamless integration with the FastAPI backend

---

# 🗄️ SQLite Database

The application uses **SQLite** as a lightweight relational database to store prediction history.

Instead of treating each prediction as a temporary result, the backend automatically records every successful prediction, allowing previously generated predictions to be retrieved without requiring an external database server.

SQLite was chosen because it is lightweight, serverless, portable, and ideal for small to medium-sized Machine Learning applications.

---

# 🎯 Database Purpose

The database provides persistent storage for prediction records.

Its primary responsibilities include:

- Automatically creating the database when the application starts.
- Storing every successful prediction.
- Preserving prediction history between application sessions.
- Retrieving the latest prediction through the API.
- Providing a foundation for future analytics and reporting features.

---

# 📂 Database Components

The database functionality is implemented using a dedicated module.

| Component | Purpose |
|-----------|---------|
| `database.py` | Handles all SQLite operations |
| `iris.db` | SQLite database file that stores prediction history |

Separating database logic from the FastAPI application improves code organization and maintainability.

---

# 🏗 Database Initialization

When the FastAPI application starts, the backend automatically initializes the SQLite database.

If the database or required table does not already exist, it is created automatically.

This ensures the application is ready to store predictions without requiring any manual database setup.

---

# 💾 Stored Prediction Data

Each successful prediction is stored in the database.

The stored information includes:

| Field | Description |
|--------|-------------|
| Sepal Length | Flower sepal length |
| Sepal Width | Flower sepal width |
| Petal Length | Flower petal length |
| Petal Width | Flower petal width |
| Predicted Species | Machine Learning prediction |

This information provides a simple prediction history that can be retrieved later through the API.

---

# 🔄 Database Workflow

Every prediction follows the database workflow shown below.

```text
User Submits Prediction
          │
          ▼
FastAPI Receives Request
          │
          ▼
Machine Learning Prediction
          │
          ▼
Save Prediction to SQLite
          │
          ▼
Return JSON Response
```

The prediction is saved before the response is returned to the frontend, ensuring that every successful prediction is recorded.

---

# 📥 Saving Predictions

After the selected Machine Learning model generates a prediction, the backend stores the prediction in SQLite.

The database operation is handled through the dedicated database module, keeping database logic separate from the API implementation.

This modular approach simplifies future maintenance and feature expansion.

---

# 📋 Retrieving the Latest Prediction

The application provides a dedicated API endpoint for retrieving the most recent prediction stored in the database.

### Endpoint

```http
GET /latest_prediction
```

### Example Response

```json
{
    "sepal_length": 5.1,
    "sepal_width": 3.5,
    "petal_length": 1.4,
    "petal_width": 0.2,
    "prediction": "setosa"
}
```

If no predictions are available, the API returns a message indicating that the database is empty.

---

# ⚡ Advantages of SQLite

SQLite offers several benefits for this project:

- Lightweight and serverless
- No additional database installation required
- Easy local development
- Portable database file
- Fast read and write performance
- Minimal configuration
- Ideal for educational and portfolio projects

These characteristics make SQLite an excellent choice for deploying small Machine Learning applications.

---

# 🔮 Future Database Enhancements

The current database implementation provides a strong foundation for future improvements.

Potential enhancements include:

- Storing the selected Machine Learning model
- Recording prediction confidence scores
- Adding timestamps for each prediction
- Tracking complete prediction history
- Exporting predictions to CSV or Excel
- Filtering and searching prediction records
- Integrating with larger database systems such as PostgreSQL or MySQL

These enhancements would make the application suitable for larger-scale production environments.

---

# 📌 Database Highlights

- SQLite database integration
- Automatic database initialization
- Persistent prediction storage
- Automatic prediction logging
- Latest prediction retrieval
- Modular database architecture
- Lightweight and serverless design
- Easy integration with FastAPI
- Foundation for future analytics and reporting

---

# 🚀 Installation & Setup

This guide explains how to set up and run the Iris Flower Classification application on your local machine.

The project consists of:

- A FastAPI backend
- A responsive HTML/CSS/JavaScript frontend
- Multiple trained Machine Learning models
- An SQLite database for prediction history

---

# 📋 Prerequisites

Before running the project, ensure the following software is installed:

| Software | Recommended Version |
|-----------|---------------------|
| Python | 3.10 or later |
| Git | Latest Version |
| Visual Studio Code | Latest Version |
| Live Server Extension (VS Code) | Latest Version |
| Web Browser | Chrome, Edge, or Firefox |

---

# 📥 Clone the Repository

Clone the repository from GitHub.

```bash
git clone https://github.com/<your-username>/iris-flower-classification.git
```

Navigate to the project directory.

```bash
cd iris-flower-classification
```

---

# 📂 Verify the Project Structure

Your project should have a structure similar to the following:

```text
iris-flower-classification/
│
├── backend/
│   ├── main.py
│   ├── database.py
│   ├── requirements.txt
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── models/
│   ├── logistic_regression.pkl
│   ├── decision_tree.pkl
│   ├── random_forest.pkl
│   ├── knn.pkl
│   ├── scaler.pkl
│   ├── label_encoder.pkl
│   └── model_results.json
│
├── screenshots/
├── README.md
└── LICENSE
```

---

# 🐍 Create a Virtual Environment

Creating a virtual environment is recommended to isolate project dependencies.

### Windows

```bash
python -m venv venv
```

Activate the environment.

```bash
venv\Scripts\activate
```

---

### macOS / Linux

```bash
python3 -m venv venv
```

Activate the environment.

```bash
source venv/bin/activate
```

---

# 📦 Install Dependencies

Navigate to the backend directory.

```bash
cd backend
```

Install all required packages.

```bash
pip install -r requirements.txt
```

This installs all required dependencies, including:

- FastAPI
- Uvicorn
- Scikit-learn
- NumPy
- Pandas
- Joblib
- Pydantic

---

# ▶ Run the FastAPI Backend

Start the backend server using Uvicorn.

```bash
uvicorn main:app --reload
```

If the server starts successfully, you should see output similar to:

```text
INFO:     Uvicorn running on http://127.0.0.1:8000
```

The backend automatically:

- Loads all trained Machine Learning models
- Loads the feature scaler
- Loads the label encoder
- Creates the SQLite database (if it does not already exist)
- Starts the REST API

---

# 📖 Open the API Documentation

FastAPI automatically generates interactive API documentation.

Open your browser and visit:

```text
http://127.0.0.1:8000/docs
```

Using Swagger UI you can:

- Explore all API endpoints
- Submit test requests
- Inspect request schemas
- View response models
- Test the prediction API directly from your browser

---

# 🌐 Run the Frontend

Open the project in **Visual Studio Code**.

Navigate to the **frontend** folder.

Open `index.html`.

Start the project using the **Live Server** extension.

The frontend will typically be available at:

```text
http://127.0.0.1:5500
```

The web application communicates with the FastAPI backend through asynchronous HTTP requests.

---

# 🌸 Using the Application

Once both the backend and frontend are running:

1. Open the web application.
2. Select a Machine Learning model.
3. Enter the flower measurements:
   - Sepal Length
   - Sepal Width
   - Petal Length
   - Petal Width
4. Click the **Predict** button.
5. View:
   - Selected Machine Learning model
   - Predicted Iris species
   - Prediction confidence

Each successful prediction is automatically stored in the SQLite database.

---

# 🌐 API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/` | Returns API information and available endpoints |
| GET | `/models` | Returns evaluation metrics for all available models |
| POST | `/predict` | Predicts the Iris flower species |
| GET | `/latest_prediction` | Returns the latest prediction stored in the database |

Base URL:

```text
http://127.0.0.1:8000
```

---

# 🧪 Example Prediction Request

```json
{
    "model": "random_forest",
    "sepal_length": 5.1,
    "sepal_width": 3.5,
    "petal_length": 1.4,
    "petal_width": 0.2
}
```

---

# ✅ Example Prediction Response

```json
{
    "selected_model": "Random Forest",
    "prediction": "setosa",
    "confidence": 100.0
}
```

---

# 📸 Screenshots

To improve the presentation of the project, include screenshots inside the `screenshots/` directory.

Suggested screenshots include:

- Home Page
- Prediction Result
- Swagger API Documentation
- Model Comparison Endpoint
- Latest Prediction Endpoint

Example:

```markdown
![Homepage](screenshots/homepage.png)

![Prediction Result](screenshots/prediction_result.png)

![Swagger UI](screenshots/swagger.png)
```

---

# 🛠 Troubleshooting

### Backend fails to start

Ensure all dependencies are installed correctly.

```bash
cd backend

pip install -r requirements.txt
```

---

### Port 8000 is already in use

Run FastAPI on another port.

```bash
uvicorn main:app --reload --port 8001
```

---

### Frontend cannot connect to the backend

Verify that:

- The FastAPI server is running.
- The backend URL matches the Fetch API URL used in `script.js`.
- CORS is configured correctly.

---

### ModuleNotFoundError

Activate the virtual environment before running the backend.

---

### Database file is not created

The SQLite database is automatically created when FastAPI starts.

Ensure the application has permission to create files in the project directory.

---

# 🎉 Application Ready

If everything has been configured correctly, the application will provide:

- ✅ Responsive web interface
- ✅ FastAPI REST API
- ✅ Interactive Swagger documentation
- ✅ Four Machine Learning classification models
- ✅ Real-time prediction results
- ✅ Prediction confidence scores
- ✅ Automatic SQLite prediction logging
- ✅ Latest prediction retrieval

---

# 📸 Application Screenshots

The following screenshots showcase the user interface, prediction workflow, Machine Learning model comparison, and REST API documentation of the Iris Flower Classification application.

These images provide an overview of the application's functionality without requiring users to run the project locally.

---

# 🏠 Home Page

The application features a clean, modern, and responsive interface where users can:

- Select one of the available Machine Learning models
- Enter Iris flower measurements
- Submit prediction requests
- Receive instant prediction results

<p align="center">
  <img src="assets/frontend.png" alt="Frontend Interface" width="900">
</p>

---

# 🌸 Prediction Result

After submitting the flower measurements, the frontend communicates with the FastAPI backend and displays:

- Selected Machine Learning model
- Predicted Iris flower species
- Prediction confidence score

The prediction is displayed dynamically without refreshing the page.

<p align="center">
  <img src="assets/result_frontend.png" alt="Prediction Result" width="900">
</p>

---

# 🤖 Predictions Using Different Machine Learning Models

One of the application's key features is the ability to compare predictions generated by multiple Machine Learning algorithms.

Users can easily switch between the available models, allowing them to observe how different classifiers perform on the same input data.

The supported models include:

- Logistic Regression
- Decision Tree
- Random Forest
- K-Nearest Neighbors (KNN)

Example prediction results for different models:

<p align="center">
  <img src="assets/result_logistic_regression.png" alt="Logistic Regression Prediction" width="850">
</p>

<p align="center">
  <img src="assets/result_decision_tree.png" alt="Decision Tree Prediction" width="850">
</p>

<p align="center">
  <img src="assets/result_knn.png" alt="KNN Prediction" width="850">
</p>

<p align="center">
  <img src="assets/result_random_forest.png" alt="Random Forest Prediction" width="850">
</p>

> **Note:** If all four prediction results are combined into a single comparison image, replace the four screenshots above with one image for a cleaner presentation.

---

# 📖 Interactive Swagger Documentation

FastAPI automatically generates interactive API documentation using Swagger UI.

The documentation enables developers to:

- Explore all available endpoints
- Execute API requests directly from the browser
- View request and response schemas
- Inspect JSON responses
- Test the application without external tools such as Postman

<p align="center">
  <img src="assets/main_swagger.png" alt="Swagger Documentation" width="900">
</p>

---

# 🔍 Prediction API Example

The `/predict` endpoint accepts flower measurements and the selected Machine Learning model, then returns the prediction and confidence score.

Example API response displayed in Swagger UI:

<p align="center">
  <img src="assets/results_swagger.png" alt="Prediction API Response" width="900">
</p>

---

# 🎯 Features Demonstrated

The screenshots above highlight the application's core functionality:

- Responsive web interface
- Multiple Machine Learning model selection
- Real-time Iris flower prediction
- Prediction confidence score
- FastAPI REST API
- Interactive Swagger documentation
- Automatic request validation using Pydantic
- Structured JSON responses
- SQLite prediction history
- End-to-end Machine Learning deployment

---

# 🚀 Complete Application Workflow

```text
                 User
                   │
                   ▼
      Open Web Application
                   │
                   ▼
     Select Machine Learning Model
                   │
                   ▼
      Enter Flower Measurements
                   │
                   ▼
         Submit Prediction
                   │
                   ▼
        FastAPI Backend API
                   │
                   ▼
     Validate Input (Pydantic)
                   │
                   ▼
    Load Selected ML Model
                   │
                   ▼
      Scale Input Features
                   │
                   ▼
       Predict Flower Species
                   │
                   ▼
   Calculate Confidence Score
                   │
                   ▼
   Save Prediction to SQLite
                   │
                   ▼
      Return JSON Response
                   │
                   ▼
 Display Prediction on Frontend
```

---

# 📷 Assets Directory

```text
assets/
│
├── frontend.png
├── result_frontend.png
├── result_logistic_regression.png
├── result_decision_tree.png
├── result_knn.png
├── result_random_forest.png
├── main_swagger.png
└── results_swagger.png
```

---

# 🚀 Future Improvements

Although the current application provides a complete end-to-end Machine Learning solution, several enhancements could further improve its functionality and scalability.

Potential future improvements include:

- Add additional Machine Learning classification algorithms.
- Support custom dataset uploads for user-defined predictions.
- Implement user authentication and authorization.
- Store prediction confidence and selected model in the database.
- Record timestamps for every prediction.
- Display complete prediction history in the frontend.
- Export prediction history to CSV or Excel.
- Deploy the application using Docker.
- Integrate PostgreSQL or MySQL for larger-scale deployments.
- Deploy the project to cloud platforms such as Render, Railway, or Azure.
- Add automated unit and integration tests.
- Implement CI/CD using GitHub Actions.
- Build a dashboard for model performance visualization.
- Add dark mode support for the frontend.

---

# 🧪 Testing

The application has been tested across multiple scenarios to ensure reliability and correctness.

Testing included:

- Valid prediction requests
- Invalid input validation
- Machine Learning model selection
- API endpoint verification
- Swagger API testing
- Frontend and backend integration
- SQLite database operations
- Cross-Origin Resource Sharing (CORS)
- Prediction confidence calculation
- Retrieval of the latest prediction

These tests help ensure the application behaves correctly under normal operating conditions.

---

# 📦 Deployment

The application is designed to be easily deployable.

Deployment options include:

- Local machine
- Docker containers
- Render
- Railway
- Microsoft Azure
- AWS
- Google Cloud Platform

Because the backend is built with FastAPI and the frontend is static HTML/CSS/JavaScript, deployment is lightweight and straightforward.

---

# 🤝 Contributing

Contributions are welcome.

If you would like to improve this project:

1. Fork the repository.
2. Create a new feature branch.
3. Commit your changes.
4. Push the branch.
5. Open a Pull Request.

Suggestions, bug reports, and feature requests are always appreciated.

---

# 📜 License

This project is licensed under the MIT License.

You are free to use, modify, and distribute this project under the terms of the MIT License.

For more information, see the `LICENSE` file included in this repository.

---

# 👨‍💻 Author

**Your Name**

Computer Science & Artificial Intelligence Graduate

Passionate about:

- Machine Learning
- Artificial Intelligence
- Data Science
- Backend Development
- Full-Stack AI Applications

---

# 🙏 Acknowledgments

Special thanks to:

- The Scikit-learn development team for providing powerful Machine Learning tools.
- The FastAPI community for the excellent API framework.
- The creators of the Iris dataset.
- The Python open-source community.
- Everyone who contributed feedback and support throughout the development of this project.

---

# 📚 References

- Fisher, R. A. (1936). *The Use of Multiple Measurements in Taxonomic Problems.*
- Scikit-learn Documentation
- FastAPI Documentation
- NumPy Documentation
- Pandas Documentation
- Joblib Documentation
- SQLite Documentation

---

# ⭐ Support the Project

If you found this project useful or interesting:

⭐ Star this repository on GitHub.

Your support helps others discover the project and motivates future improvements.

---

# 📬 Contact

Feel free to connect or reach out for questions, suggestions, or collaboration opportunities.

- LinkedIn: https://linkedin.com/in/your-profile
- GitHub: https://github.com/your-username
- Email: 