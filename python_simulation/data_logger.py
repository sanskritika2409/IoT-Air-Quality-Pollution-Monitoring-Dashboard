import pandas as pd
import os

FILE_PATH = "data/air_quality_logs.csv"

COLUMNS = [
    "Timestamp",
    "AQI",
    "Temperature",
    "Humidity",
    "Category",
    "Alert"
]

def save_data(data):

    if not os.path.exists(FILE_PATH):
        pd.DataFrame(columns=COLUMNS).to_csv(
            FILE_PATH,
            index=False
        )

    pd.DataFrame([data]).to_csv(
        FILE_PATH,
        mode="a",
        header=False,
        index=False
    )