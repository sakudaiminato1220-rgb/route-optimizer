from src.osrm_client import get_route


def main():
    start_location = {
        "name": "南砂町駅",
        "lat": 35.668415,
        "lng": 139.831695,
    }

    end_location = {
        "name": "テストマンションB",
        "lat": 35.671000,
        "lng": 139.831000,
    }

    distance_m, duration_sec = get_route(
        start_location,
        end_location
    )

    print("=== OSRM Route Test ===")
    print(f"Start: {start_location['name']}")
    print(f"Goal: {end_location['name']}")
    print(f"Distance: {distance_m:.1f} m")
    print(f"Duration: {duration_sec:.1f} sec")


if __name__ == "__main__":
    main()