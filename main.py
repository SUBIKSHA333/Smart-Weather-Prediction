import requests

API_KEY = "YOUR_API_KEY"  # Replace this with your actual API key

def get_weather(city):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    
    if response.status_code == 200:
        data = response.json()
        print(f"\nWeather in {city}:")
        print("Temperature:", data["main"]["temp"], "°C")
        print("Humidity:", data["main"]["humidity"], "%")
        print("Description:", data["weather"][0]["description"])
    else:
        print("City not found or invalid API key.")

# Test
get_weather("Chennai")
