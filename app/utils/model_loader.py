import pickle
import joblib
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
MODEL_DIR = BASE_DIR / "notebooks" / "models"

def load_pickle(filename):
    with open(MODEL_DIR / filename, "rb") as file:
        return pickle.load(file)

loan_model = joblib.load(
    MODEL_DIR / "loan_default_calibrated_xgboost.pkl"
)

loan_metadata = load_pickle("loan_default_metadata.pkl")

churn_model = load_pickle("customer_churn_random_forest.pkl")

churn_metadata = load_pickle("customer_churn_metadata.pkl")
