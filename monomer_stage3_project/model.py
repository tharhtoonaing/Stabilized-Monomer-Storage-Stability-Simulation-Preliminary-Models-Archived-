"""Stage 3 dynamic tank equations (training model, NOT safety predictions)."""

import numpy as np


def ambient_temperature(t, p):
    """Sinusoidal day/night cycle, returning kelvin. Time t is in hours."""
    return p["T_mean"] + p["T_amplitude"] * np.cos(
        2 * np.pi * (t - p["t_peak"]) / 24.0
    )


def model(t, y, p):
    """Return [dC/dt in mol/(L h), dT/dt in K/h]."""
    C = y[0]  # Monomer concentration [mol/L]
    T = y[1]  # Liquid temperature [K]

    # Unvalidated illustrative first-order reaction rate. Replace with literature model.
    k = p["A"] * np.exp(-p["Ea"] / (p["R"] * T))   # [1/h]
    reaction_rate = k * C                            # [mol/(L h)]
    dC_dt = -reaction_rate

    T_amb = ambient_temperature(t, p)

    # mol/(L h) * 1000 L/m^3 * m^3 * J/mol = J/h
    Q_reaction = -p["delta_H"] * reaction_rate * 1000 * p["V_liquid"]

    # W = J/s; multiply by 3600 s/h to obtain J/h
    Q_loss = p["U"] * p["A_tank"] * (T - T_amb) * 3600.0

    # rho * V * Cp has units J/K; so dT_dt has units K/h
    dT_dt = (Q_reaction - Q_loss) / (p["rho"] * p["V_liquid"] * p["Cp"])
    return [dC_dt, dT_dt]
