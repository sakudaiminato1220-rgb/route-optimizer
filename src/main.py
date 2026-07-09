from csv_loader import load_csv
from distance import calculate_distance


def find_nearest_location(current, visited, distances):
        best_distance = 999999
        best_location = None

        for distance_info in distances:
             if distance_info["from_index"] == current and distance_info["to_index"] not in visited:
                  if distance_info["distance"] < best_distance:
                      best_distance = distance_info["distance"]
                      best_location = distance_info

        return best_location


def create_distance_list(locations):
     distances = []

     print()
     print("=== Distance List ===")

     for i in range(len(locations)):
          for j in range(len(locations)):
               if i == j:
                    continue
               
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

     return distances


def create_route(locations, distances):
     current = 0
     visited = [current]
     route = [current]

     while len(visited) < len(locations):
          best_location = find_nearest_location(current, visited, distances)

          next_location = best_location["to_index"]

          current = next_location
          visited.append(current)
          route.append(current)
     
     start = 0
     route.append(start)

     return route


def calculate_total_distance(route, distances):
     total_distance = 0

     for i in range(len(route) - 1):
          from_index = route[i]
          to_index = route[i + 1]

          for distance_info in distances:
               if distance_info["from_index"] == from_index and distance_info["to_index"] == to_index:
                    total_distance += distance_info["distance"]
                    break
     
     return total_distance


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

    distances = create_distance_list(locations)

    route = create_route(locations, distances)

    print("=== Final Route ===")
    print(route)

    total_distance = calculate_total_distance(route, distances)

    print("=== Total Distance ===")
    print(f"Total Distance: {total_distance:.3f} km")

if __name__ == "__main__":
    main()