import csv


def export_route_to_csv(
        route, 
        locations, 
        output_file
    ):

    with open(
        output_file,
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as csv_file:
        
        writer = csv.writer(csv_file)

        writer.writerow(
            [
                "order",
                "name",
                "address",
                "lat",
                "lng"
            ]
        )

        for order, location_index in enumerate(
            route,
            start=1
        ):
            location = locations[location_index]

            writer.writerow(
                [
                    order,
                    location["name"],
                    location["address"],
                    round(location["lat"], 6),
                    round(location["lng"], 6)
                ]
            )
    
    print()
    print("=== CSV Export ===")
    print(f"Saved route: {output_file}")
    print(f"Number of route points: {len(route)}")


def export_route_summary_to_csv(
            station_name,
            total_distance_km,
            walking_minutes,
            improvement_km,
            improvement_rate,
            output_file
    ):
        with open(
            output_file,
            "w",
            newline="",
            encoding="utf-8-sig"
        ) as csv_file:
            
            writer = csv.writer(csv_file)

            writer.writerow(
                [
                    "station_name",
                    "total_distance_km",
                    "estimated_walking_time_min",
                    "improvement_km",
                    "improvement_rate"
                ]
            )

            writer.writerow(
                [
                    station_name,
                    round(total_distance_km, 3),
                    round(walking_minutes, 1),
                    round(improvement_km, 3),
                    round(improvement_rate, 1)
                ]
            )