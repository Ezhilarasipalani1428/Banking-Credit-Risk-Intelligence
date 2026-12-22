import joblib
import mlflow
import mlflow.sklearn

mlflow.set_tracking_uri("sqlite:///mlflow.db")

trusted_types = [
    "sklearn.calibration._CalibratedClassifier",
    "sklearn.calibration._SigmoidCalibration",
    "xgboost.core.Booster",
    "xgboost.sklearn.XGBClassifier"
]

models = [
    ("Loan_Default_Prediction", "Loan_Default_Model",
     "notebooks/models/loan_default_calibrated_xgboost.pkl"),
    ("Customer_Churn_Prediction", "Customer_Churn_Model",
     "notebooks/models/customer_churn_random_forest.pkl")
]

for experiment, registry_name, model_path in models:
    model = joblib.load(model_path)
    mlflow.set_experiment(experiment)

    with mlflow.start_run(run_name="Registry_Logging") as run:
        mlflow.sklearn.log_model(
            sk_model=model,
            name="model",
            skops_trusted_types=trusted_types
        )
        model_uri = f"runs:/{run.info.run_id}/model"

    registered = mlflow.register_model(
        model_uri=model_uri,
        name=registry_name
    )

    print(f"Registered: {registry_name}, version: {registered.version}")

print("Both models registered successfully!")
