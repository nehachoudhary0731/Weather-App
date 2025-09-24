import requests
import json
from datetime import datetime

class WeatherApp:
    def __init__(self, api_key):
        """
        Initialize the Weather App with API key
        """
        self.api_key = api_key
        self.base_url = "http://api.openweathermap.org/data/2.5/weather"
        
    def get_weather(self, city_name):
        """
        Get weather data for a specific city
        """
        try:
            # Prepare parameters for the API request
            params = {
                'q': city_name,
                'appid': self.api_key,
                'units': 'metric'  # Use metric units (Celsius)
            }
            
            # Make API request
            response = requests.get(self.base_url, params=params)
            
            if response.status_code == 200:
                return response.json()
            else:
                print(f"Error: Unable to fetch weather data. Status code: {response.status_code}")
                return None
                
        except requests.exceptions.RequestException as e:
            print(f"Network error occurred: {e}")
            return None
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
            return None
    
    def display_weather(self, weather_data):
        """
        Display weather information in a readable format
        """
        if not weather_data:
            return
        
        try:
            city = weather_data['name']
            country = weather_data['sys']['country']
            temperature = weather_data['main']['temp']
            feels_like = weather_data['main']['feels_like']
            humidity = weather_data['main']['humidity']
            pressure = weather_data['main']['pressure']
            weather_desc = weather_data['weather'][0]['description'].title()
            wind_speed = weather_data['wind']['speed']
            visibility = weather_data.get('visibility', 'N/A')
            
            sunrise = datetime.fromtimestamp(weather_data['sys']['sunrise']).strftime('%H:%M:%S')
            sunset = datetime.fromtimestamp(weather_data['sys']['sunset']).strftime('%H:%M:%S')
            
            print("\n" + "="*50)
            print(f"WEATHER FORECAST - {city}, {country}")
            print("="*50)
            print(f" Weather: {weather_desc}")
            print(f" Temperature: {temperature}°C (Feels like {feels_like}°C)")
            print(f"Humidity: {humidity}%")
            print(f" Pressure: {pressure} hPa")
            print(f" Wind Speed: {wind_speed} m/s")
            print(f" Visibility: {visibility} meters" if visibility != 'N/A' else "👁️  Visibility: N/A")
            print(f" Sunrise: {sunrise}")
            print(f" Sunset: {sunset}")
            print("="*50)
            
        except KeyError as e:
            print(f"Error: Unexpected data format. Missing key: {e}")
        except Exception as e:
            print(f"Error displaying weather data: {e}")
    
    def run(self):
        """
        Main method to run the weather app
        """
        print("🌤️  Welcome to the Python Weather App! 🌤️")
        print("Get real-time weather information for any city worldwide.")
        print("Type 'quit' or 'exit' to close the app.\n")
        
        while True:
            city_name = input("Enter city name: ").strip()
            
            # Check if user wants to exit
            if city_name.lower() in ['quit', 'exit', 'q']:
                print("Thank you for using the Weather App! Goodbye! 👋")
                break
            
            if not city_name:
                print("Please enter a valid city name.")
                continue
            
    print(f"\nFetching weather data for {city_name}...")
    weather_data = self.get_weather(city_name)
            
    if weather_data:
                self.display_weather(weather_data)
    else:
                print(f"Could not retrieve weather data for '{city_name}'. Please check the city name and try again.")
            
                print()  

def main():
    """
    Main function to run the weather application
    """
    
    API_KEY = "YOUR_API_KEY_HERE"  
    
    if API_KEY == "YOUR_API_KEY_HERE":
        print("️  IMPORTANT: Please get a free API key from OpenWeatherMap")
        print("1. Visit: https://openweathermap.org/api")
        print("2. Sign up for a free account")
        print("3. Get your API key from the dashboard")
        print("4. Replace 'YOUR_API_KEY_HERE' in the code with your actual API key")
        print("\nExample usage with a test API key:")
        
        demo_weather_app()
        return
    
    app = WeatherApp(API_KEY)
    app.run()

def demo_weather_app():
    """
    Demo function to show how the app works without an actual API key
    """
    print("\n" + "="*50)
    print("DEMO: WEATHER FORECAST - London, UK")
    print("="*50)
    print(" Weather: Clear Sky")
    print(" Temperature: 15°C (Feels like 14°C)")
    print(" Humidity: 65%")
    print(" Pressure: 1013 hPa")
    print(" Wind Speed: 3.5 m/s")
    print(" Visibility: 10000 meters")
    print(" Sunrise: 06:45:00")
    print(" Sunset: 18:30:00")
    print("="*50)
    print("\nTo use the real app, please add your OpenWeatherMap API key.")

if __name__ == "__main__":
    main()
