import openmeteo_requests
import pandas as pd

def fetch_air_quality(latitude, longitude):
    openmeteo = openmeteo_requests.Client()
    url = "https://air-quality-api.open-meteo.com/v1/air-quality"

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "hourly": [
            "pm10", "pm2_5",
            "carbon_monoxide", "carbon_dioxide",
            "nitrogen_dioxide", "sulphur_dioxide"
        ],
        "past_days": 0,
        "forecast_days": 3
    }

    responses = openmeteo.weather_api(url, params=params)
    return responses[0]


def build_dataframe(response):
    hourly = response.Hourly()

    df = pd.DataFrame({
        "date": pd.date_range(
            start=pd.to_datetime(hourly.Time(), unit="s", utc=True),
            end=pd.to_datetime(hourly.TimeEnd(), unit="s", utc=True),
            freq=pd.Timedelta(seconds=hourly.Interval()),
            inclusive="left"
        ),
        "pm10": hourly.Variables(0).ValuesAsNumpy(),
        "pm2_5": hourly.Variables(1).ValuesAsNumpy()
    })

    df["date"] = df["date"].dt.tz_localize(None).dt.strftime("%Y-%m-%d %H:%M")
    return df
