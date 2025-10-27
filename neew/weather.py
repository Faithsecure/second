print("Weather Simulator🌦️")
print("\nSelect location")

locations = ["Atlanta", "Lagos, Nigeria", "Georgia", "Miami", "California" ]
for i, location in enumerate(locations, start=1):
    print(i, location)
prompt =input("\nEnter choice(1-5):")
location = locations[int(prompt) - 1]
    

print("\nSelect season:")
seasons = ["Summer", "Winter", "Fall", "Spring"]  
for i, season in enumerate(seasons, start=1):
    print(i, season)
prompt2 = input("\nEnter a choice(1-4):")
season = seasons[int(prompt2) - 1]

import random
import time
now = time.strftime("\n%m/%d/%Y %I:%M:%S %p")
#add for a week

def get_weather(season):
    if season == "Summer":
        temperature = random.randint(0, 100)
        humidity = random.randint(0, 100)
        condition = random.choice(["Sunny", "Hot", "Humid", "Clear skies"])
    elif season == "Winter":
        temperature = random.randint(0, 100)
        humidity = random.randint(0, 100)
        condition = random.choice(["Snowy", "Windy", "Cloudy"])
    elif season == "Fall":
        temperature = random.randint(0, 100)
        humidity = random.randint(0, 100)
        condition = random.choice(["Windy", "Cool", "Cloudy", "Rainy"])
    elif season == "Spring":
        temperature = random.randint(0, 100)
        humidity = random.randint(0, 100)
        condition = random.choice(["Mild", "Sunny", "Breezy", "Rain showers"])
    else:
        temperature = random.randint(50, 100)
        humidity = random.randint(50, 100)
        condition = "Not sure"
        
    wind_speed = random.randint(5,50)
        
    weather = f"Temperature:{temperature}°F \nHumidity:{humidity}% \nCondition:{condition} \nWind Speed:{wind_speed}mph"
    return weather
    
weather = get_weather(season)
print(f"\nLocation:{location}")
print("\nToday's weather")
print(now)
print(f"\nSeason:{season}")
print(weather)

weather1 = int(weather.split(":")[1].split("°")[0].strip())  

if weather1 >= 70:
    print("\n⚠️ Heat Warning: Stay hydrated and avoid outdoor activities.")
elif weather1 <= 50:
    print("\n❄️ Cold Warning: Dress warmly and stay indoors if possible.")
elif "Rain" in weather or "Snow" in weather:
    print("\n☔ Weather Alert: Take an umbrella or drive carefully!")
else:
    print("\n✅ The weather looks fine today!")

    