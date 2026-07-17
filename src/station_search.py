import requests

from distance import calculate_distance

OVERPASS_URLS = [
    "https://overpass-api.de/api/interpreter",
    "https://overpass.kumi.systems/api/interpreter",
]


def request_overpass(query, headers):
    for overpass_url in OVERPASS_URLS:
        try:
            print(f"Trying Overpass server: {overpass_url}")

            response = requests.post(
                overpass_url,
                data=query,
                headers=headers,
                timeout=60
            )

            response.raise_for_status()

            return response
        
        except requests.RequestException as error:
            print(f"Overpass server failed: {error}")

            if error.response is not None:
                print("Response body:")
                print(error.response.text)

    return None


def search_nearby_stations(center_location, limit=3, radius=1000):
    center_lat = center_location["lat"]
    center_lng = center_location["lng"]

    query = f"""
    [out:json][timeout:25];
    node["railway"~"^(station|halt)$"]["name"]
        (around:{radius},{center_lat},{center_lng});
    out body;
    """

    headers = {
        "Accept": "application/json",
        "Content-Type": "text/plain",
        "User-Agent": "RouteOptimizer/1.0"
    }

    response = request_overpass(query, headers)

    if response is None:
        print("All Overpass servers failed.")
        return []
    
    data = response.json()

    print(f"Number of elements: {len(data.get('elements', []))}")

    stations = []

    for element in data.get("elements", []):
        station = create_station_from_element(element)

        if station is None:
            continue

        station["distance_from_center"] = calculate_distance(
            center_location,
            station
        )

        stations.append(station)

    stations = remove_duplicate_stations(stations)

    stations.sort(
        key=lambda station: station["distance_from_center"]
    )

    return stations[:limit]


def format_station_name(name):
    if name.endswith("駅"):
        return name
    
    return f"{name}駅"


def create_station_from_element(element):
    tags = element.get("tags", {})
    station_name = tags.get("name")

    if station_name is None:
        return None
    
    if "lat" in element and "lon" in element:
        lat = element["lat"]
        lng = element["lon"]

    elif "center" in element:
        lat = element["center"]["lat"]
        lng = element["center"]["lon"]

    else:
        return None
    
    return {
        "name": station_name,
        "display_name": format_station_name(station_name),
        "lat": lat,
        "lng": lng,
        "type": "station"
    }


def remove_duplicate_stations(stations):
    unique_stations = []
    seen_names = set()

    for station in stations:
        station_name = station["name"]

        if station_name in seen_names:
            continue

        seen_names.add(station_name)
        unique_stations.append(station)

    return unique_stations


def find_nearest_stations_from_master(
        stations,
        center_location,
        limit=3
):
    for station in stations:
        distance = calculate_distance(
            center_location,
            station
        )

        station["distance_from_center"] = distance

    sorted_stations = sorted(
        stations,
        key=lambda station: station["distance_from_center"]
    )

    return sorted_stations[:limit]


def search_station_candidates(center_location):
    return search_nearby_stations(center_location)