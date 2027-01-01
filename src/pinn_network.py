
import deepxde as dde
import torch


def build_temperature_network():
    """
    Build a neural network for 3D transient heat transfer.

    Inputs: x, y, z, t
    Output: Temperature T
    """

    network = dde.nn.FNN(
        [4, 64, 64, 64, 1],
        activation="tanh",
        kernel_initializer="Glorot normal"
    )

    return network


if __name__ == "__main__":

    network = build_temperature_network()

    # Convert input coordinates into a PyTorch tensor
    test_input = torch.tensor(
        [[0.01, 0.02, 0.03, 0.5]],
        dtype=torch.float32
    )

    prediction = network(test_input)

    print("Input shape:", test_input.shape)
    print("Output shape:", prediction.shape)
    print("Predicted temperature:", prediction.detach().numpy())

    assert prediction.shape == (1, 1)

    print("PINN network test PASSED!")
