"""Simplified tank geometry for a horizontal cylinder with flat ends."""

import numpy as np


def calculate_tank(tank_volume, diameter, fill_fraction):
    if tank_volume <= 0 or diameter <= 0:
        raise ValueError("Tank volume and diameter must be positive.")
    if not (0 < fill_fraction < 1):
        raise ValueError("fill_fraction must be between 0 and 1 (exclusive).")

    radius = diameter / 2
    length = tank_volume / (np.pi * radius**2)
    A_cylinder = 2 * np.pi * radius * length
    A_ends = 2 * np.pi * radius**2
    A_tank = A_cylinder + A_ends
    V_liquid = tank_volume * fill_fraction
    V_headspace = tank_volume - V_liquid

    return {
        "radius": radius,
        "length": length,
        "A_cylinder": A_cylinder,
        "A_ends": A_ends,
        "A_tank": A_tank,
        "V_liquid": V_liquid,
        "V_headspace": V_headspace,
    }
