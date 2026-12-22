\# Banking Credit Risk Intelligence



A banking analytics project that combines machine learning, Streamlit dashboards, MySQL and Tableau to explore loan default risk and customer churn.



\## Features



\- \*\*Loan Default Prediction\*\* using XGBoost.

\- \*\*Customer Churn Prediction\*\* using Random Forest.

\- \*\*Banking Overview Dashboard\*\* for key banking metrics.

\- \*\*Model Information\*\* with model performance details.

\- \*\*MLflow\*\* experiment tracking and model registration.

\- \*\*MySQL\*\* database with relational constraints and data validation.

\- \*\*Tableau\*\* dashboards for banking and customer insights.



\## Tech Stack



Python · MySQL · Pandas · NumPy · Scikit-learn · XGBoost · MLflow · Streamlit · Tableau



\## Project Structure



```text

Banking-Credit-Risk-Intelligence/

│

├── app/

│   ├── Home.py

│   ├── pages/

│   └── utils/

│

├── notebooks/

│   ├── 01\_Banking\_Data\_Generation\_Clean.ipynb

│   └── models/

│

├── reports/

├── screenshots/

├── sql/

├── tableau\_data/

│

├── Banking\_Credit\_Risk\_Dashboard.twb

├── Banking\_Credit\_Risk\_Dashboard\_Final.twb

└── README.md

```



\## Tableau Dashboards



\[View the interactive dashboards on Tableau Public](https://public.tableau.com/app/profile/ezhilarasi.p/viz/Book1\_17977472705740/Executive\_Banking\_Overview?publish=yes)



\## Screenshots



\### Streamlit Application



!\[Home](screenshots/home.png)



!\[Loan Default Prediction](screenshots/loan\_prediction.png)



!\[Customer Churn Prediction](screenshots/churn\_prediction.png)



!\[Overview Dashboard](screenshots/overview\_dashboard.png)



!\[Model Information](screenshots/model\_information.png)



\### MLflow



!\[MLflow Experiments](screenshots/mlflow\_experiments.png)



\### Tableau



!\[Executive Banking Overview](screenshots/tableau\_executive.png)



!\[Credit Risk Analysis](screenshots/tableau\_credit\_risk.png)



\## Run Locally



\*\*1. Clone the repository\*\*



```bash

git clone https://github.com/Ezhilarasipalani1428/Banking-Credit-Risk-Intelligence.git

cd Banking-Credit-Risk-Intelligence

```



\*\*2. Create and activate a virtual environment\*\*



```bash

python -m venv venv

venv\\Scripts\\activate

```



\*\*3. Install dependencies\*\*



Install the required Python packages: Streamlit, Pandas, NumPy, Scikit-learn, XGBoost, MLflow and MySQL Connector/Python.



\*\*4. Configure MySQL\*\*



Create the database and tables using the SQL files in the `sql/` folder. Configure your local database connection and credentials.



\*\*5. Run the application\*\*



```bash

streamlit run app/Home.py

```



\## Note



This project uses synthetic banking data for educational and analytical purposes. It is not intended for real-world credit decisions.



\## Author



\*\*Ezhilarasi P.\*\*



\[GitHub](https://github.com/Ezhilarasipalani1428) · \[LinkedIn](https://www.linkedin.com/in/ezhilarasi-palani-7255ba351/)



