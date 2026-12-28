
import numpy as np
import pandas as pd

file_path = "data/raw/LS94/0- geometry/coordinates_LS94.xlsx"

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

# Fit using first five points only
A_fit = A[:5]
B_fit = B[:5]

A_center = A_fit.mean(axis=0)
B_center = B_fit.mean(axis=0)

U, S, Vt = np.linalg.svd(
    (A_fit - A_center).T @ (B_fit - B_center)
)

correction = np.eye(2)
correction[-1, -1] = np.linalg.det(U @ Vt)

R = U @ correction @ Vt
translation = B_center - A_center @ R

# Predict all six points
predicted = A @ R + translation
errors = np.linalg.norm(predicted - B, axis=1)

labels = [
    "Suction 1st row",
    "Suction 2nd row",
    "Suction feeding chamber",
    "Pressure 1st row",
    "Pressure 2nd row",
    "Pressure feeding chamber"
]

print("TRANSFORMATION USING FIRST FIVE POINTS")
print("--------------------------------------")

print("\nRotation matrix:")
print(R)

print("\nTranslation:")
print(translation)

print("\nPoint-wise errors:")
for label, error in zip(labels, errors):
    print(f"{label}: {error:.10f}")

print("\nMean error - first five:", errors[:5].mean())
print("Error - sixth point:", errors[5])

print("\nValidation completed.")
