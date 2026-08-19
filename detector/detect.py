import sys
from pathlib import Path

import joblib
import pandas as pd

from features.feature_extractor import extract_features


MODEL_PATH = Path("models/isolation_forest.joblib")
SCALER_PATH = Path("models/scaler.joblib")
FEATURES_PATH = Path("models/feature_names.joblib")


def detect(input_csv):
    model = joblib.load(MODEL_PATH)
    scaler = joblib.load(SCALER_PATH)
    feature_names = joblib.load(FEATURES_PATH)

    # Extract OS-level features from new syscall trace
    features = extract_features(input_csv)

    # Keep exactly the same feature order used in training
    X = pd.DataFrame([features])

    for feature in feature_names:
        if feature not in X.columns:
            X[feature] = 0

    X = X[feature_names]

    # Apply training scaler
    X_scaled = scaler.transform(X)

    # AI prediction
    prediction = model.predict(X_scaled)[0]
    score = model.decision_function(X_scaled)[0]

    status = "NORMAL" if prediction == 1 else "ANOMALY"

    print()
    print("========== ANOMALY DETECTION RESULT ==========")
    print(f"Input trace   : {input_csv}")
    print(f"Prediction    : {status}")
    print(f"Anomaly score : {score:.6f}")
    print("==============================================")

    return status, score


def main():
    if len(sys.argv) != 2:
        print(
            "Usage: python -m detector.detect "
            "<parsed_syscall_csv>"
        )
        sys.exit(1)

    detect(Path(sys.argv[1]))


if __name__ == "__main__":
    main()
