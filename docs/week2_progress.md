\# AeroTwin – Week 2 Progress



\## Project

Physics-Informed Neural Networks for Turbine Heat Transfer.



\## Completed Work



1\. Installed and verified PyTorch.

2\. Installed DeepXDE with the PyTorch backend.

3\. Implemented the heat-transfer PDE residual.

4\. Tested automatic differentiation using an analytical temperature function.

5\. Implemented a DeepXDE feed-forward neural network.

6\. Tested the network input and output dimensions.

7\. Inspected the LS-94 experimental heat-transfer dataset.

8\. Generated a summary of the 94 experimental test groups.



\## Dataset



\- Source: LS-94 experimental database.

\- Measurements: 3,948.

\- Experimental tests: 94.

\- Target measurement available: Wall temperature.

\- Additional measurement: Heat-transfer coefficient.

\- Blade sides: Suction and pressure.



\## Next Steps



1\. Identify documented experimental operating conditions.

2\. Establish physically justified model inputs.

3\. Define appropriate boundary conditions.

4\. Prepare the PINN training dataset.

5\. Train and evaluate the model using real experimental data.



\## Current Limitation



The PINN network has passed an implementation test but has not yet been trained or validated against experimental measurements.

