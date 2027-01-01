
import numpy as np
import deepxde as dde

from heat_transfer_pde import heat_transfer_pde

# Use PyTorch backend
print("DeepXDE backend:", dde.backend.backend_name)

# Test temperature function:
# T(x,y,z,t) = x² + y² + z² + t
def test_temperature(x):
    return x[:, 0:1]**2 + x[:, 1:2]**2 + x[:, 2:3]**2 + x[:, 3:4]

# One test coordinate: x=1, y=2, z=3, t=0.5
coordinates = dde.backend.as_tensor(
    np.array([[1.0, 2.0, 3.0, 0.5]], dtype=np.float32)
)

coordinates.requires_grad_(True)

temperature = test_temperature(coordinates)

# Calculate PDE residual
residual = heat_transfer_pde(
    coordinates,
    temperature,
    rho=1.0,
    cp=1.0,
    k=1.0,
    Q=0.0
)

print("Input coordinates:", coordinates.detach().numpy())
print("Temperature:", temperature.detach().numpy())
print("PDE residual:", residual.detach().numpy())

# Expected:
# dT/dt = 1
# d²T/dx² = 2
# d²T/dy² = 2
# d²T/dz² = 2
# Residual = 1 - (2+2+2) = -5

assert np.allclose(residual.detach().numpy(), [[-5.0]])

print("Automatic differentiation test PASSED!")
