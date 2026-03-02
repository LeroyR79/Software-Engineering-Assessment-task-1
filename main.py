import requests
from functions import get_weather, weather_info
api_url = 'https://www.weatherapi.com/' #Api url
api_key = 'ac4b076d934e46a5a6a231746260103' #Api key

town_name = "Gosford"
weather_data = get_weather(town_name)
weather_info(weather_data)
