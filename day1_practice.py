weather_data = {"temp_c": 30, "humidity": 85, "city": "Mumbai"}
#weather_data = {"temp_c": 30, "city": "Mumbai"}

try:
    humidity = weather_data["humidity"]
    temp_c = weather_data["temp_c"]

    if humidity > 70 and temp_c >25:
        print("Feels Muggy")

except KeyError:
    print("Missing humidity or temp_c data — can't check muggy status")

print("\n")
for city in ["Mumbai", "Pune", "Delhi"]:
    print(city)

print("\n")
for index, city in enumerate(["Mumbai", "Bangalore", "Chennai"], start=1):
    print("City", index, ":", city)
