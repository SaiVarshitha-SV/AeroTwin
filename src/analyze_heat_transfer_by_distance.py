
import pandas as pd
from pathlib import Path

# Input and output paths
INPUT_FILE = Path("data/processed/LS94_all_thermal_measurements.csv")
OUTPUT_FILE = Path("data/processed/LS94_heat_transfer_by_distance.csv")

# Load experimental measurements
data = pd.read_csv(INPUT_FILE)

required_columns = {
    "test_id",
    "side",
    "distance_mm",
    "heat_transfer_W_m2K"
}

if not required_columns.issubset(data.columns):
    raise ValueError("Required columns are missing from the dataset.")

# Divide blade distance into 10 mm ranges
data["distance_range"] = pd.cut(
    data["distance_mm"],
    bins=range(0, 101, 10),
    right=False
)

# Calculate statistics for each blade side and distance range
summary = (
    data.groupby(["side", "distance_range"], observed=True)
    .agg(
        measurement_count=("test_id", "size"),
        unique_test_count=("test_id", "nunique"),
        mean_heat_transfer=("heat_transfer_W_m2K", "mean"),
        median_heat_transfer=("heat_transfer_W_m2K", "median"),
        std_heat_transfer=("heat_transfer_W_m2K", "std")
    )
    .reset_index()
)

# Save results
summary["distance_range"] = summary["distance_range"].astype(str)
summary.to_csv(OUTPUT_FILE, index=False)

# Display results
print("LS-94 HEAT TRANSFER BY DISTANCE")
print("--------------------------------")
print(summary.round(2).to_string(index=False))

print("\nVALIDATION")
print("Total measurements:", len(data))
print("Unique experimental tests:", data["test_id"].nunique())
print("All 94 tests represented in every range:",
      (summary["unique_test_count"] == 94).all())

print("\nSaved:", OUTPUT_FILE)
