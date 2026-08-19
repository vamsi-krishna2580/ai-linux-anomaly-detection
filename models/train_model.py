from pathlib import Path

import joblib
import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler


DATASET_PATH = Path("data/processed/normal_features.csv")
MODEL_PATH = Path("models/isolation_forest.joblib")
SCALER_PATH = Path("models/scaler.joblib")
FEATURES_PATH = Path("models/feature_names.joblib")


def main():
    df = pd.read_csv(DATASET_PATH)

    # Remove metadata columns
    metadata_columns = [
        "source",
        "workload_type",
        "label",
    ]

    feature_columns = [
        column for column in df.columns
        if column not in metadata_columns
    ]

    X = df[feature_columns]

    # Scale numerical features
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    # Train Isolation Forest using only normal behavior
    model = IsolationForest(
        n_estimators=200,
        contamination=0.10,
        random_state=42,
    )

    model.fit(X_scaled)

    # Save model components
    joblib.dump(model, MODEL_PATH)
    joblib.dump(scaler, SCALER_PATH)
    joblib.dump(feature_columns, FEATURES_PATH)

    # Test on training samples
    predictions = model.predict(X_scaled)
    scores = model.decision_function(X_scaled)

    result = df[["source", "workload_type"]].copy()
    result["anomaly_score"] = scores
    result["prediction"] = [
        "normal" if value == 1 else "anomaly"
        for value in predictions
    ]

    print("===== MODEL TRAINING COMPLETED =====")
    print(f"Training samples : {len(X)}")
    print(f"Features         : {len(feature_columns)}")
    print(f"Trees            : 200")

    print("\n===== PREDICTION SUMMARY =====")
    print(result["prediction"].value_counts())

    print("\n===== SAMPLE RESULTS =====")
    print(
        result.head(15).to_string(
            index=False
        )
    )

    print("\n===== MODEL FILES =====")
    print(MODEL_PATH)
    print(SCALER_PATH)
    print(FEATURES_PATH)


if __name__ == "__main__":
    main()
