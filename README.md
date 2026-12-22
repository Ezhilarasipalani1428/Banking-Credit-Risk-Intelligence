# Banking Credit Risk Intelligence

A banking analytics project that combines machine learning, Streamlit dashboards, MySQL and Tableau to explore loan default risk and customer churn.

## Live Application

[Open Banking Credit Risk Intelligence](https://banking-credit-risk-intelligence.streamlit.app/)

## Features

- **Loan Default Prediction** using XGBoost.
- **Customer Churn Prediction** using Random Forest.
- **Banking Overview Dashboard** for key banking metrics.
- **Model Information** with model performance details.
- **MLflow** experiment tracking and model registration.
- **MySQL** database with relational constraints and data validation.
- **Tableau** dashboards for banking and customer insights.

## Tech Stack

Python · MySQL · Pandas · NumPy · Scikit-learn · XGBoost · MLflow · Streamlit · Tableau

## Project Structure

```text
Banking-Credit-Risk-Intelligence/
│
├── app/
│   ├── Home.py
│   ├── pages/
│   └── utils/
│
├── notebooks/
│   ├── 01_Banking_Data_Generation_Clean.ipynb
│   └── models/
│
├── reports/
├── screenshots/
├── sql/
├── tableau_data/
│
├── Banking_Credit_Risk_Dashboard.twb
├── Banking_Credit_Risk_Dashboard_Final.twb
└── README.md
```

## Tableau Dashboards

[View the interactive dashboards on Tableau Public](https://public.tableau.com/app/profile/ezhilarasi.p/viz/Book1_17977472705740/Executive_Banking_Overview?publish=yes)

## Screenshots

### Streamlit Application

![Home](screenshots/home.png)

![Loan Default Prediction](screenshots/loan_prediction.png)

![Customer Churn Prediction](screenshots/churn_prediction.png)

![Overview Dashboard](screenshots/overview_dashboard.png)

![Model Information](screenshots/model_information.png)

### MLflow

![MLflow Experiments](screenshots/mlflow_experiments.png)

### Tableau

![Executive Banking Overview](screenshots/tableau_executive.png)

![Credit Risk Analysis](screenshots/tableau_credit_risk.png)

## Run Locally

**1. Clone the repository**

```bash
git clone https://github.com/Ezhilarasipalani1428/Banking-Credit-Risk-Intelligence.git
cd Banking-Credit-Risk-Intelligence
```

**2. Create and activate a virtual environment**

```bash
python -m venv venv
venv\\Scripts\\activate
```

**3. Install dependencies**

Install the required Python packages: Streamlit, Pandas, NumPy, Scikit-learn, XGBoost, MLflow and MySQL Connector/Python.

**4. Configure MySQL**

Create the database and tables using the SQL files in the `sql/` folder. Configure your local database connection and credentials.

**5. Run the application**

```bash
streamlit run app/Home.py
```

## Note

This project uses synthetic banking data for educational and analytical purposes. It is not intended for real-world credit decisions.

## Author

**Ezhilarasi P.**

[GitHub](https://github.com/Ezhilarasipalani1428) · [LinkedIn](https://www.linkedin.com/in/ezhilarasi-palani-7255ba351/)
