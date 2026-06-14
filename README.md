# 🌍 IoT Air Quality Pollution Monitoring Dashboard

An advanced IoT-based Air Quality Monitoring Dashboard that simulates environmental sensor data, classifies pollution levels, stores readings in CSV format, generates AQI visualizations, and displays live analytics through a modern Flask + Plotly dashboard.

---

## 📌 Project Overview

Air pollution is one of the major environmental concerns affecting human health. This project monitors Air Quality Index (AQI), Temperature, and Humidity values using simulated IoT sensor data and visualizes them through an interactive dashboard.

The system classifies pollution levels, generates alerts, stores readings in CSV format, and displays live charts for analysis.

---

## 🚀 Features

✅ AQI Monitoring

✅ Temperature Monitoring

✅ Humidity Monitoring

✅ Pollution Classification

✅ Alert Generation System

✅ CSV Data Logging

✅ Interactive Plotly Charts

✅ AQI Gauge Meter

✅ Dark Mode Dashboard

✅ Real-Time Auto Refresh

✅ Download CSV Data

✅ Flask Web Dashboard

---

## 🛠 Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Core Programming |
| Flask | Web Dashboard |
| Pandas | Data Processing |
| Plotly | Interactive Charts |
| Matplotlib | Visualization |
| CSV | Data Storage |
| HTML/CSS | Frontend Design |

---

## 📂 Project Structure

```text
IoT-Air-Quality-Pollution-Monitoring-Dashboard
│
├── arduino_code
│   └── air_quality_monitor.ino
│
├── python_simulation
│   ├── simulator.py
│   ├── aqi_classifier.py
│   ├── data_logger.py
│   └── dashboard.py
│
├── dashboard
│   └── app.py
│
├── data
│   └── air_quality_logs.csv
│
├── outputs
│   └── aqi_chart.png
│
├── images
│   ├── dashboard.png
│   ├── dashboard_dark.png
│   ├── aqi_gauge.png
│   ├── aqi_chart.png
│   ├── csv_data.png
│   └── terminal_output.png
│
├── requirements.txt
├── main.py
└── README.md
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/IoT-Air-Quality-Pollution-Monitoring-Dashboard.git

cd IoT-Air-Quality-Pollution-Monitoring-Dashboard
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run Simulation

```bash
python main.py
```

Example Output:

```text
AQI: 124
Temperature: 42.88
Humidity: 34.97
Category: Poor
Alert: Warning
```

---

## ▶️ Launch Dashboard

```bash
cd dashboard

python app.py
```

Open Browser:

```text
http://127.0.0.1:5000
```

---

# 📸 Screenshots

## Dashboard Home

![Dashboard](images/dashboard.png)

---



---

## AQI Gauge Meter

![AQI Gauge](images/aqi_gauge.png)

---

## AQI Trend Chart

![AQI Chart](images/aqi_chart.png)

---

## CSV Data Log

![CSV Data](images/csv_data.png)

---

## Terminal Simulation Output

![Terminal Output](images/terminal_output.png)

---

## AQI Classification Table

| AQI Range | Category |
|------------|----------|
| 0 – 50 | Good |
| 51 – 100 | Moderate |
| 101 – 200 | Poor |
| 201 – 300 | Hazardous |

---

## Dashboard Components

### AQI Card
Displays latest Air Quality Index value.

### Temperature Card
Displays real-time temperature reading.

### Humidity Card
Displays humidity percentage.

### AQI Gauge Meter
Visual representation of pollution level.

### AQI Trend Graph
Shows AQI variation over time.

### Alert System

Green → Safe

Orange → Warning

Red → Critical Alert

---

## Future Enhancements

- ESP8266 WiFi Integration
- MQTT Communication
- Real Sensor Integration
- Cloud Data Storage
- Mobile Application
- SMS Alert System
- Email Notifications
- Machine Learning Prediction

---

## Results

The dashboard successfully:

- Simulates environmental sensor data
- Monitors AQI levels
- Generates alerts
- Stores readings in CSV
- Visualizes pollution trends
- Provides real-time dashboard analytics

---

## Author

**Sanskritika Awasthi**

B.Tech CSE (IoT)

Shri Ramswaroop Memorial University

---

## License

This project is developed for educational and academic purposes.