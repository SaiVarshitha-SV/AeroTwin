
from pathlib import Path
import pandas as pd
import numpy as np

file_path = Path(
    "data/raw/LS94/0- geometry/coordinates_LS94.xlsx"
)

def extract_coordinates(sheet):
    df = pd.read_excel(
        file_path,
        sheet_name=sheet,
        header=None
    )

    points = []

    for _, row in df.iterrows():
        x = pd.to_numeric(row[1], errors="coerce")
        y = pd.to_numeric(row[2], errors="coerce")

        if pd.notna(x) and pd.notna(y):
            points.append([x, y])

    return np.array(points, dtype=float)


A = extract_coordinates("COOLING SYSTEM COORDINATES STAG")
B = extract_coordinates("COOLING SYSTEM COORDINATES X-Y")

if len(A) != len(B):
    raise ValueError("Cooling coordinate counts do not match.")

# Centre both coordinate sets
A_center = A.mean(axis=0)
B_center = B.mean(axis=0)

A0 = A - A_center
B0 = B - B_center

# Estimate best rigid transformation
U, S, Vt = np.linalg.svd(A0.T @ B0)

correction = np.eye(2)
correction[-1, -1] = np.linalg.det(U @ Vt)

R = U @ correction @ Vt

translation = B_center - A_center @ R

predicted = A @ R + translation

errors = np.linalg.norm(predicted - B, axis=1)

print("INDEPENDENT COOLING TRANSFORMATION")
print("----------------------------------")

print("\nRotation matrix:")
print(R)

print("\nTranslation:")
print(translation)

print("\nMean alignment error:", errors.mean())
print("Maximum alignment error:", errors.max())

print("\nPoint-wise errors:")
for i, error in enumerate(errors):
    print(f"Point {i+1}: {error:.10f}")

print("\nAnalysis completed.")
