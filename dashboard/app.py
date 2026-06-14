from flask import Flask, render_template_string, send_file
import pandas as pd
import plotly.graph_objs as go
import plotly.offline as opy

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
<title>Advanced IoT Air Quality Dashboard</title>

<meta http-equiv="refresh" content="10">

<script src="https://cdn.plot.ly/plotly-latest.min.js"></script>

<style>

body{
    background:#0f172a;
    color:white;
    font-family:Segoe UI;
    margin:0;
}

.header{
    background:linear-gradient(90deg,#2563eb,#06b6d4);
    text-align:center;
    padding:20px;
}

.container{
    width:95%;
    margin:auto;
}

.cards{
    display:flex;
    gap:20px;
    margin-top:20px;
    flex-wrap:wrap;
}

.card{
    flex:1;
    min-width:220px;
    background:#1e293b;
    border-radius:15px;
    padding:20px;
    text-align:center;
    box-shadow:0 0 15px rgba(0,0,0,.4);
}

.value{
    font-size:35px;
    font-weight:bold;
}

.good{color:#22c55e;}
.moderate{color:#facc15;}
.poor{color:#f97316;}
.hazardous{color:#ef4444;}

.alert{
    margin-top:20px;
    padding:15px;
    border-radius:12px;
    text-align:center;
    font-size:20px;
}

.safe{
    background:#16a34a;
}

.warning{
    background:#ea580c;
}

.danger{
    background:#dc2626;
}

.chart{
    margin-top:20px;
    background:#1e293b;
    padding:10px;
    border-radius:15px;
}

.btn{
    background:#2563eb;
    color:white;
    text-decoration:none;
    padding:12px 20px;
    border-radius:10px;
    display:inline-block;
    margin-top:20px;
}

table{
    width:100%;
    border-collapse:collapse;
    margin-top:20px;
    background:#1e293b;
}

th{
    background:#2563eb;
    padding:10px;
}

td{
    padding:8px;
    text-align:center;
}

tr:nth-child(even){
    background:#334155;
}

</style>
</head>

<body>

<div class="header">
<h1>🌍 Advanced IoT Air Quality Dashboard</h1>
</div>

<div class="container">

<div class="cards">

<div class="card">
<h3>AQI</h3>
<div class="value {{aqi_class}}">
{{aqi}}
</div>
</div>

<div class="card">
<h3>Temperature</h3>
<div class="value">
{{temp}}°C
</div>
</div>

<div class="card">
<h3>Humidity</h3>
<div class="value">
{{humidity}}%
</div>
</div>

<div class="card">
<h3>Category</h3>
<div class="value {{aqi_class}}">
{{category}}
</div>
</div>

</div>

<div class="alert {{alert_class}}">
🚨 {{alert}}
</div>

<div class="chart">
{{gauge|safe}}
</div>

<div class="chart">
{{line_chart|safe}}
</div>

<center>
<a href="/download" class="btn">
⬇ Download CSV Data
</a>
</center>

{{table|safe}}

</div>

</body>
</html>
"""

@app.route('/download')
def download():
    return send_file("../data/air_quality_logs.csv", as_attachment=True)

@app.route('/')
def home():

    df = pd.read_csv("../data/air_quality_logs.csv")

    latest = df.iloc[-1]

    aqi = latest["AQI"]

    if aqi <= 50:
        aqi_class = "good"
    elif aqi <= 100:
        aqi_class = "moderate"
    elif aqi <= 200:
        aqi_class = "poor"
    else:
        aqi_class = "hazardous"

    alert_class = "safe"

    if latest["Alert"] == "Warning":
        alert_class = "warning"

    if latest["Alert"] == "Critical Alert":
        alert_class = "danger"

    gauge = go.Figure(go.Indicator(
        mode="gauge+number",
        value=aqi,
        title={'text':"AQI Gauge"},
        gauge={
            'axis':{'range':[0,300]},
            'steps':[
                {'range':[0,50],'color':'green'},
                {'range':[51,100],'color':'yellow'},
                {'range':[101,200],'color':'orange'},
                {'range':[201,300],'color':'red'}
            ]
        }
    ))

    gauge.update_layout(
        paper_bgcolor="#1e293b",
        font={'color':'white'}
    )

    gauge_html = opy.plot(
        gauge,
        output_type='div',
        include_plotlyjs=False
    )

    line = go.Figure()

    line.add_trace(
        go.Scatter(
            y=df["AQI"],
            mode='lines+markers',
            name='AQI'
        )
    )

    line.update_layout(
        title="AQI Trend",
        paper_bgcolor="#1e293b",
        plot_bgcolor="#1e293b",
        font=dict(color="white")
    )

    line_html = opy.plot(
        line,
        output_type='div',
        include_plotlyjs=False
    )

    return render_template_string(
        HTML,
        aqi=aqi,
        temp=latest["Temperature"],
        humidity=latest["Humidity"],
        category=latest["Category"],
        alert=latest["Alert"],
        aqi_class=aqi_class,
        alert_class=alert_class,
        gauge=gauge_html,
        line_chart=line_html,
        table=df.tail(20).to_html(index=False)
    )

if __name__ == "__main__":
    app.run(debug=True)