"""Create data tables and three plots; save results in the results/ folder."""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from model import ambient_temperature


def save_results(solution, p):
    output_dir = Path(__file__).resolve().parent / "results"
    output_dir.mkdir(exist_ok=True)

    ambient_C = ambient_temperature(solution.t, p) - 273.15
    liquid_C = solution.y[1] - 273.15
    table = pd.DataFrame({
        "Time [h]": solution.t,
        "Monomer concentration [mol/L]": solution.y[0],
        "Liquid temperature [C]": liquid_C,
        "Ambient temperature [C]": ambient_C,
    })
    table.to_csv(output_dir / "stage3_results.csv", index=False)

    print("\nFirst 5 rows:\n", table.head().to_string(index=False))
    print("\nLast 5 rows:\n", table.tail().to_string(index=False))
    print(f"\nFinal concentration: {solution.y[0, -1]:.4f} mol/L")
    print(f"Final tank temperature: {liquid_C[-1]:.2f} deg C")

    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(solution.t, solution.y[0])
    ax.set(xlabel="Time [h]", ylabel="Concentration [mol/L]",
           title="Acrylic acid: illustrative monomer consumption")
    ax.grid(True)
    fig.tight_layout()
    fig.savefig(output_dir / "concentration.png", dpi=160)

    # A single full day: outdoor conditions only
    hours = np.linspace(0, 24, 200)
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(hours, ambient_temperature(hours, p) - 273.15)
    ax.set(xlabel="Clock time from midnight [h]", ylabel="Ambient temperature [deg C]",
           title="Illustrative day/night temperature, 24 hours")
    ax.grid(True)
    fig.tight_layout()
    fig.savefig(output_dir / "daily_ambient.png", dpi=160)

    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(solution.t, liquid_C, label="Liquid temperature")
    ax.plot(solution.t, ambient_C, "--", label="Ambient temperature")
    ax.set(xlabel="Time [h]", ylabel="Temperature [deg C]",
           title="Tank and ambient temperatures")
    ax.grid(True)
    ax.legend()
    fig.tight_layout()
    fig.savefig(output_dir / "tank_vs_ambient.png", dpi=160)
    print(f"\nCSV and 3 plots saved in: {output_dir}")
    plt.show()
    return table
