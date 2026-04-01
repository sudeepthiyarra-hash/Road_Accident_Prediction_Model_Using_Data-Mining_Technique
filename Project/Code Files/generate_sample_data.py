import pandas as pd
import random
from pathlib import Path

random.seed(42)

road_types = ['Highway', 'Junction', 'Urban Road', 'Rural Road']
weather_types = ['Fine', 'Rainy', 'Foggy', 'Cloudy']
causes = ['Over-speeding', 'Drunk Driving', 'Distracted Driving', 'Poor Road Condition', 'Signal Violation']
light_conditions = ['Day', 'Night']
vehicle_types = ['Car', 'Bike', 'Truck', 'Bus']

rows = []
for _ in range(700):
    road = random.choices(road_types, weights=[0.32,0.24,0.28,0.16])[0]
    weather = random.choices(weather_types, weights=[0.5,0.22,0.08,0.2])[0]
    cause = random.choices(causes, weights=[0.28,0.12,0.24,0.18,0.18])[0]
    light = random.choices(light_conditions, weights=[0.7,0.3])[0]
    vehicle = random.choices(vehicle_types, weights=[0.48,0.24,0.18,0.10])[0]

    risk = 0.08
    if road == 'Highway': risk += 0.24
    if road == 'Junction': risk += 0.14
    if weather in ('Rainy', 'Foggy'): risk += 0.18
    if cause == 'Over-speeding': risk += 0.26
    if cause == 'Drunk Driving': risk += 0.22
    if cause == 'Distracted Driving': risk += 0.10
    if light == 'Night': risk += 0.15
    if vehicle in ('Bike', 'Truck'): risk += 0.07
    if cause == 'Poor Road Condition' and weather in ('Rainy', 'Foggy'): risk += 0.08
    if road == 'Junction' and cause == 'Signal Violation': risk += 0.12

    risk = min(risk, 0.94)
    label = 'High Risk' if random.random() < risk else 'Low Risk'

    if label == 'High Risk':
        severity = random.choices(['Minor', 'Major', 'Fatal'], weights=[0.28,0.47,0.25])[0]
    else:
        severity = random.choices(['Minor', 'Major', 'Fatal'], weights=[0.77,0.21,0.02])[0]

    rows.append({
        'road_type': road,
        'weather': weather,
        'cause': cause,
        'light_condition': light,
        'vehicle_type': vehicle,
        'severity': severity,
        'risk_label': label,
    })

out = Path(__file__).resolve().parent / 'data' / 'sample_accidents.csv'
out.parent.mkdir(parents=True, exist_ok=True)
pd.DataFrame(rows).to_csv(out, index=False)
print(f'Saved sample data to {out}')
