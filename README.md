# UPI Fraud Shield 🛡️

A Machine Learning-Based UPI Fraud Detection and Monitoring System designed to identify potentially fraudulent transactions and support fraud-risk analysis.

## 📌 Project Overview

UPI Fraud Shield uses machine learning techniques to analyse transaction patterns and detect suspicious UPI transactions. The project combines exploratory data analysis, feature engineering, predictive modelling, model explainability, and a Streamlit-based monitoring application.

## ✨ Key Features

- Exploratory Data Analysis (EDA)
- Transaction feature engineering
- Machine learning-based fraud detection
- Logistic Regression and LightGBM models
- Time-based model evaluation
- SHAP-based model explainability
- Streamlit application for fraud monitoring
- Transaction monitoring and risk analysis

## 🛠️ Technologies Used

- **Programming:** Python
- **Machine Learning:** Scikit-learn, LightGBM
- **Data Analysis:** Pandas, NumPy
- **Visualization:** Matplotlib, Seaborn
- **Explainable AI:** SHAP
- **Application:** Streamlit
- **Model Storage:** Joblib
- **Development:** Jupyter Notebook / Google Colab

## 📂 Project Structure

```text
UPI_Fraud_Shield/
│
├── UPI_Fraud_Detection.ipynb
├── upi_transactions.csv
├── app.py
├── fraud_model.joblib
├── monitor.csv
├── requirements.txt
└── README.md
```

*Note: The actual repository may contain additional generated files or folders.*

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/UPI_Fraud_Shield.git
cd UPI_Fraud_Shield
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal to access the application.

## 🧠 Machine Learning Approach

The project explores and evaluates:

- Logistic Regression
- LightGBM

A time-based evaluation strategy is used to assess model performance. SHAP is used to help interpret model predictions and understand feature contributions.

## 📊 Model Explainability

SHAP (SHapley Additive exPlanations) helps explain how different transaction features contribute to the model's predictions.

## ⚠️ Disclaimer

This project is developed for educational and research purposes. Payment decisions represented by the application are a teaching simulation. Model scores should not be interpreted as calibrated fraud probabilities or used as the sole basis for real-world financial decisions.

## 👨‍💻 Author

**Shiva Kashyap Yellavajhala**

M.Tech – Computer Science and Engineering (AI & ML)

---

⭐ If you find this project interesting, consider giving the repository a star!
