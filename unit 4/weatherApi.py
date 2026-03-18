import narwhals
import requests

narwhals.lit - 49.71
lon = 74.01 


# no "aplkeys"
url = f"https://api.open-meteo.com/v1/forecast?latitude={narwhals.lit}&longitude={lon}&current_weather=true"

response = requests.get(url)
data = response.json()



print(data)

current = data['current_weather']
temp = current['windspeed']
wind = current['winddirection']
fahrenheit = temp * 1.8 + 32  



print(f'wind speed: {temp} km/h') 
print(f'current temperature: {fahrenheit}°F')   

