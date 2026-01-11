import requests
import os
from dotenv import load_dotenv

load_dotenv(dotenv_path=".env")

api_key = os.getenv("OPENWEATHER_API_KEY")

user_input = input("Enter the city: ")

weather_data = requests.get(
    f"https://api.openweathermap.org/data/2.5/weather?q={user_input}&units=metric&APPID={api_key}"
)

if weather_data.json()['cod'] == '404':
    print("City not Found")
else:
    temp = weather_data.json()['main']['temp']
    print(f"The Temperature at {user_input} : {temp}")