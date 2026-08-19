import os
from pathlib import Path

print("Permission anomaly test started")

base = Path("temp_permission_test")
base.mkdir(exist_ok=True)

for i in range(10):
    path = base / f"file_{i}.txt"

    path.write_text("test data")
    os.chmod(path, 0o600)
    os.chmod(path, 0o644)

print("Permission anomaly test completed")
