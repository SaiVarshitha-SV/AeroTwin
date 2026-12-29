
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


# Project paths
ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "data" / "processed" / "LS94_all_thermal_measurements.csv"
OUTPUT_DIR = ROOT / "data" / "processed"
VISUAL_DIR = ROOT / "visualizations"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
VISUAL_DIR.mkdir(parents=True, exist_ok=True)


# Load experimental measurements
df = pd.read_csv(DATA_FILE)

required_columns = [
    "test_id",
    "side",
    "distance_mm",
    "wall_temperature_K",
    "heat_transfer_W_m2K",
]

if not all(column in df.columns for column in required_columns):
    raise ValueError("Required dataset columns are missing.")

print("LS-94 THERMAL DISTRIBUTION ANALYSIS")
print("----------------------------------")
print("Total measurements:", len(df))


# 1. Statistical summary by blade side
summary = (
    df.groupby("side")
    .agg(
        measurement_count=("test_id", "size"),
        test_count=("test_id", "nunique"),
        mean_wall_temperature_K=("wall_temperature_K", "mean"),
        median_wall_temperature_K=("wall_temperature_K", "median"),
        mean_heat_transfer=("heat_transfer_W_m2K", "mean"),
        median_heat_transfer=("heat_transfer_W_m2K", "median"),
        min_heat_transfer=("heat_transfer_W_m2K", "min"),
        max_heat_transfer=("heat_transfer_W_m2K", "max"),
    )
    .round(3)
)

summary.to_csv(
    OUTPUT_DIR / "LS94_side_thermal_summary.csv"
)

print("\nSTATISTICAL SUMMARY")
print(summary.to_string())


# 2. Heat-transfer coefficient distribution
fig, ax = plt.subplots(figsize=(8, 5))

df.boxplot(
    column="heat_transfer_W_m2K",
    by="side",
    ax=ax,
)

ax.set_title("Heat Transfer Coefficient by Blade Side")
fig.suptitle("")
ax.set_xlabel("Blade Side")
ax.set_ylabel("Heat Transfer Coefficient (W/m²K)")
ax.grid(True, alpha=0.3)

fig.tight_layout()
fig.savefig(
    VISUAL_DIR / "heat_transfer_by_side.png",
    dpi=300,
)
plt.close(fig)


# 3. Wall temperature distribution
fig, ax = plt.subplots(figsize=(8, 5))

df.boxplot(
    column="wall_temperature_K",
    by="side",
    ax=ax,
)

ax.set_title("Wall Temperature by Blade Side")
fig.suptitle("")
ax.set_xlabel("Blade Side")
ax.set_ylabel("Wall Temperature (K)")
ax.grid(True, alpha=0.3)

fig.tight_layout()
fig.savefig(
    VISUAL_DIR / "wall_temperature_by_side.png",
    dpi=300,
)
plt.close(fig)


# 4. Heat-transfer coefficient versus surface distance
fig, ax = plt.subplots(figsize=(9, 5))

for side, group in df.groupby("side"):
    ax.scatter(
        group["distance_mm"],
        group["heat_transfer_W_m2K"],
        label=side,
        alpha=0.4,
        s=12,
    )

ax.set_title("Heat Transfer Along Blade Surface")
ax.set_xlabel("Surface Distance (mm)")
ax.set_ylabel("Heat Transfer Coefficient (W/m²K)")
ax.legend(title="Blade Side")
ax.grid(True, alpha=0.3)

fig.tight_layout()
fig.savefig(
    VISUAL_DIR / "heat_transfer_vs_distance.png",
    dpi=300,
)
plt.close(fig)


print("\nGENERATED OUTPUTS")
print("LS94_side_thermal_summary.csv")
print("heat_transfer_by_side.png")
print("wall_temperature_by_side.png")
print("heat_transfer_vs_distance.png")

print("\nThermal distribution analysis completed.")
