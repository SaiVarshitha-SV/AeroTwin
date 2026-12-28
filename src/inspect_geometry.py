
from pathlib import Path
import pandas as pd

# Location of the original geometry file
file_path = Path(
    "data/raw/LS94/0- geometry/coordinates_LS94.xlsx"
)

# Check whether the file exists
if not file_path.exists():
    print("Geometry file not found:", file_path)
    raise SystemExit(1)

# Read the Excel workbook
excel = pd.ExcelFile(file_path)

print("LS-94 GEOMETRY INSPECTION")
print("-------------------------")

# Display available sheets
print("\nAvailable sheets:")
print(excel.sheet_names)

# Inspect each sheet
for sheet in excel.sheet_names:

    df = pd.read_excel(file_path, sheet_name=sheet)

    print("\nSheet:", sheet)
    print("Shape:", df.shape)
    print("Columns:", df.columns.tolist())

    print("\nFirst 10 rows:")
    print(df.head(10).to_string(index=False))

    print("\nMissing values:")
    print(df.isnull().sum().to_string())

print("\nGeometry inspection completed.")
