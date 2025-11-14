import os
import json
import pandas as pd
import joblib
import mlflow
import mlflow.sklearn

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, roc_auc_score

# Path setup
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
PROCESSED_DIR = os.path.join(ROOT_DIR, "data", "processed")
MODEL_DIR = os.path.join(ROOT_DIR, "training", "models")

os.makedirs(MODEL_DIR, exist_ok=True)

def load_processed_data():
    path = os.path.join(PROCESSED_DIR, "current_window.csv")
    if not os.path.exists(path):
        raise FileNotFoundError("Processed file 'current_window.csv' not found.")
    
    df = pd.read_csv(path)
    return df

def main():
    # Start MLflow experiment
    mlflow.set_experiment("edgeguard-iot-anomaly")

    df = load_processed_data()

    # Prepare data
    X = df.drop(columns=["label", "device_id", "start_timestamp"])
    y = df["label"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    with mlflow.start_run() as run:
        # Log parameters
        mlflow.log_param("model_type", "RandomForest")
        mlflow.log_param("n_estimators", 100)

        model = RandomForestClassifier(
            n_estimators=100,
            random_state=42
        )

        model.fit(X_train, y_train)

        preds = model.predict(X_test)
        proba = model.predict_proba(X_test)[:, 1]

        accuracy = accuracy_score(y_test, preds)
        auc = roc_auc_score(y_test, proba)

        # Log metrics
        mlflow.log_metric("accuracy", accuracy)
        mlflow.log_metric("auc", auc)

        # Log model
        mlflow.sklearn.log_model(model, "model")

        # Save lightweight metadata for API later
        model_path = os.path.join(MODEL_DIR, "model.pkl")
        joblib.dump(model, model_path)

        meta_path = os.path.join(MODEL_DIR, "model_info.json")
        with open(meta_path, "w") as f:
            json.dump({
                "model_path": model_path,
                "accuracy": accuracy,
                "auc": auc,
                "mlflow_run_id": run.info.run_id
            }, f, indent=4)

        print("\n=============================")
        print("[OK] Training Complete")
        print("Accuracy:", accuracy)
        print("AUC:", auc)
        print("MLflow Run ID:", run.info.run_id)
        print("=============================\n")

if __name__ == "__main__":
    main()
