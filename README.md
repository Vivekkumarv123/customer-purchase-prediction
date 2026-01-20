# Customer Purchase Prediction Using Machine Learning

## 📌 Project Overview
This project predicts whether a customer will purchase a product or service based on demographic and behavioral data using classification algorithms.

## 📊 Dataset
Features used:
- Age
- Gender
- Annual Income
- Spending Score
- Previous Purchases

Target variable:
- Purchase (1 = Purchase, 0 = Not Purchase)

## ⚙️ Workflow
1. Data loading and preprocessing
2. Exploratory Data Analysis (EDA)
3. Feature scaling and encoding
4. Model training
5. Model evaluation
6. Deployment using Streamlit

## 🤖 Models Implemented
- Logistic Regression
- Decision Tree
- Random Forest

## 📈 Evaluation Metrics
- Accuracy
- Precision
- Recall
- F1 Score

All models achieved high performance due to the clean and well-structured dataset. Random Forest was selected for deployment due to its robustness and scalability.

## 🔍 Key Insights
- Higher spending scores and previous purchases strongly correlate with purchase behavior.
- Behavioral features play a crucial role in prediction accuracy.

## 🚀 Deployment
The model is deployed using Streamlit for real-time predictions.

👉 Deployed App Link: *(Add after deployment)*

## ▶️ How to Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
