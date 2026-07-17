import geopandas as gpd


def join_unique_values(values):
    unique_values = sorted(set(values))

    return " / ".join(unique_values)

def main():
    print("Build Station Master started.")

    file_path = (
        "data/source/railway/"
        "N02-25_GML/UTF-8/"
        "N02-25_Station.geojson"
    )

    print(f"Loading: {file_path}")

    stations = gpd.read_file(file_path)

    stations["representative_point"] = (
        stations.geometry.interpolate(
            0.5,
            normalized=True
        )
    )

    stations["lng"] = stations["representative_point"].x
    stations["lat"] = stations["representative_point"].y

    print()
    print("=== Load Result ===")
    print(f"Number of stations: {len(stations)}")

    print()
    print("=== Columns ===")
    print(stations.columns)

    print()
    print("=== First 5 stations ===")

    selected_columns = [
        "N02_003",
        "N02_004",
        "N02_005",
        "N02_005c",
        "N02_005g",
        "geometry"
    ]

    print(
        stations[selected_columns]
        .head()
        .to_string(index=False)
    )

    print()
    print("=== Station Coordinates ===")

    coordinate_columns = [
        "N02_005",
        "N02_005c",
        "N02_005g",
        "lat",
        "lng"
    ]

    print(
        stations[coordinate_columns]
        .head()
        .to_string(index=False)
    )

    station_master = stations[
        [
            "N02_003",
            "N02_004",
            "N02_005",
            "N02_005c",
            "N02_005g",
            "lat",
            "lng"
        ]
    ].copy()

    station_master = station_master.rename(
        columns={
            "N02_003": "line_name",
            "N02_004": "operator",
            "N02_005": "name",
            "N02_005c": "station_code",
            "N02_005g": "group_code"
        }
    )

    print()
    print("=== Station Master Preview ===")

    print(
        station_master
        .head()
        .to_string(index=False)
    )

    print()
    print("=== Duplicate Check ===")

    duplicate_group_count = station_master[
        "group_code"
    ].duplicated().sum()

    print(
        f"Duplicate group_code rows: "
        f"{duplicate_group_count}"
    )

    duplicate_stations = station_master[
        station_master["group_code"].duplicated(
            keep=False
        )
    ].sort_values(
        by=["group_code", "line_name"]
    )

    print()
    print("=== Duplicate Station Examples ===")

    print(
        duplicate_stations[
            [
                "group_code",
                "name",
                "line_name",
                "operator",
                "lat",
                "lng"
            ]
        ]
        .head(20)
        .to_string(index=False)
    )

    grouped_station_master = (
        station_master
        .groupby(
            "group_code",
            as_index=False
        )
        .agg(
            {
                "name": "first",
                "station_code": "first",
                "line_name": join_unique_values,
                "operator": join_unique_values,
                "lat": "mean",
                "lng": "mean"
            }
        )
    )

    print()
    print("=== Group Station Master ===")
    print(f"Before grouping: {len(station_master)}")
    print(f"After grouping: {len(grouped_station_master)}")

    print()
    print("=== Grouped Station Preview ===")

    print(
        grouped_station_master
        .head()
        .to_string(index=False)
    )

    output_path = "data/master/stations.csv"

    grouped_station_master.to_csv(
        output_path,
        index=False,
        encoding="utf-8"
    )

    print()
    print("=== CSV Export ===")
    print(f"Saved station master: {output_path}")
    print(f"Number of stations: {len(grouped_station_master)}")


if __name__ == "__main__":
    main()