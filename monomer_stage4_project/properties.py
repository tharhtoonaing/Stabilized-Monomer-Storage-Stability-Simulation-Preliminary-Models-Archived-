"""Get thermophysical properties of the chosen liquid from thermo."""

from thermo import Chemical as ch


def liquid_properties(monomer_name, T0, P):
    chemical = ch(monomer_name, T=T0, P=P)
    rho = chemical.rhol  # Liquid mass density [kg/m^3]
    Cp = chemical.Cpl    # Liquid heat capacity [J/(kg K)]
    MW = chemical.MW     # Molecular weight [g/mol]

    if rho is None or Cp is None or MW is None:
        raise ValueError(
            "One or more liquid properties are unavailable from thermo. "
            "Check chemical identification and property availability."
        )
    if rho <= 0 or Cp <= 0 or MW <= 0:
        raise ValueError(
            "Expected positive liquid density, heat capacity and MW.")

    # Numerical unit identity: kg/m^3 and g/L share the same numeric value.
    C0 = rho / MW  # Initial *pure-liquid* molar concentration [mol/L]
    return {"rho": rho, "Cp": Cp, "MW": MW, "C0": C0}


def inhibitor_properties(inhibitor_name, T0, P):
    chemical = ch(inhibitor_name, T=T0, P=P)
    rho = chemical.rhol  # Liquid mass density [kg/m^3]
    MW = chemical.MW     # Molecular weight [g/mol]

    if MW is None or rho is None:
        raise ValueError(
            "One or more liquid properties are unavailable from thermo. "
            "Check chemical identification and property availability."
        )
    if rho <= 0 or MW <= 0:
        raise ValueError(
            "Expected positive liquid density, MW.")
    return {"MW": MW}


def oxygen_properties():
    oxygen = ch("oxygen")
    return {"MW": oxygen.MW}
