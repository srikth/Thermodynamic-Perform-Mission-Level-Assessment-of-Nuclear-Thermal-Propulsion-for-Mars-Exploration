# Thermodynamic Performance and Mission-Level Assessment of Nuclear Thermal Propulsion for Mars Exploration

**Author:** Srikanth

## Overview
Crewed and heavy-cargo missions to Mars demand high propulsive efficiency to minimize **Initial Mass in Low Earth Orbit (IMLEO)**, shorten interplanetary transit times, and reduce crew radiation exposure. **Nuclear Thermal Propulsion (NTP)** heats a low-molecular-weight propellant—typically liquid hydrogen (\(\text{LH}_2\))—through a high-temperature fission reactor core, achieving roughly twice the specific impulse (\(I_{\text{sp}}\)) of conventional chemical rockets.

This repository models the coupled **1D compressible nozzle thermodynamics** of an \(\text{LH}_2\)-fed NTP engine and evaluates **mission-level mass scaling** against a state-of-the-art **Chemical \(\text{LOX}/\text{LH}_2\)** baseline across Mars transfer \(\Delta v\) budgets and payload capacities.

---

## Key Simulation Results

### 1. Thermodynamic Engine Performance (\(I_{\text{sp}}\) Scaling)
Evaluating ideal/quasi-1D isentropic nozzle expansion of hydrogen propellant across reactor chamber temperatures from **2000 K to 3200 K** and nozzle area ratios (\(\epsilon = A_e / A_t\)) of **100, 200, and 300**:
* **Chamber Temperature Sensitivity:** Specific impulse scales roughly as \(\sqrt{T_c / M_w}\), increasing from **~753–768 s** at **2000 K** to **~983–1005 s** at **3200 K**.
* **Nozzle Expansion Ratio (\(\epsilon\)):** Expanding from \(\epsilon = 100\) to \(\epsilon = 300\) yields an additional **~15–22 s** of \(I_{\text{sp}}\) gain across the operating temperature range, pushing performance past the **1000 s** threshold at **3200 K** (\(\epsilon = 300\)).

### 2. Mission \(\Delta v\) vs. Initial Mass (IMLEO)
Comparing total initial spacecraft mass across Mars transfer \(\Delta v\) requirements from **3 km/s to 8 km/s** (using the Tsiolkovsky rocket equation with structural tankage fractions):
* **Low-to-Moderate \(\Delta v\) (`3–4 km/s`):** NTP requires **~110–128 t** compared to **~138–183 t** for Chemical \(\text{LOX}/\text{LH}_2\).
* **High-Energy / Fast-Transit Mars Trajectories (`6–8 km/s`):** Chemical propulsion suffers severe exponential propellant mass growth—escalating from **~345 t** at 6 km/s to **~795 t** at 8 km/s—whereas NTP limits IMLEO to **~175 t** at 6 km/s and **~250 t** at 8 km/s (a **> 68% mass reduction** at 8 km/s).

### 3. Payload Scaling Sensitivity (`10 t – 120 t`)
Evaluating initial spacecraft mass as a function of delivered payload mass for a nominal Mars mission profile:
* **NTP Architecture:** Exhibits a shallow linear mass-growth slope, scaling from **~44 t** at a **10 t** payload to **~260 t** at a **120 t** payload.
* **Chemical \(\text{LOX}/\text{LH}_2\) Architecture:** Exhibits a substantially steeper mass-growth penalty, rising from **~48 t** at a **10 t** payload to **~438 t** at a **120 t** payload—requiring roughly **1.7×** more initial mass in orbit for heavy-cargo Mars architectures.

---

## Methodology & Physics Model
1. **Isentropic Nozzle Thermodynamics:** Solves the area-Mach relation for hydrogen exhaust across specified expansion ratios (\(\epsilon \in \{100, 200, 300\}\)) and chamber temperatures (\(T_c \in\ \text{K}\)) to determine exhaust velocity \(v_e\) and vacuum specific impulse \(I_{\text{sp}} = v_e / g_0\).
2. **Propellant & Structural Mass Sizing:** Applies the Tsiolkovsky rocket equation \(\Delta v = I_{\text{sp}} g_0 \ln(m_0 / m_f)\) incorporating stage inert mass fractions (\(\delta\)), reactor/shielding dry mass penalties for NTP, and boil-off/tankage allowances.
3. **Parametric Trade-Space Sweeps:** Generates multi-variable performance curves across \(\Delta v\) regimes (conjunction-class vs. opposition-class Mars missions) and payload classes (robotic precursors vs. crewed habitats).

---

## Repository Structure
```text
├── src/
│   ├── thermodynamics.py    # Chamber temperature, gas properties, and nozzle area-ratio Isp solver
│   ├── mission_sizing.py    # Tsiolkovsky mass-ratio & stage structural fraction calculations
│   └── trade_studies.py     # Delta-v and payload sensitivity sweeps (NTP vs. Chemical LOX/LH2)
├── results/
│   └── ntp_assessment.png   # Engine Isp curves, IMLEO vs. delta-v, and IMLEO vs. payload plots
├── main.py                  # End-to-end simulation runner and figure generator
└── requirements.txt         # Python dependencies (NumPy, SciPy, Matplotlib)
```

---

```

