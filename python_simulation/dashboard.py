import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/air_quality_logs.csv")

print("Columns:", df.columns.tolist())

# Use second column if AQI column is missing
if "AQI" not in df.columns:
    print("AQI column not found")
    print(df.head())
    exit()

plt.figure(figsize=(10,5))
plt.plot(df["AQI"])
plt.title("AQI Trend")
plt.xlabel("Reading Number")
plt.ylabel("AQI")
plt.grid()

plt.savefig("outputs/aqi_chart.png")
plt.show()