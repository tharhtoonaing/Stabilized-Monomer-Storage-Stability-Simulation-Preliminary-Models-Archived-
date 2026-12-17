"""Install missing third-party packages into the Python running main.py.

Run this module before importing numpy, scipy, matplotlib, pandas or thermo.
The first run may require an internet connection and package-install permission.
"""

import importlib
import importlib.util
import subprocess
import sys


# import name -> pip distribution name
REQUIRED_PACKAGES = {
    "numpy": "numpy",
    "scipy": "scipy",
    "matplotlib": "matplotlib",
    "pandas": "pandas",
    "thermo": "thermo",
}


def ensure_dependencies():
    """Install only packages missing from the current Python interpreter."""
    missing = [
        package
        for import_name, package in REQUIRED_PACKAGES.items()
        if importlib.util.find_spec(import_name) is None
    ]

    if not missing:
        print("Required Python libraries: all installed.")
        return

    print("Missing libraries:", ", ".join(missing), flush=True)
    print("Installing with Python:", sys.executable, flush=True)

    install_command = [sys.executable, "-m", "pip", "install", *missing]
    try:
        subprocess.check_call(install_command)
    except (subprocess.CalledProcessError, OSError) as exc:
        raise RuntimeError(
            "Could not automatically install the missing libraries. "
            "Check your internet connection and Python environment, then run:\n"
            f"  {sys.executable} -m pip install -r requirements.txt"
        ) from exc

    importlib.invalidate_caches()
    still_missing = [
        name
        for name in REQUIRED_PACKAGES
        if importlib.util.find_spec(name) is None
    ]
    if still_missing:
        raise RuntimeError(
            "Installation finished, but Python still cannot import: "
            + ", ".join(still_missing)
            + ". Verify the selected interpreter in VS Code."
        )
    print("All required libraries are now available.", flush=True)
