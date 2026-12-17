# Stabilized Monomer Storage Stability Simulation

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Status](https://img.shields.io/badge/Status-Archived-orange)
![License](https://img.shields.io/badge/License-MIT-green)

## 1. Project Overview

This project contains preliminary Python-based mathematical models developed to investigate the storage stability of stabilized acrylic monomers under different thermal and environmental conditions.

The main objective is to investigate the relationship between chemical reaction kinetics, monomer concentration, inhibitor consumption, heat generation, and heat transfer during storage.

The project demonstrates the application of chemical kinetics, thermodynamics, numerical methods, and scientific programming to chemical process simulation.

## 2. Development Stages

| Stage | Description |
|---|---|
| Stage 3 | Dynamic simulation of monomer concentration and storage tank temperature under varying ambient temperatures. |
| Stage 3.1 | Further development and refinement of the dynamic thermal and reaction kinetics model. |
| Stage 4 | Exploratory extension toward inhibitor consumption and stabilized monomer reaction kinetics. |

These development stages have been superseded by a revised modeling approach and are retained for documentation, educational purposes, and demonstration of scientific programming skills.

## 3. Modeling Features

- Dynamic chemical process simulation
- Temperature-dependent reaction kinetics
- Arrhenius equation
- Monomer concentration balance
- Energy balance
- Heat generation and heat transfer
- Daily ambient temperature fluctuations
- Inhibitor consumption modeling
- Numerical solution of ordinary differential equations (ODEs)
- Scientific data visualization
- CSV data export
- Modular Python programming

## 4. Python Libraries and Requirements

Python 3 is required to execute the simulation. Visual Studio Code is recommended as a development environment but is not mandatory.

The main Python libraries used in the projects include:

| Library | Application |
|---|---|
| NumPy | Numerical calculations and array operations |
| SciPy | Numerical integration and differential equation solving |
| Matplotlib | Simulation graphs and data visualization |
| Pandas | Data processing and CSV export |
| Thermo | Thermodynamic and physical properties of chemicals |

The dependencies for each version are specified in its `requirements.txt` file.

### Automatic Dependency Installation

Versions containing the automatic dependency installer check whether the required Python libraries are available at startup. If a required library is missing, the program attempts to download and install it using pip.

An internet connection is required when installing missing libraries.

If automatic installation is unavailable or unsuccessful, the required libraries can be installed manually by running:

```bash
python -m pip install -r requirements.txt
```

## 5. How to Run the Simulation

### Step 1: Download the Repository

Click the green **Code** button on GitHub and select **Download ZIP**.

Extract the downloaded ZIP file to a location on your computer.

### Step 2: Open the Project

Open the desired development-stage folder in Visual Studio Code.

### Step 3: Open the Terminal

In Visual Studio Code, select:

**Terminal > New Terminal**

Make sure the terminal is located inside the selected project folder.

### Step 4: Run the Simulation

Execute the following command:

```bash
python main.py
```

If the automatic dependency installer is included, missing libraries will be installed before the simulation starts.

Otherwise, install the dependencies using `requirements.txt` before running the program.

## 6. How the Simulation Works

The simulation follows a modular computational workflow:

1. Read the user-defined simulation inputs.
2. Obtain the required chemical and physical properties.
3. Define the storage tank geometry and operating conditions.
4. Calculate the temperature-dependent reaction rates.
5. Establish the mass and energy balance equations.
6. Solve the differential equations numerically using SciPy.
7. Process the calculated simulation results.
8. Generate graphs and export numerical results, depending on the selected development stage.

## 7. Project Structure

The earlier simulation versions use a modular structure similar to the following:

```text
monomer_stage3_project/
├── main.py
├── inputs.py
├── parameters.py
├── properties.py
├── tank.py
├── model.py
├── outputs.py
├── requirements.txt
└── README.md
```

| File | Function |
|---|---|
| `main.py` | Main program and simulation execution |
| `inputs.py` | User-defined simulation conditions |
| `parameters.py` | Chemical reaction and model parameters |
| `properties.py` | Chemical and thermodynamic properties |
| `tank.py` | Storage tank geometry and physical configuration |
| `model.py` | Mathematical equations and reaction kinetics |
| `outputs.py` | Result processing and visualization |
| `requirements.txt` | Required Python libraries |

Additional modules may be included in later development stages.

## 8. Customizing the Simulation

Users can investigate different simulation scenarios by modifying the available parameters in the input and configuration files.

Depending on the selected stage, configurable parameters may include:

- Monomer type
- Initial monomer concentration
- Initial inhibitor concentration
- Initial liquid temperature
- Ambient temperature
- Storage tank volume
- Liquid filling level
- Heat transfer coefficient
- Reaction kinetic parameters
- Simulation duration

The simulation can then be executed again to investigate how changes in these parameters affect the calculated results.

## 9. Simulation Outputs

Depending on the selected development stage, the simulation provides numerical results and graphical visualizations, including:

### Monomer Concentration

The predicted change in monomer concentration over the simulation period.

### Ambient Temperature

Daily ambient temperature variations representing changing environmental conditions.

### Storage Tank Temperature

The calculated liquid temperature resulting from reaction heat generation and heat transfer between the storage tank and its surroundings.

### Inhibitor Consumption

Exploratory simulation of inhibitor concentration and consumption behavior in versions containing inhibitor kinetics.

### CSV Results

Numerical simulation data exported in CSV format for further analysis, comparison, and visualization using Python, Microsoft Excel, or other data analysis tools.

Typical Stage 3 graphical outputs include:

- `concentration.png`
- `daily_ambient.png`
- `tank_vs_ambient.png`

Output filenames and available results may differ between development stages.

## 10. Engineering and Programming Skills

This project demonstrates practical experience in:

- Chemical process modeling and simulation
- Reaction kinetics
- Thermodynamics and heat transfer
- Mass and energy balances
- Numerical methods and ODE solvers
- Python scientific computing
- Modular software development
- Engineering data analysis and visualization

## 11. Project Status and Disclaimer

**Status: Archived / Preliminary Research Models**

These models represent earlier stages of research and development. They are no longer part of the active modeling implementation.

Some kinetic parameters and modeling assumptions are illustrative and have not been fully validated against experimental measurements.

The simulation results must not be used as a basis for industrial process safety assessments, hazardous material storage decisions, or operational safety limits.

## 12. Author

**Thar Htoo Naing**

M.Sc. Hydrogen Technology  
B.Sc. Mechanical Engineering

Research interests: chemical process simulation, reaction kinetics, thermodynamics, energy systems, and scientific computing.

## 13. License

This project is distributed under the MIT License. See the `LICENSE` file for further information.
