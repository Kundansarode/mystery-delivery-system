# Mystery Delivery System – FastBox

This project is a Python-based logistics simulator.
It simulates one day of operations for a fictional delivery company called **FastBox** by assigning packages to delivery agents based on distance and generating a performance report.

---

# Problem Statement

FastBox operates with:
- Multiple warehouses
- Multiple delivery agents
- Multiple packages with different destinations

The goal is to:
- Assign each package to the nearest delivery agent
- Simulate pickup and delivery
- Calculate distance traveled by each agent
- Identify the most efficient delivery agent

---

# Technologies Used

- Python 3
- JSON
- Git & GitHub

---

# Project Structure

mystery-delivery-system/
│── main.py # Main Python script
│── data.json # Input data (warehouses, agents, packages)
│── report.json # Generated output report
│── README.md # Project documentation

---

# How the Program Works

Reads and parses the JSON input file

Calculates Euclidean distance between agents and warehouses

Assigns each package to the nearest agent

Simulates delivery (agent → warehouse → destination)

Calculates:

Packages delivered per agent

Total distance traveled

Efficiency (distance per package)

Generates a report and saves it as report.json

---