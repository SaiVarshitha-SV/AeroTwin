
from pathlib import Path
import pandas as pd
import numpy as np

file_path = Path(
    "data/raw/LS94/0- geometry/coordinates_LS94.xlsx"
)

sheets = [
    "PROFILE COORDINATES STAGGERED",
    "PROFILE COORDINATES X-Y"
]

for sheet in sheets:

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

    df = df.dropna(subset=["x", "y"]).reset_index(drop=True)

    xy = df[["x", "y"]].to_numpy()

    print("\nSHEET:", sheet)
    print("------------------------------")

    print("Total points:", len(df))
    print("Unique XY points:", len(np.unique(xy, axis=0)))

    print("\nFirst coordinate:")
    print(df.iloc[0].to_dict())

    print("\nLast coordinate:")
    print(df.iloc[-1].to_dict())

    distance = np.linalg.norm(xy[0] - xy[-1])

    print("\nDistance between first and last point:", distance)

    print("\nCoordinate validation completed.")
