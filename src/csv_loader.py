import csv


def load_csv(file_path):
    print(f"Loading CSV: {file_path}")

    with open(file_path, mode="r", encoding="utf-8") as file:
        print("CSV file opened successfully.")

        reader = csv.DictReader(file)

        spots = []

        for row in reader:
            print(f"Building: {row['building name']}")
            print(f"Latitude: {row['lat']}")
            print(f"Longitude: {row['lng']}")

            spots.append(row)

        print(f"Loaded spots: {len(spots)}")

        return spots


def load_station_master(file_path):
    print(f"Loading Station CSV: {file_path}")

    with open(file_path, mode="r", encoding="utf-8") as file:
        print("Station CSV opened successfully.")

        reader = csv.DictReader(file)

        stations = []

        for row in reader:
            station_name = row["name"]

            if station_name.endswith("駅"):
                display_name = station_name
            else:
                display_name = f"{station_name}駅"

            station = {
                "name": station_name,
                "display_name": display_name,
                "lat": float(row["lat"]),
                "lng": float(row["lng"])
            }

            print(f"Station: {station['name']}")
            print(f"Display name: {station['display_name']}")
            print(f"Latitude: {station['lat']}")
            print(f"Longitude: {station['lng']}")

            stations.append(station)

        print(f"Loaded stations: {len(stations)}")

        return stations
    