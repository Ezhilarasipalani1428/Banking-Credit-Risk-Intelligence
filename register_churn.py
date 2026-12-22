import joblib
import mlflow
import mlflow.sklearn

mlflow.set_tracking_uri("sqlite:///mlflow.db")

model = joblib.load(
    "notebooks/models/customer_churn_random_forest.pkl"
)

mlflow.set_experiment("Customer_Churn_Prediction")

with mlflow.start_run(run_name="Registry_Logging") as run:
    mlflow.sklearn.log_model(
        sk_model=model,
        name="model",
        skops_trusted_types=[
            "sklearn.tree._tree.Tree"
        ]
    )
    model_uri = f"runs:/{run.info.run_id}/model"

registered = mlflow.register_model(
    model_uri=model_uri,
    name="Customer_Churn_Model"
)

print("Registered:", registered.name)
print("Version:", registered.version)
