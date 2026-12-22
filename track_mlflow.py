import pickle
from pathlib import Path
import mlflow

BASE = Path(__file__).resolve().parent
MODEL_DIR = BASE / "notebooks" / "models"

# Load saved metadata
with open(MODEL_DIR / "loan_default_metadata.pkl", "rb") as f:
    loan = pickle.load(f)

with open(MODEL_DIR / "customer_churn_metadata.pkl", "rb") as f:
    churn = pickle.load(f)

# Correct churn metadata using final test results
churn.update({
    "accuracy": 0.7283,
    "precision": 0.3749,
    "recall": 0.5696,
    "f1_score": 0.4228,
    "roc_auc": 0.7397
})

with open(MODEL_DIR / "customer_churn_metadata.pkl", "wb") as f:
    pickle.dump(churn, f)

mlflow.set_tracking_uri("sqlite:///mlflow.db")

experiments = [
    (
        "Loan_Default_Prediction",
        loan,
        "loan_default_calibrated_xgboost.pkl",
        "loan_default_metadata.pkl"
    ),
    (
        "Customer_Churn_Prediction",
        churn,
        "customer_churn_random_forest.pkl",
        "customer_churn_metadata.pkl"
    )
]

for experiment_name, metadata, model_file, metadata_file in experiments:
    mlflow.set_experiment(experiment_name)

    with mlflow.start_run(run_name=metadata["model_name"]):
        mlflow.log_params({
            "model_name": metadata["model_name"],
            "prediction_stage": metadata["prediction_stage"],
            "threshold": float(metadata["threshold"]),
            "features": ", ".join(metadata["features"]),
            "target": metadata["target"],
            "data_type": metadata["data_type"]
        })

        if "prediction_window" in metadata:
            mlflow.log_param(
                "prediction_window", metadata["prediction_window"]
            )

        metrics = [
            "accuracy", "precision", "recall",
            "f1_score", "roc_auc"
        ]

        if "brier_score" in metadata:
            metrics.append("brier_score")

        mlflow.log_metrics({
            key: float(metadata[key]) for key in metrics
        })

        mlflow.set_tag("project", "Banking Credit Risk Intelligence")

        mlflow.log_artifact(str(MODEL_DIR / model_file))
        mlflow.log_artifact(str(MODEL_DIR / metadata_file))

        print(f"Logged experiment: {experiment_name}")

print("\nBoth experiments tracked successfully!")