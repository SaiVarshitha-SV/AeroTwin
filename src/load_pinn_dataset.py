import pandas as pd
from pathlib import Path


def load_pinn_dataset():
    file_path = Path("data/processed/LS94_all_thermal_measurements.csv")

    if not file_path.exists():
        raise FileNotFoundError(f"Dataset not found: {file_path}")

    df = pd.read_csv(file_path)

    required_columns = [
        "test_id",
        "side",
        "distance_mm",
        "wall_temperature_K",
        "heat_transfer_W_m2K"
    ]

    missing = [col for col in required_columns if col not in df.columns]

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    if df[required_columns].isnull().any().any():
        raise ValueError("Dataset contains missing required values.")

    print("PINN DATASET LOADED")
    print("-------------------")
    print("Measurements:", len(df))
    print("Experiments:", df["test_id"].nunique())
    print("Blade sides:", df["side"].unique())
    print("Temperature range (K):",
          df["wall_temperature_K"].min(),
          "to",
          df["wall_temperature_K"].max())

    return df


if __name__ == "__main__":
    dataset = load_pinn_dataset()
    print("\nFirst five measurements:")
    print(dataset.head().to_string(index=False))