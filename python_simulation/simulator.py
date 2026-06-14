import random
from datetime import datetime
from python_simulation.aqi_classifier import classify_aqi
from python_simulation.data_logger import save_data

def run_simulation():

    for _ in range(20):

        aqi = random.randint(20, 300)
        temperature = round(random.uniform(20, 45), 2)
        humidity = round(random.uniform(30, 90), 2)

        category, alert = classify_aqi(aqi)

        data = {
            "Timestamp": datetime.now(),
            "AQI": aqi,
            "Temperature": temperature,
            "Humidity": humidity,
            "Category": category,
            "Alert": alert
        }

        save_data(data)

        print("=" * 50)
        print("AQI:", aqi)
        print("Temperature:", temperature)
        print("Humidity:", humidity)
        print("Category:", category)
        print("Alert:", alert)

    print("\nSimulation Complete")