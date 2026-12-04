
import requests

API_KEY = "YOUR_API_KEY"

def get_weather():
    city = input("Enter city name: ")

    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        data = response.json()

        if response.status_code == 200:
            print("\n===== WEATHER REPORT =====")
            print("City:", data["name"])
            print("Temperature:", data["main"]["temp"], "°C")
            print("Feels Like:", data["main"]["feels_like"], "°C")
            print("Weather:", data["weather"][0]["description"])
            print("Humidity:", data["main"]["humidity"], "%")
            print("Wind Speed:", data["wind"]["speed"], "m/s")
        else:
            print("Error:", data.get("message", "Unable to get weather"))

    except requests.exceptions.RequestException:
        print("Network error! Please check your internet.")

get_weather()
