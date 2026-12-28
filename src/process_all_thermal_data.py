
from pathlib import Path
import pandas as pd

input_dir = Path("data/raw/LS94/2- heat transfer")
output_dir = Path("data/processed")

output_dir.mkdir(parents=True, exist_ok=True)

all_measurements = []
file_summary = []

for file_path in sorted(input_dir.glob("*.txt")):

    file_measurements = []

    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:

            values = line.split()

            try:
                numbers = [float(value) for value in values]
            except ValueError:
                continue

            if len(numbers) == 6:

                file_measurements.append({
                    "test_id": file_path.stem,
                    "side": "suction",
                    "distance_mm": numbers[0],
                    "wall_temperature_K": numbers[1],
                    "heat_transfer_W_m2K": numbers[2]
                })

                file_measurements.append({
                    "test_id": file_path.stem,
                    "side": "pressure",
                    "distance_mm": numbers[3],
                    "wall_temperature_K": numbers[4],
                    "heat_transfer_W_m2K": numbers[5]
                })

            elif len(numbers) == 3:

                file_measurements.append({
                    "test_id": file_path.stem,
                    "side": "suction",
                    "distance_mm": numbers[0],
                    "wall_temperature_K": numbers[1],
                    "heat_transfer_W_m2K": numbers[2]
                })

    if file_measurements:
        all_measurements.extend(file_measurements)

        file_summary.append({
            "test_id": file_path.stem,
            "measurement_count": len(file_measurements)
        })

df = pd.DataFrame(all_measurements)
summary = pd.DataFrame(file_summary)

output_file = output_dir / "LS94_all_thermal_measurements.csv"
summary_file = output_dir / "LS94_file_summary.csv"

df.to_csv(output_file, index=False)
summary.to_csv(summary_file, index=False)

print("\nLS-94 Thermal Dataset Processing")
print("--------------------------------")
print("Files processed:", len(summary))
print("Total measurements:", len(df))

print("\nMeasurements by side:")
print(df["side"].value_counts())

print("\nMissing values:")
print(df.isnull().sum())

print("\nFiles without extracted measurements:")
all_files = set(p.stem for p in input_dir.glob("*.txt"))
processed_files = set(summary["test_id"])
print(sorted(all_files - processed_files))

print("\nSaved files:")
print(output_file)
print(summary_file)
