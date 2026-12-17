"""Reaction and heat-transfer assumptions. NOT validated storage kinetics."""

R = 8.314462618  # Gas constant [J/(mol K)]
U = 5.0          # Overall tank heat-transfer coefficient [W/(m^2 K)], ASSUMED

# These data are specific to the selected monomer and must be verified.
# A and Ea are *illustrative*, not published acrylic-acid kinetics.
# delta_H is a *provisional* literature-scale estimate, not yet source-verified.
REACTION_DATA = {
    "acrylic acid": {
        "A": 1.0e6,          # First-order Arrhenius prefactor [1/h], PLACEHOLDER
        "Ea": 60000.0,       # Activation energy [J/mol], PLACEHOLDER
        "delta_H": -67000.0, # Polymerization enthalpy [J/mol], PROVISIONAL
    },
}


def get_reaction_data(monomer_name):
    """Return known data; never silently use acrylic-acid kinetics for another monomer."""
    if monomer_name not in REACTION_DATA:
        raise ValueError(
            f"No reaction parameter set for {monomer_name!r}. "
            "Add a literature-supported set to parameters.py before simulating it."
        )
    return REACTION_DATA[monomer_name].copy()
