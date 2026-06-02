import requests

api_key ="bcf499bdc594ee0d201a7f9805de5d9b"
city = "London"

url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"

response = requests.get(url)
data = response.json()

if response.status_code == 200:
    temp_kelvin = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    description = data["weather"][0]["description"]

    # Bonus: Kelvin to Celsius
    temp_celsius = temp_kelvin - 273.15

    print("City:", city)
    print("Temperature:", round(temp_celsius, 2), "°C")
    print("Humidity:", humidity, "%")
    print("Weather:", description)
else:
    print("Error:", data.get("message", "Unable to fetch weather data"))

