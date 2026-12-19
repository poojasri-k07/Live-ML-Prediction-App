# Live ML Prediction App – Customer Churn Prediction

## Project Overview
A machine learning web application that predicts whether a telecom customer is likely to churn or stay. Built using Python, Scikit-learn, and Streamlit.

## Live Application
[Click here to try the Live ML Prediction App](https://live-ml-prediction-app-mgt6bkmf3pdzaihv3pb6tq.streamlit.app/)

## Features
- Enter customer information through an interactive interface.
- Try Sample Input to automatically populate example customer details.
- Predict customer churn using a trained Machine Learning model.
- Display prediction results instantly.

## Technologies Used
- Python
- Pandas
- Scikit-learn
- Streamlit
- Joblib

## Project Files
- `app.py` – Streamlit application.
- `requirements.txt` – Python dependencies.
- `churn_pipeline.joblib` – Trained ML pipeline.

## How to Run Locally
1. Clone this repository.
2. Install the required dependencies:
   `pip install -r requirements.txt`
3. Run the application:
   `streamlit run app.py`

## Model
Gradient Boosting Classifier integrated into a preprocessing pipeline.

## Project Status
Successfully developed and deployed using Streamlit Community Cloud.
