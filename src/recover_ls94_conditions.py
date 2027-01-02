import zipfile
import pandas as pd
import io
from pathlib import Path

ZIP_FILE = "LS94_database_REV260302.zip"

records = []

with zipfile.ZipFile(ZIP_FILE) as z:
    files = [
        f for f in z.namelist()
        if f.startswith("2- heat transfer/")
        and f.lower().endswith(".txt")
    ]

    for file in files:
        content = z.read(file).decode(
            "utf-8", errors="replace"
        )

        lines = [line.strip() for line in content.splitlines()
                 if line.strip()]

        if len(lines) < 2:
            continue

        values = lines[1].split()

        if len(values) < 8:
            continue

        records.append({
            "test_id": Path(file).stem,
            "T01_K": float(values[1]),
            "P1_Pa": float(values[2]),
            "P01_Pa": float(values[3]),
            "Tu_percent": float(values[4]),
            "M2s": float(values[5]),
            "Re2s": float(values[6]),
            "Twall_initial_K": float(values[7])
        })

conditions = pd.DataFrame(records)

measurements = pd.read_csv(
    "data/processed/LS94_all_thermal_measurements.csv"
)

dataset = measurements.merge(
    conditions,
    on="test_id",
    how="left",
    indicator=True
)

print("Original heat-transfer files:", len(files))
print("Recovered test conditions:", len(conditions))
print("Total measurements:", len(dataset))
print("Matched:", (dataset["_merge"] == "both").sum())
print("Unmatched:", (dataset["_merge"] == "left_only").sum())

dataset.drop(columns="_merge").to_csv(
    "data/processed/LS94_pinn_training_data.csv",
    index=False
)

print("Recovered dataset saved successfully!")