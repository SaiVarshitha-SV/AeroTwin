\# Heat Transfer Governing Equation for AeroTwin



\## 1. Objective



The objective is to establish the governing physics equation for heat transfer in a turbine blade. This equation will form the physical foundation for the Physics-Informed Neural Network (PINN).



\## 2. Three-Dimensional Transient Heat Conduction Equation



The general governing equation for heat conduction in a solid is:



\\\[

\\rho c\_p \\frac{\\partial T}{\\partial t}

=

\\nabla \\cdot (k \\nabla T) + Q

\\]



For constant thermal conductivity:



\\\[

\\rho c\_p \\frac{\\partial T}{\\partial t}

=

k\\left(

\\frac{\\partial^2 T}{\\partial x^2}

\+

\\frac{\\partial^2 T}{\\partial y^2}

\+

\\frac{\\partial^2 T}{\\partial z^2}

\\right)+Q

\\]



\## 3. Parameters



\- T: Temperature (K)

\- t: Time (s)

\- x, y, z: Spatial coordinates (m)

\- ρ: Material density (kg/m³)

\- cp: Specific heat capacity (J/kg·K)

\- k: Thermal conductivity (W/m·K)

\- Q: Volumetric heat generation (W/m³)



\## 4. Assumptions



1\. The turbine blade is treated as a solid conducting domain.

2\. Material properties are assumed constant for the basic formulation.

3\. Heat transfer occurs through conduction inside the solid.

4\. Internal heat generation is represented by Q.

5\. Transient temperature variation is considered.



These assumptions will be reviewed and refined before PINN training.



\## 5. Connection to the PINN



The neural network will take spatial and temporal coordinates as inputs:



(x, y, z, t)



It will predict temperature:



T(x, y, z, t)



Automatic differentiation will calculate the required derivatives. The governing equation will then be used to construct the physics loss.



\## 6. Dataset Limitation



The LS-94 experimental dataset provides blade surface heat-transfer measurements and wall-temperature measurements. It does not directly provide a complete three-dimensional transient temperature field inside the blade.



Therefore, additional material properties, boundary conditions, and justified modelling assumptions are needed before training and validating a transient 3D temperature PINN.



\## 7. Status



\- \[x] Governing equation defined.

\- \[x] Model inputs and output identified.

\- \[x] Initial assumptions documented.

\- \[ ] Boundary conditions established.

\- \[ ] PyTorch implementation completed.

\- \[ ] PINN implementation completed.

\## 8. Two-Dimensional Transient Heat Conduction Equation



For a two-dimensional heat-transfer model, temperature variation along the Z direction is neglected.



The governing equation is:



\\\[

\\rho c\_p \\frac{\\partial T}{\\partial t}

=

k\\left(

\\frac{\\partial^2 T}{\\partial x^2}

\+

\\frac{\\partial^2 T}{\\partial y^2}

\\right)+Q

\\]



\### Assumptions



1\. Temperature varies along X and Y directions.

2\. Temperature variation along Z is neglected.

3\. Material properties are assumed constant.

4\. Transient heat conduction is considered.



\### Difference Between 2D and 3D Models



\- 2D model: Uses spatial coordinates X and Y.

\- 3D model: Uses spatial coordinates X, Y and Z.

\- Both models consider time-dependent temperature variation.



The 2D formulation is a simplified modelling option and does not replace the full 3D formulation.

