# 🌍 Weather ETL Pipeline

An automated end-to-end ETL (Extract, Transform, Load) data engineering pipeline that fetches live weather data for 5 global cities, cleans and transforms it in Python, loads it into a MySQL database, and visualises KPIs in a Power BI dashboard.

---

## 📊 Dashboard Preview

![Global Weather Dashboard](weather_dash.png)

---

## 🏗️ Architecture

```
Open-Meteo API (Live Weather Data)
        ↓
   extract.py        → Fetches hourly data for 5 cities via REST API
        ↓
  transform.py       → Cleans nulls, parses timestamps, adds derived columns
        ↓
    load.py          → Loads into MySQL with duplicate handling & logging
        ↓
   MySQL Database    → weather_db / weather_readings table
        ↓
   Power BI Dashboard → Live KPI cards, trend lines, city slicer
```

---

## ⚙️ Tech Stack

| Layer | Tool |
|---|---|
| Language | Python 3 |
| Data Processing | Pandas |
| API Calls | Requests |
| Database | MySQL + SQLAlchemy + PyMySQL |
| Scheduling | Schedule |
| Visualisation | Power BI |
| Data Source | Open-Meteo API (free, no key needed) |

---

## 📁 Project Structure

```
weather_etl/
│
├── config.py        # DB credentials and city coordinates
├── extract.py       # API extraction for 5 cities
├── transform.py     # Data cleaning and enrichment
├── load.py          # MySQL loading with logging
├── pipeline.py      # Master runner + 6-hour scheduler
├── logs/
│   └── pipeline.log # Auto-generated run logs
└── README.md
```

---

## 🌐 Cities Tracked

| City | Country |
|---|---|
| Mumbai | India |
| Delhi | India |
| Bangalore | India |
| London | United Kingdom |
| New York | United States |

---

## 📋 Data Collected (Hourly)

- Temperature (°C)
- Relative Humidity (%)
- Wind Speed (km/h)
- Precipitation (mm)
- Derived: temp_category (Cold / Mild / Warm / Hot), date, hour, month

---

## 🚀 How to Run

**1. Install dependencies**
```bash
pip install requests pandas sqlalchemy pymysql schedule
```

**2. Configure credentials**

Edit `config.py`:
```python
DB_CONFIG = {
    "host": "localhost",
    "user": "your_mysql_user",
    "password": "your_password",
    "database": "weather_db"
}
```

**3. Create the database in MySQL**
```sql
CREATE DATABASE weather_db;
```

**4. Run the pipeline**
```bash
python pipeline.py
```

The pipeline runs once immediately, then automatically every 6 hours. All runs are logged to `logs/pipeline.log`.

---

## 🔄 Pipeline Features

- ✅ Live API data ingestion (no static CSV)
- ✅ Automated data cleaning — null handling, deduplication, type parsing
- ✅ Derived feature engineering (temp categories, date parts)
- ✅ Duplicate-safe loading (re-runs won't insert duplicates)
- ✅ Logging with timestamps for every pipeline run
- ✅ Scheduled execution every 6 hours
- ✅ Interactive Power BI dashboard with city-level slicer

---

## 📈 Power BI Dashboard Features

- **KPI Cards** — Total Precipitation, Average Temperature, Average Wind Speed
- **Line Chart** — Temperature trends over time by city
- **Bar Chart** — Average humidity comparison by city
- **Donut Chart** — Precipitation share by city
- **Horizontal Bar** — Wind speed ranking by city
- **City Slicer** — Filter all visuals by city interactively

---

## 🗂️ Database Schema

```sql
CREATE TABLE weather_readings (
    id            INT AUTO_INCREMENT PRIMARY KEY,
    city          VARCHAR(100),
    timestamp     DATETIME,
    temperature   FLOAT,
    humidity      FLOAT,
    wind_speed    FLOAT,
    precipitation FLOAT,
    temp_category VARCHAR(20),
    date          DATE,
    hour          INT,
    month         INT,
    loaded_at     TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE KEY unique_record (city, timestamp)
);
```

---

## 👤 Author

**Shreyas Auti**  
MBA – Business Analytics | Data Engineering Portfolio  
[LinkedIn](https://linkedin.com/in/shreyas-auti-301a21175)