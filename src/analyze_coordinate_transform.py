
from pathlib import Path
import pandas as pd
import numpy as np

file_path = Path(
    "data/raw/LS94/0- geometry/coordinates_LS94.xlsx"
)

def load_profile(sheet):
    df = pd.read_excel(
        file_path,
        sheet_name=sheet,
        header=None,
        skiprows=2,
        usecols=[0, 1, 2, 3]
    )

    df.columns = ["point", "x", "y", "z"]

    for col in ["point", "x", "y", "z"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    return df.dropna(subset=["x", "y"]).reset_index(drop=True)


staggered = load_profile("PROFILE COORDINATES STAGGERED")
xy_profile = load_profile("PROFILE COORDINATES X-Y")

A = staggered[["x", "y"]].to_numpy()
B = xy_profile[["x", "y"]].to_numpy()

print("COORDINATE TRANSFORMATION ANALYSIS")
print("----------------------------------")

# Check whether distances between corresponding points match
distance_A = np.linalg.norm(np.diff(A, axis=0), axis=1)
distance_B = np.linalg.norm(np.diff(B, axis=0), axis=1)

print("Mean segment length - staggered:", distance_A.mean())
print("Mean segment length - X-Y:", distance_B.mean())

# Estimate the best rigid transformation:
# B = A @ R + translation
A_center = A.mean(axis=0)
B_center = B.mean(axis=0)

A0 = A - A_center
B0 = B - B_center

U, singular_values, Vt = np.linalg.svd(A0.T @ B0)

correction = np.eye(2)
correction[-1, -1] = np.linalg.det(U @ Vt)

R = U @ correction @ Vt
translation = B_center - A_center @ R

predicted = A @ R + translation
errors = np.linalg.norm(predicted - B, axis=1)

print("\nEstimated rotation matrix:")
print(R)

print("\nEstimated translation:")
print(translation)

print("\nRigid transformation error:")
print("Mean error:", errors.mean())
print("Maximum error:", errors.max())

print("\nCoordinate transformation analysis completed.")
