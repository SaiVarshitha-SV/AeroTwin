import zipfile
import io
import pandas as pd

ZIP_FILE = "LS94_database_REV260302.zip"

# Load actual heat-transfer measurements
measurements = pd.read_csv(
    "data/processed/LS94_all_thermal_measurements.csv"
)

# Load experimental conditions from original database
with zipfile.ZipFile(ZIP_FILE) as z:
    excel = pd.ExcelFile(
        io.BytesIO(z.read("tests_list.xls")),
        engine="xlrd"
    )

    metadata = []

    for sheet in ["Thermal_no_inj", "Thermal_SS", "Thermal_PS"]:
        df = pd.read_excel(excel, sheet_name=sheet)
        df = df.rename(columns={"Test": "test_id"})
        df["test_id"] = df["test_id"].astype(str).str.strip()
        metadata.append(df)

conditions = pd.concat(metadata, ignore_index=True)
conditions = conditions.drop_duplicates(subset="test_id")

measurements["test_id"] = (
    measurements["test_id"].astype(str).str.strip()
)

# Combine measurements with experimental conditions
dataset = measurements.merge(
    conditions,
    on="test_id",
    how="left",
    indicator=True
)

print("Total measurements:", len(dataset))
print("Matched measurements:", (dataset["_merge"] == "both").sum())
print("Unmatched measurements:", (dataset["_merge"] == "left_only").sum())

dataset.drop(columns="_merge").to_csv(
    "data/processed/LS94_pinn_training_data.csv",
    index=False
)

print("Training dataset saved successfully!")
print(dataset.head())