import requests
import folium
import os

def get_location():
    try:
        # Primary API (ipinfo)
        response = requests.get("https://ipinfo.io/json")
        response.raise_for_status()
        data = response.json()

        loc = data.get("loc", "").split(",")

        return {
            "ip": data.get("ip"),
            "city": data.get("city"),
            "region": data.get("region"),
            "country": data.get("country"),
            "lat": float(loc[0]),
            "lon": float(loc[1])
        }

    except Exception as e:
        print("Primary API failed:", e)
        try:
            response = requests.get("http://ip-api.com/json/")
            response.raise_for_status()
            data = response.json()

            return {
                "ip": data.get("query"),
                "city": data.get("city"),
                "region": data.get("regionName"),
                "country": data.get("country"),
                "lat": data.get("lat"),
                "lon": data.get("lon")
            }

        except Exception as e:
            print("Fallback API failed:", e)
            return None

def create_map(location_data):
    lat = location_data["lat"]
    lon = location_data["lon"]

    map_obj = folium.Map(
    location=[lat, lon],
    zoom_start=12,
    tiles="CartoDB positron"
)

    popup_text = f"""
    IP: {location_data['ip']}<br>
    City: {location_data['city']}<br>
    Region: {location_data['region']}<br>
    Country: {location_data['country']}
    """

    folium.Marker(
        [lat, lon],
        popup=popup_text,
        tooltip="Your Location"
    ).add_to(map_obj)

    os.makedirs("output", exist_ok=True)

    file_path = "output/location_map.html"
    map_obj.save(file_path)

    return file_path


def main():
    print("Fetching location...")

    location = get_location()

    if location:
        print(f"IP: {location['ip']}")
        print(f"City: {location['city']}, {location['country']}")

        file = create_map(location)
        print(f"Map saved at: {file}")
    else:
        print("Failed to get location.")


if __name__ == "__main__":
    main()