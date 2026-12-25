# Introduction to Physics-Informed Neural Networks

## What Is a PINN?

A Physics-Informed Neural Network (PINN) is a neural-network approach that incorporates known physical laws into learning. In addition to fitting observations, a PINN is trained to reduce residuals of governing equations and to satisfy applicable initial and boundary conditions.

For a field represented by a neural network, automatic differentiation can estimate the derivatives required by a differential equation. A typical objective combines several terms, such as:

- **Equation residual loss:** penalizes violations of the governing differential equations at selected points in the domain.
- **Boundary and initial-condition loss:** penalizes violations of specified conditions at the boundaries or initial time.
- **Data loss:** penalizes disagreement with available measurements or reference solutions.

The terms and their relative weighting depend on the problem formulation. A PINN does not automatically guarantee an accurate or physically valid solution; its behavior depends on the equations, constraints, sampling, optimization, and validation.

## Application to Aerodynamic Flow

Aerodynamic flow can be described using conservation equations for mass, momentum, and, where relevant, energy. For an incompressible Newtonian fluid, one common formulation uses the incompressible Navier–Stokes equations together with continuity, subject to a defined geometry and boundary conditions. Compressible or turbulent flows require different or additional modeling choices.

A PINN for an aerodynamic problem can represent flow quantities such as velocity and pressure as functions of spatial coordinates (and time for an unsteady problem). Its equation-residual objective can then encode the selected conservation laws, while boundary terms represent conditions such as inlet flow, wall behavior, and outlet constraints. Reference measurements or numerical simulations may also be included as data constraints when appropriate.

Potential research interests include reconstructing flow fields from sparse observations and exploring solutions in settings where reference computations are costly. These are motivations for investigation, not guaranteed advantages: PINNs can be difficult to optimize, sensitive to loss balancing and sampling, and less effective than conventional numerical methods for some problems.

## Considerations for This Project

Before implementing a model, the project must specify the flow regime, domain geometry, governing equations, physical parameters, boundary and initial conditions, and any simplifying assumptions. It must also identify a suitable reference for validation and define evaluation measures in advance. This project has not yet selected those details or downloaded data.

## Further Reading

The following foundational reference introduces PINNs:

Raissi, M., Perdikaris, P., and Karniadakis, G. E. “Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations.” *Journal of Computational Physics*, 378, 686–707, 2019. https://doi.org/10.1016/j.jcp.2018.10.045
