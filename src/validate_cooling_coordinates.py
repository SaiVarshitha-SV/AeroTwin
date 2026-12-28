
from pathlib import Path
import pandas as pd
import numpy as np

file_path = Path(
    "data/raw/LS94/0- geometry/coordinates_LS94.xlsx"
)

staggered = pd.read_excel(
    file_path,
    sheet_name="COOLING SYSTEM COORDINATES STAG",
    header=None
)

xy = pd.read_excel(
    file_path,
    sheet_name="COOLING SYSTEM COORDINATES X-Y",
    header=None
)

# Extract six cooling-system coordinate pairs
def extract_coordinates(df):
    points = []

    for _, row in df.iterrows():
        x = pd.to_numeric(row[1], errors="coerce")
        y = pd.to_numeric(row[2], errors="coerce")

        if pd.notna(x) and pd.notna(y):
            points.append([x, y])

    return np.array(points, dtype=float)


A = extract_coordinates(staggered)
B = extract_coordinates(xy)

print("COOLING SYSTEM COORDINATE VALIDATION")
print("------------------------------------")
print("Staggered points:", len(A))
print("X-Y points:", len(B))

if len(A) != len(B):
    raise ValueError("Coordinate counts do not match.")

# Transformation identified from blade profile
angle = np.deg2rad(-55)

R = np.array([
    [np.cos(angle), -np.sin(angle)],
    [np.sin(angle),  np.cos(angle)]
])

translation = np.array([3.9934789683553933, 0.630241878708079])

transformed = A @ R.T + translation

errors = np.linalg.norm(transformed - B, axis=1)

print("\nCoordinate comparison:")
for i in range(len(A)):
    print(
        f"Point {i+1}: "
        f"Error = {errors[i]:.10f}"
    )

print("\nMean error:", errors.mean())
print("Maximum error:", errors.max())

print("\nCooling coordinate validation completed.")
