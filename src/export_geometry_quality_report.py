
import pandas as pd
from pathlib import Path

output_dir = Path("data/processed")
output_dir.mkdir(parents=True, exist_ok=True)

data = [
    {
        "component": "Blade profile",
        "check": "Point count",
        "result": "403",
        "status": "Passed"
    },
    {
        "component": "Blade profile",
        "check": "Point numbering",
        "result": "403 matching points",
        "status": "Passed"
    },
    {
        "component": "Blade profile",
        "check": "Rigid transformation",
        "result": "Rotation -55 degrees and translation",
        "status": "Passed"
    },
    {
        "component": "Blade profile",
        "check": "Maximum alignment error",
        "result": "2.1774e-14",
        "status": "Passed"
    },
    {
        "component": "Cooling system",
        "check": "Reference point count",
        "result": "6",
        "status": "Passed"
    },
    {
        "component": "Cooling system",
        "check": "First five point alignment",
        "result": "Approximately zero error",
        "status": "Passed"
    },
    {
        "component": "Cooling system",
        "check": "Pressure feeding chamber alignment",
        "result": "0.6302418787",
        "status": "Needs investigation"
    }
]

df = pd.DataFrame(data)

output_file = output_dir / "LS94_geometry_quality_report.csv"

df.to_csv(output_file, index=False)

print("GEOMETRY QUALITY REPORT")
print("-----------------------")
print(df.to_string(index=False))
print("\nSaved:", output_file)
