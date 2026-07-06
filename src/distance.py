import math

def calculate_distance(location_a, location_b):
    lat_a = location_a["lat"]
    lng_a = location_a["lng"]

    lat_b = location_b["lat"]
    lng_b = location_b["lng"]

    lat_a = math.radians(lat_a)
    lng_a = math.radians(lng_a)

    lat_b = math.radians(lat_b)
    lng_b = math.radians(lng_b)

    lat_diff = lat_b - lat_a
    lng_diff = lng_b - lng_a

    a = (
        math.sin(lat_diff / 2) ** 2
        + math.cos(lat_a)
        * math.cos(lat_b)
        * math.sin(lng_diff / 2) ** 2
    )

    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    earth_radius = 6371

    distance = earth_radius * c

    return distance