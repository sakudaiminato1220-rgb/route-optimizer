from csv_loader import load_csv, load_station_master
from distance import calculate_distance
from station_search import search_nearby_stations


def find_nearest_location(current, visited, distances):
        best_distance = float("inf")
        best_location = None

        for distance_info in distances:
             if distance_info["from_index"] == current and distance_info["to_index"] not in visited:
                  if distance_info["distance"] < best_distance:
                      best_distance = distance_info["distance"]
                      best_location = distance_info

        return best_location


def calculate_center_location(locations):
     if len(locations) == 0:
          return None
     
     total_lat = 0
     total_lng = 0

     for location in locations:
          total_lat += location["lat"]
          total_lng += location["lng"]

     center_lat = total_lat / len(locations)
     center_lng = total_lng / len(locations)

     center_location = {
          "name": "Center Location",
          "lat": center_lat,
          "lng": center_lng
     }

     return center_location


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


def create_route(locations, distances, first_location):
     current = 0
     visited = [current]
     route = [current]

     current = first_location
     visited.append(current)
     route.append(current)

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


def two_opt(route, distances):
     best_route = route[:]

     best_distance = calculate_total_distance(
          best_route,
          distances
     )

     improved = True

     while improved:
          improved = False

          for i in range(1, len(best_route) - 2):
               for j in range(i + 1, len(best_route) - 1):
                    new_route = (
                         best_route[:i]
                         + best_route[i:j + 1][::-1]
                         + best_route[j + 1:]
                    )

                    new_distance = calculate_total_distance(
                         new_route,
                         distances
                    )

                    if new_distance < best_distance:
                         best_route = new_route
                         best_distance = new_distance
                         improved = True
     
     return best_route, best_distance


def find_best_route(locations, distances):
     best_route = None
     best_total_distance = float("inf")

     for first_location in range(1, len(locations)):
          route = create_route(
               locations,
               distances,
               first_location
          )

          total_distance = calculate_total_distance(
               route,
               distances
          )

          print()
          print("=== Route Candidate ===")
          print(f"First Location: {first_location}")
          print(f"Route: {route}")
          print(f"Total Distance: {total_distance:.3f} km")

          if total_distance < best_total_distance:
               best_total_distance = total_distance
               best_route = route
      
     return best_route, best_total_distance


def add_station_distance_from_center(stations, center_location):
     for station in stations:
          distance = calculate_distance(
               center_location,
               station
          )

          station["distance_from_center"] = distance
     
     return stations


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


    center_location = calculate_center_location(locations)

    print()
    print("=== Center Location ===")

    if center_location is not None:
         print(f"Latitude: {center_location['lat']}")
         print(f"Longitude: {center_location['lng']}")
    else:
         print("No locations were found.")
         return
    

    station_candidates = search_nearby_stations(
         center_location
    )

    station_file = "data/master/stations.csv"

    stations_from_csv = load_station_master(
         station_file
    )

    station_from_csv = add_station_distance_from_center(
         stations_from_csv,
         center_location
    )

    print()
    print("=== Stations From CSV ===")

    for station in stations_from_csv:
         print(f"Station: {station['name']}")
         print(f"Display name: {station['display_name']}")
         print(f"Latitude: {station['lat']}")
         print(f"Longitude: {station['lng']}")
         print(
              f"Distance from center: "
              f"{station['distance_from_center']:.3f} km"
         )
         print()

    print()
    print("=== Station Candidates ===")

    if len(station_candidates) == 0:
         print("No nearby stations were found.")
         return
    
    for index, station in enumerate(
         station_candidates,
         start=1
    ):
         
         print(f"{index}. {station['display_name']}")
         print(f"   Latitude: {station['lat']}")
         print(f"   Longitude: {station['lng']}")
         print(
              f"   Distance from center: "
              f"{station['distance_from_center']:.3f} km"
         )

    return


    distances = create_distance_list(locations)

    best_route, best_total_distance = find_best_route(
         locations,
         distances
    )
     
    print()
    print("=== Best Route Before 2-opt ===")
    print(f"Route: {best_route}")
    print(f"Total Distance: {best_total_distance:.3f} km")


    improved_route, improved_distance = two_opt(
         best_route,
         distances
    )

    improvement = best_total_distance - improved_distance

    if best_total_distance > 0:
         improvement_rate = (
              improvement / best_total_distance
         ) * 100
    else:
         improvement_rate = 0

    print()
    print("=== Best Route After 2-opt ===")
    print(f"Route: {improved_route}")
    print(f"Total Distance: {improved_distance:.3f} km")
    print(f"Improvement: {improvement:.3f} km")
    print(f"Improvement Rate: {improvement_rate:.1f}%")


if __name__ == "__main__":
    main()