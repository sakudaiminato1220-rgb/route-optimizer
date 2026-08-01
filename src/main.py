from pathlib import Path
from file_loader import load_file, load_station_master
from resource_path import get_resource_path
from file_exporter import export_results
from file_selector import select_input_file, select_excel_output_file, select_csv_output_directory
from distance import calculate_distance
from station_search import find_nearest_stations_from_master
from time_estimator import calculate_walking_time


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


def create_distance_list(
          locations,
          verbose=True
):
     """
     全地点間の距離データを作成する。

     verboseがTrueの場合は、
     詳細な処理内容をターミナルへ表示する。
     """


     distances = []

     if verbose:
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

               if verbose:
                    print(
                         f"{locations[i]['name']}"
                         f"→ {locations[j]['name']}"
                    )
                    print(
                         f"Distance: {distance:.3f} km"
                    )
                    print()
     
     if verbose:
         print("=== Distance Data ===")
         print(distances)

     return distances


def create_route(
          locations, 
          distances, 
          first_location, 
          goal_index,
):
     """
     スタート駅から指定された最初の物件へ進み、
     未訪問の物件をNearest Neighborで巡回した後、
     最後にゴール駅へ向かうルートを作る。
     """

     start_index = 0

     current = start_index

     visited = [
          start_index,
          goal_index,
     ]

     route = [
          start_index,
     ]

     current = first_location
     visited.append(current)
     route.append(current)

     while len(visited) < len(locations):
          best_location = find_nearest_location(
               current, 
               visited, 
               distances,
               )

          next_location = best_location["to_index"]

          current = next_location
          visited.append(current)
          route.append(current)
     
     route.append(goal_index)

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


def find_best_route(
          locations,
          distances,
          goal_index,
          verbose=True,
):
     """
     すべての物件を最初の訪問先として試し、
     最も短い巡回ルートを取得する。

     verboseがTrueの場合は、
     各候補の情報をターミナルへ表示する。
     """

     best_route = None
     best_total_distance = float("inf")

     for first_location in range(
          1, 
          goal_index,
     ):
          route = create_route(
               locations,
               distances,
               first_location,
               goal_index,
          )

          total_distance = calculate_total_distance(
               route,
               distances
          )

          if verbose:
               print()
               print("=== Route Candidate ===")
               print(
                    f"First Location: "
                    f"{first_location}"
               )
               print(f"Route: {route}")
               print(
                    f"Total Distance: "
                    f"{total_distance:.3f} km"
               )

          if total_distance < best_total_distance:
               best_total_distance = total_distance
               best_route = route
      
     return best_route, best_total_distance


def print_route_names(route, locations):
     print()
     print("=== Route Order ===")

     for order, location_index in enumerate(
          route,
          start=1
     ):
          location_name = locations[location_index]["name"]

          print(f"{order}. {location_name}")


def select_station(station_candidates):
     while True:
          user_input = input("Select a station number: ")

          try:
               selected_number = int(user_input)
          except ValueError:
               print("Please enter a number.")
               continue

          if selected_number < 1 or selected_number > len(station_candidates):
               print(
                    f"Please enter a number from 1 to "
                    f"{len(station_candidates)}."
               )
               continue

          selected_index = selected_number - 1

          return station_candidates[selected_index]


def main():
    print("Route Optimizer started.")

    # 入力ファイル（CSVまたはExcel）
    input_file = select_input_file()

    if not input_file:
         print("ファイルが選択されなかったため、処理を終了します。")
         return
    
    print(f"Selected file: {input_file}")

    input_extension = Path(input_file).suffix.lower()

    spots = load_file(input_file)

    locations = []

    print(f"Received spots in main.py: {len(spots)}")

    print()
    print("=== Spot List ===")

    for spot in spots:
        location = dict(spot)

        location["name"] = location.pop("building name")
        location["lat"] = float(location["lat"])
        location["lng"] = float(location['lng'])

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

    station_file = get_resource_path(
         "data/master/stations.csv"
    )

    stations_from_csv = load_station_master(
         station_file
    )

    nearest_stations_from_master = find_nearest_stations_from_master(
         stations_from_csv,
         center_location,
         limit=3
    )

    station_candidates = nearest_stations_from_master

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
     
    selected_station = select_station(
         station_candidates
    )

    station_location = {
         "name": selected_station["display_name"],
         "address": "",
         "lat": selected_station["lat"],
         "lng": selected_station["lng"]
    }

    locations.insert(0, station_location)

    locations.append(
         dict(station_location)
    )

    goal_index = len(locations) - 1

    print()
    print("=== Selected Station ===")
    print(f"Station: {station_location['name']}")
    print(f"Latitude: {station_location['lat']}")
    print(f"Longitude: {station_location['lng']}")

    print()
    print("=== Locations After Station Insert ===")

    for index, location in enumerate(locations):
         print(f"{index}: {location['name']}")

    distances = create_distance_list(
         locations,
         verbose=True,
    )

    best_route, best_total_distance = find_best_route(
         locations,
         distances,
         goal_index,
         verbose=True,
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

    walking_minutes = calculate_walking_time(
         improved_distance
    )

    print(
         f"Estimated Walking Time: "
         f"{walking_minutes:.1f} minutes"
    )

    print()
    print("=== Route Summary ===")
    print(f"Total Distance: {improved_distance:.3f} km")
    print(
         f"Estimated Walking Time: "
         f"{walking_minutes:.1f} minutes"
    )
    print(f"Improvement: {improvement:.3f} km")
    print(f"Improvement Rate: {improvement_rate:.1f}%")

    print_route_names(
         improved_route,
         locations
    )

    if input_extension == ".csv":
         output_directory = select_csv_output_directory()

         if not output_directory:
              print(
                   "保存先フォルダが選択されなかったため、"
                   "出力を中止します。"
              )
              return
         
         output_path = Path(output_directory)
     
    elif input_extension == ".xlsx":
         output_file = select_excel_output_file()

         if not output_file:
              print(
                   "保存先が選択されなかったため、"
                   "出力を中止します。"
              )
              return
         
         output_path = Path(output_file)
     
    else:
         raise ValueError(
              "対応していない入力形式です。"
              "CSVまたはExcelを指定してください。"
         )

    export_results(
         input_file,
         improved_route,
         locations,
         station_location["name"],
         station_location["name"],
         improved_distance,
         walking_minutes,
         improvement,
         improvement_rate,
         output_path,
    )


if __name__ == "__main__":
    main()