
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

file_path = Path(
    "data/raw/LS94/0- geometry/coordinates_LS94.xlsx"
)

output_dir = Path("visualizations")
output_dir.mkdir(parents=True, exist_ok=True)

sheets = [
    "PROFILE COORDINATES STAGGERED",
    "PROFILE COORDINATES X-Y"
]

for sheet in sheets:

    # Skip the title and column-heading rows
    df = pd.read_excel(
        file_path,
        sheet_name=sheet,
        header=None,
        skiprows=2,
        usecols=[0, 1, 2, 3]
    )

    df.columns = ["point", "x", "y", "z"]

    # Convert coordinate columns into numeric values
    for column in ["point", "x", "y", "z"]:
        df[column] = pd.to_numeric(
            df[column], errors="coerce"
        )

    # Keep rows with valid X and Y coordinates
    coordinates = df.dropna(subset=["x", "y"]).copy()

    print("\nSheet:", sheet)
    print("Valid coordinate points:", len(coordinates))
    print("X range:", coordinates["x"].min(),
          "to", coordinates["x"].max())
    print("Y range:", coordinates["y"].min(),
          "to", coordinates["y"].max())
    print("Unique Z values:", coordinates["z"].nunique())

    # Plot the blade profile
    plt.figure(figsize=(9, 6))

    plt.plot(
        coordinates["x"],
        coordinates["y"],
        marker=".",
        markersize=3,
        linewidth=1
    )

    plt.xlabel("X coordinate")
    plt.ylabel("Y coordinate")
    plt.title(sheet)
    plt.axis("equal")
    plt.grid(True)

    output_name = (
        sheet.lower().replace(" ", "_") + ".png"
    )

    output_path = output_dir / output_name

    plt.savefig(output_path, dpi=200, bbox_inches="tight")
    plt.show()
    plt.close()

    print("Saved:", output_path)

print("\nBlade geometry plotting completed.")
