import requests
import pandas as pd
from config import CITIES

def fetch_weather(city: dict) -> dict:
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        'latitude': city['lat'],
        'longitude': city['lon'],
        'hourly': "temperature_2m,relative_humidity_2m,windspeed_10m,precipitation",
        'past_days': 7,
        'forcast_days': 1,
        'timezone': 'auto'
    }

    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    return response.json()

def extract_all_cities() -> pd.DataFrame:
    all_records=[]

    for city in CITIES:
        print(f"fetching: {city['name']}...")
        raw=fetch_weather(city)

        hourly = raw['hourly']
        records = pd.DataFrame({
            'city': city['name'],
            'timestamp': hourly['time'],
            'temperature': hourly['temperature_2m'],
            'humidity': hourly['relative_humidity_2m'],
            'wind_speed': hourly['windspeed_10m'],
            'precipitation': hourly['precipitation']
        })
        all_records.append(records)
    
    df = pd.concat(all_records, ignore_index=True)
    print(f"Extracted {len(df)} records.")
    return df

if __name__ == '__main__':
    df = extract_all_cities()
    print(df.head())

