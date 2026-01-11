# 🌸 Iris Classification using Machine Learning Pipelines

This project demonstrates an end-to-end machine learning workflow on the Iris dataset using Python and scikit-learn.  
It covers data loading, cleaning, preprocessing, model training, pipeline creation, and evaluation.

---

## 📌 Project Highlights
- Dataset loaded from Seaborn and exported locally
- Duplicate and outlier handling (IQR method)
- Proper train-test split with stratification
- Machine Learning Pipelines to avoid data leakage
- Comparison of multiple classification models
- Best model saved for reuse

---

## 🧠 Models Used
- Logistic Regression
- Decision Tree Classifier
- Random Forest Classifier

---

## 📊 Model Performance
- Logistic Regression Accuracy: **93.10%**
- Decision Tree Accuracy: **93.10%**
- Random Forest Accuracy: **96.55%**

Random Forest performed best due to ensemble learning and better generalization.

---

## 🗂 Project Structure

iris-ml-pipeline/
│
├── data/
│ └── iris.csv
│
├── iris_pipeline.ipynb
│
├── random_forest_pipeline.pkl
│
├── README.md
├── requirements.txt
└── .gitignore

## ⚙️ How to Run
1. Clone the repository  
2. Install dependencies  
   ```bash
   pip install -r requirements.txt
