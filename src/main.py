from csv_loader import load_csv


def main():
    print("Route Optimizer started.")

    spots = load_csv("data/input/sample_spots.csv")

    print(f"Received spots in main.py: {len(spots)}")

    print()
    print("=== Spot List ===")

    for spot in spots:
        print(spot)


if __name__ == "__main__":
    main()