"""Download and validate the cylinder-wake benchmark used by the original PINNs paper."""

from pathlib import Path
import os
import sys
import tempfile
from urllib.error import URLError
from urllib.request import Request, urlopen

import numpy as np
from scipy.io import loadmat


DATASET_URL = (
    "https://raw.githubusercontent.com/maziarraissi/PINNs/master/"
    "main/Data/cylinder_nektar_wake.mat"
)
PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATASET_PATH = PROJECT_ROOT / "data" / "raw" / "cylinder_nektar_wake.mat"
EXPECTED_VARIABLES = {"X_star", "t", "U_star", "p_star"}


def validate_dataset(path: Path) -> list[str]:
    """Check that a MAT file is readable and contains the expected data arrays."""
    try:
        variables = loadmat(path)
    except (OSError, TypeError, ValueError, NotImplementedError) as error:
        raise ValueError(f"Could not read a valid MATLAB dataset at {path}: {error}") from error

    missing = EXPECTED_VARIABLES.difference(variables)
    if missing:
        raise ValueError(
            "The MAT file is missing expected variable(s): "
            + ", ".join(sorted(missing))
        )

    for name in sorted(EXPECTED_VARIABLES):
        array = variables[name]
        if (
            not isinstance(array, np.ndarray)
            or array.size == 0
            or not np.issubdtype(array.dtype, np.number)
        ):
            raise ValueError(
                f"Expected '{name}' to be a non-empty numeric array; "
                f"found {type(array).__name__}."
            )

    return sorted(EXPECTED_VARIABLES)


def download_dataset(destination: Path = DATASET_PATH) -> list[str]:
    """Download to a temporary file, validate it, then atomically install it."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary_path: Path | None = None

    try:
        with tempfile.NamedTemporaryFile(
            dir=destination.parent,
            prefix=f".{destination.name}.",
            suffix=".download",
            delete=False,
        ) as temporary_file:
            temporary_path = Path(temporary_file.name)
            request = Request(DATASET_URL, headers={"User-Agent": "AeroTwin dataset setup"})
            with urlopen(request, timeout=60) as response:
                expected_size = response.headers.get("Content-Length")
                downloaded_size = 0
                while True:
                    chunk = response.read(1024 * 1024)
                    if not chunk:
                        break
                    temporary_file.write(chunk)
                    downloaded_size += len(chunk)

        if downloaded_size == 0:
            raise ValueError("The server returned an empty file.")
        if expected_size is not None and downloaded_size != int(expected_size):
            raise ValueError(
                f"Incomplete download: expected {expected_size} bytes, "
                f"received {downloaded_size} bytes."
            )

        variable_names = validate_dataset(temporary_path)
        os.replace(temporary_path, destination)
        temporary_path = None
        return variable_names
    finally:
        if temporary_path is not None:
            temporary_path.unlink(missing_ok=True)


def main() -> int:
    try:
        variable_names = download_dataset()
    except (OSError, URLError, ValueError) as error:
        print(f"Dataset download or validation failed: {error}", file=sys.stderr)
        print(
            "Check your internet connection and try again. "
            "The destination is only replaced after validation succeeds.",
            file=sys.stderr,
        )
        return 1

    print(f"Dataset downloaded and validated: {DATASET_PATH}")
    print("Validated variables: " + ", ".join(variable_names))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
