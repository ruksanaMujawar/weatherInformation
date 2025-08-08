import requests

def get_weather(city):
    api_key = "38de62a8da827ae728b4d5885b3e66d7"
 # Replace with your real API key
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        temp = data['main']['temp']
        desc = data['weather'][0]['description']
        print(f"Weather in {city}:")
        print(f"Temperature: {temp}°C")
        print(f"Description: {desc.capitalize()}")
    else:
        print("City not found or an error occurred.")

# Main Program
city_name = input("Enter city name: ")
get_weather(city_name)

