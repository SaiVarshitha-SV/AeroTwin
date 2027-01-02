
import numpy as np
import pandas as pd
import torch
from torch import nn

torch.manual_seed(42)
np.random.seed(42)

df = pd.read_csv(
    "data/processed/LS94_pinn_training_data.csv"
)

# Encode blade side
df["side_code"] = df["side"].map({
    "suction": 0,
    "pressure": 1
})

features = [
    "distance_mm",
    "side_code",
    "T01_K",
    "P01_Pa",
    "Tu_percent",
    "M2s",
    "Re2s",
    "Twall_initial_K"
]

target = "heat_transfer_W_m2K"

df = df.dropna(subset=features + [target]).copy()

# Split by experiment, not individual measurement
test_ids = df["test_id"].unique().to_numpy()
rng = np.random.default_rng(42)
rng.shuffle(test_ids)

split = int(0.8 * len(test_ids))
train_ids = test_ids[:split]
test_ids = test_ids[split:]

train = df[df["test_id"].isin(train_ids)]
test = df[df["test_id"].isin(test_ids)]

X_train = train[features].to_numpy(dtype=np.float32)
X_test = test[features].to_numpy(dtype=np.float32)

y_train = train[[target]].to_numpy(dtype=np.float32)
y_test = test[[target]].to_numpy(dtype=np.float32)

# Normalize using training data only
x_mean = X_train.mean(axis=0)
x_std = X_train.std(axis=0)
x_std[x_std == 0] = 1

y_mean = y_train.mean()
y_std = y_train.std()

X_train = (X_train - x_mean) / x_std
X_test = (X_test - x_mean) / x_std
y_train = (y_train - y_mean) / y_std

X_train = torch.tensor(X_train)
X_test = torch.tensor(X_test)
y_train = torch.tensor(y_train)

model = nn.Sequential(
    nn.Linear(len(features), 64),
    nn.Tanh(),
    nn.Linear(64, 64),
    nn.Tanh(),
    nn.Linear(64, 1)
)

optimizer = torch.optim.Adam(model.parameters(), lr=0.001)
loss_fn = nn.MSELoss()

for epoch in range(501):
    model.train()
    optimizer.zero_grad()

    predictions = model(X_train)
    loss = loss_fn(predictions, y_train)

    loss.backward()
    optimizer.step()

    if epoch % 100 == 0:
        print(f"Epoch {epoch}: Loss = {loss.item():.6f}")

model.eval()
with torch.no_grad():
    predictions = model(X_test).numpy()
    predictions = predictions * y_std + y_mean

actual = y_test.flatten()
predicted = predictions.flatten()

mae = np.mean(np.abs(actual - predicted))
rmse = np.sqrt(np.mean((actual - predicted) ** 2))

print("\n===== EXPERIMENTAL TEST RESULTS =====")
print("Training experiments:", len(train_ids))
print("Testing experiments:", len(test_ids))
print("Training measurements:", len(train))
print("Testing measurements:", len(test))
print(f"MAE: {mae:.4f} W/m2K")
print(f"RMSE: {rmse:.4f} W/m2K")

torch.save(model.state_dict(),
           "data/processed/heat_transfer_model.pth")

print("Model saved successfully!")
