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
                "group_code": row.get("group_code", ""),
                "name": station_name,
                "display_name": display_name,
                "station_code": row.get("station_code", ""),
                "line_name": row.get("line_name", ""),
                "operator": row.get("operator", ""),
                "lat": float(row["lat"]),
                "lng": float(row["lng"])
            }

            stations.append(station)

        print(f"Loaded stations: {len(stations)}")

        return stations
    