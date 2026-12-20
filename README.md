# UPI Fraud Shield 🛡️

Welcome to the **UPI Fraud Shield** project! This is a Python-based machine learning project designed to identify potentially fraudulent UPI transactions using machine learning and Explainable AI (XAI).

The project uses **Logistic Regression and LightGBM** to analyse transaction data, identify suspicious patterns, and generate fraud risk predictions. It also uses **SHAP (SHapley Additive exPlanations)** to explain the factors influencing model predictions.

The project includes a Streamlit dashboard that allows users to analyse transactions, view risk scores, understand model decisions, and explore fraud monitoring information.

# 🛠️ Setup Instructions

Follow these steps to get the project running on your local machine.

### Prerequisites

- Python 3.x installed on your system.
- Visual Studio Code, Jupyter Notebook, or any Python-compatible IDE.
- pip package manager.
- Basic knowledge of Python and machine learning.

### Steps

1. Clone or download this repository to your local machine:

   ```bash
   git clone https://github.com/Shivakashyap16/UPI_Fraud_Shield.git
   ```

2. Navigate to the project directory:

   ```bash
   cd UPI_Fraud_Shield
   ```

3. Install the required Python libraries:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the Streamlit application:

   ```bash
   streamlit run app.py
   ```

5. Open the local URL displayed in the terminal to access the UPI Fraud Shield dashboard.

**Note:** The repository includes the trained model and supporting files required by the application.

# ⚙️ Project Architecture

The project follows a machine learning-based fraud detection workflow:

- **Data Ingestion:** Loads the UPI transaction dataset from `upi_transactions.csv`.
- **Data Preprocessing:** Examines transaction records, prepares the data, and performs feature engineering for model training.
- **Model Training:** Uses Logistic Regression and LightGBM to identify potentially fraudulent transaction patterns.
- **Model Evaluation:** Evaluates model performance using a time-based evaluation approach.
- **Fraud Prediction:** Analyses transaction information and generates a fraud risk score.
- **Explainable AI:** Uses SHAP to identify and display the features influencing individual predictions.
- **Dashboard & Monitoring:** Uses Streamlit to display transaction analysis, simulated fraud decisions, model explanations, and monitoring information.

# 📁 Project Structure

```text
UPI_Fraud_Shield/
│
├── README.md
├── UPI_Fraud_Detection.ipynb
├── upi_transactions.csv
├── app.py
├── fraud_model.joblib
├── monitor.csv
└── requirements.txt
```

# 📈 Features

- UPI transaction data analysis.
- Data preprocessing and feature engineering.
- Machine learning-based fraud detection.
- Logistic Regression and LightGBM models.
- Time-based model evaluation.
- Transaction risk scoring.
- SHAP-based prediction explanations.
- Interactive Streamlit dashboard.
- Simulated transaction decisions: Allow, Smart Hold, and Block.
- Fraud monitoring using historical monitoring data.
- Feature importance visualisation.
- Transaction-level risk analysis.

# 🧠 Machine Learning Models

The project uses two machine learning algorithms:

### 1. Logistic Regression

- Used as a baseline classification model.
- Analyses relationships between transaction features and fraud labels.
- Provides a reference for comparing model performance.

### 2. LightGBM

- A gradient boosting framework based on decision trees.
- Learns complex patterns in transaction data.
- Used to identify potentially fraudulent transactions.

Both models are evaluated using a time-based evaluation approach to assess their performance on transaction data across different time periods.

# 🔍 Explainable AI – SHAP

The project integrates **SHAP (SHapley Additive exPlanations)** to make machine learning predictions easier to understand.

SHAP helps explain:

- Which transaction features influence fraud predictions.
- Which features increase the predicted fraud risk.
- Which features decrease the predicted fraud risk.
- How individual features contribute to a particular prediction.

The dashboard presents these explanations through visualisations, helping users understand why a transaction may be flagged as suspicious.

# 📊 Sample Dataset Information

The project uses the `upi_transactions.csv` dataset.

| Dataset Information | Details |
|---|---:|
| Total Records | 113,588 |
| Total Columns | 13 |
| File Format | CSV |
| Data Type | UPI Transaction Data |

The dataset is used for transaction analysis, feature engineering, machine learning model development, and fraud detection.

# 📱 Streamlit Dashboard

The project includes an interactive dashboard developed using Streamlit.

The dashboard provides:

- Transaction risk analysis.
- Fraud risk score visualisation.
- Simulated transaction decision outcomes.
- SHAP-based explanations.
- Feature importance visualisation.
- Historical fraud monitoring information.

The dashboard demonstrates how machine learning predictions and explainability techniques can be combined to support UPI fraud analysis.

# 🔧 Customization

- Add or modify transaction records in `upi_transactions.csv` to experiment with different datasets.
- Modify `UPI_Fraud_Detection.ipynb` to experiment with preprocessing techniques, feature engineering, and machine learning models.
- Update model training and evaluation procedures to compare different algorithms.
- Modify `app.py` to customise the dashboard and introduce additional visualisations.
- Update `monitor.csv` to experiment with different monitoring scenarios.
- Add new explainability features to improve the interpretation of model predictions.

---

**Technologies Used:** Python | Pandas | NumPy | Scikit-learn | LightGBM | SHAP | Streamlit | Joblib | Jupyter Notebook | CSV
