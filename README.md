# AeroTwin: Physics-Informed Neural Networks for Aerodynamic Flow

## Introduction

AeroTwin is a project to investigate Physics-Informed Neural Networks (PINNs) for modeling aerodynamic flow. PINNs combine data-driven learning with governing physical equations, offering a way to explore flow fields when measurements or conventional simulation data are limited.

This repository explores Physics-Informed Neural Networks (PINNs) for 2D incompressible airflow around a circular cylinder. The current phase collects and inspects the cylinder-wake benchmark data used in the original PINNs research. It does not contain a trained neural network or experimental results.

## Problem Statement

Aerodynamic flow is governed by nonlinear conservation laws, including the Navier–Stokes equations. Conventional computational fluid dynamics can require substantial computational resources, while purely data-driven models may need large labeled datasets and may not respect physical constraints. This project will explore whether incorporating governing equations and boundary conditions into a neural-network training objective can provide useful aerodynamic flow predictions with limited data.

## Project Objectives

- Review PINN concepts and their use in fluid mechanics.
- Define an aerodynamic flow problem, its governing equations, boundary conditions, and assumptions.
- Develop a PINN model for the selected problem in a later phase.
- Evaluate predictions against suitable reference data or simulations when available.
- Document methodology, limitations, and results transparently.

## Project Scope

The planned work focuses on 2D incompressible flow around a circular cylinder. The selected benchmark provides reference flow data for the cylinder wake; subsequent model work must still document its governing equations, boundary conditions, assumptions, and evaluation measures. The project will not claim general-purpose replacement of CFD solvers. No PINN model or results are present.

## Proposed Methodology

1. Review PINN and aerodynamic-flow literature and select a specific problem.
2. Formulate the governing equations, nondimensionalization (if appropriate), geometry, initial/boundary conditions, and assumptions.
3. Identify an appropriate reference source and define data handling and evaluation measures.
4. Implement a neural network whose training objective incorporates equation residuals and applicable boundary, initial, and data constraints.
5. Train and validate the model; compare its predictions to reference values using pre-defined measures.
6. Record findings, limitations, and reproducible steps in the project documentation.

These are planned steps, not completed experiments.

## Dataset Download and Inspection

The project uses the cylinder-wake benchmark file from the original [PINNs research repository](https://raw.githubusercontent.com/maziarraissi/PINNs/master/main/Data/cylinder_nektar_wake.mat). The download script checks that the MATLAB file can be opened and contains the expected numeric variables (`X_star`, `t`, `U_star`, and `p_star`) before saving it as `data/raw/cylinder_nektar_wake.mat`. Raw data are excluded from Git.

Install the project dependencies and run the scripts from the repository root:

```bash
python -m pip install -r requirements.txt
python src/download_data.py
python src/inspect_data.py
```

The inspection script reports variable names, shapes, data types, NaN and infinite-value counts, and basic statistics over finite numeric values. It reports values read from the downloaded file; it does not create, alter, or infer data. If download or validation fails, the downloader reports an error and does not replace the destination with an unvalidated file.

## Technologies to Be Used

- Python
- PyTorch for differentiable neural-network and automatic-differentiation operations
- NumPy and SciPy for numerical operations
- pandas for tabular data handling
- Matplotlib for visualization
- Jupyter for exploratory research and analysis

## Expected Outcomes

- A documented PINN formulation for a selected aerodynamic flow problem.
- Reproducible model code, once implementation begins.
- Validation and comparison against an identified reference, if suitable data are available.
- Visualizations and a discussion of results, assumptions, and limitations.

No accuracy, performance, or scientific outcome is asserted at this stage.

## Project Folder Structure

```text
AeroTwin/
├── data/
│   ├── raw/             # Original datasets (kept out of version control)
│   └── processed/       # Prepared data
├── docs/
│   └── pinn_research.md # Introductory PINN research notes
├── notebooks/           # Exploratory notebooks
├── src/
│   ├── download_data.py # Download and validate the benchmark data
│   └── inspect_data.py  # Inspect downloaded arrays and statistics
├── results/             # Evaluation outputs
├── visualizations/      # Generated figures
├── .gitignore
├── README.md
└── requirements.txt
```

## Project Status

**Current phase: Phase 2 — Dataset Collection and Inspection**

- [x] Establish project documentation and directory structure.
- [x] Select the cylinder-wake benchmark dataset.
- [x] Download and inspect the dataset.
- [ ] Complete the aerodynamic problem formulation.
- [ ] Implement and evaluate a PINN.

No neural network has been implemented and no results have been generated.
