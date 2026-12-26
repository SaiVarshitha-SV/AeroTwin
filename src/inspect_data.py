"""Print the contents and basic numerical checks for the cylinder-wake MAT file."""

from pathlib import Path
import sys

import numpy as np
from scipy.io import loadmat


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATASET_PATH = PROJECT_ROOT / "data" / "raw" / "cylinder_nektar_wake.mat"


def inspect_dataset(path: Path = DATASET_PATH) -> int:
    """Display variable metadata, invalid-value counts, and basic statistics."""
    if not path.is_file():
        print(
            f"Dataset not found: {path}\n"
            "Run 'python src/download_data.py' first to download it.",
            file=sys.stderr,
        )
        return 1

    try:
        variables = loadmat(path)
    except (OSError, TypeError, ValueError, NotImplementedError) as error:
        print(f"Could not read MATLAB dataset '{path}': {error}", file=sys.stderr)
        return 1

    arrays = {
        name: value
        for name, value in variables.items()
        if not name.startswith("__")
    }
    if not arrays:
        print(f"No data variables were found in '{path}'.", file=sys.stderr)
        return 1

    print(f"Dataset: {path}")
    print("Available variable names: " + ", ".join(sorted(arrays)))

    for name in sorted(arrays):
        array = arrays[name]
        print(f"\n{name}")
        if not isinstance(array, np.ndarray):
            print(f"  Type: {type(array).__name__} (not a NumPy array)")
            print("  Numerical statistics: not applicable")
            continue

        print(f"  Shape: {array.shape}")
        print(f"  Data type: {array.dtype}")

        if not np.issubdtype(array.dtype, np.number):
            print("  Missing/invalid values: not checked (non-numeric data)")
            print("  Numerical statistics: not applicable")
            continue

        nan_count = int(np.count_nonzero(np.isnan(array)))
        infinite_count = int(np.count_nonzero(np.isinf(array)))
        print(f"  Missing values (NaN): {nan_count}")
        print(f"  Invalid infinite values: {infinite_count}")

        finite_values = array[np.isfinite(array)]
        if finite_values.size == 0:
            print("  Basic statistics: unavailable (no finite values)")
            continue

        if np.iscomplexobj(finite_values):
            print("  Basic statistics (complex values):")
            print(f"    magnitude min: {np.min(np.abs(finite_values)):.6g}")
            print(f"    magnitude max: {np.max(np.abs(finite_values)):.6g}")
            print(f"    magnitude mean: {np.mean(np.abs(finite_values)):.6g}")
            print(f"    magnitude std: {np.std(np.abs(finite_values)):.6g}")
        else:
            print("  Basic statistics (finite values):")
            print(f"    min: {np.min(finite_values):.6g}")
            print(f"    max: {np.max(finite_values):.6g}")
            print(f"    mean: {np.mean(finite_values):.6g}")
            print(f"    std: {np.std(finite_values):.6g}")

    return 0


if __name__ == "__main__":
    raise SystemExit(inspect_dataset())
