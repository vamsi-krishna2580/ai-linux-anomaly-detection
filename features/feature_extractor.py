from pathlib import Path
import pandas as pd


IMPORTANT_SYSCALLS = [
    "openat", "read", "write", "close", "execve",
    "clone", "fork", "vfork", "wait4",
    "mmap", "munmap", "brk",
    "socket", "connect", "accept", "bind", "listen",
    "sendto", "recvfrom",
    "unlink", "rename", "chmod", "chown",
    "kill", "ptrace",
]


def get_workload_type(name):
    if name.startswith("cpu_"):
        return "cpu"
    if name.startswith("file_"):
        return "file"
    if name.startswith("python_"):
        return "python"
    return "unknown"


def extract_features(input_path):
    df = pd.read_csv(input_path)

    total = len(df)
    counts = df["syscall"].value_counts()

    features = {
        "total_syscalls": total,
        "unique_syscalls": df["syscall"].nunique(),
        "failed_syscalls": int((df["success"] == 0).sum()),
        "error_rate": float((df["success"] == 0).mean()),
    }

    for syscall in IMPORTANT_SYSCALLS:
        count = int(counts.get(syscall, 0))

        features[f"{syscall}_count"] = count
        features[f"{syscall}_ratio"] = count / total if total else 0.0

    return features


def main():
    input_files = sorted(Path("data/processed").glob("*.csv"))

    rows = []

    for path in input_files:
        # Ignore previously generated feature files
        if path.name.endswith("_features.csv"):
            continue

        name = path.stem
        features = extract_features(path)

        features["source"] = name
        features["workload_type"] = get_workload_type(name)
        features["label"] = "normal"

        rows.append(features)

    if not rows:
        print("No syscall CSV files found")
        return

    result = pd.DataFrame(rows)

    first_columns = ["source", "workload_type", "label"]

    other_columns = [
        col for col in result.columns
        if col not in first_columns
    ]

    result = result[first_columns + other_columns]

    output = Path("data/processed/normal_features.csv")
    result.to_csv(output, index=False)

    print(f"Total samples: {len(result)}")
    print()
    print("===== WORKLOAD DISTRIBUTION =====")
    print(result["workload_type"].value_counts())
    print()
    print("===== FEATURE DATASET =====")
    print(result[[
        "source",
        "workload_type",
        "total_syscalls",
        "unique_syscalls",
        "failed_syscalls",
        "error_rate"
    ]].head(10).to_string(index=False))
    print()
    print(f"Saved to: {output}")


if __name__ == "__main__":
    main()
