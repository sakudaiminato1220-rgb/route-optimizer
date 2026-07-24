import requests


OSRM_BASE_URL = "https://router.project-osrm.org"


def get_route(start_location, end_location):
    """
    2地点間の道路距離と所要時間をOSRMから取得する。
    """

    start_lng = start_location["lng"]
    start_lat = start_location["lat"]

    end_lng = end_location["lng"]
    end_lat = end_location["lat"]

    url = (
        f"{OSRM_BASE_URL}/route/v1/driving/"
        f"{start_lng},{start_lat};"
        f"{end_lng},{end_lat}"
    )

    params = {
        "overview": "false"
    }

    response = requests.get(
        url,
        params=params,
        timeout=10
    )

    response.raise_for_status()

    data = response.json()

    if data.get("code") != "Ok":
        raise RuntimeError(
            f"OSRM route search failed: {data.get('code')}"
        )

    route = data["routes"][0]

    distance_m = route["distance"]
    duration_sec = route["duration"]

    return distance_m, duration_sec