import requests
from requests.exceptions import (Timeout, ConnectionError, HTTPError, JSONDecodeError)

base_url = 'https://api.open-meteo.com/v1/'
url = base_url + 'forecast'

data = {
  "latitude": 30.2,
  "longitude": 71.47,
  "current":
  "temperature_2m,wind_speed_10m"
}

try:
    resp = requests.get(url, params=data, timeout=20)
    resp.raise_for_status()
    result = resp.json()
    temp = f'{result['current']['temperature_2m']}{result['current_units']['temperature_2m']}'
    wind = f'{result['current']['wind_speed_10m']}{result['current_units']['wind_speed_10m']}'
    print(f'Multan now: {temp} {wind}')
except Timeout as t:
    print('Server too slow.', t)
except ConnectionError as c:
    print('No internet connection ', c)
except HTTPError as h: 
    print('Server error ', h)
except JSONDecodeError as j:
    print('Unable to parse json data ', j)


