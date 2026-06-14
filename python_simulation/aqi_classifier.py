def classify_aqi(value):
    if value <= 50:
        return "Good", "No Alert"
    elif value <= 100:
        return "Moderate", "Monitor"
    elif value <= 200:
        return "Poor", "Warning"
    else:
        return "Hazardous", "Critical Alert"