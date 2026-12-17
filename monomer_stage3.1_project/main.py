"""Run the Stage 3 monomer tank example: python main.py"""

# Check dependencies BEFORE importing third-party libraries.
from tank import calculate_tank
from properties import liquid_properties
from parameters import R, U, get_reaction_data
from outputs import save_results
from model import model
import inputs
from scipy.integrate import solve_ivp
import numpy as np
from dependencies import ensure_dependencies

ensure_dependencies()


def main():
    # Build monomer properties and cylindrical tank geometry.
    chemical = liquid_properties(inputs.monomer_name, inputs.T0, inputs.P)
    tank = calculate_tank(
        inputs.tank_volume, inputs.diameter, inputs.fill_fraction
    )
    kinetics = get_reaction_data(inputs.monomer_name)

    # Pass all needed parameters explicitly to the ODE function.
    params = {
        **chemical, **tank, **kinetics,
        "R": R, "U": U,
        "T_mean": inputs.T_mean,
        "T_amplitude": inputs.T_amplitude,
        "t_peak": inputs.t_peak,
    }

    print(f"Monomer: {inputs.monomer_name}")
    print(f"rho: {chemical['rho']:.2f} kg/m^3")
    print(f"Cp: {chemical['Cp']:.2f} J/(kg K)")
    print(f"MW: {chemical['MW']:.2f} g/mol")
    print(f"Initial concentration: {chemical['C0']:.2f} mol/L")
    print(f"Tank length: {tank['length']:.2f} m")
    print(f"Effective surface area (approx.): {tank['A_tank']:.2f} m^2")
    print(f"Liquid volume: {tank['V_liquid']:.2f} m^3")
    print(f"Headspace volume: {tank['V_headspace']:.2f} m^3")

    times = np.linspace(inputs.t_start, inputs.t_end, inputs.n_points)
    solution = solve_ivp(
        model,
        (inputs.t_start, inputs.t_end),
        [chemical["C0"], inputs.T0],
        t_eval=times,
        args=(params,),
        max_step=1.0,
        rtol=1e-6,
        atol=[1e-8, 1e-5],
    )
    if not solution.success:
        raise RuntimeError("ODE solver failed: " + solution.message)

    save_results(solution, params)


if __name__ == "__main__":
    main()
