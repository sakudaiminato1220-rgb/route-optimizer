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