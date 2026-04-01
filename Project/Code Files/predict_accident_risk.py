from pathlib import Path
import joblib
import pandas as pd

BASE = Path(__file__).resolve().parent
MODEL_PATH = BASE / 'models' / 'svm_accident_model.pkl'


def predict_single(road_type, weather, cause, light_condition, vehicle_type):
    model = joblib.load(MODEL_PATH)
    sample = pd.DataFrame([{
        'road_type': road_type,
        'weather': weather,
        'cause': cause,
        'light_condition': light_condition,
        'vehicle_type': vehicle_type,
    }])
    return model.predict(sample)[0]


if __name__ == '__main__':
    print('Enter the accident-related attributes below:')
    road_type = input('Road type (Highway/Junction/Urban Road/Rural Road): ').strip()
    weather = input('Weather (Fine/Rainy/Foggy/Cloudy): ').strip()
    cause = input('Cause (Over-speeding/Drunk Driving/Distracted Driving/Poor Road Condition/Signal Violation): ').strip()
    light_condition = input('Light condition (Day/Night): ').strip()
    vehicle_type = input('Vehicle type (Car/Bike/Truck/Bus): ').strip()

    result = predict_single(road_type, weather, cause, light_condition, vehicle_type)
    print(f'\nPredicted category: {result}')
