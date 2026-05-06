import requests
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def fetch_and_prepare(api_key, lat, lon, days=1):
    print("⏳ Fetching forecast from Visual Crossing API...")
    today = datetime.now().strftime("%Y-%m-%d")
    end_date = (datetime.now() + timedelta(days=days)).strftime("%Y-%m-%d")
    
    url = (f"https://weather.visualcrossing.com/VisualCrossingWebServices/rest/services/timeline/"
           f"{lat},{lon}/{today}/{end_date}?key={api_key}&include=hours&elements=datetime,temp,humidity,cloudcover,solarradiation&unitGroup=metric&contentType=json")
    
    resp = requests.get(url)
    if resp.status_code != 200: return None
    
    data = resp.json()
    rows = []
    for day in data['days']:
        for hour in day['hours']:
            rows.append({
                'datetime': pd.to_datetime(day['datetime'] + ' ' + hour['datetime']),
                'temperature': hour.get('temp', np.nan),
                'humidity': hour.get('humidity', np.nan),
                'cloud_cover': hour.get('cloudcover', np.nan),
            })
    
    df = pd.DataFrame(rows).set_index('datetime').ffill()
    
    # Feature engineering matching the provided training pipeline[cite: 1]
    df['hour'] = df.index.hour
    df['month'] = df.index.month
    df['day_of_year'] = df.index.dayofyear
    df['sin_hour'] = np.sin(2 * np.pi * df['hour'] / 24)
    df['cos_hour'] = np.cos(2 * np.pi * df['hour'] / 24)
    df['sin_month'] = np.sin(2 * np.pi * df['month'] / 12)
    df['cos_month'] = np.cos(2 * np.pi * df['month'] / 12)
    df['is_daytime'] = ((df['hour'] >= 6) & (df['hour'] <= 18)).astype(int)
    
    return df
