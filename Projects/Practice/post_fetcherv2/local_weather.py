# Use open-meteo.com: free, no key needed
# Get Multan's current temperature and wind speed
# Latitude 30.2, longitude 71.47
# Handle timeouts and connection errors
# Bonus: ask for a city from a small dict of coordinates
import requests

METEO_URL = 'https://api.open-meteo.com/v1/forecast'
params = {
	"latitude": 30.1968,
	"longitude": 71.4782,
	"hourly": ["temperature_2m", "wind_speed_10m"],
	"current": ["temperature_2m", "wind_speed_10m", "rain"],
}
# Multan now: 18.4 °C, wind 6.1 km/h

def main():
    res = requests.get(METEO_URL, params=params, timeout=10)
    res.raise_for_status()
    city_temp = res.json()

    current_temp = city_temp['current']['temperature_2m']
    temp_unit = city_temp['current_units']['temperature_2m']
    current_wind = city_temp['current']['wind_speed_10m']
    wind_unit = city_temp['current_units']['wind_speed_10m']
    current_rain = city_temp['current']['rain']

    print(f'Multan now: {current_temp} {temp_unit}, {current_wind} {wind_unit}, {current_rain}')

main()


