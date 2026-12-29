# AeroTwin: Physics-Informed Neural Networks for Turbine Heat Transfer

## Introduction

AeroTwin explores Physics-Informed Neural Networks (PINNs) for modeling heat transfer in turbine blades. PINNs combine data-driven learning with governing physical equations to investigate temperature and thermal behavior under physical constraints.

The current phase focuses on collecting, processing, analyzing, and inspecting the LS-94 Film Cooled High Pressure Turbine Cascade dataset. Experimental thermal measurements and blade geometry are being prepared for subsequent PINN formulation and development.

## Problem Statement

Heat transfer in turbine blades is important for understanding thermal loading and blade cooling. Conventional computational methods can require substantial computational resources, while purely data-driven models may not enforce physical constraints.

This project investigates the potential of PINNs to incorporate heat-transfer governing equations and experimental measurements into a neural-network training process.

## Project Objectives

- Study PINNs and their applications in heat-transfer modeling.
- Collect and inspect real turbine thermal measurement data.
- Understand turbine blade geometry and available thermal parameters.
- Analyze thermal distributions across blade surfaces.
- Formulate appropriate heat-transfer equations and boundary conditions.
- Develop a PINN model in a later phase.
- Evaluate model predictions against suitable reference measurements.

## Project Scope

The current scope focuses on thermal measurements from the LS-94 turbine cascade database.

The dataset provides blade surface distance, wall temperature, and heat-transfer coefficient measurements for the suction and pressure sides.

The available measurements do not directly provide a complete three-dimensional transient temperature field. Therefore, the final PINN domain, dimensionality, and assumptions must be defined based on the available geometry, measurements, and physical boundary conditions.

The earlier cylinder-wake benchmark is retained as historical exploratory work and is not the current thermal modeling dataset.

## Dataset Collection and Processing

### LS-94 Dataset

**Dataset:** LS-94 Film Cooled High Pressure Turbine Cascade Test Case Database.

**Source:** https://doi.org/10.5281/zenodo.18932994

The dataset was downloaded from the public research repository and extracted into:

`data/raw/LS94/`

The extracted directory contains:

- Geometry files
- Aerodynamic measurement files
- Heat-transfer measurement files
- Dataset documentation

### Thermal Data Processing

The heat-transfer measurement files were processed using Python scripts.

The processing extracted:

- Test identifier
- Blade side (suction or pressure)
- Surface distance (mm)
- Wall temperature (K)
- Heat-transfer coefficient (W/m²K)

### Processing Results

- Experimental test files processed: 94
- Total thermal measurements extracted: 3,948
- Suction-side measurements: 2,350
- Pressure-side measurements: 1,598
- Missing values in processed thermal measurement columns: 0

Generated files:

- `LS94_all_thermal_measurements.csv`
- `LS94_file_summary.csv`
- `TF010213_thermal_measurements.csv`

## Thermal Dataset Quality Assessment

The processed measurements were checked for missing values and unusual heat-transfer values.

- Missing values in processed thermal measurements: 0
- Negative heat-transfer measurements identified: 4
- Test files with missing P1 pressure values: 13

All original experimental measurements are preserved.

The four negative heat-transfer values have been retained for further investigation. Their physical interpretation has not yet been established.

Thirteen test files contain `NaN` in the P1 [Pa] test-condition parameter. These values have not been artificially imputed.

Additional quality reports:

- `LS94_negative_measurements.csv`
- `LS94_test_condition_issues.csv`

## Thermal Distribution and Distance-Based Analysis

The processed LS-94 thermal measurements were further analyzed to investigate heat-transfer and wall-temperature distributions across the pressure and suction sides of the turbine blade.

### Thermal Distribution Analysis

Statistical comparisons were performed for both blade sides.

| Parameter | Pressure Side | Suction Side |
|---|---:|---:|
| Measurements | 1,598 | 2,350 |
| Experimental tests | 94 | 94 |
| Mean wall temperature (K) | 292.531 | 292.265 |
| Median wall temperature (K) | 292.4 | 292.1 |
| Mean heat transfer (W/m²K) | 572.006 | 702.279 |
| Median heat transfer (W/m²K) | 539.14 | 713.05 |

Three visualizations were generated:

- Heat-transfer distribution by blade side.
- Wall-temperature distribution by blade side.
- Heat-transfer measurements against blade surface distance.

### Distance-Based Heat Transfer Analysis

Blade surface distance was divided into 10 mm intervals. Statistical summaries were calculated separately for the pressure and suction sides.

The analysis includes:

- Measurement count in each distance interval.
- Number of unique experimental tests represented.
- Mean heat-transfer coefficient.
- Median heat-transfer coefficient.
- Standard deviation of heat-transfer coefficient.

**Validation results:**

- Populated distance intervals: 16 across both blade sides.
- Total measurements accounted for: 3,948.
- All 94 experimental tests represented in every populated distance interval.
- Missing values in the generated distance summary: 0.

**Observed correlation:**

- Pressure side: +0.375.
- Suction side: -0.114.

These values represent the Pearson correlation between blade surface distance and heat-transfer coefficient.

The results are descriptive comparisons of combined experimental measurements. They do not establish a causal relationship because experimental conditions may differ between tests.

### Generated Thermal Analysis Outputs

**Processed summaries:**

- `LS94_side_thermal_summary.csv`
- `LS94_heat_transfer_by_distance.csv`

**Visualizations:**

- `heat_transfer_by_side.png`
- `wall_temperature_by_side.png`
- `heat_transfer_vs_distance.png`

**Analysis scripts:**

- `analyze_thermal_distribution.py`
- `analyze_heat_transfer_by_distance.py`

## Blade Geometry Analysis

The LS-94 geometry dataset was inspected using the `coordinates_LS94.xlsx` workbook.

### Blade Profile

- Staggered profile coordinates: 403 points.
- X-Y profile coordinates: 403 points.
- Point numbering matches between both representations.
- Mean segment lengths match between both representations (approximately 0.37532 coordinate units).
- A rigid transformation consisting of approximately -55° rotation and translation was verified.
- Maximum alignment error: approximately 2.18 × 10⁻¹⁴.

### Cooling System Geometry

Six cooling-system reference locations were extracted:

- Suction-side first row.
- Suction-side second row.
- Suction-side feeding chamber.
- Pressure-side first row.
- Pressure-side second row.
- Pressure-side feeding chamber.

The first five points match the blade-profile transformation to numerical precision.

The pressure-side feeding chamber has an alignment discrepancy of approximately 0.63024 coordinate units and requires further investigation. The reason for this discrepancy has not yet been established.

All original coordinates are retained without modification.

### Generated Geometry Outputs

- `LS94_geometry_quality_report.csv`
- `blade_geometry_alignment.png`
- `profile_coordinates_staggered.png`
- `profile_coordinates_x-y.png`

The geometry analysis does not establish a complete three-dimensional cooling-passage model.

## Proposed PINN Methodology

1. Study the available turbine blade geometry and thermal measurements.
2. Define the heat-transfer governing equation and its assumptions.
3. Identify suitable initial and boundary conditions.
4. Prepare experimental measurement and physics-based collocation data.
5. Develop a neural network using PyTorch.
6. Incorporate physical equation residuals into the training objective.
7. Train and evaluate the model using suitable reference measurements.
8. Document results, limitations, and validation measures.

These are planned steps, not completed experiments.

## Technologies

- Python
- PyTorch
- NumPy
- SciPy
- pandas
- Matplotlib
- Jupyter Notebook

## Project Folder Structure

```text
AeroTwin/
├── data/
│   ├── raw/
│   │   └── LS94/
│   └── processed/
│       ├── LS94_all_thermal_measurements.csv
│       ├── LS94_file_summary.csv
│       ├── LS94_geometry_quality_report.csv
│       ├── LS94_negative_measurements.csv
│       ├── LS94_test_condition_issues.csv
│       ├── LS94_side_thermal_summary.csv
│       ├── LS94_heat_transfer_by_distance.csv
│       └── TF010213_thermal_measurements.csv
├── docs/
├── notebooks/
├── src/
│   ├── download_data.py
│   ├── inspect_data.py
│   ├── inspect_thermal_data.py
│   ├── process_all_thermal_data.py
│   ├── check_thermal_quality.py
│   ├── analyze_thermal_distribution.py
│   ├── analyze_heat_transfer_by_distance.py
│   ├── inspect_geometry.py
│   ├── plot_blade_geometry.py
│   ├── validate_blade_geometry.py
│   ├── compare_blade_coordinates.py
│   ├── analyze_coordinate_transform.py
│   ├── verify_coordinate_alignment.py
│   ├── validate_cooling_coordinates.py
│   ├── analyze_cooling_transform.py
│   ├── check_cooling_point_errors.py
│   ├── validate_cooling_transform_without_point6.py
│   └── export_geometry_quality_report.py
├── visualizations/
│   ├── blade_geometry_alignment.png
│   ├── profile_coordinates_staggered.png
│   ├── profile_coordinates_x-y.png
│   ├── heat_transfer_by_side.png
│   ├── wall_temperature_by_side.png
│   └── heat_transfer_vs_distance.png
├── .gitignore
├── README.md
└── requirements.txt
```

## Project Status

**Current phase: LS-94 Thermal Dataset Processing, Thermal Distribution Analysis and Blade Geometry Analysis**

- [x] Establish project structure and documentation.
- [x] Download and inspect the LS-94 dataset.
- [x] Extract thermal measurements from 94 test files.
- [x] Generate processed thermal CSV files.
- [x] Identify negative heat-transfer measurements.
- [x] Identify missing test-condition values.
- [x] Inspect and validate blade profile coordinates.
- [x] Investigate cooling-system reference coordinates.
- [x] Analyze thermal distributions across pressure and suction sides.
- [x] Analyze heat-transfer variation across blade surface distance.
- [x] Validate distance-based summaries across all 94 experimental tests.
- [x] Generate thermal distribution visualizations.
- [ ] Resolve cooling-system coordinate discrepancy.
- [ ] Define the heat-transfer PINN formulation.
- [ ] Implement the PINN model.
- [ ] Train and evaluate the model.

No trained PINN model or model evaluation results are claimed at this stage.