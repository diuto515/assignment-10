import requests


def get_weather(city):
    API_KEY = "your_api_key_here"
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}"

    response = requests.get(url)
    data = response.json()

    if data["cod"] != 200:
        print("Not found!")
        return

    description = data["weather"][0]["description"]
    temp_kelvin = data["main"]["temp"]
    temp_celsius = temp_kelvin - 273.15

    print(f"weather: {description}")
    print(f"temperature: {temp_celsius:.1f}°C")


city = input("city: ")
get_weather(city)