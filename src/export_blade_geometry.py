
import json
from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parent.parent

EXCEL_FILE = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "LS94"
    / "0- geometry"
    / "coordinates_LS94.xlsx"
)

OUTPUT_FILE = (
    PROJECT_ROOT
    / "frontend"
    / "public"
    / "data"
    / "ls94_blade_profile.json"
)


def main():
    if not EXCEL_FILE.exists():
        raise FileNotFoundError(f"Geometry workbook not found: {EXCEL_FILE}")

    df = pd.read_excel(
        EXCEL_FILE,
        sheet_name="PROFILE COORDINATES X-Y",
        header=1
    )

    required_columns = ["#", "X", "Y", "Z"]

    if not all(column in df.columns for column in required_columns):
        raise ValueError("Required coordinate columns are missing.")

    df = df[required_columns].dropna()

    if len(df) != 403:
        raise ValueError(f"Expected 403 points, found {len(df)}.")

    points = []

    for _, row in df.iterrows():
        points.append({
            "point": int(row["#"]),
            "x": float(row["X"]),
            "y": float(row["Y"]),
            "z": float(row["Z"])
        })

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(
            {
                "source": "LS-94 coordinates_LS94.xlsx",
                "sheet": "PROFILE COORDINATES X-Y",
                "geometry_type": "2D blade profile",
                "point_count": len(points),
                "points": points
            },
            file,
            indent=2
        )

    print("BLADE GEOMETRY EXPORT")
    print("---------------------")
    print("Points exported:", len(points))
    print("Output:", OUTPUT_FILE)
    print("Missing coordinates:", 0)


if __name__ == "__main__":
    main()
