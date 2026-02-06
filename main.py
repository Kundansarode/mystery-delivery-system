import json
import math

def euclidean_distance(p1, p2):
    return math.sqrt(
        (p1[0] - p2[0])**2 +
        (p1[1] - p2[1])**2
    )

with open("data.json", "r") as file:
    data = json.load(file)

warehouses = data["warehouses"]
agents = data["agents"]
packages = data["packages"]

agent_report = {}

for agent in agents:
    agent_report[agent] = {
        "packages_delivered": 0,
        "total_distance": 0.0
    }

for package in packages:
    warehouse_id = package["warehouse"]
    destination = package["destination"]
    warehouse_location = warehouses[warehouse_id]

    nearest_agent = None
    min_distance = float("inf")

    for agent_id, agent_location in agents.items():
        distance = euclidean_distance(agent_location, warehouse_location)
        if distance < min_distance:
            min_distance = distance
            nearest_agent = agent_id

    delivery_distance = euclidean_distance(warehouse_location, destination)
    total_distance = min_distance + delivery_distance

    agent_report[nearest_agent]["packages_delivered"] += 1
    agent_report[nearest_agent]["total_distance"] += total_distance

final_report = {}
best_agent = None
best_efficiency = float("inf")

for agent, stats in agent_report.items():
    if stats["packages_delivered"] > 0:
        efficiency = stats["total_distance"] / stats["packages_delivered"]
    else:
        efficiency = 0

    final_report[agent] = {
        "packages_delivered": stats["packages_delivered"],
        "total_distance": round(stats["total_distance"], 2),
        "efficiency": round(efficiency, 2)
    }

    if stats["packages_delivered"] > 0 and efficiency < best_efficiency:
        best_efficiency = efficiency
        best_agent = agent

final_report["best_agent"] = best_agent

with open("report.json", "w") as file:
    json.dump(final_report, file, indent=4)

print("Report generated successfully")