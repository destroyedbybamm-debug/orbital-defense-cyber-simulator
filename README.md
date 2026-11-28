# ORBITAL DEFENSE
## Space Mission Cybersecurity Risk Simulator

### Project Overview
ORBITAL DEFENSE is an interactive cybersecurity risk assessment simulator designed around a fictional spacecraft mission environment. It demonstrates how cybersecurity threats can affect mission-critical systems and how defensive security controls can reduce operational risk.

The application combines Python-based risk calculations with an interactive Streamlit dashboard to model initial exposure, evaluate security safeguards, and visualize residual risk.

**This project is an educational simulation. All mission systems, telemetry, and event records are fictional.**

### Key Features
- **Mission Operations Interface:** Dark aerospace-themed interface with spacecraft imagery.
- **Simulated Spacecraft Telemetry:** Displays fictional power, communications, thermal, and flight-computer metrics.
- **Mission Event Log:** Presents simulated operational and security events.
- **Cybersecurity Threat Assessment:** Evaluates five fictional mission-system threat scenarios.
- **Risk Calculation Engine:** Calculates risk using likelihood × impact.
- **Interactive Mitigation Controls:** Allows users to adjust simulated safeguard effectiveness and observe changes in residual risk.
- **Risk Visualization:** Compares initial exposure with residual risk across mission systems.
- **Mission-Wide Risk Register:** Consolidates threats, risk levels, and recommended safeguards.

### Mission Systems Assessed
1. Ground Station — Unauthorized Access
2. Telemetry Service — Data Integrity Failure
3. Mission Database — Data Exposure
4. Communication Network — Service Disruption
5. Flight Operations — Configuration Error

### Technology Stack
- Python
- Streamlit
- Pandas / Streamlit data visualization
- HTML and CSS
- Visual Studio Code
- Ubuntu on WSL2

### Risk Assessment Methodology
Initial risk is calculated using:

`Risk Score = Likelihood × Impact`

Both likelihood and impact are rated on a scale of 1–5.

Security mitigation is modeled by reducing the likelihood score while preserving the original impact score. The resulting calculation represents residual risk after a simulated safeguard.

### Validation Results
All five mission scenarios were tested successfully.

| Mission System | Initial Risk | Residual Risk |
|---|---:|---:|
| Ground Station | 20 | 10 |
| Telemetry Service | 15 | 5 |
| Mission Database | 12 | 4 |
| Communication Network | 16 | 8 |
| Flight Operations | 10 | 5 |

### Running the Application
From the project directory, activate an environment with Streamlit installed, then run:

`streamlit run app.py`

### Project Purpose
This project demonstrates foundational skills in cybersecurity risk assessment, Python programming, defensive security controls, data visualization, and interactive application development.

It explores how cybersecurity supports the reliability, integrity, and availability of mission-critical aerospace systems.