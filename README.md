# Flight Telemetry Dashboard

A real-time orbital telemetry visualization project built in Python to simulate spacecraft motion, track live telemetry, and display performance metrics in an interactive 3D dashboard.

[![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![VPython](https://img.shields.io/badge/VPython-3D-4B8BBE?style=for-the-badge)](https://vpython.org/)

## Overview

This project models a simplified satellite orbiting Earth and streams telemetry data in real time. It combines physics-based motion simulation, a live SQLite database, and an interactive 3D visualization to represent altitude, velocity, and orbital behavior in a clear and engaging way.

The goal is to demonstrate practical experience with:
- real-time data generation and processing
- Python application development
- database integration and persistent storage
- visual analytics and dashboard design
- simulation modeling and scientific computation

## Why This Project Matters

This project reflects a strong foundation in software engineering, systems thinking, and scientific visualization. It shows the ability to connect multiple components into a single working application: data generation, storage, and visualization.

For internship opportunities, this project is valuable because it demonstrates a hands-on approach to building a functional system that mirrors real-world engineering workflows in aerospace, simulation, and data-driven application development.

## Key Features

- Real-time satellite telemetry generation
- 3D orbital visualization using VPython
- Earth-centered simulation with live positional updates
- Velocity and altitude readouts
- Persistent telemetry storage in SQLite
- Live charting of velocity over time
- Modular project structure for maintainability

## Tech Stack

- Python 3
- VPython for 3D graphics and interactive scene rendering
- SQLite for telemetry persistence
- Math and simulation logic for orbital dynamics

## Project Architecture

```text
Telemetry Generator
        ↓
SQLite Database
        ↓
Dashboard / 3D Visualization
        ↓
Live Metrics Readout + Velocity Plot
```

The system is structured into a few focused modules:
- data generation engine
- SQLite table creation and storage layer
- interactive 3D dashboard rendering
- application entry point for runtime execution

## Repository Structure

```text
FlightTelemetryDash/
├── main.py
├── README.md
├── requirements.txt
├── data/
│   └── flight_telemetry.db
├── src/
│   ├── __init__.py
│   ├── dashboard.py
│   ├── database.py
│   └── generator.py
└── .gitignore
```

## Getting Started

### Prerequisites

- Python 3.9+
- pip
- A desktop environment capable of displaying VPython windows

### Installation

1. Clone the repository:

```bash
git clone https://github.com/your-username/FlightTelemetryDash.git
cd FlightTelemetryDash
```

2. Create and activate a virtual environment (optional but recommended):

```bash
python -m venv venv
source venv/bin/activate   # macOS/Linux
venv\Scripts\activate      # Windows
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

### Run the Application

```bash
python main.py
```

This starts the telemetry generator, initializes the SQLite database, and launches the interactive 3D dashboard.

## How It Works

1. The simulation engine generates orbital telemetry data.
2. Position and velocity values are stored in a SQLite database.
3. The dashboard reads the most recent data and updates the satellite position in 3D space.
4. Relevant metrics such as altitude and velocity are displayed in real time.
5. A graph tracks velocity trends over time for analysis.

## Skills Demonstrated

This project highlights a range of technical and problem-solving skills, including:

- Python scripting and application design
- Integration between simulation logic and UI rendering
- Data persistence with SQLite
- Real-time data processing
- Performance monitoring and analytics presentation
- Structured, modular software development

## Future Enhancements

Potential extensions for this project include:

- user-configurable orbit parameters
- more realistic orbital physics models
- additional telemetry channels and sensor metrics
- live CSV export feature
- web dashboard version with Flask or Streamlit
- machine learning-based anomaly detection

## Project Impact

This project represents the kind of end-to-end engineering work that is valued in internships and early-career roles: it starts with a real problem, applies a technical approach, and results in a tangible, interactive system that is easy to explain and demonstrate.

## Internship-Ready Summary

> I built a real-time flight telemetry dashboard that simulates orbital motion, stores telemetry in SQLite, and visualizes live performance data in a 3D dashboard. The project combines simulation logic, database integration, and interactive visualization to create a complete software system that demonstrates Python development, data handling, and engineering problem-solving.

## Contact

If you are interested in discussing this project or internship opportunities, feel free to reach out.

- Name: Your Name
- Email: your.email@example.com
- LinkedIn: linkedin.com/in/yourprofile
- GitHub: github.com/your-username

## License

This project is open for educational and portfolio use. If you plan to use it in a professional context, please include attribution.