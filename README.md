# 🌸 Iris Flower Classification System

> A full-stack Machine Learning web application for Iris flower species classification using multiple Machine Learning algorithms, FastAPI, SQLite, and a responsive frontend.

![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-07405E?style=for-the-badge&logo=sqlite&logoColor=white)
![GitHub last commit](https://img.shields.io/github/last-commit/MarinaMossa111/iris-flower-classification?style=for-the-badge)
![GitHub repo size](https://img.shields.io/github/repo-size/MarinaMossa111/iris-flower-classification?style=for-the-badge)

---

## 📑 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Machine Learning Models](#-machine-learning-models)
- [Application Preview](#-application-preview)
- [Installation](#-installation)
- [API Endpoints](#-api-endpoints)
- [Future Improvements](#-future-improvements)
- [Documentation](#-documentation)
- [Author](#-author)

---

# 📖 Overview

The Iris Flower Classification System is an end-to-end Machine Learning application that predicts Iris flower species using multiple supervised learning algorithms.

The project demonstrates the complete Machine Learning deployment workflow, including:

- Data preprocessing
- Model training and evaluation
- REST API development with FastAPI
- Interactive Swagger documentation
- Responsive web frontend
- SQLite prediction history
- Real-time predictions

# 📖 Overview

The Iris Flower Classification System is an end-to-end Machine Learning application that predicts Iris flower species using multiple supervised learning algorithms.

The project demonstrates the complete ML deployment workflow, including:

- Data preprocessing
- Model training and evaluation
- REST API development using FastAPI
- Interactive Swagger documentation
- Responsive web frontend
- SQLite prediction history
- Real-time predictions

---

# ✨ Features

- 🌸 Iris flower classification
- 🤖 Multiple Machine Learning models
- 📊 Model performance comparison
- ⚡ FastAPI REST API
- 📖 Interactive Swagger documentation
- 🎨 Responsive frontend
- 🗄 SQLite prediction history
- 📈 Prediction confidence score
- 🔄 Dynamic model selection
- ✅ Request validation using Pydantic

---

# 🛠 Tech Stack

| Category | Technologies |
|-----------|--------------|
| Language | Python |
| Machine Learning | Scikit-learn |
| Backend | FastAPI |
| Frontend | HTML, CSS, JavaScript |
| Database | SQLite |
| API Documentation | Swagger UI |
| Model Serialization | Joblib |

---

# 📁 Project Structure

```text
iris-flower-classification/
│
├── backend/
├── frontend/
├── models/
├── assets/
├── README.md
├── DOCUMENTATION.md
└── LICENSE
````

---

# 📊 Machine Learning Models

| Model               | Accuracy | Precision | Recall | F1-Score |
| ------------------- | -------: | --------: | -----: | -------: |
| Logistic Regression |   93.33% |    93.33% | 93.33% |   93.33% |
| K-Nearest Neighbors |   93.33% |    94.44% | 93.33% |   93.27% |
| Decision Tree       |   93.33% |    93.33% | 93.33% |   93.33% |
| Random Forest       |   90.00% |    90.24% | 90.00% |   89.97% |

---

# 📸 Application Preview

## 🏠 Home Page

<p align="center">
<img width="960" height="440" alt="frontend" src="https://github.com/user-attachments/assets/cc29a238-cc39-42df-b2eb-fb0bbfbe8223" width="900">
</p>

---

## 🌸 Prediction Result

<p align="center">
<img width="960" height="443" alt="prediction_result" src="https://github.com/user-attachments/assets/f8106698-e1c5-4cc7-8b40-6e6b011c0f9f" />

<img width="960" height="437" alt="resultforanothermodels_frontend" src="https://github.com/user-attachments/assets/44a09fd1-efe2-4fda-aec6-4ccb05847bdc" />

</p>
---

## 📖 Swagger Documentation

<p align="center">
  <img width="648" height="399" alt="Screenshot 2026-07-22 011038" src="https://github.com/user-attachments/assets/b961ea37-0d93-4cd1-9667-dde193034955" />



</p>

---

## 🔍 Prediction API

<p align="center">
<img width="644" height="347" alt="results_swagger" src="https://github.com/user-attachments/assets/bc43381c-73f2-4337-9cb9-21928327c219" />
</p>

---

# 🚀 Installation

```bash
git clone https://github.com/your-username/iris-flower-classification.git

cd iris-flower-classification

python -m venv venv

venv\Scripts\activate

cd backend

pip install -r requirements.txt

uvicorn main:app --reload
```

Frontend:

Open the `frontend` folder using Live Server.

---

# 🌐 API Endpoints

| Method | Endpoint           |
| ------ | ------------------ |
| GET    | /                  |
| GET    | /models            |
| POST   | /predict           |
| GET    | /latest_prediction |

---

# 🚀 Future Improvements

* User authentication
* Prediction history dashboard
* Docker deployment
* PostgreSQL integration
* CI/CD pipeline
* Cloud deployment

---

# 📚 Documentation

This README provides a quick overview of the project.

For detailed technical documentation covering:

* Project Architecture
* Machine Learning Pipeline
* Backend (FastAPI)
* Frontend
* SQLite Database
* API Documentation
* Testing
* Deployment
* Future Improvements

please refer to:

## 📖 [DOCUMENTATION.md](DOCUMENTATION.md)

---

# 👨‍💻 Author

**Marin Mossa**

Computer Science & Artificial Intelligence Graduate

* LinkedIn: [https://linkedin.com/in/your-profile](https://www.linkedin.com/in/marina-mossa-9480a5284/)
* GitHub: [https://github.com/your-username](https://github.com/MarinaMossa111)
