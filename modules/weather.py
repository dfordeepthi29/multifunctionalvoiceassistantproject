import requests
from config import WEATHER_API_KEY

def get_weather(city):

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric"

    data = requests.get(url).json()

    try:
        temp = data["main"]["temp"]
        description = data["weather"][0]["description"]

        return f"The temperature in {city} is {temp} degrees Celsius with {description}"



    except:
        return "Sorry, I could not get weather information"