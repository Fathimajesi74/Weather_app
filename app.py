import requests
import os
from dotenv import load_dotenv
load_dotenv()
city=input("Enter city:")
API_KEY=os.getenv("API_KEY")
url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

response=requests.get(url)
data=response.json()
if data.get("cod") == 200: 
    main = data["main"]
    temperature = main["temp"]
    humidity = main["humidity"]
    condition = data["weather"][0]["description"]

    print("\n Weather Report:")
    print(f"City: {city}")
    print(f"Temperature: {temperature}°C")
    print(f"Humidity: {humidity}%")
    print(f"Condition: {condition}")

else:
    print("City not found.")
