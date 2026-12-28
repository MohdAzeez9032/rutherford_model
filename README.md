# Rutherford Alpha-Particle Scattering Simulation

An interactive physics simulation in Python modeling **Rutherford’s gold foil experiment** across multiple target elements. By varying the atomic number (**Z**)—such as **Gold (Z = 79)**, **Uranium (Z = 92)**, **Silver (Z = 47)**, and **Aluminum (Z = 13)**—this simulation visualizes how nuclear charge governs Coulomb electrostatic repulsion, hyperbolic trajectories, impact parameters, and alpha-particle scattering angles.

## Features

- **Multi-Element Comparison:** Simulate and compare alpha-particle trajectories against different target nuclei (Aluminum, Silver, Gold, Uranium, etc.) to observe the direct effect of atomic number (**Z**) on deflection.
- **Coulomb Repulsion Modeling:** Computes the inverse-square electrostatic force between positively charged alpha particles (**q₁ = +2e**) and target nuclei (**q₂ = +Ze**).
- **Hyperbolic Trajectories & Backscattering:** Demonstrates small-angle deflections at large impact parameters alongside rare, high-angle backscattering (**θ > 90°**) during near-head-on collisions.
- **Distance of Closest Approach:** Visualizes how higher atomic numbers push the turning point farther from the nuclear center for a given kinetic energy.

## Physics Background

In Rutherford scattering, an alpha particle of mass **m** and initial kinetic energy **K** approaches a heavy nucleus of atomic number **Z**. The trajectory is governed by Coulomb's law:

> **F = (1 / 4πε₀) · (2Ze² / r²)**

The relationship between the **impact parameter (b)** and the **scattering angle (θ)** is given by:

> **b = (Ze² / 4πε₀K) · cot(θ / 2)**

Increasing the atomic number **Z** (for example, switching from Aluminum to Gold or Uranium) increases the electrostatic potential barrier, resulting in significantly larger deflection angles for identical initial trajectories.

## Tech Stack

- **Python 3.x**
- **NumPy** – Vectorized force, acceleration, and trajectory calculations
- **Matplotlib** – 2D trajectory plotting and multi-nucleus visualization

## Getting Started

### Prerequisites

Install the required dependencies:

```bash
pip install numpy matplotlib
```

### Running the Simulation

1. Clone this repository:
   ```bash
   git clone https://github.com
   cd rutherford_model
   ```

2. Run the simulation script:
   ```bash
   python rutherford_model.py
   ```

## License

This project is open source and available under the [MIT License](LICENSE).
