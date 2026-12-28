
from pathlib import Path
import pandas as pd
import math

data_path = Path("data/processed/LS94_all_thermal_measurements.csv")
raw_dir = Path("data/raw/LS94/2- heat transfer")
output_dir = Path("data/processed")

df = pd.read_csv(data_path)

# Check negative heat-transfer values
negative = df[df["heat_transfer_W_m2K"] < 0].copy()
negative.to_csv(
    output_dir / "LS94_negative_measurements.csv",
    index=False
)

# Check non-finite values in test-condition rows
issues = []

for file_path in sorted(raw_dir.glob("*.txt")):
    lines = file_path.read_text(encoding="utf-8").splitlines()

    if len(lines) < 2:
        continue

    values = lines[1].split()

    for position, value in enumerate(values):
        try:
            number = float(value)
            if not math.isfinite(number):
                issues.append({
                    "test_id": file_path.stem,
                    "position": position,
                    "value": value
                })
        except ValueError:
            continue

issues_df = pd.DataFrame(
    issues,
    columns=["test_id", "position", "value"]
)

issues_df.to_csv(
    output_dir / "LS94_test_condition_issues.csv",
    index=False
)

print("Quality report completed.")
print("Negative measurements:", len(negative))
print("Non-finite test-condition entries:", len(issues_df))
print("Created:")
print(" - LS94_negative_measurements.csv")
print(" - LS94_test_condition_issues.csv")
