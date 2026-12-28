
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

# Calculate independent best-fit rigid transformation
A_center = A.mean(axis=0)
B_center = B.mean(axis=0)

U, S, Vt = np.linalg.svd(
    (A - A_center).T @ (B - B_center)
)

correction = np.eye(2)
correction[-1, -1] = np.linalg.det(U @ Vt)

R = U @ correction @ Vt
translation = B_center - A_center @ R

predicted = A @ R + translation
differences = predicted - B
errors = np.linalg.norm(differences, axis=1)

labels = [
    "Suction 1st row",
    "Suction 2nd row",
    "Suction feeding chamber",
    "Pressure 1st row",
    "Pressure 2nd row",
    "Pressure feeding chamber"
]

print("COOLING POINT ERROR INVESTIGATION")
print("---------------------------------")

for i, label in enumerate(labels):
    print(f"\n{label}")
    print("Original X-Y:", B[i])
    print("Transformed:", predicted[i])
    print("X difference:", differences[i, 0])
    print("Y difference:", differences[i, 1])
    print("Total error:", errors[i])

print("\nLargest error point:", labels[np.argmax(errors)])
print("Maximum error:", errors.max())

print("\nInvestigation completed.")
