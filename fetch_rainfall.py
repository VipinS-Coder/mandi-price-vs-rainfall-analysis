import requests
import pandas as pd

# Durg-Bhilai, Chhattisgarh coordinates & exact mandi date range
url = "https://archive-api.open-meteo.com/v1/archive"
params = {
    "latitude": 21.1904,
    "longitude": 81.2849,
    "start_date": "2023-06-06",
    "end_date": "2025-06-11",
    "daily": "precipitation_sum",
    "timezone": "Asia/Kolkata"
}

response = requests.get(url, params=params)
data = response.json()

rainfall_df = pd.DataFrame({
    "rainfall_date": data["daily"]["time"],
    "rainfall_mm": data["daily"]["precipitation_sum"]
})

rainfall_df.to_csv("data/durg_bhilai_rainfall.csv", index=False)

print("Saved rows:", len(rainfall_df))
print("Null values:\n", rainfall_df.isnull().sum())
print("\nFirst 5 rows:\n", rainfall_df.head())
