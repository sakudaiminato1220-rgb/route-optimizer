from csv_loader import load_csv
from distance import calculate_distance


def main():
    print("Route Optimizer started.")

    spots = load_csv("data/input/sample_spots.csv")

    locations = []

    distances = []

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

    print()
    print("=== Distance List ===")

    for i in range(len(locations)):
        for j in range(i + 1, len(locations)):
            distance = calculate_distance(
                locations[i],
                locations[j]
            )

            distance_info = {
                "from_index": i,
                "to_index": j,
                "distance": distance
            }

            distances.append(distance_info)

            print(f"{locations[i]['name']} → {locations[j]['name']}")
            print(f"Distance: {distance:.3f} km")
            print()

    print("=== Distance Data ===")
    print(distances)

    current = 0

    best_distance = 999999
    best_location = None

    for distance_info in distances:
        if distance_info["from_index"] == current:
            if distance_info["distance"] < best_distance:
                best_distance = distance_info["distance"]
                best_location = distance_info

    print("=== Nearest Location ===")
    print(f"Current : {current}")
    print(f"Next : {best_location['to_index']}")
    print(f"Distance : {best_distance:.3f} km")

if __name__ == "__main__":
    main()