from csv_loader import load_csv
from distance import calculate_distance


def main():
    print("Route Optimizer started.")

    spots = load_csv("data/input/sample_spots.csv")

    locations = []

    print(f"Received spots in main.py: {len(spots)}")

    print()
    print("=== Spot List ===")

    for spot in spots:
        lat = float(spot["lat"])
        lng = float(spot["lng"])

        location = {
            "name": spot["building name"],
            "lat": lat,
            "lng": lng
        }

        locations.append(location)

        print(f"Building: {location['name']}")
        print(f"Latitude: {location['lat']}")
        print(f"Longitude: {location['lng']}")
        print()

    print(locations)

    calculate_distance(locations[0], locations[1])


if __name__ == "__main__":
    main()