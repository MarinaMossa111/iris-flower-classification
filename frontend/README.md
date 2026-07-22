# 🌸 Iris Flower Classification - Frontend

## 📌 Overview

This is the frontend interface for the **Iris Flower Classification** project.

The application provides an interactive web interface where users can:

- Select a Machine Learning model
- Enter Iris flower measurements
- Send prediction requests to the FastAPI backend
- View the predicted flower species
- View the selected model and confidence score

The frontend communicates with the backend API to perform real-time machine learning predictions.

---

# ✨ Features

- 🌸 Clean and responsive user interface
- 🤖 Multiple Machine Learning model selection
- 📊 Prediction confidence display
- 🔗 Real-time communication with FastAPI backend
- ⚡ Asynchronous API requests using JavaScript Fetch API
- 🎨 Modern styling using Tailwind CSS

---

# 🏗️ Project Structure

```
frontend/
│
├── index.html        # Main user interface
│
├── script.js         # API communication and prediction logic
│
└── README.md         # Frontend documentation
```

---

# 🖥️ Technologies Used

## HTML5

Used to create the structure of the web application.

## JavaScript (ES6)

Used for:

- Handling user input
- Sending API requests
- Processing backend responses
- Updating prediction results dynamically

## Tailwind CSS

Used for:

- Responsive layouts
- Modern UI components
- Styling the application without writing large CSS files

---

# 🔗 Backend Connection

The frontend communicates with the FastAPI backend through:

```
POST http://127.0.0.1:8000/predict
```

The frontend sends a JSON request:

```json
{
  "model": "logistic_regression",
  "sepal_length": 6.0,
  "sepal_width": 2.9,
  "petal_length": 4.5,
  "petal_width": 1.5
}
```

The backend returns:

```json
{
  "selected_model": "Logistic Regression",
  "prediction": "Versicolor",
  "confidence": 75.94
}
```

---

# 🚀 Running the Frontend

## 1. Start the Backend API First

Navigate to the project root:

```bash
cd Iris-Flower-Classification
```

Activate the virtual environment:

Windows:

```powershell
venv\Scripts\activate
```

Start FastAPI:

```bash
uvicorn backend.main:app --reload
```

The API will run at:

```
http://127.0.0.1:8000
```

---

## 2. Run the Frontend

Open the frontend folder:

```
frontend/
```

Open:

```
index.html
```

or use VS Code Live Server.

Example:

```
http://127.0.0.1:5500/frontend/index.html
```

---

# 🎯 User Workflow

1. Open the application
2. Select a Machine Learning model:

- Logistic Regression
- K-Nearest Neighbors
- Decision Tree
- Random Forest

3. Enter flower measurements:

- Sepal Length
- Sepal Width
- Petal Length
- Petal Width

4. Click:

```
Predict
```

5. The application displays:

- Predicted species
- Selected model
- Confidence score

---

# 📸 Application Preview

Example prediction:

```
Prediction Result

🌸 Versicolor

🤖 Model:
Logistic Regression

📊 Confidence:
75.94%
```

---

# 🔐 CORS Configuration

The backend allows frontend communication using FastAPI CORS middleware.

Allowed origins:

```
http://127.0.0.1:5500
http://localhost:5500
```

---

# 🔮 Future Improvements

Possible enhancements:

- Add model performance dashboard
- Display accuracy, precision, recall, and F1-score
- Add prediction history
- Deploy frontend and backend online
- Improve UI animations
- Add charts for model comparison

---

# 👨‍💻 Author

Iris Flower Classification is an end-to-end Machine Learning deployment project including:

- Data preprocessing
- Model training
- Model evaluation
- FastAPI backend
- Interactive frontend interface