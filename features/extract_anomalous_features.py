import sys
from pathlib import Path

import pandas as pd

from features.feature_extractor import extract_features


def get_anomaly_type(name):
    if name.startswith("process_"):
        return "process"
    elif name.startswith("permission_"):
        return "permission"
    elif name.startswith("network_"):
        return "network"
    return "unknown"


def main():
    input_files = sorted(Path("data/anomalous").glob("*.csv"))

    if not input_files:
        print("No anomalous CSV files found")
        sys.exit(1)

    rows = []

    for path in input_files:
        features = extract_features(path)

        features["source"] = path.stem
        features["workload_type"] = get_anomaly_type(path.stem)
        features["label"] = "anomaly"

        rows.append(features)

    df = pd.DataFrame(rows)

    meta_cols = ["source", "workload_type", "label"]
    feature_cols = [c for c in df.columns if c not in meta_cols]

    df = df[meta_cols + feature_cols]

    output_path = Path("data/processed/anomalous_features.csv")
    df.to_csv(output_path, index=False)

    print(f"Processed {len(df)} anomalous traces")
    print(f"Saved to: {output_path}")

    print("\n===== ANOMALY DISTRIBUTION =====")
    print(df["workload_type"].value_counts())

    print("\n===== DATASET SHAPE =====")
    print(df.shape)

    print("\n===== SAMPLE DATA =====")
    print(
        df[
            [
                "source",
                "workload_type",
                "total_syscalls",
                "unique_syscalls",
                "failed_syscalls",
                "error_rate",
            ]
        ].head(10).to_string(index=False)
    )


if __name__ == "__main__":
    main()
