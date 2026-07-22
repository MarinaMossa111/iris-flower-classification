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
<img src="assets/frontend.png" width="900">
</p>

---

## 🌸 Prediction Result

<p align="center">
<img src="assets/result_frontend.png" width="900">
</p>

---

## 📖 Swagger Documentation

<p align="center">
<img src="assets/main_swagger.png" width="900">
</p>

---

## 🔍 Prediction API

<p align="center">
<img src="assets/results_swagger.png" width="900">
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

**Your Name**

Computer Science & Artificial Intelligence Graduate

* LinkedIn: [https://linkedin.com/in/your-profile](https://linkedin.com/in/your-profile)
* GitHub: [https://github.com/your-username](https://github.com/your-username)

---

## My suggestion

I would keep:

- **`README.md`** → Around **250–350 lines** with the content above.
- **`DOCUMENTATION.md`** → Everything we've written together (your detailed sections).

This gives your repository a clean, professional first impression while preserving all the in-depth technical documentation for readers who want to explore the implementation.
```
