
from pathlib import Path
import pandas as pd

file_path = Path(
    "data/raw/LS94/2- heat transfer/TF010213.001.txt"
)

measurements = []

with open(file_path, "r", encoding="utf-8") as file:
    for line in file:
        values = line.split()

        try:
            numbers = [float(value) for value in values]
        except ValueError:
            continue

        if len(numbers) == 6:
            measurements.append({
                "side": "suction",
                "distance_mm": numbers[0],
                "wall_temperature_K": numbers[1],
                "heat_transfer_W_m2K": numbers[2]
            })

            measurements.append({
                "side": "pressure",
                "distance_mm": numbers[3],
                "wall_temperature_K": numbers[4],
                "heat_transfer_W_m2K": numbers[5]
            })

        elif len(numbers) == 3:
            measurements.append({
                "side": "suction",
                "distance_mm": numbers[0],
                "wall_temperature_K": numbers[1],
                "heat_transfer_W_m2K": numbers[2]
            })

df = pd.DataFrame(measurements)

print("\nThermal Dataset Inspection")
print("--------------------------")

print("Total measurements:", len(df))
print("\nMeasurements by blade side:")
print(df["side"].value_counts())

print("\nFirst 5 measurements:")
print(df.head())

print("\nMissing values:")
print(df.isnull().sum())

print("\nStatistical summary:")
print(df.describe())

# Export processed measurements
output_dir = Path("data/processed")
output_dir.mkdir(parents=True, exist_ok=True)

output_file = output_dir / "TF010213_thermal_measurements.csv"

df.to_csv(output_file, index=False)

print("\nProcessed dataset saved to:", output_file)
