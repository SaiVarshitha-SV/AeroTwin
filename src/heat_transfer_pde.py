
import deepxde as dde


def heat_transfer_pde(x, temperature, rho, cp, k, Q):
    """
    3D transient heat conduction equation.

    Inputs:
        x: Coordinates (x, y, z, t)
        temperature: Predicted temperature T
        rho: Material density
        cp: Specific heat capacity
        k: Thermal conductivity
        Q: Volumetric heat generation

    Returns:
        PDE residual
    """

    # First derivative: temperature with respect to time
    dT_dt = dde.grad.jacobian(
        temperature, x, i=0, j=3
    )

    # Second derivatives with respect to spatial coordinates
    d2T_dx2 = dde.grad.hessian(
        temperature, x, component=0, i=0, j=0
    )

    d2T_dy2 = dde.grad.hessian(
        temperature, x, component=0, i=1, j=1
    )

    d2T_dz2 = dde.grad.hessian(
        temperature, x, component=0, i=2, j=2
    )

    # Three-dimensional Laplacian
    laplacian = d2T_dx2 + d2T_dy2 + d2T_dz2

    # Heat conduction PDE residual
    residual = rho * cp * dT_dt - k * laplacian - Q

    return residual
