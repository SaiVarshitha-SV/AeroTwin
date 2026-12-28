
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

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

# Calculate rigid transformation
A_center = A.mean(axis=0)
B_center = B.mean(axis=0)

U, S, Vt = np.linalg.svd(
    (A - A_center).T @ (B - B_center)
)

correction = np.eye(2)
correction[-1, -1] = np.linalg.det(U @ Vt)

R = U @ correction @ Vt
translation = B_center - A_center @ R

transformed = A @ R + translation

errors = np.linalg.norm(transformed - B, axis=1)

# Plot comparison
plt.figure(figsize=(10, 7))

plt.plot(
    B[:, 0], B[:, 1],
    label="Original X-Y profile",
    linewidth=2
)

plt.plot(
    transformed[:, 0], transformed[:, 1],
    "--",
    label="Transformed staggered profile"
)

plt.scatter(
    B[:, 0], B[:, 1],
    s=8,
    label="Corresponding points"
)

plt.xlabel("X")
plt.ylabel("Y")
plt.title("LS-94 Blade Geometry Alignment")
plt.axis("equal")
plt.grid(True)
plt.legend()

output = Path("visualizations")
output.mkdir(exist_ok=True)

plt.savefig(
    output / "blade_geometry_alignment.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("ALIGNMENT VALIDATION")
print("--------------------")
print("Number of points:", len(B))
print("Mean alignment error:", errors.mean())
print("Maximum alignment error:", errors.max())
print("Saved: visualizations/blade_geometry_alignment.png")
