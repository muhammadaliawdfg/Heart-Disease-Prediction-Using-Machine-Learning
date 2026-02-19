# ❤️ Heart Disease Prediction Using Machine Learning

A machine learning project that predicts the presence of heart disease based on patient medical attributes.  
This project compares multiple classification algorithms and evaluates their performance to determine the most effective model.

---

## Project Overview

Cardiovascular diseases are one of the leading causes of death globally. Early detection using machine learning can help in preventive healthcare.

This project builds a supervised learning pipeline that:
- Cleans and preprocesses medical data
- Trains multiple classification models
- Evaluates performance using proper metrics
- Selects the best performing model

---

##  Problem Statement

Given patient medical features such as age, cholesterol level, chest pain type, blood pressure, etc., predict whether the patient has heart disease or not.

- **Type:** Binary Classification
- **Target Variable:** `target`
  - 0 → No Heart Disease
  - 1 → Heart Disease

---

## Dataset Features

The dataset contains medical attributes including:

- Age
- Sex
- Chest Pain Type (cp)
- Resting Blood Pressure (trestbps)
- Cholesterol (chol)
- Fasting Blood Sugar (fbs)
- Rest ECG Results (restecg)
- Maximum Heart Rate (thalach)
- Exercise Induced Angina (exang)
- ST Depression (oldpeak)
- Slope
- Number of Major Vessels (ca)
- Thalassemia (thal)

---

## Tech Stack

- Python
- NumPy
- Pandas
- Matplotlib / Seaborn
- Scikit-learn
- Jupyter Notebook

---

## Machine Learning Pipeline

###  Data Preprocessing
- Handling missing values
- Feature-target split
- Train-test split
- Feature scaling (StandardScaler)

### Models Implemented
- Logistic Regression
- K-Nearest Neighbors (KNN)
- Decision Tree
- Random Forest
- Support Vector Machine (SVM)

###  Model Evaluation
- Accuracy Score
- Confusion Matrix
- Precision
- Recall
- F1 Score

---

##  Results

The models were compared based on accuracy and evaluation metrics.  
The best performing model was selected based on overall classification performance.

*(You can add your actual accuracy values here)*

Example:

| Model | Accuracy |
|--------|----------|
| Logistic Regression | 85% |
| Random Forest | 89% |
| SVM | 87% |

---

##  Key Learnings

- Importance of data preprocessing
- Impact of feature scaling on ML models
- Model comparison and evaluation techniques
- Understanding bias vs variance tradeoff
- Importance of recall in medical datasets

---

##  How to Run the Project

### 1️⃣ Clone the repository
```bash
git clone https://github.com/your-username/heart-disease-prediction.git
download dataset from this link:https://www.kaggle.com/datasets/johnsmith88/heart-disease-dataset
