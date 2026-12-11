Fraud Detection System

Project Overview:

The Fraud Detection System is a Machine Learning based web application developed to identify fraudulent financial transactions. The system analyzes transaction information such as transaction amount, transaction type, sender balance, receiver balance, and balance movement patterns to determine whether a transaction is genuine or fraudulent.
The project combines Machine Learning prediction with rule-based fraud analysis to improve fraud detection accuracy and provide better transaction insights.
The system uses a Random Forest Classifier as the final prediction model because it achieved the highest accuracy among all trained models.

Objectives of the Project:

To detect fraudulent financial transactions using Machine Learning.
To analyze transaction patterns and abnormal balance movements.
To build a real-time fraud prediction system.
To create an interactive frontend and backend application.
To visualize transaction data using graphs and charts.
To improve fraud detection using rule-based validation.

Technologies Used:

Frontend Technologies
React
Vite
Axios
CSS
The frontend provides an interactive user interface where users can enter transaction details and view fraud prediction results.

Backend Technologies:

FastAPI
Python
The backend handles API requests, transaction processing, fraud analysis, and Machine Learning prediction.

Machine Learning Technologies:
Scikit-learn
Pandas
NumPy
Matplotlib
Seaborn

These libraries are used for:
data preprocessing
model training
model evaluation
data visualization

Features of the Project:
Fraud Detection using Machine Learning
Random Forest Prediction Model
FastAPI Backend API
React Frontend Interface
Dynamic Transaction Inputs
Rule-Based Fraud Detection
Data Visualizations
Transaction Analysis
Fraud Risk Detection
Modular Backend Architecture

Machine Learning Models Used:
The following Machine Learning models were trained and compared:

1.Logistic Regression:
Used as a baseline classification model for fraud detection.

2.Decision Tree Classifier:
Used to analyze transaction patterns and decision-based classification.

3.Random Forest Classifier:
Selected as the final model because it achieved the highest prediction accuracy and better fraud detection performance.

Best Performing Model:
Random Forest Classifier

Reason:
High accuracy
Better handling of large datasets
Reduced overfitting
Better fraud prediction capability

Dataset Information:
The project uses a financial transaction dataset containing
transaction amount
transaction type
sender balance
receiver balance
fraud labels
The dataset includes both genuine and fraudulent transactions.

Data Preprocessing Steps:
The following preprocessing steps were performed before training the models:

1.Removed unnecessary columns
Columns not useful for fraud prediction were removed to improve model performance.

2.Handled missing values
Missing or null values were removed to ensure clean training data.

3.Encoded categorical values
Transaction types were converted from categorical text values into numerical values using label encoding.

4.Feature selection
Important features related to fraud detection were selected for training.

5.Train-test split
The dataset was divided into:
training dataset
testing dataset
This helps evaluate model performance correctly.

Backend Architecture:
The backend follows modular FastAPI architecture.

Project flow:

User
↓
React Frontend
↓
FastAPI Backend
↓
Prediction Service
↓
Random Forest Model
↓
Prediction Result


Backend Structure:

backend/
app.py
model_loader.py

routes/
prediction_routes.py

schemas/
prediction_schema.py

services/
prediction_service.py

Explanation of Backend Components:
app.py
Main FastAPI application file responsible for:
initializing backend server
configuring CORS
registering routes

routes:
Contains API endpoint logic.

Example:
prediction endpoint

schemas:
Contains request validation models using Pydantic.
Ensures correct transaction data format is received from frontend.

services:
Contains fraud detection business logic including:
rule-based fraud analysis
Machine Learning prediction
fraud explanation generation

model_loader.py:
Loads trained Machine Learning model once during backend startup.
Improves backend performance by avoiding repeated model loading.

Frontend Features:
The frontend allows users to:
select transaction type
enter transaction details
submit transactions for fraud analysis
view fraud prediction results
view transaction insights
view visualizations

Fraud Detection Logic:
The project uses two fraud detection methods:

1. Machine Learning Prediction
The Random Forest model predicts whether the transaction is fraudulent or genuine.

2. Rule-Based Fraud Detection
Additional fraud rules are applied such as:
abnormal balance movement
receiver balance not increasing after transfer
unusually large cash-out transactions
suspicious payment behavior
This improves fraud detection reliability.

Visualizations Included:
The project includes multiple data visualization graphs such as:

Fraud vs Genuine Transactions
Correlation Heatmap
Transaction Type Distribution
Average Transaction Amount by Type
Outlier Scatter Plot
Model Accuracy Comparison
Fraud vs Genuine Transaction Amounts
These visualizations help analyze fraud behavior and transaction patterns.

API Endpoint:
Prediction API Endpoint:
POST /predict

Backend URL:
http://127.0.0.1:8000/predict

How to Run the Project:
Step 1
Open terminal inside project folder.

Step 2
Create virtual environment:
python -m venv venv

Step 3
Activate virtual environment:
venv\Scripts\activate

Step 4
Install required libraries:
pip install -r requirements.txt

Running Backend:
Run the following command:
python -m uvicorn backend.app:app --reload

Backend runs at:
http://127.0.0.1:8000

Running Frontend:
Navigate to frontend folder and run:
npm install
npm run dev

Frontend runs at:
http://localhost:5173

Deployment Folder:
The deployment folder contains:
deployment guide
setup instructions
project execution steps


Project Outcome:
The Fraud Detection System successfully detects suspicious financial transactions using Machine Learning and rule-based analysis. The project provides real-time fraud prediction, transaction analysis, and data visualization through an interactive frontend and backend architecture.

Conclusion:
This project demonstrates how Machine Learning can be used to identify fraudulent financial transactions effectively. The system combines frontend development, backend APIs, Machine Learning models, and data visualization techniques to create a complete fraud detection application.
