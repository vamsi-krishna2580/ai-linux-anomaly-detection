from pathlib import Path

import joblib
import pandas as pd

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report,
)


MODEL_PATH = Path("models/isolation_forest.joblib")
SCALER_PATH = Path("models/scaler.joblib")
FEATURES_PATH = Path("models/feature_names.joblib")

NORMAL_PATH = Path("data/processed/normal_features.csv")
ANOMALY_PATH = Path("data/processed/anomalous_features.csv")

OUTPUT_PATH = Path("data/processed/evaluation_results.csv")


def main():
    print("===== LOADING MODEL =====")

    model = joblib.load(MODEL_PATH)
    scaler = joblib.load(SCALER_PATH)
    feature_names = joblib.load(FEATURES_PATH)

    print("Model:", type(model).__name__)
    print("Features:", len(feature_names))

    print("\n===== LOADING DATASETS =====")

    normal_df = pd.read_csv(NORMAL_PATH)
    anomaly_df = pd.read_csv(ANOMALY_PATH)

    print("Normal samples:", len(normal_df))
    print("Anomalous samples:", len(anomaly_df))

    df = pd.concat([normal_df, anomaly_df], ignore_index=True)

    print("Total evaluation samples:", len(df))

    # Actual labels:
    # 0 = NORMAL
    # 1 = ANOMALY
    y_true = (df["label"] == "anomaly").astype(int)

    # Ensure exact feature order used during training
    X = df.copy()

    for feature in feature_names:
        if feature not in X.columns:
            X[feature] = 0

    X = X[feature_names]

    # Scale using the training scaler
    X_scaled = scaler.transform(X)

    # Isolation Forest:
    #  1 = normal
    # -1 = anomaly
    raw_prediction = model.predict(X_scaled)

    y_pred = (raw_prediction == -1).astype(int)

    # Decision score:
    # positive = more normal
    # negative = more anomalous
    scores = model.decision_function(X_scaled)

    df["actual"] = y_true.map({0: "NORMAL", 1: "ANOMALY"})
    df["predicted"] = pd.Series(y_pred).map(
        {0: "NORMAL", 1: "ANOMALY"}
    )
    df["anomaly_score"] = scores

    # Save individual predictions
    result_cols = [
        "source",
        "workload_type",
        "label",
        "actual",
        "predicted",
        "anomaly_score",
    ]

    df[result_cols].to_csv(OUTPUT_PATH, index=False)

    print("\n===== CONFUSION MATRIX =====")

    cm = confusion_matrix(y_true, y_pred)

    print("                 Predicted")
    print("               NORMAL  ANOMALY")
    print(f"Actual NORMAL   {cm[0][0]:>4}     {cm[0][1]:>4}")
    print(f"Actual ANOMALY  {cm[1][0]:>4}     {cm[1][1]:>4}")

    print("\n===== METRICS =====")

    print(f"Accuracy : {accuracy_score(y_true, y_pred):.4f}")
    print(
        f"Precision: "
        f"{precision_score(y_true, y_pred, zero_division=0):.4f}"
    )
    print(
        f"Recall   : "
        f"{recall_score(y_true, y_pred, zero_division=0):.4f}"
    )
    print(
        f"F1 Score : "
        f"{f1_score(y_true, y_pred, zero_division=0):.4f}"
    )

    print("\n===== CLASSIFICATION REPORT =====")

    print(
        classification_report(
            y_true,
            y_pred,
            target_names=["NORMAL", "ANOMALY"],
            zero_division=0,
        )
    )

    print("===== RESULTS BY WORKLOAD =====")

    summary = (
        df.groupby(["workload_type", "actual", "predicted"])
        .size()
        .reset_index(name="count")
    )

    print(summary.to_string(index=False))

    print(f"\nSaved detailed results to: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
