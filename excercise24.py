import requests # used to make api calls

# where the api calls are done so collects location and weather data
POSTCODE_ENDPOINT = "https://api.postcodes.io/postcodes/"
WEATHER_ENDPOINT = "http://api.openweathermap.org/data/2.5/weather"

# Get latitude and longitude from a postcode
def get_location(postcode): # joins API URL with postcode entered to create full request url
    response = requests.get(POSTCODE_ENDPOINT + postcode) # uses a get call as I'm retrieving data from api

    if response.status_code == 200: # if the call goes through
        data = response.json() #API returns data in JSON so python can understand it
        result = data["result"] # access results first

        latitude = result["latitude"]
        longitude = result["longitude"]

        return latitude, longitude
    else:
        print("Postcode not found")
        return None


# Get weather using latitude and longitude using a get call
def get_weather(latitude, longitude, api_key):
    response = requests.get(
        WEATHER_ENDPOINT,
        params={ #sends query parameters to API
            "lat": latitude,
            "lon": longitude,
            "appid": api_key,
            "units": "metric"
        }
    )

    if response.status_code == 200:
        return response.json()
    else:
        print("Weather not found")
        return None


# Main program
postcode = input("Enter a postcode: ")

with open("weather_Api_key.py") as file: # used to avoid keeping api key to avoid exposing it in main code
    api_key = file.readline().strip() #strip removes extra spaces and characters from API key

location = get_location(postcode)

if location is not None:  # checks if postcode api returned lat and long
    latitude, longitude = location # splits two values from location

    weather = get_weather(latitude, longitude, api_key)

    if weather is not None:
        temperature = weather["main"]["temp"] # data is nested inside the main dictionary under temp
        description = weather["weather"][0]["description"] #0 is used to access the first weather condition then gets description
        city = weather["name"]

     #prints the returned data
        print(f"Weather for {postcode}")
        print(f"Location: {city}")
        print(f"Temperature: {temperature}°C")
        print(f"Condition: {description}")