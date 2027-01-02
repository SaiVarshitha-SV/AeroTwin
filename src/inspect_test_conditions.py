
import pandas as pd

# Load actual LS-94 experimental measurements
file_path = "data/processed/LS94_all_thermal_measurements.csv"
df = pd.read_csv(file_path)

# Summarize each experimental test
summary = df.groupby("test_id").agg(
    measurement_count=("distance_mm", "count"),
    distance_min_mm=("distance_mm", "min"),
    distance_max_mm=("distance_mm", "max"),
    wall_temp_min_K=("wall_temperature_K", "min"),
    wall_temp_max_K=("wall_temperature_K", "max"),
    mean_wall_temp_K=("wall_temperature_K", "mean"),
    heat_transfer_min=("heat_transfer_W_m2K", "min"),
    heat_transfer_max=("heat_transfer_W_m2K", "max"),
    mean_heat_transfer=("heat_transfer_W_m2K", "mean")
).reset_index()

print("LS-94 EXPERIMENTAL TEST SUMMARY")
print("--------------------------------")
print("Number of tests:", len(summary))
print("\nFirst 10 tests:")
print(summary.head(10).to_string(index=False))

print("\nOverall summary:")
print(summary.describe().to_string())

# Save summary
output_path = "data/processed/LS94_test_condition_summary.csv"
summary.to_csv(output_path, index=False)

print("\nSaved:", output_path)
