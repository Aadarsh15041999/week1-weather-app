api_response = [
    {"city": "Mumbai", "temp_c": 34, "condition": "Sunny"},
    {"city": "Delhi", "temp_c": 40, "condition": "Sunny"},
    {"city": "Pune", "temp_c": 22, "condition": "Cloudy"},
    {"city": "Bangalore", "temp_c": 26, "condition": "Rainy"},
]

# List comprehension → city names where condition == "Sunny"
city_name = [entry["city"] for entry in api_response if entry["condition"] == "Sunny"]
print(city_name)

# Dict comprehension → city -> condition for all cities
cityDict = {entry["city"]: entry["condition"] for entry in api_response }
print(cityDict)

# List comprehension → Fahrenheit temps, only for cities above 25°C
temp_f = [(entry["temp_c"] * 9/5) + 32 for entry in api_response if entry["temp_c"] > 25 ]
print(temp_f)