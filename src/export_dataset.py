
from scipy.io import loadmat
import pandas as pd
from pathlib import Path

# Find project folder
ROOT = Path(__file__).resolve().parents[1]

# Load original dataset
file_path = ROOT / "data" / "raw" / "cylinder_nektar_wake.mat"
data = loadmat(file_path)

# Extract variables
X = data["X_star"]
U = data["U_star"]
P = data["p_star"]
t = data["t"]

# Select the first time step
time_index = 0

# Create a readable table
df = pd.DataFrame({
    "x": X[:, 0],
    "y": X[:, 1],
    "u": U[:, 0, time_index],
    "v": U[:, 1, time_index],
    "p": P[:, time_index]
})

# Save CSV
output_folder = ROOT / "data" / "processed"
output_folder.mkdir(parents=True, exist_ok=True)

output_file = output_folder / "cylinder_wake_t0.csv"
df.to_csv(output_file, index=False)

print("CSV created successfully!")
print("Time:", t[time_index, 0])
print("Shape:", df.shape)
print("\nFirst 10 rows:")
print(df.head(10))
print("\nSaved at:", output_file)
