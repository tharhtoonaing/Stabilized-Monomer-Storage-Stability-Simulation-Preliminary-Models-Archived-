"""User-editable simulation conditions for Stage 3.

Edit this file to run a different *scenario*.
Values below are demonstration assumptions, NOT exact tank specifications.
"""

# Which chemical to model? Only acrylic acid has example reaction data so far.
monomer_name = "acrylic acid"

inhibitor_name = "4-methoxyphenol"  # MeHQ
inhibitor_initial_percent = 0.02  # Mass percent (%), 0.02 is 200 ppm

# Tank geometry
tank_volume = 25.0  # Total tank capacity [m^3]
diameter = 2.4        # Internal tank diameter [m]; ideal flat-ended cylinder
fill_fraction = 0.90  # Liquid-filled fraction, between 0 and 1

# Initial and outside temperatures
T0 = 298.15          # Initial liquid temperature [K] = 25 deg C
T_mean = 298.15      # Daily average ambient temperature [K]
T_amplitude = 5.0    # Ambient temperature amplitude [K]
t_peak = 15.0        # Hour of day with highest ambient temperature (3 PM)

# Time in hours. t=0 is midnight for the ambient temperature model.
t_start = 0.0         # Start [h]
t_end = 24.0 * 5     # End [h] = 5 days
n_points = 1000      # Number of result points

# Reference pressure for getting liquid properties
P = 101325.0         # Pa

# Stage 4: Constant dissolved oxygen
oxygen_dissolved_ppm = 56.0
