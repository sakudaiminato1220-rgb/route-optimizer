WALKING_SPEED_KMH = 4.0


def calculate_walking_time(
        total_distance_km,
        walking_speed_kmh=WALKING_SPEED_KMH
):
    walking_hours = total_distance_km / walking_speed_kmh

    walking_minutes = walking_hours * 60

    return walking_minutes