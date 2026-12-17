import requests
import questionary

api_key = "enter_your_OpenWeatherAPI_here"


def city_or_zip(city_or_zip_selection):
    if city_or_zip_selection == "City":
        city_name = questionary.text("What is the name of your city: \n").ask()
        return city_name
    else:
        zip_code = questionary.text("What is your zip code \n").ask()
        return zip_code

def geocode_convert(api_key, city_or_zip_selection, location):
    if city_or_zip_selection == "City":
        city = requests.get(f"http://api.openweathermap.org/geo/1.0/direct?q={location}&limit={1}&appid={api_key}")

        geodata = city.json()
        lat = geodata[0]["lat"]
        lon = geodata[0]["lon"]

        return lat, lon

    else:
        zip_code = requests.get(f"http://api.openweathermap.org/geo/1.0/zip?zip={location}&appid={api_key}")

        geodata = zip_code.json()
        lat = geodata["lat"]
        lon = geodata["lon"]
        return lat, lon

def current_weather(api_key, lat, lon):
    current_weather_data = requests.get(f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&units=metric&appid={api_key}")

    current_weather_result = current_weather_data.json()
    return current_weather_result

def clean_result(result):
    return {
        "city": result["name"],
        "temperature": result["main"]["temp"],
        "feels_like": result["main"]["feels_like"],
        "temp_min": result["main"]["temp_min"],
        "temp_max": result["main"]["temp_max"],
        "humidity": result["main"]["humidity"],
        "description": result["weather"][0]["description"],
        "wind_speed": result["wind"]["speed"],
        "cloudiness": result["clouds"]["all"]
    }


print("Welcome to Weather App!")
print("This script utilize One Call API for weather data.")
print("Currently, this script can only look up current weather.")

city_or_zip_selection = questionary.select(
    "City or Zip Code",
    choices = [
        "City",
        "Zip Code"
    ]).ask()

location = city_or_zip(city_or_zip_selection)
lat, lon = geocode_convert(api_key, city_or_zip_selection, location)
result = current_weather(api_key, lat, lon)
current_weather_result = clean_result(result)

print(f"City: {current_weather_result['city']}")
print(f"Temperature: {current_weather_result['temperature']}°C")
print(f"Feels Like: {current_weather_result['feels_like']}°C")
print(f"Humidity: {current_weather_result['humidity']}%")