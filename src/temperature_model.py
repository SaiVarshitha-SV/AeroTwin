
import torch
import torch.nn as nn


class TemperaturePINN(nn.Module):
    def __init__(self):
        super(TemperaturePINN, self).__init__()

        self.network = nn.Sequential(
            nn.Linear(4, 64),
            nn.Tanh(),

            nn.Linear(64, 64),
            nn.Tanh(),

            nn.Linear(64, 64),
            nn.Tanh(),

            nn.Linear(64, 1)
        )

    def forward(self, inputs):
        temperature = self.network(inputs)
        return temperature


if __name__ == "__main__":
    model = TemperaturePINN()

    # Example input: x, y, z, t
    sample_input = torch.tensor(
        [[0.01, 0.02, 0.03, 0.5]],
        dtype=torch.float32
    )

    prediction = model(sample_input)

    print("Input coordinates:", sample_input)
    print("Predicted temperature:", prediction)
    print("Output shape:", prediction.shape)
