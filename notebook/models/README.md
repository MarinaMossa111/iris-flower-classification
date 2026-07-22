I updated the **models README** to match your current project structure and implementation.

Changes made:

* Updated model files because you now have **4 models**, not only `iris_classifier.pkl`.
* Added `model_results.json`.
* Updated serialization section.
* Updated project structure to match your current folders.
* Removed outdated references to only one model.
* Kept the ML-focused README separate from backend/frontend documentation.

Use this as:

```
models/README.md
```

```markdown
# 🌸 Iris Flower Classification: Machine Learning Models

---

## 📌 Project Overview

This folder contains the trained Machine Learning models and preprocessing objects used in the Iris Flower Classification project.

The models were trained to classify Iris flowers into one of three species:

- Setosa
- Versicolor
- Virginica

The classification is based on four physical measurements:

- Sepal Length
- Sepal Width
- Petal Length
- Petal Width

This folder contains the serialized models that are loaded by the FastAPI backend to perform real-time predictions.

---

# 📂 Models Directory Structure

```

models/

│
├── logistic_regression.pkl
├── knn.pkl
├── decision_tree.pkl
├── random_forest.pkl
│
├── scaler.pkl
├── label_encoder.pkl
│
└── model_results.json

```

---

# 🤖 Trained Machine Learning Models

The following classification algorithms were trained and saved:

---

## Logistic Regression

A linear classification algorithm that estimates the probability of each class based on the input features.

File:

```

logistic_regression.pkl

```

---

## K-Nearest Neighbors (KNN)

A distance-based classification algorithm that predicts classes based on the closest training samples.

File:

```

knn.pkl

```

---

## Decision Tree

A tree-based model that learns decision rules from the training data.

File:

```

decision_tree.pkl

```

---

## Random Forest

An ensemble learning algorithm that combines multiple decision trees to improve prediction performance.

File:

```

random_forest.pkl

```

---

# ⚙️ Preprocessing Objects

## Feature Scaler

File:

```

scaler.pkl

```

The StandardScaler object is used to apply the same feature scaling during inference as used during model training.

The input features:

- Sepal Length
- Sepal Width
- Petal Length
- Petal Width

are transformed before being passed to the Machine Learning models.

---

## Label Encoder

File:

```

label_encoder.pkl

```

The LabelEncoder converts numerical model predictions back into the original Iris class names:

```

0 → Setosa

1 → Versicolor

2 → Virginica

```

---

# 📊 Model Evaluation Results

The trained models were evaluated using:

- Accuracy
- Precision
- Recall
- F1 Score

Evaluation results are stored in:

```

model_results.json

````

## Results

| Model | Accuracy | Precision | Recall | F1 Score |
|---|---|---|---|---|
| Logistic Regression | 0.933333 | 0.933333 | 0.933333 | 0.933333 |
| K-Nearest Neighbors | 0.933333 | 0.944444 | 0.933333 | 0.932660 |
| Decision Tree | 0.933333 | 0.933333 | 0.933333 | 0.933333 |
| Random Forest | 0.900000 | 0.902357 | 0.900000 | 0.899749 |

---

# 💾 Model Serialization

All trained models and preprocessing components were saved using Joblib.

Example:

```python
import joblib

joblib.dump(
    model,
    "model.pkl"
)
````

These files allow the application to load trained models directly without retraining.

---

# 🔄 Model Loading Workflow

During prediction:

```
User Input

↓

Feature Scaling
(scaler.pkl)

↓

Selected Machine Learning Model

↓

Prediction

↓

Label Encoding Conversion
(label_encoder.pkl)

↓

Species Name Output
```

---

# 🔗 Backend Integration

The FastAPI backend loads these files automatically.

Example:

```python
model = joblib.load(
    "models/logistic_regression.pkl"
)

scaler = joblib.load(
    "models/scaler.pkl"
)

label_encoder = joblib.load(
    "models/label_encoder.pkl"
)
```

The loaded models are then used through:

```
POST /predict
```

API endpoint.

---

# 🛠️ Technologies Used

* Python
* Scikit-learn
* NumPy
* Pandas
* Joblib
* Jupyter Notebook

---

# 📌 Notes

* The models were trained using the Iris dataset.
* All models use the same preprocessing pipeline.
* The backend can dynamically select between different trained models.
* The saved files allow predictions without repeating the training process.

---

# 🔮 Future Improvements

Possible improvements:

* Perform hyperparameter optimization.
* Add cross-validation results.
* Add model versioning.
* Track model experiments.
* Automate model training pipelines.
* Deploy models using cloud services.

---

# 👤 Author

**Marina Mossa**

Machine Learning Enthusiast | AI Engineer

```

This README now represents the **actual `models/` folder** in your final architecture:

```

Iris-Flower-Classification/

├── backend/
├── frontend/
├── models/  ← this README belongs here
├── notebooks/
└── README.md

```

It also makes the repository look more professional because each component documents its own responsibility.
```
