import requests
api_url = 'https://www.weatherapi.com/' #Api url
api_key = 'ac4b076d934e46a5a6a231746260103'

def get_weather(town_name): #Function of getting the weather of the town
    complete_url = f'{api_url}/current.json?key={api_key}&q={town_name}'
    response = requests.get(complete_url)
    if response.status_code == 200:
        return response.json()
    else:
        return ("Error Detected")


def weather_info(weather_data): #Function of displaying the data
    if weather_data:
        location = weather_data("place")("name")
        region = weather_data("place")("region")
        country = weather_data("place")("country")
        temperature = weather_data("current")("temp_c")

        print(f'The weather in {location}, {region}, {country}:')
        print(f'{temperature} degrees celsius')
    else:
        print('We encountered an error when accessing your weather')

