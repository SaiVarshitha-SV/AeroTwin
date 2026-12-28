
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

print("BLADE COORDINATE COMPARISON")
print("---------------------------")

print("Staggered points:", len(staggered))
print("X-Y points:", len(xy_profile))

print("\nPoint numbering matches:",
      np.array_equal(
          staggered["point"].to_numpy(),
          xy_profile["point"].to_numpy()
      ))

print("\nFirst five corresponding points:")

comparison = pd.DataFrame({
    "point": staggered["point"],
    "staggered_x": staggered["x"],
    "staggered_y": staggered["y"],
    "xy_x": xy_profile["x"],
    "xy_y": xy_profile["y"]
})

print(comparison.head().to_string(index=False))

print("\nCoordinate comparison completed.")
